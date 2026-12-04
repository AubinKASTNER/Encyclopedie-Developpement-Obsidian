---
langage: HTML & CSS
categorie: Responsive & Design Moderne
niveau: Intermédiaire
tags:
  - css
  - responsive
  - mobile-first
  - media-queries
  - clamp
projets_bts:
  - site_portfolio
  - TP JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[06 - CSS - Flexbox et Grid|← Flexbox et Grid]] [[08 - CSS - Variables et Animations|Variables et Animations →]]

# 07 - CSS - Responsive

> [!info] Pourquoi du comment
> Aujourd'hui, plus de la moitié du trafic Web se fait sur smartphone. Un site moderne doit s'adapter fluidement de 320 px à 2560 px (**Responsive Design**) grâce à l'approche **Mobile-First**, aux `@media` queries et aux unités/fonctions fluides (`rem`, `dvh`, `clamp()`, `min()`).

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

## 📚 1. L'approche Mobile-First et les `@media` queries propres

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

---

## 📚 2. Unités modernes et fonctions fluides (`clamp`, `min`, `max`, `rem`, `dvh`)

| Unité / Fonction | Utilité concrète |
| :--- | :--- |
| **`rem`** | Relatif à la police racine (`1rem = 16px` par défaut). Respecte le zoom utilisateur — **toujours préférer `rem` à `px` pour les tailles de police** ! |
| **`dvh`** (*dynamic viewport height*) | Corrige le bug de `100vh` sur mobile (où la barre d'adresse coupe le bas de la page) : utilise `min-height: 100dvh;`. |
| **`clamp(min, idéal, max)`** | Rend la typographie fluide **sans aucune media query** ! |
| **`min(90%, 600px)`** | Prend 90 % de l'écran sur mobile, sans jamais dépasser 600 px sur grand écran. |

```css
/* Titre fluide : jamais plus petit que 1.75rem, jamais plus grand que 3.25rem */
h1 {
    font-size: clamp(1.75rem, 4vw + 0.5rem, 3.25rem);
    line-height: 1.2;
}
```

---

> [!nav] Continuer la lecture
> [[06 - CSS - Flexbox et Grid|← Flexbox et Grid]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[08 - CSS - Variables et Animations|Variables et Animations →]]
