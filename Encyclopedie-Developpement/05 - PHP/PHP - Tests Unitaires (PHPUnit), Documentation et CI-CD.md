---
langage: PHP
categorie: Qualité & DevOps
niveau: Avancé
tags:
  - php
  - phpunit
  - tests-unitaires
  - doxygen
  - phpdoc
  - ci-cd
  - github-actions
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)|← Sécurité Web]] [[PHP - Introduction à Symfony|Symfony 8 →]]

# PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD

> [!info] Pourquoi du comment
> Écrire du code qui "marche aujourd'hui" ne suffit pas en équipe : il faut prouver qu'il continue de marcher après chaque modification (**tests unitaires**), qu'un autre développeur peut le comprendre rapidement (**PHPDoc / Doxygen**), et que chaque `git push` vérifie automatiquement l'ensemble (**CI/CD**). C'est un atout majeur pour le bloc E5/E6 du BTS SIO SLAM.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`AP-PHP` (eduQuiz)**, vous avez déjà mis en place une véritable pipeline d'intégration continue pour la documentation :
> - **`.github/workflows/doxygen.yml`** : se déclenche automatiquement à chaque `push` sur `main`, `dev`, `dev-ali`, `dev-aubin` et sur les `pull_request` vers `main`/`dev`. Le runner `ubuntu-24.04` installe `doxygen` + `graphviz`, génère la doc HTML (`doxygen Doxyfile`), vérifie que `build/doxygen/html/index.html` n'est pas vide et publie l'artefact pour 30 jours.
> - **`Doxyfile`** : configuré en français avec génération automatique des diagrammes de classes via Graphviz.
> - **`tests/UserTest.php`** : le fichier de test est déjà créé dans le dépôt (encore vide à 0 octet, prêt à être complété avec PHPUnit).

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

## 🧪 Tests unitaires avec PHPUnit

Comme `unittest` en Python (voir [[Python - Tests Unitaires et Mocking (unittest)]]), **PHPUnit** exécute des méthodes `test...()` isolées et vérifie le comportement attendu à l'aide d'**assertions**.

### 1. Installer et configurer PHPUnit

```bash
composer require --dev phpunit/phpunit
```

Fichier `phpunit.xml` à la racine du projet :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<phpunit bootstrap="vendor/autoload.php" colors="true">
    <testsuites>
        <testsuite name="Application">
            <directory>tests</directory>
        </testsuite>
    </testsuites>
</phpunit>
```

### 2. Exemple concret pour `AP-PHP/tests/UserTest.php`

```php
<?php
declare(strict_types=1);

namespace Tests;

use App\Models\User;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;

final class UserTest extends TestCase
{
    private User $user;

    // Exécuté avant CHAQUE test pour repartir d'un état propre
    protected function setUp(): void
    {
        $this->user = new User(
            nom: 'Kastner',
            email: 'aubin@eduquiz.fr',
            role: 'etudiant'
        );
    }

    public function testGettersRetournentLesBonnesValeurs(): void
    {
        $this->assertSame('Kastner', $this->user->getNom());
        $this->assertSame('aubin@eduquiz.fr', $this->user->getEmail());
        $this->assertFalse($this->user->isAdmin());
    }

    public function testEmailInvalideLeveUneException(): void
    {
        $this->expectException(InvalidArgumentException::class);
        new User('Test', 'pas-un-email', 'etudiant');
    }

    public function testVerificationMotDePasse(): void
    {
        $hash = password_hash('SecretBTS2026!', PASSWORD_DEFAULT);
        $this->assertTrue(password_verify('SecretBTS2026!', $hash));
        $this->assertFalse(password_verify('MauvaisMdp', $hash));
    }
}
```

Exécution dans le terminal :
```bash
./vendor/bin/phpunit --testdox
```

### Assertions PHPUnit les plus utiles

| Assertion | Vérifie que... |
| :--- | :--- |
| `assertSame($attendu, $reel)` | Valeur **et type** identiques (`===`) — à privilégier sur `assertEquals` |
| `assertTrue($cond)` / `assertFalse($cond)` | Booléen strictement `true` ou `false` |
| `assertNull($val)` / `assertNotNull($val)` | Nullité |
| `assertCount(3, $tableau)` | Taille d'un tableau ou d'un objet `Countable` |
| `assertContains('a', $tableau)` | Présence d'un élément dans un tableau |
| `expectException(Classe::class)` | L'appel suivant lève bien l'exception attendue |

---

## 📝 Docblocks PHPDoc (pour alimenter Doxygen)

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

## ⚙️ Étendre ta CI GitHub Actions avec PHP Lint + PHPUnit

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

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[PHP - POO, Namespaces et Autoloading PSR-4]]
- [[Python - Tests Unitaires et Mocking (unittest)]]
- [[PHP - Architecture MVC et Routage]]

> [!nav] Continuer la lecture
> [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)|← Sécurité Web]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[PHP - Introduction à Symfony|Symfony 8 →]]
