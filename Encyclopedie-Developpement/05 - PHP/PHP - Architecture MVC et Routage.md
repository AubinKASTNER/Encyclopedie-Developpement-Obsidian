---
langage: PHP
categorie: Architecture
niveau: Avancé
tags:
  - php
  - mvc
  - routage
  - front-controller
  - htaccess
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - POO, Namespaces et Autoloading PSR-4|← POO & PSR-4]] [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)|Sécurité Web →]]

# PHP - Architecture MVC et Routage

> [!info] Pourquoi du comment
> L'architecture **MVC (Modèle - Vue - Contrôleur)** sépare ton application en trois responsabilités nettes :
> - **Modèle (`Models/`)** : les données et les requêtes SQL (PDO). Ne sait jamais comment elles seront affichées.
> - **Vue (`Views/`)** : le rendu HTML (avec échappement `htmlspecialchars`). Ne fait jamais de requête SQL.
> - **Contrôleur (`Controllers/`)** : le chef d'orchestre qui reçoit la requête HTTP, appelle le Modèle puis passe les données à la Vue.
>
> Couplée à un **Front Controller** (`public/index.php`), toute requête passe par un **point d'entrée unique** qui centralise la sécurité, l'autoloading et le routage des URL propres (`/quiz/12` au lieu de `/quiz.php?id=12`).

---

## 🔄 Flux complet d'une requête MVC

```mermaid
flowchart LR
    A["Navigateur<br/>GET /quiz/42"] --> B["Apache + .htaccess<br/>(mod_rewrite)"]
    B --> C["public/index.php<br/>(Front Controller)"]
    C --> D["Router<br/>(App\Core\Router)"]
    D --> E["Middlewares<br/>(Auth / CSRF / RBAC)"]
    E --> F["Controller<br/>(QuizController::show)"]
    F --> G["Model + PDO<br/>(Quiz::findById)"]
    G --> H["MariaDB"]
    H --> G
    G --> F
    F --> I["View<br/>(Views/quiz/show.php)"]
    I --> A
```

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`AP-PHP` (eduQuiz)** (`/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/`), vous avez déjà posé une arborescence MVC très propre :
> - **`public/.htaccess`** : désactive le listage de dossiers (`Options -Indexes -MultiViews`) et redirige toutes les URL ne correspondant pas à un fichier réel vers `index.php` via `mod_rewrite`.
> - **`public/index.php`** : premier Front Controller qui récupère `$_SERVER['REQUEST_URI']` et l'affiche proprement avec `htmlspecialchars()`.
> - **Dossiers prêts à implémenter** : `app/Core/` (`Router.php`, `Database.php`), `app/Controllers/` (`HomeController.php`), `app/Models/` (`User.php`), `app/Views/` — pour l'instant des fichiers squelettes vides prêts à recevoir le code ci-dessous.

Extrait réel de `AP-PHP/public/.htaccess` :

```apacheconf
Options -Indexes -MultiViews
DirectoryIndex index.php

<IfModule mod_rewrite.c>
    RewriteEngine On

    # Route all requests that do not match an existing file or directory to index.php
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule ^ index.php [QSA,L]
</IfModule>
```

> [!tip] Bonne pratique — Pourquoi un dossier `public/` dédié ?
> Seul le dossier `public/` doit être configuré comme `DocumentRoot` d'Apache ! Ainsi, `config/`, `.env`, `app/` et `vendor/` sont situés **en dehors de la racine web** : aucun visiteur ne peut les télécharger directement par URL.

---

## 📚 Implémentation complète prête pour eduQuiz

### 1. Le Routeur (`app/Core/Router.php`)

Ce routeur gère les méthodes `GET` et `POST`, ainsi que les paramètres dynamiques comme `/quiz/{id}` :

```php
<?php
declare(strict_types=1);

namespace App\Core;

class Router
{
    /** @var array<int, array{method: string, pattern: string, handler: array}> */
    private array $routes = [];

    public function get(string $path, array $handler): void
    {
        $this->addRoute('GET', $path, $handler);
    }

    public function post(string $path, array $handler): void
    {
        $this->addRoute('POST', $path, $handler);
    }

    private function addRoute(string $method, string $path, array $handler): void
    {
        // Transforme /quiz/{id} en regex #^/quiz/([^/]+)$#
        $pattern = preg_replace('#\{([a-zA-Z_][a-zA-Z0-9_]*)\}#', '([^/]+)', $path);
        $this->routes[] = [
            'method'  => $method,
            'pattern' => '#^' . $pattern . '$#',
            'handler' => $handler,
        ];
    }

    public function dispatch(string $method, string $uri): void
    {
        // Ne garde que le chemin sans les paramètres ?foo=bar
        $path = parse_url($uri, PHP_URL_PATH) ?: '/';

        foreach ($this->routes as $route) {
            if ($route['method'] === $method && preg_match($route['pattern'], $path, $matches)) {
                array_shift($matches); // Retire la correspondance complète
                [$controllerClass, $action] = $route['handler'];

                $controller = new $controllerClass();
                $controller->$action(...$matches);
                return;
            }
        }

        http_response_code(404);
        echo '404 - Page introuvable';
    }
}
```

### 2. Contrôleur de base (`app/Core/AbstractController.php`) & `HomeController`

```php
<?php
declare(strict_types=1);

namespace App\Core;

abstract class AbstractController
{
    protected function render(string $view, array $params = []): void
    {
        // Rend les clés du tableau disponibles comme variables dans la vue
        extract($params, EXTR_SKIP);

        // Capture le contenu de la vue dans un tampon pour l'injecter dans un layout global
        ob_start();
        require __DIR__ . '/../Views/' . $view . '.php';
        $content = ob_get_clean();

        require __DIR__ . '/../Views/layout.php';
    }

    protected function redirect(string $url): never
    {
        header('Location: ' . $url);
        exit;
    }
}
```

```php
<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\AbstractController;
use App\Models\Quiz;

class QuizController extends AbstractController
{
    public function show(string $id): void
    {
        $quiz = (new Quiz())->findById((int) $id);
        if (!$quiz) {
            http_response_code(404);
            $this->render('errors/404');
            return;
        }
        $this->render('quiz/show', ['quiz' => $quiz]);
    }
}
```

### 3. Le Front Controller complet (`public/index.php`)

```php
<?php
declare(strict_types=1);

require_once __DIR__ . '/../vendor/autoload.php';

use App\Core\Router;
use App\Controllers\HomeController;
use App\Controllers\QuizController;

session_start();

$router = new Router();
$router->get('/', [HomeController::class, 'index']);
$router->get('/quiz/{id}', [QuizController::class, 'show']);
$router->post('/quiz/{id}/submit', [QuizController::class, 'submit']);

$router->dispatch($_SERVER['REQUEST_METHOD'], $_SERVER['REQUEST_URI']);
```

---

## ⚠️ Pièges classiques en MVC

> [!warning] Point de vigilance
> - **Ne mets jamais de SQL dans une vue**, ni de HTML (`echo "<div>..."`) dans un modèle ou un contrôleur.
> - **Utilise `parse_url($uri, PHP_URL_PATH)`** dans le routeur : sinon `/quiz?page=2` ne correspondra pas à la route `/quiz`.
> - Si ton projet tourne dans un sous-dossier Apache (ex: `http://localhost/eduquiz/public/`), retire le préfixe de base avant le matching ou configure un `VirtualHost` dédié qui pointe directement sur `public/`.

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[PHP - POO, Namespaces et Autoloading PSR-4]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- [[PHP - Introduction à Symfony]]

> [!nav] Continuer la lecture
> [[PHP - POO, Namespaces et Autoloading PSR-4|← POO & PSR-4]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)|Sécurité Web →]]
