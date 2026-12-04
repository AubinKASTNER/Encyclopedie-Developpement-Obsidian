---
langage: Python
categorie: Algorithmique & Mathématiques
niveau: Intermédiaire
tags:
  - python
  - graphes
  - bfs-dfs
  - dijkstra
projets_bts:
  - Les matrices
  - les graphes
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[09 - Python - Maths et Matrices|← Maths et Matrices]] [[11 - Python - POO|POO →]]

# Python — Graphes et Algorithmes de Parcours

> [!info] Pourquoi du comment
> Les **graphes** modélisent les réseaux informatiques, les itinéraires GPS ou les dépendances de tâches. En Python, les listes d'adjacence basées sur des dictionnaires et des ensembles permettent d'implémenter clairement BFS, DFS et Dijkstra.

---

## 1. Modélisation par listes d'adjacence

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

---

## 2. Les 3 algorithmes de parcours incontournables

### 1. Parcours en largeur — BFS (*Breadth-First Search*)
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

### 2. Parcours en profondeur — DFS (*Depth-First Search*)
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

### 3. Plus court chemin pondéré — Algorithme de Dijkstra (`heapq`)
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

> [!nav] Continuer la lecture
> [[09 - Python - Maths et Matrices|← Maths et Matrices]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[11 - Python - POO|POO →]]
