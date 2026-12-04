---
langage: Go
categorie: Abstraction & Architecture
niveau: Intermédiaire
tags:
  - go
  - generiques
  - packages
  - architecture
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[06 - Go - Interfaces|← Interfaces]] [[08 - Go - Base de Données|Base de Données →]]

# 🐹 Go — Génériques et Architecture par Packages

> [!info] Pourquoi du comment
> Introduits dans Go 1.18, les **génériques** permettent d'écrire des algorithmes réutilisables sans sacrifier le typage statique ni recourir à `any`. Côté organisation, Go impose une convention de visibilité minimaliste (Majuscule/minuscule) et une architecture de packages claire (`cmd/`, `internal/`).

---

## 1. Génériques (Go 1.18+)

Les contraintes de type sont elles-mêmes des interfaces (le package standard `cmp` fournit notamment `cmp.Ordered` pour tous les types comparables avec `<` et `>`).

```go
package main

import (
	"cmp"
	"fmt"
)

// Fonction générique : T peut être int, float64, string, etc.
func Min[T cmp.Ordered](a, b T) T {
	if a < b {
		return a
	}
	return b
}

// Contrainte personnalisée avec union de types (`|`) et `~` (types sous-jacents)
type Nombre interface {
	~int | ~int64 | ~float64
}

func Somme[T Nombre](valeurs []T) T {
	var total T
	for _, v := range valeurs {
		total += v
	}
	return total
}

func main() {
	fmt.Println(Min(10, 4))                 // 4
	fmt.Println(Min("rust", "go"))          // "go"
	fmt.Println(Somme([]float64{1.5, 2.5})) // 4
}
```

---

## 2. Packages, visibilité et architecture standard d'un projet

En Go, il n'existe **aucun mot-clé `public`, `private` ou `protected`** ! La visibilité dépend d'une seule règle visuelle ultra simple :

- **Première lettre en MAJUSCULE** (`User`, `NewService`, `Port`) → **exporté** (public, accessible depuis les autres packages).
- **Première lettre en minuscule** (`user`, `connectDB`, `secret`) → **privé au package** (accessible uniquement dans les fichiers du même dossier).

### Structure standard recommandée d'un projet Go

```text
mon-api/
├── go.mod                  # Déclaration du module et version Go
├── go.sum                  # Empreintes cryptographiques des dépendances
├── cmd/
│   └── api/
│       └── main.go         # Point d'entrée léger (assemble les dépendances)
├── internal/               # Code PRIVÉ : Go interdit son import par un autre module !
│   ├── user/
│   │   ├── model.go        # Structs métier (User)
│   │   ├── repository.go   # Accès BDD (SQL)
│   │   ├── service.go      # Logique métier
│   │   └── handler.go      # Routes HTTP
│   └── database/
│       └── postgres.go     # Initialisation du pool SQL
└── pkg/                    # (Optionnel) Bibliothèques réutilisables publiquement
```

> [!info] Le dossier magique `internal/`
> Ce n'est pas qu'une convention : le compilateur Go **applique réellement** cette règle. Tout package placé sous `internal/` ne peut être importé que par du code situé dans le même projet parent. C'est parfait pour protéger ton architecture interne.

> [!warning] Évite les imports circulaires
> Go interdit strictement qu'un package A importe B pendant que B importe A. Si cela t'arrive, c'est le signe qu'il faut regrouper les types partagés ou découpler via une petite interface !

---

> [!nav] Continuer la lecture
> [[06 - Go - Interfaces|← Interfaces]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[08 - Go - Base de Données|Base de Données →]]
