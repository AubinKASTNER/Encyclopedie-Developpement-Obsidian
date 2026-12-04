---
langage: Go
categorie: Structures de Données
niveau: Intermédiaire
tags:
  - go
  - pointeurs
  - structs
  - methodes
  - composition
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[04 - Go - Slices et Maps|← Slices et Maps]] [[06 - Go - Interfaces|Interfaces →]]

# 🐹 Go — Pointeurs, Structs et Composition

> [!info] Pourquoi du comment
> Go modélise les données avec des **pointeurs simples** (sans arithmétique risquée), des **`struct`** enrichies de tags JSON et de méthodes, et privilégie la **composition par *embedding*** plutôt que l'héritage de classes.

---

## 1. Pointeurs (`*T` et `&x`) : simples et sûrs

Go possède des pointeurs comme [[00 - Index C++|C++]], mais **sans arithmétique de pointeurs** (impossible de faire `ptr++` et de lire au hasard dans la RAM) et **avec Garbage Collector** (pas de `delete` manuel).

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

## 2. `struct`, tags JSON et méthodes (*Value* vs *Pointer receiver*)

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

## 3. Composition (*Embedding*) au lieu de l'héritage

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

> [!nav] Continuer la lecture
> [[04 - Go - Slices et Maps|← Slices et Maps]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[06 - Go - Interfaces|Interfaces →]]
