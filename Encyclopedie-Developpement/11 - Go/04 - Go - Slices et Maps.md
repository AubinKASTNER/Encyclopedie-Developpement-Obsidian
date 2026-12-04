---
langage: Go
categorie: Structures de Données
niveau: Intermédiaire
tags:
  - go
  - tableaux
  - slices
  - maps
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[03 - Go - Fonctions|← Fonctions]] [[05 - Go - Pointeurs et Structs|Pointeurs et Structs →]]

# 🐹 Go — Tableaux, Slices et Maps

> [!info] Pourquoi du comment
> Go garde un jeu très réduit de structures de données intégrées, mais extrêmement efficaces : les **Slices** (tableaux dynamiques) et les **Maps** (tables de hachage). Comprendre précisément comment fonctionnent les *slices* en mémoire t'évitera 90 % des pièges subtils rencontrés par les développeurs Go débutants.

---

## 1. Tableaux fixes `[N]T` vs Slices `[]T`

En Go, un **tableau** (`[5]int`) a une taille fixe qui fait partie de son type (`[3]int` et `[5]int` sont incompatibles), et il est copié en entier quand on le passe à une fonction. On l'utilise donc rarement directement.

Dans 99 % du code Go, on utilise des **Slices** (`[]int`) : des fenêtres dynamiques et légères vers un tableau sous-jacent. Une slice contient seulement 3 informations : un **pointeur** vers le premier élément, une **longueur** (`len`) et une **capacité** (`cap`).

```go
package main

import "fmt"

func main() {
	// Création idiomatique : slice dynamique
	notes := []float64{14.5, 16.0, 12.0}
	notes = append(notes, 18.5) // Ajoute un élément (réalloue si cap dépassée)

	// Pré-allocation avec make(type, len, cap) pour éviter des réallocations inutiles
	buffer := make([]int, 0, 100)
	buffer = append(buffer, 10, 20, 30)

	fmt.Printf("notes=%v (len=%d, cap=%d)\n", notes, len(notes), cap(notes))
	fmt.Printf("buffer=%v (len=%d, cap=%d)\n", buffer, len(buffer), cap(buffer))
}
```

### Le piège classique des Slices : le partage de mémoire

Découper une slice (`sous := original[1:3]`) **ne copie pas les données** : `sous` pointe vers le **même tableau sous-jacent** que `original` ! Modifier `sous[0]` modifie donc `original[1]`.

```go
original := []int{10, 20, 30, 40}
partagee := original[1:3] // [20, 30] -> même tableau en mémoire !
partagee[0] = 999         // ⚠️ Modifie aussi original[1] !

// ✅ Pour une copie totalement indépendante, utilise copy() ou slices.Clone()
copie := make([]int, len(original))
copy(copie, original)
copie[0] = 0 // original n'est pas affecté
```

> [!warning] Toujours réassigner le retour de `append`
> Écris toujours `s = append(s, valeur)`. Quand la capacité est dépassée, `append` alloue un nouveau tableau plus grand (souvent 2× plus grand) et renvoie un nouveau descripteur de slice.

---

## 2. Les Maps (`map[K]V`)

Une `map` est une table de hachage clé-valeur (équivalent de `dict` en [[00 - Index Python|Python]] ou `Dictionary<K,V>` en [[00 - Index C♯|C#]]).

```go
package main

import "fmt"

func main() {
	// Initialisation avec make ou littéral
	ages := make(map[string]int)
	ages["Alice"] = 24
	ages["Bob"] = 30

	// Idiome "comma ok" : distinguer une clé absente d'une clé valant 0 !
	if age, ok := ages["Inconnu"]; ok {
		fmt.Println("Trouvé :", age)
	} else {
		fmt.Println("Clé absente (zero value renvoyée :", age, ")")
	}

	// Supprimer une clé (sans erreur même si absente)
	delete(ages, "Bob")

	// Parcours : l'ordre des clés est volontairement aléatoire en Go !
	for nom, age := range ages {
		fmt.Printf("%s -> %d ans\n", nom, age)
	}
}
```

> [!warning] Écrire dans une `map` `nil` provoque un `panic` !
> Lire dans `var m map[string]int` (qui vaut `nil`) renvoie la valeur zéro, mais y écrire (`m["a"] = 1`) fait planter le programme. Initialise toujours ta map avec `make(map[...])` ou `map[...]{}`.

---

> [!nav] Continuer la lecture
> [[03 - Go - Fonctions|← Fonctions]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[05 - Go - Pointeurs et Structs|Pointeurs et Structs →]]
