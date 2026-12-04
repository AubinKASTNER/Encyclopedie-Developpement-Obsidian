---
langage: Git
categorie: Versioning & Collaboration
niveau: Intermédiaire
tags:
  - git
  - conflits
  - stash
  - merge
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Git|Index Git]] [[00 - Index par Catégorie|Catégories]] · [[04 - Git - Merge et Rebase|← Merge et Rebase]] [[06 - Git - GitHub|GitHub →]]

# ⚔️ Git — Résolution de Conflits et `git stash`

## 1. Résoudre un conflit de fusion pas à pas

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

## 2. Mettre un travail de côté sans commiter (`git stash`)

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

> [!nav] Continuer la lecture
> [[04 - Git - Merge et Rebase|← Merge et Rebase]] [[00 - Index Git|Index Git]] [[00 - Accueil|Accueil]] [[06 - Git - GitHub|GitHub →]]
