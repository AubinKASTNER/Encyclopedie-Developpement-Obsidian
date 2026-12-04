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

## 🗺️ Carte des fiches SQL

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 01 | [[01 - SQL - Modélisation]] | Fondamental | Méthode Merise (MCD → MLD → MPD), cardinalités, tables d'association N:N, diagramme ER d'**EDUQUIZ** |
| 02 | [[02 - SQL - Normalisation]] | Fondamental | Formes normales (1FN, 2FN, 3FN), les 3 types d'intégrité, clé naturelle vs clé artificielle |
| 03 | [[03 - SQL - DDL]] | Fondamental | `CREATE DATABASE` (`utf8mb4`), types SQL (`DECIMAL`, `ENUM`, `DATETIME`), `ALTER TABLE`, index, vues, T-SQL `IDENTITY` |
| 04 | [[04 - SQL - Contraintes]] | Fondamental | `CREATE TABLE`, `PRIMARY KEY` (simple & composite), `FOREIGN KEY`, `UNIQUE`, `CHECK`, `ON DELETE` / `ON UPDATE` |
| 05 | [[05 - SQL - SELECT]] | Intermédiaire | Ordre logique d'exécution, `DISTINCT`, `WHERE`, `LIKE` (`%` / `_`), `BETWEEN`, `IN`, `ORDER BY`, `LIMIT` |
| 06 | [[06 - SQL - Jointures]] | Intermédiaire | `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, fonctions chaînes/dates, colonnes calculées, éviter le produit cartésien |
| 07 | [[07 - SQL - Agrégations]] | Intermédiaire | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY`, `HAVING` vs `WHERE`, sous-requêtes (`IN`, `EXISTS`, scalaires) |
| 08 | [[08 - SQL - DML]] | Intermédiaire | `INSERT` multi-lignes, `UPDATE`, `DELETE` (danger sans `WHERE`), `DELETE` vs `TRUNCATE` |
| 09 | [[09 - SQL - Transactions]] | Intermédiaire | Transactions (`START TRANSACTION`, `COMMIT`, `ROLLBACK`), propriétés **ACID**, déclencheurs (*Triggers*) |
| 10 | [[10 - SQL - Sécurité]] | Intermédiaire | DCL (`CREATE USER`, `GRANT`, `REVOKE`, moindre privilège), sauvegardes `mysqldump`, requêtes préparées anti-injection SQL |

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
