---
langage: PHP
categorie: Authentification & État
niveau: Intermédiaire
tags:
  - php
  - sessions
  - cookies
projets_bts:
  - site_portfolio
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[03 - PHP - Formulaires|← Formulaires]] [[05 - PHP - Authentification|Authentification →]]

# PHP — Sessions et Cookies HTTP

> [!info] Pourquoi du comment
> Le protocole **HTTP est sans état** (*stateless*) : le serveur oublie qui tu es entre deux clics. Pour maintenir une connexion utilisateur, un panier ou un quiz en cours, on utilise :
> - les **cookies** : petits fichiers clé/valeur stockés dans le navigateur et renvoyés à chaque requête ;
> - les **sessions PHP** (`$_SESSION`) : données stockées **côté serveur**, associées au navigateur par un unique cookie d'identifiant (`PHPSESSID`).

---

## 1. Configurer une session sécurisée (`session_set_cookie_params`)

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`last version/login.php`, `last version/index.php`, `logout.php`), tu as configuré le cookie de session de manière stricte avant `session_start()` :
> ```php
> session_set_cookie_params([
>     'lifetime' => 0,      // expire à la fermeture du navigateur
>     'secure' => true,     // HTTPS obligatoire
>     'httponly' => true,   // pas accessible via JS
>     'samesite' => 'Strict'
> ]);
>
> session_start();
> ```

> [!tip] Bonne pratique — En environnement local HTTP
> Attention : `'secure' => true` empêche le cookie de session d'être envoyé sur `http://localhost` (sans HTTPS). En développement local, tu peux utiliser :
> `'secure' => (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')` pour que le code fonctionne en local ET force HTTPS en production.

---

## 2. Déconnexion propre (`logout.php`)

Extrait initial de `site_portfolio/logout.php` :
```php
<?php
session_start();
session_destroy();
header("Location: login.php");
exit;
```

> [!warning] Point de vigilance — Déconnexion incomplète dans `logout.php`
> `session_destroy()` supprime les données côté serveur, mais ne vide pas `$_SESSION` en mémoire et ne supprime pas le cookie `PHPSESSID` dans le navigateur.

### Version complète selon la doc officielle PHP
```php
<?php
// ✅ logout.php complet selon la doc officielle PHP
declare(strict_types=1);
session_start();

// 1. Vider le tableau de session en mémoire
$_SESSION = [];

// 2. Expirer le cookie de session côté navigateur
if (ini_get('session.use_cookies')) {
    $params = session_get_cookie_params();
    setcookie(
        session_name(),
        '',
        [
            'expires'  => time() - 42000,
            'path'     => $params['path'],
            'domain'   => $params['domain'],
            'secure'   => $params['secure'],
            'httponly' => $params['httponly'],
            'samesite' => $params['samesite'] ?: 'Lax',
        ]
    );
}

// 3. Détruire la session côté serveur
session_destroy();

header('Location: login.php');
exit;
```

---

## 3. Cookies HTTP (`setcookie` et `$_COOKIE`)

Un cookie doit **toujours** être défini avant le moindre affichage HTML (`echo` ou espace avant `<?php`). Il sert pour des préférences non sensibles (thème sombre, langue) — jamais pour stocker `isAdmin=true` !

```php
// Créer un cookie valable 30 jours
setcookie('theme', 'dark', [
    'expires'  => time() + 60 * 60 * 24 * 30,
    'path'     => '/',
    'secure'   => true,   // transmis uniquement en HTTPS
    'httponly' => true,   // inaccessible en document.cookie (anti-XSS)
    'samesite' => 'Lax',  // protection CSRF de base
]);

// Lire un cookie (au chargement suivant)
$theme = $_COOKIE['theme'] ?? 'light';
```

> [!nav] Continuer la lecture
> [[03 - PHP - Formulaires|← Formulaires]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[05 - PHP - Authentification|Authentification →]]
