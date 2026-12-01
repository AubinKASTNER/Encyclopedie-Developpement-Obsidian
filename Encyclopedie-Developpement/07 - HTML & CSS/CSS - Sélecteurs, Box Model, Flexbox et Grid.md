---
langage: HTML & CSS
categorie: Mise en page CSS
niveau: Intermédiaire
tags:
  - css
  - selecteurs
  - box-model
  - flexbox
  - css-grid
  - specificite
projets_bts:
  - site_portfolio
  - TP JPO
  - TP2_IHM
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[HTML - Formulaires et Contrôles IHM|← Formulaires IHM]] [[CSS - Responsive, Typographie, Variables et Animations|Responsive & Animations →]]

# CSS - Sélecteurs, Box Model, Flexbox et Grid

> [!info] Pourquoi du comment
> Comprendre CSS repose sur 3 piliers : **cibler** précisément un élément (sélecteurs & spécificité), **dimensionner** sa boîte (le *Box Model* avec `border-box`), et **organiser** plusieurs boîtes dans l'espace grâce à **Flexbox** (1 dimension : une ligne ou une colonne) et **CSS Grid** (2 dimensions : lignes ET colonnes simultanément).

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`style.css`, `style2.css`, `login.css`) et **`TP2_IHM`**, tu appliques déjà de très bons réflexes :
> - **Reset moderne** : `* { margin: 0; padding: 0; box-sizing: border-box; }`.
> - **Sélecteurs riches** : attributs (`input[type="text"]`), combinés, pseudo-classes (`:root`, `:hover`, `:focus`, `:active`, `:nth-child()`), pseudo-éléments (`::before`, `::after`, `::placeholder`).
> - **Flexbox bien maîtrisé** : `display: flex`, `display: inline-flex`, `flex-direction`, `flex-wrap`, `justify-content`, `align-items`, `gap`, `flex: 1`.

---

## ⚠️ Erreurs CSS réelles repérées dans tes fichiers (et corrections)

> [!warning] Point de vigilance — 7 erreurs concrètes repérées dans tes feuilles de style
> 1. **`background-color: linear-gradient(...)` et `color: linear-gradient(...)` sont invalides** :
>    Un dégradé en CSS est une **image**, pas une couleur !
>    - Pour un fond dégradé : `background: linear-gradient(135deg, #2563eb, #9333ea);`
>    - Pour un **texte dégradé** :
>      ```css
>      .titre-degrade {
>          background: linear-gradient(90deg, #38bdf8, #818cf8);
>          -webkit-background-clip: text;
>          background-clip: text;
>          color: transparent;
>      }
>      ```
> 2. **`justify-content` / `align-items` sans `display: flex` (ou `grid`)** : ces propriétés n'ont **aucun effet** sur un bloc standard (`display: block`).
> 3. **`align-items: top`** : la valeur `top` n'existe pas en Flexbox ! Utilise **`align-items: flex-start`** (ou `start`).
> 4. **`max-width: auto`** : invalide ! Pour annuler une limite de largeur, utilise **`max-width: none`**.
> 5. **Variable CSS non définie (`var(--text-color)`)** : si `--text-color` n'est pas déclarée dans `:root`, la propriété est ignorée. Pense à la définir dans `:root` ou à fournir une valeur de secours : `color: var(--text-color, #f8fafc);`.
> 6. **`login.css` tronqué à `.erro`** : la règle incomplète en fin de fichier (`.erro`) empêche le style du message d'erreur `.error` de s'appliquer correctement.
> 7. **Espace décisif : `h2 .title` vs `h2.title`** :
>    - `h2.title` (sans espace) cible un `<h2>` qui possède la classe `title` (`<h2 class="title">`).
>    - `h2 .title` (avec espace) cible un élément `.title` situé **à l'intérieur** d'un `<h2>` !

---

## 📚 Compléments indispensables

### 1. Le Box Model et pourquoi `box-sizing: border-box` sauve la vie

Par défaut (`content-box`), si un élément fait `width: 300px` + `padding: 20px` + `border: 2px`, sa largeur réelle est de `344px` (et il déborde !). Avec **`box-sizing: border-box`**, `padding` et `border` sont **inclus dans les `300px`**.

### 2. La spécificité CSS (pourquoi ma règle ne s'applique pas ?)

Quand deux règles ciblent le même élément, la plus spécifique gagne (évite `!important` au maximum) :

| Sélecteur | Poids `(id, classe, balise)` | Exemple |
| :--- | :---: | :--- |
| Balise / pseudo-élément | `(0, 0, 1)` | `p`, `h2`, `::before` |
| Classe / attribut / pseudo-classe | `(0, 1, 0)` | `.card`, `:hover`, `[type="email"]` |
| Identifiant `#id` | `(1, 0, 0)` | `#sidebar` |
| Style inline `style="..."` | Prioritaire sur tout le CSS externe | À réserver aux ajustements JS dynamiques |

> [!tip] Bonne pratique — `:focus-visible` pour l'accessibilité clavier
> Ne supprime jamais `outline: none` sur `:focus` sans alternative ! Utilise **`:focus-visible`** : le contour n'apparaît que pour les utilisateurs au clavier (`Tab`), pas lors d'un simple clic souris :
> ```css
> button:focus-visible, a:focus-visible, input:focus-visible {
>     outline: 3px solid #38bdf8;
>     outline-offset: 2px;
> }
> ```

### 3. Flexbox (1D) vs CSS Grid (2D)

- Utilise **Flexbox** pour aligner des éléments sur **un seul axe** : une barre de navigation, un groupe de boutons, centrer un élément (`display: flex; justify-content: center; align-items: center;`).
- Utilise **CSS Grid** (absent de tes projets actuels, mais redoutable !) pour une **grille de cartes** (projets, certifications, liste de quiz) ou une mise en page globale !

#### Exemple 1 : Grille de cartes 100 % responsive SANS media query !

```css
/* S'adapte automatiquement : 1, 2, 3 ou 4 colonnes selon l'espace disponible */
.grille-projets {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 1.5rem;
}
```

#### Exemple 2 : Mise en page complète avec `grid-template-areas`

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

## 🔗 Liens connexes
- [[00 - Index HTML & CSS|Index HTML & CSS]]
- [[00 - Accueil]]
- [[CSS - Responsive, Typographie, Variables et Animations]]
- [[HTML - Structure Sémantique et Accessibilité]]
- [[HTML - Formulaires et Contrôles IHM]]

> [!nav] Continuer la lecture
> [[HTML - Formulaires et Contrôles IHM|← Formulaires IHM]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[CSS - Responsive, Typographie, Variables et Animations|Responsive & Animations →]]
