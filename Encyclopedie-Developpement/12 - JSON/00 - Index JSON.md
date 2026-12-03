---
langage: JSON
categorie: Index
niveau: Fondamental
tags:
  - json
  - index
  - format-donnees
  - api
  - bts-sio
projets_bts:
  - AgendaCoachSportif
  - SymfonyProject
  - AP-PHP
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🧾 Index — JSON (JavaScript Object Notation)

> [!info] Pourquoi du comment
> **JSON** (*JavaScript Object Notation*, RFC 8259) est le format d'échange de données léger devenu le standard incontournable du Web, des API REST, des fichiers de dépendances et du stockage semi-structuré. Indépendant de tout langage malgré son nom, il est lisible par un humain et ultra-rapide à analyser par une machine.

---

## 🗺️ Parcours de lecture recommandé

### 1. Les fondamentaux et l'outillage
- [[JSON - Syntaxe, Types, Bonnes Pratiques et Outils]] — Les 6 types officiels, règles strictes de la RFC 8259, dates ISO 8601, tes vrais fichiers BTS, manipulation en ligne de commande avec `jq` et comparatif JSON / YAML / XML.

### 2. Sérialisation & écosystème API REST
- [[JSON - Sérialisation Multi-Langages et API REST]] — Lire et écrire du JSON en Python, PHP, JavaScript/TypeScript, C#, Go et Rust ; concevoir une API REST JSON propre (verbes HTTP, codes de statut, pagination et format d'erreur homogène).

### 3. Validation, sécurité, streaming & bases de données
- [[JSON - JSON Schema, JSON-LD, JWT et Stockage BDD (JSONB)]] — Valider un contrat avec JSON Schema, données liées JSON-LD, jetons JWT (et pièges de sécurité), NDJSON pour le streaming, requêtes JSONPath et stockage indexé `JSONB` dans PostgreSQL.

---

## 📂 Cartographie de tes fichiers JSON en BTS

> [!example] Dans tes projets BTS
> Tu as déjà rencontré et manipulé JSON dans plusieurs contextes complémentaires :
>
> | Projet | Fichier | Rôle concret |
> | :--- | :--- | :--- |
> | **AgendaCoachSportif** | `MATH/Projet/AgendaCoachSportif/rendez_vous.json` | Persistance locale des rendez-vous clients (tableau JSON d'objets lu/écrit en Python) |
> | **SymfonyProject** | `SymfonyProject/my_project/composer.json` | Déclaration des dépendances PHP/Symfony 8.1, autoloading PSR-4 et scripts Composer |
> | **AP-PHP** | `AP-PHP/package.json` & `composer.json` | Manifestes de dépendances front-end (npm) et back-end (Composer) |

---

## 🔗 Passerelles avec les autres fiches

- [[Python - Fichiers, JSON, Dates, SMTP et SQLite]] — Lecture/écriture réelle de `rendez_vous.json` dans `AgendaCoachSportif`
- [[00 - Index YAML|Index YAML]] — Sur-ensemble de JSON orienté configuration humaine (Docker, CI/CD, Symfony)
- [[00 - Index XML|Index XML]] — Alternative historique fortement typée (XSD, `.csproj`, `phpunit.dist.xml`, SOAP)
- [[00 - Index SQL|Index SQL]] — Stockage hybride relationnel + `JSON` / `JSONB`
- [[00 - Accueil]] · [[00 - Index par Catégorie]]
