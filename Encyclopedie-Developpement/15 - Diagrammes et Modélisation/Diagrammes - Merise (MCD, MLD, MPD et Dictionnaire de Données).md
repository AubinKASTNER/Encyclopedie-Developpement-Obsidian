---
langage: Diagrammes & Modélisation
categorie: Modélisation Merise
niveau: Fondamental
tags:
  - merise
  - mcd
  - mld
  - mpd
  - dictionnaire-donnees
  - normalisation
  - cardinalites
  - sql
  - bts-sio
projets_bts:
  - eduQuiz
  - LOCAFLOT
  - Hôtel Neptune
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[Diagrammes - Séquence, Activité et États-Transitions|← Séquence & États]] [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)|Gantt, PERT & Architecture →]]

# Diagrammes — Merise (MCD, MLD, MPD et Dictionnaire de Données)

> [!info] Pourquoi du comment
> **Merise** est la méthode de référence en France et en BTS SIO pour concevoir une **base de données relationnelle** propre, sans redondance et sans anomalie. Elle décompose la conception en quatre étapes rigoureuses : **Règles de gestion & Dictionnaire** → **MCD** → **MLD** → **MPD**.
>
> *Cette fiche complète [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]] en détaillant toute la méthodologie Merise, le dictionnaire de données, les 4 règles de passage et l'étude de cas intégrale des 13 tables d'**eduQuiz**.*

---

## 1. Étape 1 — Règles de gestion et Dictionnaire des données

Avant de tracer le moindre rectangle, on extrait du cahier des charges les **règles de gestion** (contraintes métier qui dictent les cardinalités), puis on recense toutes les données élémentaires dans un **dictionnaire des données**.

### Exemples de règles de gestion (eduQuiz)
- **RG1** : Un utilisateur possède exactement un rôle (`Étudiant`, `Formateur`, `Administrateur`). Un rôle peut être attribué à zéro ou plusieurs utilisateurs.
- **RG2** : Un étudiant appartient à une classe ; un formateur ou un administrateur peut n'être rattaché à aucune classe (`0,1`).
- **RG3** : Un étudiant peut passer zéro ou plusieurs QCM ; un QCM peut être passé par zéro ou plusieurs étudiants. Chaque passage mémorise la **note obtenue** et la **date de passage**.

### Tableau modèle du Dictionnaire des données

Un dictionnaire épuré respecte trois règles : **aucune donnée calculée** (ex. on ne stocke pas une moyenne de classe), **aucun synonyme** (un seul nom par donnée) et **aucun polysème** (un nom unique pour deux concepts différents).

| Code (Nom) | Signification | Type | Taille | Contrainte / Règle de gestion |
| :--- | :--- | :--- | :--- | :--- |
| `idUtilisateur` | Identifiant unique d'un utilisateur | Numérique (ENTIER) | — | Clé primaire, auto-incrémentée |
| `prenomUtilisateur` | Prénom de l'utilisateur | Alphabétique | 50 | Obligatoire (`NOT NULL`) |
| `nomUtilisateur` | Nom de famille | Alphabétique | 50 | Obligatoire (`NOT NULL`) |
| `emailUtilisateur` | Adresse e-mail de connexion | Alphanumérique | 150 | Obligatoire, **Unique** (`UNIQUE`) |
| `mdpUtilisateur` | Mot de passe haché (`bcrypt` / `Argon2`) | Alphanumérique | 255 | Obligatoire, jamais stocké en clair |
| `dateDebutQcm` | Date et heure d'ouverture du QCM | Date/Heure | — | Obligatoire |
| `dateFinQcm` | Date et heure de fermeture du QCM | Date/Heure | — | Obligatoire, `> dateDebutQcm` |
| `noteObtenue` | Note obtenue par un étudiant à un QCM | Décimal | (4,2) | Comprise entre `0.00` et `20.00` |
| `estValide` | Indique si le QCM est publié par le formateur | Booléen | 1 | Défaut `0` (brouillon) |

---

## 2. Étape 2 — Le MCD (Modèle Conceptuel de Données)

Le **MCD** représente les données de façon totalement **indépendante de la technologie SQL** :
- **Entité** (rectangle) : objet métier (ex. `UTILISATEUR`, `QCM`, `FORMATION` dans **JPO**, `CHAMBRE` dans **Hôtel Neptune**).
- **Identifiant** : propriété <u>soulignée</u> en haut de l'entité qui identifie chaque occurrence de façon unique.
- **Association** (ovale / hexagone) : verbe reliant deux (ou plusieurs) entités. Elle peut **porter des propriétés** si et seulement si l'association est de type **N-N** (ex. `noteObtenue` et `datePassage` sur `passer` dans **eduQuiz**, ou `dateLocation` sur `louer` dans **LOCAFLOT**).
- **Cardinalités Merise** : couple `(min, max)` placé sur chaque patte reliant une entité à une association :
  - `0,1` : au minimum 0, au maximum 1.
  - `1,1` : exactement 1.
  - `0,n` : zéro ou plusieurs.
  - `1,n` : au moins 1, jusqu'à plusieurs.

> [!warning] PIÈGE MAJEUR D'EXAMEN — Sens des cardinalités : Merise vs UML !
> C'est l'inversion la plus fréquente entre le cours de BDD et le cours de POO ! Les cardinalités sont placées **à l'exact opposé** :
>
> - **En Merise (MCD)**, la cardinalité se lit **depuis l'entité proche** : on se place dans `UTILISATEUR` et on regarde vers `CLASSE` → *« Un utilisateur appartient à **0 ou 1** classe »* → on écrit **`0,1` du côté d'`UTILISATEUR`** !
> - **En UML (Diagramme de classes)**, la multiplicité se place **du côté de la cible** → *« Un utilisateur appartient à **0 ou 1** classe »* → on écrit **`0..1` du côté de `CLASSE`** !

Voici le comparatif visuel à retenir pour toujours :

```text
MERISE (MCD) :   [UTILISATEUR] ──(0,1)── <appartenir> ──(0,n)── [CLASSE]
                 (un utilisateur a 0..1 classe)       (une classe a 0..n utilisateurs)

UML (Classes) :  [Utilisateur] ───────── 0..*      0..1 ─────── [Classe]
                 (une classe a 0..* utilisateurs)     (un utilisateur a 0..1 classe)
```

---

## 3. Étape 3 — Passage MCD → MLD (les 4 cas) et Normalisation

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

## 4. Étape 4 — Le MPD (Modèle Physique de Données)

Le **MPD** est la traduction finale du MLD dans la syntaxe SQL du SGBDR choisi (MariaDB, MySQL, PostgreSQL) : types précis (`INT`, `VARCHAR(150)`, `DATETIME`, `DECIMAL(4,2)`), contraintes `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY ... ON DELETE CASCADE`, moteur `InnoDB` et index.

Pour la syntaxe SQL détaillée des contraintes et du DDL, consulte [[SQL - DDL - Création de Tables, Types et Contraintes]].

---

## 5. Étude de cas intégrale : les 13 tables d'eduQuiz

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

## 🔗 Liens connexes

- [[00 - Index Diagrammes|Index Diagrammes]]
- [[00 - Index SQL|Index SQL]] — Index complet du chapitre SQL & Bases de Données
- [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]] — Fiche BDD dédiée à la normalisation et à l'intégrité
- [[SQL - DDL - Création de Tables, Types et Contraintes]] — Traduction concrète du MLD/MPD en `CREATE TABLE`
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]] — Exploiter les clés étrangères et tables N-N en `JOIN`
- [[SQL - DML, Transactions, Administration et Sécurité]] — Manipulation, droits et contraintes en production
- [[Diagrammes - Diagramme de Classes UML]] — Comparaison Classes UML ↔ Modèle relationnel
- [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)]]
- [[00 - Accueil]]

> [!nav] Continuer la lecture
> [[Diagrammes - Séquence, Activité et États-Transitions|← Séquence & États]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[Diagrammes - Gestion de Projet (Gantt, PERT et Architecture)|Gantt, PERT & Architecture →]]
