---
langage: JavaScript
categorie: Interface Utilisateur
niveau: Intermédiaire
tags:
  - javascript
  - ui
  - modale
  - sidebar
  - accessibilite
projets_bts:
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] · [[06 - JS - Événements|← Événements]] [[08 - JS - Timers et Storage|Timers et Storage →]]

# 07 - JS - UI et Modales

> [!info] Pourquoi du comment
> JavaScript et CSS forment un duo redoutable pour créer des interfaces fluides : **CSS gère les transitions visuelles** (opacité, glissement, flou) pendant que **JavaScript orchestre les états** en ajoutant/retirant des classes (`classList`) et en gérant l'accessibilité clavier.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Ton fichier **`site_portfolio/script.js`** regroupe de vrais patterns UI professionnels :
> 1. **Gestion du scroll initial** : `history.scrollRestoration = "manual"` + `window.scrollTo(0, 0)` au `load`.
> 2. **Splash screen animé** : ajout des classes `reveal` et `hidden` au clic sur `#enterBtn`, puis suppression du DOM avec `setTimeout(() => introOverlay.remove(), 1000)` synchronisé sur la transition CSS de 1 seconde.
> 3. **Sidebar coulissante** : ajout/retrait de `open-sidebar`, bascule des boutons ouvrir/fermer et décalage du conteneur avec la variable CSS `var(--sidebar-width)`.
> 4. **Lightbox / Modale de certifications** : ouverture dynamique selon `data-img`, blocage du scroll arrière (`document.body.style.overflow = "hidden"`), fermeture au clic sur la croix ou sur le fond sombre, et blocage du clic droit sur l'image (`contextmenu` + `e.preventDefault()`).
> 5. **Titre d'onglet dynamique** : écoute de `visibilitychange` + `document.hidden` pour afficher un message amusant quand le visiteur change d'onglet, puis restauration de `originalTitle`.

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

## ⚠️ Point de vigilance — Vérifier l'existence des éléments du DOM

> [!warning] Point de vigilance — Éviter les `TypeError` sur un sélecteur `null`
> Avant de modifier `.style` ou d'attacher un écouteur sur un élément récupéré avec `getElementById` / `querySelector`, vérifie toujours qu'il existe sur la page courante (`if (container) container.style.marginLeft = 'var(--sidebar-width)';`). Sinon, sur une autre page où cet élément est absent (ex: page mentions légales), l'accès à `.style` lève une **`TypeError: Cannot read properties of null`**.

---

## 📚 Rendre une modale 100 % accessible (Clavier `Escape` + ARIA)

Pour qu'une modale soit utilisable à la souris comme au clavier et par les lecteurs d'écran, ajoute la fermeture sur la touche `Escape` et gère l'attribut `aria-hidden` :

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

---

> [!nav] Continuer la lecture
> [[06 - JS - Événements|← Événements]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[08 - JS - Timers et Storage|Timers et Storage →]]
