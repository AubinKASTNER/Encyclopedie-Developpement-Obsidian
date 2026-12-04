---
langage: PHP
categorie: Qualité & DevOps
niveau: Avancé
tags:
  - php
  - phpunit
  - tests-unitaires
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[11 - PHP - Sécurité|← Sécurité]] [[13 - PHP - Doxygen et CI|Doxygen et CI →]]

# PHP — Tests Unitaires (`PHPUnit`)

> [!info] Pourquoi du comment
> Écrire du code qui "marche aujourd'hui" ne suffit pas en équipe : il faut prouver qu'il continue de marcher après chaque modification grâce aux **tests unitaires**. Comme `unittest` en Python (voir [[17 - Python - Tests]]), **PHPUnit** exécute des méthodes `test...()` isolées et vérifie le comportement attendu à l'aide d'**assertions**.

---

## 1. Installer et configurer PHPUnit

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

---

## 2. Exemple concret pour `AP-PHP/tests/UserTest.php`

> [!example] Dans tes projets BTS
> Dans **`AP-PHP` (eduQuiz)**, le fichier `tests/UserTest.php` est déjà créé dans le dépôt (prêt à être complété avec PHPUnit) :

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

---

## 3. Assertions PHPUnit les plus utiles

| Assertion | Vérifie que... |
| :--- | :--- |
| `assertSame($attendu, $reel)` | Valeur **et type** identiques (`===`) — à privilégier sur `assertEquals` |
| `assertTrue($cond)` / `assertFalse($cond)` | Booléen strictement `true` ou `false` |
| `assertNull($val)` / `assertNotNull($val)` | Nullité |
| `assertCount(3, $tableau)` | Taille d'un tableau ou d'un objet `Countable` |
| `assertContains('a', $tableau)` | Présence d'un élément dans un tableau |
| `expectException(Classe::class)` | L'appel suivant lève bien l'exception attendue |

> [!nav] Continuer la lecture
> [[11 - PHP - Sécurité|← Sécurité]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[13 - PHP - Doxygen et CI|Doxygen et CI →]]
