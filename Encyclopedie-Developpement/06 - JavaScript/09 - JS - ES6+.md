---
langage: JavaScript
categorie: Moderne & Asynchrone
niveau: Avancé
tags:
  - javascript
  - es6
  - map-filter-reduce
  - destructuration
  - json
  - modules
  - classes
projets_bts:
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[08 - JS - Timers et Storage|← Timers et Storage]] [[10 - JS - Async et Fetch|Async et Fetch →]]

# 09 - JS - ES6+

> [!info] Pourquoi du comment
> Le JavaScript moderne (ES6 et versions suivantes) fournit des outils puissants pour manipuler des tableaux sans boucles imbriquées, déstructurer des objets, échanger en JSON et organiser son code en modules et classes propres.

> [!example] Dans tes projets BTS — Bilan honnête & prochaine étape
> Ces notions sont **encore absentes** de tes projets BTS actuels (et `AP-PHP/public/assets/js/main.js` est encore vide), mais elles font partie des attendus majeurs du **BTS SIO SLAM** et du travail en entreprise. Cette fiche te donne la boîte à outils complète pour passer directement à la pratique sur **eduQuiz** !

---

## 🧰 1. Méthodes de tableaux : `map`, `filter`, `find`, `reduce`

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

---

## 🧰 2. Déstructuration, opérateur spread (`...`) et optional chaining (`?.`)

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

---

## 🧰 3. JSON : le langage commun entre JavaScript et PHP

```javascript
const reponseObj = { quizId: 12, reponses: [1, 3, 2] };

// Objet JS -> chaîne JSON (pour envoyer à PHP)
const texteJson = JSON.stringify(reponseObj);

// Chaîne JSON -> Objet JS (reçu de PHP)
const data = JSON.parse(texteJson);
```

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

> [!nav] Continuer la lecture
> [[08 - JS - Timers et Storage|← Timers et Storage]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[10 - JS - Async et Fetch|Async et Fetch →]]
