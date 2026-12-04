---
langage: JavaScript
categorie: Interface Utilisateur
niveau: Intermédiaire
tags:
  - javascript
  - timers
  - setTimeout
  - setInterval
  - localStorage
  - sessionStorage
projets_bts:
  - site_portfolio
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[07 - JS - UI et Modales|← UI et Modales]] [[09 - JS - ES6+|ES6+ →]]

# 08 - JS - Timers et Storage

> [!info] Pourquoi du comment
> JavaScript permet de différer ou répéter des actions dans le temps (`setTimeout`, `setInterval`) et de mémoriser des préférences utilisateur directement dans le navigateur (`localStorage`, `sessionStorage`).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **Portfolio (`site_portfolio/script.js`)** : suppression du splash screen avec `setTimeout(() => introOverlay.remove(), 1000)` synchronisé sur la transition CSS de 1 seconde.
> - **Diaporama (1SIO2 `P3_CODE4.html`)** : enchaînement d'images via `setTimeout("changeImage()", 1000)`.

> [!warning] Point de vigilance — 2 bugs de timers repérés dans tes scripts de 1re année
> 1. **`setTimeout("changeImage()", 1000)` dans `P3_CODE4.html`** :
>    Passer une **chaîne de caractères** à `setTimeout` déclenche un `eval()` caché (lent et bloqué par CSP). Passe **toujours une référence de fonction** : `setTimeout(changeImage, 1000)` (sans parenthèses !).
> 2. **`setTimeout()` sans argument dans `Exercice1.html`** :
>    Appeler `setTimeout()` sans callback ni délai ne fait rien et déclenche une erreur selon les moteurs.

---

## 📚 1. Timers : `setTimeout`, `clearTimeout`, `setInterval`, `clearInterval`

- **`setTimeout(fn, ms)`** : exécute `fn` **une seule fois** après `ms` millisecondes. Retourne un identifiant que tu peux annuler avec `clearTimeout(id)`.
- **`setInterval(fn, ms)`** : exécute `fn` **en boucle** toutes les `ms` millisecondes (idéal pour un **chronomètre de quiz dans eduQuiz** !). Toujours penser à l'arrêter avec `clearInterval(id)` !

```javascript
// Exemple concret pour eduQuiz : compte à rebours de 60 secondes
let secondesRestantes = 60;
const affichageChrono = document.querySelector("#chrono");

const timerId = setInterval(() => {
    secondesRestantes--;
    affichageChrono.textContent = `${secondesRestantes}s`;

    if (secondesRestantes <= 0) {
        clearInterval(timerId); // Indispensable pour ne pas tomber dans le négatif !
        affichageChrono.textContent = "Temps écoulé !";
        document.querySelector("#quiz-form")?.submit();
    }
}, 1000);
```

---

## 📚 2. Stockage côté navigateur : `localStorage` et `sessionStorage`

Ces deux API stockent des paires **clé / chaîne de caractères** directement dans le navigateur (jusqu'à ~5 Mo), sans les envoyer à chaque requête HTTP (contrairement aux cookies) :

- **`localStorage`** : persiste même après fermeture du navigateur (ex : thème clair/sombre, brouillon de formulaire).
- **`sessionStorage`** : effacé automatiquement à la fermeture de l'onglet (ex : ne pas réafficher le splash screen si l'utilisateur revient sur la page dans le même onglet !).

```javascript
// Ne jouer le splash screen qu'une seule fois par session d'onglet !
if (sessionStorage.getItem("introVue") === "true") {
    introOverlay?.remove();
    siteContent?.classList.add("reveal");
} else {
    enterBtn?.addEventListener("click", () => {
        sessionStorage.setItem("introVue", "true");
        // ... animation de sortie
    });
}

// Stocker un objet ou un tableau (toujours via JSON)
const prefs = { theme: "dark", sidebarOuverte: false };
localStorage.setItem("preferences", JSON.stringify(prefs));

const prefsLues = JSON.parse(localStorage.getItem("preferences") ?? "{}");
```

> [!tip] Bonne pratique — Sécurité du `localStorage`
> Tout script JS exécuté dans la page peut lire `localStorage`. N'y stocke **jamais** de mot de passe, ni de jeton d'authentification critique si tu peux utiliser un cookie `HttpOnly` côté PHP (voir [[00 - Index PHP|Index PHP]]).

---

> [!nav] Continuer la lecture
> [[07 - JS - UI et Modales|← UI et Modales]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[09 - JS - ES6+|ES6+ →]]
