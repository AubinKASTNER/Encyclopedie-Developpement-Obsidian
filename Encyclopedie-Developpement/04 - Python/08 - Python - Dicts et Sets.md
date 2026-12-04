---
langage: Python
categorie: Structures de Données
niveau: Fondamental
tags:
  - python
  - dictionnaires
  - sets
  - comprehensions
projets_bts:
  - AgendaCoachSportif
  - ScrapperFariah
  - Les matrices & Graphes
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[07 - Python - Listes et Slicing|← Listes et Slicing]] [[09 - Python - Maths et Matrices|Maths et Matrices →]]

# Python — Dictionnaires et Ensembles (`dict`, `set`)

> [!info] Pourquoi du comment
> Les **dictionnaires** (`dict`) et les **ensembles** (`set`) reposent sur des **tables de hachage**, offrant une recherche instantanée en $O(1)$. Les `dict` associent des clés uniques à des valeurs ; les `set` garantissent l'unicité et autorisent les opérations ensemblistes.

---

## 1. Les dictionnaires (`dict`)

Un dictionnaire associe des **clés uniques** (immuables : `str`, `int`, `tuple`) à des **valeurs** quelconques.

> [!example] Dans tes projets BTS
> - Dans `Scrapper/ScrapperFariah/scraper.py`, chaque pays scrapé est structuré en dictionnaire :
>   ```python
>   info = {
>       "nom": div_pays.find("h3").text.strip(),
>       "capitale": div_pays.find("span", class_="country-capital").text.strip(),
>   }
>   ```
> - Dans `AgendaCoachSportif/agenda_coach.py`, chaque rendez-vous est un `dict` (`{"nom": ..., "email": ..., "date": ..., "heure": ...}`), directement sérialisable en JSON.
> - Dans `les graphes/graphe3.py`, tu utilises un **dictionnaire imbriqué** pour représenter un graphe pondéré et `.get()` pour éviter `KeyError` :
>   ```python
>   def voisins(self, sommet):
>       return self.graphe.get(sommet, {})
>   ```

### Parcours et méthodes utiles
```python
rdv = {"nom": "Lucas", "date": "2026-12-01", "heure": "10:00"}

rdv.get("telephone", "Non renseigné")  # Ne lève pas KeyError si la clé est absente
for cle in rdv.keys(): ...
for val in rdv.values(): ...
for cle, val in rdv.items():
    print(f"{cle} -> {val}")

# Fusion de deux dictionnaires (Python 3.9+)
complet = rdv | {"statut": "confirmé"}
```

---

## 2. Les ensembles (`set`)

Un `set` stocke des éléments **uniques** sans ordre garanti. Très rapide pour tester l'appartenance (`x in mon_set`) et effectuer des opérations mathématiques.

> [!example] Dans tes projets BTS
> Dans `MATH/Python/Les matrices/module1.py`, la liste d'adjacence de ta classe `Graphe` utilise un `set()` par sommet : ainsi, ajouter deux fois la même arête ne crée jamais de doublon !
> ```python
> self.graphe[sommet] = set()
> self.graphe[sommet1].add(sommet2)
> ```

```python
a = {"Python", "SQL", "PHP"}
b = {"SQL", "C#", "PHP"}

a | b   # Union : {'Python', 'SQL', 'PHP', 'C#'}
a & b   # Intersection : {'SQL', 'PHP'}
a - b   # Différence : {'Python'}
a ^ b   # Différence symétrique : {'Python', 'C#'}

# Supprimer les doublons d'une liste :
uniques = list(set([1, 2, 2, 3, 3, 3]))
```
*(Attention : `{}` crée un **dictionnaire** vide ; pour un ensemble vide, écris toujours `set()`.)*

---

## 3. Compréhensions de dictionnaire et d'ensemble

```python
# Dict comprehension : carré des nombres pairs
carres = {n: n ** 2 for n in range(10) if n % 2 == 0}  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# Set comprehension : initiales uniques
noms = ["Alice", "Aubin", "Bob", "Bruno"]
initiales = {nom[0] for nom in noms}                   # {'A', 'B'}
```

> [!nav] Continuer la lecture
> [[07 - Python - Listes et Slicing|← Listes et Slicing]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[09 - Python - Maths et Matrices|Maths et Matrices →]]
