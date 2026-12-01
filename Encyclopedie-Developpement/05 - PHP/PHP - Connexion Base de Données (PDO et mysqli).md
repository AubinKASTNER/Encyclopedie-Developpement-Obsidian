---
langage: PHP
categorie: Base de données
niveau: Intermédiaire
tags:
  - php
  - pdo
  - mysqli
  - sql
  - crud
  - singleton
projets_bts:
  - AP-PHP (eduQuiz)
  - TP JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index PHP|Index PHP]] [[00 - Index par Catégorie|Catégories]] · [[PHP - Sessions, Cookies et Authentification|← Sessions & Auth]] [[PHP - POO, Namespaces et Autoloading PSR-4|POO & PSR-4 →]]

# PHP - Connexion Base de Données (PDO et mysqli)

> [!info] Pourquoi du comment
> Pour dialoguer avec un SGBDR (MariaDB, MySQL, PostgreSQL), PHP propose deux extensions modernes : **`mysqli`** (spécifique à MySQL/MariaDB) et **`PDO`** (*PHP Data Objects*). **PDO est la norme en BTS SIO et en entreprise** : même API quel que soit le SGBD, paramètres nommés (`:email`), gestion d'erreurs propre par exceptions (`PDOException`) et requêtes préparées natives contre les injections SQL.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Tu as pratiqué les deux approches :
> 1. **`JPO/connect.php` & `JPO/get_formation.php`** : connexion `new mysqli(...)`, exécution `$conn->query($sql)` et lecture ligne par ligne avec `while ($row = $result->fetch_assoc())`.
> 2. **`AP-PHP/config/database.php`** : une excellente configuration **PDO moderne** avec `declare(strict_types=1)`, variables d'environnement `getenv(...)`, encodage `charset=utf8mb4`, `ERRMODE_EXCEPTION`, `FETCH_ASSOC`, `ATTR_EMULATE_PREPARES => false`, et `try/catch (PDOException)` qui logue l'erreur côté serveur sans l'exposer au navigateur.

Extrait réel de ton excellent `AP-PHP/config/database.php` :

```php
<?php
declare(strict_types=1);

$host = getenv('DB_HOST') ?: '';
$port = getenv('DB_PORT') ?: '3306';
$db   = getenv('DB_NAME') ?: '';
$user = getenv('DB_USER') ?: '';
$pass = getenv('DB_PASS') ?: '';

$dsn = "mysql:host={$host};port={$port};dbname={$db};charset=utf8mb4";

$options = [
    PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES   => false,
];

try {
    $pdo = new PDO($dsn, $user, $pass, $options);
} catch (PDOException $e) {
    error_log('Erreur de connexion MariaDB : ' . $e->getMessage());
    http_response_code(500);
    exit('Une erreur technique est survenue.');
}
```

---

## ⚠️ Points de vigilance repérés dans tes projets

> [!warning] Point de vigilance — Bugs réels dans `AP-PHP/app/Core/Database.php` et `JPO/connect.php`
> 1. **Dans `AP-PHP/app/Core/Database.php`** :
>    - Tu fais `require '../config/database.php';` en haut du fichier (ce qui crée déjà `$pdo` dans la portée globale), puis dans `getConnection()` tu fais `new PDO($dsn, $user, $pass, $options)` : en PHP, les variables globales ne sont **pas visibles dans une méthode** (`Undefined variable $dsn`, etc.) !
>    - La méthode `getConnection()` ne contient aucun `return $pdo;` et n'assigne pas `$this->connection`.
>    - **Incohérence `.env` vs PHP** : ton fichier `.env` définit `DB_PASSWORD`, alors que `config/database.php` lit `getenv('DB_PASS')` — et aucun chargeur `.env` (comme `vlucas/phpdotenv`) n'est encore chargé pour remplir `getenv()`.
> 2. **Dans `JPO/connect.php`** :
>    - Identifiants en dur `root` / `root` (à éviter même en TP, préférer un utilisateur dédié aux droits limités).
>    - `die("Connection failed: " . $conn->connect_error)` affiche des informations techniques internes au visiteur.

### Vrai pattern Singleton `Database` corrigé pour `AP-PHP`

```php
<?php
declare(strict_types=1);

namespace App\Core;

use PDO;
use PDOException;

final class Database
{
    private static ?PDO $instance = null;

    // Constructeur privé : empêche new Database() depuis l'extérieur
    private function __construct() {}

    public static function getConnection(): PDO
    {
        if (self::$instance === null) {
            $host = $_ENV['DB_HOST'] ?? getenv('DB_HOST') ?: '127.0.0.1';
            $port = $_ENV['DB_PORT'] ?? getenv('DB_PORT') ?: '3306';
            $db   = $_ENV['DB_NAME'] ?? getenv('DB_NAME') ?: 'eduquiz';
            $user = $_ENV['DB_USER'] ?? getenv('DB_USER') ?: 'eduquiz_user';
            $pass = $_ENV['DB_PASSWORD'] ?? getenv('DB_PASSWORD') ?: '';

            $dsn = "mysql:host={$host};port={$port};dbname={$db};charset=utf8mb4";

            try {
                self::$instance = new PDO($dsn, $user, $pass, [
                    PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
                    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
                    PDO::ATTR_EMULATE_PREPARES   => false,
                ]);
            } catch (PDOException $e) {
                error_log('Erreur connexion BDD : ' . $e->getMessage());
                http_response_code(500);
                exit('Une erreur technique est survenue.');
            }
        }

        return self::$instance;
    }
}
```

---

## 📚 Compléments indispensables : Requêtes préparées, CRUD & Transactions

### 1. Pourquoi les requêtes préparées sont obligatoires ?

Dès qu'une requête SQL contient une donnée variable (issue d'un formulaire, d'une URL, d'une session...), n'utilise **jamais** `query()` avec concaténation. Utilise **`prepare()` + `execute()`** : le SGBD compile d'abord la structure SQL, puis reçoit les valeurs séparément comme de simples données. L'injection SQL devient impossible.

### 2. CRUD complet avec PDO

```php
<?php
declare(strict_types=1);

$pdo = \App\Core\Database::getConnection();

// --- CREATE (INSERT) ---
$stmt = $pdo->prepare(
    'INSERT INTO quiz (titre, description, formateur_id) VALUES (:titre, :desc, :formateur_id)'
);
$stmt->execute([
    'titre'        => 'Bases de PHP 8',
    'desc'         => 'QCM de révision BTS SIO',
    'formateur_id' => 4,
]);
$nouvelId = (int) $pdo->lastInsertId(); // Récupère l'ID auto-incrémenté

// --- READ : 1 seule ligne (fetch) ---
$stmt = $pdo->prepare('SELECT id, titre, description FROM quiz WHERE id = :id');
$stmt->execute(['id' => $nouvelId]);
$quiz = $stmt->fetch(); // tableau associatif ou false si non trouvé

// --- READ : plusieurs lignes (fetchAll) ---
$stmt = $pdo->prepare('SELECT id, titre FROM quiz WHERE formateur_id = :fid ORDER BY id DESC');
$stmt->execute(['fid' => 4]);
$tousLesQuiz = $stmt->fetchAll(); // tableau de tableaux (vide [] si aucun)

// --- READ : une seule valeur scalaire (fetchColumn) ---
$nbQuiz = (int) $pdo->query('SELECT COUNT(*) FROM quiz')->fetchColumn();

// --- UPDATE ---
$stmt = $pdo->prepare('UPDATE quiz SET titre = :titre WHERE id = :id');
$stmt->execute([
    'titre' => 'Bases de PHP 8.4',
    'id'    => $nouvelId,
]);
$lignesModifiees = $stmt->rowCount();

// --- DELETE ---
$stmt = $pdo->prepare('DELETE FROM quiz WHERE id = :id');
$stmt->execute(['id' => $nouvelId]);
```

### 3. Transactions PDO (`beginTransaction`, `commit`, `rollBack`)

Une transaction garantit le principe **tout ou rien** (propriétés ACID, voir [[SQL - DML, Transactions, Administration et Sécurité]]). Indispensable dès que tu dois exécuter plusieurs écritures liées (ex : créer une tentative de quiz ET enregistrer toutes ses réponses).

```php
try {
    $pdo->beginTransaction();

    $stmtTentative = $pdo->prepare(
        'INSERT INTO tentatives (user_id, quiz_id, score) VALUES (:uid, :qid, :score)'
    );
    $stmtTentative->execute(['uid' => $userId, 'qid' => $quizId, 'score' => $score]);
    $tentativeId = (int) $pdo->lastInsertId();

    $stmtReponse = $pdo->prepare(
        'INSERT INTO reponses_eleves (tentative_id, question_id, choix_id) VALUES (:tid, :qid, :cid)'
    );
    foreach ($reponses as $questionId => $choixId) {
        $stmtReponse->execute(['tid' => $tentativeId, 'qid' => $questionId, 'cid' => $choixId]);
    }

    $pdo->commit(); // Tout a réussi : on valide définitivement !
} catch (Throwable $e) {
    if ($pdo->inTransaction()) {
        $pdo->rollBack(); // Une erreur : on annule TOUT proprement
    }
    error_log($e->getMessage());
    throw $e;
}
```

### 4. Requêtes préparées avec filtres optionnels (`bindParam` — Épreuve E7)

> [!example] Dans tes exercices BTS (`GitHub/Cassin-SIO25-BDD-KastnerAubin/EpreuveE7/E7.md`)
> Tu as pratiqué un pattern très courant en examen E7 : une requête SQL unique avec des **filtres optionnels** (`(:param IS NULL OR colonne = :param)`) et liaison typée via `bindParam(..., PDO::PARAM_STR)`.

```php
$date   = (!empty($_POST['date_logs']))    ? $_POST['date_logs']    : null;
$nature = (!empty($_POST['type_de_logs'])) ? $_POST['type_de_logs'] : null;

$query = "SELECT * FROM t_logs
          WHERE (:date IS NULL OR DATE(log_date) = :date)
            AND (:nature IS NULL OR log_nature = :nature)
          ORDER BY log_date ASC";

$stmt = $pdo->prepare($query);
$stmt->bindValue(':date',   $date,   $date   === null ? PDO::PARAM_NULL : PDO::PARAM_STR);
$stmt->bindValue(':nature', $nature, $nature === null ? PDO::PARAM_NULL : PDO::PARAM_STR);
$stmt->execute();
$result = $stmt->fetchAll(PDO::FETCH_ASSOC);
```

> [!warning] Points de vigilance repérés dans `E7.md` et `JPO/stats.php`
> 1. Dans `E7.md`, tu avais écrit `DATE(log_nature) = :nature` (copier-coller de `DATE()` sur une colonne texte → corrige en `log_nature = :nature`). De plus, quand une variable vaut `null`, passe `PDO::PARAM_NULL` au lieu de `PDO::PARAM_STR` pour que `IS NULL` fonctionne réellement côté SQL !
> 2. Dans `GitHub/JPO/JPO/stats.php`, tu as fait un `SELECT COUNT(*) AS total FROM VISITEUR WHERE InteretVisiteur = '1' GROUP BY NumFormation` suivi d'un **seul** `$result->fetch_assoc()` sans boucle `while` : cela n'affiche que le compteur de la **première formation** au lieu d'une ligne par formation (ou enlève `GROUP BY` si tu veux le total global).

### 5. Comparatif rapide PDO vs `mysqli`

| Critère | PDO (Recommandé) | `mysqli` |
| :--- | :--- | :--- |
| SGBD supportés | MySQL, MariaDB, PostgreSQL, SQLite, SQL Server... | MySQL / MariaDB uniquement |
| Paramètres nommés (`:id`) | ✅ Oui | ❌ Non (`?` uniquement + `bind_param('is', ...)`) |
| Gestion d'erreurs | Exceptions natives (`ERRMODE_EXCEPTION`) | Modes hybrides |
| Portabilité avec C# / Java | Très proche d'ADO.NET (`SqlCommand` + paramètres) | Spécifique PHP/MySQL |

---

## 🔗 Liens connexes
- [[00 - Index PHP|Index PHP]]
- [[00 - Accueil]]
- [[00 - Index SQL|Index SQL]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]

> [!nav] Continuer la lecture
> [[PHP - Sessions, Cookies et Authentification|← Sessions & Auth]] [[00 - Index PHP|Index PHP]] [[00 - Accueil|Accueil]] [[PHP - POO, Namespaces et Autoloading PSR-4|POO & PSR-4 →]]
