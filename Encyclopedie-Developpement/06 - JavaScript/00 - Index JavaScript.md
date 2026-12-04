---
langage: JavaScript
categorie: Index
niveau: Fondamental
tags:
  - javascript
  - index
  - frontend
  - dom
  - web
  - bts-sio
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
  - AP-PHP (eduQuiz)
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# ⚡ Index JavaScript

> [!info] Pourquoi du comment
> **JavaScript (JS)** est le langage de programmation natif des navigateurs Web. Là où [[00 - Index HTML & CSS|Index HTML & CSS]] définit la structure et la mise en forme, JavaScript apporte le **comportement interactif** : valider un formulaire sans recharger la page, ouvrir une modale, animer un menu, ou dialoguer avec ton serveur PHP en arrière-plan grâce à `fetch()`.

---

## 🗺️ Carte des fiches JavaScript

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 01 | [[01 - JS - Bases]] | Fondamental | `const` / `let` vs `var`, égalité stricte `===`, template literals, objets littéraux, `Number.isNaN()` |
| 02 | [[02 - JS - Conditions]] | Fondamental | `if / else if / else`, opérateur ternaire `? :`, `switch` |
| 03 | [[03 - JS - Boucles]] | Fondamental | `for`, `for...of`, `.forEach()`, `while`, `do...while` |
| 04 | [[04 - JS - Fonctions]] | Fondamental | Fonctions classiques, valeurs par défaut, fonctions fléchées `=>`, paramètres rest `...args` |
| 05 | [[05 - JS - DOM]] | Fondamental | Sélecteurs (`querySelector`), `dataset`, `textContent` vs `innerHTML` (XSS), `createElement`/`append` |
| 06 | [[06 - JS - Événements]] | Fondamental | `addEventListener` vs `onclick` inline, délégation `.closest()`, validation `submit`, touche `Escape` |
| 07 | [[07 - JS - UI et Modales]] | Intermédiaire | Splash screen, sidebar coulissante, lightbox/modale accessible (ARIA + clavier), `visibilitychange` |
| 08 | [[08 - JS - Timers et Storage]] | Intermédiaire | `setTimeout` / `setInterval` (`clearInterval`), `localStorage` et `sessionStorage` |
| 09 | [[09 - JS - ES6+]] | Avancé | `map` / `filter` / `find` / `reduce`, déstructuration, spread `...`, `?.` / `??`, JSON, modules ES & classes |
| 10 | [[10 - JS - Async et Fetch]] | Avancé | `Promise`, `async`/`await`, appels API `fetch()` GET/POST vers PHP, vérification `response.ok` |

---

## 📂 Cartographie de tes projets BTS en JavaScript

> [!example] Dans tes projets BTS
> On observe une très belle évolution dans ta façon d'écrire du JavaScript entre la 1re année et ton portfolio :
> - **Cours 1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : apprentissage des bases en style historique ES3 (`var`, `document.write`, `prompt`, `isNaN`, `new Array`, `Date`, double boucle `for` dans `P2_CODE1`, gestionnaires inline `onclick`/`onMouseOver`, convertisseur dollars/euros `P3_Convertisseur_dollars_euros.html`, diaporama `P3_CODE4.html`).
> - **Site Portfolio (`site_portfolio/script.js`)** : passage réussi au **JavaScript moderne ES6+** ! `const`, fonctions fléchées `() => {}`, `.forEach()`, `addEventListener`, `querySelectorAll`, `classList`, `data-*`, gestion de splash overlay, sidebar, lightbox de certifications et titre d'onglet dynamique.
> - **Prochaine étape (`AP-PHP/public/assets/js/main.js`)** : le fichier est actuellement vide — l'occasion idéale d'y appliquer `fetch()` et le JS asynchrone moderne pour dynamiser **eduQuiz** !

---

## 🎯 Feuille de route recommandée

1. Clarifier définitivement les différences entre le JS ancien de 1SIO2 et le JS moderne ES6+ avec [[01 - JS - Bases]], [[02 - JS - Conditions]], [[03 - JS - Boucles]] et [[04 - JS - Fonctions]].
2. Maîtriser le DOM propre et sécurisé (sans `document.write` ni failles XSS) dans [[05 - JS - DOM]] et [[06 - JS - Événements]].
3. Réviser et fiabiliser tes composants d'interface (modale, sidebar, timers, stockage) avec [[07 - JS - UI et Modales]] et [[08 - JS - Timers et Storage]].
4. Franchir le cap indispensable du BTS SIO SLAM : ES6+ et les appels asynchrones vers un backend PHP via [[09 - JS - ES6+]] et [[10 - JS - Async et Fetch]].
