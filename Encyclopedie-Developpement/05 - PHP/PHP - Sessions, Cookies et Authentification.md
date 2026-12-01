---
langage: PHP
categorie: Authentification & État
niveau: Intermédiaire
tags:
  - php
  - sessions
  - cookies
  - authentification
  - password-hash
projets_bts:
  - site_portfolio
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - Bases, Boucles, Fonctions et Formulaires|← Bases & Formulaires]] [[PHP - Connexion Base de Données (PDO et mysqli)|PDO & mysqli →]]

# PHP - Sessions, Cookies et Authentification

> [!info] Pourquoi du comment
> Le protocole **HTTP est sans état** (*stateless*) : le serveur oublie qui tu es entre deux clics. Pour maintenir une connexion utilisateur, un panier ou un quiz en cours, on utilise :
> - les **cookies** : petits fichiers clé/valeur stockés dans le navigateur et renvoyés à chaque requête ;
> - les **sessions PHP** (`$_SESSION`) : données stockées **côté serveur**, associées au navigateur par un unique cookie d'identifiant (`PHPSESSID`).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`last version/login.php`, `last version/index.php`, `logout.php`), tu as mis en place un système complet d'accès protégé par mot de passe :
> - Paramétrage sécurisé du cookie de session avant `session_start()` (`lifetime`, `secure`, `httponly`, `samesite => 'Strict'`).
> - Vérification d'un mot de passe haché en **bcrypt** (`$2y$10$...`) via `password_verify()`.
> - Stockage de l'état `$_SESSION["authenticated"] = true`, redirection avec `header("Location: index.php"); exit;`.
> - Déconnexion dans `logout.php` via `session_destroy()`.

Extrait réel de `site_portfolio/last version/login.php` :

```php
session_set_cookie_params([
    'lifetime' => 0,      // expire à la fermeture du navigateur
    'secure' => true,     // HTTPS obligatoire
    'httponly' => true,   // pas accessible via JS
    'samesite' => 'Strict'
]);

session_start();

$hashed_password = '$2y$10$2YQAq3ZfhW9VR1RP6Xv07eL/rVcdaH8W9wj5ofXVFLqYfznkXbZpC';

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    if (password_verify($_POST["password"], $hashed_password)) {
        $_SESSION["authenticated"] = true;
        header("Location: index.php");
        exit;
    } else {
        $error = "Mot de passe incorrect";
    }
}
```

Extrait de `site_portfolio/logout.php` :

```php
<?php
session_start();
session_destroy();
header("Location: login.php");
exit;
```

---

## ⚠️ Points de vigilance repérés dans tes projets

> [!warning] Point de vigilance — 3 failles subtiles à corriger dans ton portfolio
> 1. **Redirection vers un fichier `.html` non protégé** : la première version `site_portfolio/login.php` redirigeait vers `index.html`. Or Apache sert un `.html` directement sans exécuter PHP : n'importe qui pouvait taper `/index.html` sans se connecter ! Tu as très bien corrigé ça dans `last version/` en passant à `index.php` avec contrôle de `$_SESSION['authenticated']` en haut de page.
> 2. **Oubli de `session_regenerate_id(true)` après connexion** : sans régénération d'ID au moment du login, tu restes exposé à l'attaque par **fixation de session**.
> 3. **Déconnexion incomplète dans `logout.php`** : `session_destroy()` supprime les données côté serveur, mais ne vide pas `$_SESSION` en mémoire et ne supprime pas le cookie `PHPSESSID` dans le navigateur. Aussi, pense à utiliser `$_POST['password'] ?? ''` pour éviter un Warning si le champ est absent.

### Version renforcée du login et du logout

```php
// ✅ Après password_verify() réussi :
session_regenerate_id(true); // Nouveau PHPSESSID, ancien détruit
$_SESSION['authenticated'] = true;
$_SESSION['user_id'] = $user['id'];
$_SESSION['user_role'] = $user['role'];
header('Location: index.php');
exit; // Toujours exit après Location !
```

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

## 📚 Compléments indispensables

### 1. Hachage sécurisé des mots de passe

Ne stocke **jamais** un mot de passe en clair, ni avec `md5()` ou `sha1()` (cassés en millisecondes). Utilise toujours l'API native PHP :

```php
// À l'inscription : génère un hash salé automatiquement (bcrypt ou Argon2id)
$hash = password_hash($motDePasseEnClair, PASSWORD_DEFAULT);

// À la connexion : compare en temps constant
if (password_verify($saisieUtilisateur, $hashEnBdd)) {
    // Vérifie si l'algorithme par défaut de PHP a évolué
    if (password_needs_rehash($hashEnBdd, PASSWORD_DEFAULT)) {
        $nouveauHash = password_hash($saisieUtilisateur, PASSWORD_DEFAULT);
        // Mettre à jour en base de données...
    }
}
```

### 2. Authentification multi-utilisateurs avec BDD (PDO)

Pour un projet comme **eduQuiz** (`AP-PHP`), chaque utilisateur a sa ligne en base :

```php
$stmt = $pdo->prepare('SELECT id, email, password_hash, role FROM users WHERE email = :email');
$stmt->execute(['email' => trim($_POST['email'] ?? '')]);
$user = $stmt->fetch();

// Même message d'erreur si l'email n'existe pas OU si le mot de passe est faux
// (évite l'énumération des comptes existants)
if ($user && password_verify($_POST['password'] ?? '', $user['password_hash'])) {
    session_regenerate_id(true);
    $_SESSION['user'] = [
        'id'    => $user['id'],
        'email' => $user['email'],
        'role'  => $user['role'],
    ];
    header('Location: /dashboard');
    exit;
}

$error = 'Identifiants incorrects.';
```

### 3. Cookies HTTP (`setcookie` et `$_COOKIE`)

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

### 4. Protection contre la force brute (rate limiting simple)

```php
// Limiter à 5 tentatives échouées en session avant blocage temporaire
$_SESSION['login_attempts'] = ($_SESSION['login_attempts'] ?? 0);
$_SESSION['lockout_until'] = ($_SESSION['lockout_until'] ?? 0);

if (time() < $_SESSION['lockout_until']) {
    $error = 'Trop de tentatives. Réessaie dans quelques minutes.';
} elseif (!loginValide()) {
    $_SESSION['login_attempts']++;
    if ($_SESSION['login_attempts'] >= 5) {
        $_SESSION['lockout_until'] = time() + 300; // 5 minutes
    }
} else {
    $_SESSION['login_attempts'] = 0;
}
```

> [!tip] Bonne pratique — En environnement local HTTP
> Attention : `'secure' => true` empêche le cookie de session d'être envoyé sur `http://localhost` (sans HTTPS). En développement local, tu peux utiliser :
> `'secure' => (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')` pour que le code fonctionne en local ET force HTTPS en production.

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- [[PHP - Bases, Boucles, Fonctions et Formulaires]]

> [!nav] Continuer la lecture
> [[PHP - Bases, Boucles, Fonctions et Formulaires|← Bases & Formulaires]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[PHP - Connexion Base de Données (PDO et mysqli)|PDO & mysqli →]]
