---
langage: SQL
categorie: DDL (Définition de Données)
niveau: Fondamental
tags:
  - sql
  - ddl
  - contraintes
  - primary-key
  - foreign-key
  - check
projets_bts:
  - EDUQUIZ
  - PIZZA
  - SOPREMA
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[03 - SQL - DDL|← DDL]] [[05 - SQL - SELECT|SELECT →]]

# 04 - SQL - Contraintes

> [!info] Pourquoi du comment
> Poser les bonnes **contraintes d'intégrité** (`PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `NOT NULL`, `CHECK`, `ON DELETE`) directement dans la base protège tes données contre toute corruption, même si un bug applicatif en PHP, Python ou C# tente d'insérer des valeurs incohérentes.

---

## 1. `CREATE TABLE` et contraintes d'intégrité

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

---

## 2. Actions référentielles `ON DELETE` / `ON UPDATE`

Que fait le SGBDR si on supprime une ligne parente référencée par une FK ?
- **`RESTRICT` / `NO ACTION`** (par défaut) : **interdit** la suppression tant que des lignes enfants existent.
- **`CASCADE`** : supprime automatiquement les lignes enfants associées (pratique sur une table d'association comme `composer` ou `reponseQuestion` si on supprime une question).
- **`SET NULL`** : met la colonne FK à `NULL` dans les lignes enfants (ex. si on supprime une `classe`, l'`utilisateur` reste dans la base avec `idClasse = NULL`).

---

## 3. Point de vigilance : piège MySQL sur `FOREIGN KEY`

> [!warning] Point de vigilance — `REFERENCES` en ligne ignoré par MySQL + FK dupliquées (`PIZZA.sql`, `SOPREMA.sql`)
> ```sql
> -- ❌ En MySQL / InnoDB, REFERENCES écrit directement sur une colonne est SILENCIEUSEMENT IGNORÉ !
> CodeA INT REFERENCES ARTICLE(CodeA)
>
> -- ✅ Déclare toujours explicitement la contrainte FOREIGN KEY en bas de table :
> CodeA INT NOT NULL,
> FOREIGN KEY (CodeA) REFERENCES ARTICLE(CodeA)
> ```
> Vérifie aussi les exports automatiques (Looping) : `PIZZA.sql`/`SOPREMA.sql` contenaient parfois des colonnes FK dupliquées (`CodeA` et `CodeA_1`) ou des tailles incohérentes entre table parente et table enfant (`CodeCO VARCHAR(10)` vs `VARCHAR(50)` — MySQL exige **exactement** le même type et la même taille pour créer une FK !).

---

> [!nav] Continuer la lecture
> [[03 - SQL - DDL|← DDL]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[05 - SQL - SELECT|SELECT →]]
