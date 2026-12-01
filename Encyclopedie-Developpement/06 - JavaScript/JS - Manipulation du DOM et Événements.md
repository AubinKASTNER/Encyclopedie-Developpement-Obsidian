---
langage: JavaScript
categorie: DOM & Événements
niveau: Fondamental
tags:
  - javascript
  - dom
  - evenements
  - addEventListener
  - formulaires
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[JS - Bases, Variables, Conditions, Boucles et Fonctions|← Bases & Fonctions]] [[JS - Interactions UI, Modales et Timers|UI, Modales & Timers →]]

# JS - Manipulation du DOM et Événements

> [!info] Pourquoi du comment
> Lorsque le navigateur charge ta page HTML, il la transforme en mémoire en un arbre d'objets appelé le **DOM** (*Document Object Model*). Grâce à JavaScript, tu peux **sélectionner** n'importe quel nœud de cet arbre, **modifier** son texte, ses attributs ou ses classes CSS, **créer/supprimer** des éléments, et **réagir aux actions de l'utilisateur** (clics, clavier, soumission de formulaire) via des **événements**.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Tu as pratiqué les deux générations de manipulation du DOM :
> - **Approche historique (1SIO2 `JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** :
>   - Affichage direct avec `document.write(...)`.
>   - Gestionnaires d'événements écrits en dur dans le HTML (`onclick="..."`, `onMouseOver="..."`, `onChange="..."`).
>   - Accès aux formulaires par `document.forms.saisie.nomSaisi.value` et convertisseur `P3_Convertisseur_dollars_euros.html` (`isNaN()`, `.focus()`).
> - **Approche moderne (`site_portfolio/script.js`)** :
>   - Sélection avec `getElementById`, `querySelector`, `querySelectorAll`.
>   - Manipulation des classes et attributs : `classList.add()`, `classList.remove()`, `getAttribute("data-img")`, `.style`, `.remove()`, `document.title`.
>   - Écouteurs propres via `addEventListener` sur `load`, `click`, `contextmenu` (avec `e.preventDefault()`), `visibilitychange` et `pageshow` (avec `contactForm.reset()`).

Extrait de ton `site_portfolio/script.js` :

```javascript
const certButtons = document.querySelectorAll(".certification-link-btn");
certButtons.forEach(btn => {
    btn.addEventListener("click", function () {
        modal.style.display = "flex";
        modalImg.src = this.getAttribute("data-img"); // ou btn.dataset.img !
        document.body.style.overflow = "hidden";
    });
});
```

---

## ⚠️ Pourquoi abandonner `document.write()` et les `onclick` inline ?

> [!warning] Point de vigilance — Pratiques obsolètes de 1re année
> 1. **`document.write()`** : si cette fonction est appelée *après* le chargement de la page, elle **efface intégralement tout le document HTML** ! En plus, elle bloque le rendu du navigateur et favorise les failles XSS. Remplace-la par `textContent` ou `createElement()`.
> 2. **Attributs inline (`onclick="maFonction()"`)** : ils mélangent HTML et JavaScript, empêchent d'attacher plusieurs écouteurs au même élément et bloquent la politique de sécurité CSP (`Content-Security-Policy`). Utilise toujours `addEventListener()` dans un fichier `.js` séparé chargé avec `<script src="script.js" defer></script>`.

---

## 📚 Compléments indispensables sur le DOM

### 1. Sélectionner des éléments

| Méthode | Retourne | Usage |
| :--- | :--- | :--- |
| `document.getElementById("sidebar")` | 1 `Element` ou `null` | Le plus rapide pour un `id` |
| `document.querySelector(".card > h2")` | Le **premier** `Element` trouvé ou `null` | N'importe quel sélecteur CSS |
| `document.querySelectorAll(".btn")` | Une `NodeList` (parcourable avec `.forEach`) | Tous les éléments correspondants |

> [!tip] Bonne pratique — `dataset` pour les attributs `data-*`
> Au lieu de `btn.getAttribute("data-img")`, tu peux utiliser l'API native `btn.dataset.img` (et `data-quiz-id` devient `btn.dataset.quizId` en camelCase).

### 2. `textContent` vs `innerHTML` (sécurité XSS côté client !)

- **`element.textContent = valeur`** : insère du **texte pur**. Si `valeur` contient `<img src=x onerror=alert(1)>`, il sera affiché littéralement comme du texte sans jamais s'exécuter. **À utiliser par défaut !**
- **`element.innerHTML = html`** : interprète le HTML. Dangereux si la chaîne vient d'un utilisateur (faille **DOM-XSS**).

### 3. Créer et insérer des éléments proprement (`createElement` / `append`)

```javascript
const liste = document.querySelector("#liste-quiz");

function ajouterQuizDansDOM(titre, nbQuestions) {
    const li = document.createElement("li");
    li.classList.add("quiz-item");

    const h3 = document.createElement("h3");
    h3.textContent = titre; // Sûr contre les XSS

    const span = document.createElement("span");
    span.textContent = `${nbQuestions} questions`;

    li.append(h3, span);
    liste.append(li);
}
```

### 4. Délégation d'événements (Event Delegation)

Si tu as 50 boutons dans une liste (ou des boutons ajoutés dynamiquement après un appel `fetch()`), n'attache pas 50 écouteurs : attache **un seul écouteur** sur le parent et vérifie la cible avec `.closest()` !

```javascript
const listeQuiz = document.querySelector("#liste-quiz");

listeQuiz.addEventListener("click", (event) => {
    const boutonSupprimer = event.target.closest(".btn-delete");
    if (!boutonSupprimer) return; // On a cliqué ailleurs

    const quizId = boutonSupprimer.dataset.id;
    console.log(`Suppression demandée pour le quiz #${quizId}`);
});
```

### 5. Validation de formulaire sur `submit` et touche `Escape`

```javascript
const form = document.querySelector("#login-form");
const emailInput = document.querySelector("#email");
const errorBox = document.querySelector("#error-msg");

form?.addEventListener("submit", (event) => {
    const email = emailInput.value.trim();

    if (!email.includes("@")) {
        event.preventDefault(); // Empêche l'envoi HTTP du formulaire
        errorBox.textContent = "Merci de saisir une adresse e-mail valide.";
        emailInput.focus();
    }
});

// Écouter une touche clavier globale (ex: fermer une modale avec Échap)
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        fermerModale();
    }
});
```

---

## 🔗 Liens connexes
- [[00 - Index JavaScript|Index JavaScript]]
- [[00 - Accueil]]
- [[JS - Bases, Variables, Conditions, Boucles et Fonctions]]
- [[JS - Interactions UI, Modales et Timers]]
- [[HTML - Formulaires et Contrôles IHM]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]

> [!nav] Continuer la lecture
> [[JS - Bases, Variables, Conditions, Boucles et Fonctions|← Bases & Fonctions]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[JS - Interactions UI, Modales et Timers|UI, Modales & Timers →]]
