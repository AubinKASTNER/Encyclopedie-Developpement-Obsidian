---
langage: PHP
categorie: Architecture
niveau: Avancé
tags:
  - php
  - routage
  - front-controller
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[09 - PHP - MVC|← MVC]] [[11 - PHP - Sécurité|Sécurité →]]

# PHP — Routage et Front Controller

> [!info] Pourquoi du comment
> Couplée à un **Front Controller** (`public/index.php`), toute requête HTTP passe par un **point d'entrée unique** qui centralise la sécurité, l'autoloading et le **routage** des URL propres (`/quiz/12` au lieu de `/quiz.php?id=12`).

---

## 1. Le Routeur (`app/Core/Router.php`)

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

> [!warning] Point de vigilance
> **Utilise toujours `parse_url($uri, PHP_URL_PATH)`** dans le routeur : sinon `/quiz?page=2` ne correspondra pas à la route `/quiz`.

---

## 2. Le Front Controller complet (`public/index.php`)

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

> [!nav] Continuer la lecture
> [[09 - PHP - MVC|← MVC]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[11 - PHP - Sécurité|Sécurité →]]
