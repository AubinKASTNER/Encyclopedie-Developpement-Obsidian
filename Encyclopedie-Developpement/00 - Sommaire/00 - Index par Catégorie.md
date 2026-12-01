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
> En développement, les **concepts fondamentaux restent les mêmes** d'un langage à l'autre : seule la syntaxe et l'écosystème changent. Cet index regroupe les **117 fiches** par **thème technique** pour comparer facilement C♯, VB.NET, C++, Python, PHP, JS, HTML/CSS, SQL, Rust, TypeScript, Go, JSON, YAML, XML, Diagrammes/Modélisation, **Linux**, **Docker**, **Apache** et **Git**.

---

## 1. Connexion Base de Données & Persistance

| Langage / Techno | Mécanisme principal | Fiche détaillée |
| :--- | :--- | :--- |
| **PHP** | `PDO` (recommandé, requêtes préparées) & `mysqli` | [[PHP - Connexion Base de Données (PDO et mysqli)]] |
| **C#** | `ADO.NET` (`SqlConnection`, `SqlCommand`, `SqlDataReader`) | [[C♯ - Connexion Base de Données (ADO.NET)]] |
| **VB.NET** | `ADO.NET` mode déconnecté (`SqlDataAdapter`, `DataSet`) & connecté | [[VB.NET - Connexion Base de Données (ADO.NET)]] |
| **Python** | Fichiers JSON (`json`), `.env` et base locale `sqlite3` | [[Python - Fichiers, JSON, Dates, SMTP et SQLite]] |
| **Rust** | `SQLx` (pool async, requêtes paramétrées vérifiées) | [[Rust - Connexion Base de Données et API Web (SQLx et Axum)]] |
| **TypeScript** | ORM `Prisma` (100 % typé) & driver `pg` (PostgreSQL) | [[TS - Connexion Base de Données (Prisma et PostgreSQL)]] |
| **Go** | Package standard `database/sql`, pools, `pgx`, `BeginTx` | [[Go - Connexion Base de Données (database-sql et pgx)]] |
| **JSON / SQL** | Colonnes `JSON` / `JSONB` + index GIN (PostgreSQL) | [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]] |
| **SQL** | Modélisation Merise, DDL, DQL, DML, Transactions ACID | [[00 - Index SQL|Index SQL]] |

> [!tip] Règle d'or transversale (tous langages confondus)
> **Ne concatène JAMAIS une saisie utilisateur dans une requête SQL.** Utilise toujours des **requêtes préparées / paramétrées** (`PDO::prepare`, `SqlParameter`, `sqlx::query`, `pg` `$1`, `database/sql`, Prisma).

---

## 2. Bases, Variables, Conditions & Boucles

- **C#** : [[C♯ - Bases, Variables et Console]] · [[C♯ - Conditions et Boucles]]
- **VB.NET** : [[VB.NET - Bases, Variables, Conditions et Boucles]]
- **C++** : [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]]
- **Python** : [[Python - Bases, Conditions, Boucles et Exceptions]]
- **PHP** : [[PHP - Bases, Boucles, Fonctions et Formulaires]]
- **JavaScript** : [[JS - Bases, Variables, Conditions, Boucles et Fonctions]]
- **Rust** : [[Rust - Bases, Variables, Conditions et Boucles]]
- **TypeScript** : [[TS - Bases, Typage Statique, Conditions et Boucles]]
- **Go** : [[Go - Bases, Variables, Conditions, Boucles et Fonctions]]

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

- **C++** (valeur, référence `&`, pointeurs `*`) : [[C++ - Fonctions, Références et Pointeurs]]
- **Python** (paramètres par défaut, retours multiples, récursivité, `lambda`) : [[Python - Fonctions, Récursivité et Lambdas]]
- **VB.NET** (`Sub` vs `Function`, `ByVal` / `ByRef`) : [[VB.NET - Procédures, Fonctions et POO (DLL)]]
- **TypeScript** (Génériques `<T>`, `keyof`, Narrowing, Types Utilitaires, Types conditionnels & Mapped Types) : [[TS - Génériques, Type Narrowing et Types Utilitaires]] · [[TS - Concepts Avancés, Décorateurs, Architecture et Tests]]
- **Rust** (Pattern matching, `Option`/`Result`, `?`, Génériques & Traits) : [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]] · [[Rust - Traits, Génériques, Collections et Itérateurs]]
- **Go** (Retours multiples, `defer`, `if err != nil`, Génériques `[T comparable]`) : [[Go - Bases, Variables, Conditions, Boucles et Fonctions]] · [[Go - Interfaces, Génériques et Architecture par Packages]]

---

## 4. Tableaux, Collections & Algorithmique

- **C#** (`T[]`, `T[,]`, `List<T>`, `Dictionary`, LINQ) : [[C♯ - Tableaux, Listes et LINQ]]
- **C++** (tableaux statiques 1D/2D, `std::vector`, `std::map`) : [[C++ - Tableaux 1D-2D et Conteneurs STL]]
- **Python** (`list`, `dict`, `set`, slicing, compréhensions, matrices & graphes) : [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)]] · [[Python - Algorithmique Mathématique, Matrices et Graphes]]
- **Rust** (`Vec<T>`, `HashMap`, slices `&[T]`, itérateurs *zero-cost*) : [[Rust - Traits, Génériques, Collections et Itérateurs]]
- **Go** (Arrays, **Slices** `len`/`cap`/`append`, **Maps** `comma ok`) : [[Go - Tableaux, Slices, Maps, Pointeurs et Structs]]
- **JavaScript** (`.forEach`, `.map`, `.filter`, `.reduce`) : [[JS - JavaScript Moderne, Asynchrone et Fetch]]

---

## 5. POO, Traits, Interfaces & Modularité

- **C#** : [[C♯ - POO - Classes, Encapsulation et Composition]] · [[C♯ - Héritage, Polymorphisme et Interfaces]] · [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]
- **VB.NET** : [[VB.NET - Procédures, Fonctions et POO (DLL)]]
- **C++** : [[C++ - POO (Classes, Surcharge et Héritage)]]
- **Python** : [[Python - POO en Python]]
- **PHP** : [[PHP - POO, Namespaces et Autoloading PSR-4]]
- **TypeScript** : [[TS - Interfaces, Types, Classes et POO]]
- **Rust** (Structs, Enums algébriques & Traits au lieu d'héritage) : [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]] · [[Rust - Traits, Génériques, Collections et Itérateurs]]
- **Go** (Composition/Embedding & Interfaces implicites) : [[Go - Tableaux, Slices, Maps, Pointeurs et Structs]] · [[Go - Interfaces, Génériques et Architecture par Packages]]

---

## 6. Concurrence, Mémoire & Asynchrone

- **Rust — Sécurité mémoire sans Garbage Collector** (`Ownership`, `Borrowing`, `Lifetimes`) : [[Rust - Ownership, Borrowing et Lifetimes]]
- **Rust — Threads, Channels, `Arc<Mutex<T>>` & `async`/`await` (Tokio)** : [[Rust - Concurrence, Asynchrone et Concepts Avancés]]
- **Go — Goroutines, Channels, `select`, `WaitGroup`, Worker Pools & `context`** : [[Go - Concurrence (Goroutines, Channels) et Tests]]
- **JavaScript & TypeScript — `Promise`, `async`/`await`, `fetch` & `Zod`** : [[JS - JavaScript Moderne, Asynchrone et Fetch]] · [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]
- **C++ — Références, Pointeurs & Mémoire dynamique (`unique_ptr`)** : [[C++ - Fonctions, Références et Pointeurs]]

---

## 7. Interfaces Utilisateur (Desktop & Web)

- **Desktop WinForms (.NET)** : [[C♯ - WinForms et Événements]] · [[VB.NET - WinForms, Événements et Dates]]
- **Desktop Qt (Python)** : [[Python - Web Scraping et Interfaces Graphiques (PySide6)]]
- **Web Front-end** :
  - [[HTML - Structure Sémantique et Accessibilité]] · [[HTML - Formulaires et Contrôles IHM]]
  - [[CSS - Sélecteurs, Box Model, Flexbox et Grid]] · [[CSS - Responsive, Typographie, Variables et Animations]]
  - [[JS - Manipulation du DOM et Événements]] · [[JS - Interactions UI, Modales et Timers]]

---

## 8. Architecture Web, API REST & Frameworks

- **PHP** (MVC, Front Controller, `.htaccess` & Symfony 8) : [[PHP - Architecture MVC et Routage]] · [[PHP - Introduction à Symfony]]
- **Rust** (API REST async haute performance avec `Axum` & `SQLx`) : [[Rust - Connexion Base de Données et API Web (SQLx et Axum)]]
- **TypeScript** (API Backend typée avec Node.js, Express & Zod) : [[TS - Asynchrone, Fetch Typé et API Backend (Node et Express)]]
- **Go** (Serveur HTTP `net/http`, routage Go 1.22+, middlewares & Graceful Shutdown) : [[Go - Serveurs HTTP, API REST et JSON]]
- **Conventions API REST & JSON** : [[JSON - Sérialisation Multi-Langages et API REST]]
- **Web Scraping & SMTP (Python)** : [[Python - Web Scraping et Interfaces Graphiques (PySide6)]] · [[Python - Fichiers, JSON, Dates, SMTP et SQLite]]

---

## 9. Formats de Données & Configuration (JSON, YAML, XML)

| Format | Points forts & Usages types | Index |
| :--- | :--- | :--- |
| **JSON** | Léger, universel : API REST, `package.json`, `composer.json`, JWT, JSONB | [[00 - Index JSON|Index JSON]] |
| **YAML** | Lisible par l'humain : Docker Compose, GitHub Actions, Symfony, Kubernetes | [[00 - Index YAML|Index YAML]] |
| **XML** | Strict, typé (XSD), extensible : `.csproj`, `phpunit.xml`, SOAP, SVG, DOCX | [[00 - Index XML|Index XML]] |

- **JSON** : [[JSON - Syntaxe, Types, Bonnes Pratiques et Outils]] · [[JSON - Sérialisation Multi-Langages et API REST]] · [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]]
- **YAML** : [[YAML - Syntaxe, Types, Listes, Blocs et Pièges]] · [[YAML - Ancres, Alias, Fusion et Cas Réels (Docker, CI-CD, Symfony)]] · [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]]
- **XML** : [[XML - Syntaxe, Arbre DOM, Attributs et Namespaces]] · [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)]] · [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)]]

---

## 10. Sécurité, Auth & Administration

- **Sécurité Web (XSS, CSRF, Injection SQL, RBAC, Middlewares)** : [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- **Authentification, Hachage (`password_hash`) & Sessions** : [[PHP - Sessions, Cookies et Authentification]]
- **JWT & Validation de contrat JSON Schema** : [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]]
- **Faille RCE YAML (`yaml.load` vs `yaml.safe_load`)** : [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]]
- **Faille XXE XML (OWASP)** : [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)]]
- **Sécurité & Droits SQL (DCL, Moindre privilège, Transactions ACID)** : [[SQL - DML, Transactions, Administration et Sécurité]]
- **Dates, Exceptions & Fichiers (.NET)** : [[C♯ - Dates, Exceptions et Fichiers]]

---

## 11. Tests Unitaires, Documentation & CI/CD

- **Python (`unittest`, `tempfile`, `unittest.mock`, `pytest`)** : [[Python - Tests Unitaires et Mocking (unittest)]]
- **PHP (`PHPUnit`, `Doxygen`, `PHPDoc`, GitHub Actions)** : [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]]
- **TypeScript (`Vitest`, mocks `vi.fn()`)** : [[TS - Concepts Avancés, Décorateurs, Architecture et Tests]]
- **Go (`testing`, table-driven tests, benchmarks, `go test -race`)** : [[Go - Concurrence (Goroutines, Channels) et Tests]]
- **Rust (`#[cfg(test)]`, `#[test]`, `cargo test`)** : [[Rust - Concurrence, Asynchrone et Concepts Avancés]]

---

## 12. Diagrammes, Conception UML & Merise

- **Vue globale** : [[00 - Index Diagrammes|Index Diagrammes]]
- **Analyse du besoin & périmètre** : [[Diagrammes - Contexte Statique et Dynamique]] · [[Diagrammes - Cas d'Utilisation (Use Case UML)]]
- **Conception objet & comportements UML** : [[Diagrammes - Diagramme de Classes UML]] · [[Diagrammes - Séquence, Activité et États-Transitions]]
- **Conception BDD Merise** : [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] · [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]]
- **Gestion de projet & architecture** : [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)]]

---

## 13. Système Linux, Docker, Apache, Git & DevOps

- **Linux (OS)** : [[00 - Index Linux|Index Linux]] · [[Linux - Fonctionnement, Noyau, Shell et Arborescence FHS]] · [[Linux - Commandes Utiles et Manipulation de Fichiers]] · [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)]] · [[Linux - Redirections, Pipes, Processus et Services (systemd)]] · [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] · [[Linux - Scripts Bash et Automatisation (Cron)]]
- **Docker (Conteneurisation)** : [[00 - Index Docker|Index Docker]] · [[Docker - Concepts, Images, Conteneurs et Commandes]] · [[Docker - Dockerfile et Construction d'Images]] · [[Docker - Volumes, Réseaux et Docker Compose]] · [[Docker - Sécurité, Débogage et Bonnes Pratiques Production]]
- **Apache (Serveur HTTP & Reverse Proxy)** : [[00 - Index Apache|Index Apache]] · [[Apache - Fonctionnement, Installation et Arborescence]] · [[Apache - VirtualHosts et Déploiement Multi-Sites]] · [[Apache - Fichier .htaccess et Réécriture d'URL (mod_rewrite)]] · [[Apache - HTTPS (SSL-TLS), Reverse Proxy et Sécurité]]
- **Git (Versioning & Collaboration)** : [[00 - Index Git|Index Git]] · [[Git - Concepts, Zones, Installation et Commandes de Base]] · [[Git - Branches, Fusion (Merge), Rebase et Résolution de Conflits]] · [[Git - Travail Collaboratif, Dépôts Distants et Workflows (GitHub)]] · [[Git - Annuler, Corriger, Déboguer et Outils Avancés]]

---

> [!nav] Retour
> [[00 - Accueil|Accueil]]
