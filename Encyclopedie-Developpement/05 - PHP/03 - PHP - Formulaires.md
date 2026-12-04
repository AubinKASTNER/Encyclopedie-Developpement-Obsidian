---
langage: PHP
categorie: Fondamentaux
niveau: Fondamental
tags:
  - php
  - formulaires
  - superglobales
  - upload
  - validation
projets_bts:
  - TP2_IHM
  - TP JPO
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[02 - PHP - Fonctions|← Fonctions]] [[04 - PHP - Sessions|Sessions →]]

# PHP — Formulaires, Superglobales et Upload (`$_FILES`)

> [!info] Pourquoi du comment
> Les formulaires HTML transmettent les saisies utilisateur au serveur via `$_GET`, `$_POST` et `$_FILES`. Côté PHP, il faut **toujours** vérifier la méthode HTTP, tester l'existence des clés (`??`), valider les formats (`filter_var`) et échapper toute sortie HTML (`htmlspecialchars`).

---

## 1. `$_GET` vs `$_POST` et validation `filter_var`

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

---

## 2. Traitement sécurisé d'un formulaire (tes TP BTS)

> [!example] Dans tes projets BTS
> - **`TP2_IHM_AUBIN_KASTNER/script.php`** : récupération de champs POST (`$_POST['nom']`, `$_POST['checkbox']`), tableau associatif de correspondance (`$tab_inscirption`) et parcours des cases cochées avec `foreach`.
> - **`site_portfolio/last version/login.php`** : détection de la méthode HTTP avec `$_SERVER["REQUEST_METHOD"] === "POST"`.

> [!warning] Point de vigilance — Accès direct à `$_POST` sans vérification ni échappement
> Dans `TP2_IHM_AUBIN_KASTNER/script.php` et `JPO/JPO_resultat.php`, tu lis directement `$_POST['nom']` ou `$_POST['checkbox']` puis tu fais `echo $nom;` :
> 1. Si l'utilisateur ouvre la page sans soumettre le formulaire (ou ne coche aucune case), PHP lève un **Warning `Undefined array key`** puis un **`foreach() argument must be of type array|object, null given`**.
> 2. Afficher directement `$nom` sans `htmlspecialchars()` ouvre une **faille XSS** (voir [[11 - PHP - Sécurité]]).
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

## 3. Upload de fichier avec `$_FILES`

Nécessite `enctype="multipart/form-data"` sur le `<form>` :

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

> [!nav] Continuer la lecture
> [[02 - PHP - Fonctions|← Fonctions]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[04 - PHP - Sessions|Sessions →]]
