---
langage: Python
categorie: Algorithmique & Mathématiques
niveau: Intermédiaire
tags:
  - python
  - algorithmique
  - arithmetique
  - matrices
  - graphes
  - numpy
  - bfs-dfs
  - dijkstra
projets_bts:
  - Algo-Euclide
  - syrracuse
  - Tirage au sort
  - CCF_BLANC1
  - calcul_matriciel
  - Les matrices
  - les graphes
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)|← Structures & Slicing]] [[Python - POO en Python|POO →]]

# Python — Algorithmique Mathématique, Matrices et Graphes

> [!info] Pourquoi du comment
> En BTS SIO, les mathématiques pour l'informatique ne sont pas qu'abstraites : l'**arithmétique modulaire** fonde la cryptographie (RSA utilise Euclide étendu / Bézout), les **matrices** servent aux graphismes 3D, aux systèmes linéaires et à l'IA, et les **graphes** modélisent les réseaux informatiques, les GPS ou les dépendances de tâches.
> Python permet d'abord de comprendre ces algorithmes *à la main* (Python pur), puis d'utiliser des bibliothèques optimisées en C comme **NumPy**.

---

## 1. Arithmétique et simulations (tes TP & CCF blancs)

> [!example] Dans tes projets BTS
> Tu as codé toute une panoplie d'algorithmes mathématiques dans `/mnt/c/BTS/MATH/Python/` :
> - **PGCD (Euclide récursif), PPCM et Euclide étendu (Bézout)** dans `Algo-Euclide.py` :
>   ```python
>   def Euclide(a, b):
>       if a % b == 0:
>           return b
>       return Euclide(b, a % b)
>
>   def PPCM(a, b):
>       return (a * b) // Euclide(a, b)  # // pour conserver un entier exact !
>
>   def Bezout(a, b):
>       y0, y1 = 0, 1
>       x0, x1 = 1, 0
>       while b != 0:
>           q = a // b
>           a, b = b, a % b
>           x0, x1 = x1, x0 - q * x1
>           y0, y1 = y1, y0 - q * y1
>       return a, x0, y0  # Vérifie a_init * x0 + b_init * y0 == pgcd
>   ```
> - **Suite de Syracuse** (`syrracuse/syrracuse.py`) : si pair `n //= 2`, sinon `n = 3 * n + 1`. *(Astuce : utilise la division entière `//` plutôt que `/` qui transforme `n` en `float` et perd en précision sur de très grands nombres.)*
> - **Tirage sans remise** (`Tirage au sort/tirageAuSort.py`) : choisir un indice aléatoire et retirer l'élément avec `.pop(index)` sur une copie de la liste (ou plus simplement en Python standard : `random.sample(students, k)` !).
> - **Mélange de cartes et simulations** (`CCF_BLANC1.py`, `jeu.py` avec 1000 lancers de dé, et exercices de filtrage `KASTNER.py`, `TP_CCF_BLANC2.py`, `CCFBLANCLuminausité.py`). Pour mélanger une liste de manière uniforme (algorithme de Fisher-Yates), Python offre directement `random.shuffle(paquet)`.

---

## 2. Calcul matriciel en Python pur

Une matrice $m \times n$ se représente en Python pur par une liste de listes (`list[list[float]]`), où `A[i][j]` désigne l'élément à la ligne `i` et à la colonne `j`.

### Opérations fondamentales
- **Addition / Soustraction** (`Les matrices/Addition_2x2.py`, `Soustraction_2x2.py`) : terme à terme pour deux matrices de mêmes dimensions.
- **Transposition** (`Transposé_2x2.py`, `Transposé_3x3.py`) : inverse lignes et colonnes (`AT[j][i] = A[i][j]`), ou en une ligne Pythonique : `[list(col) for col in zip(*A)]`.
- **Déterminant, inverse 3×3 et résolution $AX = b$** (`calcul_matriciel/main.py`) :
  ```python
  def determinant(A):
      return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))

  def resolution(A, b):
      if determinant(A) == 0:
          raise ValueError("Pas de solution unique")
      AI = inverse(A)
      return [sum(AI[i][j] * b[j] for j in range(3)) for i in range(3)]
  ```

> [!warning] Point de vigilance — Produit terme à terme vs vrai produit matriciel
> Dans `MATH/Python/Les matrices/Multiplication_2x2.py`, tu avais calculé `A[i][j] * B[i][j]` (c'est le *produit de Hadamard*, terme à terme) et mis le résultat dans une liste plate 1D.
> Le **vrai produit matriciel** $C = A \times B$ (pour $A$ de taille $m \times p$ et $B$ de taille $p \times n$) est défini par :
> $$C_{i,j} = \sum_{k=0}^{p-1} A_{i,k} \cdot B_{k,j}$$
> ```python
> # ✅ Vrai produit matriciel général (m x p) * (p x n)
> def produit_matriciel(A, B):
>     m, p, n = len(A), len(B), len(B[0])
>     return [
>         [sum(A[i][k] * B[k][j] for k in range(p)) for j in range(n)]
>         for i in range(m)
>     ]
> ```
> De même, dans `matriceSystemeLineaire.py`, l'inverse d'une matrice $2\times 2$ $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ n'est pas $\frac{1}{\det} A$, mais $\frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ !

---

## 3. Aller plus loin : NumPy et Matplotlib

Dès qu'on manipule de grandes matrices ou des calculs scientifiques, **NumPy** remplace les boucles Python lentes par du calcul vectorisé en C :
```python
import numpy as np

A = np.array([[2, 1, -1],
              [-3, -1, 2],
              [-2, 1, 2]], dtype=float)
b = np.array([8, -11, -3], dtype=float)

det_A = np.linalg.det(A)     # Déterminant
inv_A = np.linalg.inv(A)     # Matrice inverse
produit = A @ inv_A          # L'opérateur @ est le VRAI produit matriciel !
X = np.linalg.solve(A, b)    # Résolution directe de A * X = b (plus précis que inv(A) @ b)
```
Et avec **Matplotlib**, tu peux tracer instantanément une fonction ou une suite (ex. le temps de vol de Syracuse) :
```python
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 200)
plt.plot(x, x**2, label="f(x) = x²")
plt.legend()
plt.grid(True)
plt.show()
```

---

## 4. Les Graphes : modélisation et parcours

> [!example] Dans tes projets BTS
> Tu as implémenté deux structures de graphes non orientés par **listes d'adjacence** :
> - `Les matrices/module1.py` (`class Graphe`) : `dict[sommet, set[voisins]]` (graphe non pondéré).
> - `les graphes/graphe2.py` et `graphe3.py` (`class GraphePondere`) : `dict[sommet, dict[voisin, poids]]`.
>   ```python
>   class GraphePondere:
>       def __init__(self):
>           self.graphe = {}
>
>       def ajouter_arete(self, s1, s2, poids):
>           self.graphe.setdefault(s1, {})[s2] = poids
>           self.graphe.setdefault(s2, {})[s1] = poids
>   ```

### Les 3 algorithmes de parcours incontournables

#### 1. Parcours en largeur — BFS (*Breadth-First Search*)
Explore niveau par niveau à l'aide d'une **file** (`collections.deque`). Permet de trouver le plus court chemin en **nombre d'arêtes** (graphe non pondéré).
```python
from collections import deque

def bfs(graphe, depart):
    visites = {depart}
    file = deque([depart])
    ordre = []
    while file:
        sommet = file.popleft()
        ordre.append(sommet)
        for voisin in graphe[sommet]:
            if voisin not in visites:
                visites.add(voisin)
                file.append(voisin)
    return ordre
```

#### 2. Parcours en profondeur — DFS (*Depth-First Search*)
Explore une branche jusqu'au bout avant de revenir en arrière (récursivement ou avec une **pile**). Utile pour détecter des cycles ou explorer un labyrinthe.
```python
def dfs(graphe, sommet, visites=None):
    if visites is None:
        visites = set()
    visites.add(sommet)
    for voisin in graphe[sommet]:
        if voisin not in visites:
            dfs(graphe, voisin, visites)
    return visites
```

#### 3. Plus court chemin pondéré — Algorithme de Dijkstra (`heapq`)
Sur un graphe pondéré à poids **positifs** (comme ton `GraphePondere`), Dijkstra utilise une **file de priorité** (`heapq`) pour trouver les distances minimales depuis un sommet source :
```python
import heapq

def dijkstra(graphe, depart):
    distances = {sommet: float("inf") for sommet in graphe}
    distances[depart] = 0
    file_prio = [(0, depart)]  # (distance_cumulee, sommet)

    while file_prio:
        dist_actuelle, sommet = heapq.heappop(file_prio)
        if dist_actuelle > distances[sommet]:
            continue
        for voisin, poids in graphe[sommet].items():
            nouvelle_dist = dist_actuelle + poids
            if nouvelle_dist < distances[voisin]:
                distances[voisin] = nouvelle_dist
                heapq.heappush(file_prio, (nouvelle_dist, voisin))
    return distances
```

---

## 🔗 Liens connexes
- [[00 - Index Python|Index Python]]
- [[00 - Accueil]]
- [[Python - Fonctions, Récursivité et Lambdas]]
- [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)]]
- [[Python - POO en Python]]

> [!nav] Continuer la lecture
> [[Python - Structures de Données (Listes, Dicts, Sets, Slicing)|← Structures & Slicing]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[Python - POO en Python|POO →]]
