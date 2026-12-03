---
langage: Rust
categorie: Fondamentaux
niveau: Fondamental
tags:
  - rust
  - bases
  - cargo
  - variables
  - boucles
  - conditions
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[Rust - Ownership, Borrowing et Lifetimes|Ownership →]]

# 🦀 Rust — Bases, Variables, Conditions et Boucles

> [!info] Pourquoi du comment
> Rust a été créé chez Mozilla pour résoudre un dilemme vieux de 40 ans : comment écrire des programmes aussi rapides que du **[[00 - Index C++|C++]]** sans subir les failles de sécurité mémoire (environ 70 % des vulnérabilités critiques des grands systèmes).
>
> Sa réponse repose sur trois piliers : une **sûreté mémoire vérifiée à la compilation**, un **typage statique très expressif**, et une **immuabilité par défaut** qui réduit drastiquement les effets de bord inattendus.

---

## 1. L'écosystème Cargo : ton couteau suisse

Contrairement au C++ où tu dois souvent configurer manuellement compilateur, *build system* et bibliothèques, Rust fournit un outil officiel unique appelé **Cargo**. Il joue à la fois le rôle de `dotnet` (C#), `npm` (JavaScript) et `pip` (Python).

```bash
# Créer un nouveau projet binaire (génère Cargo.toml et src/main.rs)
cargo new mon_projet
cd mon_projet

# Compiler et exécuter en mode debug (rapide à compiler)
cargo run

# Vérifier les erreurs sans produire de binaire (ultra rapide)
cargo check

# Compiler en mode optimisé pour la production (dans target/release/)
cargo build --release

# Analyser le code avec le linter officiel (conseils idiomatiques)
cargo clippy

# Formater automatiquement le code selon le standard Rust
cargo fmt
```

Un projet Rust minimal contient un fichier `Cargo.toml` (métadonnées et dépendances appelées *crates*) et un point d'entrée `src/main.rs` avec `fn main()`.

```rust
fn main() {
    // println! est une macro (repérable au point d'exclamation !)
    println!("Bonjour depuis Rust !");
}
```

---

## 2. Variables : immuables par défaut (`let`, `let mut`, `const`)

En [[00 - Index C♯|C#]], [[00 - Index Python|Python]] ou [[00 - Index PHP|PHP]], une variable est modifiable par défaut. En Rust, c'est l'inverse : **toute variable déclarée avec `let` est immuable** tant que tu n'écris pas explicitement `mut`.

> [!info] Pourquoi ce choix ?
> Quand tu lis une fonction de 50 lignes, savoir qu'une variable ne changera *jamais* de valeur allège immédiatement ta charge mentale et permet au compilateur d'optimiser davantage.

```rust
fn main() {
    let port = 8080; // Immuable par défaut (type inféré : i32)
    // port = 9090;  // ❌ Erreur de compilation : cannot assign twice to immutable variable

    let mut compteur = 0; // Explicitement mutable
    compteur += 1;

    // Constante : type OBLIGATOIRE, évaluée à la compilation, toujours en MAJUSCULES
    const MAX_CONNEXIONS: u32 = 100;

    println!("Port: {port}, Compteur: {compteur}, Max: {MAX_CONNEXIONS}");
}
```

### Le *Shadowing* (masquage de variable)

Rust permet de redéclarer une variable avec le même nom via `let`. Contrairement à `let mut`, le *shadowing* crée une **nouvelle variable** qui peut même changer de type, tout en restant immuable après la transformation.

```rust
fn main() {
    let saisie = "42"; // type &str (texte)
    let saisie: i32 = saisie.trim().parse().expect("Nombre invalide"); // type i32 !
    let saisie = saisie * 2; // Nouvelle valeur immuable : 84

    println!("Résultat : {saisie}");
}
```

---

## 3. Types scalaires et types composés

Rust est **statiquement typé** (comme C# et C++), mais son inférence de type évite d'alourdir le code. Les types entiers indiquent explicitement leur signe et leur taille en bits.

| Catégorie | Types Rust | Équivalent familier | Remarque |
| :--- | :--- | :--- | :--- |
| Entiers signés | `i8`, `i16`, `i32`, `i64`, `i128`, `isize` | `int` (`i32` par défaut) | `isize` = taille pointeur OS (32 ou 64 bits) |
| Entiers non signés | `u8`, `u16`, `u32`, `u64`, `u128`, `usize` | `uint` / `size_t` | `usize` sert à indexer les tableaux |
| Flottants | `f32`, `f64` | `float`, `double` | `f64` par défaut (précision IEEE 754) |
| Booléen | `bool` | `bool` | `true` ou `false` (1 octet) |
| Caractère | `char` | `char` (mais sur 4 octets) | Tout caractère Unicode (`'é'`, `'🦀'`) |

> [!warning] Point de vigilance : aucune conversion implicite
> En Rust, tu ne peux pas additionner un `i32` et un `f64` sans conversion explicite (`as f64`). Ce choix empêche les pertes de précision silencieuses fréquentes en C++.

### Tuples et tableaux fixes `[T; N]`

```rust
fn main() {
    // Tuple : taille fixe, types hétérogènes
    let utilisateur: (&str, u8, bool) = ("Alice", 22, true);
    let (nom, age, actif) = utilisateur; // Déstructuration (comme en Python/JS)
    println!("{nom} a {age} ans (actif: {actif}), accès index: {}", utilisateur.0);

    // Tableau fixe [Type; Taille] : alloué sur la pile, taille connue à la compilation
    let notes: [f64; 4] = [14.5, 16.0, 12.0, 18.5];
    let zeros = [0; 5]; // Raccourci : [0, 0, 0, 0, 0]

    println!("Première note : {}, taille : {}", notes[0], zeros.len());
}
```

> [!warning] Dépassement d'indice (*out of bounds*)
> Contrairement au C++ qui lit silencieusement de la mémoire invalide sur `notes[10]`, Rust vérifie les bornes à l'exécution et déclenche une panique contrôlée (`panic!`) plutôt que de corrompre la mémoire.

---

## 4. Conditions : `if` est une expression !

En Rust, `if` ne nécessite **pas de parenthèses** autour de la condition, et la condition doit être strictement un `bool` (pas de `if compteur` comme en C++ ou Python).

Surtout, **`if` renvoie une valeur** : cela remplace avantageusement l'opérateur ternaire `? :` absent de Rust.

```rust
fn main() {
    let note = 15;

    if note >= 16 {
        println!("Très bien");
    } else if note >= 10 {
        println!("Admis");
    } else {
        println!("Ajourné");
    }

    // Utilisation de if comme expression (toutes les branches doivent renvoyer le même type)
    let statut = if note >= 10 { "Validé" } else { "À rattraper" };
    println!("Statut : {statut}");
}
```

---

## 5. Les trois boucles : `loop`, `while`, `for`

Rust propose trois mots-clés dédiés, chacun ayant un rôle très précis.

### `loop` : la boucle infinie qui peut renvoyer une valeur

`loop` exprime clairement une boucle sans condition d'arrêt initiale (au lieu de `while (true)`). Mieux encore, `break valeur;` permet de renvoyer un résultat depuis la boucle !

```rust
fn main() {
    let mut tentatives = 0;

    let resultat = loop {
        tentatives += 1;
        if tentatives == 3 {
            break tentatives * 10; // Renvoie 30 hors de la boucle
        }
    };

    println!("Trouvé en {tentatives} essais -> résultat = {resultat}");
}
```

Tu peux aussi étiqueter une boucle (`'externe: loop`) pour faire un `break 'externe;` depuis une boucle imbriquée.

### `while` et `for`

```rust
fn main() {
    // 1. Boucle while classique
    let mut decompte = 3;
    while decompte > 0 {
        println!("{decompte}...");
        decompte -= 1;
    }

    // 2. Boucle for sur un intervalle (Range)
    // 0..5 exclut 5 (0, 1, 2, 3, 4) ; 0..=5 inclut 5
    for i in 0..5 {
        print!("{i} ");
    }
    println!();

    // 3. Boucle for sur une collection (sans risque d'indice invalide)
    let langages = ["C++", "Rust", "Go"];
    for (index, lang) in langages.iter().enumerate() {
        println!("{index} -> {lang}");
    }
}
```

> [!tip] Bonne pratique
> Préfère presque toujours `for` à `while` pour parcourir un tableau ou un intervalle : c'est plus lisible, plus sûr et le compilateur élimine les vérifications de bornes redondantes.

---

## 6. Fonctions : instructions vs expressions et retour implicite

En Rust, chaque paramètre et la valeur de retour (après `->`) doivent être **explicitement typés**. Cela sert de contrat clair entre l'appelant et la fonction.

Un point fondamental à maîtriser dès le premier jour : la différence entre une **instruction** (terminée par `;`, ne renvoie rien) et une **expression** (sans `;`, renvoie sa valeur). La dernière expression d'une fonction est automatiquement sa valeur de retour !

```rust
fn main() {
    let aire = calculer_aire_rectangle(5.0, 3.2);
    println!("Aire = {aire:.2} m²");
    afficher_banniere("Rust");
}

// Retour implicite : pas de point-virgule sur la dernière ligne
fn calculer_aire_rectangle(largeur: f64, hauteur: f64) -> f64 {
    largeur * hauteur
}

// Utilisation de `return` uniquement pour une sortie anticipée (early return)
fn diviser_si_non_nul(a: f64, b: f64) -> f64 {
    if b == 0.0 {
        return 0.0;
    }
    a / b
}

// Une fonction sans `->` renvoie implicitement le type unité `()` (équivalent de `void`)
fn afficher_banniere(titre: &str) {
    println!("=== {titre} ===");
}
```

> [!warning] L'erreur n°1 des débutants : le `;` en trop
> Si tu écris `largeur * hauteur;` avec un point-virgule à la fin de `calculer_aire_rectangle`, cette ligne devient une instruction qui renvoie `()` au lieu de `f64`. Le compilateur t'affichera `expected f64, found ()` et t'indiquera même de supprimer le `;`.

---

## 🔗 Liens connexes

- [[00 - Index Rust|Index Rust]]
- [[00 - Accueil]]
- [[Rust - Ownership, Borrowing et Lifetimes]]
- [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]]
- [[00 - Index C++|Index C++]]

> [!nav] Continuer la lecture
> [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[Rust - Ownership, Borrowing et Lifetimes|Ownership →]]
