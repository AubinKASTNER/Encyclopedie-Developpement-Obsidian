---
langage: Rust
categorie: Base de Données & Web
niveau: Intermédiaire
tags:
  - rust
  - axum
  - serde
  - api-rest
  - securite
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[09 - Rust - SQLx|← SQLx]] [[11 - Rust - Concurrence|Concurrence →]]

# 🦀 Rust — API REST avec Axum et Serde

> [!info] Pourquoi du comment
> La stack backend de référence en Rust réunit quatre *crates* complémentaires :
> - **Tokio** : le moteur asynchrone (*runtime*).
> - **SQLx** : l'accès SQL asynchrone typé et paramétré (voir [[09 - Rust - SQLx]]).
> - **Serde** : la sérialisation/désérialisation JSON automatique et ultra rapide.
> - **Axum** : le framework web moderne et ergonomique maintenu par l'équipe Tokio.

---

## 1. Routeur et Extracteurs Axum (`State`, `Path`, `Json`)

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

---

## 2. Bonnes pratiques en production

> [!tip] Pourquoi `State(pool)` est-il si rapide à cloner ?
> En interne, `PgPool` encapsule un `Arc` (compteur de références atomique). Le cloner pour chaque requête ne duplique **jamais** les connexions réseau : il incrémente simplement un compteur en quelques nanosecondes.

> [!warning] Ne renvoie jamais l'erreur SQL brute au client HTTP
> Dans un vrai projet, journalise l'erreur SQL côté serveur (avec la *crate* `tracing`), mais renvoie au client un code HTTP propre et un message générique pour éviter de divulguer le schéma de ta base de données.

---

> [!nav] Continuer la lecture
> [[09 - Rust - SQLx|← SQLx]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[11 - Rust - Concurrence|Concurrence →]]
