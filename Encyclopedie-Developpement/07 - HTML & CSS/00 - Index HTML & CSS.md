---
langage: HTML & CSS
categorie: Index
niveau: Fondamental
tags:
  - html
  - css
  - index
  - frontend
  - responsive
  - accessibilite
  - bts-sio
projets_bts:
  - site_portfolio
  - TP1-IHM
  - TP2_IHM
  - TP JPO
  - Pizza.html
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🎨 Index HTML & CSS

> [!info] Pourquoi du comment
> **HTML5** (*HyperText Markup Language*) et **CSS3** (*Cascading Style Sheets*) sont les deux fondations de toute interface Web :
> - **HTML** donne du **sens** et de la **structure** au contenu (titres, navigation, formulaires, accessibilité, SEO) — jamais de mise en forme visuelle.
> - **CSS** gère toute la **présentation visuelle** (disposition Flexbox/Grid, couleurs, typographie, responsive mobile/desktop, animations).

---

## 🗺️ Carte des fiches HTML & CSS

| # | Fiche | Niveau | Ce que tu vas maîtriser |
| :-: | :--- | :---: | :--- |
| 01 | [[01 - HTML - Sémantique]] | Fondamental | Squelette HTML5, balises sémantiques, hiérarchie de titres, erreurs W3C à corriger |
| 02 | [[02 - HTML - Accessibilité]] | Fondamental | RGAA/WCAG, sécurité des liens (`rel="noopener"`), tableaux accessibles (`scope`), attributs ARIA |
| 03 | [[03 - HTML - Formulaires]] | Fondamental | `<form>`, types `<input>` HTML5, `label`/`id`, radio vs checkbox (`name="checkbox[]"`), `<fieldset>` |
| 04 | [[04 - CSS - Sélecteurs]] | Intermédiaire | Sélecteurs, spécificité `(id, classe, balise)`, `:focus-visible`, dégradés et erreurs CSS |
| 05 | [[05 - CSS - Box Model]] | Intermédiaire | Reset moderne, `box-sizing: border-box` vs `content-box`, erreurs `max-width` et variables |
| 06 | [[06 - CSS - Flexbox et Grid]] | Intermédiaire | Flexbox (1D), **CSS Grid (2D)**, grilles `auto-fit`/`minmax` et `grid-template-areas` |
| 07 | [[07 - CSS - Responsive]] | Intermédiaire | **Mobile-First**, `@media` queries, `rem`, `dvh`, `clamp()`, `min()`, pièges viewport |
| 08 | [[08 - CSS - Variables et Animations]] | Intermédiaire | Variables `:root`, `@font-face`, glassmorphism, transitions, `@keyframes`, `prefers-reduced-motion` |

---

## 📂 Cartographie de tes projets BTS en HTML & CSS

> [!example] Dans tes projets BTS
> Tu as déjà construit plusieurs interfaces complètes et visuellement soignées :
> - **`site_portfolio`** (`/mnt/c/BTS/site_portfolio/`) : ton projet vitrine le plus abouti (`index.html`, `mentions_legales.html`, `login.php`, `style.css`, `style2.css`, `login.css`) avec structure sémantique, variables CSS, Flexbox, glassmorphism (`backdrop-filter: blur`), polices personnalisées (`@font-face` + Google Fonts) et animations `@keyframes`.
> - **`TP1-IHM` & `TP2_IHM_AUBIN_KASTNER`** (`/mnt/c/BTS/TP/****/TP1-IHM/`) : création de formulaires complets (`formulaire.html`, `case_a_cocher.html`) reliés à un script PHP (`script.php`).
> - **`JPO`** (`/mnt/c/BTS/TP/****/JPO/`) : page d'inscription aux Journées Portes Ouvertes (`JPO.html`, `JPO.css`) avec formulaire et mise en page CSS.
> - **`Pizza.html`** : ancien exercice de découverte contenant encore des balises obsolètes (`<frameset>`) — un excellent point de repère pour mesurer tout le chemin parcouru !

---

## 🎯 Feuille de route recommandée

1. Éliminer les petites erreurs de syntaxe HTML et maîtriser l'accessibilité avec [[01 - HTML - Sémantique]] et [[02 - HTML - Accessibilité]].
2. Fiabiliser tes formulaires HTML pour qu'ils dialoguent impeccablement avec PHP dans [[03 - HTML - Formulaires]].
3. Maîtriser sélecteurs, Box Model, Flexbox et **CSS Grid** dans [[04 - CSS - Sélecteurs]], [[05 - CSS - Box Model]] et [[06 - CSS - Flexbox et Grid]].
4. Réparer tes `@media` queries, adopter le **Mobile-First** et peaufiner tes animations avec [[07 - CSS - Responsive]] et [[08 - CSS - Variables et Animations]].
