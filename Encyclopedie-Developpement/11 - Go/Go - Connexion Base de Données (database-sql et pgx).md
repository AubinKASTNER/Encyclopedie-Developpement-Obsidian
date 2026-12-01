---
langage: Go
categorie: Base de Données
niveau: Intermédiaire
tags:
  - go
  - sql
  - database-sql
  - pgx
  - postgresql
  - mysql
  - transactions
  - securite
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[Go - Interfaces, Génériques et Architecture par Packages|← Interfaces & Packages]] [[Go - Serveurs HTTP, API REST et JSON|Serveurs HTTP & JSON →]]

# 🐹 Go — Connexion Base de Données (`database/sql` et `pgx`)

> [!info] Pourquoi du comment
> Comme PDO en [[PHP - Connexion Base de Données (PDO et mysqli)|PHP]] ou ADO.NET en [[C♯ - Connexion Base de Données (ADO.NET)|C#]], Go fournit une interface standard intégrée — **`database/sql`** — qui unifie l'accès à tous les SGBD (PostgreSQL, MySQL/MariaDB, SQLite, SQL Server).
>
> La particularité de Go : un objet `*sql.DB` n'est **pas** une connexion unique, mais déjà un **pool de connexions thread-safe** prêt à gérer des centaines de goroutines simultanées !

---

## 1. Installer le driver et configurer le pool

Le package `database/sql` nécessite uniquement le *driver* de ton SGBD, importé avec un `_` (import pour effet de bord afin qu'il s'enregistre) :

```bash
# Pour PostgreSQL (recommandé en production) :
go get github.com/jackc/pgx/v5/stdlib

# Ou pour MySQL / MariaDB :
# go get github.com/go-sql-driver/mysql
```

```go
package database

import (
	"context"
	"database/sql"
	"fmt"
	"time"

	_ "github.com/jackc/pgx/v5/stdlib" // Enregistre le driver "pgx" auprès de database/sql
)

func OuvrirPool(ctx context.Context, dsn string) (*sql.DB, error) {
	// sql.Open valide le format mais n'établit pas encore de connexion réseau
	db, err := sql.Open("pgx", dsn)
	if err != nil {
		return nil, fmt.Errorf("ouverture pool : %w", err)
	}

	// Réglages essentiels du pool pour la production
	db.SetMaxOpenConns(25)                 // Connexions ouvertes simultanées max
	db.SetMaxIdleConns(10)                 // Connexions conservées chaudes au repos
	db.SetConnMaxLifetime(5 * time.Minute) // Renouvellement périodique

	// PingContext vérifie immédiatement que la base répond dans le délai imparti
	ctxPing, cancel := context.WithTimeout(ctx, 5*time.Second)
	defer cancel()
	if err := db.PingContext(ctxPing); err != nil {
		_ = db.Close()
		return nil, fmt.Errorf("base de données injoignable : %w", err)
	}

	return db, nil
}
```

> [!tip] Et avec MySQL ?
> Tu remplaces simplement l'import par `_ "github.com/go-sql-driver/mysql"`, l'appel par `sql.Open("mysql", "user:pass@tcp(localhost:3306)/mabase?parseTime=true")`, et les marqueurs de paramètres `$1, $2` (PostgreSQL) par `?` (MySQL / SQLite).

---

## 2. Requêtes paramétrées : CRUD complet avec `Context`

Règle de sécurité absolue (cf. [[SQL - DML, Transactions, Administration et Sécurité]]) : **ne concatène jamais** une entrée utilisateur avec `fmt.Sprintf` dans une requête SQL. Utilise toujours des **paramètres liés** (`$1, $2` sous PostgreSQL, `?` sous MySQL/SQLite).

Préfère toujours les variantes **`*Context`** (`QueryContext`, `QueryRowContext`, `ExecContext`) pour annuler automatiquement une requête SQL si le client HTTP coupe la connexion ou si un timeout expire !

```go
package user

import (
	"context"
	"database/sql"
	"errors"
	"fmt"
)

var ErrIntrouvable = errors.New("utilisateur introuvable")

type Utilisateur struct {
	ID        int
	Nom       string
	Email     string
	Telephone *string // Pointeur *string (ou sql.NullString) pour accepter NULL en SQL !
}

// 1. READ multiple : QueryContext + defer rows.Close() + rows.Scan()
func Lister(ctx context.Context, db *sql.DB) ([]Utilisateur, error) {
	rows, err := db.QueryContext(ctx,
		`SELECT id, nom, email, telephone FROM utilisateurs ORDER BY id ASC`,
	)
	if err != nil {
		return nil, fmt.Errorf("select utilisateurs : %w", err)
	}
	defer rows.Close() // ⚠️ INDISPENSABLE pour rendre la connexion au pool !

	var liste []Utilisateur
	for rows.Next() {
		var u Utilisateur
		if err := rows.Scan(&u.ID, &u.Nom, &u.Email, &u.Telephone); err != nil {
			return nil, fmt.Errorf("scan utilisateur : %w", err)
		}
		liste = append(liste, u)
	}
	// Vérifier si une erreur réseau est survenue pendant l'itération
	if err := rows.Err(); err != nil {
		return nil, err
	}
	return liste, nil
}

// 2. READ unique : QueryRowContext + détection de sql.ErrNoRows
func TrouverParID(ctx context.Context, db *sql.DB, id int) (Utilisateur, error) {
	var u Utilisateur
	err := db.QueryRowContext(ctx,
		`SELECT id, nom, email, telephone FROM utilisateurs WHERE id = $1`, id,
	).Scan(&u.ID, &u.Nom, &u.Email, &u.Telephone)

	if errors.Is(err, sql.ErrNoRows) {
		return Utilisateur{}, ErrIntrouvable
	}
	if err != nil {
		return Utilisateur{}, fmt.Errorf("select par id : %w", err)
	}
	return u, nil
}

// 3. CREATE / UPDATE / DELETE : ExecContext (ou QueryRowContext avec RETURNING)
func Supprimer(ctx context.Context, db *sql.DB, id int) error {
	res, err := db.ExecContext(ctx, `DELETE FROM utilisateurs WHERE id = $1`, id)
	if err != nil {
		return fmt.Errorf("delete utilisateur : %w", err)
	}
	n, err := res.RowsAffected()
	if err != nil {
		return err
	}
	if n == 0 {
		return ErrIntrouvable
	}
	return nil
}
```

### Gérer les colonnes SQL `NULL`

En Go, un `string` standard ne peut pas valoir `nil` : scanner un `NULL` SQL dedans provoque une erreur. Tu as deux solutions propres :
- Utiliser un pointeur **`*string`** (vaut `nil` si SQL `NULL`, se sérialise directement en `null` en JSON !).
- Utiliser **`sql.NullString`** (ou `sql.NullInt64`, `sql.NullTime`), qui expose `.String` et `.Valid` (booléen).

> [!warning] Le bug n°1 en Go avec SQL : oublier `defer rows.Close()`
> Si tu oublies `defer rows.Close()` après `QueryContext`, la connexion reste bloquée indéfiniment hors du pool. Après 25 requêtes (ton `MaxOpenConns`), toute ton application se fige en attendant une connexion libre !

---

## 3. Transactions atomiques (`BeginTx`, `defer tx.Rollback()`, `tx.Commit()`)

Le pattern ci-dessous est l'idiome universel en Go pour garantir une transaction 100 % fiable :

```go
func TransfererSolde(ctx context.Context, db *sql.DB, sourceID, cibleID int, montant float64) error {
	tx, err := db.BeginTx(ctx, nil)
	if err != nil {
		return fmt.Errorf("début transaction : %w", err)
	}
	// Si la fonction quitte avant tx.Commit() (erreur ou panic), Rollback annule tout !
	// Si tx.Commit() a déjà réussi, Rollback ne fait rien (sans effet).
	defer tx.Rollback()

	_, err = tx.ExecContext(ctx,
		`UPDATE comptes SET solde = solde - $1 WHERE id = $2`, montant, sourceID,
	)
	if err != nil {
		return fmt.Errorf("débit compte %d : %w", sourceID, err)
	}

	_, err = tx.ExecContext(ctx,
		`UPDATE comptes SET solde = solde + $1 WHERE id = $2`, montant, cibleID,
	)
	if err != nil {
		return fmt.Errorf("crédit compte %d : %w", cibleID, err)
	}

	if err := tx.Commit(); err != nil {
		return fmt.Errorf("validation transaction : %w", err)
	}
	return nil
}
```

> [!info] Pourquoi placer `defer tx.Rollback()` dès la ligne suivante ?
> Tu n'as plus besoin d'écrire manuellement `tx.Rollback()` devant chaque `if err != nil { return err }`. Une fois `tx.Commit()` exécuté avec succès, l'appel ultérieur à `tx.Rollback()` retourne simplement `sql.ErrTxDone` sans rien modifier.

---

## 🔗 Liens connexes

- [[00 - Index Go|Index Go]]
- [[00 - Accueil]]
- [[Go - Interfaces, Génériques et Architecture par Packages]]
- [[Go - Serveurs HTTP, API REST et JSON]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]

> [!nav] Continuer la lecture
> [[Go - Interfaces, Génériques et Architecture par Packages|← Interfaces & Packages]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[Go - Serveurs HTTP, API REST et JSON|Serveurs HTTP & JSON →]]
