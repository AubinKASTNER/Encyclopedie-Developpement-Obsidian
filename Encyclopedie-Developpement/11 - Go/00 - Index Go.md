---
langage: Go
categorie: Index
niveau: Fondamental
tags:
  - go
  - golang
  - index
  - backend
  - cloud
  - concurrence
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🐹 Index — Go (Golang)

> [!info] Pourquoi du comment
> **Go** (souvent appelé *Golang*) a été conçu chez Google par des légendes de l'informatique (Ken Thompson, Rob Pike, Robert Griesemer) avec un objectif clair : **la simplicité radicale à grande échelle**.
>
> Là où [[00 - Index C++|C++]] et [[00 - Index Rust|Rust]] misent sur une richesse syntaxique extrême, Go n'a que **25 mots-clés**, compile en quelques millisecondes en un **binaire autonome unique** (zéro dépendance à installer sur le serveur) et intègre nativement une **concurrence légère** (*goroutines* et *channels*). C'est le langage derrière Docker, Kubernetes, Terraform et une immense part des backends cloud modernes.

---

## 🗺️ Parcours des fiches Go

1. [[01 - Go - Bases]] — Philosophie Go (`go mod`, `gofmt`), `var` vs `:=`, *zero values*, constantes et `iota`.
2. [[02 - Go - Conditions et Boucles]] — `if` avec initialisation, `switch` sans `break`, la boucle unique `for` (classique, `while`, infinie, `range`).
3. [[03 - Go - Fonctions]] — Retours multiples, `defer` (LIFO), gestion d'erreurs idiomatique (`%w`, `errors.Is`, `errors.As`), `panic` et `recover`.
4. [[04 - Go - Slices et Maps]] — Tableaux fixes `[N]T` vs **Slices** dynamiques (`len`, `cap`, `append`, partage mémoire) et **Maps** (`comma ok`).
5. [[05 - Go - Pointeurs et Structs]] — Pointeurs simples (`*T`, `&x`), `struct` et tags JSON, méthodes (*value* vs *pointer receiver*) et composition (*embedding*).
6. [[06 - Go - Interfaces]] — **Interfaces implicites** (*duck typing* statique), interfaces clés (`error`, `fmt.Stringer`, `io.Reader`/`Writer`), `any`, assertions et `type switch`.
7. [[07 - Go - Génériques]] — **Génériques** (Go 1.18+, `cmp.Ordered`, `~`), visibilité Majuscule/minuscule et architecture `cmd/` / `internal/`.
8. [[08 - Go - Base de Données]] — Package standard `database/sql` avec PostgreSQL (`pgx`) et MySQL, pool, requêtes paramétrées `*Context`, `NULL` SQL et transactions (`BeginTx`, `defer tx.Rollback()`).
9. [[09 - Go - HTTP et REST]] — Bibliothèque standard `net/http` (routeur Go 1.22+), `encoding/json`, middlewares chaînés, timeouts serveur et *Graceful Shutdown*.
10. [[10 - Go - Goroutines]] — Modèle CSP, **Goroutines**, **Channels**, `select` avec timeout, `sync.WaitGroup` / `Mutex` / `Once`, *Worker Pool* et annulation via `context`.
11. [[11 - Go - Tests]] — Tests natifs (`testing`), *Table-Driven Tests* + `t.Run`, benchmarks (`b.Loop()`) et détecteur `-race`.

---

## 🧭 Quand choisir Go ? (Parallèles avec tes langages BTS)

| Critère | [[00 - Index Python|Python]] / [[00 - Index PHP|PHP]] | [[00 - Index Rust|Rust]] | **Go** |
| :--- | :--- | :--- | :--- |
| **Prise en main** | Très rapide | Exigeante (Borrow Checker) | Très rapide (25 mots-clés !) |
| **Déploiement** | Interpréteur + dépendances | Binaire natif unique | Binaire natif unique (compilation instantanée) |
| **Mémoire** | Garbage Collector | Ownership (sans GC) | Garbage Collector à très faible latence |
| **Concurrence** | Complexe (GIL, async) | Très puissante (Tokio / threads) | Native et ultra simple (goroutines) |
| **Cas d'usage typiques** | Web, scripts, data, IA | Systèmes, perf critique, CLI | API REST, microservices, DevOps, CLI |

> [!tip] La devise Go : *Clear is better than clever*
> En Go, on évite la « magie » et les raccourcis trop malins. Un code Go idiomatique est volontairement simple, explicite et lisible par n'importe quel membre d'une équipe dès le premier jour.
