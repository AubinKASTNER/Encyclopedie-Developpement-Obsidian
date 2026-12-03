---
langage: SQL
categorie: Modélisation & Conception
niveau: Fondamental
tags:
  - sql
  - merise
  - mcd
  - mld
  - normalisation
  - integrite
projets_bts:
  - EDUQUIZ
  - TP1_neptune
  - TP1 SQL (Pizzéria SIONE)
  - LOCAFLOT (GROUP BY)
  - Looping (MANPOWER / PIZZA / SOPREMA)
  - Chiens.accdb
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[SQL - DDL - Création de Tables, Types et Contraintes|DDL : Tables →]]

# SQL — Modélisation (MCD, MLD, Normalisation et Intégrité)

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

## 3. La Normalisation (1FN, 2FN, 3FN)

Tu l'as travaillée notamment dans `TP1 SQL` (pizzéria **SIONE**). Les trois formes normales garantissent une base saine :

1. **1re Forme Normale (1FN — Atomicité)** :
   - Chaque table possède une **clé primaire**.
   - Chaque colonne contient une **valeur atomique** (une seule information, pas de liste séparée par des virgules comme `"Reine, 4 Fromages"` dans une cellule, ni de colonnes répétées `Ingredient1, Ingredient2, Ingredient3`).
2. **2e Forme Normale (2FN — Dépendance pleine à la clé)** :
   - Déjà en 1FN.
   - Si la clé primaire est **composite** `(idCommande, idPizza)`, tout attribut non-clé doit dépendre de **toute** la clé, pas seulement d'une partie.
   - *Exemple* : le `prixPizza` dépend uniquement de `idPizza` (pas de `idCommande`) → il va dans `PIZZA`, tandis que `quantite` dépend du couple `(idCommande, idPizza)` → il reste dans `LIGNECOMMANDE`.
3. **3e Forme Normale (3FN — Pas de dépendance transitive)** :
   - Déjà en 2FN.
   - Aucun attribut non-clé ne doit dépendre d'un autre attribut non-clé.
   - *Exemple* : dans `CLIENT(idClient, nom, codePostal, ville)`, `ville` dépend de `codePostal` et non directement de `idClient`. En 3FN stricte, on sépare une table `VILLE(codePostal, nomVille)`. *(Moyen mnémotechnique célèbre : « chaque attribut dépend de la clé, toute la clé, et rien que la clé ! »)*

---

## 4. Les 3 grands types d'intégrité

| Type d'intégrité | Rôle | Traduction SQL |
| :--- | :--- | :--- |
| **Intégrité d'entité** | Chaque ligne est identifiable de façon unique et non nulle. | `PRIMARY KEY` |
| **Intégrité référentielle** | Toute clé étrangère pointe vers une ligne qui existe vraiment dans la table parente (ou vaut `NULL` si facultative). | `FOREIGN KEY (...) REFERENCES ...` |
| **Intégrité de domaine** | Chaque valeur respecte son type, sa plage ou son format autorisé. | Types (`INT`, `DATE`), `NOT NULL`, `UNIQUE`, `CHECK`, `ENUM` |

> [!tip] Bonne pratique — Clé naturelle vs clé artificielle (*surrogate key*)
> Préfère généralement un identifiant technique auto-incrémenté (`idUtilisateur INT AUTO_INCREMENT`) comme clé primaire plutôt qu'une donnée métier susceptible de changer (comme un e-mail ou un nom), tout en posant une contrainte `UNIQUE` sur l'e-mail (comme tu l'as très bien fait dans `EDUQUIZ` : `UNIQUE(emailUtilisateur)`).

---

## 🔗 Liens connexes
- [[00 - Index SQL|Index SQL]]
- [[00 - Index Diagrammes|Index Diagrammes]] — Cours complet de modélisation & diagrammes
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] — Cours approfondi Merise (Dictionnaire des données, règles MCD → MLD, UML vs Merise)
- [[Diagrammes - Diagramme de Classes UML]] — Lien entre classes objet UML et tables relationnelles
- [[00 - Accueil]]
- [[SQL - DDL - Création de Tables, Types et Contraintes]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]
- [[SQL - DML, Transactions, Administration et Sécurité]]

> [!nav] Continuer la lecture
> [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[SQL - DDL - Création de Tables, Types et Contraintes|DDL : Tables →]]
