---
langage: Diagrammes & Modélisation
categorie: Modélisation Merise
niveau: Fondamental
tags:
  - merise
  - mld
  - mpd
  - normalisation
  - sql
  - bts-sio
projets_bts:
  - eduQuiz
  - LOCAFLOT
  - Hôtel Neptune
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[07 - Diagrammes - MCD|← MCD]] [[09 - Diagrammes - Gantt et PERT|Gantt et PERT →]]

# 🗄️ Diagrammes — Merise : MLD, MPD et Normalisation

> [!info] Pourquoi du comment
> Une fois le MCD validé, on applique **4 règles mécaniques** pour obtenir le **MLD (Modèle Logique de Données)**, on vérifie les **3 formes normales (1FN, 2FN, 3FN)**, puis on traduit le tout en **MPD (tables SQL)**. Cette fiche illustre l'ensemble sur les **13 tables d'eduQuiz**.

---

## 1. Passage MCD → MLD (les 4 cas) et Normalisation

Le **MLD (Modèle Logique de Données / Relationnel)** transforme les entités et associations du MCD en **tables** dotées de **clés primaires** (soulignées / en gras) et de **clés étrangères** (préfixées par `#` ou en italique).

### Les 4 règles de passage MCD → MLD

| Cas | Cardinalités max | Règle de transformation en MLD | Exemple concret dans tes projets |
| :--- | :--- | :--- | :--- |
| **1. Relation 1-N** (père-fils) | `(0,1)` ou `(1,1)` d'un côté, `(0,n)` ou `(1,n)` de l'autre | L'association disparaît. La PK du côté `n` **migre en FK** dans la table côté `1`. | `VISITEUR(..., #NumFormation)` dans **JPO** ; `reponseQuestion(..., #idQuestion)` dans **eduQuiz**. |
| **2. Relation N-N** | `(0,n)` ou `(1,n)` des deux côtés | L'association devient une **table de liaison**. Sa PK est **composite** (composée des FK des deux entités) + propriétés portées. | `passer(#idUtilisateur, #idQcm, noteObtenue, datePassage)` dans **eduQuiz** ; `louer` dans **LOCAFLOT**. |
| **3. Relation 1-1** | `(0,1)` ou `(1,1)` des deux côtés | Si `(1,1)` des deux côtés : fusion en 1 table. Si `(0,1)` d'au moins un côté : migration de la FK avec contrainte `UNIQUE`. | `UTILISATEUR` ↔ `PROFIL_ETENDU`. |
| **4. Association réflexive** | Une entité reliée à elle-même | Si **1-N** : on ajoute une FK vers sa propre PK (ex. `EMPLOYE(idEmp, nom, #idManager)`). Si **N-N** : table de liaison avec 2 FK distinctes (ex. `LIEN_MOTS(#idMotParent, #idMotEnfant)`). | Hiérarchie de catégories ou parrainage entre utilisateurs. |

### Normalisation (1FN, 2FN, 3FN) avec contre-exemples concrets

Normaliser un schéma consiste à vérifier trois formes normales pour éliminer les redondances et anomalies d'insertion, de modification et de suppression :

1. **1FN (Première Forme Normale — Atomicité)** : chaque colonne contient une **valeur unique indivisible** (pas de liste séparée par des virgules) et la table possède une clé primaire.
   - *Contre-exemple (invalide)* : `qcm(idQcm, titre, motsClefs)` avec `motsClefs = "PHP, SQL, Sécurité"`.
   - *Corrigé (1FN)* : éclater dans une table `motsclef` reliée par la table de liaison `cibler(#idQcm, #idMotsClef)`.

2. **2FN (Deuxième Forme Normale — Dépendance pleine de la clé)** : être en 1FN et tout attribut non-clé doit dépendre de **toute la clé primaire** (concerne les tables à clé composite), pas d'une seule partie.
   - *Contre-exemple (invalide)* : `passer(#idUtilisateur, #idQcm, noteObtenue, titreQcm)` — `titreQcm` ne dépend que d'`idQcm`, pas d'`idUtilisateur` !
   - *Corrigé (2FN)* : laisser `titreQcm` uniquement dans la table `qcm`.

3. **3FN (Troisième Forme Normale — Pas de dépendance transitive)** : être en 2FN et aucun attribut non-clé ne doit dépendre d'un **autre attribut non-clé**.
   - *Contre-exemple (invalide)* : `utilisateur(idUtilisateur, nom, idClasse, nomClasse, anneeClasse)` — `nomClasse` et `anneeClasse` dépendent d'`idClasse`, pas directement d'`idUtilisateur`.
   - *Corrigé (3FN)* : isoler `nomClasse` et `anneeClasse` dans la table `classe` et ne garder que la FK `#idClasse` dans `utilisateur`.

---

## 2. Le MPD (Modèle Physique de Données)

Le **MPD** est la traduction finale du MLD dans la syntaxe SQL du SGBDR choisi (MariaDB, MySQL, PostgreSQL) : types précis (`INT`, `VARCHAR(150)`, `DATETIME`, `DECIMAL(4,2)`), contraintes `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY ... ON DELETE CASCADE`, moteur `InnoDB` et index.

Pour la syntaxe SQL détaillée des contraintes et du DDL, consulte [[00 - Index SQL|Index SQL]].

---

## 3. Étude de cas intégrale : les 13 tables d'eduQuiz

> [!example] Dans tes projets BTS
> Dans `Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/docs/technique/conception.md` (section 5), ton modèle comporte **9 tables entités** et **4 tables de liaison N-N** (`passer`, `cibler`, `caracteriser`, `composer`), soit **13 tables** en 3FN !

### Schéma relationnel complet (Mermaid `erDiagram`)

```mermaid
erDiagram
    ROLE ||--o{ UTILISATEUR : "attribue"
    CLASSE ||--o{ UTILISATEUR : "inscrit"
    UTILISATEUR ||--o{ ENSEIGNEMENT : "enseigne"
    MATIERE ||--o{ ENSEIGNEMENT : "concerne"
    CLASSE ||--o{ ENSEIGNEMENT : "recoit"
    ENSEIGNEMENT ||--o{ QCM : "organise"

    UTILISATEUR ||--o{ PASSER : "effectue"
    QCM ||--o{ PASSER : "est_passe"

    QCM ||--o{ CIBLER : "cible"
    MOTSCLEF ||--o{ CIBLER : "est_cible"

    QCM ||--o{ COMPOSER : "contient"
    QUESTION ||--o{ COMPOSER : "est_dans"

    QUESTION ||--o{ CARACTERISER : "porte"
    MOTSCLEF ||--o{ CARACTERISER : "qualifie"

    QUESTION ||--o{ REPONSE_QUESTION : "propose"

    ROLE {
        int idRole PK
        varchar nomRole
    }
    CLASSE {
        int idClasse PK
        varchar nomClasse
        int maxEtudiantClasse
        int anneeClasse
    }
    MATIERE {
        int idMatiere PK
        varchar nomMatiere
    }
    MOTSCLEF {
        int idMotsClef PK
        varchar nomMotsClef
    }
    UTILISATEUR {
        int idUtilisateur PK
        varchar prenomUtilisateur
        varchar nomUtilisateur
        varchar emailUtilisateur UK
        varchar mdpUtilisateur
        int idRole FK
        int idClasse FK
    }
    ENSEIGNEMENT {
        int idEnseignement PK
        int idUtilisateur FK
        int idMatiere FK
        int idClasse FK
    }
    QCM {
        int idQcm PK
        varchar titreQcm
        text descriptionQcm
        datetime dateDebutQcm
        datetime dateFinQcm
        int nbQuestionsRequises
        boolean estValide
        int idEnseignement FK
    }
    QUESTION {
        int idQuestion PK
        varchar titreQuestion
        text descriptionQuestion
        varchar typeQuestion
    }
    REPONSE_QUESTION {
        int idReponse PK
        text contenuReponse
        boolean estCorrecte
        int idQuestion FK
    }
    PASSER {
        int idUtilisateur PK,FK
        int idQcm PK,FK
        decimal noteObtenue
        datetime datePassage
    }
    CIBLER {
        int idQcm PK,FK
        int idMotsClef PK,FK
    }
    CARACTERISER {
        int idQuestion PK,FK
        int idMotsClef PK,FK
    }
    COMPOSER {
        int idQcm PK,FK
        int idQuestion PK,FK
    }
```

### MLD textuel complet des 13 tables (notation normalisée BTS SIO)

**Tables principales (9 tables) :**
- `role` (**idRole**, nomRole)
- `classe` (**idClasse**, nomClasse, maxEtudiantClasse, anneeClasse)
- `matiere` (**idMatiere**, nomMatiere)
- `motsclef` (**idMotsClef**, nomMotsClef)
- `question` (**idQuestion**, titreQuestion, descriptionQuestion, typeQuestion)
- `reponseQuestion` (**idReponse**, contenuReponse, estCorrecte, *#idQuestion*)
- `utilisateur` (**idUtilisateur**, prenomUtilisateur, nomUtilisateur, emailUtilisateur, mdpUtilisateur, *#idRole*, *#idClasse*)
- `enseignement` (**idEnseignement**, *#idUtilisateur*, *#idMatiere*, *#idClasse*)
- `qcm` (**idQcm**, titreQcm, descriptionQcm, dateDebutQcm, dateFinQcm, nbQuestionsRequises, estValide, *#idEnseignement*)

**Tables de liaison N-N (4 tables) :**
- `passer` (**#idUtilisateur**, **#idQcm**, noteObtenue, datePassage) — *association porteuse de propriétés*
- `cibler` (**#idQcm**, **#idMotsClef**)
- `caracteriser` (**#idQuestion**, **#idMotsClef**)
- `composer` (**#idQcm**, **#idQuestion**)

> [!tip] Point fort architectural d'eduQuiz
> Remarque la finesse de la table `enseignement` : plutôt qu'une association ternaire complexe difficile à relier directement à `qcm`, tu as réifié l'affectation `(Formateur, Matière, Classe)` en une entité `enseignement` dotée de sa propre clé `idEnseignement`, ce qui simplifie proprement la clé étrangère `#idEnseignement` dans `qcm` !

---

> [!nav] Continuer la lecture
> [[07 - Diagrammes - MCD|← MCD]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[09 - Diagrammes - Gantt et PERT|Gantt et PERT →]]
