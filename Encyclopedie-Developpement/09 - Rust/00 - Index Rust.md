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

1. [[01 - Rust - Bases]] — Philosophie de Rust, outillage `cargo`, immuabilité par défaut (`let` vs `let mut`), *shadowing*, types scalaires et composés (tuples, tableaux fixes).
2. [[02 - Rust - Conditions et Boucles]] — Expressions `if`, boucles (`loop`, `while`, `for`) et fonctions à retour implicite.
3. [[03 - Rust - Ownership]] — Pile (*stack*) vs tas (*heap*), les 3 règles d'Ownership, *Move* vs `Copy`/`Clone`, emprunts `&T` et `&mut T` (*Borrow Checker*).
4. [[04 - Rust - Lifetimes]] — Slices (`&str`, `&[T]`) et durées de vie (*Lifetimes* `'a`, structs avec lifetime, `'static`).
5. [[05 - Rust - Structs et Enums]] — Modélisation avec `struct`, blocs `impl`, `enum` algébriques, `match` exhaustif, `if let` et `let ... else`.
6. [[06 - Rust - Erreurs]] — Absence de `null` remplacée par `Option<T>`, gestion explicite avec `Result<T, E>`, opérateur `?`, `thiserror` et `anyhow`.
7. [[07 - Rust - Traits et Génériques]] — Génériques `<T>` (monomorphisation), **Traits**, dispatch statique (`impl Trait` / `where`) vs dynamique (`Box<dyn Trait>`).
8. [[08 - Rust - Collections]] — Collections standard (`Vec`, `HashMap`, `HashSet`, `String` vs `&str`), closures et chaînes d'itérateurs *zero-cost*.
9. [[09 - Rust - SQLx]] — Configuration `Cargo.toml`/`.env`, pool PostgreSQL/SQLite, CRUD paramétré et transactions atomiques avec **SQLx**.
10. [[10 - Rust - Axum]] — API REST complète avec **Axum** et **Serde**, extracteurs (`State`, `Path`, `Json`) et bonnes pratiques serveur.
11. [[11 - Rust - Concurrence]] — Threads OS (`spawn`, `move`), canaux `mpsc`, état partagé `Arc<Mutex<T>>` et traits marqueurs `Send`/`Sync`.
12. [[12 - Rust - Async]] — Programmation asynchrone avec **Tokio** (`async`/`await`, `join!`, `select!`), pointeurs intelligents (`Box`, `Rc`, `RefCell`), macros, `unsafe` et tests unitaires (`cargo test`).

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
