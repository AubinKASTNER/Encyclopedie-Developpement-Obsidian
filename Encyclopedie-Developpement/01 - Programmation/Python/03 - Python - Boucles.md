---
langage: Python
categorie: Fondamentaux
niveau: Fondamental
tags:
  - python
  - boucles
  - range
  - enumerate
projets_bts:
  - AgendaCoachSportif
  - QuizMathFariat
  - Tirage au sort
  - jeu.py
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] · [[02 - Python - Conditions|← Conditions]] [[04 - Python - Exceptions|Exceptions →]]

# Python — Boucles (`while`, `for`, `range`, `enumerate`)

> [!info] Pourquoi du comment
> Les boucles permettent de **répéter** automatiquement un bloc d'instructions, soit tant qu'une condition reste vraie (`while`), soit en parcourant directement chaque élément d'un itérable (`for`).

---

## 1. Boucle `while` et boucle infinie contrôlée (`while True`)

Idéale quand le nombre d'itérations n'est pas connu à l'avance (menus interactifs, saisie utilisateur, convergence mathématique).
- `break` : sort immédiatement de la boucle.
- `continue` : saute directement à l'itération suivante.

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/QuizMathFariat/main.py` (`checkInput`) et `MATH/Projet/Tirage au sort/tirageAuSort.py`, tu utilises le pattern classique `while True` + `try/except` + `continue`/`return` :
> ```python
> def checkInput(x=0, message=""):
>     while True:
>         userInput = input(message)
>         try:
>             userInput = int(userInput) if x == 0 else float(userInput)
>         except ValueError:
>             print("Veuillez entrer un nombre valide !")
>             continue
>
>         if x == 0 and (userInput <= 0 or userInput > 100):
>             print("Veuillez entrer un nombre entre 1 et 100 !")
>         else:
>             return userInput
> ```

---

## 2. Boucle `for`, `range()` et `enumerate()`

En Python, `for` itère directement sur les éléments d'un itérable (liste, chaîne, fichier, dictionnaire).
- `range(n)` génère `0, 1, ..., n-1`.
- `range(debut, fin, pas)` permet de contrôler borne de départ et pas (ex : `range(10, 0, -1)`).
- `enumerate(liste, start=1)` donne à la fois l'**indice** et l'**élément** (utilisé dans `agenda_coach.py` pour numéroter les rendez-vous à l'écran) :
```python
for index, rdv in enumerate(rendez_vous, start=1):
    print(f"{index}. {rdv['date']} à {rdv['heure']} — {rdv['nom']}")
```

---

## 3. Points de vigilance

> [!warning] Point de vigilance — Pièges classiques sur les boucles
>
> 1. **Modifier la variable d'une boucle `for`** :
>    ```python
>    # ❌ Inutile : range(1000) réaffecte k à chaque tour de boucle
>    for k in range(1000):
>        if randint(1, 6) == 6:
>            scoreA += 1
>            k += 1  # N'a aucun effet sur le tour suivant
>
>    # ✅ Utilise _ lorsque l'indice de boucle n'est pas utilisé
>    for _ in range(1000):
>        if randint(1, 6) == 6:
>            scoreA += 1
>    ```
> 2. **Distinguer compteur et accumulateur** :
>    Pour compter le nombre d'éléments, on incrémente de `1` (`compteur += 1`). Pour calculer une somme (par exemple avant une moyenne), on ajoute la valeur elle-même (`somme += valeur`).

> [!nav] Continuer la lecture
> [[02 - Python - Conditions|← Conditions]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[04 - Python - Exceptions|Exceptions →]]
