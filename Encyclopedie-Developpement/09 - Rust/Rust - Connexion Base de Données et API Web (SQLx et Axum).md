---
langage: Rust
categorie: Base de Données & Web
niveau: Intermédiaire
tags:
  - rust
  - sqlx
  - axum
  - serde
  - api-rest
  - postgresql
  - sqlite
  - securite
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[Rust - Traits, Génériques, Collections et Itérateurs|← Traits & Collections]] [[Rust - Concurrence, Asynchrone et Concepts Avancés|Concurrence & Async →]]

# 🦀 Rust — Connexion Base de Données et API Web (SQLx et Axum)

> [!info] Pourquoi du comment
> Rust brille particulièrement pour construire des **APIs REST ultra-rapides et très économes en mémoire** (quelques mégaoctets de RAM pour tenir des milliers de requêtes par seconde).
>
> La stack backend de référence en Rust réunit quatre *crates* complémentaires :
> - **Tokio** : le moteur asynchrone (*runtime*).
> - **SQLx** : accès SQL asynchrone sans ORM lourd, avec **requêtes paramétrées** et vérification possible du SQL dès la compilation.
> - **Serde** : sérialisation/désérialisation JSON automatique et ultra rapide.
> - **Axum** : framework web moderne et ergonomique maintenu par l'équipe Tokio.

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

Comme avec [[PHP - Connexion Base de Données (PDO et mysqli)]] ou [[C♯ - Connexion Base de Données (ADO.NET)]], on n'ouvre pas une connexion par requête : on crée un **pool de connexions** réutilisables, partagé entre toutes les routes HTTP.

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

La règle d'or que tu connais depuis [[SQL - DML, Transactions, Administration et Sécurité]] reste absolue : **ne jamais concaténer une entrée utilisateur dans une requête SQL**.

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

## 4. API REST complète avec Axum et Serde

Axum tire pleinement parti du système de types de Rust grâce aux **extracteurs** (`State`, `Path`, `Json`, `Query`). Tu déclares simplement ce dont ton *handler* a besoin dans ses paramètres, et Axum s'occupe du parsing et des erreurs `400 Bad Request`.

```rust
use axum::{
    extract::{Path, State},
    http::StatusCode,
    routing::{delete, get},
    Json, Router,
};
use sqlx::PgPool;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    dotenvy::dotenv().ok();
    let url = std::env::var("DATABASE_URL")?;
    let pool = creer_pool(&url).await?;

    // Construction du routeur REST avec état partagé (le pool est clonable à faible coût)
    let app = Router::new()
        .route("/api/utilisateurs", get(handle_lister).post(handle_creer))
        .route(
            "/api/utilisateurs/:id",
            get(handle_obtenir).delete(handle_supprimer),
        )
        .with_state(pool);

    let listener = tokio::net::TcpListener::bind("127.0.0.1:3000").await?;
    println!("API Axum lancée sur http://127.0.0.1:3000");
    axum::serve(listener, app).await?;
    Ok(())
}

async fn handle_lister(
    State(pool): State<PgPool>,
) -> Result<Json<Vec<Utilisateur>>, StatusCode> {
    let users = lister_utilisateurs(&pool)
        .await
        .map_err(|_| StatusCode::INTERNAL_SERVER_ERROR)?;
    Ok(Json(users))
}

async fn handle_obtenir(
    State(pool): State<PgPool>,
    Path(id): Path<i32>,
) -> Result<Json<Utilisateur>, StatusCode> {
    match trouver_par_id(&pool, id).await {
        Ok(Some(user)) => Ok(Json(user)),
        Ok(None) => Err(StatusCode::NOT_FOUND),
        Err(_) => Err(StatusCode::INTERNAL_SERVER_ERROR),
    }
}

async fn handle_creer(
    State(pool): State<PgPool>,
    Json(payload): Json<NouvelUtilisateur>,
) -> Result<(StatusCode, Json<Utilisateur>), StatusCode> {
    let cree = creer_utilisateur(&pool, payload)
        .await
        .map_err(|_| StatusCode::INTERNAL_SERVER_ERROR)?;
    Ok((StatusCode::CREATED, Json(cree)))
}

async fn handle_supprimer(
    State(pool): State<PgPool>,
    Path(id): Path<i32>,
) -> Result<StatusCode, StatusCode> {
    let lignes = supprimer_utilisateur(&pool, id)
        .await
        .map_err(|_| StatusCode::INTERNAL_SERVER_ERROR)?;
    if lignes == 0 {
        return Err(StatusCode::NOT_FOUND);
    }
    Ok(StatusCode::NO_CONTENT)
}
```

> [!tip] Pourquoi `State(pool)` est-il si rapide à cloner ?
> En interne, `PgPool` encapsule un `Arc` (compteur de références atomique). Le cloner pour chaque requête ne duplique **jamais** les connexions réseau : il incrémente simplement un compteur en quelques nanosecondes.

> [!warning] Ne renvoie jamais l'erreur SQL brute au client HTTP
> Dans un vrai projet, journalise l'erreur SQL côté serveur (avec la *crate* `tracing`), mais renvoie au client un code HTTP propre et un message générique pour éviter de divulguer le schéma de ta base de données.

---

## 🔗 Liens connexes

- [[00 - Index Rust|Index Rust]]
- [[00 - Accueil]]
- [[Rust - Traits, Génériques, Collections et Itérateurs]]
- [[Rust - Concurrence, Asynchrone et Concepts Avancés]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[JSON - Sérialisation Multi-Langages et API REST]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]

> [!nav] Continuer la lecture
> [[Rust - Traits, Génériques, Collections et Itérateurs|← Traits & Collections]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[Rust - Concurrence, Asynchrone et Concepts Avancés|Concurrence & Async →]]
