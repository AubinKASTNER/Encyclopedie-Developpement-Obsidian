---
langage: JavaScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - javascript
  - fonctions
  - arrow-functions
  - es6
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[03 - JS - Boucles|← Boucles]] [[05 - JS - DOM|DOM →]]

# 04 - JS - Fonctions

> [!info] Pourquoi du comment
> En JavaScript, les fonctions sont des valeurs à part entière (on peut les stocker dans une variable ou les passer en callback à un événement). Depuis ES6, les **fonctions fléchées** (`=>`), les **valeurs par défaut** et les **paramètres rest** (`...args`) rendent leur écriture beaucoup plus concise et fiable.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : fonctions nommées dans un fichier externe (`mesFonctions.js`, `P1_CODE4..7`) et pseudo-tableau `arguments`.
> - **Portfolio (`site_portfolio/script.js`)** : fonctions fléchées `() => {}` dans les callbacks d'événements et `.forEach(btn => { ... })`.

---

## 📚 Fonctions : nommées, fléchées, valeurs par défaut et paramètres rest `...args`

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

> [!tip] Bonne pratique — `...args` remplace `arguments`
> Le pseudo-tableau historique `arguments` n'est pas un vrai tableau (impossible d'utiliser `.map()` ou `.reduce()` dessus) et n'existe pas dans les fonctions fléchées. Utilise toujours les paramètres rest (`...nombres`) pour accepter un nombre variable d'arguments.

---

> [!nav] Continuer la lecture
> [[03 - JS - Boucles|← Boucles]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[05 - JS - DOM|DOM →]]
