---
langage: Rust
categorie: Mémoire & Sûreté
niveau: Intermédiaire
tags:
  - rust
  - slices
  - lifetimes
  - memoire
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[03 - Rust - Ownership|← Ownership]] [[05 - Rust - Structs et Enums|Structs et Enums →]]

# 🦀 Rust — Slices et Lifetimes (`'a`)

> [!info] Pourquoi du comment
> Emprunter des portions de données sans les copier (**slices**) et garantir qu'aucune référence ne survit à la donnée qu'elle pointe (**lifetimes**) sont le prolongement direct du système d'Ownership. Ils permettent d'écrire du code générique, rapide et sans *dangling pointers*.

---

## 1. Les Slices : `&str` et `&[T]`

Une **slice** est une référence vers une **portion contiguë** d'une collection, sans en prendre la propriété. Elle est composée d'un pointeur de début et d'une longueur.

```rust
fn main() {
    let phrase = String::from("Bonjour le monde");

    // Slice de chaîne : type &str
    let premier_mot: &str = &phrase[0..7]; // "Bonjour"
    let dernier_mot: &str = &phrase[11..]; // "monde"
    println!("{premier_mot} / {dernier_mot}");

    // Slice de tableau : type &[i32]
    let scores = [10, 20, 30, 40, 50];
    let milieu: &[i32] = &scores[1..4]; // [20, 30, 40]
    println!("Somme partielle : {}", somme(milieu));
}

// Accepter &[i32] fonctionne aussi bien pour un tableau [i32; N] que pour un Vec<i32> !
fn somme(tranche: &[i32]) -> i32 {
    let mut total = 0;
    for &val in tranche {
        total += val;
    }
    total
}
```

> [!tip] Bonne pratique essentielle
> Dans les paramètres de tes fonctions, préfère toujours **`&str`** plutôt que `&String`, et **`&[T]`** plutôt que `&Vec<T>`. C'est plus général (une `&String` se convertit automatiquement en `&str` par *deref coercion*) et ça accepte aussi les littéraux `"texte"`.

---

## 2. Les Lifetimes (`'a`) : garantir qu'aucune référence ne pointe dans le vide

Une **lifetime** (durée de vie) décrit la portée pendant laquelle une référence est garantie valide. La plupart du temps, Rust les déduit tout seul (c'est l'**élision des lifetimes**).

Mais quand une fonction prend **plusieurs références** en entrée et renvoie une référence en sortie, le compilateur ne peut pas deviner de *laquelle* dépend la valeur renvoyée.

```rust
// ❌ Ne compile pas sans annotation : la sortie vient-elle de x ou de y ?
// fn plus_longue(x: &str, y: &str) -> &str { ... }

// ✅ Annotation 'a : la référence retournée vivra AU MOINS aussi longtemps
// que la PLUS COURTE des deux durées de vie entre x et y.
fn plus_longue<'a>(x: &'a str, y: &'a str) -> &'a str {
    if x.len() >= y.len() {
        x
    } else {
        y
    }
}

fn main() {
    let s1 = String::from("programmation");
    let resultat;
    {
        let s2 = String::from("Rust");
        resultat = plus_longue(s1.as_str(), s2.as_str());
        println!("La plus longue : {resultat}"); // ✅ s1 et s2 vivent encore ici
    }
    // println!("{resultat}"); // ❌ Refusé ! s2 est déjà détruite à ce stade.
}
```

> [!info] Ce que `'a` fait (et ne fait PAS)
> Les annotations `'a` ne **changent jamais** combien de temps vit une variable. Elles décrivent simplement une **relation** entre les durées de vie de plusieurs références pour permettre au compilateur de vérifier qu'aucune référence pendante (*dangling reference*) n'est possible.

---

## 3. Lifetimes dans une `struct` et `'static`

Si une structure stocke une référence, elle doit déclarer une lifetime pour garantir que la structure ne survivra pas à la donnée qu'elle emprunte :

```rust
struct Extrait<'a> {
    contenu: &'a str,
}

fn main() {
    // 'static : la donnée vit pendant toute la durée du programme (stockée dans le binaire)
    let titre: &'static str = "Encyclopédie Rust";
    let e = Extrait { contenu: titre };
    println!("{}", e.contenu);
}
```

> [!warning] Piège classique des débutants
> Si le compilateur te parle de lifetime dans une `struct` et que tu ne veux pas te compliquer la vie, pose-toi la question : ta struct doit-elle *emprunter* (`&'a str`) ou *posséder* ses données (`String`) ? Dans 80 % des cas applicatifs (API, modèles métier), posséder une `String` est bien plus simple !

---

> [!nav] Continuer la lecture
> [[03 - Rust - Ownership|← Ownership]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[05 - Rust - Structs et Enums|Structs et Enums →]]
