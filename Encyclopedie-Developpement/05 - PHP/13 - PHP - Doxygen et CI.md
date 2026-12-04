---
langage: PHP
categorie: Qualité & DevOps
niveau: Avancé
tags:
  - php
  - doxygen
  - phpdoc
  - ci-cd
  - github-actions
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[12 - PHP - PHPUnit|← PHPUnit]] [[14 - PHP - Symfony|Symfony →]]

# PHP — Documentation (`PHPDoc`/`Doxygen`) et CI/CD

> [!info] Pourquoi du comment
> En équipe, il faut qu'un autre développeur puisse comprendre le code rapidement (**PHPDoc / Doxygen**), et que chaque `git push` vérifie automatiquement la syntaxe, les tests et la documentation (**CI/CD**). C'est un atout majeur pour le bloc E5/E6 du BTS SIO SLAM.

---

## 1. Docblocks PHPDoc (pour alimenter Doxygen)

Pour que Doxygen génère une documentation HTML riche et exploitable dans `AP-PHP`, commente tes classes et méthodes avec le format **PHPDoc** (`/** ... */`) :

```php
<?php
declare(strict_types=1);

namespace App\Models;

/**
 * Représente un utilisateur de la plateforme eduQuiz.
 *
 * @package App\Models
 */
class User
{
    /**
     * Calcule le score moyen de l'utilisateur sur une liste de tentatives.
     *
     * @param float[] $scores Liste des notes sur 20.
     * @return float Moyenne arrondie à 2 décimales.
     * @throws \InvalidArgumentException Si la liste des scores est vide.
     */
    public function calculerMoyenne(array $scores): float
    {
        if ($scores === []) {
            throw new \InvalidArgumentException('Aucun score fourni.');
        }
        return round(array_sum($scores) / count($scores), 2);
    }
}
```

---

## 2. Génération automatique Doxygen via GitHub Actions

> [!example] Dans tes projets BTS
> Dans **`AP-PHP` (eduQuiz)**, vous avez déjà mis en place une véritable pipeline d'intégration continue pour la documentation :
> - **`.github/workflows/doxygen.yml`** : se déclenche automatiquement à chaque `push` sur `main`, `dev`, `dev-ali`, `dev-aubin` et sur les `pull_request` vers `main`/`dev`. Le runner `ubuntu-24.04` installe `doxygen` + `graphviz`, génère la doc HTML (`doxygen Doxyfile`), vérifie que `build/doxygen/html/index.html` n'est pas vide et publie l'artefact pour 30 jours.
> - **`Doxyfile`** : configuré en français avec génération automatique des diagrammes de classes via Graphviz.

Extrait réel de votre workflow `AP-PHP/.github/workflows/doxygen.yml` :

```yaml
on:
  push:
    branches: [main, dev, dev-ali, dev-aubin]
  pull_request:
    branches: [main, dev]

jobs:
  documentation:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - name: Installer Doxygen et Graphviz
        run: |
          sudo apt-get update
          sudo apt-get install --no-install-recommends -y doxygen graphviz
      - name: Générer la documentation
        run: |
          doxygen Doxyfile
          test -s build/doxygen/html/index.html
```

---

## 3. Étendre ta CI GitHub Actions avec PHP Lint + PHPUnit

> [!tip] Bonne pratique — Automatiser la vérification syntaxique et les tests
> En plus de `doxygen.yml`, tu peux ajouter un workflow `.github/workflows/ci.yml` qui bloque les bugs avant même le merge :
> ```yaml
> name: CI PHP
>
> on: [push, pull_request]
>
> jobs:
>   tests:
>     runs-on: ubuntu-24.04
>     steps:
>       - uses: actions/checkout@v4
>       - uses: shivammathur/setup-php@v2
>         with:
>           php-version: '8.4'
>       - name: Vérifier la syntaxe PHP (lint)
>         run: find app public tests -name "*.php" -print0 | xargs -0 -n1 php -l
>       - name: Installer les dépendances Composer
>         run: composer install --no-interaction --prefer-dist
>       - name: Lancer PHPUnit
>         run: ./vendor/bin/phpunit --testdox
> ```

> [!warning] Point de vigilance
> Ne commite jamais le dossier `vendor/` ni le dossier `build/` dans Git : ajoute-les dans `.gitignore` et laisse Composer / GitHub Actions les régénérer proprement.

> [!nav] Continuer la lecture
> [[12 - PHP - PHPUnit|← PHPUnit]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[14 - PHP - Symfony|Symfony →]]
