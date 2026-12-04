---
langage: Rust
categorie: Base de Données & Web
niveau: Intermédiaire
tags:
  - rust
  - sqlx
  - postgresql
  - sqlite
  - transactions
  - securite
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[08 - Rust - Collections|← Collections]] [[10 - Rust - Axum|Axum →]]

# 🦀 Rust — Base de Données avec SQLx

> [!info] Pourquoi du comment
> Rust brille particulièrement pour construire des **backends ultra-rapides et très économes en mémoire**.
>
> **SQLx** est la *crate* de référence pour l'accès SQL asynchrone sans ORM lourd : elle repose sur **Tokio**, impose des **requêtes paramétrées** et permet même de vérifier les requêtes SQL dès la compilation contre ta base PostgreSQL ou SQLite.

---

## 1. Configuration du projet (`Cargo.toml` et `.env`)

Dans ton fichier `Cargo.toml`, déclare les dépendances avec uniquement les *features* nécessaires :

```toml
[package]
name = "api_rust"
version = "0.1.0"
edition = "2021"

[dependencies]
axum = "0.7"
tokio = { version = "1", features = ["full"] }
serde = { version = "1", features = ["derive"] }
serde_json = "1"
sqlx = { version = "0.8", features = ["runtime-tokio", "postgres", "sqlite"] }
dotenvy = "0.15"
```

Et place ta chaîne de connexion dans un fichier `.env` (jamais commité dans Git !) :

```bash
# Exemple PostgreSQL :
DATABASE_URL=postgres://utilisateur:motdepasse@localhost:5432/ma_base

# Ou exemple SQLite local pour démarrer en 2 secondes :
# DATABASE_URL=sqlite://app.db?mode=rwc
```

---

## 2. Connexion et Pool SQLx (PostgreSQL / SQLite)

On n'ouvre pas une connexion par requête : on crée un **pool de connexions** réutilisables, partagé entre toutes les routes HTTP.

```rust
use sqlx::postgres::PgPoolOptions;
use sqlx::{FromRow, PgPool};
use serde::{Deserialize, Serialize};

// #[derive(FromRow)] mappe automatiquement les colonnes SQL vers les champs Rust !
// #[derive(Serialize)] convertit la struct en JSON pour les réponses HTTP.
#[derive(Debug, Serialize, FromRow)]
struct Utilisateur {
    id: i32,
    nom: String,
    email: String,
}

#[derive(Debug, Deserialize)]
struct NouvelUtilisateur {
    nom: String,
    email: String,
}

async fn creer_pool(database_url: &str) -> Result<PgPool, sqlx::Error> {
    PgPoolOptions::new()
        .max_connections(10) // Limite le nombre de connexions simultanées vers PostgreSQL
        .connect(database_url)
        .await
}
```

> [!info] Et pour SQLite ?
> Le code est quasi identique : tu remplaces `PgPoolOptions` par `SqlitePoolOptions` (ou `SqlitePool::connect(url).await`), et les paramètres SQL `$1, $2` (PostgreSQL) par `?` (SQLite / MySQL).

---

## 3. CRUD sécurisé et Transactions avec SQLx

La règle d'or que tu connais depuis [[00 - Index SQL|SQL]] reste absolue : **ne jamais concaténer une entrée utilisateur dans une requête SQL**.

SQLx impose des **requêtes paramétrées** via `.bind(...)` (ou les macros `sqlx::query_as!` qui vérifient même les noms de colonnes contre ta base réelle à la compilation !).

```rust
// CREATE : insertion sécurisée avec RETURNING (PostgreSQL)
async fn creer_utilisateur(
    pool: &PgPool,
    payload: NouvelUtilisateur,
) -> Result<Utilisateur, sqlx::Error> {
    sqlx::query_as::<_, Utilisateur>(
        "INSERT INTO utilisateurs (nom, email) VALUES ($1, $2) RETURNING id, nom, email",
    )
    .bind(payload.nom)
    .bind(payload.email)
    .fetch_one(pool)
    .await
}

// READ : liste complète
async fn lister_utilisateurs(pool: &PgPool) -> Result<Vec<Utilisateur>, sqlx::Error> {
    sqlx::query_as::<_, Utilisateur>(
        "SELECT id, nom, email FROM utilisateurs ORDER BY id ASC",
    )
    .fetch_all(pool)
    .await
}

// READ par ID : renvoie Option<Utilisateur> grâce à fetch_optional
async fn trouver_par_id(pool: &PgPool, id: i32) -> Result<Option<Utilisateur>, sqlx::Error> {
    sqlx::query_as::<_, Utilisateur>(
        "SELECT id, nom, email FROM utilisateurs WHERE id = $1",
    )
    .bind(id)
    .fetch_optional(pool)
    .await
}

// UPDATE & DELETE
async fn supprimer_utilisateur(pool: &PgPool, id: i32) -> Result<u64, sqlx::Error> {
    let res = sqlx::query("DELETE FROM utilisateurs WHERE id = $1")
        .bind(id)
        .execute(pool)
        .await?;
    Ok(res.rows_affected())
}
```

### Transactions atomiques (`pool.begin()`)

Grâce au système d'Ownership de Rust, une transaction SQLx offre une sécurité géniale : **si la fonction sort sur une erreur (`?`) avant `tx.commit().await`, la transaction est automatiquement annulée (*rollback*) quand `tx` est détruit !**

```rust
async fn transferer_solde(
    pool: &PgPool,
    source_id: i32,
    cible_id: i32,
    montant: f64,
) -> Result<(), sqlx::Error> {
    let mut tx = pool.begin().await?;

    sqlx::query("UPDATE comptes SET solde = solde - $1 WHERE id = $2")
        .bind(montant)
        .bind(source_id)
        .execute(&mut *tx)
        .await?;

    sqlx::query("UPDATE comptes SET solde = solde + $1 WHERE id = $2")
        .bind(montant)
        .bind(cible_id)
        .execute(&mut *tx)
        .await?;

    tx.commit().await?; // Si non atteint, rollback automatique à la sortie du scope !
    Ok(())
}
```

---

> [!nav] Continuer la lecture
> [[08 - Rust - Collections|← Collections]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[10 - Rust - Axum|Axum →]]
