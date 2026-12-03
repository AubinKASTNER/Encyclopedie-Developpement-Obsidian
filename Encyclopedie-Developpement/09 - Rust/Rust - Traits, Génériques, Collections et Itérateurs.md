---
langage: Rust
categorie: Abstraction & Collections
niveau: Intermédiaire
tags:
  - rust
  - traits
  - generiques
  - collections
  - iterateurs
  - closures
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs|← Structs & Erreurs]] [[Rust - Connexion Base de Données et API Web (SQLx et Axum)|BDD & API Web →]]

# 🦀 Rust — Traits, Génériques, Collections et Itérateurs

> [!info] Pourquoi du comment
> Sans héritage de classes, comment Rust permet-il d'écrire du code réutilisable, polymorphe et expressif sans sacrifier les performances ?
>
> Sa réponse tient en trois mécanismes qui travaillent main dans la main : les **Génériques** (`<T>`), les **Traits** (sortes d'interfaces surpuissantes héritées de Haskell et C#) et les **Itérateurs *zero-cost*** qui se compilent en boucles machine aussi rapides qu'un `for` écrit à la main en C.

---

## 1. Collections standard (`Vec`, `HashMap`, `HashSet`, `String`)

Contrairement aux tableaux fixes `[T; N]` sur la pile, les collections de la bibliothèque standard sont allouées sur le **tas** et grandissent dynamiquement.

### `Vec<T>` (équivalent de `List<T>` en C# ou `std::vector` en C++)

```rust
fn main() {
    let mut notes: Vec<f64> = vec![12.5, 15.0, 18.0];
    notes.push(14.5);

    // Accès sécurisé avec .get() -> renvoie Option<&f64> (ne panique jamais !)
    match notes.get(10) {
        Some(note) => println!("Note #10 : {note}"),
        None => println!("Indice hors limites géré proprement."),
    }

    // Parcours mutable pour bonifier chaque note
    for note in &mut notes {
        *note += 0.5;
    }
    println!("Notes bonifiées : {notes:?}");
}
```

### `HashMap<K, V>` et `HashSet<T>`

```rust
use std::collections::{HashMap, HashSet};

fn main() {
    // Dictionnaire clé -> valeur (comme Dictionary<K,V> en C# ou dict en Python)
    let mut stocks: HashMap<&str, u32> = HashMap::new();
    stocks.insert("Clavier", 12);
    stocks.insert("Souris", 25);

    // API entry() : insérer seulement si la clé n'existe pas, ou mettre à jour
    *stocks.entry("Écran").or_insert(0) += 5;

    if let Some(qte) = stocks.get("Clavier") {
        println!("Claviers en stock : {qte}");
    }

    // Ensemble sans doublons (HashSet)
    let mut tags: HashSet<&str> = HashSet::from(["rust", "backend", "rust"]);
    tags.insert("sql");
    println!("Tags uniques : {tags:?}");
}
```

### `String` vs `&str` : la distinction indispensable

- **`String`** : chaîne **possédée**, mutable, allouée sur le tas (comme `std::string`).
- **`&str`** : vue (**slice**) immuable sur du texte UTF-8 stocké ailleurs (littéral dans le binaire, ou portion d'une `String`).

> [!warning] Point de vigilance : pas d'indexation `s[0]` sur une `String`
> En Rust, les chaînes sont toujours encodées en **UTF-8**. Un caractère comme `'é'` prend 2 octets et `'🦀'` en prend 4. Accéder au premier octet `s[0]` couperait un caractère en deux ! Pour parcourir les caractères Unicode, utilise `.chars()`.

---

## 2. Génériques (`<T>`) : zéro duplication, zéro surcoût

Comme les génériques de [[00 - Index C♯|C#]] ou les templates de [[00 - Index C++|C++]], les génériques permettent d'écrire une fonction ou une structure valable pour plusieurs types.

À la compilation, Rust effectue une **monomorphisation** : il génère une version machine spécialisée pour chaque type concret utilisé (`i32`, `f64`, etc.). Résultat : **aucun coût à l'exécution**.

```rust
// T doit implémenter PartialOrd pour pouvoir comparer avec `>`
fn maximum<T: PartialOrd>(tranche: &[T]) -> Option<&T> {
    let mut plus_grand = tranche.first()?;
    for element in tranche {
        if element > plus_grand {
            plus_grand = element;
        }
    }
    Some(plus_grand)
}

fn main() {
    let entiers = [4, 19, 7, 42, 12];
    let mots = ["go", "rust", "python"];
    println!("Max entier : {:?}", maximum(&entiers)); // Some(42)
    println!("Max mot : {:?}", maximum(&mots));       // Some("rust")
}
```

---

## 3. Les Traits : le polymorphisme à la Rust

Un **Trait** définit un comportement partagé par plusieurs types (très proche d'une `interface` en [[00 - Index C♯|C#]]). Particularité puissante : tu peux implémenter tes propres traits sur des types existants (même `i32` ou `String`), et fournir des méthodes par défaut.

```rust
trait Facturable {
    fn montant_ht(&self) -> f64;

    // Implémentation par défaut réutilisable par tous les types
    fn montant_ttc(&self, taux_tva: f64) -> f64 {
        self.montant_ht() * (1.0 + taux_tva)
    }
}

struct Produit {
    nom: String,
    prix: f64,
}

struct Abonnement {
    mois: u32,
    tarif_mensuel: f64,
}

impl Facturable for Produit {
    fn montant_ht(&self) -> f64 {
        self.prix
    }
}

impl Facturable for Abonnement {
    fn montant_ht(&self) -> f64 {
        f64::from(self.mois) * self.tarif_mensuel
    }
}
```

### Dispatch statique (`impl Trait` / `where`) vs Dispatch dynamique (`Box<dyn Trait>`)

```rust
// 1. Dispatch STATIQUE (recommandé par défaut) : résolu à la compilation, ultra rapide
fn imprimer_facture(element: &impl Facturable) {
    println!("Total TTC : {:.2} €", element.montant_ttc(0.20));
}

// Syntaxe `where` pour des contraintes lisibles quand il y a plusieurs traits
fn afficher_et_facturer<T>(item: &T)
where
    T: Facturable + std::fmt::Debug,
{
    println!("{item:?} -> {:.2} €", item.montant_ttc(0.20));
}

// 2. Dispatch DYNAMIQUE (`dyn Trait`) : indispensable pour stocker des types
// différents dans une MÊME collection (vtable à l'exécution, comme en C#/C++)
fn total_panier(panier: &[Box<dyn Facturable>]) -> f64 {
    panier.iter().map(|item| item.montant_ttc(0.20)).sum()
}
```

> [!info] Quand utiliser `impl Trait` vs `dyn Trait` ?
> - **`impl Trait` / `<T: Trait>`** : choix par défaut. Zéro coût d'indirection, *inlining* maximal.
> - **`Box<dyn Trait>` ou `&dyn Trait`** : quand tu as besoin d'une liste hétérogène (ex. un panier contenant à la fois des `Produit` et des `Abonnement`) ou d'un système de plugins.

---

## 4. Closures (`|x| ...`) et Itérateurs *zero-cost*

Une **closure** est une fonction anonyme capable de capturer les variables de son environnement (comme une lambda `x => x * 2` en C# ou `lambda x: x * 2` en Python). Selon comment elle capture son environnement, Rust lui attribue automatiquement un des trois traits :
- **`Fn`** : emprunte les variables en lecture (`&T`), appelable plusieurs fois.
- **`FnMut`** : emprunte en écriture (`&mut T`), peut modifier son contexte.
- **`FnOnce`** : prend possession (`T`, *move*), appelable une seule fois.

Associées aux **itérateurs**, les closures permettent d'écrire des pipelines de transformation déclaratifs et lisibles, qui sont **paresseux** (*lazy* : rien ne s'exécute tant qu'un consommateur comme `.collect()`, `.sum()` ou `.for_each()` n'est pas appelé).

```rust
#[derive(Debug)]
struct Etudiant {
    nom: String,
    moyenne: f64,
}

fn main() {
    let promo = vec![
        Etudiant { nom: "Alice".into(), moyenne: 16.5 },
        Etudiant { nom: "Bob".into(), moyenne: 9.0 },
        Etudiant { nom: "Chloé".into(), moyenne: 14.0 },
        Etudiant { nom: "David".into(), moyenne: 18.0 },
    ];

    let seuil = 12.0; // Variable capturée par la closure

    // Pipeline d'itérateurs : filtrer -> transformer -> collecter
    let mentions: Vec<String> = promo
        .iter()                              // Emprunte chaque &Etudiant
        .filter(|e| e.moyenne >= seuil)      // Garde uniquement moyenne >= 12
        .map(|e| format!("{} ({:.1})", e.nom, e.moyenne))
        .collect();                          // Consomme l'itérateur dans un Vec

    println!("Étudiants avec mention : {mentions:?}");

    // Calcul direct sans allocation intermédiaire
    let somme_admis: f64 = promo
        .iter()
        .filter(|e| e.moyenne >= 10.0)
        .map(|e| e.moyenne)
        .sum();
    println!("Somme des moyennes admises : {somme_admis:.1}");
}
```

> [!tip] `.iter()` vs `.iter_mut()` vs `.into_iter()`
> - `.iter()` produit des références immuables `&T` (la collection reste utilisable après).
> - `.iter_mut()` produit des références mutables `&mut T` (modification sur place).
> - `.into_iter()` **consomme** la collection et produit des valeurs possédées `T` (elle n'est plus utilisable ensuite).

---

## 🔗 Liens connexes

- [[00 - Index Rust|Index Rust]]
- [[00 - Accueil]]
- [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]]
- [[Rust - Connexion Base de Données et API Web (SQLx et Axum)]]
- [[00 - Index C♯|Index C♯]]

> [!nav] Continuer la lecture
> [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs|← Structs & Erreurs]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[Rust - Connexion Base de Données et API Web (SQLx et Axum)|BDD & API Web →]]
