---
langage: HTML & CSS
categorie: Responsive & Design Moderne
niveau: Intermédiaire
tags:
  - css
  - variables-css
  - animations
  - typographie
  - glassmorphism
  - keyframes
projets_bts:
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[07 - CSS - Responsive|← Responsive]]

# 08 - CSS - Variables et Animations

> [!info] Pourquoi du comment
> Charger ses polices proprement sans bloquer l'affichage (**Typographie**), centraliser sa charte graphique via des **variables CSS** (`--primary`) et offrir des retours visuels subtils grâce aux **transitions** et **`@keyframes`** donnent à ton interface un rendu moderne et maintenable.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`style.css`, `style2.css`, `login.css`, `index.html`), tu maîtrises déjà des techniques visuelles modernes très appréciées :
> - **Typographie** : `@font-face` avec `font-display: swap` (évite le texte invisible pendant le téléchargement de la police) + Google Fonts avec `<link rel="preconnect">`.
> - **Variables CSS** : thème centralisé dans `:root` (`--sidebar-width`, couleurs...) et variables locales réutilisées jusque dans JavaScript (`var(--sidebar-width)`).
> - **Effet Glassmorphism** : fond semi-transparent `rgba(...)` combiné à `backdrop-filter: blur(...)`.
> - **Animations & Micro-interactions** : `transform` (`translateX`, `translateY`, `scale`), `transition` avec courbes `cubic-bezier(...)`, animations `@keyframes` (`zoomIn`, `gradient-slide`), et défilement doux `scroll-behavior: smooth`.

---

## 📚 1. Variables CSS (`:root`) et Glassmorphism

```css
:root {
    --bg: #0f172a;
    --surface: rgba(30, 41, 59, 0.75);
    --text: #f8fafc;
    --accent: #38bdf8;
    --radius: 0.75rem;
}

/* Carte glassmorphism réutilisable */
.glass-card {
    background: var(--surface);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: var(--radius);
    transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease;
}

.glass-card:hover {
    transform: translateY(-4px);
}
```

---

## 📚 2. Animations performantes et respect de `prefers-reduced-motion`

> [!tip] Bonne pratique — Fluidité 60 FPS & confort visuel
> 1. Anime en priorité **`transform`** et **`opacity`** (accélérés par le GPU) plutôt que `top`, `left`, `width` ou `margin` (qui forcent le navigateur à recalculer toute la mise en page à chaque image).
> 2. Respecte les utilisateurs sensibles au mal des transports qui ont désactivé les animations dans leur OS :
> ```css
> @keyframes fadeSlideUp {
>     from { opacity: 0; transform: translateY(16px); }
>     to   { opacity: 1; transform: translateY(0); }
> }
>
> .reveal {
>     animation: fadeSlideUp 0.6s ease-out both;
> }
>
> @media (prefers-reduced-motion: reduce) {
>     *, *::before, *::after {
>         animation-duration: 0.01ms !important;
>         transition-duration: 0.01ms !important;
>         scroll-behavior: auto !important;
>     }
> }
> ```

---

> [!nav] Continuer la lecture
> [[07 - CSS - Responsive|← Responsive]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]]
