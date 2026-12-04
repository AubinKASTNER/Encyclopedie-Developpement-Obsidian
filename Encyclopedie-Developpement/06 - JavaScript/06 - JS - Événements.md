---
langage: JavaScript
categorie: DOM & Événements
niveau: Fondamental
tags:
  - javascript
  - evenements
  - addEventListener
  - formulaires
  - delegation
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[05 - JS - DOM|← DOM]] [[07 - JS - UI et Modales|UI et Modales →]]

# 06 - JS - Événements

> [!info] Pourquoi du comment
> JavaScript permet de **réagir aux actions de l'utilisateur** (clics, clavier, soumission de formulaire, changement d'onglet) via des **événements** attachés aux éléments du DOM grâce à `addEventListener()`.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **Approche historique (1SIO2 `JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** :
>   - Gestionnaires d'événements écrits en dur dans le HTML (`onclick="..."`, `onMouseOver="..."`, `onChange="..."`).
>   - Convertisseur `P3_Convertisseur_dollars_euros.html` (`isNaN()`, `.focus()`).
> - **Approche moderne (`site_portfolio/script.js`)** :
>   - Écouteurs propres via `addEventListener` sur `load`, `click`, `contextmenu` (avec `e.preventDefault()`), `visibilitychange` et `pageshow` (avec `contactForm.reset()`).

Extrait de ton `site_portfolio/script.js` :

```javascript
const certButtons = document.querySelectorAll(".certification-link-btn");
certButtons.forEach(btn => {
    btn.addEventListener("click", function () {
        modal.style.display = "flex";
        modalImg.src = this.getAttribute("data-img"); // ou btn.dataset.img !
        document.body.style.overflow = "hidden";
    });
});
```

---

## ⚠️ Pourquoi abandonner les `onclick` inline ?

> [!warning] Point de vigilance — Pratique obsolète de 1re année
> **Attributs inline (`onclick="maFonction()"`)** : ils mélangent HTML et JavaScript, empêchent d'attacher plusieurs écouteurs au même élément et bloquent la politique de sécurité CSP (`Content-Security-Policy`). Utilise toujours `addEventListener()` dans un fichier `.js` séparé chargé avec `<script src="script.js" defer></script>`.

---

## 📚 Compléments indispensables sur les événements

### 1. Délégation d'événements (Event Delegation)

Si tu as 50 boutons dans une liste (ou des boutons ajoutés dynamiquement après un appel `fetch()`), n'attache pas 50 écouteurs : attache **un seul écouteur** sur le parent et vérifie la cible avec `.closest()` !

```javascript
const listeQuiz = document.querySelector("#liste-quiz");

listeQuiz.addEventListener("click", (event) => {
    const boutonSupprimer = event.target.closest(".btn-delete");
    if (!boutonSupprimer) return; // On a cliqué ailleurs

    const quizId = boutonSupprimer.dataset.id;
    console.log(`Suppression demandée pour le quiz #${quizId}`);
});
```

### 2. Validation de formulaire sur `submit` et touche `Escape`

```javascript
const form = document.querySelector("#login-form");
const emailInput = document.querySelector("#email");
const errorBox = document.querySelector("#error-msg");

form?.addEventListener("submit", (event) => {
    const email = emailInput.value.trim();

    if (!email.includes("@")) {
        event.preventDefault(); // Empêche l'envoi HTTP du formulaire
        errorBox.textContent = "Merci de saisir une adresse e-mail valide.";
        emailInput.focus();
    }
});

// Écouter une touche clavier globale (ex: fermer une modale avec Échap)
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        fermerModale();
    }
});
```

---

> [!nav] Continuer la lecture
> [[05 - JS - DOM|← DOM]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[07 - JS - UI et Modales|UI et Modales →]]
