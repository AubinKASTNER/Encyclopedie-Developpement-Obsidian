---
langage: Rust
categorie: Fondamentaux
niveau: Fondamental
tags:
  - rust
  - conditions
  - boucles
  - fonctions
  - expressions
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[01 - Rust - Bases|← Bases]] [[03 - Rust - Ownership|Ownership →]]

# 🦀 Rust — Conditions, Boucles et Fonctions

> [!info] Pourquoi du comment
> En Rust, presque tout est une **expression** qui produit une valeur : un bloc `if/else`, une boucle `loop` avec `break`, ou encore la dernière ligne d'une fonction. Ce design rend le code plus concis, évite les variables temporaires mutables et rend les retours de fonctions limpides.

---

## 1. Conditions : `if` est une expression !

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

## 2. Les trois boucles : `loop`, `while`, `for`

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

## 3. Fonctions : instructions vs expressions et retour implicite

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

> [!nav] Continuer la lecture
> [[01 - Rust - Bases|← Bases]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[03 - Rust - Ownership|Ownership →]]
