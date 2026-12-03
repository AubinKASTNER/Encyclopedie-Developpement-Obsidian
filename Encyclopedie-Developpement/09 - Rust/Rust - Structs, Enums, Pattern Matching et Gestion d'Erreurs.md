---
langage: Rust
categorie: Modélisation & Erreurs
niveau: Intermédiaire
tags:
  - rust
  - structs
  - enums
  - pattern-matching
  - option
  - result
  - erreurs
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[Rust - Ownership, Borrowing et Lifetimes|← Ownership]] [[Rust - Traits, Génériques, Collections et Itérateurs|Traits & Collections →]]

# 🦀 Rust — Structs, Enums, Pattern Matching et Gestion d'Erreurs

> [!info] Pourquoi du comment
> Rust ne propose **ni classes avec héritage**, **ni valeur `null`**, **ni exceptions `try/catch`**. Cela peut surprendre quand on vient de [[00 - Index C♯|C#]], [[00 - Index PHP|PHP]] ou [[00 - Index Python|Python]] !
>
> À la place, Rust s'appuie sur des outils issus de la programmation fonctionnelle qui rendent les états invalides impossibles à représenter : les **`struct`**, les **`enum` algébriques**, le **`match` exhaustif**, **`Option<T>`** et **`Result<T, E>`**.

---

## 1. `struct` et blocs `impl`

En Rust, on sépare les **données** (déclarées dans `struct`) du **comportement** (déclaré dans un ou plusieurs blocs `impl`).

```rust
// #[derive(...)] génère automatiquement des implémentations courantes à la compilation
#[derive(Debug, Clone, PartialEq)]
struct Utilisateur {
    id: u32,
    nom: String,
    email: String,
    actif: bool,
}

impl Utilisateur {
    // Fonction associée (pas de `self`) : joue le rôle de constructeur (convention `new`)
    fn new(id: u32, nom: &str, email: &str) -> Self {
        Self {
            id,
            nom: nom.to_string(),
            email: email.to_string(),
            actif: true,
        }
    }

    // Méthode en lecture seule : emprunte `&self`
    fn afficher(&self) {
        println!("[#{}] {} <{}> (actif: {})", self.id, self.nom, self.email, self.actif);
    }

    // Méthode qui modifie l'état : emprunte `&mut self`
    fn desactiver(&mut self) {
        self.actif = false;
    }

    // Méthode qui consomme l'instance : prend `self` par valeur
    fn convertir_en_email(self) -> String {
        self.email
    }
}

fn main() {
    let mut alice = Utilisateur::new(1, "Alice", "alice@exemple.fr");
    alice.afficher();
    alice.desactiver();
    println!("Debug : {alice:?}"); // Possible grâce à #[derive(Debug)]

    let email = alice.convertir_en_email();
    // alice.afficher(); // ❌ Erreur : alice a été consommé par convertir_en_email
    println!("Email récupéré : {email}");
}
```

Il existe aussi les *tuple structs* (`struct CouleurRgb(u8, u8, u8);`) très utiles pour le pattern *Newtype* (éviter de confondre un `UserId(u64)` avec un `ProductId(u64)`).

---

## 2. Les `enum` algébriques et le `match` exhaustif

En C++ ou C#, une `enum` est une simple liste d'entiers nommés. En Rust, chaque variante d'une `enum` peut **transporter ses propres données de types différents** !

Associées au mot-clé `match`, elles forment un système d'aiguillage **exhaustif** : si tu ajoutes une variante et oublies de la traiter dans un `match`, ton code **ne compile plus**.

```rust
enum EvenementReseau {
    Deconnexion,                             // Aucune donnée
    Message(String),                         // Tuple de données
    RequeteHttp { methode: String, code: u16 }, // Champs nommés
}

fn traiter_evenement(evt: EvenementReseau) {
    match evt {
        EvenementReseau::Deconnexion => println!("Client déconnecté."),
        EvenementReseau::Message(texte) => println!("Message reçu : {texte}"),
        EvenementReseau::RequeteHttp { methode, code: 200..=299 } => {
            println!("Succès HTTP {methode} !");
        }
        EvenementReseau::RequeteHttp { methode, code } => {
            println!("Erreur HTTP {methode} (code {code})");
        }
    }
}
```

### `if let` et `let ... else` pour les cas simples

Quand une seule variante t'intéresse, écrire un `match` complet avec `_ => ()` est verbeux. Rust offre deux raccourcis très propres :

```rust
fn main() {
    let config_port: Option<u16> = Some(8080);

    // 1. if let : exécute le bloc uniquement si le motif correspond
    if let Some(port) = config_port {
        println!("Écoute sur le port {port}");
    }

    // 2. let ... else (Rust 1.65+) : parfait pour le retour anticipé (guard clause)
    let Some(port) = config_port else {
        println!("Aucun port configuré !");
        return;
    };
    println!("Démarrage confirmé sur {port}");
}
```

---

## 3. Pas de `null` : le type `Option<T>`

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

## 4. Gestion d'erreurs robuste : `Result<T, E>` et opérateur `?`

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

## 5. Erreurs professionnelles : `thiserror` et `anyhow`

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

## 🔗 Liens connexes

- [[00 - Index Rust|Index Rust]]
- [[00 - Accueil]]
- [[Rust - Ownership, Borrowing et Lifetimes]]
- [[Rust - Traits, Génériques, Collections et Itérateurs]]
- [[Rust - Connexion Base de Données et API Web (SQLx et Axum)]]

> [!nav] Continuer la lecture
> [[Rust - Ownership, Borrowing et Lifetimes|← Ownership]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[Rust - Traits, Génériques, Collections et Itérateurs|Traits & Collections →]]
