---
langage: Rust
categorie: Mémoire & Sûreté
niveau: Intermédiaire
tags:
  - rust
  - ownership
  - borrowing
  - lifetimes
  - memoire
  - slices
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[Rust - Bases, Variables, Conditions et Boucles|← Bases]] [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs|Structs & Erreurs →]]

# 🦀 Rust — Ownership, Borrowing et Lifetimes

> [!info] Pourquoi du comment
> C'est **la** fiche la plus importante de Rust. Dans les autres langages, la gestion de la mémoire suit deux voies opposées :
> - **Manuelle** ([[00 - Index C++|C++]]) : rapide, mais un oubli de `delete` crée une fuite mémoire, et un double `delete` ou un pointeur pendant (*dangling pointer*) provoque un crash ou une faille de sécurité.
> - **Ramasse-miettes / Garbage Collector** ([[00 - Index C♯|C#]], [[00 - Index Python|Python]], [[00 - Index Go|Go]]) : confortable, mais consomme plus de RAM et déclenche des pauses.
>
> Rust invente une **troisième voie** : l'**Ownership** (propriété). Le compilateur trace exactement *qui possède quelle donnée* et insère automatiquement sa libération dès que le propriétaire sort de portée — coût nul à l'exécution, zéro bug mémoire !

---

## 1. Pile (*Stack*) vs Tas (*Heap*)

Pour comprendre l'Ownership, il faut visualiser les deux zones mémoire de ton programme (notion déjà rencontrée dans [[C++ - Fonctions, Références et Pointeurs]]) :

- **La Pile (*Stack*)** : ultra rapide (LIFO). Elle stocke les données de **taille fixe et connue à la compilation** (`i32`, `f64`, `bool`, tableaux `[i32; 4]`, références).
- **Le Tas (*Heap*)** : plus souple mais plus lent. Il stocke les données de **taille dynamique** (`String`, `Vec<T>`, `HashMap`). Sur la pile, on garde un petit descripteur (pointeur vers le tas, longueur, capacité).

L'Ownership sert principalement à gérer proprement les données allouées sur le **tas**.

---

## 2. Les 3 règles d'or de l'Ownership

Retiens ces trois règles simples ; tout le reste en découle :

1. Chaque valeur en Rust a **un propriétaire unique** (*owner*).
2. Il ne peut y avoir qu'**un seul propriétaire à la fois**.
3. Quand le propriétaire sort de sa portée (*scope* `{ ... }`), la valeur est automatiquement détruite (`drop`).

### *Move semantics* vs `Copy` et `Clone`

Pour les types simples sur la pile (`i32`, `bool`, `char`, `f64`), la copie est triviale et automatique : ils implémentent le trait **`Copy`**.

Pour les types alloués sur le tas (`String`, `Vec`), une assignation **déplace (*move*)** la propriété au lieu de copier les données. L'ancienne variable devient invalide !

```rust
fn main() {
    // 1. Type Copy (sur la pile) : copie automatique
    let a = 10;
    let b = a;
    println!("a = {a}, b = {b}"); // ✅ Les deux restent valides

    // 2. Type sur le tas (String) : déplacement (Move)
    let s1 = String::from("Bonjour");
    let s2 = s1; // s1 transfère la propriété à s2
    // println!("{s1}"); // ❌ Erreur : value borrowed here after move !
    println!("s2 = {s2}"); // ✅ Seul s2 possède la mémoire

    // 3. Copie profonde explicite avec .clone()
    let s3 = s2.clone(); // Alloue une nouvelle copie sur le tas
    println!("s2 = {s2}, s3 = {s3}"); // ✅ Coût mémoire explicite et assumé
}
```

> [!info] Pourquoi invalider `s1` après `let s2 = s1;` ?
> Si `s1` et `s2` pointaient tous les deux vers la même zone mémoire sur le tas, à la fin de `main()`, Rust libérerait la même adresse **deux fois** (*double free*) — une faille mémoire grave en C/C++. Avec le *Move*, seul `s2` libère la mémoire.

Le même mécanisme s'applique quand tu passes une variable à une fonction : passer une `String` par valeur **donne** la propriété à la fonction, qui la détruit à la fin. Pour juste *prêter* une donnée, on utilise l'**emprunt** (*Borrowing*).

---

## 3. L'Emprunt (*Borrowing*) : `&T` et `&mut T`

Emprunter une valeur consiste à créer une **référence** vers elle sans transférer sa propriété (comme une référence C++ `const T&` ou `T&`, mais vérifiée strictement par le *Borrow Checker*).

### Les 2 règles du *Borrow Checker*

À un instant donné, pour une même donnée, tu peux avoir **SOIT** :
- **Autant de références immuables `&T` que tu veux** (lecture partagée),
- **SOIT une seule référence mutable `&mut T`** (écriture exclusive).

Tu ne peux **jamais** avoir une référence mutable en même temps qu'une autre référence (immuable ou mutable).

```rust
fn main() {
    let mut message = String::from("Salut");

    // Emprunt immuable (&String) : lecture seule
    let taille = calculer_taille(&message);
    println!("'{message}' contient {taille} octets"); // ✅ message est toujours valide !

    // Emprunt mutable (&mut String) : modification en place
    ajouter_exclamation(&mut message);
    println!("Modifié : {message}");
}

fn calculer_taille(texte: &String) -> usize {
    texte.len()
} // `texte` sort de portée, mais comme il ne possède pas la String, rien n'est libéré

fn ajouter_exclamation(texte: &mut String) {
    texte.push_str(" !");
}
```

> [!info] Pourquoi interdire `&T` et `&mut T` en même temps ?
> Imagine que tu parcoures un `Vec` (lecture) pendant qu'une autre référence le modifie et réalloue sa mémoire ailleurs : ton premier pointeur pointerait dans le vide ! Cette règle unique élimine à la fois les **invalidations d'itérateurs** et les **data races** en programmation concurrente.

### Erreur fréquente du Borrow Checker (et comment la corriger)

```rust
fn main() {
    let mut nom = String::from("Rust");

    let r1 = &nom; // Emprunt immuable
    let r2 = &nom; // ✅ Plusieurs lectures simultanées autorisées
    println!("{r1} et {r2}");
    // Grâce au NLL (Non-Lexical Lifetimes), r1 et r2 ne sont plus utilisées après cette ligne !

    let r3 = &mut nom; // ✅ Autorisé ici car r1 et r2 ont fini leur vie
    r3.push_str(" 2024");
    println!("{r3}");
}
```

Si tu avais essayé d'afficher `r1` *après* avoir créé `r3`, le compilateur aurait refusé avec le message classique : `cannot borrow nom as mutable because it is also borrowed as immutable`.

---

## 4. Les Slices : `&str` et `&[T]`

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

## 5. Les Lifetimes (`'a`) : garantir qu'aucune référence ne pointe dans le vide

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

### Lifetimes dans une `struct` et `'static`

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

## 🔗 Liens connexes

- [[00 - Index Rust|Index Rust]]
- [[00 - Accueil]]
- [[Rust - Bases, Variables, Conditions et Boucles]]
- [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]]
- [[C++ - Fonctions, Références et Pointeurs]]

> [!nav] Continuer la lecture
> [[Rust - Bases, Variables, Conditions et Boucles|← Bases]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs|Structs & Erreurs →]]
