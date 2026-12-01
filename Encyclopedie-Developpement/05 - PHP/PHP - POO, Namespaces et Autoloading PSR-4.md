---
langage: PHP
categorie: Programmation Orientée Objet
niveau: Intermédiaire
tags:
  - php
  - poo
  - namespaces
  - psr-4
  - composer
  - interfaces
projets_bts:
  - SymfonyProject
  - ****
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - Connexion Base de Données (PDO et mysqli)|← PDO & mysqli]] [[PHP - Architecture MVC et Routage|MVC & Routage →]]

# PHP - POO, Namespaces et Autoloading PSR-4

> [!info] Pourquoi du comment
> Dès qu'une application dépasse quelques fichiers, le code procédural devient difficile à maintenir. La **Programmation Orientée Objet (POO)** regroupe les données (propriétés) et les comportements (méthodes) dans des **classes** claires et réutilisables. Combinée aux **namespaces** (espaces de noms) et à l'**autoloading PSR-4** via Composer, elle évite les collisions de noms et supprime définitivement les dizaines de `require_once` manuels.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`SymfonyProject/my_project/public/index.php`** : tu as codé l'exercice `Produit` et `Panier` avec des propriétés typées (`public string $nom`, `public float $prix`), un constructeur `__construct()`, du *type-hinting* objet (`ajouterProduit(Produit $produit)`) et un type de retour strict (`calculerTotal(): float`).
> - **`****/Voiture/index.php`** : exercice similaire avec `Option` et `Voiture` (composition d'une liste d'objets `Option` dans `Voiture`).
> - **`SymfonyProject/my_project/composer.json`** : configuration PSR-4 déjà présente (`"App\\": "src/"`), tandis que `AP-PHP/composer.json` est encore un fichier vide prêt à être configuré.

Extrait réel de ton exercice `Produit` / `Panier` :

```php
class Produit {
    public string $nom;
    public float $prix;

    public function __construct(string $nom, float $prix) {
        $this->nom = $nom;
        $this->prix = $prix;
    }
}

class Panier {
    public array $listeProduits = [];

    public function ajouterProduit(Produit $produit) {
        $this->listeProduits[] = $produit;
    }

    public function calculerTotal(): float {
        $total = 0.0;
        foreach ($this->listeProduits as $produit) {
            $total += $produit->prix;
        }
        return $total;
    }
}
```

---

## ⚠️ Points de vigilance repérés dans tes projets

> [!warning] Point de vigilance — Propriétés inexistantes dans `****/Voiture/index.php`
> Dans `****/Voiture/index.php`, la classe `Option` ne possède que `public string $nom;`, mais dans `Voiture::calculerTotal()` tu as écrit :
> ```php
> $total += $option->prix * $option->quantite; // ❌ Warning : Undefined property Option::$prix / $quantite
> ```
> De plus, mettre toutes les propriétés en `public` casse l'**encapsulation** : n'importe qui peut écrire `$produit->prix = -500;` sans contrôle !

### Version corrigée et moderne (PHP 8+ Property Promotion + encapsulation)

```php
<?php
declare(strict_types=1);

class Option
{
    // Promotion de propriétés PHP 8 : déclare et assigne en une seule ligne !
    public function __construct(
        private string $nom,
        private float $prix,
        private int $quantite = 1,
    ) {
        if ($prix < 0) {
            throw new InvalidArgumentException('Le prix ne peut pas être négatif.');
        }
    }

    public function getNom(): string { return $this->nom; }
    public function getSousTotal(): float { return $this->prix * $this->quantite; }
}
```

---

## 📚 Compléments indispensables en POO PHP 8

### 1. Visibilité (`public`, `protected`, `private`) et `readonly`

- `private` : accessible uniquement à l'intérieur de la classe elle-même (principe d'encapsulation, comme en [[C♯ - POO - Classes, Encapsulation et Composition]]).
- `protected` : accessible dans la classe et ses classes filles (`extends`).
- `public` : accessible partout.
- `readonly` (PHP 8.1+) : une propriété initialisée une fois dans le constructeur qui ne pourra plus jamais être modifiée.

### 2. Héritage (`extends`), classes abstraites (`abstract`) et interfaces (`interface`)

```php
<?php
declare(strict_types=1);

namespace App\Middleware;

// Une INTERFACE définit un contrat que toute classe qui l'implémente doit respecter
interface MiddlewareInterface
{
    public function handle(): void;
}

class AuthMiddleware implements MiddlewareInterface
{
    public function handle(): void
    {
        if (empty($_SESSION['user'])) {
            header('Location: /login');
            exit;
        }
    }
}

// Une classe ABSTRAITE factorise du code commun mais ne peut pas être instanciée seule
abstract class AbstractController
{
    protected function render(string $view, array $data = []): void
    {
        extract($data, EXTR_SKIP);
        require __DIR__ . '/../Views/' . $view . '.php';
    }
}

class HomeController extends AbstractController
{
    public function index(): void
    {
        $this->render('home', ['titre' => 'Bienvenue sur eduQuiz']);
    }
}
```

### 3. `static`, `trait` et `enum` (PHP 8.1+)

- **`static`** : propriété ou méthode appartenant à la classe elle-même, appelée via `MaClasse::maMethode()` (ex: `Database::getConnection()`).
- **`trait`** : mécanisme de réutilisation horizontale de méthodes quand l'héritage multiple n'existe pas (`use TimestampableTrait;`).
- **`enum`** (PHP 8.1+) : liste fermée de valeurs typées — **idéal pour les rôles d'eduQuiz** !

```php
<?php
declare(strict_types=1);

namespace App\Security;

enum Role: string
{
    case ETUDIANT  = 'etudiant';
    case FORMATEUR = 'formateur';
    case ADMIN     = 'admin';

    public function peutCreerQuiz(): bool
    {
        return $this === self::FORMATEUR || $this === self::ADMIN;
    }
}
```

---

## 📦 Namespaces, Composer et Autoloading PSR-4

> [!tip] Bonne pratique — Pourquoi PSR-4 change tout
> Le standard **PSR-4** fait correspondre un préfixe de `namespace` à un dossier physique :
> - Namespace `App\Controllers\HomeController` $\rightarrow$ fichier `app/Controllers/HomeController.php`
> - Namespace `App\Models\User` $\rightarrow$ fichier `app/Models/User.php`
>
> Plus besoin d'écrire des `require_once` partout : un seul `require_once __DIR__ . '/../vendor/autoload.php';` dans `public/index.php` charge automatiquement toutes tes classes au moment où tu fais `new` !

### Configurer `AP-PHP/composer.json` (actuellement vide)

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

Et dans chaque fichier PHP :

```php
<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Models\User;        // importe une classe d'un autre namespace
use App\Core\Database;      // sans le "use", il faudrait écrire \App\Core\Database
use PDO;                    // les classes natives PHP sont dans le namespace global \
```

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[C♯ - POO - Classes, Encapsulation et Composition]]
- [[PHP - Architecture MVC et Routage]]
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]]
- [[PHP - Introduction à Symfony]]

> [!nav] Continuer la lecture
> [[PHP - Connexion Base de Données (PDO et mysqli)|← PDO & mysqli]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[PHP - Architecture MVC et Routage|MVC & Routage →]]
