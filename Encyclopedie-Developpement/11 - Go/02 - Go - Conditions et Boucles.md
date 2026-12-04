---
langage: Go
categorie: Fondamentaux
niveau: Fondamental
tags:
  - go
  - conditions
  - switch
  - boucles
  - for
  - range
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[01 - Go - Bases|← Bases]] [[03 - Go - Fonctions|Fonctions →]]

# 🐹 Go — Conditions et Boucles

> [!info] Pourquoi du comment
> Fidèle à sa philosophie minimaliste (seulement 25 mots-clés), Go simplifie radicalement les structures de contrôle : pas de parenthèses autour des conditions, un `switch` qui s'arrête automatiquement à chaque cas, et un **unique mot-clé `for`** pour toutes les boucles.

---

## 1. Conditions : `if` avec initialisation et `switch` moderne

Comme en Rust, Go n'utilise **pas de parenthèses** autour des conditions, mais impose toujours les accolades `{ ... }`.

### L'idiome `if` avec instruction d'initialisation

Tu peux déclarer une variable directement dans le `if` : sa portée reste limitée au `if`/`else`. C'est l'idiome numéro 1 en Go pour gérer les erreurs !

```go
package main

import (
	"fmt"
	"strconv"
)

func main() {
	// `n` et `err` n'existent que dans le bloc if/else
	if n, err := strconv.Atoi("42"); err != nil {
		fmt.Println("Conversion impossible :", err)
	} else {
		fmt.Println("Nombre valide :", n*2)
	}
}
```

### Le `switch` sans `break` obligatoire

En C++, C# ou PHP, oublier un `break;` dans un `switch` provoque un bug de *fallthrough*. En Go, **chaque `case` s'arrête automatiquement** ! Et un `switch` sans expression remplace élégamment une cascade de `if / else if`.

```go
func evaluerNote(note int) string {
	switch {
	case note >= 16:
		return "Très bien"
	case note >= 12:
		return "Assez bien"
	case note >= 10:
		return "Admis"
	default:
		return "Ajourné"
	}
}
```

---

## 2. La boucle unique : `for` (et rien d'autre !)

Go supprime `while` et `do...while` : le seul mot-clé **`for`** couvre proprement les quatre usages classiques.

```go
package main

import "fmt"

func main() {
	// 1. Boucle classique (style C)
	for i := 0; i < 3; i++ {
		fmt.Print(i, " ")
	}
	fmt.Println()

	// 2. Style `while` : condition seule
	energie := 3
	for energie > 0 {
		energie--
	}

	// 3. Boucle infinie (sortie via `break` ou `return`)
	for {
		break
	}

	// 4. Parcours avec `range` (index et valeur)
	langages := []string{"C#", "PHP", "Go"}
	for index, lang := range langages {
		fmt.Printf("[%d] %s\n", index, lang)
	}

	// Utilise `_` (blank identifier) pour ignorer l'index si tu n'en as pas besoin
	for _, lang := range langages {
		fmt.Println("Langage :", lang)
	}
}
```

---

> [!nav] Continuer la lecture
> [[01 - Go - Bases|← Bases]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[03 - Go - Fonctions|Fonctions →]]
