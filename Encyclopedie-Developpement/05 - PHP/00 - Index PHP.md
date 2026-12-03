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
| 1 | [[PHP - Bases, Boucles, Fonctions et Formulaires]] | Fondamental | Syntaxe, types stricts, conditions (`if`, `switch`, `match`), boucles, fonctions typées, `$_POST` / `$_GET` / `$_FILES`, JSON |
| 2 | [[PHP - Sessions, Cookies et Authentification]] | Intermédiaire | Sessions sécurisées, `password_hash` / `password_verify`, cookies HTTP, protection de pages et déconnexion propre |
| 3 | [[PHP - Connexion Base de Données (PDO et mysqli)]] | Intermédiaire | PDO vs `mysqli`, requêtes préparées, CRUD complet, Singleton `Database`, transactions |
| 4 | [[PHP - POO, Namespaces et Autoloading PSR-4]] | Intermédiaire | Classes, encapsulation, PHP 8 property promotion, héritage, interfaces, namespaces et Composer PSR-4 |
| 5 | [[PHP - Architecture MVC et Routage]] | Avancé | Front Controller, `.htaccess` + `mod_rewrite`, séparation Modèle/Vue/Contrôleur, routeur personnalisé |
| 6 | [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] | Avancé | XSS, jetons CSRF, requêtes préparées, middlewares, gestion des rôles/permissions (RBAC), en-têtes HTTP |
| 7 | [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] | Avancé | Tests unitaires PHPUnit, docblocks PHPDoc, génération Doxygen et intégration continue GitHub Actions |
| 8 | [[PHP - Introduction à Symfony]] | Avancé | Squelette Symfony 8, contrôleurs `#[Route]`, Twig, Doctrine ORM et commandes `bin/console` |

---

## 📂 Cartographie de tes projets BTS en PHP

> [!example] Dans tes projets BTS
> Tu as progressé en PHP de scripts procéduraux simples jusqu'à des architectures professionnelles :
> - **`TP2_IHM_AUBIN_KASTNER`** (`/mnt/c/BTS/TP/****/TP1-IHM/TP2_IHM_AUBIN_KASTNER/script.php`) : réception d'un formulaire HTML via `$_POST`, tableau associatif et boucle `foreach` sur des cases à cocher.
> - **`JPO`** (`/mnt/c/BTS/TP/****/JPO/`) : inclusion de fichiers (`include`), connexion `mysqli`, génération dynamique d'un `<select>` depuis la base de données avec `htmlspecialchars`.
> - **`site_portfolio`** (`/mnt/c/BTS/site_portfolio/last version/`) : authentification par mot de passe haché (`password_verify`), configuration stricte du cookie de session (`secure`, `httponly`, `samesite=Strict`), protection des pages et `logout.php`.
> - **`****`** (`/mnt/c/BTS/TP/****/Voiture/index.php`) & **`SymfonyProject`** (`/var/www/html/SymfonyProject/my_project/`) : premiers exercices de POO (`Option`/`Voiture`, `Produit`/`Panier`) et mise en place d'un projet **Symfony 8.1 / PHP 8.4** avec Doctrine, Twig et Docker Compose (PostgreSQL + Mailpit).
> - **`AP-PHP` (eduQuiz)** (`/var/www/html/Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/`) : projet d'atelier professionnel en binôme posant les fondations d'une architecture **MVC maison** (Front Controller, `.htaccess`, PDO strict, dossiers `Middleware` / `Security`, CI GitHub Actions + Doxygen).

---

## 🎯 Feuille de route recommandée

1. Consolider les réflexes de sécurité de base (`??`, `htmlspecialchars`, `declare(strict_types=1)`) dans [[PHP - Bases, Boucles, Fonctions et Formulaires]].
2. Maîtriser le dialogue sécurisé avec MariaDB/PostgreSQL via [[PHP - Connexion Base de Données (PDO et mysqli)]] et [[00 - Index SQL|Index SQL]].
3. Finaliser l'architecture objet et MVC de ton projet **eduQuiz** avec [[PHP - POO, Namespaces et Autoloading PSR-4]], [[PHP - Architecture MVC et Routage]] et [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]].
4. Industrialiser ton code avec [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] et découvrir la puissance d'un framework complet dans [[PHP - Introduction à Symfony]].

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[00 - Index SQL|Index SQL]]
- [[00 - Index HTML & CSS|Index HTML & CSS]]
- [[00 - Index JavaScript|Index JavaScript]]
