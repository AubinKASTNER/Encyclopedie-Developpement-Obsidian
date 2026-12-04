---
langage: Rust
categorie: Abstraction & Collections
niveau: Intermédiaire
tags:
  - rust
  - collections
  - iterateurs
  - closures
  - vec
  - hashmap
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[07 - Rust - Traits et Génériques|← Traits et Génériques]] [[09 - Rust - SQLx|SQLx →]]

# 🦀 Rust — Collections, Closures et Itérateurs

> [!info] Pourquoi du comment
> Contrairement aux tableaux fixes `[T; N]` sur la pile, les collections de la bibliothèque standard (`Vec`, `HashMap`, `HashSet`, `String`) sont allouées sur le **tas** et grandissent dynamiquement. Combinées aux **closures** et aux **itérateurs *zero-cost***, elles permettent des traitements expressifs qui se compilent en boucles machine aussi rapides qu'un `for` écrit à la main en C.

---

## 1. Collections standard (`Vec`, `HashMap`, `HashSet`, `String`)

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

## 2. Closures (`|x| ...`) et Itérateurs *zero-cost*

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

> [!nav] Continuer la lecture
> [[07 - Rust - Traits et Génériques|← Traits et Génériques]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[09 - Rust - SQLx|SQLx →]]
