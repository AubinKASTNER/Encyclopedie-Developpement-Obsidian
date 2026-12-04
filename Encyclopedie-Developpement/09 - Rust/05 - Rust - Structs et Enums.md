---
langage: Rust
categorie: Modélisation & Erreurs
niveau: Intermédiaire
tags:
  - rust
  - structs
  - enums
  - pattern-matching
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[04 - Rust - Lifetimes|← Lifetimes]] [[06 - Rust - Erreurs|Erreurs →]]

# 🦀 Rust — Structs, Enums et Pattern Matching

> [!info] Pourquoi du comment
> Rust ne propose **ni classes avec héritage**, **ni valeur `null`**, **ni exceptions `try/catch`**. Cela peut surprendre quand on vient de [[00 - Index C♯|C#]], [[00 - Index PHP|PHP]] ou [[00 - Index Python|Python]] !
>
> À la place, Rust s'appuie sur des outils issus de la programmation fonctionnelle qui rendent les états invalides impossibles à représenter : les **`struct`**, les **`enum` algébriques** et le **`match` exhaustif**.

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

---

## 3. `if let` et `let ... else` pour les cas simples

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

> [!nav] Continuer la lecture
> [[04 - Rust - Lifetimes|← Lifetimes]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[06 - Rust - Erreurs|Erreurs →]]
