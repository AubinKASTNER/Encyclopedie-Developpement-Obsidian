---
langage: HTML & CSS
categorie: Mise en page CSS
niveau: Intermédiaire
tags:
  - css
  - box-model
  - border-box
  - reset
projets_bts:
  - site_portfolio
  - TP JPO
  - TP2_IHM
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[04 - CSS - Sélecteurs|← Sélecteurs]] [[06 - CSS - Flexbox et Grid|Flexbox et Grid →]]

# 05 - CSS - Box Model

> [!info] Pourquoi du comment
> En CSS, chaque élément HTML est une **boîte** composée de son contenu (`content`), de sa marge interne (`padding`), de sa bordure (`border`) et de sa marge externe (`margin`). Maîtriser le **Box Model** évite les débordements inattendus et les calculs de largeur cassés.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio`** (`style.css`, `style2.css`, `login.css`) et **`TP2_IHM`**, tu appliques déjà le **reset moderne** indispensable :
> ```css
> * {
>     margin: 0;
>     padding: 0;
>     box-sizing: border-box;
> }
> ```

---

## 📚 Pourquoi `box-sizing: border-box` sauve la vie

Par défaut (`content-box`), si un élément fait `width: 300px` + `padding: 20px` + `border: 2px`, sa largeur réelle est de **`344px`** (et il déborde !).

Avec **`box-sizing: border-box`**, `padding` et `border` sont **inclus dans les `300px`** : la boîte fait exactement la largeur que tu demandes.

---

## ⚠️ Erreurs de dimensionnement repérées dans tes fichiers

> [!warning] Point de vigilance — Propriétés invalides ou non définies
> 1. **`max-width: auto`** : invalide ! Pour annuler une limite de largeur, utilise **`max-width: none`**.
> 2. **Variable CSS non définie (`var(--text-color)`)** : si `--text-color` n'est pas déclarée dans `:root`, la propriété est ignorée. Pense à la définir dans `:root` ou à fournir une valeur de secours : `color: var(--text-color, #f8fafc);`.

---

> [!nav] Continuer la lecture
> [[04 - CSS - Sélecteurs|← Sélecteurs]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[06 - CSS - Flexbox et Grid|Flexbox et Grid →]]
