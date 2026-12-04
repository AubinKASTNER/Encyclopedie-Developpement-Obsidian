---
langage: Go
categorie: Fondamentaux
niveau: Fondamental
tags:
  - go
  - bases
  - go-mod
  - variables
  - iota
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[02 - Go - Conditions et Boucles|Conditions et Boucles →]]

# 🐹 Go — Bases, Outillage et Variables

> [!info] Pourquoi du comment
> Go a été conçu pour éliminer deux frustrations majeures des équipes de développement : les temps de compilation interminables du [[00 - Index C++|C++]] et les débats sans fin sur le style ou les subtilités de syntaxe.
>
> Tout est standardisé dès l'installation : la gestion de modules (`go mod`), le formatage automatique (`gofmt`), les tests (`go test`) et une bibliothèque standard si riche qu'on peut construire une API de production sans aucune dépendance externe.

---

## 1. Démarrer un projet Go (`go mod`, `gofmt`)

```bash
# Initialiser un nouveau module Go (crée le fichier go.mod)
mkdir mon-projet && cd mon-projet
go mod init exemple.com/mon-projet

# Exécuter directement le programme
go run .

# Compiler en un seul binaire autonome (zéro dépendance !)
go build -o mon-app .

# Formater automatiquement tous les fichiers selon l'unique style officiel
gofmt -w .
```

Un programme minimal tient en 7 lignes dans `main.go` :

```go
package main

import "fmt"

func main() {
	fmt.Println("Bonjour depuis Go !")
}
```

> [!warning] Imports et variables inutilisés = erreur de compilation !
> En Go, déclarer une variable locale ou importer un package sans l'utiliser **empêche la compilation**. Ce choix strict garde le code propre et garantit des builds toujours rapides.

---

## 2. Variables (`var` vs `:=`), *Zero Values* et Constantes (`iota`)

Tu as deux façons de déclarer une variable :
- **`var nom Type = valeur`** : fonctionne partout (au niveau package ou dans une fonction), utile quand tu veux profiter de la valeur zéro.
- **`nom := valeur`** (déclaration courte) : infère automatiquement le type, utilisable **uniquement dans une fonction** (le plus courant !).

### Les *Zero Values* (valeurs par défaut garanties)

En Go, il n'existe **aucune variable non initialisée** contenant des données aléatoires (contrairement au C++). Toute variable reçoit automatiquement sa *zero value* : `0` pour les nombres, `false` pour `bool`, `""` pour `string`, `nil` pour les pointeurs/slices/maps.

```go
package main

import "fmt"

// Constantes énumérées automatiquement avec iota (0, 1, 2...)
const (
	StatutEnAttente = iota // 0
	StatutEnCours          // 1
	StatutTermine          // 2
)

func main() {
	var compteur int          // Vaut automatiquement 0
	var message string        // Vaut automatiquement ""
	nom := "Alice"            // Type inféré : string
	const tauxTVA = 0.20      // Constante non typée, évaluée à la compilation

	fmt.Printf("compteur=%d, message=%q, nom=%s, TVA=%.2f, statut=%d\n",
		compteur, message, nom, tauxTVA, StatutEnCours)
}
```

---

> [!nav] Continuer la lecture
> [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[02 - Go - Conditions et Boucles|Conditions et Boucles →]]
