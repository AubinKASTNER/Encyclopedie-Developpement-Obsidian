---
langage: JavaScript
categorie: Moderne & Asynchrone
niveau: Avancé
tags:
  - javascript
  - es6
  - fetch
  - async-await
  - promises
  - json
  - ajax
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[JS - Interactions UI, Modales et Timers|← UI, Modales & Timers]]

# JS - JavaScript Moderne, Asynchrone et Fetch

> [!info] Pourquoi du comment
> Dans une application Web moderne (comme **eduQuiz** ou Symfony), tu ne veux pas recharger toute la page HTML juste pour valider une réponse de QCM, filtrer une liste ou charger un score. JavaScript permet de communiquer **en arrière-plan** avec ton serveur PHP via l'API **`fetch()`** (AJAX moderne), en manipulant des données au format **JSON** de façon **asynchrone** (`Promise`, `async`/`await`) sans jamais figer l'interface.

> [!example] Dans tes projets BTS — Bilan honnête & prochaine étape
> Ces notions sont **encore absentes** de tes projets BTS actuels (et `AP-PHP/public/assets/js/main.js` est encore vide), mais elles font partie des attendus majeurs du **BTS SIO SLAM** et du travail en entreprise. Cette fiche te donne la boîte à outils complète pour passer directement à la pratique sur **eduQuiz** !

---

## 🧰 1. Outils ES6+ indispensables au quotidien

### Méthodes de tableaux : `map`, `filter`, `find`, `reduce`

Elles ne modifient pas le tableau d'origine et rendent le code beaucoup plus lisible que des boucles `for` imbriquées :

```javascript
const questions = [
    { id: 1, theme: "PHP", points: 2, reussie: true },
    { id: 2, theme: "SQL", points: 3, reussie: false },
    { id: 3, theme: "PHP", points: 2, reussie: true },
];

// filter : garder uniquement les éléments qui valident une condition
const questionsPHP = questions.filter((q) => q.theme === "PHP");

// map : transformer chaque élément en autre chose
const listeIds = questions.map((q) => q.id); // [1, 2, 3]

// find : récupérer le PREMIER élément correspondant (ou undefined)
const q2 = questions.find((q) => q.id === 2);

// reduce : agréger en une seule valeur (ex : total des points gagnés)
const scoreTotal = questions
    .filter((q) => q.reussie)
    .reduce((acc, q) => acc + q.points, 0); // 4
```

### Déstructuration, opérateur spread (`...`) et optional chaining (`?.`)

```javascript
// Déstructuration d'objet et de tableau
const user = { nom: "Kastner", role: "etudiant", email: "aubin@eduquiz.fr" };
const { nom, role } = user;

const [premier, second] = ["PHP", "JS", "SQL"];

// Spread (...) : copier ou fusionner sans muter l'original
const userMaj = { ...user, role: "admin" };
const tousLesTags = [...["php", "sql"], "js"];

// Optional chaining (?.) et nullish coalescing (??)
const ville = user.adresse?.ville ?? "Non renseignée";
```

### JSON : le langage commun entre JavaScript et PHP

```javascript
const reponseObj = { quizId: 12, reponses: [1, 3, 2] };

// Objet JS -> chaîne JSON (pour envoyer à PHP)
const texteJson = JSON.stringify(reponseObj);

// Chaîne JSON -> Objet JS (reçu de PHP)
const data = JSON.parse(texteJson);
```

---

## ⏳ 2. Programmation asynchrone : `Promise`, `async` et `await`

Une requête réseau peut prendre 50 ms ou 2 secondes. JavaScript étant mono-thread, il ne bloque pas la page pendant l'attente : les fonctions asynchrones renvoient une **Promesse (`Promise`)** représentant une valeur future (résolue ou rejetée).

Avec **`async` / `await`**, on écrit du code asynchrone aussi simplement que du code synchrone, avec un classique `try / catch` pour les erreurs !

---

## 🌐 3. Communiquer avec un backend PHP grâce à `fetch()`

### Exemple A : Requête `GET` (charger des quiz en JSON)

```javascript
async function chargerQuiz() {
    try {
        const response = await fetch("/api/quiz");

        // ⚠️ Piège classique : fetch() ne lève PAS d'erreur sur un HTTP 404 ou 500 !
        // Il faut TOUJOURS vérifier response.ok
        if (!response.ok) {
            throw new Error(`Erreur HTTP ${response.status}`);
        }

        const quizList = await response.json();
        console.log("Quiz reçus :", quizList);
        return quizList;
    } catch (error) {
        console.error("Impossible de charger les quiz :", error);
    }
}
```

### Exemple B : Requête `POST` JSON vers un contrôleur PHP (soumettre une réponse)

```javascript
async function envoyerReponse(quizId, choixId, csrfToken) {
    try {
        const response = await fetch(`/api/quiz/${quizId}/answer`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "X-CSRF-Token": csrfToken,
            },
            body: JSON.stringify({ choix_id: choixId }),
        });

        if (!response.ok) {
            throw new Error(`Échec de l'envoi (${response.status})`);
        }

        const resultat = await response.json();
        return resultat; // ex: { correct: true, score: 12 }
    } catch (error) {
        console.error("Erreur réseau :", error);
        return null;
    }
}
```

Et côté PHP (contrôleur API correspondant) :

```php
<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');

// Lire le corps JSON envoyé par fetch()
$payload = json_decode(file_get_contents('php://input'), true, 512, JSON_THROW_ON_ERROR);
$choixId = (int) ($payload['choix_id'] ?? 0);

// Traiter en BDD via PDO puis renvoyer du JSON
echo json_encode([
    'correct' => true,
    'score'   => 12,
], JSON_THROW_ON_ERROR);
```

> [!warning] Point de vigilance — `fetch()` et codes HTTP 404/500
> `fetch()` ne rejette la Promesse **qu'en cas de panne réseau** (serveur coupé, hors ligne, CORS bloqué). Une erreur HTTP `404` ou `500` passe quand même dans le `try` ! Vérifie donc **systématiquement** `if (!response.ok)` avant d'appeler `response.json()`.

---

## 📦 4. Modules ES (`import` / `export`) et Classes ES6

Pour organiser proprement `AP-PHP/public/assets/js/` sans tout entasser dans un seul fichier :

```html
<!-- Dans ton HTML : type="module" active automatiquement defer et le mode strict -->
<script type="module" src="/assets/js/main.js"></script>
```

```javascript
// assets/js/api.js
export async function getQuiz(id) {
    const res = await fetch(`/api/quiz/${id}`);
    if (!res.ok) throw new Error("Quiz introuvable");
    return res.json();
}

// assets/js/QuizPlayer.js (Classe ES6)
export class QuizPlayer {
    #score = 0; // Propriété privée (avec #)

    constructor(quiz) {
        this.quiz = quiz;
    }

    ajouterPoint() {
        this.#score++;
    }

    get score() {
        return this.#score;
    }
}

// assets/js/main.js
import { getQuiz } from "./api.js";
import { QuizPlayer } from "./QuizPlayer.js";

const quiz = await getQuiz(1);
const player = new QuizPlayer(quiz);
```

---

## 🔗 Liens connexes
- [[00 - Index JavaScript|Index JavaScript]]
- [[00 - Accueil]]
- [[JS - Bases, Variables, Conditions, Boucles et Fonctions]]
- [[JS - Manipulation du DOM et Événements]]
- [[PHP - Bases, Boucles, Fonctions et Formulaires]]
- [[PHP - Architecture MVC et Routage]]

> [!nav] Continuer la lecture
> [[JS - Interactions UI, Modales et Timers|← UI, Modales & Timers]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]]
