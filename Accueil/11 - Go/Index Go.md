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
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[Index C♯|C#]] [[Index VB.NET|VB.NET]] [[Index C++|C++]] [[Index Python|Python]] [[Index PHP|PHP]] [[Index JavaScript|JavaScript]] [[Index HTML & CSS|HTML & CSS]] [[Index SQL|SQL]] [[Index Rust|Rust]] [[Index TypeScript|TypeScript]] [[Index Go|Go]] [[Index JSON|JSON]] [[Index YAML|YAML]] [[Index XML|XML]] [[Index Diagrammes|Diagrammes]] [[Index Linux|Linux]] [[Index Docker|Docker]] [[Index Apache|Apache]]

# 🐹 Index — Go (Golang)

> [!info] Pourquoi du comment
> **Go** (souvent appelé *Golang*) a été conçu chez Google par des légendes de l'informatique (Ken Thompson, Rob Pike, Robert Griesemer) avec un objectif clair : **la simplicité radicale à grande échelle**.
>
> Là où [[Index C++|C++]] et [[Index Rust|Rust]] misent sur une richesse syntaxique extrême, Go n'a que **25 mots-clés**, compile en quelques millisecondes en un **binaire autonome unique** (zéro dépendance à installer sur le serveur) et intègre nativement une **concurrence légère** (*goroutines* et *channels*). C'est le langage derrière Docker, Kubernetes, Terraform et une immense part des backends cloud modernes.

---

## 🗺️ Parcours des fiches Go

1. [[Go - Bases, Variables, Conditions, Boucles et Fonctions]] — Philosophie Go (`go mod`, `gofmt`), `var` vs `:=`, constantes & `iota`, *zero values*, `if` avec initialisation, `switch` moderne, la boucle unique `for` (classique, `while`, `range`), retours multiples, `defer`, gestion d'erreurs idiomatique et `panic`/`recover`.
2. [[Go - Tableaux, Slices, Maps, Pointeurs et Structs]] — Tableaux fixes `[N]T` vs **Slices** dynamiques (`len`, `cap`, `append`, piège du partage mémoire), **Maps**, pointeurs simples (`*T`, `&x`), `struct` et tags JSON, méthodes (*value* vs *pointer receiver*) et composition par *embedding*.
3. [[Go - Interfaces, Génériques et Architecture par Packages]] — **Interfaces implicites** (*duck typing* statique sans `implements`), interfaces clés (`error`, `fmt.Stringer`, `io.Reader`/`Writer`), `any`, *type assertions* et *type switch*, **Génériques** (Go 1.18+), visibilité par Majuscule/minuscule et architecture `cmd/` / `internal/`.
4. [[Go - Connexion Base de Données (database-sql et pgx)]] — Package standard `database/sql` avec PostgreSQL (`pgx`) et MySQL, configuration du pool, requêtes paramétrées anti-injection SQL, `QueryContext`/`QueryRowContext`/`ExecContext`, valeurs nulles et transactions atomiques (`BeginTx`, `defer tx.Rollback()`).
5. [[Go - Serveurs HTTP, API REST et JSON]] — Bibliothèque standard `net/http` sans framework obligatoire, routeur moderne Go 1.22+ (`"GET /api/users/{id}"`), encodage/décodage JSON (`encoding/json`), middlewares chaînés, timeouts serveur et arrêt propre (*Graceful Shutdown*).
6. [[Go - Concurrence (Goroutines, Channels) et Tests]] — Modèle CSP, **Goroutines**, **Channels** (bufferisés ou non), `select` avec timeout, `sync.WaitGroup` / `Mutex` / `Once`, pattern *Worker Pool*, annulation via `context`, tests natifs (*table-driven tests*), benchmarks et détecteur `-race`.

---

## 🧭 Quand choisir Go ? (Parallèles avec tes langages BTS)

| Critère | [[Index Python|Python]] / [[Index PHP|PHP]] | [[Index Rust|Rust]] | **Go** |
| :--- | :--- | :--- | :--- |
| **Prise en main** | Très rapide | Exigeante (Borrow Checker) | Très rapide (25 mots-clés !) |
| **Déploiement** | Interpréteur + dépendances | Binaire natif unique | Binaire natif unique (compilation instantanée) |
| **Mémoire** | Garbage Collector | Ownership (sans GC) | Garbage Collector à très faible latence |
| **Concurrence** | Complexe (GIL, async) | Très puissante (Tokio / threads) | Native et ultra simple (goroutines) |
| **Cas d'usage typiques** | Web, scripts, data, IA | Systèmes, perf critique, CLI | API REST, microservices, DevOps, CLI |

> [!tip] La devise Go : *Clear is better than clever*
> En Go, on évite la « magie » et les raccourcis trop malins. Un code Go idiomatique est volontairement simple, explicite et lisible par n'importe quel membre d'une équipe dès le premier jour.

---

## 🔗 Liens connexes

- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[Index Rust]] *(autre langage moderne compilé)*
- [[Index C♯]] *(langage backend typé avec Garbage Collector)*
- [[JSON - Sérialisation Multi-Langages et API REST]]
