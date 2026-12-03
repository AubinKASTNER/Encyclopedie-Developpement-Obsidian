---
langage: Go
categorie: Structures de Données
niveau: Intermédiaire
tags:
  - go
  - slices
  - maps
  - pointeurs
  - structs
  - composition
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[Go - Bases, Variables, Conditions, Boucles et Fonctions|← Bases]] [[Go - Interfaces, Génériques et Architecture par Packages|Interfaces & Packages →]]

# 🐹 Go — Tableaux, Slices, Maps, Pointeurs et Structs

> [!info] Pourquoi du comment
> Go garde un jeu très réduit de structures de données intégrées, mais extrêmement efficaces : les **Slices** (tableaux dynamiques), les **Maps** (tables de hachage) et les **Structs** avec composition.
>
> Comprendre précisément comment fonctionnent les *slices* et les *pointeurs* en mémoire t'évitera 90 % des pièges subtils rencontrés par les développeurs Go débutants.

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

## 3. Pointeurs (`*T` et `&x`) : simples et sûrs

Go possède des pointeurs comme [[C++ - Fonctions, Références et Pointeurs|C++]], mais **sans arithmétique de pointeurs** (impossible de faire `ptr++` et de lire au hasard dans la RAM) et **avec Garbage Collector** (pas de `delete` manuel).

- **`&x`** prend l'adresse mémoire de `x` (type `*T`).
- **`*p`** accède à la valeur pointée par `p` (déréférencement).

```go
func doubler(valeur *int) {
	if valeur == nil {
		return
	}
	*valeur = *valeur * 2
}

func main() {
	x := 21
	doubler(&x) // Passe l'adresse pour modifier l'original
	fmt.Println(x) // 42
}
```

---

## 4. `struct`, tags JSON et méthodes (*Value* vs *Pointer receiver*)

Une `struct` regroupe des champs typés. Tu peux annoter chaque champ avec un **struct tag** entre backticks (utilisé par `encoding/json`, les validateurs ou les ORM).

En Go, les méthodes sont définies *à l'extérieur* de la `struct` via un **receiver** :
- **Value receiver `(u Utilisateur)`** : reçoit une **copie** (ne peut pas modifier l'original).
- **Pointer receiver `(u *Utilisateur)`** : reçoit un **pointeur** (peut modifier les champs et évite de copier une grosse structure).

```go
package main

import "fmt"

type Utilisateur struct {
	ID    int    `json:"id"`
	Nom   string `json:"nom"`
	Email string `json:"email"`
	Actif bool   `json:"actif"`
}

// Value receiver : lecture seule
func (u Utilisateur) Libelle() string {
	return fmt.Sprintf("#%d %s <%s>", u.ID, u.Nom, u.Email)
}

// Pointer receiver : modifie réellement la struct appelante
func (u *Utilisateur) Desactiver() {
	u.Actif = false
}

func main() {
	alice := Utilisateur{ID: 1, Nom: "Alice", Email: "alice@exemple.fr", Actif: true}
	alice.Desactiver() // Go prend automatiquement &alice !
	fmt.Println(alice.Libelle(), "actif =", alice.Actif)
}
```

> [!tip] Règle de cohérence sur les receivers
> Si une seule méthode de ta `struct` a besoin d'un *pointer receiver* (`*T`), par convention donne un *pointer receiver* à **toutes** ses méthodes. C'est plus cohérent, notamment avec les interfaces.

---

## 5. Composition (*Embedding*) au lieu de l'héritage

Go n'a **pas d'héritage de classes** (`extends` / `:`). À la place, il encourage la **composition** grâce à l'*embedding* (intégration anonyme d'une `struct` dans une autre) : tous ses champs et méthodes sont automatiquement promus !

```go
package main

import (
	"fmt"
	"time"
)

type Horodatage struct {
	CreeLe time.Time
}

func (h Horodatage) AgeSecondes() float64 {
	return time.Since(h.CreeLe).Seconds()
}

type Article struct {
	Horodatage // Embedding : Article obtient CreeLe et AgeSecondes() directement !
	Titre      string
}

func main() {
	a := Article{
		Horodatage: Horodatage{CreeLe: time.Now()},
		Titre:      "Découvrir Go",
	}
	fmt.Println(a.Titre, "- créé il y a", a.AgeSecondes(), "s")
}
```

> [!info] Pourquoi préférer la composition à l'héritage ?
> Les hiérarchies d'héritage profondes créent un couplage rigide difficile à faire évoluer. Avec la composition + les interfaces (fiche suivante), tu assembles des briques indépendantes et faciles à tester.

---

## 🔗 Liens connexes

- [[00 - Index Go|Index Go]]
- [[00 - Accueil]]
- [[Go - Bases, Variables, Conditions, Boucles et Fonctions]]
- [[Go - Interfaces, Génériques et Architecture par Packages]]
- [[C++ - Fonctions, Références et Pointeurs]]

> [!nav] Continuer la lecture
> [[Go - Bases, Variables, Conditions, Boucles et Fonctions|← Bases]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[Go - Interfaces, Génériques et Architecture par Packages|Interfaces & Packages →]]
