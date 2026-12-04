---
langage: HTML & CSS
categorie: HTML Sémantique & Accessibilité
niveau: Fondamental
tags:
  - html5
  - accessibilite
  - aria
  - rgaa
  - wcag
projets_bts:
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[01 - HTML - Sémantique|← Sémantique]] [[03 - HTML - Formulaires|Formulaires →]]

# 02 - HTML - Accessibilité

> [!info] Pourquoi du comment
> L'accessibilité numérique (**RGAA / WCAG**) garantit que ton site reste utilisable au clavier, par un lecteur d'écran ou sur connexion lente. Quelques attributs HTML bien placés (`alt`, `scope`, `aria-*`, `rel="noopener noreferrer"`) font toute la différence.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio/index.html`** et **`mentions_legales.html`**, tu appliques déjà de très bonnes pratiques performance, accessibilité et sécurité :
> - `loading="lazy"` et `decoding="async"` sur les images.
> - Attributs `data-*` et `aria-label` sur les boutons icônes.
> - `target="_blank" rel="noopener noreferrer"` sur les liens externes (empêche l'onglet ouvert d'accéder à `window.opener`).

---

## 📚 Tableaux sémantiques accessibles

Pour afficher des données tabulaires (ex: résultats d'un quiz dans **eduQuiz**), utilise toujours `<caption>`, `<thead>`, `<tbody>` et `scope` :

```html
<table>
    <caption>Résultats des dernières tentatives</caption>
    <thead>
        <tr>
            <th scope="col">Quiz</th>
            <th scope="col">Date</th>
            <th scope="col">Note</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Bases de PHP 8</td>
            <td>15/03/2026</td>
            <td>18 / 20</td>
        </tr>
    </tbody>
</table>
```

---

## 📚 Attributs ARIA essentiels à connaître

| Attribut ARIA | Rôle concret |
| :--- | :--- |
| `aria-label="Fermer la fenêtre"` | Donne un nom accessible à un bouton qui n'affiche qu'une icône (`×` ou `☰`) |
| `aria-expanded="false"` / `"true"` | Indique si un menu / sidebar / accordéon est actuellement ouvert ou fermé |
| `aria-controls="sidebar"` | Relie le bouton d'ouverture à l'`id` du panneau qu'il contrôle |
| `role="dialog" aria-modal="true"` | Signale une fenêtre modale (ou encore mieux : utilise la balise native HTML5 `<dialog>`) |
| `alt=""` (vide) vs `alt="Description"` | `alt=""` pour une image purement décorative ; texte descriptif pour une image porteuse d'information |

---

> [!nav] Continuer la lecture
> [[01 - HTML - Sémantique|← Sémantique]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[03 - HTML - Formulaires|Formulaires →]]
