---
langage: PHP
categorie: Fondamentaux
niveau: Fondamental
tags:
  - php
  - syntaxe
  - conditions
  - boucles
projets_bts:
  - TP2_IHM
  - site_portfolio
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[02 - PHP - Fonctions|Fonctions →]]

# PHP — Bases, Conditions et Boucles

> [!info] Pourquoi du comment
> PHP s'exécute sur le serveur à chaque requête HTTP. Il reçoit les données envoyées par le navigateur via des **tableaux superglobaux** (`$_GET`, `$_POST`, `$_SERVER`, `$_FILES`), exécute ta logique métier (conditions, boucles, fonctions, accès BDD) puis produit la réponse HTML (ou JSON) renvoyée au client. Bien maîtriser ses bases — notamment le **typage strict**, la **vérification des entrées** et l'**échappement des sorties** — t'évite 90 % des bugs et des failles web.

---

## 1. Typage strict, variables et vérifications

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

> [!example] Dans tes projets BTS
> - **`AP-PHP/config/database.php` et `public/index.php`** : activation du mode strict `declare(strict_types=1);` et échappement complet `htmlspecialchars($requestUri, ENT_QUOTES, 'UTF-8')`.
> - **`site_portfolio/last version/login.php`** : syntaxe alternative de template `<?php if ($error): ?> ... <?php endif; ?>` et balise courte d'affichage `<?= $error ?>` :
> ```php
> <?php if ($error): ?>
>     <div class="error"><?= htmlspecialchars($error, ENT_QUOTES, 'UTF-8') ?></div>
> <?php endif; ?>
> ```

---

## 2. Structures conditionnelles : `if/elseif/else`, `switch`, `match` (PHP 8)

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

---

## 3. Toutes les boucles PHP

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

> [!example] Dans tes projets BTS
> Extrait de ton fichier `TP2_IHM_AUBIN_KASTNER/script.php` (tableau associatif + boucle `foreach`) :
> ```php
> $tab_inscirption = [
>     "1" => "BTS",
>     "2" => "IUT",
>     "3" => "AUTRE"
> ];
> echo "<h1>Inscription : </h1><br><p> ";
> foreach ($inscription as $i) {
>     echo "$tab_inscirption[$i] ";
> }
> echo "</p>";
> ```

> [!nav] Continuer la lecture
> [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[02 - PHP - Fonctions|Fonctions →]]
