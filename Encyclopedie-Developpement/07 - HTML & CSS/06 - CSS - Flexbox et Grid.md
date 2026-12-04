---
langage: HTML & CSS
categorie: Mise en page CSS
niveau: Intermédiaire
tags:
  - css
  - flexbox
  - css-grid
  - layout
projets_bts:
  - site_portfolio
  - TP JPO
  - TP2_IHM
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[05 - CSS - Box Model|← Box Model]] [[07 - CSS - Responsive|Responsive →]]

# 06 - CSS - Flexbox et Grid

> [!info] Pourquoi du comment
> Pour organiser plusieurs boîtes dans l'espace, CSS offre deux systèmes complémentaires :
> - **Flexbox (1 dimension)** : aligner des éléments sur **un seul axe** (une ligne ou une colonne), par ex. une barre de navigation, un groupe de boutons ou centrer un élément (`display: flex; justify-content: center; align-items: center;`).
> - **CSS Grid (2 dimensions)** : gérer lignes **ET** colonnes simultanément, idéal pour une **grille de cartes** (projets, certifications, liste de quiz) ou une mise en page globale !

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`style.css`, `style2.css`, `login.css`) et **`TP2_IHM`**, tu maîtrises déjà bien **Flexbox** : `display: flex`, `display: inline-flex`, `flex-direction`, `flex-wrap`, `justify-content`, `align-items`, `gap`, `flex: 1`.
> En revanche, **CSS Grid** est encore absent de tes projets actuels — cette fiche te donne les deux patterns Grid les plus utiles !

---

## ⚠️ Erreurs Flexbox repérées dans tes fichiers

> [!warning] Point de vigilance — 2 erreurs Flexbox fréquentes
> 1. **`justify-content` / `align-items` sans `display: flex` (ou `grid`)** : ces propriétés n'ont **aucun effet** sur un bloc standard (`display: block`).
> 2. **`align-items: top`** : la valeur `top` n'existe pas en Flexbox ! Utilise **`align-items: flex-start`** (ou `start`).

---

## 📚 Maîtriser CSS Grid (2D)

### Exemple 1 : Grille de cartes 100 % responsive SANS media query !

```css
/* S'adapte automatiquement : 1, 2, 3 ou 4 colonnes selon l'espace disponible */
.grille-projets {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 1.5rem;
}
```

### Exemple 2 : Mise en page complète avec `grid-template-areas`

```css
.layout-dashboard {
    display: grid;
    grid-template-columns: 260px 1fr;
    grid-template-rows: auto 1fr auto;
    grid-template-areas:
        "sidebar header"
        "sidebar main"
        "sidebar footer";
    min-height: 100dvh;
}

.layout-dashboard header  { grid-area: header; }
.layout-dashboard aside   { grid-area: sidebar; }
.layout-dashboard main    { grid-area: main; }
.layout-dashboard footer  { grid-area: footer; }
```

---

> [!nav] Continuer la lecture
> [[05 - CSS - Box Model|← Box Model]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[07 - CSS - Responsive|Responsive →]]
