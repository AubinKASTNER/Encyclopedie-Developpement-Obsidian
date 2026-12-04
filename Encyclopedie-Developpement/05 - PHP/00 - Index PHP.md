---
langage: PHP
categorie: Index
niveau: Fondamental
tags:
  - php
  - index
  - web
  - backend
  - bts-sio
projets_bts:
  - AP-PHP (eduQuiz)
  - SymfonyProject
  - site_portfolio
  - TP JPO
  - TP2_IHM
  - ****
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🐘 Index PHP

> [!info] Pourquoi du comment
> **PHP** (*PHP: Hypertext Preprocessor*) est un langage de script exécuté **côté serveur**, conçu à l'origine pour générer des pages Web dynamiques et aujourd'hui capable de propulser des architectures MVC complètes, des API REST et des applications d'entreprise (Symfony, Laravel). Contrairement au JavaScript côté navigateur, le code PHP n'est **jamais envoyé** au client : seul le résultat HTML ou JSON généré est transmis par le serveur HTTP (Apache, Nginx).

---

## 🗺️ Carte des fiches PHP

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 1 | [[01 - PHP - Bases]] | Fondamental | Syntaxe, `declare(strict_types=1)`, variables, `??`, conditions (`if`, `switch`, `match`), boucles |
| 2 | [[02 - PHP - Fonctions]] | Fondamental | Fonctions typées, inclusions (`require_once` + `__DIR__`), JSON et `DateTimeImmutable` |
| 3 | [[03 - PHP - Formulaires]] | Fondamental | `$_GET`, `$_POST`, échappement XSS, validation `filter_var` et upload sécurisé `$_FILES` |
| 4 | [[04 - PHP - Sessions]] | Intermédiaire | Sessions sécurisées (`session_set_cookie_params`), déconnexion propre et cookies HTTP |
| 5 | [[05 - PHP - Authentification]] | Intermédiaire | `password_hash` / `password_verify`, `session_regenerate_id`, login PDO et rate limiting |
| 6 | [[06 - PHP - PDO]] | Intermédiaire | PDO vs `mysqli`, Singleton `Database`, requêtes préparées, CRUD, transactions et filtres E7 |
| 7 | [[07 - PHP - POO]] | Intermédiaire | Classes, encapsulation, PHP 8 property promotion, héritage, interfaces, `trait` et `enum` |
| 8 | [[08 - PHP - Namespaces]] | Intermédiaire | Namespaces (`namespace`/`use`), standard PSR-4 et autoloading Composer |
| 9 | [[09 - PHP - MVC]] | Avancé | Architecture Modèle/Vue/Contrôleur, dossier `public/`, `.htaccess` (`mod_rewrite`) et `AbstractController` |
| 10 | [[10 - PHP - Routage]] | Avancé | Front Controller (`public/index.php`), routeur personnalisé `GET`/`POST` et paramètres dynamiques |
| 11 | [[11 - PHP - Sécurité]] | Avancé | OWASP, injection SQL, XSS, CSRF, RBAC, fichiers privés (Path Traversal) et en-têtes HTTP |
| 12 | [[12 - PHP - PHPUnit]] | Avancé | Tests unitaires PHPUnit, `phpunit.xml`, `setUp`, assertions et exceptions |
| 13 | [[13 - PHP - Doxygen et CI]] | Avancé | Docblocks PHPDoc, Doxygen + Graphviz et workflows GitHub Actions (lint, tests, doc) |
| 14 | [[14 - PHP - Symfony]] | Avancé | Squelette Symfony 8, contrôleurs `#[Route]`, Twig, Doctrine ORM et commandes `bin/console` |

---

## 📂 Cartographie de tes projets BTS en PHP

> [!example] Dans tes projets BTS
> Tu as progressé en PHP de scripts procéduraux simples jusqu'à des architectures professionnelles :
> - **`TP2_IHM_AUBIN_KASTNER`** (`/mnt/c/BTS/TP/****/TP1-IHM/TP2_IHM_AUBIN_KASTNER/script.php`) : réception d'un formulaire HTML via `$_POST`, tableau associatif et boucle `foreach` sur des cases à cocher ([[01 - PHP - Bases]], [[03 - PHP - Formulaires]]).
> - **`JPO`** (`/mnt/c/BTS/TP/****/JPO/`) : inclusion de fichiers (`include`), connexion `mysqli`, génération dynamique d'un `<select>` depuis la base de données avec `htmlspecialchars` ([[02 - PHP - Fonctions]], [[06 - PHP - PDO]]).
> - **`site_portfolio`** (`/mnt/c/BTS/site_portfolio/last version/`) : authentification par mot de passe haché (`password_verify`), configuration stricte du cookie de session (`secure`, `httponly`, `samesite=Strict`), protection des pages, `logout.php` et proxy d'images `img.php` ([[04 - PHP - Sessions]], [[05 - PHP - Authentification]], [[11 - PHP - Sécurité]]).
> - **`****`** (`/mnt/c/BTS/TP/****/Voiture/index.php`) & **`SymfonyProject`** (`/var/www/html/SymfonyProject/my_project/`) : premiers exercices de POO (`Option`/`Voiture`, `Produit`/`Panier`) et mise en place d'un projet **Symfony 8.1 / PHP 8.4** avec Doctrine, Twig et Docker Compose ([[07 - PHP - POO]], [[14 - PHP - Symfony]]).
> - **`AP-PHP` (eduQuiz)** (`/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/`) : projet d'atelier professionnel en binôme posant les fondations d'une architecture **MVC maison** (Front Controller, `.htaccess`, PDO strict, dossiers `Middleware` / `Security`, CI GitHub Actions + Doxygen) ([[06 - PHP - PDO]], [[08 - PHP - Namespaces]], [[09 - PHP - MVC]], [[10 - PHP - Routage]], [[11 - PHP - Sécurité]], [[12 - PHP - PHPUnit]], [[13 - PHP - Doxygen et CI]]).

---

## 🎯 Feuille de route recommandée

1. Consolider les réflexes de sécurité de base (`??`, `htmlspecialchars`, `declare(strict_types=1)`) dans [[01 - PHP - Bases]], [[02 - PHP - Fonctions]] et [[03 - PHP - Formulaires]].
2. Maîtriser les sessions, l'authentification et le dialogue sécurisé avec MariaDB/PostgreSQL via [[04 - PHP - Sessions]], [[05 - PHP - Authentification]] et [[06 - PHP - PDO]].
3. Finaliser l'architecture objet et MVC de ton projet **eduQuiz** avec [[07 - PHP - POO]], [[08 - PHP - Namespaces]], [[09 - PHP - MVC]], [[10 - PHP - Routage]] et [[11 - PHP - Sécurité]].
4. Industrialiser ton code avec [[12 - PHP - PHPUnit]] et [[13 - PHP - Doxygen et CI]], puis découvrir la puissance d'un framework complet dans [[14 - PHP - Symfony]].
