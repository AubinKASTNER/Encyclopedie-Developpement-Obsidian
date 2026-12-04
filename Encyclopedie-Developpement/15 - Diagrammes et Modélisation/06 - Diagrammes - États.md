---
langage: Diagrammes & Modélisation
categorie: Modélisation UML
niveau: Intermédiaire
tags:
  - uml
  - etats-transitions
  - state-machine
  - dynamique
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[05 - Diagrammes - Activité|← Activité]] [[07 - Diagrammes - MCD|MCD →]]

# 🔄 Diagrammes — États-Transitions

> [!info] Pourquoi du comment
> Le **diagramme d'états-transitions** (*State Machine Diagram*) décrit le **cycle de vie complet d'un seul objet métier** (une commande, une facture, un billet, un QCM) : tous les états qu'il peut prendre et les événements qui le font changer d'état.

---

## 1. Syntaxe exacte d'une transition

Une flèche entre deux états porte toujours une étiquette structurée ainsi :

```text
événement [garde] / action
```

- **Événement** : ce qui déclenche la transition (ex. `valider()`, `dateDebutAtteinte`).
- **`[garde]`** : condition booléenne optionnelle qui doit être vraie pour autoriser le passage (ex. `[nbQuestions == nbQuestionsRequises]`).
- **`/ action`** : effet secondaire déclenché lors du passage (ex. `/ figerQuestions()`).

---

## 2. Exemple concret : Cycle de vie d'un QCM dans eduQuiz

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

## 3. Comment choisir le bon diagramme dynamique ?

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

> [!nav] Continuer la lecture
> [[05 - Diagrammes - Activité|← Activité]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[07 - Diagrammes - MCD|MCD →]]
