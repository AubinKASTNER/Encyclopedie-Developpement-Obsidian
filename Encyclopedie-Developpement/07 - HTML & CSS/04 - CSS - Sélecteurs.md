---
langage: HTML & CSS
categorie: Mise en page CSS
niveau: Intermédiaire
tags:
  - css
  - selecteurs
  - specificite
  - pseudo-classes
  - focus-visible
projets_bts:
  - site_portfolio
  - TP JPO
  - TP2_IHM
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[03 - HTML - Formulaires|← Formulaires]] [[05 - CSS - Box Model|Box Model →]]

# 04 - CSS - Sélecteurs

> [!info] Pourquoi du comment
> Le premier pilier de CSS consiste à **cibler** précisément les bons éléments HTML grâce aux sélecteurs (balises, classes, attributs, pseudo-classes, pseudo-éléments) et à comprendre la **spécificité** qui décide quelle règle l'emporte en cas de conflit.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`style.css`, `style2.css`, `login.css`) et **`TP2_IHM`**, tu utilises déjà des sélecteurs riches : attributs (`input[type="text"]`), combinés, pseudo-classes (`:root`, `:hover`, `:focus`, `:active`, `:nth-child()`), pseudo-éléments (`::before`, `::after`, `::placeholder`).

---

## ⚠️ Erreurs de sélecteurs et propriétés repérées dans tes fichiers

> [!warning] Point de vigilance — Erreurs concrètes à corriger
> 1. **Espace décisif : `h2 .title` vs `h2.title`** :
>    - `h2.title` (sans espace) cible un `<h2>` qui possède la classe `title` (`<h2 class="title">`).
>    - `h2 .title` (avec espace) cible un élément `.title` situé **à l'intérieur** d'un `<h2>` !
> 2. **`login.css` tronqué à `.erro`** : la règle incomplète en fin de fichier (`.erro`) empêche le style du message d'erreur `.error` de s'appliquer correctement.
> 3. **`background-color: linear-gradient(...)` et `color: linear-gradient(...)` sont invalides** :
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

---

## 📚 La spécificité CSS (pourquoi ma règle ne s'applique pas ?)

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

---

> [!nav] Continuer la lecture
> [[03 - HTML - Formulaires|← Formulaires]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[05 - CSS - Box Model|Box Model →]]
