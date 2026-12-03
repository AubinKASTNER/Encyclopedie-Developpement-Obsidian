---
langage: JavaScript
categorie: Interface Utilisateur
niveau: Intermédiaire
tags:
  - javascript
  - ui
  - modale
  - timers
  - setTimeout
  - localStorage
projets_bts:
  - site_portfolio
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[JS - Manipulation du DOM et Événements|← DOM & Événements]] [[JS - JavaScript Moderne, Asynchrone et Fetch|ES6+, Async & Fetch →]]

# JS - Interactions UI, Modales et Timers

> [!info] Pourquoi du comment
> JavaScript et CSS forment un duo redoutable pour créer des interfaces fluides : **CSS gère les transitions visuelles** (opacité, glissement, flou) pendant que **JavaScript orchestre les états** en ajoutant/retirant des classes (`classList`), en gérant des délais (`setTimeout`, `setInterval`) ou en mémorisant les préférences utilisateur (`localStorage`).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Ton fichier **`site_portfolio/script.js`** regroupe de vrais patterns UI professionnels :
> 1. **Gestion du scroll initial** : `history.scrollRestoration = "manual"` + `window.scrollTo(0, 0)` au `load`.
> 2. **Splash screen animé** : ajout des classes `reveal` et `hidden` au clic sur `#enterBtn`, puis suppression du DOM avec `setTimeout(() => introOverlay.remove(), 1000)` synchronisé sur la transition CSS de 1 seconde.
> 3. **Sidebar coulissante** : ajout/retrait de `open-sidebar`, bascule des boutons ouvrir/fermer et décalage du conteneur avec la variable CSS `var(--sidebar-width)`.
> 4. **Lightbox / Modale de certifications** : ouverture dynamique selon `data-img`, blocage du scroll arrière (`document.body.style.overflow = "hidden"`), fermeture au clic sur la croix ou sur le fond sombre (`event.target == modal`), et blocage du clic droit sur l'image (`contextmenu` + `e.preventDefault()`).
> 5. **Titre d'onglet dynamique** : écoute de `visibilitychange` + `document.hidden` pour afficher un message amusant quand le visiteur change d'onglet, puis restauration de `originalTitle`.
> 6. **Diaporama (1SIO2 `P3_CODE4.html`)** : enchaînement d'images via `setTimeout("changeImage()", 1000)`.

Extrait de ton splash screen dans `site_portfolio/script.js` :

```javascript
enterBtn.addEventListener('click', function () {
    siteContent.classList.add('reveal');
    introOverlay.classList.add('hidden');
    setTimeout(function () {
        introOverlay.remove();
    }, 1000);
});
```

---

## ⚠️ Points de vigilance repérés dans tes projets

> [!warning] Point de vigilance — 3 bugs subtils repérés dans tes scripts
> 1. **`containerWidth` non vérifié dans `site_portfolio/script.js`** :
>    Ligne 36, tu vérifies `if (sidebar && openBtn && closeBtn)`, mais tu oublies `containerWidth` ! Si un jour `#container` n'existe pas sur une autre page (ex: `mentions_legales.html`), `containerWidth.style.marginLeft = ...` lève une **`TypeError: Cannot read properties of null`**.
>    *Correction* : `if (containerWidth) containerWidth.style.marginLeft = 'var(--sidebar-width)';`
> 2. **`setTimeout("changeImage()", 1000)` dans `P3_CODE4.html`** :
>    Passer une **chaîne de caractères** à `setTimeout` déclenche un `eval()` caché (lent et bloqué par CSP). Passe **toujours une référence de fonction** : `setTimeout(changeImage, 1000)` (sans parenthèses !).
> 3. **`setTimeout()` sans argument dans `Exercice1.html`** :
>    Appeler `setTimeout()` sans callback ni délai ne fait rien et déclenche une erreur selon les moteurs.

---

## 📚 Compléments indispensables

### 1. Timers : `setTimeout`, `clearTimeout`, `setInterval`, `clearInterval`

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

### 2. Rendre ta modale 100 % accessible (Clavier `Escape` + ARIA)

Dans ton portfolio, la modale se ferme à la souris, mais pas encore au clavier. Voici une version propre avec une fonction dédiée et `aria-hidden` :

```javascript
function ouvrirModale(imgSrc) {
    modalImg.src = imgSrc;
    modal.classList.add("is-open");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    closeModal.focus(); // Place le focus clavier dans la modale
}

function fermerModale() {
    modal.classList.remove("is-open");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
}

// Fermer sur clic backdrop (avec === strict !)
modal.addEventListener("click", (event) => {
    if (event.target === modal) {
        fermerModale();
    }
});

// Fermer sur touche Échap
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && modal.classList.contains("is-open")) {
        fermerModale();
    }
});
```

### 3. Stockage côté navigateur : `localStorage` et `sessionStorage`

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
> Tout script JS exécuté dans la page peut lire `localStorage`. N'y stocke **jamais** de mot de passe, ni de jeton d'authentification critique si tu peux utiliser un cookie `HttpOnly` côté PHP (voir [[PHP - Sessions, Cookies et Authentification]]).

---

## 🔗 Liens connexes
- [[00 - Index JavaScript|Index JavaScript]]
- [[00 - Accueil]]
- [[JS - Manipulation du DOM et Événements]]
- [[CSS - Responsive, Typographie, Variables et Animations]]
- [[HTML - Structure Sémantique et Accessibilité]]

> [!nav] Continuer la lecture
> [[JS - Manipulation du DOM et Événements|← DOM & Événements]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[JS - JavaScript Moderne, Asynchrone et Fetch|ES6+, Async & Fetch →]]
