---
langage: Python
categorie: Fonctions & Paradigme Fonctionnel
niveau: Intermédiaire
tags:
  - python
  - lambda
  - generateurs
  - decorateurs
projets_bts:
  - AgendaCoachSportif
  - Agenda (PySide6)
  - Les matrices
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[05 - Python - Fonctions|← Fonctions]] [[07 - Python - Listes et Slicing|Listes et Slicing →]]

# Python — Lambdas, Générateurs et Décorateurs

> [!info] Pourquoi du comment
> En Python, les fonctions sont des **objets de première classe** : on peut les passer en argument à d'autres fonctions (ex. `sorted(..., key=lambda ...)`), les retourner depuis une autre fonction (décorateurs) ou produire des valeurs à la volée (générateurs).

---

## 1. Lambdas et outils fonctionnels (`map`, `filter`, `zip`, `any`, `all`)

### Fonctions anonymes `lambda`
Une `lambda` est une petite fonction sur une seule expression, très utilisée comme critère de tri (`key=`).

> [!example] Dans tes projets BTS
> Dans `AgendaCoachSportif/agenda_coach.py`, tu tries les rendez-vous chronologiquement par date puis par heure grâce à une lambda retournant un tuple :
> ```python
> rendez_vous_tries = sorted(
>     rendez_vous, key=lambda rdv: (rdv["date"], rdv["heure"])
> )
> ```
> Et dans `Les matrices/module1.py`, tu utilises `map(str, voisins)` pour convertir chaque sommet en chaîne avant un `",".join(...)`.

### Compléments fonctionnels indispensables
```python
notes = [8, 12, 15, 19]
noms = ["Alice", "Bob", "Chloé", "David"]

# filter : conserver selon un prédicat (souvent remplacé par une compréhension de liste)
admis = list(filter(lambda n: n >= 10, notes))        # [12, 15, 19]

# zip : parcourir plusieurs séquences en parallèle
for nom, note in zip(noms, notes):
    print(f"{nom} : {note}/20")

# any / all : vérifications booléennes court-circuitées
a_echoue = any(n < 10 for n in notes)                 # True
tous_admis = all(n >= 10 for n in notes)              # False
```

---

## 2. Générateurs (`yield`) et décorateurs (`@decorateur`)

### Générateurs (`yield`)
Un générateur produit ses éléments **à la demande** (*lazy evaluation*) sans charger toute la séquence en mémoire — idéal pour traiter de gros fichiers ou des suites infinies (comme Syracuse).
```python
def suite_syracuse(n: int):
    while True:
        yield n
        if n == 1:
            break
        n = n // 2 if n % 2 == 0 else 3 * n + 1

print(list(suite_syracuse(6)))  # [6, 3, 10, 5, 16, 8, 4, 2, 1]
```

### Décorateurs (`@decorateur`)
Un décorateur est une fonction qui **enveloppe** une autre fonction pour lui ajouter un comportement (chronométrage, logs, vérification de droits, `@QtCore.Slot()` dans ton projet `Agenda/main.py`, `@property`, etc.).
```python
import time
from functools import wraps

def chronometrer(fonction):
    @wraps(fonction)  # Préserve le nom et la docstring d'origine
    def enveloppe(*args, **kwargs):
        debut = time.perf_counter()
        resultat = fonction(*args, **kwargs)
        duree = time.perf_counter() - debut
        print(f"[{fonction.__name__}] exécutée en {duree:.4f}s")
        return resultat
    return enveloppe

@chronometrer
def calculer():
    return sum(range(1_000_000))
```

> [!nav] Continuer la lecture
> [[05 - Python - Fonctions|← Fonctions]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[07 - Python - Listes et Slicing|Listes et Slicing →]]
