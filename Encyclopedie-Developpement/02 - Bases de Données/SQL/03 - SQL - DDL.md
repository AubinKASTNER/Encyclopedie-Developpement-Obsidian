---
langage: SQL
categorie: DDL (Définition de Données)
niveau: Fondamental
tags:
  - sql
  - ddl
  - create-table
  - types-sql
  - sql-index
  - vues
projets_bts:
  - EDUQUIZ
  - JPO
  - MANPOWER
  - CreditCeleste
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] · [[02 - SQL - Normalisation|← Normalisation]] [[04 - SQL - Contraintes|Contraintes →]]

# 03 - SQL - DDL

> [!info] Pourquoi du comment
> Le **DDL** (*Data Definition Language* / LDD) regroupe les instructions qui définissent et modifient la **structure** de la base de données (`CREATE`, `ALTER`, `DROP`).
> Choisir le bon encodage (`utf8mb4`), les bons types de colonnes et les bons index/vues garantit la fiabilité et la performance de tes bases.

---

## 1. Création de base de données et encodage (`utf8mb4`)

Pour supporter tous les caractères français (`é, è, ç, œ`), internationaux et les emojis (ex. dans un quiz ou un forum), utilise **toujours** `utf8mb4` (et jamais l'ancien `utf8` de MySQL qui ne gère que 3 octets).

> [!example] Dans tes projets BTS
> Tu as appliqué cette excellente pratique dans `****/JPO/JPO.sql` et `EDUQUIZ/database/init.sql` :
> ```sql
> DROP DATABASE IF EXISTS EDUQUIZ;
> CREATE DATABASE EDUQUIZ
> CHARACTER SET utf8mb4
> COLLATE utf8mb4_unicode_ci;
>
> USE EDUQUIZ;
> ```

---

## 2. Bien choisir ses types de données SQL

| Catégorie | Types MySQL / SQL standard | Quand l'utiliser ? |
| :--- | :--- | :--- |
| **Entiers** | `TINYINT`, `INT`, `BIGINT` | Identifiants (`AUTO_INCREMENT`), quantités, âges |
| **Décimaux exacts** | `DECIMAL(p, s)` (ex. `DECIMAL(10, 2)`) | **Prix, salaires, taux horaires, notes** (jamais `FLOAT` pour l'argent : erreurs d'arrondi !) |
| **Booléens** | `BOOLEAN` (alias de `TINYINT(1)`) | Vrai/faux uniquement (`estCorrecte`, `estValide`) |
| **Textes** | `CHAR(n)`, `VARCHAR(n)`, `TEXT` | `CHAR(5)` pour code postal fixe, `VARCHAR(255)` pour noms/e-mails/hashs mdp, `TEXT` pour contenus longs |
| **Dates & heures** | `DATE`, `TIME`, `DATETIME`, `TIMESTAMP` | Dates de naissance (`DATE`), horaires (`TIME`), créneaux/passages (`DATETIME`) |
| **Liste fermée** | `ENUM('val1', 'val2', ...)` | Nombre fixe et connu de choix (ex. statut de commande, niveau d'intérêt) |

---

## 3. Faire évoluer, indexer et simplifier : `ALTER TABLE`, Index et Vues

### Faire évoluer une table existante (`ALTER TABLE`)
```sql
-- Ajouter une colonne
ALTER TABLE utilisateur ADD COLUMN estActif BOOLEAN NOT NULL DEFAULT TRUE;

-- Modifier le type d'une colonne
ALTER TABLE passer MODIFY COLUMN noteObtenue DECIMAL(5, 2);

-- Ajouter une contrainte CHECK (supportée depuis MySQL 8.0.16+)
ALTER TABLE classe ADD CONSTRAINT chk_max_etudiants CHECK (maxEtudiantClasse > 0);

-- Supprimer une colonne
ALTER TABLE utilisateur DROP COLUMN estActif;
```

### Accélérer les recherches : `CREATE INDEX`
Les `PRIMARY KEY` et `UNIQUE` sont automatiquement indexées. Pour une colonne fréquemment filtrée (`WHERE`) ou triée (`ORDER BY`), un index transforme un parcours complet de table ($O(n)$) en recherche par arbre B+ ($O(\log n)$) :
```sql
CREATE INDEX idx_qcm_dates ON qcm (dateDebutQcm, dateFinQcm);
```

### Simplifier les requêtes complexes : `CREATE VIEW`
Une **vue** est une requête `SELECT` enregistrée comme une table virtuelle (toujours à jour) :
```sql
CREATE OR REPLACE VIEW v_resultats_etudiants AS
SELECT u.nomUtilisateur, u.prenomUtilisateur, q.titreQcm, p.noteObtenue, p.datePassage
FROM passer p
INNER JOIN utilisateur u ON u.idUtilisateur = p.idUtilisateur
INNER JOIN qcm q         ON q.idQcm = p.idQcm;

-- S'interroge ensuite comme une table normale :
SELECT * FROM v_resultats_etudiants WHERE noteObtenue >= 10;
```

### Syntaxe SQL Server (T-SQL) vs MySQL : `IDENTITY(1,1)` vs `AUTO_INCREMENT`

> [!example] Dans tes projets BTS (`GitHub/CreditCeleste/BDD.sql`)
> Pour le module de **signature électronique** de Crédit Céleste sous **SQL Server**, tu as conçu un schéma complet à 5 tables (`Signataire`, `Contrat` avec `empreintePDF` SHA-256, `Signature`, `Evenement` d'audit et `CodeTemporaire` OTP). Remarque la syntaxe T-SQL `INT IDENTITY(1,1)` (commence à 1, incrément de 1) qui remplace `AUTO_INCREMENT` de MySQL/MariaDB :

```sql
-- SQL Server (T-SQL) — Extrait réel de CreditCeleste/BDD.sql
CREATE TABLE Contrat (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    empreintePDF VARCHAR(255) NOT NULL,
    nom VARCHAR(50),
    dateCreation DATETIME,
    dateExpiration DATETIME,
    status VARCHAR(50)
);

CREATE TABLE Signature (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    status VARCHAR(50),
    motif VARCHAR(50),
    dateDemande DATETIME,
    dateSignature DATETIME,
    ordre INT,
    IdSignataire INT NOT NULL,
    IdContrat INT NOT NULL,
    FOREIGN KEY (IdSignataire) REFERENCES Signataire(Id),
    FOREIGN KEY (IdContrat) REFERENCES Contrat(Id)
);
```

---

## 4. Points de vigilance DDL : syntaxe et typage

> [!warning] Point de vigilance — Erreurs de syntaxe et de typage à éviter
> 1. **Points-virgules `;` après chaque instruction (`CREATE TABLE`)** :
>    N'oublie jamais le `;` après la parenthèse fermante de `CREATE TABLE (...)`, sinon le SGBDR renvoie une erreur de syntaxe bloquante à l'importation. Termine **chaque** instruction SQL par `;`.
> 2. **Bien choisir les types dès la création** :
>    - Choix multiples fermés (ex. plusieurs niveaux d'intérêt) → utilise `ENUM('Faible', 'Moyen', 'Fort', 'Très fort')` ou `TINYINT` plutôt que `BOOLEAN`.
>    - Montants, prix, taux horaires ou notes avec demi-points (`14.50`) → utilise `DECIMAL(6, 2)` (ou `DECIMAL(5, 2)`) plutôt que `VARCHAR` ou `INT`, afin de permettre les calculs et tris numériques exacts.
>    - Indicateurs vrai/faux → utilise `BOOLEAN DEFAULT FALSE` plutôt que `VARCHAR`.

---

> [!nav] Continuer la lecture
> [[02 - SQL - Normalisation|← Normalisation]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[04 - SQL - Contraintes|Contraintes →]]
