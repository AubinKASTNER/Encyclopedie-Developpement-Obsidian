---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - branches
  - merge
  - rebase
  - conflits
  - stash
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[Git - Concepts, Zones, Installation et Commandes de Base|← Concepts & Bases]] [[Git - Travail Collaboratif, Dépôts Distants et Workflows (GitHub)|Travail Collaboratif →]]

# Git — Branches, Fusion (Merge), Rebase et Résolution de Conflits

## Le pourquoi du comment : isoler chaque fonctionnalité sans casser `main`

> [!info] Pourquoi du comment
> Imagine que ton application fonctionne en production sur la branche `main`, et que tu commences une grosse refonte de la page de connexion. Si tu travailles directement sur `main` et qu'un bug urgent apparaît en production, impossible de le corriger proprement sans embarquer ton code inachevé !
>
> Les **branches** résolvent ce problème en créant des lignes de développement **indépendantes**. Dans Git, une branche ne duplique **aucun fichier** : ce n'est qu'un simple fichier texte de 41 octets contenant le hash SHA-1 du commit sur lequel elle pointe. Créer ou changer de branche est donc **quasi instantané**.

---

## Comment fonctionnent les commits, les branches et `HEAD` ?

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

## Gérer les branches (`branch` et `switch`)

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

## Fusionner des branches avec `git merge`

Pour rapatrier le travail d'une branche `feature/login` dans `main`, tu te places **d'abord sur la branche qui reçoit** (`main`), puis tu lances `git merge`. Git utilise automatiquement l'une des deux stratégies suivantes :

### 1. Fusion *Fast-Forward* (avance rapide)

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

### 2. Fusion *3-Way Merge* (avec *Merge Commit*)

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

## Linéariser l'historique avec `git rebase`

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

### Comparatif : `git merge` vs `git rebase`

| Critère | `git merge` | `git rebase` |
| :--- | :--- | :--- |
| **Historique** | Fidèle à la chronologie réelle (arborescent avec *merge commits*) | **Strictement linéaire**, très lisible (`git log` propre) |
| **Réécriture des hashs** | Non (aucun commit existant n'est modifié) | **Oui** (`C4` et `C5` deviennent `C4'` et `C5'`) |
| **Usage recommandé** | Intégrer une branche terminée dans `main` / `dev` | Mettre à jour **sa branche locale privée** avant une Pull Request |
| **Risque en équipe** | Très faible | Élevé si appliqué à une branche déjà partagée |

> [!warning] La règle d'or du Rebase
> **Ne rebase JAMAIS une branche publique / partagée** (`main`, `dev`, ou une branche sur laquelle un collègue travaille déjà). Comme le rebase change les hashs des commits, tu casserais l'historique de toute ton équipe !

---

## Résoudre un conflit de fusion pas à pas

Un **conflit** n'est pas une erreur grave : c'est simplement Git qui t'informe que **deux branches ont modifié les mêmes lignes d'un même fichier** et qu'il refuse de deviner quelle version conserver.

### Exemple concret d'un conflit

Suppose que `main` et `feature/tarifs` ont toutes deux modifié la fonction `calculerPrix()` dans `src/tarif.php`. Lors du `git merge feature/tarifs`, Git s'arrête :

```text
Auto-merging src/tarif.php
CONFLICT (content): Merge conflict in src/tarif.php
Automatic merge failed; fix conflicts and then commit the result.
```

Si tu ouvres `src/tarif.php`, Git y a inséré des **marqueurs de conflit** :

```php
<?php
function calculerPrix(float $ht): float
{
<<<<<<< HEAD
    // Version actuelle sur main (TVA 20 %)
    return round($ht * 1.20, 2);
=======
    // Version venant de feature/tarifs (TVA réduite 10 % + remise)
    return round($ht * 1.10, 2);
>>>>>>> feature/tarifs
}
```

### Procédure en 4 étapes pour résoudre proprement

1. **Identifier tous les fichiers en conflit** :
   ```bash
   git status
   # Les fichiers concernés apparaissent sous "both modified:"
   ```
2. **Éditer chaque fichier** (dans VS Code, des boutons *Accept Current / Incoming / Both* apparaissent au-dessus des marqueurs) en choisissant ou combinant le bon code, **et supprimer impérativement les lignes `<<<<<<<`, `=======`, `>>>>>>>`**.
3. **Marquer le conflit comme résolu** en ajoutant le fichier corrigé à la Staging Area :
   ```bash
   git add src/tarif.php
   ```
4. **Finaliser la fusion** (ou tout annuler si tu paniques) :
   ```bash
   # Finaliser le merge (Git pré-remplit le message "Merge branch 'feature/tarifs'")
   git commit

   # Alternative si tu veux abandonner la fusion et revenir à zéro :
   git merge --abort
   ```

---

## Mettre un travail de côté sans commiter (`git stash`)

Tu es en plein milieu d'une modification qui ne compile pas encore, et on te demande de basculer immédiatement sur `main` pour corriger un bug urgent. Tu ne veux pas faire un commit sale `"WIP ça marche pas"`. Utilise **`git stash`** : il range tes changements dans une pile temporaire et nettoie ton répertoire de travail.

```bash
# Mettre de côté les fichiers suivis modifiés avec un libellé explicite
git stash push -m "WIP: formulaire inscription"

# Inclure AUSSI les nouveaux fichiers non suivis (-u / --include-untracked)
git stash push -u -m "WIP: nouveau contrôleur"

# Lister la pile des stash enregistrés
git stash list
# stash@{0}: On feature/inscription: WIP: nouveau contrôleur
# stash@{1}: On feature/inscription: WIP: formulaire inscription

# Réappliquer le dernier stash ET le supprimer de la pile (usage le plus courant)
git stash pop

# Réappliquer un stash précis SANS le supprimer de la pile
git stash apply stash@{1}

# Supprimer un stash précis (ou vider toute la pile avec clear)
git stash drop stash@{0}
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

## Liens connexes

- [[00 - Index Git|Index Git]] — Retour à l'index du cours Git
- [[Git - Concepts, Zones, Installation et Commandes de Base]] — Rappel sur les 4 zones et `git add`/`commit`
- [[Git - Travail Collaboratif, Dépôts Distants et Workflows (GitHub)]] — Fiche suivante : pousser ses branches, Pull Requests et workflows d'équipe
- [[Git - Annuler, Corriger, Déboguer et Outils Avancés]] — `git rebase -i`, `cherry-pick` et récupération via `reflog`
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[Git - Concepts, Zones, Installation et Commandes de Base|← Concepts & Bases]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[Git - Travail Collaboratif, Dépôts Distants et Workflows (GitHub)|Travail Collaboratif →]]
