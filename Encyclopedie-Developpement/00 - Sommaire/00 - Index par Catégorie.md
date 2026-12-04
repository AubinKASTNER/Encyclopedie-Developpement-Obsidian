---
langage: Multi-langages
categorie: Index transversal
niveau: Tous niveaux
cssclasses:
  - dashboard
tags:
  - index
  - categories
  - comparatif
  - moc
---

> [!nav] Navigation
> **Retour :** [[00 - Accueil|Accueil]] · **Chapitres :** [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]
>
> **Catégories :** [[#1. Connexion Base de Données & Persistance|BDD]] [[#2. Bases, Variables, Conditions & Boucles|Bases]] [[#3. Fonctions, Génériques & Typage Avancé|Fonctions & Types]] [[#4. Tableaux, Collections & Algorithmique|Collections]] [[#5. POO, Traits, Interfaces & Modularité|POO & Traits]] [[#6. Concurrence, Mémoire & Asynchrone|Concurrence & Async]] [[#7. Interfaces Utilisateur (Desktop & Web)|IHM]] [[#8. Architecture Web, API REST & Frameworks|API & Web]] [[#9. Formats de Données & Configuration (JSON, YAML, XML)|JSON/YAML/XML]] [[#10. Sécurité, Auth & Administration|Sécurité]] [[#11. Tests Unitaires, Documentation & CI/CD|Tests & CI]] [[#12. Diagrammes, Conception UML & Merise|Diagrammes]] [[#13. Système Linux, Docker, Apache, Git & DevOps|Linux, Docker, Apache & Git]]

# Index Transversal par Catégorie

> [!info] Pourquoi cet index ?
> En développement, les **concepts fondamentaux restent les mêmes** d'un langage à l'autre : seule la syntaxe et l'écosystème changent. Cet index regroupe les **194 fiches atomiques** par **thème technique** pour comparer facilement les 19 chapitres.

---

## 1. Connexion Base de Données & Persistance

| Langage / Techno | Mécanisme principal | Fiche détaillée |
| :--- | :--- | :--- |
| **PHP** | `PDO` (recommandé, requêtes préparées) & `mysqli` | [[06 - PHP - PDO\|PHP — PDO]] |
| **C#** | `ADO.NET` (`SqlConnection`, `SqlCommand`, `SqlDataReader`) | [[13 - C♯ - ADO.NET\|C# — ADO.NET]] |
| **VB.NET** | `ADO.NET` mode déconnecté (`SqlDataAdapter`, `DataSet`) & connecté | [[08 - VB.NET - ADO.NET\|VB.NET — ADO.NET]] |
| **Python** | Fichiers JSON (`json`), `.env` et base locale `sqlite3` | [[12 - Python - Fichiers et JSON\|Fichiers & JSON]] · [[14 - Python - SQLite\|SQLite]] |
| **Rust** | `SQLx` (pool async, requêtes paramétrées vérifiées) | [[09 - Rust - SQLx\|Rust — SQLx]] |
| **TypeScript** | ORM `Prisma` (100 % typé) & driver `pg` (PostgreSQL) | [[09 - TS - Prisma\|TS — Prisma]] |
| **Go** | Package standard `database/sql`, pools, `pgx`, `BeginTx` | [[08 - Go - Base de Données\|Go — Base de Données]] |
| **JSON / SQL** | Colonnes `JSON` / `JSONB` + index GIN (PostgreSQL) | [[06 - JSON - JWT et JSONB\|JSON — JWT & JSONB]] |
| **SQL** | Modélisation Merise, DDL, DQL, DML, Transactions ACID | [[00 - Index SQL\|Index SQL]] |

> [!tip] Règle d'or transversale (tous langages confondus)
> **Ne concatène JAMAIS une saisie utilisateur dans une requête SQL.** Utilise toujours des **requêtes préparées / paramétrées** (`PDO::prepare`, `SqlParameter`, `sqlx::query`, `pg` `$1`, `database/sql`, Prisma).

---

## 2. Bases, Variables, Conditions & Boucles

- **C#** : [[01 - C♯ - Bases|Bases]] · [[02 - C♯ - Console|Console]] · [[03 - C♯ - Conditions|Conditions]] · [[04 - C♯ - Boucles|Boucles]]
- **VB.NET** : [[01 - VB.NET - Bases|Bases]] · [[02 - VB.NET - Conditions|Conditions]] · [[03 - VB.NET - Boucles|Boucles]]
- **C++** : [[01 - C++ - Bases|Bases]] · [[02 - C++ - Entrées-Sorties|Entrées-Sorties]] · [[03 - C++ - Conditions|Conditions]] · [[04 - C++ - Boucles|Boucles]]
- **Python** : [[01 - Python - Bases|Bases]] · [[02 - Python - Conditions|Conditions]] · [[03 - Python - Boucles|Boucles]] · [[04 - Python - Exceptions|Exceptions]]
- **PHP** : [[01 - PHP - Bases|Bases]] · [[03 - PHP - Formulaires|Formulaires]]
- **JavaScript** : [[01 - JS - Bases|Bases]] · [[02 - JS - Conditions|Conditions]] · [[03 - JS - Boucles|Boucles]]
- **Rust** : [[01 - Rust - Bases|Bases]] · [[02 - Rust - Conditions et Boucles|Conditions & Boucles]]
- **TypeScript** : [[01 - TS - Bases|Bases]] · [[02 - TS - Typage|Typage]]
- **Go** : [[01 - Go - Bases|Bases]] · [[02 - Go - Conditions et Boucles|Conditions & Boucles]]

### Mémo comparatif rapide : la boucle `for`

```csharp
// C# / C++ / JS / TS / PHP (syntaxe C)
for (int i = 0; i < 5; i++) { Console.WriteLine(i); }
```
```python
# Python
for i in range(5):
    print(i)
```
```rust
// Rust (intervalle 0..5)
for i in 0..5 {
    println!("{i}");
}
```
```go
// Go (seule boucle du langage)
for i := 0; i < 5; i++ {
    fmt.Println(i)
}
```

---

## 3. Fonctions, Génériques & Typage Avancé

- **C++** (valeur, référence `&`, `.h`/`.cpp`) : [[05 - C++ - Fonctions|Fonctions]]
- **Python** (`*args`, `**kwargs`, récursivité, `lambda`, décorateurs) : [[05 - Python - Fonctions|Fonctions]] · [[06 - Python - Lambdas|Lambdas]]
- **PHP** (typage strict, `require_once`, `DateTimeImmutable`) : [[02 - PHP - Fonctions|Fonctions]]
- **JavaScript** (fléchées, paramètres rest) : [[04 - JS - Fonctions|Fonctions]]
- **VB.NET** (`Sub` vs `Function`, `ByVal` / `ByRef`) : [[04 - VB.NET - Fonctions|Fonctions]]
- **TypeScript** (Génériques `<T>`, Narrowing, Utility & Mapped Types) : [[05 - TS - Génériques|Génériques]] · [[06 - TS - Narrowing|Narrowing]] · [[10 - TS - Types Avancés|Types Avancés]]
- **Rust** (`Option`/`Result`, `?`, Génériques & Traits) : [[06 - Rust - Erreurs|Erreurs]] · [[07 - Rust - Traits et Génériques|Traits & Génériques]]
- **Go** (Retours multiples, `defer`, Génériques `[T comparable]`) : [[03 - Go - Fonctions|Fonctions]] · [[07 - Go - Génériques|Génériques]]

---

## 4. Tableaux, Collections & Algorithmique

- **C#** (`T[]`, `List<T>`, `Dictionary`, LINQ) : [[05 - C♯ - Tableaux|Tableaux]] · [[06 - C♯ - Listes|Listes]] · [[07 - C♯ - LINQ|LINQ]]
- **C++** (tableaux 1D/2D, `std::vector`, `std::map`) : [[07 - C++ - Tableaux|Tableaux]] · [[08 - C++ - STL|STL]]
- **Python** (`list`, `dict`, `set`, slicing, matrices & graphes) : [[07 - Python - Listes et Slicing|Listes]] · [[08 - Python - Dicts et Sets|Dicts & Sets]] · [[09 - Python - Maths et Matrices|Maths & Matrices]] · [[10 - Python - Graphes|Graphes]]
- **Rust** (`Vec<T>`, `HashMap`, itérateurs) : [[08 - Rust - Collections|Collections]]
- **Go** (Arrays, Slices, Maps) : [[04 - Go - Slices et Maps|Slices & Maps]]
- **JavaScript** (`.map`, `.filter`, `.reduce`, déstructuration) : [[09 - JS - ES6+|ES6+]]

---

## 5. POO, Traits, Interfaces & Modularité

- **C#** : [[08 - C♯ - Classes|Classes]] · [[09 - C♯ - Héritage|Héritage]] · [[10 - C♯ - Interfaces|Interfaces]] · [[11 - C♯ - DLL|DLL]]
- **VB.NET** : [[05 - VB.NET - POO et DLL|POO & DLL]]
- **C++** : [[10 - C++ - Classes|Classes]] · [[11 - C++ - Héritage|Héritage]]
- **Python** : [[11 - Python - POO|POO]]
- **PHP** : [[07 - PHP - POO|POO]] · [[08 - PHP - Namespaces|Namespaces]]
- **TypeScript** : [[03 - TS - Interfaces et Types|Interfaces & Types]] · [[04 - TS - Classes|Classes]]
- **Rust** : [[05 - Rust - Structs et Enums|Structs & Enums]] · [[07 - Rust - Traits et Génériques|Traits]]
- **Go** : [[05 - Go - Pointeurs et Structs|Pointeurs & Structs]] · [[06 - Go - Interfaces|Interfaces]]

---

## 6. Concurrence, Mémoire & Asynchrone

- **Rust** : [[03 - Rust - Ownership|Ownership]] · [[04 - Rust - Lifetimes|Lifetimes]] · [[11 - Rust - Concurrence|Concurrence]] · [[12 - Rust - Async|Async (Tokio)]]
- **Go** : [[10 - Go - Goroutines|Goroutines, Channels & Context]]
- **JavaScript & TypeScript** : [[10 - JS - Async et Fetch|JS Async & Fetch]] · [[07 - TS - Async et Fetch|TS Async & Fetch]]
- **C++** : [[06 - C++ - Pointeurs|Pointeurs & Mémoire (`unique_ptr`)]]

---

## 7. Interfaces Utilisateur (Desktop & Web)

- **Desktop WinForms (.NET)** : [[12 - C♯ - WinForms|C# WinForms]] · [[06 - VB.NET - WinForms|VB.NET WinForms]]
- **Desktop Qt (Python)** : [[16 - Python - PySide6|PySide6]]
- **Web Front-end** :
  - [[01 - HTML - Sémantique|HTML Sémantique]] · [[02 - HTML - Accessibilité|Accessibilité]] · [[03 - HTML - Formulaires|Formulaires]]
  - [[04 - CSS - Sélecteurs|Sélecteurs]] · [[05 - CSS - Box Model|Box Model]] · [[06 - CSS - Flexbox et Grid|Flexbox & Grid]] · [[07 - CSS - Responsive|Responsive]] · [[08 - CSS - Variables et Animations|Variables & Animations]]
  - [[05 - JS - DOM|JS DOM]] · [[06 - JS - Événements|Événements]] · [[07 - JS - UI et Modales|UI & Modales]] · [[08 - JS - Timers et Storage|Timers & Storage]]

---

## 8. Architecture Web, API REST & Frameworks

- **PHP** : [[09 - PHP - MVC|MVC]] · [[10 - PHP - Routage|Routage]] · [[14 - PHP - Symfony|Symfony 8]]
- **Rust** : [[10 - Rust - Axum|Axum]]
- **TypeScript** : [[08 - TS - Express et Zod|Express & Zod]]
- **Go** : [[09 - Go - HTTP et REST|HTTP & REST]]
- **Conventions API REST & JSON** : [[04 - JSON - API REST|JSON — API REST]]
- **Web Scraping & SMTP (Python)** : [[15 - Python - Web Scraping|Web Scraping]] · [[13 - Python - Dates et SMTP|Dates & SMTP]]

---

## 9. Formats de Données & Configuration (JSON, YAML, XML)

| Format | Points forts & Usages types | Index |
| :--- | :--- | :--- |
| **JSON** | API REST, `package.json`, `composer.json`, JWT, JSONB | [[00 - Index JSON\|Index JSON]] |
| **YAML** | Docker Compose, GitHub Actions, Symfony, Kubernetes | [[00 - Index YAML\|Index YAML]] |
| **XML** | `.csproj`, `phpunit.xml`, XSD, XPath, SOAP, SVG | [[00 - Index XML\|Index XML]] |

- **JSON** : [[01 - JSON - Syntaxe|Syntaxe]] · [[02 - JSON - Outils|Outils]] · [[03 - JSON - Sérialisation|Sérialisation]] · [[04 - JSON - API REST|API REST]] · [[05 - JSON - JSON Schema|JSON Schema]] · [[06 - JSON - JWT et JSONB|JWT & JSONB]]
- **YAML** : [[01 - YAML - Syntaxe|Syntaxe]] · [[02 - YAML - Pièges|Pièges]] · [[03 - YAML - Ancres et Alias|Ancres]] · [[04 - YAML - Cas Réels|Cas Réels]] · [[05 - YAML - DevOps|DevOps]] · [[06 - YAML - Parsing et Sécurité|Parsing & Sécurité]]
- **XML** : [[01 - XML - Syntaxe|Syntaxe]] · [[02 - XML - Namespaces|Namespaces]] · [[03 - XML - DTD et XSD|DTD & XSD]] · [[04 - XML - XPath et XSLT|XPath & XSLT]] · [[05 - XML - Parsing|Parsing]] · [[06 - XML - Sécurité XXE|Sécurité XXE]]

---

## 10. Sécurité, Auth & Administration

- **Web & Auth** : [[11 - PHP - Sécurité|Sécurité Web]] · [[04 - PHP - Sessions|Sessions]] · [[05 - PHP - Authentification|Authentification]] · [[06 - JSON - JWT et JSONB|JWT]]
- **Formats & Parsing** : [[06 - YAML - Parsing et Sécurité|Faille RCE YAML]] · [[06 - XML - Sécurité XXE|Faille XXE XML]]
- **Bases de données** : [[09 - SQL - Transactions|Transactions ACID]] · [[10 - SQL - Sécurité|Sécurité & DCL SQL]]
- **Dates, Exceptions & Fichiers (.NET / C++)** : [[14 - C♯ - Dates|C# Dates]] · [[15 - C♯ - Exceptions|Exceptions]] · [[16 - C♯ - Fichiers|Fichiers]] · [[07 - VB.NET - Dates|VB.NET Dates]] · [[09 - C++ - Fichiers|C++ Fichiers]]

---

## 11. Tests Unitaires, Documentation & CI/CD

- **Python** : [[17 - Python - Tests|unittest, mock & pytest]]
- **PHP** : [[12 - PHP - PHPUnit|PHPUnit]] · [[13 - PHP - Doxygen et CI|Doxygen & GitHub Actions]]
- **TypeScript** : [[11 - TS - Tests|Vitest & Architecture]]
- **Go** : [[11 - Go - Tests|testing, benchmarks & -race]]
- **Rust** : [[12 - Rust - Async|cargo test & Async]]

---

## 12. Diagrammes, Conception UML & Merise

- **Vue globale** : [[00 - Index Diagrammes|Index Diagrammes]]
- **Analyse du besoin** : [[01 - Diagrammes - Contexte|Contexte]] · [[02 - Diagrammes - Use Case|Use Case]]
- **UML** : [[03 - Diagrammes - Classes|Classes]] · [[04 - Diagrammes - Séquence|Séquence]] · [[05 - Diagrammes - Activité|Activité]] · [[06 - Diagrammes - États|États]]
- **Merise & BDD** : [[07 - Diagrammes - MCD|MCD]] · [[08 - Diagrammes - MLD et MPD|MLD & MPD]] · [[01 - SQL - Modélisation|SQL Modélisation]] · [[02 - SQL - Normalisation|Normalisation]]
- **Projet & Infra** : [[09 - Diagrammes - Gantt et PERT|Gantt & PERT]] · [[10 - Diagrammes - Architecture|Architecture]]

---

## 13. Système Linux, Docker, Apache, Git & DevOps

- **Linux** : [[01 - Linux - Noyau et FHS|Noyau & FHS]] · [[02 - Linux - Commandes|Commandes]] · [[03 - Linux - Recherche et Archives|Recherche]] · [[04 - Linux - Utilisateurs|Utilisateurs]] · [[05 - Linux - Droits|Droits]] · [[06 - Linux - Flux et Pipes|Pipes]] · [[07 - Linux - Processus|Processus]] · [[08 - Linux - Systemd|Systemd]] · [[09 - Linux - Réseau et SSH|Réseau & SSH]] · [[10 - Linux - Pare-feu et LAMP|Pare-feu & LAMP]] · [[11 - Linux - Bash|Bash]] · [[12 - Linux - Cron|Cron]]
- **Docker** : [[01 - Docker - Concepts|Concepts]] · [[02 - Docker - Commandes|Commandes]] · [[03 - Docker - Dockerfile|Dockerfile]] · [[04 - Docker - Multi-Stage|Multi-Stage]] · [[05 - Docker - Volumes|Volumes]] · [[06 - Docker - Réseaux|Réseaux]] · [[07 - Docker - Compose|Compose]] · [[08 - Docker - Sécurité|Sécurité]] · [[09 - Docker - Débogage|Débogage]]
- **Apache** : [[01 - Apache - Installation|Installation]] · [[02 - Apache - Arborescence|Arborescence]] · [[03 - Apache - VirtualHosts|VirtualHosts]] · [[04 - Apache - PHP-FPM|PHP-FPM]] · [[05 - Apache - Htaccess|Htaccess]] · [[06 - Apache - Rewrite|Rewrite]] · [[07 - Apache - HTTPS|HTTPS]] · [[08 - Apache - Reverse Proxy|Reverse Proxy]]
- **Git** : [[01 - Git - Concepts|Concepts]] · [[02 - Git - Commandes|Commandes]] · [[03 - Git - Branches|Branches]] · [[04 - Git - Merge et Rebase|Merge & Rebase]] · [[05 - Git - Conflits et Stash|Conflits & Stash]] · [[06 - Git - GitHub|GitHub]] · [[07 - Git - Workflows|Workflows]] · [[08 - Git - Annuler|Annuler]] · [[09 - Git - Outils Avancés|Outils Avancés]]

---

> [!nav] Retour
> [[00 - Accueil|Accueil]]
