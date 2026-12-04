---
langage: Git
categorie: DevOps & Débogage
niveau: Avancé
tags:
  - git
  - cherry-pick
  - rebase
  - blame
  - bisect
  - hooks
  - alias
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[08 - Git - Annuler|← Annuler]] [[00 - Index Git|Index Git →]]

# 🛠️ Git — Outils Avancés (`cherry-pick`, `rebase -i`, `bisect`, Hooks)

## 1. `git cherry-pick` : picorer un seul commit d'une autre branche

Tu as corrigé un bug dans un commit précis (`d4e812a`) sur une branche expérimentale, et tu veux appliquer **uniquement ce correctif** sur `main` sans fusionner le reste de la branche :

```bash
git switch main
git cherry-pick d4e812a
```

---

## 2. `git rebase -i` (interactif) : nettoyer ses commits avant une PR

Avant d'ouvrir une Pull Request, ta branche contient souvent des commits brouillons (`"WIP"`, `"fix typo"`, `"oups oubli ;"`). Le **rebase interactif** permet de les fusionner (*squash*), renommer (*reword*) ou supprimer (*drop*) sur les N derniers commits locaux :

```bash
# Réorganiser proprement les 4 derniers commits locaux
git rebase -i HEAD~4
```

Git ouvre ton éditeur avec la liste des commits (du plus ancien au plus récent) :

```text
pick 1a2b3c4 feat(user): ajoute le modèle User
squash 5d6e7f8 fix typo dans User
fixup 9a8b7c6 oups point-virgule manquant
reword 3f4e5d6 test user
```

- **`pick`** : conserver le commit tel quel.
- **`reword` (`r`)** : conserver le code, modifier le message.
- **`squash` (`s`)** : fusionner dans le commit précédent et combiner les messages.
- **`fixup` (`f`)** : fusionner dans le commit précédent en jetant le message brouillon.
- **`drop` (`d`)** : supprimer complètement le commit.

---

## 3. `git blame` et `git log -S` : enquêter sur le code

```bash
# Voir qui a modifié chaque ligne d'un fichier, dans quel commit et à quelle date
git blame src/Controller/QuizController.php

# Limiter l'enquête aux lignes 40 à 65
git blame -L 40,65 src/Controller/QuizController.php

# "Pickaxe" : trouver dans quel commit une fonction ou chaîne précise est apparue/disparue
git log -S "calculerScore" --oneline -p
```

---

## 4. `git bisect` : chasser un bug par recherche dichotomique

Un bug fonctionne en `v1.0.0` (il y a 100 commits) mais échoue aujourd'hui (`HEAD`). Au lieu de tester 100 commits un par un, **`git bisect`** coupe l'historique en deux à chaque étape : en **7 tests maximum** ($\log_2(100) \approx 7$), il isole le commit exact responsable du bug !

```bash
# 1. Démarrer la chasse au bug
git bisect start

# 2. Indiquer que la version actuelle est cassée (bad)
git bisect bad HEAD

# 3. Indiquer un ancien commit (ou tag) connu comme fonctionnel (good)
git bisect good v1.0.0

# Git bascule automatiquement au commit du milieu : tu testes ton appli puis tu réponds :
git bisect good   # si ça marche ici
# OU
git bisect bad    # si le bug est déjà présent ici

# ... Au bout de quelques étapes, Git affiche : "<hash> is the first bad commit" !

# 4. Toujours quitter bisect pour revenir sur ta branche normale
git bisect reset
```

> [!tip] Automatiser `git bisect` avec tes tests unitaires !
> Si tu as un test automatisé (PHPUnit, Pytest, `go test`, Vitest), Git peut trouver le commit coupable **tout seul sans aucune intervention manuelle** :
> `git bisect run vendor/bin/phpunit tests/QuizTest.php`

---

## 5. Hooks Git et alias pratiques

Les **hooks Git** sont des scripts placés dans `.git/hooks/` déclenchés automatiquement par Git à certains événements (`pre-commit`, `commit-msg`, `pre-push`). Par exemple, un hook `pre-commit` peut lancer automatiquement un linter ou empêcher de commiter un fichier contenant des clés secrètes.

Tu peux aussi créer tes propres **alias Git** globaux pour gagner du temps chaque jour :

```bash
# Créer un raccourci "git lg" pour un graphe coloré et lisible
git config --global alias.lg "log --oneline --graph --decorate --all"

# Raccourcis classiques : git st, git co, git br
git config --global alias.st "status -sb"
git config --global alias.br "branch -vv"
```

---

> [!nav] Continuer la lecture
> [[08 - Git - Annuler|← Annuler]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]]
