---
langage: JavaScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - javascript
  - boucles
  - for
  - foreach
  - while
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[02 - JS - Conditions|← Conditions]] [[04 - JS - Fonctions|Fonctions →]]

# 03 - JS - Boucles

> [!info] Pourquoi du comment
> Les boucles servent à répéter un traitement ou à parcourir des collections (tableaux, listes d'éléments du DOM `NodeList`). JavaScript offre à la fois les boucles classiques (`for`, `while`, `do...while`) et des formes modernes plus lisibles (`for...of`, `.forEach()`).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : double boucle `for` imbriquée pour générer une table de multiplication (`P2_CODE1`).
> - **Portfolio (`site_portfolio/script.js`)** : méthode `.forEach(btn => { ... })` pour attacher des écouteurs à tous les boutons de certification.

---

## 📚 Toutes les boucles JavaScript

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

> [!tip] Bonne pratique — `for...of` vs `.forEach()`
> Préfère `for...of` quand tu dois interrompre la boucle en cours de route (`break` / `continue`) ou utiliser `await` à l'intérieur. `.forEach()` est idéal pour un traitement court sur chaque élément d'un tableau ou d'une `NodeList`.

---

> [!nav] Continuer la lecture
> [[02 - JS - Conditions|← Conditions]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[04 - JS - Fonctions|Fonctions →]]
