---
langage: HTML & CSS
categorie: Formulaires & IHM
niveau: Fondamental
tags:
  - html5
  - formulaires
  - ihm
  - input
  - validation
  - accessibilite
projets_bts:
  - TP1-IHM
  - TP2_IHM
  - TP JPO
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Index par Catégorie|Catégories]] · [[HTML - Structure Sémantique et Accessibilité|← HTML5 Sémantique]] [[CSS - Sélecteurs, Box Model, Flexbox et Grid|Flexbox & Grid →]]

# HTML - Formulaires et Contrôles IHM

> [!info] Pourquoi du comment
> Le formulaire HTML (`<form>`) est le pont principal entre ton utilisateur et ton serveur PHP (voir [[PHP - Bases, Boucles, Fonctions et Formulaires]]). Chaque champ envoie une paire **`name=value`** dans la requête HTTP (`GET` ou `POST`). Un formulaire bien structuré améliore à la fois l'ergonomie (clavier mobile adapté, clic sur le `<label>`), l'accessibilité et la fiabilité des données reçues côté serveur.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`TP1-IHM` & `TP2_IHM_AUBIN_KASTNER/formulaire.html`** : formulaire complet en `method="post"` avec `<input type="text">`, boutons radio, cases à cocher multiples (`name="checkbox[]"` pour recevoir un tableau en PHP !), liste déroulante `<select>` / `<option>`, `<textarea>`, `required`, `placeholder`, `checked`, `maxlength`.
> - **`JPO/JPO.html`** : formulaire d'inscription aux Journées Portes Ouvertes.
> - **`site_portfolio/index.html` & `last version/login.php`** : formulaire de contact branché sur **Formsubmit.co** avec champs `type="hidden"`, `type="email"`, et écran de connexion avec `<input type="password">`.

---

## ⚠️ Erreurs réelles repérées dans tes formulaires (et versions corrigées)

> [!warning] Point de vigilance — 6 pièges rencontrés dans tes TP
> 1. **`rows` et `cols` sur un `<input>`** : ces attributs n'existent **que sur `<textarea>`**, jamais sur `<input type="text">`.
> 2. **`type="select"` sur une balise `<select>`** : `<select>` n'a pas d'attribut `type` ! Écris simplement `<select id="discipline" name="discipline">`.
> 3. **`id` dupliqué et `for` ne correspondant pas à `id`** :
>    - Un `id` doit être **unique** dans toute la page.
>    - Le `for` d'un `<label>` doit correspondre **exactement** (à la majuscule près) à l'`id` de son champ : ainsi, cliquer sur le libellé place automatiquement le curseur dans le champ (ou coche la case).
> 4. **Deux checkboxes "Oui / Non" au lieu de boutons radio (`case_a_cocher.html`)** :
>    - Choix **exclusif** (1 seule réponse possible : Oui ou Non) $\rightarrow$ **`<input type="radio">`** partageant le **même `name`**.
>    - Choix **multiples** (0, 1 ou plusieurs réponses : BTS, IUT, Autre) $\rightarrow$ **`<input type="checkbox">`** avec **`name="inscriptions[]"`**.
> 5. **Nom de classe avec caractère spécial (`class="N&P"`)** : évite `&` dans les classes CSS (qui obligerait à l'échapper en `.N\&P` en CSS). Préfère le *kebab-case* : `class="nom-prenom"`.
> 6. **`action="JPO.php"` dans `JPO/JPO.html`** : vérifie toujours que le fichier cible de `action="..."` existe bien (`JPO_resultat.php`).

---

## 📚 Guide complet d'un formulaire HTML5 moderne et accessible

```html
<form action="script.php" method="post" enctype="multipart/form-data">
    <!-- <fieldset> + <legend> : regroupe logiquement les champs (indispensable pour radio/checkbox) -->
    <fieldset>
        <legend>Identité</legend>

        <div class="form-group">
            <label for="nom">Nom <span aria-hidden="true">*</span></label>
            <input
                type="text"
                id="nom"
                name="nom"
                required
                minlength="2"
                maxlength="60"
                autocomplete="family-name"
                placeholder="Ex : Kastner"
            >
        </div>

        <div class="form-group">
            <label for="email">Adresse e-mail *</label>
            <input
                type="email"
                id="email"
                name="email"
                required
                autocomplete="email"
                placeholder="aubin@exemple.fr"
            >
        </div>

        <div class="form-group">
            <label for="telephone">Téléphone</label>
            <input
                type="tel"
                id="telephone"
                name="telephone"
                pattern="0[1-9]([0-9]{2}){4}"
                title="10 chiffres sans espace (ex : 0612345678)"
                autocomplete="tel"
            >
        </div>
    </fieldset>

    <fieldset>
        <legend>Souhaites-tu recevoir une confirmation ? (Choix unique = radio)</legend>
        <label>
            <input type="radio" name="confirmation" value="oui" checked> Oui
        </label>
        <label>
            <input type="radio" name="confirmation" value="non"> Non
        </label>
    </fieldset>

    <fieldset>
        <legend>Formations visées (Choix multiples = checkbox + [])</legend>
        <label><input type="checkbox" name="formations[]" value="bts"> BTS SIO</label>
        <label><input type="checkbox" name="formations[]" value="but"> BUT Informatique</label>
        <label><input type="checkbox" name="formations[]" value="autre"> Autre</label>
    </fieldset>

    <div class="form-group">
        <label for="date-visite">Date de visite</label>
        <input type="date" id="date-visite" name="date_visite" min="2026-01-01">
    </div>

    <div class="form-group">
        <label for="niveau">Niveau en programmation (0 à 10)</label>
        <input type="number" id="niveau" name="niveau" min="0" max="10" step="1" value="5">
    </div>

    <div class="form-group">
        <label for="cv">Ton CV (PDF uniquement)</label>
        <input type="file" id="cv" name="cv" accept=".pdf,application/pdf">
    </div>

    <div class="form-group">
        <label for="message">Message</label>
        <textarea id="message" name="message" rows="4" cols="40" maxlength="500"></textarea>
    </div>

    <!-- Pense à préciser type="submit" (ou type="button" si c'est un bouton JS) -->
    <button type="submit">Envoyer mon inscription</button>
</form>
```

### Tableau récapitulatif des types `<input>` HTML5 utiles

| `type="..."` | Avantage principal |
| :--- | :--- |
| `email` / `url` / `tel` | Validation de format intégrée + clavier adapté sur smartphone (`@`, chiffres) |
| `password` | Masque la saisie (associer à `autocomplete="current-password"` ou `"new-password"`) |
| `number` | Contrôle `min`, `max`, `step` |
| `date` / `time` | Sélecteur de calendrier natif |
| `file` | Envoi de fichier (nécessite **`method="post"`** ET **`enctype="multipart/form-data"`** !) |
| `hidden` | Transmet une donnée technique (ex : jeton CSRF), mais reste modifiable côté client ! |

> [!tip] Bonne pratique — Validation client vs validation serveur
> Les attributs `required`, `minlength`, `type="email"` et `pattern` offrent un **confort immédiat** à l'utilisateur, mais ils sont contournables en 1 clic via l'inspecteur du navigateur. **Revalide toujours chaque champ côté PHP** avant de l'enregistrer ou de l'afficher !

---

## 🔗 Liens connexes
- [[00 - Index HTML & CSS|Index HTML & CSS]]
- [[00 - Accueil]]
- [[HTML - Structure Sémantique et Accessibilité]]
- [[PHP - Bases, Boucles, Fonctions et Formulaires]]
- [[JS - Manipulation du DOM et Événements]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]

> [!nav] Continuer la lecture
> [[HTML - Structure Sémantique et Accessibilité|← HTML5 Sémantique]] [[00 - Index HTML & CSS|Index HTML & CSS]] [[00 - Accueil|Accueil]] [[CSS - Sélecteurs, Box Model, Flexbox et Grid|Flexbox & Grid →]]
