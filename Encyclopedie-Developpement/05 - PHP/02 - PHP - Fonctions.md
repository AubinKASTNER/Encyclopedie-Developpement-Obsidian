---
langage: PHP
categorie: Fondamentaux
niveau: Fondamental
tags:
  - php
  - fonctions
  - inclusions
  - json
  - datetime
projets_bts:
  - TP JPO
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[01 - PHP - Bases|← Bases]] [[03 - PHP - Formulaires|Formulaires →]]

# PHP — Fonctions, Inclusions, JSON et Dates

> [!info] Pourquoi du comment
> Structurer son code PHP en **fonctions typées**, découper ses fichiers avec `require_once __DIR__`, manipuler du **JSON** et gérer les dates avec **`DateTimeImmutable`** constitue le socle indispensable de toute application backend propre et maintenable.

---

## 1. Fonctions typées et paramètres par défaut

```php
function calculerMoyenne(array $notes, int $precision = 2): ?float
{
    if (empty($notes)) {
        return null; // type nullable (?float)
    }
    return round(array_sum($notes) / count($notes), $precision);
}
```

---

## 2. Inclusions de fichiers (`include` vs `require_once`)

> [!example] Dans tes projets BTS
> Dans **`JPO/Index.php` et `JPO/get_formation.php`**, tu as découpé la connexion SQL dans un fichier séparé avec `include 'connect.php'` et sécurisé l'affichage via `htmlspecialchars(...)`.

> [!tip] Bonne pratique — `require_once` plutôt que `include`
> | Instruction | Si fichier absent | Évite double inclusion ? | Quand l'utiliser |
> | :--- | :--- | :---: | :--- |
> | `include` | Warning (le script continue) | Non | Fragment HTML optionnel |
> | `include_once` | Warning | Oui | Template optionnel unique |
> | `require` | **Fatal Error** (arrêt net) | Non | Vue rendue plusieurs fois |
> | `require_once` | **Fatal Error** | Oui | Config, fonctions, classes (avant PSR-4) |
>
> Utilise toujours `__DIR__` pour des chemins fiables : `require_once __DIR__ . '/../config/database.php';`.

---

## 3. JSON et dates (`DateTimeImmutable`)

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

> [!nav] Continuer la lecture
> [[01 - PHP - Bases|← Bases]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[03 - PHP - Formulaires|Formulaires →]]
