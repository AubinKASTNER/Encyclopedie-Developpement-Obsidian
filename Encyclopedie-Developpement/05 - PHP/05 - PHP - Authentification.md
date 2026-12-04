---
langage: PHP
categorie: Authentification & État
niveau: Intermédiaire
tags:
  - php
  - authentification
  - password-hash
  - securite
projets_bts:
  - site_portfolio
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[04 - PHP - Sessions|← Sessions]] [[06 - PHP - PDO|PDO →]]

# PHP — Authentification et Hachage de Mots de Passe

> [!info] Pourquoi du comment
> L'authentification consiste à vérifier l'identité d'un utilisateur sans jamais stocker son mot de passe en clair. PHP fournit une API cryptographique native (`password_hash`, `password_verify`) qu'il faut combiner avec `session_regenerate_id(true)` et un contrôle contre la force brute.

---

## 1. Hachage sécurisé des mots de passe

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

---

## 2. Ce que tu as pratiqué dans `site_portfolio`

> [!example] Dans tes projets BTS
> Dans **`site_portfolio/last version/login.php`**, tu vérifies un mot de passe haché en **bcrypt** (`$2y$10$...`) via `password_verify()`, stockes `$_SESSION["authenticated"] = true` puis rediriges avec `header("Location: index.php"); exit;` :
> ```php
> $hashed_password = '$2y$10$2YQAq3ZfhW9VR1RP6Xv07eL/rVcdaH8W9wj5ofXVFLqYfznkXbZpC';
>
> if ($_SERVER["REQUEST_METHOD"] === "POST") {
>     if (password_verify($_POST["password"], $hashed_password)) {
>         $_SESSION["authenticated"] = true;
>         header("Location: index.php");
>         exit;
>     } else {
>         $error = "Mot de passe incorrect";
>     }
> }
> ```

> [!warning] Point de vigilance — Failles subtiles à corriger dans ton portfolio
> 1. **Redirection vers un fichier `.html` non protégé** : la première version `site_portfolio/login.php` redirigeait vers `index.html`. Or Apache sert un `.html` directement sans exécuter PHP : n'importe qui pouvait taper `/index.html` sans se connecter ! Tu as très bien corrigé ça dans `last version/` en passant à `index.php` avec contrôle de `$_SESSION['authenticated']` en haut de page.
> 2. **Oubli de `session_regenerate_id(true)` après connexion** : sans régénération d'ID au moment du login, tu restes exposé à l'attaque par **fixation de session**.
> 3. Pense à utiliser `$_POST['password'] ?? ''` pour éviter un Warning si le champ est absent.

### Version renforcée du login
```php
// ✅ Après password_verify() réussi :
session_regenerate_id(true); // Nouveau PHPSESSID, ancien détruit
$_SESSION['authenticated'] = true;
$_SESSION['user_id'] = $user['id'];
$_SESSION['user_role'] = $user['role'];
header('Location: index.php');
exit; // Toujours exit après Location !
```

---

## 3. Authentification multi-utilisateurs avec BDD (PDO)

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

---

## 4. Protection contre la force brute (rate limiting simple)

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

> [!nav] Continuer la lecture
> [[04 - PHP - Sessions|← Sessions]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[06 - PHP - PDO|PDO →]]
