---
langage: HTML & CSS
categorie: HTML Sémantique & Accessibilité
niveau: Fondamental
tags:
  - html5
  - semantique
  - accessibilite
  - aria
  - seo
  - w3c
projets_bts:
  - site_portfolio
  - TP2_IHM
  - TP JPO
  - Pizza.html
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[HTML - Formulaires et Contrôles IHM|Formulaires IHM →]]

# HTML - Structure Sémantique et Accessibilité

> [!info] Pourquoi du comment
> Écrire du HTML **sémantique**, c'est choisir la balise qui décrit le **rôle** du contenu (`<nav>`, `<main>`, `<article>`, `<button>`) plutôt que d'empiler des `<div>` partout. Pourquoi ?
> 1. **Accessibilité (RGAA / WCAG)** : les lecteurs d'écran (personnes malvoyantes) et la navigation au clavier s'appuient sur ces repères.
> 2. **SEO** : Google comprend mieux la hiérarchie de tes pages.
> 3. **Maintenabilité** : ton code HTML se lit comme un plan structuré.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`site_portfolio/index.html`** et **`mentions_legales.html`**, tu maîtrises déjà de très bonnes bases modernes :
> - Squelette HTML5 valide : `<!DOCTYPE html>`, `<html lang="fr">`, `<meta charset="UTF-8">`, `<meta name="viewport" content="width=device-width, initial-scale=1.0">`, `<meta name="description" ...>`.
> - Balises structurantes : `<header>`, `<nav>`, `<main>`, `<section>`, `<footer>` et hiérarchie de titres `<h1>` $\rightarrow$ `<h2>` $\rightarrow$ `<h3>`.
> - Bonnes pratiques performance & sécurité : `loading="lazy"`, `decoding="async"` sur les images, attributs `data-*`, `aria-label` sur les boutons icônes, et `target="_blank" rel="noopener noreferrer"` sur les liens externes (empêche l'onglet ouvert d'accéder à `window.opener`).

---

## ⚠️ Erreurs HTML réelles repérées dans tes fichiers (et comment les corriger)

> [!warning] Point de vigilance — 5 erreurs à corriger dans tes projets
> 1. **Balises fermantes interdites sur les éléments vides (`</img>`, `</input>`)** :
>    En HTML5, `<img>`, `<input>`, `<br>`, `<hr>`, `<meta>` et `<link>` sont des *void elements* : ils n'ont **jamais** de balise fermante !
>    - ❌ `<img src="photo.webp" alt="Aubin"></img>`
>    - ✅ `<img src="photo.webp" alt="Portrait d'Aubin">`
> 2. **Élément interactif ou bloc imbriqué dans `<button>` (`<div>` ou `<a>` dans `<button>`)** :
>    Un `<button>` ne peut contenir ni `<div>`, ni `<a>` (sinon un lecteur d'écran et le clavier ne savent plus sur quoi l'utilisateur clique !).
>    - ❌ `<button><a href="cv.pdf">Voir mon CV</a></button>`
>    - ✅ Stylise directement le lien comme un bouton : `<a href="cv.pdf" class="btn">Voir mon CV</a>`
> 3. **`<footer>` placé à l'intérieur d'une `<section>` dans `<main>`** :
>    Le pied de page global du site doit être un **frère** de `<header>` et `<main>`, directement dans `<body>`.
> 4. **`<html lang="en">` oublié dans les TP** :
>    VS Code (`!`) génère `lang="en"` par défaut (ex: `TP2_IHM/script.php`). Pense à le passer à `lang="fr"` pour les synthèses vocales et les correcteurs orthographiques !
> 5. **`Pizza.html`** :
>    Contient deux documents `<html>` collés à la suite et des balises `<frameset>` / `<frame>` **obsolètes depuis HTML5** (remplacées aujourd'hui par Flexbox/Grid + `include` PHP ou composants).

---

## 📚 Squelette HTML5 sémantique complet et compléments

```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Portfolio d'Aubin Kastner - BTS SIO SLAM">
    <title>Aubin Kastner — Développeur Web</title>
    <link rel="stylesheet" href="style.css">
    <script src="script.js" defer></script>
</head>
<body>
    <header>
        <nav aria-label="Navigation principale">
            <ul>
                <li><a href="#projets">Projets</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
        </nav>
    </header>

    <main>
        <section id="projets" aria-labelledby="titre-projets">
            <h1 id="titre-projets">Mes projets BTS SIO</h1>

            <!-- <article> = contenu autonome réutilisable (carte projet, actualité, quiz) -->
            <article class="card">
                <h2>eduQuiz</h2>
                <figure>
                    <img src="images/eduquiz.webp" alt="Capture d'écran du tableau de bord eduQuiz" loading="lazy" decoding="async">
                    <figcaption>Interface formateur du projet AP-PHP</figcaption>
                </figure>
                <p>Plateforme de quiz développée en PHP MVC et MariaDB.</p>
            </article>
        </section>

        <!-- <aside> = contenu secondaire lié (barre latérale, encadré d'infos) -->
        <aside aria-label="Liens rapides">
            <h2>Réseaux</h2>
            <a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a>
        </aside>
    </main>

    <footer>
        <p>&copy; 2026 Aubin Kastner — <a href="mentions_legales.html">Mentions légales</a></p>
    </footer>
</body>
</html>
```

### Tableaux sémantiques accessibles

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

### Attributs ARIA essentiels à connaître

| Attribut ARIA | Rôle concret |
| :--- | :--- |
| `aria-label="Fermer la fenêtre"` | Donne un nom accessible à un bouton qui n'affiche qu'une icône (`×` ou `☰`) |
| `aria-expanded="false"` / `"true"` | Indique si un menu / sidebar / accordéon est actuellement ouvert ou fermé |
| `aria-controls="sidebar"` | Relie le bouton d'ouverture à l'`id` du panneau qu'il contrôle |
| `role="dialog" aria-modal="true"` | Signale une fenêtre modale (ou encore mieux : utilise la balise native HTML5 `<dialog>`) |
| `alt=""` (vide) vs `alt="Description"` | `alt=""` pour une image purement décorative ; texte descriptif pour une image porteuse d'information |

> [!tip] Bonne pratique — Valide tes pages au W3C
> Avant de livrer un TP ou un projet E5/E6, passe toujours ton code HTML dans le **W3C Markup Validation Service** (`validator.w3.org`) : il repère instantanément les `</img>`, balises non fermées, `id` dupliqués ou imbrications invalides !

---

## 🔗 Liens connexes
- [[00 - Index HTML & CSS|Index HTML & CSS]]
- [[00 - Accueil]]
- [[HTML - Formulaires et Contrôles IHM]]
- [[CSS - Sélecteurs, Box Model, Flexbox et Grid]]
- [[JS - Interactions UI, Modales et Timers]]

> [!nav] Continuer la lecture
> [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[HTML - Formulaires et Contrôles IHM|Formulaires IHM →]]
