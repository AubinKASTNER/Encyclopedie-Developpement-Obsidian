---
langage: PHP
categorie: Programmation Orientée Objet
niveau: Intermédiaire
tags:
  - php
  - namespaces
  - psr-4
  - composer
projets_bts:
  - SymfonyProject
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[07 - PHP - POO|← POO]] [[09 - PHP - MVC|MVC →]]

# PHP — Namespaces, Composer et Autoloading PSR-4

> [!info] Pourquoi du comment
> Combinée aux **namespaces** (espaces de noms) et à l'**autoloading PSR-4** via Composer, la POO évite les collisions de noms de classes et supprime définitivement les dizaines de `require_once` manuels.

---

## 1. Principe du standard PSR-4

> [!tip] Bonne pratique — Pourquoi PSR-4 change tout
> Le standard **PSR-4** fait correspondre un préfixe de `namespace` à un dossier physique :
> - Namespace `App\Controllers\HomeController` $\rightarrow$ fichier `app/Controllers/HomeController.php`
> - Namespace `App\Models\User` $\rightarrow$ fichier `app/Models/User.php`
>
> Plus besoin d'écrire des `require_once` partout : un seul `require_once __DIR__ . '/../vendor/autoload.php';` dans `public/index.php` charge automatiquement toutes tes classes au moment où tu fais `new` !

> [!example] Dans tes projets BTS
> Dans **`SymfonyProject/my_project/composer.json`**, la configuration PSR-4 est déjà présente (`"App\\": "src/"`), tandis que `AP-PHP/composer.json` est encore un fichier vide prêt à être configuré.

---

## 2. Configurer `AP-PHP/composer.json`

```json
{
    "name": "cassin-sio25/eduquiz",
    "description": "Plateforme de quiz pédagogique BTS SIO",
    "type": "project",
    "require": {
        "php": ">=8.2"
    },
    "require-dev": {
        "phpunit/phpunit": "^11.0"
    },
    "autoload": {
        "psr-4": {
            "App\\": "app/"
        }
    },
    "autoload-dev": {
        "psr-4": {
            "Tests\\": "tests/"
        }
    }
}
```

Puis dans le terminal du projet :

```bash
composer dump-autoload
```

---

## 3. Déclarer et importer des classes (`namespace` et `use`)

Dans chaque fichier PHP :

```php
<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Models\User;        // importe une classe d'un autre namespace
use App\Core\Database;      // sans le "use", il faudrait écrire \App\Core\Database
use PDO;                    // les classes natives PHP sont dans le namespace global \
```

> [!nav] Continuer la lecture
> [[07 - PHP - POO|← POO]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[09 - PHP - MVC|MVC →]]
