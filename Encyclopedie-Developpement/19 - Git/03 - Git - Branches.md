---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - branches
  - head
  - switch
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[02 - Git - Commandes|← Commandes]] [[04 - Git - Merge et Rebase|Merge et Rebase →]]

# 🌿 Git — Branches et Pointeur `HEAD`

## 1. Le pourquoi du comment : isoler chaque fonctionnalité sans casser `main`

> [!info] Pourquoi du comment
> Imagine que ton application fonctionne en production sur la branche `main`, et que tu commences une grosse refonte de la page de connexion. Si tu travailles directement sur `main` et qu'un bug urgent apparaît en production, impossible de le corriger proprement sans embarquer ton code inachevé !
>
> Les **branches** résolvent ce problème en créant des lignes de développement **indépendantes**. Dans Git, une branche ne duplique **aucun fichier** : ce n'est qu'un simple fichier texte de 41 octets contenant le hash SHA-1 du commit sur lequel elle pointe. Créer ou changer de branche est donc **quasi instantané**.

---

## 2. Comment fonctionnent les commits, les branches et `HEAD` ?

Dans Git, chaque commit pointe vers son **commit parent** (créant une chaîne chronologique appelée DAG — graphe orienté acyclique). Deux notions clés :

- Une **branche** (`main`, `feature/login`) est une étiquette mobile qui avance automatiquement à chaque nouveau commit.
- **`HEAD`** est un pointeur spécial qui indique **où tu te trouves actuellement** (en temps normal, il pointe vers le nom de la branche active).

```mermaid
flowchart LR
    C1["C1<br/>init"] --> C2["C2<br/>layout"]
    C2 --> C3["C3<br/>fix css"]
    C2 --> C4["C4<br/>form login"]
    C4 --> C5["C5<br/>auth PDO"]

    MAIN["Branche: main"] -.-> C3
    FEAT["Branche: feature/login"] -.-> C5
    HEAD["HEAD (actif)"] ==> FEAT
```

Ici, tu travailles sur `feature/login`. Si tu exécutes un nouveau `git commit`, un commit `C6` sera créé avec `C5` comme parent, et `feature/login` avancera vers `C6` sans toucher à `main`.

---

## 3. Gérer les branches (`branch` et `switch`)

Depuis Git 2.23, la commande recommandée pour changer de branche est **`git switch`** (plus claire que l'ancienne commande couteau-suisse `git checkout`).

```bash
# Lister les branches locales (* indique la branche active)
git branch

# Lister toutes les branches (locales + distantes suivies)
git branch -a

# Créer une nouvelle branche et basculer immédiatement dessus
git switch -c feature/inscription
# (Équivalent historique encore très répandu : git checkout -b feature/inscription)

# Basculer sur une branche existante
git switch main

# Revenir rapidement sur la branche précédente
git switch -

# Renommer la branche courante
git branch -m feature/auth-inscription

# Supprimer une branche déjà fusionnée (sécurisé)
git branch -d feature/auth-inscription

# Forcer la suppression d'une branche NON fusionnée (attention : perte potentielle)
git branch -D experience-ratee
```

---

> [!example] Dans tes projets BTS
> Dans **`AP-PHP` (eduQuiz)**, vous travaillez en binôme avec une organisation dédiée par branches visible directement dans `.github/workflows/doxygen.yml` :
> - `main` : branche stable de référence (livrable propre).
> - `dev` : branche d'intégration commune.
> - `dev-aubin` et `dev-ali` : vos branches de travail respectives, fusionnées dans `dev` puis `main` via Pull Request pour éviter d'écraser le code de l'autre.

> [!warning] Point de vigilance : l'état *Detached HEAD*
> Si tu fais `git checkout a3f91c2` directement sur un **hash de commit** au lieu d'un nom de branche, Git affiche `You are in 'detached HEAD' state`. Tu peux lire et tester le code sans danger, mais **tout commit effectué dans cet état risque d'être perdu** dès que tu reviendras sur `main`. Si tu veux garder des modifications faites en *Detached HEAD*, crée aussitôt une branche depuis cet endroit : `git switch -c ma-branche-sauvee`.

---

> [!nav] Continuer la lecture
> [[02 - Git - Commandes|← Commandes]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[04 - Git - Merge et Rebase|Merge et Rebase →]]
