---
langage: JavaScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - javascript
  - es6
  - variables
  - types
  - template-literals
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[02 - JS - Conditions|Conditions →]]

# 01 - JS - Bases

> [!info] Pourquoi du comment
> JavaScript est un langage **à typage dynamique** : une variable n'a pas de type figé à la déclaration, c'est la *valeur* stockée dedans qui porte le type (`string`, `number`, `boolean`, `null`, `undefined`, `object`). Le langage a énormément évolué avec **ES6 (2015)** : connaître la différence entre l'ancien style vu en cours d'initiation (`var`) et le style moderne que tu utilises dans ton portfolio (`const`, `let`, fonctions fléchées) est essentiel.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : `var`, types dynamiques, `null`, concaténation `+`, `new Array(3)`, objet `Date` (`Exercice1.html`).
> - **Portfolio (`site_portfolio/script.js`)** : déclarations modernes avec `const`, tableaux littéraux (`const messages = [...]`), tirage aléatoire `Math.floor(Math.random() * messages.length)`.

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

## 📚 Variables, types et littéraux (ES6+)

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

> [!tip] Bonne pratique — `Number.isNaN()` plutôt que `isNaN()`
> L'ancien `isNaN("bonjour")` convertit d'abord en nombre et renvoie `true`, mais `isNaN("")` renvoie `false` (car `""` devient `0`) ! Utilise `const val = Number(saisie); if (Number.isNaN(val)) { ... }` pour une validation numérique fiable.

---

> [!nav] Continuer la lecture
> [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[02 - JS - Conditions|Conditions →]]
