---
langage: Git
categorie: DevOps & Débogage
niveau: Avancé
tags:
  - git
  - restore
  - reset
  - revert
  - reflog
  - amend
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[07 - Git - Workflows|← Workflows]] [[09 - Git - Outils Avancés|Outils Avancés →]]

# ⏪ Git — Annuler, Corriger et Récupérer (`reflog`)

## 1. Le pourquoi du comment : ne plus jamais avoir peur de « casser Git »

> [!info] Pourquoi du comment
> Tout développeur commet un jour une erreur avec Git : un fichier oublié dans le dernier commit, une faute dans un message, un commit fait sur la mauvaise branche ou même un `git reset --hard` trop rapide.
>
> La force de Git, c'est qu'il dispose d'outils chirurgicaux pour **annuler proprement** chaque situation (en local ou sur une branche partagée) et d'un **journal de sécurité local (`git reflog`)** qui permet de récupérer presque n'importe quel commit perdu pendant au moins 30 jours.

---

## 2. Arbre de décision : quelle commande pour annuler ?

Avant de taper une commande d'annulation, pose-toi toujours deux questions : **est-ce déjà commité ?** et **est-ce déjà poussé sur une branche partagée ?**

```mermaid
flowchart TD
    START["Je veux annuler quelque chose"] --> Q1{"Déjà commité ?"}
    Q1 -->|Non| Q2{"Déjà stagé (git add) ?"}
    Q2 -->|Non| R1["git restore fichier<br/>(annule les modifs locales)"]
    Q2 -->|Oui| R2["git restore --staged fichier<br/>(retire de la Staging Area)"]

    Q1 -->|Oui| Q3{"Déjà poussé sur une<br/>branche partagée ?"}
    Q3 -->|Oui| R3["git revert hash<br/>(crée un commit inverse sûr)"]
    Q3 -->|Non - local uniquement| Q4{"Juste corriger le<br/>dernier commit ?"}
    Q4 -->|Oui| R4["git commit --amend<br/>(message ou fichier oublié)"]
    Q4 -->|Non - reculer| R5["git reset --soft / --mixed / --hard<br/>(déplace HEAD en arrière)"]
```

---

## 3. Annuler avant le commit (`git restore`)

Depuis Git 2.23, **`git restore`** remplace avantageusement l'ancien `git checkout -- <fichier>` et `git reset HEAD <fichier>` :

```bash
# Annuler les modifications NON stagées d'un fichier (retour à l'état du dernier commit)
# ATTENTION : les changements non commitées sur ce fichier sont écrasés !
git restore src/index.php

# Retirer un fichier de la Staging Area SANS perdre tes modifications dans le fichier
git restore --staged src/index.php

# Restaurer un fichier tel qu'il était dans un commit précis (ou une autre branche)
git restore --source=HEAD~2 src/config.php
```

---

## 4. Corriger le dernier commit local (`git commit --amend`)

Tu viens de valider un commit local, et tu réalises une seconde plus tard que tu as fait une faute de frappe dans le message ou oublié d'ajouter un fichier :

```bash
# Cas 1 : Corriger uniquement le message du dernier commit
git commit --amend -m "fix(auth): corrige la vérification du mot de passe"

# Cas 2 : Ajouter un fichier oublié au dernier commit SANS changer son message
git add src/AuthHelper.php
git commit --amend --no-edit
```

> [!tip] Bon à savoir sur `--amend`
> `--amend` ne modifie pas réellement le commit existant (un commit Git est immuable) : il le **remplace par un nouveau commit** avec un nouveau hash. Utilise-le donc uniquement sur un commit **pas encore poussé** (ou sur ta branche personnelle isolée).

---

## 5. Reculer l'historique local (`git reset`) vs annuler proprement (`git revert`)

### Les 3 modes de `git reset`

`git reset <cible>` déplace le pointeur de la branche courante (`HEAD`) vers un commit antérieur (ex. `HEAD~1` = le commit précédent, `HEAD~3` = 3 commits en arrière). Le mode choisi détermine l'impact sur tes zones de travail :

| Mode | Branche / `HEAD` | Staging Area (Index) | Working Directory (Fichiers) | Cas d'usage |
| :--- | :---: | :---: | :---: | :--- |
| **`--soft`** | Recule | **Conservée** (reste stagé) | **Conservé** | Regrouper les derniers commits ou changer le message |
| **`--mixed`** *(défaut)* | Recule | **Vidée** (dé-stagé) | **Conservé** (modifié) | Retrier ses changements avant de recommiter proprement |
| **`--hard`** | Recule | **Vidée** | **ÉCRASÉ !** | Tout jeter pour revenir à un état propre connu |

```bash
# Annuler le dernier commit mais garder tous les fichiers prêts à être recommités
git reset --soft HEAD~1

# Annuler les 2 derniers commits et remettre leurs changements en "Modified" (défaut)
git reset HEAD~2

# DANGER : tout détruire localement pour revenir exactement au commit a3f91c2
git reset --hard a3f91c2
```

### Annuler un commit déjà partagé (`git revert`)

Si le commit fautif est déjà sur `main` et partagé avec l'équipe, **interdiction d'utiliser `git reset`**. Utilise **`git revert`**, qui crée un **nouveau commit** contenant exactement les modifications inverses, sans jamais réécrire l'historique existant :

```bash
# Annuler proprement le commit 9b4e21a en créant un nouveau commit "Revert ..."
git revert 9b4e21a

# Annuler un commit sans créer immédiatement le commit (pour modifier avant)
git revert --no-commit 9b4e21a
```

---

## 6. Le filet de sécurité ultime : `git reflog`

Tu viens de faire un `git reset --hard HEAD~3` par erreur ou de supprimer une branche avec `git branch -D` et tu penses avoir perdu 4 heures de code ? Respire : tant que tes commits ont existé dans ton dépôt local, Git conserve un **journal chronologique de tous les mouvements de `HEAD`** appelé **`reflog`**.

```bash
# Afficher l'historique local de tous les déplacements de HEAD
git reflog
```

Sortie typique :

```text
a3f91c2 (HEAD -> main) HEAD@{0}: reset: moving to HEAD~3
f81d04b HEAD@{1}: commit: feat(api): ajoute la pagination des quiz
c29a77e HEAD@{2}: commit: feat(api): ajoute le filtre par catégorie
51b8d30 HEAD@{3}: commit: refactor: prépare le contrôleur API
a3f91c2 (HEAD -> main) HEAD@{4}: commit: init
```

Pour tout récupérer instantanément à l'état exact d'avant le drame (`HEAD@{1}` ou `f81d04b`) :

```bash
# Option 1 : revenir directement au commit perdu sur la branche actuelle
git reset --hard f81d04b

# Option 2 (plus prudente) : recréer une branche pointant sur le commit sauvé
git switch -c branche-recuperee f81d04b
```

> [!warning] Point de vigilance : opérations réellement destructrices
> Si `git reflog` sauve tes **commits**, il ne peut **pas** récupérer des fichiers qui n'ont **jamais été commités ni stagés**. Sois donc extrêmement prudent avec :
> - `git reset --hard` (détruit les modifications non commitées des fichiers suivis) ;
> - `git restore <fichier>` (détruit les modifications non stagées de ce fichier) ;
> - `git clean -fd` (supprime définitivement les fichiers et dossiers non suivis — teste toujours d'abord avec `git clean -nd` en mode simulation *dry-run* !).

---

> [!nav] Continuer la lecture
> [[07 - Git - Workflows|← Workflows]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[09 - Git - Outils Avancés|Outils Avancés →]]
