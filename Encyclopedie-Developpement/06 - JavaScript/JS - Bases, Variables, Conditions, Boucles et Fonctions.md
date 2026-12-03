---
langage: JavaScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - javascript
  - es6
  - variables
  - conditions
  - boucles
  - fonctions
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[JS - Manipulation du DOM et Événements|DOM & Événements →]]

# JS - Bases, Variables, Conditions, Boucles et Fonctions

> [!info] Pourquoi du comment
> JavaScript est un langage **à typage dynamique** : une variable n'a pas de type figé à la déclaration, c'est la *valeur* stockée dedans qui porte le type (`string`, `number`, `boolean`, `null`, `undefined`, `object`). Le langage a énormément évolué avec **ES6 (2015)** : connaître la différence entre l'ancien style vu en cours d'initiation (`var`) et le style moderne que tu utilises dans ton portfolio (`const`, `let`, fonctions fléchées) est essentiel.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** :
>   - `var`, types dynamiques, `null`, concaténation `+`, `new Array(3)`, objet `Date` (`Exercice1.html`).
>   - `if / else`, `prompt()`, validation numérique avec `isNaN()`.
>   - Double boucle `for` imbriquée pour générer une table de multiplication (`P2_CODE1`).
>   - Fonctions nommées dans un fichier externe (`mesFonctions.js`, `P1_CODE4..7`) et pseudo-tableau `arguments`.
> - **Portfolio (`site_portfolio/script.js`)** :
>   - Déclarations modernes avec `const`, tableaux littéraux (`const messages = [...]`), tirage aléatoire `Math.floor(Math.random() * messages.length)`.
>   - Opérateur ternaire (`contactSection ? contactSection.querySelector('form') : null`).
>   - Méthode `.forEach(btn => { ... })` et fonctions fléchées `() => {}`.

Extrait moderne tiré de ton `site_portfolio/script.js` :

```javascript
const messages = [
    "Eh, tu pars déjà ? 👀",
    "On t’attend ! 😭",
    "Reviens vite ! 🚀",
];
document.title = messages[Math.floor(Math.random() * messages.length)];
```

---

## 📚 Les bases & compléments indispensables (ES6+)

### 1. `const` vs `let` vs `var` (pourquoi abandonner `var` ?)

Tu as utilisé `var` en 1re année et `const` dans ton portfolio, mais tu n'as encore jamais utilisé **`let`**. Voici la règle simple à appliquer partout :

| Mot-clé | Portée (*scope*) | Réassignable ? | Quand l'utiliser |
| :--- | :--- | :---: | :--- |
| **`const`** | Bloc `{ ... }` | ❌ Non (mais un tableau/objet reste modifiable à l'intérieur) | **Par défaut partout** ! |
| **`let`** | Bloc `{ ... }` | ✅ Oui | Uniquement quand la valeur doit changer (compteur de boucle, score, état) |
| **`var`** | Fonction (fuit hors des `if`/`for` !) | ✅ Oui | **À ne plus utiliser** (ancien ES3, source de bugs par *hoisting*) |

```javascript
const maxEssais = 3; // Ne changera jamais
let essais = 0;      // Va être incrémenté
essais++;
```

### 2. Égalité stricte `===` vs souple `==`

> [!warning] Point de vigilance — Le piège de `==` en JavaScript
> En JavaScript, `==` convertit les types en secret avant de comparer :
> - `0 == ""` vaut `true` 😱
> - `"5" == 5` vaut `true`
> - `null == undefined` vaut `true`
>
> Dans ton `site_portfolio/script.js` ligne 80, tu as écrit `if (event.target == modal)` : préfère **systématiquement `===` et `!==`** (égalité stricte de valeur ET de type) !

### 3. Template literals (backticks `` ` ``) et objets littéraux

Au lieu de concaténer avec `+` (`"Bonjour " + prenom + ", note : " + note`), utilise les **template literals** (accent grave `` ` ``) :

```javascript
const etudiant = {
    nom: "Kastner",
    prenom: "Aubin",
    classe: "2SIO SLAM",
    notes: [15, 17, 14]
};

// Interpolation claire + multi-lignes possible
const resume = `Étudiant : ${etudiant.prenom} ${etudiant.nom} (${etudiant.classe})`;
```

### 4. Conditions : `if / else if / else`, ternaire et `switch`

```javascript
// if / else if / else
if (score >= 16) {
    mention = "Très bien";
} else if (score >= 10) {
    mention = "Validé";
} else {
    mention = "À retravailler";
}

// Opérateur ternaire (pour un choix court sur une ligne)
const statut = estConnecte ? "En ligne" : "Hors ligne";

// switch (compare en ===)
switch (role) {
    case "admin":
        console.log("Accès complet");
        break;
    case "formateur":
        console.log("Gestion des quiz");
        break;
    default:
        console.log("Mode étudiant");
}
```

### 5. Toutes les boucles JavaScript

```javascript
const langages = ["PHP", "JavaScript", "SQL", "C#"];

// 1. for classique (quand tu as besoin de l'index i)
for (let i = 0; i < langages.length; i++) {
    console.log(`${i + 1}. ${langages[i]}`);
}

// 2. for...of (le plus propre pour parcourir un tableau, supporte break/continue)
for (const lang of langages) {
    console.log(lang);
}

// 3. .forEach() (pratique sur les tableaux et NodeList)
langages.forEach((lang, index) => {
    console.log(index, lang);
});

// 4. while (0 à N fois)
let compteur = 3;
while (compteur > 0) {
    console.log(compteur);
    compteur--;
}

// 5. do...while (au moins 1 exécution)
let essai;
do {
    essai = Math.floor(Math.random() * 10);
} while (essai !== 7);
```

### 6. Fonctions : nommées, fléchées, valeurs par défaut et paramètres rest `...args`

```javascript
// Fonction classique (utilisable avant sa déclaration)
function calculerTTC(prixHT, tauxTVA = 0.20) {
    return prixHT * (1 + tauxTVA);
}

// Fonction fléchée (arrow function) — syntaxe concise
const doubler = (x) => x * 2;

// Paramètres "rest" (...nombres) : remplace l'ancien pseudo-tableau `arguments` !
function additionner(...nombres) {
    let total = 0;
    for (const n of nombres) {
        total += n;
    }
    return total;
}

additionner(10, 20, 5); // 35
```

> [!tip] Bonne pratique — `Number.isNaN()` plutôt que `isNaN()`
> L'ancien `isNaN("bonjour")` convertit d'abord en nombre et renvoie `true`, mais `isNaN("")` renvoie `false` (car `""` devient `0`) ! Utilise `const val = Number(saisie); if (Number.isNaN(val)) { ... }` pour une validation numérique fiable.

---

## 🔗 Liens connexes
- [[00 - Index JavaScript|Index JavaScript]]
- [[00 - Accueil]]
- [[JS - Manipulation du DOM et Événements]]
- [[JS - JavaScript Moderne, Asynchrone et Fetch]]
- [[PHP - Bases, Boucles, Fonctions et Formulaires]]

> [!nav] Continuer la lecture
> [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[JS - Manipulation du DOM et Événements|DOM & Événements →]]
