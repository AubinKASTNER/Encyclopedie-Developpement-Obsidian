---
langage: SQL
categorie: DDL (Définition de Données)
niveau: Fondamental
tags:
  - sql
  - ddl
  - create-table
  - contraintes
  - types-sql
  - index
  - vues
projets_bts:
  - EDUQUIZ
  - JPO
  - MANPOWER
  - PIZZA
  - SOPREMA
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)|← Modélisation Merise]] [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations|DQL : SELECT & JOIN →]]

# SQL — DDL : Création de Tables, Types et Contraintes

> [!info] Pourquoi du comment
> Le **DDL** (*Data Definition Language* / LDD) regroupe les instructions qui définissent et modifient la **structure** de la base de données (`CREATE`, `ALTER`, `DROP`).
> Poser les bons types et contraintes directement dans la base protège tes données contre toute corruption, même si un bug applicatif en PHP, Python ou C# tente d'insérer des valeurs incohérentes.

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

## 3. `CREATE TABLE` et contraintes d'intégrité

```sql
CREATE TABLE utilisateur (
    idUtilisateur     INT AUTO_INCREMENT,
    prenomUtilisateur VARCHAR(50)  NOT NULL,
    nomUtilisateur    VARCHAR(50)  NOT NULL,
    emailUtilisateur  VARCHAR(100) NOT NULL,
    mdpUtilisateur    VARCHAR(255) NOT NULL,
    idClasse          INT          NULL,
    idRole            INT          NOT NULL,
    dateCreation      DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (idUtilisateur),
    CONSTRAINT uq_utilisateur_email UNIQUE (emailUtilisateur),
    CONSTRAINT fk_utilisateur_classe FOREIGN KEY (idClasse)
        REFERENCES classe(idClasse)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    CONSTRAINT fk_utilisateur_role FOREIGN KEY (idRole)
        REFERENCES role(idRole)
        ON DELETE RESTRICT
);
```

### Clés primaires composites
Dans **SOPREMA** (`PRIMARY KEY(NumC, NumE, CodeCO, DateI)`) et **EDUQUIZ** (`passer`, `composer`, `caracteriser`, `cibler`), une table d'association déclare sa PK composite en fin de table :
```sql
CREATE TABLE passer (
    idUtilisateur INT,
    idQcm         INT,
    noteObtenue   DECIMAL(5, 2) CHECK (noteObtenue BETWEEN 0 AND 20),
    datePassage   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (idUtilisateur, idQcm),
    FOREIGN KEY (idUtilisateur) REFERENCES utilisateur(idUtilisateur) ON DELETE CASCADE,
    FOREIGN KEY (idQcm)         REFERENCES qcm(idQcm)                 ON DELETE CASCADE
);
```

### Actions référentielles `ON DELETE` / `ON UPDATE`
Que fait le SGBDR si on supprime une ligne parente référencée par une FK ?
- **`RESTRICT` / `NO ACTION`** (par défaut) : **interdit** la suppression tant que des lignes enfants existent.
- **`CASCADE`** : supprime automatiquement les lignes enfants associées (pratique sur une table d'association comme `composer` ou `reponseQuestion` si on supprime une question).
- **`SET NULL`** : met la colonne FK à `NULL` dans les lignes enfants (ex. si on supprime une `classe`, l'`utilisateur` reste dans la base avec `idClasse = NULL`).

---

## 4. Compléments indispensables : `ALTER TABLE`, Index et Vues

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

## 5. Points de vigilance & erreurs rencontrées dans tes scripts BTS

> [!warning] Point de vigilance — 3 vrais pièges repérés dans tes fichiers DDL
>
> 1. **Points-virgules `;` manquants après `CREATE TABLE`** (`****/JPO/JPO.sql`) :
>    Dans `JPO.sql`, il manquait le `;` après la parenthèse fermante de `CREATE TABLE FORMATION(...)` et `CREATE TABLE VISITEUR(...)`, ce qui provoque une erreur de syntaxe bloquante à l'importation MySQL ! Termine **chaque** instruction SQL par `;`.
>
> 2. **`REFERENCES` en ligne ignoré par MySQL + FK dupliquées** (`PIZZA.sql`, `SOPREMA.sql`) :
>    ```sql
>    -- ❌ En MySQL / InnoDB, REFERENCES écrit directement sur une colonne est SILENCIEUSEMENT IGNORÉ !
>    CodeA INT REFERENCES ARTICLE(CodeA)
>
>    -- ✅ Déclare toujours explicitement la contrainte FOREIGN KEY en bas de table :
>    CodeA INT NOT NULL,
>    FOREIGN KEY (CodeA) REFERENCES ARTICLE(CodeA)
>    ```
>    Vérifie aussi les exports automatiques (Looping) : `PIZZA.sql`/`SOPREMA.sql` contenaient parfois des colonnes FK dupliquées (`CodeA` et `CodeA_1`) ou des tailles incohérentes entre table parente et table enfant (`CodeCO VARCHAR(10)` vs `VARCHAR(50)` — MySQL exige **exactement** le même type et la même taille pour créer une FK !).
>
> 3. **Typages inadaptés à corriger** :
>    - `JPO.sql` : `InteretVisiteur BOOLEAN` alors qu'il y avait 4 niveaux d'intérêt possibles → utilise `ENUM('Faible', 'Moyen', 'Fort', 'Très fort')` ou `TINYINT`.
>    - `MANPOWER.sql` : `TauxH VARCHAR(50)` pour un taux horaire → empêche tout calcul ou tri numérique ! Utilise `DECIMAL(6, 2)`.
>    - `EDUQUIZ/database/init.sql` : `estValide VARCHAR(50)` (utilise `BOOLEAN DEFAULT FALSE`) et `noteObtenue INT` (utilise `DECIMAL(5, 2)` pour permettre des demi-points comme `14.50` !).

---

## 🔗 Liens connexes
- [[00 - Index SQL|Index SQL]]
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] — Passage du MLD au script SQL `CREATE TABLE` (MPD)
- [[Diagrammes - Diagramme de Classes UML]] — Correspondance classes persistantes ↔ tables DDL
- [[00 - Accueil]]
- [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]
- [[SQL - DML, Transactions, Administration et Sécurité]]

> [!nav] Continuer la lecture
> [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)|← Modélisation Merise]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations|DQL : SELECT & JOIN →]]
