---
langage: Diagrammes & Modélisation
categorie: Modélisation UML
niveau: Fondamental
tags:
  - uml
  - use-case
  - cas-utilisation
  - include
  - extend
  - conception
  - bts-sio
projets_bts:
  - eduQuiz
  - Crédit Céleste
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[Diagrammes - Contexte Statique et Dynamique|← Contexte]] [[Diagrammes - Diagramme de Classes UML|Diagramme de Classes →]]

# Diagrammes — Cas d'Utilisation (Use Case UML)

> [!info] Pourquoi du comment
> Le diagramme de **cas d'utilisation** (*Use Case Diagram*) exprime le **besoin fonctionnel** du point de vue des utilisateurs. Il répond à la question **« Quoi ? »** (quels services le système rend à chaque acteur) et jamais **« Comment ? »** (pas d'écran, pas de SQL, pas de code).

---

## 1. Anatomie d'un diagramme de cas d'utilisation

Un diagramme de cas d'utilisation repose sur quatre briques visuelles strictes :

1. **La frontière du système** (*System Boundary*) : un grand rectangle portant le nom de l'application (ex. `Système eduQuiz`). Tout ce qui est dedans est réalisé par l'application ; tout ce qui est dehors représente les acteurs.
2. **Les acteurs principaux (à gauche)** : ceux qui déclenchent le cas d'utilisation pour en obtenir une valeur métier (ex. `Étudiant`, `Formateur`, `Administrateur`).
3. **Les acteurs secondaires (à droite)** : les services externes sollicités *par* le système pour mener à bien une fonctionnalité (ex. `Serveur SMTP`, `Service de paiement`, `Annuaire LDAP`).
4. **Les cas d'utilisation (ellipses)** : chaque bulle représente une fonctionnalité complète ayant une valeur métier. Son nom commence toujours par un **verbe d'action à l'infinitif** (ex. *Passer un QCM*, *Générer un QCM*, *Consulter ses résultats*).

> [!tip] Bonne pratique — Héritage entre acteurs
> Si tous les utilisateurs connectés partagent les mêmes droits de base (se connecter, se déconnecter, modifier son mot de passe), crée un acteur abstrait `Utilisateur` dont héritent `Étudiant`, `Formateur` et `Administrateur`. Cela évite de tracer 15 traits qui se croisent !

---

## 2. Les 4 relations indispensables (et le sens des flèches !)

C'est **le point le plus évalué en BTS SIO**. Retiens absolument la signification et le sens exact de chaque flèche :

| Relation | Notation UML | Sens de la flèche | Signification | Exemple concret (eduQuiz) |
| :--- | :--- | :--- | :--- | :--- |
| **Association** | Trait plein `───` | Acteur ↔ Cas | L'acteur participe au cas d'utilisation. | `Étudiant` ─── *Passer un QCM* |
| **Inclusion** | Flèche pointillée `..>` + `<<include>>` | **Cas de base → Cas inclus** | Le cas inclus est **obligatoire** et exécuté systématiquement. | *Passer un QCM* `..> <<include>>` *S'authentifier* |
| **Extension** | Flèche pointillée `..>` + `<<extend>>` | **Cas d'extension → Cas de base** | Le cas d'extension est **optionnel / conditionnel**. | *Réinitialiser mot de passe* `..> <<extend>>` *S'authentifier* |
| **Généralisation** | Flèche pleine à triangle creux `──▷` | **Enfant → Parent** | Spécialisation d'un acteur ou d'un cas d'utilisation. | `Formateur` ──▷ `Utilisateur` |

> [!warning] PIÈGE CLASSIQUE D'EXAMEN — Le sens inversé de `<<extend>>` !
> C'est l'erreur n°1 en BTS SIO. Avec `<<extend>>`, la flèche **part de l'option et pointe VERS le cas de base** !
> Pourquoi ? Parce que le cas de base (*S'authentifier*) **ne sait pas** que l'extension existe : il peut fonctionner tout seul. C'est l'extension (*Réinitialiser mot de passe*) qui dépend du cas de base et vient s'y greffer sous condition.
>
> Astuce mnémotechnique :
> - **A `<<include>>` B** : « Pour faire A, je **dois** inclure B » (`A ──> B`).
> - **B `<<extend>>` A** : « B **étend** A dans un cas particulier » (`B ──> A`).

---

## 3. Exemple complet : cas d'utilisation d'eduQuiz

> [!example] Dans tes projets BTS
> Dans `docs/technique/conception.md` (section 3 et 4, `./media/casUtilisation.png`), tu as structuré **eduQuiz** autour de trois espaces métier (`/dashboard`, `/formateur`, `/admin`) protégés par authentification et RBAC. Voici le diagramme de cas d'utilisation complet et conforme UML :

```mermaid
flowchart LR
    U["Utilisateur"]
    ETU["Étudiant"] -->|"hérite de"| U
    FORM["Formateur"] -->|"hérite de"| U
    ADMIN["Administrateur"] -->|"hérite de"| U

    subgraph SYS["Système eduQuiz"]
        UC_AUTH(["S'authentifier"])
        UC_RESET(["Réinitialiser son mot de passe"])
        UC_PASS(["Passer un QCM"])
        UC_RES(["Consulter ses résultats"])
        UC_QUEST(["Gérer la banque de questions"])
        UC_GEN(["Configurer et générer un QCM"])
        UC_SUIVI(["Suivre les résultats des classes"])
        UC_ADMIN_U(["Gérer comptes et classes"])
        UC_ADMIN_REF(["Gérer matières et mots-clés"])

        UC_RESET -.->|"«extend»"| UC_AUTH
        UC_PASS -.->|"«include»"| UC_AUTH
        UC_RES -.->|"«include»"| UC_AUTH
        UC_QUEST -.->|"«include»"| UC_AUTH
        UC_GEN -.->|"«include»"| UC_AUTH
        UC_SUIVI -.->|"«include»"| UC_AUTH
        UC_ADMIN_U -.->|"«include»"| UC_AUTH
        UC_ADMIN_REF -.->|"«include»"| UC_AUTH
    end

    SMTP["Serveur SMTP<br/>(Acteur secondaire)"]

    U --- UC_AUTH
    ETU --- UC_PASS
    ETU --- UC_RES
    FORM --- UC_QUEST
    FORM --- UC_GEN
    FORM --- UC_SUIVI
    ADMIN --- UC_ADMIN_U
    ADMIN --- UC_ADMIN_REF
    UC_RESET --- SMTP
```

**Analyse des choix de modélisation :**
- *Passer un QCM* inclut obligatoirement *S'authentifier* (`<<include>>`) : un visiteur anonyme ne peut jamais accéder à `/qcm/passer/{id}`.
- *Réinitialiser son mot de passe* étend *S'authentifier* (`<<extend>>`) : cette branche ne se déclenche que si l'utilisateur clique sur « Mot de passe oublié ». Elle sollicite le `Serveur SMTP` (acteur secondaire à droite).
- La gestion fine (Créer / Modifier / Supprimer une question) est regroupée dans un cas d'utilisation de bon niveau de granularité (*Gérer la banque de questions*) au lieu de saturer le schéma avec 20 bulles CRUD.

---

## 4. La fiche descriptive textuelle d'un cas d'utilisation

Un schéma seul ne suffit jamais pour développer ou rédiger des tests. Chaque cas d'utilisation majeur s'accompagne d'une **fiche descriptive textuelle** structurée. Voici le modèle de référence BTS SIO appliqué à **eduQuiz** :

### Cas d'utilisation : *Passer un QCM*

| Rubrique | Description |
| :--- | :--- |
| **Identifiant / Nom** | `UC-01` — Passer un QCM |
| **Objectif** | Permettre à un étudiant de répondre à un QCM ouvert affecté à sa classe et d'obtenir sa note. |
| **Acteur principal** | Étudiant |
| **Acteurs secondaires** | Aucun |
| **Préconditions** | 1. L'étudiant est authentifié avec le rôle `Étudiant`.<br/>2. Au moins un QCM validé (`estValide = 1`) ciblant sa classe est dans sa fenêtre d'ouverture (`dateDebutQcm <= NOW() <= dateFinQcm`).<br/>3. L'étudiant n'a pas encore passé ce QCM. |
| **Postconditions (succès)** | Un enregistrement `(idUtilisateur, idQcm, noteObtenue, datePassage)` est inséré dans la table `passer`. Le QCM n'est plus repassable. |

**Scénario nominal (cas parfait) :**
1. L'étudiant accède à son tableau de bord (`/dashboard`).
2. Le système affiche la liste des QCM classés par état (*Ouverts*, *À venir*, *Fermés*).
3. L'étudiant sélectionne un QCM ouvert et clique sur *Passer*.
4. Le système vérifie les droits d'accès (RBAC, appartenance à la classe, créneau horaire, absence de passage antérieur) puis affiche les questions composées pour ce QCM.
5. L'étudiant coche ses réponses pour chaque question puis clique sur *Valider*.
6. Le système vérifie le jeton CSRF, corrige automatiquement les réponses par rapport à `reponseQuestion.estCorrecte`, calcule `noteObtenue` et enregistre le passage en base.
7. Le système redirige l'étudiant vers la page de récapitulatif et affiche sa note.

**Scénarios alternatifs :**
- **A1 — Réponses incomplètes (étape 5)** : L'étudiant valide sans répondre à toutes les questions. Le système affiche une demande de confirmation ou comptabilise `0` sur les questions non répondues selon la règle métier.

**Scénarios d'exception (erreurs) :**
- **E1 — QCM déjà passé ou fermé (étape 4 ou 6)** : Le temps imparti (`dateFinQcm`) est dépassé ou un passage existe déjà dans `passer`. Le système bloque l'enregistrement, affiche un message explicite et redirige vers `/dashboard`.
- **E2 — Accès non autorisé (étape 4)** : L'étudiant modifie l'URL `/qcm/passer/{id}` vers un QCM d'une autre classe. Le middleware d'autorisation renvoie une erreur HTTP `403 Forbidden`.
- **E3 — Session expirée ou jeton CSRF invalide (étape 6)** : Le système rejette la soumission et invite l'utilisateur à se reconnecter.

---

## 5. Erreurs classiques à éviter

1. **Modéliser un organigramme (chronologie)** : un Use Case ne décrit PAS « étape 1 → étape 2 → étape 3 ». Si tu te retrouves à tracer des flèches d'enchaînement entre 5 bulles, tu es en train de faire un **diagramme d'activité**, pas un Use Case !
2. **Créer trop de micro-bulles techniques** : « Cliquer sur le bouton Valider » ou « Vérifier le mot de passe en BDD » ne sont PAS des cas d'utilisation. Un cas d'utilisation correspond à un **objectif complet** pour l'utilisateur.
3. **Mettre `<<include>>` à la place de `<<extend>>`** : pose-toi toujours la question : « Est-ce que ça arrive à **100 %** des exécutions ? » Oui = `<<include>>`. Parfois / seulement si... = `<<extend>>`.
4. **Oublier la frontière du système** : sans rectangle englobant les ellipses, on ne distingue plus ce qui appartient à ton logiciel de son environnement.

---

## 🔗 Liens connexes

- [[00 - Index Diagrammes|Index Diagrammes]]
- [[Diagrammes - Contexte Statique et Dynamique]]
- [[Diagrammes - Diagramme de Classes UML]]
- [[Diagrammes - Séquence, Activité et États-Transitions]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- [[00 - Accueil]]

> [!nav] Continuer la lecture
> [[Diagrammes - Contexte Statique et Dynamique|← Contexte]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[Diagrammes - Diagramme de Classes UML|Diagramme de Classes →]]
