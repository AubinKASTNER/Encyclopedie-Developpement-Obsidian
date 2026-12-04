---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - merge
  - rebase
  - fast-forward
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[03 - Git - Branches|← Branches]] [[05 - Git - Conflits et Stash|Conflits et Stash →]]

# 🔀 Git — Fusion (`Merge`) et `Rebase`

## 1. Fusionner des branches avec `git merge`

Pour rapatrier le travail d'une branche `feature/login` dans `main`, tu te places **d'abord sur la branche qui reçoit** (`main`), puis tu lances `git merge`. Git utilise automatiquement l'une des deux stratégies suivantes :

### Fusion *Fast-Forward* (avance rapide)

Si **aucun nouveau commit** n'a été fait sur `main` depuis la création de `feature/login`, Git n'a rien à fusionner : il se contente d'avancer le pointeur `main` jusqu'à `C4`.

```mermaid
flowchart LR
    subgraph AVANT["Avant git merge (Fast-Forward possible)"]
        direction LR
        A1["C1"] --> A2["C2"]
        A2 --> A3["C3"]
        A3 --> A4["C4"]
        M1["main"] -.-> A2
        F1["feature/login"] -.-> A4
    end

    subgraph APRES["Après git switch main && git merge feature/login"]
        direction LR
        B1["C1"] --> B2["C2"]
        B2 --> B3["C3"]
        B3 --> B4["C4"]
        M2["main"] -.-> B4
        F2["feature/login"] -.-> B4
    end

    AVANT --> APRES
```

### Fusion *3-Way Merge* (avec *Merge Commit*)

Si `main` **et** `feature/login` ont toutes deux avancé de leur côté, les historiques ont divergé. Git compare alors 3 points (l'ancêtre commun `C2`, le sommet de `main` `C3` et le sommet de `feature/login` `C5`) et crée un **commit de fusion (`M`)** possédant **deux parents**.

```mermaid
flowchart LR
    C1["C1"] --> C2["C2 (ancêtre commun)"]
    C2 --> C3["C3 (sur main)"]
    C2 --> C4["C4"]
    C4 --> C5["C5 (sur feature/login)"]
    C3 --> M["M (Merge Commit)"]
    C5 --> M
    MAIN["HEAD -> main"] -.-> M
```

```bash
# 1. Se placer sur la branche cible (celle qui reçoit)
git switch main

# 2. Fusionner la branche de fonctionnalité
git merge feature/login

# Variante : forcer un Merge Commit même si un Fast-Forward était possible
# (utile pour garder une trace explicite de l'existence de la branche dans l'historique)
git merge --no-ff feature/login

# 3. Nettoyer la branche fusionnée
git branch -d feature/login
```

---

## 2. Linéariser l'historique avec `git rebase`

Au lieu de créer un *Merge Commit*, **`git rebase`** déplace la base de ta branche : il prend tes commits locaux (`C4`, `C5`) et les **rejoue un par un** au-dessus du dernier commit de `main` (`C3`), créant de nouveaux commits (`C4'`, `C5'`) avec de nouveaux hashs.

```mermaid
flowchart LR
    subgraph AVANT["Avant rebase (historique divergé)"]
        direction LR
        A1["C1"] --> A2["C2"]
        A2 --> A3["C3 (main)"]
        A2 --> A4["C4"]
        A4 --> A5["C5 (feature)"]
    end

    subgraph APRES["Après git rebase main (sur feature)"]
        direction LR
        B1["C1"] --> B2["C2"]
        B2 --> B3["C3 (main)"]
        B3 --> B4["C4'"]
        B4 --> B5["C5' (feature)"]
    end

    AVANT --> APRES
```

```bash
# Se placer sur ta branche locale de travail
git switch feature/login

# Rejouer tes commits par-dessus les nouveautés de main
git rebase main

# En cas de conflit pendant un rebase :
# 1. Corriger le fichier puis : git add <fichier>
# 2. Poursuivre le rebase :
git rebase --continue

# Ou annuler complètement le rebase et revenir exactement à l'état initial :
git rebase --abort
```

---

## 3. Comparatif : `git merge` vs `git rebase`

| Critère | `git merge` | `git rebase` |
| :--- | :--- | :--- |
| **Historique** | Fidèle à la chronologie réelle (arborescent avec *merge commits*) | **Strictement linéaire**, très lisible (`git log` propre) |
| **Réécriture des hashs** | Non (aucun commit existant n'est modifié) | **Oui** (`C4` et `C5` deviennent `C4'` et `C5'`) |
| **Usage recommandé** | Intégrer une branche terminée dans `main` / `dev` | Mettre à jour **sa branche locale privée** avant une Pull Request |
| **Risque en équipe** | Très faible | Élevé si appliqué à une branche déjà partagée |

> [!warning] La règle d'or du Rebase
> **Ne rebase JAMAIS une branche publique / partagée** (`main`, `dev`, ou une branche sur laquelle un collègue travaille déjà). Comme le rebase change les hashs des commits, tu casserais l'historique de toute ton équipe !

---

> [!nav] Continuer la lecture
> [[03 - Git - Branches|← Branches]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[05 - Git - Conflits et Stash|Conflits et Stash →]]
