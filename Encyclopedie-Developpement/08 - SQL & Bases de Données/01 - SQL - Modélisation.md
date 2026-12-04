---
langage: SQL
categorie: Modélisation & Conception
niveau: Fondamental
tags:
  - sql
  - merise
  - mcd
  - mld
  - mpd
projets_bts:
  - EDUQUIZ
  - TP1_neptune
  - LOCAFLOT (GROUP BY)
  - Looping (MANPOWER / PIZZA / SOPREMA)
  - Chiens.accdb
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[02 - SQL - Normalisation|Normalisation →]]

# 01 - SQL - Modélisation

> [!info] Pourquoi du comment
> Avant d'écrire la moindre ligne de `CREATE TABLE`, on **modélise** les données du système d'information. Une bonne modélisation (méthode **Merise**) évite les **redondances** (stocker 50 fois l'adresse d'un même client), les **anomalies de mise à jour** (modifier une information à un endroit et l'oublier ailleurs) et les **données orphelines**.

---

## 1. Du MCD au MLD puis au MPD (Démarche Merise)

1. **MCD (Modèle Conceptuel de Données)** — Indépendant de toute technologie : on identifie les **Entités** (objets métier), leurs **Propriétés** (dont un identifiant souligné), les **Associations** (verbes reliant les entités) et les **Cardinalités** (`0,1`, `1,1`, `0,n`, `1,n`). Tu l'as pratiqué avec l'outil **Looping** (`MANPOW.Loo`, `PIZZA.Loo`, `SOPREMA.Loo`).
2. **MLD (Modèle Logique de Données / Relationnel)** — Traduction en **tables**, **clés primaires (PK)** et **clés étrangères (FK)**.
3. **MPD (Modèle Physique de Données)** — Implémentation concrète pour un SGBDR cible (MySQL, PostgreSQL, Access...) avec les types exacts (`VARCHAR(50)`, `INT`, `DATETIME`...) et les contraintes.

### Règles de passage MCD → MLD (à connaître par cœur !)

| Type de relation (cardinalités max) | Traduction en MLD | Exemple concret dans tes projets |
| :--- | :--- | :--- |
| **1 à N** (`(0,1)` ou `(1,1)` d'un côté, `(0,n)` ou `(1,n)` de l'autre) | La clé primaire du côté `N` migre comme **clé étrangère** dans la table côté `1`. | `VISITEUR` reçoit `#NumFormation` de `FORMATION` (`JPO.sql`). `utilisateur` reçoit `#idRole` et `#idClasse` (`EDUQUIZ`). |
| **N à N** (`(0,n)` ou `(1,n)` des deux côtés) | Création d'une **table d'association** dont la clé primaire est **composite** (composée des PK des deux tables) + éventuels **attributs portés** par l'association. | `louer` dans **LOCAFLOT** ; `passer(#idUtilisateur, #idQcm, noteObtenue, datePassage)` dans **EDUQUIZ**. |
| **1 à 1** (`(0,1)` / `(1,1)` des deux côtés) | Migration de la clé étrangère avec contrainte `UNIQUE`, ou fusion des deux tables si `(1,1)` des deux côtés. | Utilisateur ↔ Profil étendu. |

---

## 2. Schéma Entité-Relation : extrait de ton projet EDUQUIZ

> [!example] Dans tes projets BTS
> Dans `database/init.sql` (projet **EDUQUIZ**), tu as conçu un schéma complet de **13 tables**, dont **4 tables d'association N:N** (`caracteriser`, `composer`, `cibler`, `passer`). Voici la partie centrale du modèle avec l'association porteuse `passer` :

```mermaid
erDiagram
    ROLE ||--o{ UTILISATEUR : "possede"
    CLASSE ||--o{ UTILISATEUR : "inscrit"
    UTILISATEUR ||--o{ PASSER : "effectue"
    QCM ||--o{ PASSER : "est_passe_dans"
    QCM ||--o{ COMPOSER : "contient"
    QUESTION ||--o{ COMPOSER : "apparait_dans"
    QUESTION ||--o{ REPONSE_QUESTION : "propose"
    ENSEIGNEMENT ||--o{ QCM : "organise"

    UTILISATEUR {
        int idUtilisateur PK
        string prenomUtilisateur
        string nomUtilisateur
        string emailUtilisateur UK
        string mdpUtilisateur
        int idClasse FK
        int idRole FK
    }

    QCM {
        int idQcm PK
        string titreQcm
        datetime dateDebutQcm
        datetime dateFinQcm
        int idEnseignement FK
    }

    PASSER {
        int idUtilisateur PK,FK
        int idQcm PK,FK
        decimal noteObtenue
        datetime datePassage
    }

    QUESTION {
        int idQuestion PK
        string titreQuestion
        string typeQuestion
    }

    REPONSE_QUESTION {
        int idReponse PK
        text contenuReponse
        boolean estCorrecte
        int idQuestion FK
    }
```

### Autres cas de modélisation pratiqués en TP
- **Hôtel Neptune** (`TP1_neptune`) : 4 tables (`clients`, `chambres`, `tarifs`, `planning`). La table `planning` utilise une **clé primaire composite** `(num_chbre, Jour)` : une même chambre ne peut être occupée qu'une seule fois un jour donné !
- **LOCAFLOT** (`SQL_Decouverte_GROUP_BY`) : relation N:N `louer` entre `location` et `embarcation`, plus typage des embarcations (`typembarcation` 1 → N `embarcation`).
- **SOPREMA** (`Looping/SOPREMA.Loo`) : clé primaire composite sur 4 attributs `(NumC, NumE, CodeCO, DateI)` pour tracer les interventions.
- **Access** (`Chiens.accdb`, `MANPOWER`) : visualisation graphique des relations et activation de l'intégrité référentielle.

---

> [!nav] Continuer la lecture
> [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[02 - SQL - Normalisation|Normalisation →]]
