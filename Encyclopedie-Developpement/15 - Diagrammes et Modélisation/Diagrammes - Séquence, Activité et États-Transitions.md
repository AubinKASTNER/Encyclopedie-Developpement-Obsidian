---
langage: Diagrammes & Modélisation
categorie: Modélisation UML
niveau: Intermédiaire
tags:
  - uml
  - diagramme-sequence
  - diagramme-activite
  - etats-transitions
  - dynamique
  - workflow
  - bts-sio
projets_bts:
  - eduQuiz
  - Crédit Céleste
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[Diagrammes - Diagramme de Classes UML|← Diagramme de Classes]] [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)|Merise →]]

# Diagrammes — Séquence, Activité et États-Transitions

> [!info] Pourquoi du comment
> Le diagramme de classes montre la **structure** statique, mais ne dit pas *dans quel ordre* les opérations s'exécutent. Les trois diagrammes dynamiques d'UML répondent chacun à une facette du comportement : **les échanges chronologiques** (Séquence), **l'enchaînement d'un processus métier** (Activité) et **le cycle de vie d'un objet** (États-Transitions).

---

## 1. Le diagramme de séquence

Le **diagramme de séquence** représente les interactions entre acteurs et objets **au fil du temps** (le temps s'écoule toujours de haut en bas).

### Séquence Système vs Séquence Détaillé

| Type | Niveau de détail | Participants | Quand l'utiliser ? |
| :--- | :--- | :--- | :--- |
| **Diagramme de Séquence Système (DSS)** | Macro (boîte noire) | Acteur(s) ↔ `:Système` | Phase d'analyse (pour détailler un cas d'utilisation, comme dans `eduQuiz/docs/technique/conception.md`). |
| **Diagramme de Séquence Détaillé** | Micro (conception) | Acteur ↔ Contrôleur ↔ Middleware ↔ Modèle ↔ BDD | Phase de conception technique avant le codage. |

### Notations essentielles à maîtriser

- **Ligne de vie** (*lifeline*) : trait vertical pointillé sous chaque participant.
- **Barre d'activation** : rectangle vertical sur la ligne de vie indiquant que le composant est en cours d'exécution.
- **Message synchrone** (`->>`) : l'émetteur attend la réponse avant de continuer (appel de méthode ou requête HTTP).
- **Message de retour** (`-->>`) : flèche pointillée renvoyant le résultat.
- **Création / Destruction** : création dynamique d'un objet (`<<create>>`) ou fin de vie marquée par une croix `X`.

### Les 4 fragments combinés (cadres logiques)

| Fragment | Équivalent en code | Usage |
| :--- | :--- | :--- |
| **`alt` / `else`** | `if (...) { ... } else { ... }` | Choix exclusif entre plusieurs branches selon une garde `[condition]`. |
| **`opt`** | `if (...) { ... }` | Bloc optionnel exécuté seulement si la condition est vraie. |
| **`loop`** | `for` / `while` / `foreach` | Répétition d'une séquence d'échanges (ex. correction de chaque question). |
| **`ref`** | Appel de fonction | Référence vers un autre diagramme de séquence (ex. `ref : S'authentifier`) pour éviter de le redessiner. |

### Exemple détaillé : Authentification & Passage d'un QCM dans eduQuiz

> [!example] Dans tes projets BTS
> Dans `docs/technique/conception.md` (`./media/DiagrammeSequenceSysteme.svg`), tu as déjà produit le diagramme de séquence système d'**eduQuiz**. Voici la version **détaillée** illustrant le passage complet à travers ton routeur, tes middlewares (`AuthMiddleware`, `AuthorizationMiddleware`, `CsrfMiddleware`), ton contrôleur et PDO/MariaDB :

```mermaid
sequenceDiagram
    actor ETU as "Étudiant"
    participant CTRL as "QcmController"
    participant MW as "Auth / RBAC / CSRF"
    participant MODEL as "QcmModel (PDO)"
    participant DB as "MariaDB (eduQuiz)"

    ETU->>CTRL: POST /login (email, motDePasse)
    activate CTRL
    CTRL->>MODEL: findByEmail(email)
    activate MODEL
    MODEL->>DB: SELECT * FROM utilisateur WHERE email = ?
    DB-->>MODEL: Ligne utilisateur (hash + role)
    MODEL-->>CTRL: Utilisateur
    deactivate MODEL

    alt Mot de passe valide (password_verify)
        CTRL-->>ETU: 302 Redirect /dashboard (Session créée)
    else Identifiants invalides
        CTRL-->>ETU: 401 Message d'erreur générique
    end
    deactivate CTRL

    ETU->>CTRL: POST /qcm/passer/12 (réponses + token CSRF)
    activate CTRL
    CTRL->>MW: Vérifier Session, Rôle Étudiant et CSRF
    activate MW

    alt Contrôles de sécurité OK
        MW-->>CTRL: Accès autorisé
        deactivate MW
        CTRL->>MODEL: verifierEligibilite(idUser, 12)
        activate MODEL
        MODEL->>DB: SELECT COUNT(*) FROM passer WHERE idUtilisateur=? AND idQcm=?
        DB-->>MODEL: 0 (non passé)
        MODEL-->>CTRL: Éligible

        loop Pour chaque question du QCM
            CTRL->>MODEL: verifierReponses(idQuestion, choix)
            MODEL->>DB: SELECT estCorrecte FROM reponseQuestion WHERE idQuestion=?
            DB-->>MODEL: Résultats attendus
            MODEL-->>CTRL: Points de la question
        end

        CTRL->>MODEL: enregistrerPassage(idUser, 12, note)
        MODEL->>DB: INSERT INTO passer VALUES (?, ?, ?, NOW())
        DB-->>MODEL: OK
        MODEL-->>CTRL: Note finale enregistrée
        deactivate MODEL

        opt Notification par e-mail activée
            CTRL-->>ETU: Envoi récapitulatif de la note
        end

        CTRL-->>ETU: 200 Affichage de la note obtenue
    else Rôle interdit ou jeton CSRF invalide
        MW-->>CTRL: Rejet (403 Forbidden)
        CTRL-->>ETU: 403 Accès refusé
    end
    deactivate CTRL
```

---

## 2. Le diagramme d'activité

Le **diagramme d'activité** modélise le déroulement d'un **processus métier** ou d'un **algorithme complexe**. Contrairement au diagramme de séquence, il ne s'intéresse pas aux messages techniques entre objets, mais à la **logique des étapes**, aux embranchements et au parallélisme.

### Éléments graphiques clés

| Élément | Rôle |
| :--- | :--- |
| **Nœud initial** (disque plein) / **Nœud final** (cible) | Point d'entrée et de sortie du processus. |
| **Action / Activité** (rectangle aux coins arrondis) | Une étape du processus (*Sélectionner les mots-clés*, *Générer le QCM*). |
| **Décision / Fusion** (losange) | Embranchement conditionnel avec des gardes mutuellement exclusives (`[Nb questions suffisant]`, `[Insuffisant]`). |
| **Fork / Join** (barre noire épaisse) | Démarre plusieurs activités **en parallèle** (*fork*), puis attend qu'elles soient toutes terminées (*join*). |
| **Couloirs d'activité (*Swimlanes*)** | Colonnes ou bandes séparant les responsabilités de chaque acteur/composant. |

### Exemple concret : Workflow de création et validation d'un QCM (eduQuiz)

Voici le processus complet en **couloirs d'activité** (*Formateur* vs *Système eduQuiz*), incluant une décision et un parallélisme (*fork / join*) :

```mermaid
flowchart TD
    subgraph FORM["Couloir : Formateur"]
        START(("Début")) --> A1["Créer un nouveau QCM<br/>(titre, dates, nbQuestionsRequises)"]
        A1 --> A2["Choisir la classe,<br/>la matière et les mots-clés"]
        A2 --> A4
        A5["Compléter la banque<br/>de questions"] --> A2
        A7["Relire le QCM généré"] --> D2{"QCM conforme ?"}
        D2 -->|"[Non : modifier]"| A2
        D2 -->|"[Oui : valider]"| A8["Cliquer sur Valider (estValide = 1)"]
    end

    subgraph SYS["Couloir : Système eduQuiz"]
        A4["Rechercher les questions<br/>correspondant aux mots-clés"] --> D1{"Stock >= nbQuestionsRequises ?"}
        D1 -->|"[Non]"| A5
        D1 -->|"[Oui]"| A6["Tirer aléatoirement les questions<br/>et peupler la table composer"]
        A6 --> A7
        A8 --> FORK["=== Fork (parallèle) ==="]
        FORK --> P1["Mettre à jour qcm.estValide = 1"]
        FORK --> P2["Rendre le QCM visible<br/>dans le planning des étudiants"]
        P1 --> JOIN["=== Join (synchronisation) ==="]
        P2 --> JOIN
        JOIN --> FIN((("Fin")))
    end
```

---

## 3. Le diagramme d'états-transitions

Le **diagramme d'états-transitions** (*State Machine Diagram*) décrit le **cycle de vie complet d'un seul objet métier** (une commande, une facture, un billet, un QCM) : tous les états qu'il peut prendre et les événements qui le font changer d'état.

### Syntaxe exacte d'une transition

Une flèche entre deux états porte toujours une étiquette structurée ainsi :

```text
événement [garde] / action
```

- **Événement** : ce qui déclenche la transition (ex. `valider()`, `dateDebutAtteinte`).
- **`[garde]`** : condition booléenne optionnelle qui doit être vraie pour autoriser le passage (ex. `[nbQuestions == nbQuestionsRequises]`).
- **`/ action`** : effet secondaire déclenché lors du passage (ex. `/ figerQuestions()`).

### Exemple concret : Cycle de vie d'un QCM dans eduQuiz

> [!example] Dans tes projets BTS
> Dans `docs/technique/conception.md` (section 1 et 3), tu as défini visuellement les états d'un QCM sur le tableau de bord étudiant : **À venir / Planifié** (`#F2F2F7`), **Ouvert** (`#EDF4FF`) et **Fermé** (`#FDECEC`), complétés côté formateur par `estValide` (Brouillon) et l'archivage en fin d'année.

```mermaid
stateDiagram-v2
    [*] --> Brouillon : Formateur crée le QCM

    Brouillon --> Brouillon : Modifier paramètres / régénérer questions
    Brouillon --> Planifié : valider() [estValide == 1 et NOW avant dateDebut] / verrouillerSujet()
    Brouillon --> Ouvert : valider() [estValide == 1 et dateDebut ≤ NOW ≤ dateFin] / publier()

    Planifié --> Brouillon : dépublier() [aucunPassage]
    Planifié --> Ouvert : dateDebutAtteinte [NOW ≥ dateDebut] / activerPassages()

    Ouvert --> Fermé : dateFinAtteinte [NOW après dateFin] / bloquerSoumissions()
    Ouvert --> Fermé : cloturerManuellement() / figerNotes()

    Fermé --> Archivé : archiverFinAnnee() / passerEnLectureSeule()
    Archivé --> [*]
```

---

## 4. Comment choisir le bon diagramme dynamique ?

| Situation rencontrée | Diagramme à choisir |
| :--- | :--- |
| « Je veux montrer comment mon contrôleur, mon middleware et ma BDD échangent lors d'une requête HTTP. » | **Diagramme de séquence** |
| « Je veux décrire un processus métier complexe impliquant plusieurs acteurs, des décisions et des tâches en parallèle. » | **Diagramme d'activité** |
| « Je veux lister tous les statuts possibles d'une commande / d'un QCM et les règles pour passer d'un statut à l'autre. » | **Diagramme d'états-transitions** |

> [!warning] Erreurs classiques en examen BTS SIO
> 1. **Mélanger plusieurs objets dans un diagramme d'états-transitions** : un diagramme d'états modélise **un seul** objet (ex. `Qcm`), pas à la fois l'étudiant et le QCM !
> 2. **Nommer un état avec un verbe d'action** : un état est un **adjectif ou participe passé** (*Brouillon*, *Planifié*, *Ouvert*, *Fermé*). Les verbes d'action vont sur les **transitions** (`valider()`, `clôturer()`).
> 3. **Oublier la garde dans un `alt` ou un losange** : chaque branche de sortie d'un choix doit afficher sa condition entre crochets `[...]`.

---

## 🔗 Liens connexes

- [[00 - Index Diagrammes|Index Diagrammes]]
- [[Diagrammes - Diagramme de Classes UML]]
- [[Diagrammes - Cas d'Utilisation (Use Case UML)]]
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]]
- [[PHP - Architecture MVC et Routage]]
- [[00 - Accueil]]

> [!nav] Continuer la lecture
> [[Diagrammes - Diagramme de Classes UML|← Diagramme de Classes]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)|Merise →]]
