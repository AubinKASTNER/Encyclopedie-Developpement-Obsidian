---
langage: Python
categorie: Structures de Données
niveau: Fondamental
tags:
  - python
  - listes
  - tuples
  - slicing
  - comprehensions
projets_bts:
  - Les listes (TP1..TP5)
  - Tirage au sort
  - AgendaCoachSportif
  - calcul_matriciel
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[06 - Python - Lambdas|← Lambdas]] [[08 - Python - Dicts et Sets|Dicts et Sets →]]

# Python — Listes, Tuples et Slicing

> [!info] Pourquoi du comment
> Choisir la bonne structure de données détermine à la fois la **clarté** et la **performance** de ton code.
> Besoin d'ordre et de modifications ? `list`. Besoin de données immuables ? `tuple`. Besoin d'accès instantané par clé ? `dict`. Besoin d'unicité et d'opérations ensemblistes ? `set`.

| Structure | Syntaxe | Ordonnée | Mutable | Doublons | Recherche `x in s` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`list`** | `[1, 2, 3]` | Oui | Oui | Oui | $O(n)$ (linéaire) |
| **`tuple`** | `(1, 2, 3)` | Oui | Non | Oui | $O(n)$ |
| **`dict`** | `{"cle": "val"}` | Oui (3.7+) | Oui | Clés uniques | $O(1)$ (table de hachage) |
| **`set`** | `{1, 2, 3}` | Non | Oui | Non | $O(1)$ (table de hachage) |

---

## 1. Les listes (`list`)

Tu les as travaillées dès tes premiers TP (`MATH/Python/Les listes/TP1 liste.py` à `TP5.py`).

### Indexation positive et négative
```python
prenoms = ["Alice", "Bob", "Chloé", "David"]
prenoms[0]   # "Alice" (premier élément)
prenoms[-1]  # "David" (dernier élément)
prenoms[-2]  # "Chloé" (avant-dernier)
```

### Méthodes et fonctions essentielles
```python
notes = [12, 9, 15, 9, 18]

# Modifications en place (renvoient None, sauf pop !)
notes.append(14)          # Ajoute à la fin
notes.insert(1, 10)       # Insère 10 à l'indice 1
derniere = notes.pop()    # Retire et retourne le dernier élément (ou pop(index))
notes.remove(9)           # Retire la PREMIÈRE occurrence de 9
notes.reverse()           # Inverse la liste en place
notes.sort(reverse=True)  # Trie la liste en place (décroissant)
copie = notes.copy()      # Copie superficielle (nouvelle liste)
notes.clear()             # Vide la liste

# Fonctions intégrées (ne modifient pas la liste d'origine)
len(notes), sum(notes), min(notes), max(notes)
triee = sorted([12, 9, 15], reverse=True)  # [15, 12, 9]
notes.count(9)                             # Nombre d'occurrences
notes.index(15)                            # Indice de la première occurrence
```

---

## 2. Le Slicing (découpage) : `sequence[debut:fin:pas]`

Le **slicing** fonctionne sur toutes les séquences (`list`, `tuple`, `str`) et renvoie toujours une **nouvelle** séquence sans modifier l'originale. La borne `fin` est **exclue**.

```python
lettres = ["A", "B", "C", "D", "E", "F"]

lettres[1:4]    # ['B', 'C', 'D'] (indices 1, 2, 3)
lettres[:3]     # ['A', 'B', 'C'] (les 3 premiers)
lettres[3:]     # ['D', 'E', 'F'] (à partir de l'indice 3)
lettres[-2:]    # ['E', 'F']      (les 2 derniers)
lettres[::2]    # ['A', 'C', 'E'] (1 élément sur 2)
lettres[::-1]   # ['F', 'E', 'D', 'C', 'B', 'A'] (inversion complète !)
copie = lettres[:]  # Copie superficielle équivalente à lettres.copy()

# Fonctionne aussi sur les chaînes :
"kayak" == "kayak"[::-1]  # True (test de palindrome en une ligne)
```

---

## 3. Les tuples (`tuple`)

Un tuple est une liste **immuable** : plus léger en mémoire, protège les données contre toute modification accidentelle et peut servir de clé de dictionnaire ou de clé de tri.
```python
coordonnees = (48.5734, 7.7521)  # Strasbourg
lat, lon = coordonnees           # Unpacking
singleton = (42,)                # ⚠️ Virgule obligatoire pour un tuple à 1 élément !
```

---

## 4. Compréhensions de listes (1D et 2D)

Les compréhensions permettent de construire une liste en une ligne concise, lisible et plus rapide qu'une boucle `.append()`.

> [!example] Dans tes projets BTS
> - Compréhension 1D avec filtre (`AgendaCoachSportif/agenda_coach.py`) :
>   ```python
>   def obtenir_creneaux_disponibles(rendez_vous, date_str):
>       return [
>           heure
>           for heure in CRENEAUX_HORAIRES
>           if est_creneau_disponible(rendez_vous, date_str, heure)
>       ]
>   ```
> - Compréhension 2D pour diviser une matrice par son déterminant (`calcul_matriciel/main.py`) :
>   ```python
>   return [[B[i][j] / d for j in range(3)] for i in range(3)]
>   ```

---

## 5. Points de vigilance & erreurs rencontrées en TP

> [!warning] Point de vigilance — Deux pièges classiques dans tes TP BTS
>
> 1. **L'aliasing mémoire sur les listes** (`MATH/Projet/Tirage au sort/tirageAuSort.py`) :
>    ```python
>    # ❌ NE COPIE PAS LA LISTE ! Les deux variables pointent sur la MÊME liste en mémoire !
>    studentsChosen = students
>    studentsChosen.pop(index)  # Vide aussi `students` !
>
>    # ✅ Crée une vraie copie indépendante :
>    studentsChosen = students.copy()  # ou students[:] ou list(students)
>    ```
>    *(Note : pour une liste de listes / matrice 2D, utilise `import copy; copie = copy.deepcopy(matrice)` pour copier aussi les sous-listes !)*
>
> 2. **Méthodes en place qui retournent `None` et arguments en trop** (`MATH/Python/Les listes/TP5.py`) :
>    ```python
>    notes = [12, 9, 15, 9, 18, 9]
>    # ❌ Deux erreurs ici : reverse() et copy() ne prennent PAS `notes` en argument,
>    #    et reverse() modifie la liste en place et renvoie None !
>    print(notes.reverse(notes))
>    print(notes.copy(notes))
>
>    # ✅ Version corrigée :
>    copie = notes.copy()
>    notes.reverse()       # Modifie `notes` en place
>    print(notes)          # Affiche la liste inversée
>    print(copie[::-1])    # Ou inversion sans modifier la copie
>    ```

> [!nav] Continuer la lecture
> [[06 - Python - Lambdas|← Lambdas]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[08 - Python - Dicts et Sets|Dicts et Sets →]]
