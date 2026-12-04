---
langage: Diagrammes & Modélisation
categorie: Modélisation UML
niveau: Intermédiaire
tags:
  - uml
  - diagramme-sequence
  - dynamique
  - bts-sio
projets_bts:
  - eduQuiz
  - Crédit Céleste
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[03 - Diagrammes - Classes|← Classes]] [[05 - Diagrammes - Activité|Activité →]]

# ⏱️ Diagrammes — Diagramme de Séquence

> [!info] Pourquoi du comment
> Le diagramme de classes montre la **structure** statique, mais ne dit pas *dans quel ordre* les opérations s'exécutent. Le **diagramme de séquence** représente les interactions entre acteurs et objets **au fil du temps** (le temps s'écoule toujours de haut en bas).

---

## 1. Séquence Système vs Séquence Détaillé

| Type | Niveau de détail | Participants | Quand l'utiliser ? |
| :--- | :--- | :--- | :--- |
| **Diagramme de Séquence Système (DSS)** | Macro (boîte noire) | Acteur(s) ↔ `:Système` | Phase d'analyse (pour détailler un cas d'utilisation, comme dans `eduQuiz/docs/technique/conception.md`). |
| **Diagramme de Séquence Détaillé** | Micro (conception) | Acteur ↔ Contrôleur ↔ Middleware ↔ Modèle ↔ BDD | Phase de conception technique avant le codage. |

---

## 2. Notations essentielles à maîtriser

- **Ligne de vie** (*lifeline*) : trait vertical pointillé sous chaque participant.
- **Barre d'activation** : rectangle vertical sur la ligne de vie indiquant que le composant est en cours d'exécution.
- **Message synchrone** (`->>`) : l'émetteur attend la réponse avant de continuer (appel de méthode ou requête HTTP).
- **Message de retour** (`-->>`) : flèche pointillée renvoyant le résultat.
- **Création / Destruction** : création dynamique d'un objet (`<<create>>`) ou fin de vie marquée par une croix `X`.

---

## 3. Les 4 fragments combinés (cadres logiques)

| Fragment | Équivalent en code | Usage |
| :--- | :--- | :--- |
| **`alt` / `else`** | `if (...) { ... } else { ... }` | Choix exclusif entre plusieurs branches selon une garde `[condition]`. |
| **`opt`** | `if (...) { ... }` | Bloc optionnel exécuté seulement si la condition est vraie. |
| **`loop`** | `for` / `while` / `foreach` | Répétition d'une séquence d'échanges (ex. correction de chaque question). |
| **`ref`** | Appel de fonction | Référence vers un autre diagramme de séquence (ex. `ref : S'authentifier`) pour éviter de le redessiner. |

---

## 4. Exemple détaillé : Authentification & Passage d'un QCM dans eduQuiz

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

> [!nav] Continuer la lecture
> [[03 - Diagrammes - Classes|← Classes]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[05 - Diagrammes - Activité|Activité →]]
