---
langage: JavaScript
categorie: DOM & Événements
niveau: Fondamental
tags:
  - javascript
  - dom
  - querySelector
  - xss
  - createElement
projets_bts:
  - JAVASCRIPT_KASTNER_AUBIN_1SIO2
  - site_portfolio
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Index par Catégorie|Catégories]] · [[04 - JS - Fonctions|← Fonctions]] [[06 - JS - Événements|Événements →]]

# 05 - JS - DOM

> [!info] Pourquoi du comment
> Lorsque le navigateur charge ta page HTML, il la transforme en mémoire en un arbre d'objets appelé le **DOM** (*Document Object Model*). Grâce à JavaScript, tu peux **sélectionner** n'importe quel nœud de cet arbre, **modifier** son texte, ses attributs ou ses classes CSS, et **créer/supprimer** des éléments dynamiquement.

---

## 🛠️ Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Tu as pratiqué les deux générations de manipulation du DOM :
> - **Approche historique (1SIO2 `JAVASCRIPT_KASTNER_AUBIN_1SIO2`)** : affichage direct avec `document.write(...)`, accès aux formulaires par `document.forms.saisie.nomSaisi.value`.
> - **Approche moderne (`site_portfolio/script.js`)** : sélection avec `getElementById`, `querySelector`, `querySelectorAll`, manipulation des classes et attributs : `classList.add()`, `classList.remove()`, `getAttribute("data-img")`, `.style`, `.remove()`, `document.title`.

---

## ⚠️ Pourquoi abandonner `document.write()` ?

> [!warning] Point de vigilance — Pratique obsolète de 1re année
> **`document.write()`** : si cette fonction est appelée *après* le chargement de la page, elle **efface intégralement tout le document HTML** ! En plus, elle bloque le rendu du navigateur et favorise les failles XSS. Remplace-la par `textContent` ou `createElement()`.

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

---

> [!nav] Continuer la lecture
> [[04 - JS - Fonctions|← Fonctions]] [[00 - Index JavaScript|Index JavaScript]] [[00 - Accueil|Accueil]] [[06 - JS - Événements|Événements →]]
