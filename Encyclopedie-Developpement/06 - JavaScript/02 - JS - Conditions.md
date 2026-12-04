---
langage: JavaScript
categorie: Fondamentaux
niveau: Fondamental
tags:
  - javascript
  - conditions
  - switch
  - ternaire
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[01 - JS - Bases|← Bases]] [[03 - JS - Boucles|Boucles →]]

# 02 - JS - Conditions

> [!info] Pourquoi du comment
> Les structures conditionnelles permettent d'exécuter différents blocs de code selon l'état des variables ou des interactions utilisateur. JavaScript propose `if / else if / else`, l'opérateur ternaire `? :` et le `switch` (qui compare toujours avec `===`).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **1re année (`JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : `if / else`, `prompt()`, validation numérique avec `isNaN()`.
> - **Portfolio (`site_portfolio/script.js`)** : opérateur ternaire (`contactSection ? contactSection.querySelector('form') : null`).

---

## 📚 Conditions : `if / else if / else`, ternaire et `switch`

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

> [!warning] Point de vigilance — `break` dans `switch` et égalité stricte
> N'oublie jamais le `break` à la fin de chaque `case` (sinon l'exécution « tombe » dans le cas suivant par *fall-through*). Par ailleurs, utilise toujours `===` et `!==` dans tes `if` plutôt que `==` / `!=`.

---

> [!nav] Continuer la lecture
> [[01 - JS - Bases|← Bases]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[03 - JS - Boucles|Boucles →]]
