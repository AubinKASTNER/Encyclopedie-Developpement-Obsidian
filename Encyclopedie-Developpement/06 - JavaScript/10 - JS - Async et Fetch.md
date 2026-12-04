---
langage: JavaScript
categorie: Moderne & Asynchrone
niveau: Avancé
tags:
  - javascript
  - fetch
  - async-await
  - promises
  - ajax
  - json
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[09 - JS - ES6+|← ES6+]]

# 10 - JS - Async et Fetch

> [!info] Pourquoi du comment
> Dans une application Web moderne (comme **eduQuiz** ou Symfony), tu ne veux pas recharger toute la page HTML juste pour valider une réponse de QCM, filtrer une liste ou charger un score. JavaScript permet de communiquer **en arrière-plan** avec ton serveur PHP via l'API **`fetch()`** (AJAX moderne), en manipulant des données au format **JSON** de façon **asynchrone** (`Promise`, `async`/`await`) sans jamais figer l'interface.

> [!example] Dans tes projets BTS — Prochaine étape sur eduQuiz
> `AP-PHP/public/assets/js/main.js` est encore vide : c'est l'endroit idéal pour mettre en pratique `fetch()` et `async`/`await` afin de valider des réponses ou charger des scores sans rechargement complet de la page.

---

## ⏳ 1. Programmation asynchrone : `Promise`, `async` et `await`

Une requête réseau peut prendre 50 ms ou 2 secondes. JavaScript étant mono-thread, il ne bloque pas la page pendant l'attente : les fonctions asynchrones renvoient une **Promesse (`Promise`)** représentant une valeur future (résolue ou rejetée).

Avec **`async` / `await`**, on écrit du code asynchrone aussi simplement que du code synchrone, avec un classique `try / catch` pour les erreurs !

---

## 🌐 2. Communiquer avec un backend PHP grâce à `fetch()`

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

> [!nav] Continuer la lecture
> [[09 - JS - ES6+|← ES6+]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]]
