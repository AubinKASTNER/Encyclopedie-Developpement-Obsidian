---
langage: PHP
categorie: Architecture
niveau: Avancé
tags:
  - php
  - mvc
  - htaccess
  - architecture
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[08 - PHP - Namespaces|← Namespaces]] [[10 - PHP - Routage|Routage →]]

# PHP — Architecture MVC et `.htaccess`

> [!info] Pourquoi du comment
> L'architecture **MVC (Modèle - Vue - Contrôleur)** sépare ton application en trois responsabilités nettes :
> - **Modèle (`Models/`)** : les données et les requêtes SQL (PDO). Ne sait jamais comment elles seront affichées.
> - **Vue (`Views/`)** : le rendu HTML (avec échappement `htmlspecialchars`). Ne fait jamais de requête SQL.
> - **Contrôleur (`Controllers/`)** : le chef d'orchestre qui reçoit la requête HTTP, appelle le Modèle puis passe les données à la Vue.

---

## 1. Flux complet d'une requête MVC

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

## 2. Dossier `public/` et réécriture d'URL (`.htaccess`)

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

## 3. Contrôleur de base (`AbstractController`) et `QuizController`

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

---

## 4. Pièges classiques en MVC

> [!warning] Point de vigilance
> - **Ne mets jamais de SQL dans une vue**, ni de HTML (`echo "<div>..."`) dans un modèle ou un contrôleur.
> - Si ton projet tourne dans un sous-dossier Apache (ex: `http://localhost/eduquiz/public/`), retire le préfixe de base avant le matching ou configure un `VirtualHost` dédié qui pointe directement sur `public/`.

> [!nav] Continuer la lecture
> [[08 - PHP - Namespaces|← Namespaces]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[10 - PHP - Routage|Routage →]]
