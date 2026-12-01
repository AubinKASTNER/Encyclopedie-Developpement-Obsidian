---
langage: PHP
categorie: Fondamentaux
niveau: Fondamental
tags:
  - php
  - syntaxe
  - boucles
  - fonctions
  - formulaires
  - superglobales
projets_bts:
  - TP2_IHM
  - TP JPO
  - site_portfolio
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - Sessions, Cookies et Authentification|Sessions & Auth →]]

# PHP - Bases, Boucles, Fonctions et Formulaires

> [!info] Pourquoi du comment
> PHP s'exécute sur le serveur à chaque requête HTTP. Il reçoit les données envoyées par le navigateur via des **tableaux superglobaux** (`$_GET`, `$_POST`, `$_SERVER`, `$_FILES`), exécute ta logique métier (conditions, boucles, fonctions, accès BDD) puis produit la réponse HTML (ou JSON) renvoyée au client. Bien maîtriser ses bases — notamment le **typage strict**, la **vérification des entrées** et l'**échappement des sorties** — t'évite 90 % des bugs et des failles web.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`TP2_IHM_AUBIN_KASTNER/script.php`** : récupération de champs POST (`$_POST['nom']`, `$_POST['checkbox']`), tableau associatif de correspondance (`$tab_inscirption`) et parcours des cases cochées avec `foreach`.
> - **`site_portfolio/last version/login.php`** : détection de la méthode HTTP avec `$_SERVER["REQUEST_METHOD"] === "POST"`, syntaxe alternative de template `<?php if ($error): ?> ... <?php endif; ?>` et balise courte d'affichage `<?= $error ?>`.
> - **`JPO/Index.php` et `JPO/get_formation.php`** : découpage avec `include 'connect.php'` et échappement HTML via `htmlspecialchars(...)`.
> - **`AP-PHP/config/database.php` et `public/index.php`** : activation du mode strict `declare(strict_types=1);` et échappement complet `htmlspecialchars($requestUri, ENT_QUOTES, 'UTF-8')`.

Extrait de ton fichier `site_portfolio/last version/login.php` (syntaxe claire pour mêler PHP et HTML) :

```php
<?php if ($error): ?>
    <div class="error"><?= htmlspecialchars($error, ENT_QUOTES, 'UTF-8') ?></div>
<?php endif; ?>
```

Extrait de ton fichier `TP2_IHM_AUBIN_KASTNER/script.php` (tableau associatif + boucle `foreach`) :

```php
$tab_inscirption = [
    "1" => "BTS",
    "2" => "IUT",
    "3" => "AUTRE"
];
echo "<h1>Inscription : </h1><br><p> ";
foreach ($inscription as $i) {
    echo "$tab_inscirption[$i] ";
}
echo "</p>";
```

---

## ⚠️ Points de vigilance repérés dans tes TP

> [!warning] Point de vigilance — Accès direct à `$_POST` sans vérification ni échappement
> Dans `TP2_IHM_AUBIN_KASTNER/script.php` et `JPO/JPO_resultat.php`, tu lis directement `$_POST['nom']` ou `$_POST['checkbox']` puis tu fais `echo $nom;` :
> 1. Si l'utilisateur ouvre la page sans soumettre le formulaire (ou ne coche aucune case), PHP lève un **Warning `Undefined array key`** puis un **`foreach() argument must be of type array|object, null given`**.
> 2. Afficher directement `$nom` sans `htmlspecialchars()` ouvre une **faille XSS** (voir [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]).
> 3. Dans `JPO/JPO.html`, l'attribut `action="JPO.php"` pointait vers un fichier inexistant au lieu de `JPO_resultat.php` !

### Version corrigée et sécurisée de `script.php`

```php
<?php
declare(strict_types=1);

// 1. Vérifier que le formulaire a bien été soumis en POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Location: formulaire.html');
    exit;
}

// 2. Récupérer les valeurs avec l'opérateur de coalescence nulle (??) + trim()
$nom = trim($_POST['nom'] ?? '');
$prenom = trim($_POST['prenom'] ?? '');
$terminale = $_POST['terminale'] ?? 'Non renseignée';
$disciplineFav = $_POST['select'] ?? 'Non renseignée';
$inscriptions = isset($_POST['checkbox']) && is_array($_POST['checkbox'])
    ? $_POST['checkbox']
    : [];
$message = trim($_POST['message'] ?? '');

$correspondances = [
    '1' => 'BTS',
    '2' => 'IUT',
    '3' => 'AUTRE',
];

// Fonction utilitaire d'échappement HTML
function e(string $valeur): string
{
    return htmlspecialchars($valeur, ENT_QUOTES, 'UTF-8');
}
?>
<p>Nom : <?= e($nom) ?></p>
<p>Inscriptions :
    <?php foreach ($inscriptions as $code): ?>
        <?php if (isset($correspondances[$code])): ?>
            <span><?= e($correspondances[$code]) ?></span>
        <?php endif; ?>
    <?php endforeach; ?>
</p>
```

---

## 📚 Les bases & compléments indispensables

### 1. Typage strict, variables et vérifications

Place toujours `declare(strict_types=1);` en première instruction de tes fichiers PHP : PHP refusera alors les conversions implicites silencieuses (ex: passer `"42"` à une fonction qui attend un `int`).

```php
<?php
declare(strict_types=1);

$age = 20;            // int
$moyenne = 14.75;     // float
$prenom = 'Aubin';    // string
$estActif = true;     // bool
$notes = [15, 18, 12]; // array (indexé)
$etudiant = ['nom' => 'Kastner', 'classe' => 'SIO2']; // array associatif

// Vérifier l'existence / le contenu d'une variable :
isset($etudiant['nom']);   // true si la clé existe ET vaut autre chose que null
empty($etudiant['bio']);   // true si absent, null, "", "0", 0, false ou []
$ville = $_GET['ville'] ?? 'Strasbourg'; // opérateur de coalescence nulle (très utilisé !)
```

### 2. Structures conditionnelles : `if/elseif/else`, `switch`, `match` (PHP 8)

```php
// 1. Classique if / elseif / else (toujours privilégier === et !==)
if ($note >= 16) {
    $mention = 'Très bien';
} elseif ($note >= 12) {
    $mention = 'Assez bien';
} else {
    $mention = 'Passable';
}

// 2. switch (attention : comparaison souple == et besoin de break)
switch ($role) {
    case 'admin':
        $acces = 'Complet';
        break;
    case 'formateur':
        $acces = 'Création de quiz';
        break;
    default:
        $acces = 'Étudiant';
        break;
}

// 3. match (PHP 8+) : comparaison stricte ===, pas de break, retourne une valeur !
$libelleRole = match ($role) {
    'admin'     => 'Administrateur',
    'formateur' => 'Formateur',
    'etudiant'  => 'Étudiant',
    default     => 'Invité',
};
```

### 3. Toutes les boucles PHP

```php
// for : quand on connaît le nombre d'itérations
for ($i = 1; $i <= 5; $i++) {
    echo "Question n°{$i}\n";
}

// while : tant que la condition est vraie (0 à N fois)
$essais = 0;
while ($essais < 3) {
    $essais++;
}

// do...while : s'exécute AU MOINS UNE FOIS avant de tester
$code = '';
do {
    $code = (string) random_int(1000, 9999);
} while ($code === '0000');

// foreach : la reine pour parcourir tableaux et résultats SQL
foreach ($etudiant as $cle => $valeur) {
    echo "{$cle} : {$valeur}\n";
}
```

### 4. Fonctions typées, paramètres par défaut et inclusions

```php
function calculerMoyenne(array $notes, int $precision = 2): ?float
{
    if (empty($notes)) {
        return null; // type nullable (?float)
    }
    return round(array_sum($notes) / count($notes), $precision);
}
```

> [!tip] Bonne pratique — `require_once` plutôt que `include`
> | Instruction | Si fichier absent | Évite double inclusion ? | Quand l'utiliser |
> | :--- | :--- | :---: | :--- |
> | `include` | Warning (le script continue) | Non | Fragment HTML optionnel |
> | `include_once` | Warning | Oui | Template optionnel unique |
> | `require` | **Fatal Error** (arrêt net) | Non | Vue rendue plusieurs fois |
> | `require_once` | **Fatal Error** | Oui | Config, fonctions, classes (avant PSR-4) |
>
> Utilise toujours `__DIR__` pour des chemins fiables : `require_once __DIR__ . '/../config/database.php';`.

### 5. Formulaires : `$_GET`, `$_POST`, validation `filter_var` et upload `$_FILES`

- **`$_GET`** : paramètres dans l'URL (`?page=2&search=php`). Idéal pour la recherche, le tri, la pagination (jamais pour un mot de passe !).
- **`$_POST`** : données envoyées dans le corps de la requête HTTP. Idéal pour la création/modification de données et l'authentification (voir [[HTML - Formulaires et Contrôles IHM]]).

```php
// Validation d'un email et d'un entier avec filter_var
$email = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
$age   = filter_var($_POST['age'] ?? '', FILTER_VALIDATE_INT, [
    'options' => ['min_range' => 16, 'max_range' => 99]
]);

if ($email === false) {
    $erreurs['email'] = "Adresse e-mail invalide.";
}
```

**Upload de fichier avec `$_FILES`** (nécessite `enctype="multipart/form-data"` sur le `<form>`) :

```php
if (isset($_FILES['avatar']) && $_FILES['avatar']['error'] === UPLOAD_ERR_OK) {
    $tmpPath = $_FILES['avatar']['tmp_name'];
    $tailleMax = 2 * 1024 * 1024; // 2 Mo

    // Vérifier le vrai type MIME (ne jamais se fier à l'extension du nom de fichier !)
    $finfo = new finfo(FILEINFO_MIME_TYPE);
    $mime = $finfo->file($tmpPath);
    $autorises = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];

    if ($_FILES['avatar']['size'] <= $tailleMax && isset($autorises[$mime])) {
        $nomUnique = bin2hex(random_bytes(16)) . '.' . $autorises[$mime];
        move_uploaded_file($tmpPath, __DIR__ . '/uploads/' . $nomUnique);
    }
}
```

### 6. JSON et dates (`DateTimeImmutable`)

```php
// Encoder un tableau PHP en JSON (API / réponse AJAX)
$payload = ['status' => 'ok', 'score' => 18];
$json = json_encode($payload, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE);

// Décoder un JSON en tableau associatif
$data = json_decode($json, true, 512, JSON_THROW_ON_ERROR);

// Dates modernes et immuables (préférer DateTimeImmutable à date())
$maintenant = new DateTimeImmutable('now', new DateTimeZone('Europe/Paris'));
$dansSeptJours = $maintenant->modify('+7 days');
echo $maintenant->format('d/m/Y H:i');
```

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[HTML - Formulaires et Contrôles IHM]]
- [[PHP - Sessions, Cookies et Authentification]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]

> [!nav] Continuer la lecture
> [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[PHP - Sessions, Cookies et Authentification|Sessions & Auth →]]
