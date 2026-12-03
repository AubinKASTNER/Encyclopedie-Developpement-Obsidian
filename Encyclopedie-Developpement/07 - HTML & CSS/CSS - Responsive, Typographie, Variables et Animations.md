---
langage: HTML & CSS
categorie: Responsive & Design Moderne
niveau: Intermédiaire
tags:
  - css
  - responsive
  - mobile-first
  - media-queries
  - variables-css
  - animations
  - typographie
projets_bts:
  - site_portfolio
  - TP JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[CSS - Sélecteurs, Box Model, Flexbox et Grid|← Flexbox & Grid]]

# CSS - Responsive, Typographie, Variables et Animations

> [!info] Pourquoi du comment
> Aujourd'hui, plus de la moitié du trafic Web se fait sur smartphone. Un site moderne doit s'adapter fluidement de 320 px à 2560 px (**Responsive Design**), charger ses polices proprement sans bloquer l'affichage (**Typographie**), centraliser sa charte graphique via des **variables CSS** (`--primary`) et offrir des retours visuels subtils grâce aux **transitions** et **`@keyframes`**.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`style.css`, `style2.css`, `login.css`, `index.html`), tu maîtrises déjà des techniques visuelles modernes très appréciées :
> - **Typographie** : `@font-face` avec `font-display: swap` (évite le texte invisible pendant le téléchargement de la police) + Google Fonts avec `<link rel="preconnect">`.
> - **Variables CSS** : thème centralisé dans `:root` (`--sidebar-width`, couleurs...) et variables locales réutilisées jusque dans JavaScript (`var(--sidebar-width)`).
> - **Effet Glassmorphism** : fond semi-transparent `rgba(...)` combiné à `backdrop-filter: blur(...)`.
> - **Animations & Micro-interactions** : `transform` (`translateX`, `translateY`, `scale`), `transition` avec courbes `cubic-bezier(...)`, animations `@keyframes` (`zoomIn`, `gradient-slide`), et défilement doux `scroll-behavior: smooth`.

---

## ⚠️ Points de vigilance réels repérés dans tes projets

> [!warning] Point de vigilance — 3 problèmes critiques de Responsive & Accessibilité
> 1. **Media queries entièrement commentées ou cassées (`site_portfolio/style.css` & `style2.css`)** :
>    Un commentaire `/* ...` non fermé (ou englobant tout le bloc `@media`) désactive **toutes** tes règles responsive ! Vérifie toujours la coloration syntaxique dans VS Code et teste tes pages avec l'émulateur mobile des DevTools (`Ctrl+Shift+M`).
> 2. **Dimensions rigides dans `JPO/JPO.css`** :
>    Des valeurs fixes comme `min-width: 600px` ou `right: 600px` provoquent un **débordement horizontal** immédiat sur smartphone (375 px de large). Préfère `width: min(90%, 600px)` et Flexbox/Grid pour positionner tes blocs.
> 3. **`user-scalable=no` dans `site_portfolio/last version/login.php`** :
>    Ligne 31 : `<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">` **interdit aux personnes malvoyantes de zoomer** sur mobile (non-conforme RGAA/WCAG et pénalisé par Lighthouse).
>    - ✅ Remplace toujours par : `<meta name="viewport" content="width=device-width, initial-scale=1.0">`

---

## 📚 Compléments indispensables

### 1. L'approche Mobile-First et les `@media` queries propres

En **Mobile-First**, tu écris d'abord le CSS pour **petits écrans** (une colonne, simple, léger), puis tu enrichis la mise en page pour tablettes et ordinateurs avec **`min-width`** :

```css
/* 1. Base : Mobile (< 768px) — 1 seule colonne */
.container {
    width: min(92%, 1200px);
    margin-inline: auto;
    padding-block: 1.5rem;
}

.projets-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
}

/* 2. Tablette (>= 768px) */
@media (min-width: 768px) {
    .projets-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 1.5rem;
    }
}

/* 3. Desktop (>= 1024px) */
@media (min-width: 1024px) {
    .projets-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}
```

### 2. Unités modernes et fonctions fluides (`clamp`, `min`, `max`, `rem`, `dvh`)

| Unité / Fonction | Utilité concrète |
| :--- | :--- |
| **`rem`** | Relatif à la police racine (`1rem = 16px` par défaut). Respecte le zoom utilisateur — **toujours préférer `rem` à `px` pour les tailles de police** ! |
| **`dvh`** (*dynamic viewport height*) | Corrige le bug de `100vh` sur mobile (où la barre d'adresse coupe le bas de la page) : utilise `min-height: 100dvh;`. |
| **`clamp(min, idéal, max)`** | Rend la typographie fluide **sans aucune media query** ! |
| **`min(90%, 600px)`** | Prend 90 % de l'écran sur mobile, sans jamais dépasser 600 px sur grand écran. |

```css
:root {
    --bg: #0f172a;
    --surface: rgba(30, 41, 59, 0.75);
    --text: #f8fafc;
    --accent: #38bdf8;
    --radius: 0.75rem;
}

/* Titre fluide : jamais plus petit que 1.75rem, jamais plus grand que 3.25rem */
h1 {
    font-size: clamp(1.75rem, 4vw + 0.5rem, 3.25rem);
    line-height: 1.2;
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

### 3. Animations performantes et respect de `prefers-reduced-motion`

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

## 🔗 Liens connexes
- [[00 - Index HTML & CSS|Index HTML & CSS]]
- [[00 - Accueil]]
- [[CSS - Sélecteurs, Box Model, Flexbox et Grid]]
- [[HTML - Structure Sémantique et Accessibilité]]
- [[JS - Interactions UI, Modales et Timers]]

> [!nav] Continuer la lecture
> [[CSS - Sélecteurs, Box Model, Flexbox et Grid|← Flexbox & Grid]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]]
