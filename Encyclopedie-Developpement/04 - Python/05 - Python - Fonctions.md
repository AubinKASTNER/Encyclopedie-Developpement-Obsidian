---
langage: Python
categorie: Fonctions & Paradigme Fonctionnel
niveau: Intermédiaire
tags:
  - python
  - fonctions
  - recursivite
  - typing
projets_bts:
  - AgendaCoachSportif
  - QuizMathFariat
  - Algo-Euclide
  - CCF_BLANC1
  - matriceSystemeLineaire
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[04 - Python - Exceptions|← Exceptions]] [[06 - Python - Lambdas|Lambdas →]]

# Python — Fonctions, Récursivité et Type Hints

> [!info] Pourquoi du comment
> Découper un programme en **fonctions** évite la duplication de code (principe **DRY** : *Don't Repeat Yourself*), rend le code lisible, réutilisable et surtout **testable unitairement**.

---

## 1. Définir et appeler une fonction (`def`, paramètres, `return`)

### Paramètres positionnels, par défaut et nommés
Les paramètres ayant une valeur par défaut doivent **toujours** être placés après les paramètres obligatoires.

> [!example] Dans tes projets BTS
> Dans `MATH/Projet/AgendaCoachSportif/agenda_coach.py`, tu combines paramètres obligatoires, valeurs par défaut et appels par mots-clés (très lisible dans tes tests unitaires !) :
> ```python
> def reserver_rendez_vous(nom, email, date_str, heure_str, fichier=FICHIER_DONNEES, envoyer_mail=True):
>     ...
>     return True, message_final
>
> # Appel avec arguments nommés (dans test_agenda.py) :
> succes, message = agenda.reserver_rendez_vous(
>     nom="Lucas Martin",
>     email="lucas.martin@example.com",
>     date_str=self.date_demain,
>     heure_str="10:00",
>     fichier=self.fichier_test,
>     envoyer_mail=False,
> )
> ```
> Tu as aussi utilisé des valeurs par défaut dans `QuizMathFariat/main.py` avec `def checkInput(x=0, message=""):`.

> [!warning] Piège classique des valeurs par défaut mutables
> N'écris **jamais** `def ajouter(x, liste=[]):` ! En Python, la liste par défaut est créée une seule fois à la définition de la fonction et partagée entre tous les appels.
> Utilise toujours `None` :
> ```python
> def ajouter(x, liste=None):
>     if liste is None:
>         liste = []
>     liste.append(x)
>     return liste
> ```

### Retours multiples (tuples) et déballage (*unpacking*)
Une fonction Python peut renvoyer plusieurs valeurs séparées par des virgules : il s'agit en réalité d'un **tuple**.
Tu l'as pratiqué dans plusieurs projets :
- `Algo-Euclide.py` : `return a, x0, y0` (PGCD et coefficients de Bézout)
- `CCF_BLANC1.py` : `paquetA, paquetB = distribuer_cartes()`
- `agenda_coach.py` : `_, info_mail = envoyer_email_confirmation(...)` (la variable `_` indique volontairement qu'on ignore la première valeur)
- Extraction d'une ligne de matrice : `a, b, c = M[0]`

### Le point d'entrée : `if __name__ == "__main__":`
Lorsque Python exécute un fichier directement (`python3 agenda_coach.py`), la variable spéciale `__name__` vaut `"__main__"`. Lorsqu'il est importé depuis un autre module (ex. `import agenda_coach as agenda` dans `test_agenda.py`), `__name__` vaut `"agenda_coach"`.
Mettre le lancement du programme principal dans ce bloc évite que le menu console ne s'exécute pendant les tests unitaires !

---

## 2. Paramètres flexibles : `*args` et `**kwargs`

- `*args` capture un nombre arbitraire d'arguments **positionnels** dans un `tuple`.
- `**kwargs` capture un nombre arbitraire d'arguments **nommés** dans un `dict`.

```python
def calculer_moyenne(*notes):
    if not notes:
        return 0.0
    return sum(notes) / len(notes)

print(calculer_moyenne(14, 16, 12.5))  # 14.166...

def creer_profil(nom, **infos):
    profil = {"nom": nom}
    profil.update(infos)
    return profil

print(creer_profil("Aubin", classe="2SIO", specialite="SLAM"))
# {'nom': 'Aubin', 'classe': '2SIO', 'specialite': 'SLAM'}
```

---

## 3. Récursivité

Une fonction **récursive** s'appelle elle-même sur un sous-problème plus petit, jusqu'à atteindre un **cas de base** (condition d'arrêt) indispensable pour éviter un dépassement de pile (`RecursionError`, limite par défaut ~1000 appels en Python).

> [!example] Dans tes projets BTS
> Dans `MATH/Python/Algo-Euclide.py`, tu as implémenté l'algorithme d'Euclide de façon récursive pour calculer le PGCD :
> ```python
> def Euclide(a, b):
>     if a % b == 0:        # Cas de base
>         return b
>     else:
>         return Euclide(b, a % b)  # Appel récursif sur un problème plus petit
> ```
> *(Astuce : en ajoutant `if b == 0: return abs(a)`, la fonction gère même le cas `b = 0` sans `ZeroDivisionError` !)*

---

## 4. Annotations de types (*Type Hints*)

Python permet d'indiquer les types attendus des paramètres et du retour (PEP 484). L'interpréteur ne les bloque pas à l'exécution, mais ton IDE (PyCharm/VS Code) et des outils comme `mypy` détectent les bugs avant même de lancer le code !

> [!warning] Point de vigilance — Erreur d'annotation dans `matriceSystemeLineaire.py`
> Dans `MATH/Python/matriceSystemeLineaire.py`, tu avais essayé d'annoter une matrice 2D ainsi :
> ```python
> # ❌ TypeError à l'exécution : 'type' object is not subscriptable sur float[...]
> def determinant(A : float[[], []]) -> float:
> ```
> **Correction (Python 3.9+)** : une matrice de flottants est une liste de listes de `float` :
> ```python
> # ✅ Annotation valide et lisible (on peut même créer un alias de type)
> Matrice = list[list[float]]
>
> def determinant(A: Matrice) -> float:
>     return (A[0][0] * A[1][1]) - (A[0][1] * A[1][0])
> ```
> Tu peux aussi utiliser `int | None` (Python 3.10+) pour un retour potentiellement `None`, `dict[str, int]`, `tuple[bool, str]`, etc.

> [!nav] Continuer la lecture
> [[04 - Python - Exceptions|← Exceptions]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[06 - Python - Lambdas|Lambdas →]]
