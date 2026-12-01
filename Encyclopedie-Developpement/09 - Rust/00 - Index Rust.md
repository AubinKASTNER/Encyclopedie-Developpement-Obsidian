---
langage: Rust
categorie: Index
niveau: Fondamental
tags:
  - rust
  - index
  - systeme
  - memoire
  - backend
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🦀 Index — Rust

> [!info] Pourquoi du comment
> **Rust** est un langage compilé en code machine natif, conçu pour offrir les performances de **[[00 - Index C++|C++]]** tout en éliminant à la compilation les bugs mémoire les plus dangereux (pointeurs nuls, fuites, débordements, *data races*), **sans ramasse-miettes** (*garbage collector*).
>
> Là où C# ou Python paient un coût à l'exécution pour gérer la mémoire automatiquement, Rust confie cette vérification au compilateur via un système unique : l'**Ownership** et le **Borrow Checker**. Si ton code compile, toute une catégorie de plantages en production est déjà éliminée.

---

## 🗺️ Parcours des fiches Rust

1. [[Rust - Bases, Variables, Conditions et Boucles]] — Philosophie de Rust, outillage `cargo`, immuabilité par défaut (`let` vs `let mut`), *shadowing*, types scalaires et composés, expressions `if`, boucles (`loop`, `while`, `for`) et fonctions à retour implicite.
2. [[Rust - Ownership, Borrowing et Lifetimes]] — Le cœur du langage : pile (*stack*) vs tas (*heap*), les 3 règles d'Ownership, *Move* vs `Copy`/`Clone`, références immuables `&T` et mutables `&mut T`, slices (`&str`, `&[T]`) et durées de vie (*Lifetimes* `'a`).
3. [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]] — Modélisation avec `struct`, `impl` et `enum` algébriques, filtrage exhaustif `match`, absence de `null` remplacée par `Option<T>`, gestion explicite des erreurs avec `Result<T, E>`, opérateur `?`, `thiserror` et `anyhow`.
4. [[Rust - Traits, Génériques, Collections et Itérateurs]] — Collections standard (`Vec`, `HashMap`, `HashSet`, `String`), génériques `<T>`, **Traits** (statiques et dynamiques `dyn Trait`), closures et chaînes d'itérateurs *zero-cost*.
5. [[Rust - Connexion Base de Données et API Web (SQLx et Axum)]] — Écosystème backend moderne : `Cargo.toml`, requêtes SQL paramétrées et typées avec **SQLx** (PostgreSQL / SQLite), transactions, sérialisation JSON avec **Serde** et API REST avec **Axum**.
6. [[Rust - Concurrence, Asynchrone et Concepts Avancés]] — Threads OS, canaux `mpsc`, `Arc<Mutex<T>>`, `Send`/`Sync`, programmation asynchrone avec **Tokio** (`async`/`await`, `join!`, `select!`), pointeurs intelligents (`Box`, `Rc`, `RefCell`), aperçu des macros, `unsafe` et tests unitaires.

---

## 🧭 Quand choisir Rust ? (Parallèles avec tes langages BTS)

| Critère | [[00 - Index C++|C++]] | [[00 - Index C♯|C#]] / [[00 - Index Python|Python]] | **Rust** |
| :--- | :--- | :--- | :--- |
| **Gestion mémoire** | Manuelle (`new`/`delete`, RAII) | Automatique (*Garbage Collector*) | Automatique à la compilation (*Ownership*) |
| **Pointeur `null`** | `nullptr` (crash possible) | `null` / `None` (`NullReferenceException`) | Aucun `null` : type `Option<T>` obligatoire |
| **Performance brute** | Maximale (code natif) | Moyenne à très bonne (runtime) | Maximale (comparable au C/C++) |
| **Courbe d'apprentissage** | Raide (pièges subtils à l'exécution) | Progressive | Exigeante au début (compilateur strict) |
| **Cas d'usage typiques** | Jeux, moteurs, embarqué | Apps métier, web, scripts, IA | Systèmes, CLI, API haute perf, WebAssembly |

> [!tip] Approche conseillée pour progresser
> Ne lutte pas contre le compilateur `rustc` : lis toujours ses messages d'erreur jusqu'au bout. Il explique précisément *pourquoi* une règle est violée et propose souvent la correction exacte, complétée par `cargo clippy` qui joue le rôle de mentor de bonnes pratiques.

---

## 🔗 Liens connexes

- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index C++|Index C++]] *(gestion mémoire bas niveau, références et pointeurs)*
- [[00 - Index Go|Index Go]] *(autre langage moderne compilé pour le backend et le cloud)*
- [[JSON - Sérialisation Multi-Langages et API REST]]
