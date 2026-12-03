---
langage: Go
categorie: Abstraction & Architecture
niveau: Intermédiaire
tags:
  - go
  - interfaces
  - generiques
  - packages
  - architecture
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[Go - Tableaux, Slices, Maps, Pointeurs et Structs|← Slices, Maps & Structs]] [[Go - Connexion Base de Données (database-sql et pgx)|Base de Données →]]

# 🐹 Go — Interfaces, Génériques et Architecture par Packages

> [!info] Pourquoi du comment
> C'est l'une des idées les plus élégantes de Go : les **interfaces implicites**. Contrairement à [[00 - Index C♯|C#]] ou [[00 - Index PHP|PHP]], tu n'écris **jamais** `implements MonInterface`.
>
> Dès qu'une `struct` possède les méthodes demandées par une interface, elle la satisfait automatiquement ! Cela permet de découpler complètement tes modules et de créer des interfaces *côté consommateur*, exactement là où tu en as besoin (idéal pour les tests et les mocks).

---

## 1. Interfaces implicites (*duck typing* statique)

En Go, on résume ce principe par : *« Si ça marche comme un canard et que ça cancane comme un canard, c'est un canard — vérifié à la compilation ! »*

```go
package main

import "fmt"

// Petite interface ciblée (en Go, les meilleures interfaces ont 1 ou 2 méthodes !)
type Notificateur interface {
	Envoyer(message string) error
}

type EmailNotif struct{ Destinataire string }

// Aucun mot-clé "implements" : avoir Envoyer(string) error suffit !
func (e EmailNotif) Envoyer(message string) error {
	fmt.Printf("[EMAIL -> %s] %s\n", e.Destinataire, message)
	return nil
}

type SmsNotif struct{ Numero string }

func (s SmsNotif) Envoyer(message string) error {
	fmt.Printf("[SMS -> %s] %s\n", s.Numero, message)
	return nil
}

// Cette fonction accepte n'importe quel Notificateur (réel ou mock en test)
func alerterAdmin(n Notificateur, texte string) {
	_ = n.Envoyer(texte)
}

func main() {
	alerterAdmin(EmailNotif{Destinataire: "admin@site.fr"}, "Disque plein à 90 %")
	alerterAdmin(SmsNotif{Numero: "0600000000"}, "Serveur redémarré")
}
```

### Les 4 interfaces stars de la bibliothèque standard

Presque tout l'écosystème Go repose sur ces mini-interfaces à **une seule méthode** :

| Interface | Signature | Rôle |
| :--- | :--- | :--- |
| **`error`** | `Error() string` | Tout type implémentant cette méthode est une erreur Go |
| **`fmt.Stringer`** | `String() string` | Personnalise l'affichage dans `fmt.Println` (comme `ToString()` en C#) |
| **`io.Reader`** | `Read(p []byte) (int, error)` | Source de flux d'octets (fichier, requête HTTP, chaîne, compression) |
| **`io.Writer`** | `Write(p []byte) (int, error)` | Destination d'octets (fichier, réponse HTTP, terminal, buffer) |

> [!tip] Proverbe Go : *Accept interfaces, return structs*
> Dans tes signatures, accepte des **interfaces** en paramètres (pour rester flexible et testable) et retourne des **structs concrètes** (pour laisser les appelants accéder à tout le type).

---

## 2. Le type `any`, assertions de type et `type switch`

Depuis Go 1.18, **`any`** est un alias de l'interface vide `interface{}` (qui ne demande aucune méthode, donc **tous les types** la satisfont). On l'utilise avec parcimonie (par exemple pour du JSON arbitraire).

Pour retrouver le type concret derrière une interface, on utilise une **assertion de type** sécurisée (`v, ok := x.(T)`) ou un **`type switch`** :

```go
package main

import "fmt"

func decrire(valeur any) {
	// 1. Assertion de type sécurisée (ne panique jamais avec `, ok`)
	if texte, ok := valeur.(string); ok {
		fmt.Println("C'est une chaîne de taille", len(texte))
		return
	}

	// 2. Type switch : propre pour gérer plusieurs types possibles
	switch v := valeur.(type) {
	case int:
		fmt.Printf("Entier : %d\n", v)
	case bool:
		fmt.Printf("Booléen : %t\n", v)
	default:
		fmt.Printf("Type inconnu : %T\n", v)
	}
}
```

---

## 3. Génériques (Go 1.18+)

Longtemps absents de Go, les **génériques** permettent d'écrire des fonctions et structures réutilisables sans sacrifier le typage statique ni recourir à `any`.

Les contraintes de type sont elles-mêmes des interfaces (le package standard `cmp` fournit notamment `cmp.Ordered` pour tous les types comparables avec `<` et `>`).

```go
package main

import (
	"cmp"
	"fmt"
)

// Fonction générique : T peut être int, float64, string, etc.
func Min[T cmp.Ordered](a, b T) T {
	if a < b {
		return a
	}
	return b
}

// Contrainte personnalisée avec union de types (`|`) et `~` (types sous-jacents)
type Nombre interface {
	~int | ~int64 | ~float64
}

func Somme[T Nombre](valeurs []T) T {
	var total T
	for _, v := range valeurs {
		total += v
	}
	return total
}

func main() {
	fmt.Println(Min(10, 4))               // 4
	fmt.Println(Min("rust", "go"))        // "go"
	fmt.Println(Somme([]float64{1.5, 2.5})) // 4
}
```

---

## 4. Packages, visibilité et architecture standard d'un projet

En Go, il n'existe **aucun mot-clé `public`, `private` ou `protected`** ! La visibilité dépend d'une seule règle visuelle ultra simple :

- **Première lettre en MAJUSCULE** (`User`, `NewService`, `Port`) → **exporté** (public, accessible depuis les autres packages).
- **Première lettre en minuscule** (`user`, `connectDB`, `secret`) → **privé au package** (accessible uniquement dans les fichiers du même dossier).

### Structure standard recommandée d'un projet Go

```text
mon-api/
├── go.mod                  # Déclaration du module et version Go
├── go.sum                  # Empreintes cryptographiques des dépendances
├── cmd/
│   └── api/
│       └── main.go         # Point d'entrée léger (assemble les dépendances)
├── internal/               # Code PRIVÉ : Go interdit son import par un autre module !
│   ├── user/
│   │   ├── model.go        # Structs métier (User)
│   │   ├── repository.go   # Accès BDD (SQL)
│   │   ├── service.go      # Logique métier
│   │   └── handler.go      # Routes HTTP
│   └── database/
│       └── postgres.go     # Initialisation du pool SQL
└── pkg/                    # (Optionnel) Bibliothèques réutilisables publiquement
```

> [!info] Le dossier magique `internal/`
> Ce n'est pas qu'une convention : le compilateur Go **applique réellement** cette règle. Tout package placé sous `internal/` ne peut être importé que par du code situé dans le même projet parent. C'est parfait pour protéger ton architecture interne.

> [!warning] Évite les imports circulaires
> Go interdit strictement qu'un package A importe B pendant que B importe A. Si cela t'arrive, c'est le signe qu'il faut regrouper les types partagés ou découpler via une petite interface !

---

## 🔗 Liens connexes

- [[00 - Index Go|Index Go]]
- [[00 - Accueil]]
- [[Go - Tableaux, Slices, Maps, Pointeurs et Structs]]
- [[Go - Connexion Base de Données (database-sql et pgx)]]
- [[Rust - Traits, Génériques, Collections et Itérateurs]]

> [!nav] Continuer la lecture
> [[Go - Tableaux, Slices, Maps, Pointeurs et Structs|← Slices, Maps & Structs]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[Go - Connexion Base de Données (database-sql et pgx)|Base de Données →]]
