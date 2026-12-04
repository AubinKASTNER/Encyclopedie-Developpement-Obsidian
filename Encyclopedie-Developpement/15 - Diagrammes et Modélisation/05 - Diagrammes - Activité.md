---
langage: Diagrammes & Modélisation
categorie: Modélisation UML
niveau: Intermédiaire
tags:
  - uml
  - diagramme-activite
  - workflow
  - swimlanes
  - dynamique
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[04 - Diagrammes - Séquence|← Séquence]] [[06 - Diagrammes - États|États →]]

# 🔀 Diagrammes — Diagramme d'Activité

> [!info] Pourquoi du comment
> Le **diagramme d'activité** modélise le déroulement d'un **processus métier** ou d'un **algorithme complexe**. Contrairement au diagramme de séquence, il ne s'intéresse pas aux messages techniques entre objets, mais à la **logique des étapes**, aux embranchements et au parallélisme.

---

## 1. Éléments graphiques clés

| Élément | Rôle |
| :--- | :--- |
| **Nœud initial** (disque plein) / **Nœud final** (cible) | Point d'entrée et de sortie du processus. |
| **Action / Activité** (rectangle aux coins arrondis) | Une étape du processus (*Sélectionner les mots-clés*, *Générer le QCM*). |
| **Décision / Fusion** (losange) | Embranchement conditionnel avec des gardes mutuellement exclusives (`[Nb questions suffisant]`, `[Insuffisant]`). |
| **Fork / Join** (barre noire épaisse) | Démarre plusieurs activités **en parallèle** (*fork*), puis attend qu'elles soient toutes terminées (*join*). |
| **Couloirs d'activité (*Swimlanes*)** | Colonnes ou bandes séparant les responsabilités de chaque acteur/composant. |

---

## 2. Exemple concret : Workflow de création et validation d'un QCM (eduQuiz)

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

> [!nav] Continuer la lecture
> [[04 - Diagrammes - Séquence|← Séquence]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[06 - Diagrammes - États|États →]]
