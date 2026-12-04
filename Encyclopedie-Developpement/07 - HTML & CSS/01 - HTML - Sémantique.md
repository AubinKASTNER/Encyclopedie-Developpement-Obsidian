---
langage: HTML & CSS
categorie: HTML Sémantique & Accessibilité
niveau: Fondamental
tags:
  - html5
  - semantique
  - seo
  - w3c
projets_bts:
  - site_portfolio
  - TP2_IHM
  - TP JPO
  - Pizza.html
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[02 - HTML - Accessibilité|Accessibilité →]]

# 01 - HTML - Sémantique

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

## 📚 Squelette HTML5 sémantique complet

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

> [!tip] Bonne pratique — Valide tes pages au W3C
> Avant de livrer un TP ou un projet E5/E6, passe toujours ton code HTML dans le **W3C Markup Validation Service** (`validator.w3.org`) : il repère instantanément les `</img>`, balises non fermées, `id` dupliqués ou imbrications invalides !

---

> [!nav] Continuer la lecture
> [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[02 - HTML - Accessibilité|Accessibilité →]]
