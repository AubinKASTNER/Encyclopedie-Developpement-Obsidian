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
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[Index C♯|C#]] [[Index VB.NET|VB.NET]] [[Index C++|C++]] [[Index Python|Python]] [[Index PHP|PHP]] [[Index JavaScript|JavaScript]] [[Index HTML & CSS|HTML & CSS]] [[Index SQL|SQL]] [[Index Rust|Rust]] [[Index TypeScript|TypeScript]] [[Index Go|Go]] [[Index JSON|JSON]] [[Index YAML|YAML]] [[Index XML|XML]] [[Index Diagrammes|Diagrammes]] [[Index Linux|Linux]] [[Index Docker|Docker]] [[Index Apache|Apache]]

# ⚡ Index JavaScript

> [!info] Pourquoi du comment
> **JavaScript (JS)** est le langage de programmation natif des navigateurs Web. Là où [[Index HTML & CSS]] définit la structure et la mise en forme, JavaScript apporte le **comportement interactif** : valider un formulaire sans recharger la page, ouvrir une modale, animer un menu, ou dialoguer avec ton serveur PHP en arrière-plan grâce à `fetch()`.

---

## 🗺️ Carte des fiches JavaScript

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 1 | [[JS - Bases, Variables, Conditions, Boucles et Fonctions]] | Fondamental | `const` / `let` vs `var`, égalité stricte `===`, conditions, toutes les boucles, fonctions fléchées, template literals |
| 2 | [[JS - Manipulation du DOM et Événements]] | Fondamental | Sélecteurs (`querySelector`), `classList`, `addEventListener`, `createElement`, `textContent` vs `innerHTML`, validation de formulaires |
| 3 | [[JS - Interactions UI, Modales et Timers]] | Intermédiaire | Splash screen, sidebar coulissante, lightbox/modale accessible, `setTimeout` / `setInterval`, `visibilitychange`, `localStorage` |
| 4 | [[JS - JavaScript Moderne, Asynchrone et Fetch]] | Avancé | `map` / `filter` / `reduce`, déstructuration, JSON, `Promise`, `async`/`await`, appels API `fetch()` vers PHP, modules ES |

---

## 📂 Cartographie de tes projets BTS en JavaScript

> [!example] Dans tes projets BTS
> On observe une très belle évolution dans ta façon d'écrire du JavaScript entre la 1re année et ton portfolio :
> - **Cours 1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : apprentissage des bases en style historique ES3 (`var`, `document.write`, `prompt`, `isNaN`, `new Array`, `Date`, double boucle `for` dans `P2_CODE1`, gestionnaires inline `onclick`/`onMouseOver`, convertisseur dollars/euros `P3_Convertisseur_dollars_euros.html`, diaporama `P3_CODE4.html`).
> - **Site Portfolio (`site_portfolio/script.js`)** : passage réussi au **JavaScript moderne ES6+** ! `const`, fonctions fléchées `() => {}`, `.forEach()`, `addEventListener`, `querySelectorAll`, `classList`, `data-*`, gestion de splash overlay, sidebar, lightbox de certifications et titre d'onglet dynamique.
> - **Prochaine étape (`AP-PHP/public/assets/js/main.js`)** : le fichier est actuellement vide — l'occasion idéale d'y appliquer `fetch()` et le JS asynchrone moderne pour dynamiser **eduQuiz** !

---

## 🎯 Feuille de route recommandée

1. Clarifier définitivement les différences entre le JS ancien de 1SIO2 et le JS moderne ES6+ avec [[JS - Bases, Variables, Conditions, Boucles et Fonctions]].
2. Maîtriser le DOM propre et sécurisé (sans `document.write` ni failles XSS) dans [[JS - Manipulation du DOM et Événements]].
3. Réviser et fiabiliser tes composants d'interface (modale, sidebar, timers) avec [[JS - Interactions UI, Modales et Timers]].
4. Franchir le cap indispensable du BTS SIO SLAM : les appels asynchrones vers un backend PHP via [[JS - JavaScript Moderne, Asynchrone et Fetch]].

---

## 🔗 Liens connexes
- [[00 - Accueil]]
- [[00 - Index par Catégorie]]
- [[Index HTML & CSS]]
- [[Index PHP]]
