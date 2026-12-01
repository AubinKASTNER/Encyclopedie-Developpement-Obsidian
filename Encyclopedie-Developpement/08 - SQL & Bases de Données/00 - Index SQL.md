---
langage: SQL
categorie: Index
niveau: Fondamental
tags:
  - sql
  - base-de-donnees
  - index
  - merise
  - bts-sio
projets_bts:
  - EDUQUIZ
  - JPO
  - TP1_neptune
  - LOCAFLOT (GROUP BY)
  - TD2_SQL (Voyages)
  - SOPREMA / MANPOWER / PIZZA
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🗄️ Index — SQL & Bases de Données

> [!info] Pourquoi du comment
> **SQL** (*Structured Query Language*) est le langage universel des **Systèmes de Gestion de Bases de Données Relationnelles** (SGBDR : MySQL, MariaDB, PostgreSQL, SQL Server, SQLite, Access).
> En BTS SIO SLAM, la maîtrise des bases de données couvre toute la chaîne : de la **conception Merise** (MCD → MLD → Normalisation) jusqu'à la **création de tables (DDL)**, l'**interrogation avancée (DQL)**, la **manipulation transactionnelle (DML)** et la **sécurité / administration (DCL)**.

---

## 🗺️ Parcours de lecture recommandé

1. [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]] — Méthode Merise (entités, associations, cardinalités, clés étrangères, tables d'association N:N), formes normales (1FN, 2FN, 3FN), intégrité référentielle et diagramme ER d'**EDUQUIZ**.
2. [[SQL - DDL - Création de Tables, Types et Contraintes]] — `CREATE DATABASE` (`utf8mb4`), `CREATE TABLE`, choix des types (`INT`, `DECIMAL`, `VARCHAR`, `BOOLEAN`, `DATETIME`, `ENUM`), `PRIMARY KEY`, `FOREIGN KEY`, `ON DELETE`, `CHECK`, `ALTER TABLE`, index et vues.
3. [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]] — `SELECT`, `DISTINCT`, `WHERE`, `LIKE` (`%` / `_`), `BETWEEN`, `IN`, `ORDER BY`, `LIMIT`, jointures explicites (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`), `GROUP BY`, `HAVING`, agrégations (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) et sous-requêtes.
4. [[SQL - DML, Transactions, Administration et Sécurité]] — `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE`, transactions ACID (`START TRANSACTION`, `COMMIT`, `ROLLBACK`), triggers, droits utilisateurs (`CREATE USER`, `GRANT`, moindre privilège), sauvegardes `mysqldump` et défense contre les injections SQL.

---

## 📂 Cartographie de tes projets & TP BTS en SQL

> [!example] Dans tes projets BTS
> Tu as pratiqué la modélisation et SQL dans `/mnt/c/BTS/TP/****/` et dans ton projet d'atelier professionnel **EDUQUIZ** (`/var/www/html/Cassin-SIO25-AP-PHP-.../database/init.sql`) :
>
> | Projet / TP | Contexte | Notions phares pratiquées |
> | :--- | :--- | :--- |
> | **EDUQUIZ** (`database/init.sql`) | AP BTS SIO PHP | Schéma complet 13 tables dont 4 tables N:N (`caracteriser`, `composer`, `cibler`, `passer`), `AUTO_INCREMENT`, `UNIQUE`, `CREATE USER` / `GRANT` |
> | **JPO** (`****/JPO/JPO.sql`) | Journée Portes Ouvertes | `utf8mb4`, `FORMATION` & `VISITEUR`, `INSERT` multi-lignes (28 formations), requêtes PHP |
> | **TP1_neptune** | Hôtel Neptune | 4 tables, clé primaire composite `[num_chbre] + [Jour]`, intégrité référentielle |
> | **Looping & Scripts DDL** | `MANPOWER`, `PIZZA`, `SOPREMA` | MCD/MLD sous Looping, clés composites 4 colonnes (`SOPREMA`), normalisation 1FN/2FN/3FN (`PIZZA`) |
> | **LOCAFLOT** (`SQL_Decouverte_GROUP_BY`) | Location d'embarcations | Agrégations `COUNT`, `GROUP BY`, jointures, relation N:N `louer` |
> | **TD2_SQL** | Agences de voyages | `UPPER()`, `ORDER BY`, `IN`, `LIKE`, filtres multi-critères |
> | **Access** (`Chiens.accdb`, `MANPOWER`) | SGBDR bureautique | Schéma physique, relations visuelles et différences SQL Access vs MySQL |

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index Diagrammes|Index Diagrammes]] — Cours complet sur les diagrammes UML & Merise
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] — Méthode Merise complète (Dictionnaire, MCD, MLD, 1FN/2FN/3FN, eduQuiz)
- [[Diagrammes - Diagramme de Classes UML]] — Correspondance entre classes UML et tables SQL
- [[00 - Index Python|Index Python]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]
- [[VB.NET - Connexion Base de Données (ADO.NET)]]
