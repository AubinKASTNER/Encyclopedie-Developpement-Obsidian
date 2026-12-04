---
langage: Rust
categorie: Modélisation & Erreurs
niveau: Intermédiaire
tags:
  - rust
  - option
  - result
  - erreurs
  - thiserror
  - anyhow
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[05 - Rust - Structs et Enums|← Structs et Enums]] [[07 - Rust - Traits et Génériques|Traits et Génériques →]]

# 🦀 Rust — Gestion d'Erreurs (`Option` et `Result`)

> [!info] Pourquoi du comment
> Plutôt que des références `null` ou des exceptions `try/catch` qui surgissent de manière imprévisible à l'exécution, Rust modélise explicitement l'absence de valeur (**`Option<T>`**) et l'échec d'une opération (**`Result<T, E>`**) dans son système de types.

---

## 1. Pas de `null` : le type `Option<T>`

Tony Hoare, l'inventeur de la référence `null`, l'a lui-même qualifiée d'« erreur à un milliard de dollars ». En Rust, une variable de type `String` contient **toujours** une chaîne valide, jamais `null`.

Quand une valeur peut être absente, tu dois explicitement utiliser l'enum standard **`Option<T>`** :

```rust
// Définition dans la bibliothèque standard :
// enum Option<T> {
//     Some(T),
//     None,
// }

fn trouver_utilisateur(id: u32) -> Option<String> {
    match id {
        1 => Some(String::from("Alice")),
        2 => Some(String::from("Bob")),
        _ => None,
    }
}

fn main() {
    match trouver_utilisateur(1) {
        Some(nom) => println!("Utilisateur trouvé : {nom}"),
        None => println!("Aucun utilisateur avec cet ID"),
    }

    // Combinateurs très pratiques : unwrap_or et map
    let nom = trouver_utilisateur(99).unwrap_or_else(|| String::from("Invité"));
    let taille_nom = trouver_utilisateur(1).map(|n| n.len()); // Option<usize> -> Some(5)
    println!("{nom}, taille = {taille_nom:?}");
}
```

---

## 2. Gestion d'erreurs robuste : `Result<T, E>` et opérateur `?`

Pour toute opération qui peut échouer (ouvrir un fichier, requêter une BDD, parser du JSON), Rust renvoie **`Result<T, E>`** :
- `Ok(valeur)` en cas de succès,
- `Err(erreur)` en cas d'échec.

Contrairement aux exceptions cachées de C# ou Python, la signature de la fonction **affiche clairement** qu'elle peut échouer, et l'appelant est obligé de gérer ce cas.

```rust
use std::fs;
use std::io;

// L'opérateur `?` déballe Ok(v), ou retourne immédiatement Err(e) de la fonction !
fn lire_configuration(chemin: &str) -> Result<String, io::Error> {
    let contenu = fs::read_to_string(chemin)?;
    Ok(contenu.trim().to_string())
}

fn main() {
    match lire_configuration("config.toml") {
        Ok(cfg) => println!("Configuration chargée :\n{cfg}"),
        Err(e) => eprintln!("Impossible de lire la config : {e}"),
    }
}
```

> [!warning] Quand éviter `.unwrap()` et `.expect()` ?
> `.unwrap()` et `.expect("message")` extraient la valeur de `Option`/`Result`, mais **font planter immédiatement tout le programme (`panic!`)** en cas de `None` ou `Err`.
> - **À éviter absolument** dans du code serveur/production sur des entrées utilisateur, fichiers ou réseau.
> - **Acceptables** dans les tests unitaires, les prototypes rapides, ou quand un invariant mathématique garantit à 100 % que l'erreur est impossible (ex. compiler une regex constante déjà vérifiée).

---

## 3. Erreurs professionnelles : `thiserror` et `anyhow`

Dans un vrai projet, une fonction peut rencontrer plusieurs types d'erreurs (IO, SQL, parsing JSON). Deux *crates* incontournables dominent l'écosystème :

- **`thiserror`** (idéal pour les **bibliothèques** et erreurs métier typées) : génère automatiquement le trait `std::error::Error` et les conversions `From` sur ton propre `enum`.
- **`anyhow`** (idéal pour les **applications/CLI**) : fournit un type `anyhow::Result<T>` qui accepte n'importe quelle erreur avec `.context("...")` pour enrichir les messages.

```rust
use thiserror::Error;

#[derive(Debug, Error)]
enum ErreurMetier {
    #[error("Utilisateur #{0} introuvable")]
    UtilisateurIntrouvable(u32),

    #[error("Erreur de lecture fichier : {0}")]
    Io(#[from] std::io::Error), // Conversion automatique avec `?` !
}

fn charger_profil(id: u32) -> Result<String, ErreurMetier> {
    if id == 0 {
        return Err(ErreurMetier::UtilisateurIntrouvable(id));
    }
    let contenu = std::fs::read_to_string(format!("profil_{id}.txt"))?;
    Ok(contenu)
}
```

> [!tip] Règle d'or de la communauté Rust
> Utilise **`thiserror`** quand l'appelant doit pouvoir réagir différemment selon le type d'erreur (ex. renvoyer HTTP `404` vs `500`), et **`anyhow`** quand tu veux simplement propager et journaliser l'erreur dans un binaire ou un script.

---

> [!nav] Continuer la lecture
> [[05 - Rust - Structs et Enums|← Structs et Enums]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[07 - Rust - Traits et Génériques|Traits et Génériques →]]
