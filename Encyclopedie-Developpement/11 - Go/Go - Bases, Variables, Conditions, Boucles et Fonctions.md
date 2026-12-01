---
langage: Go
categorie: Fondamentaux
niveau: Fondamental
tags:
  - go
  - bases
  - variables
  - boucles
  - fonctions
  - defer
  - erreurs
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[Go - Tableaux, Slices, Maps, Pointeurs et Structs|Slices, Maps & Structs →]]

# 🐹 Go — Bases, Variables, Conditions, Boucles et Fonctions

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

## 3. Conditions : `if` avec initialisation et `switch` moderne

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

## 4. La boucle unique : `for` (et rien d'autre !)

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

## 5. Fonctions, retours multiples et `defer`

En Go, une fonction peut renvoyer **plusieurs valeurs** en même temps. C'est ce mécanisme qui remplace les exceptions pour renvoyer `(résultat, erreur)`.

Le mot-clé **`defer`** programme l'exécution d'un appel **juste avant que la fonction ne retourne**, même en cas d'erreur ou de `return` anticipé. C'est l'outil idéal pour fermer un fichier, libérer un verrou ou fermer une connexion SQL !

```go
package main

import (
	"errors"
	"fmt"
	"os"
)

func diviser(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("division par zéro interdite")
	}
	return a / b, nil
}

func lireFichier(chemin string) error {
	f, err := os.Open(chemin)
	if err != nil {
		return fmt.Errorf("ouverture de %s échouée : %w", chemin, err)
	}
	// Garanti d'être exécuté à la fin de lireFichier, quoi qu'il arrive !
	defer f.Close()

	// ... lecture du fichier ...
	return nil
}
```

> [!info] Ordre d'exécution des `defer`
> Si tu places plusieurs `defer` dans la même fonction, ils s'exécutent en ordre **LIFO** (dernier déclaré, premier exécuté — comme une pile). Attention : les arguments d'un appel `defer` sont évalués immédiatement, pas au moment de la sortie.

---

## 6. Gestion d'erreurs idiomatique (`%w`, `errors.Is`, `errors.As`)

En Go, **les erreurs sont des valeurs ordinaires**, pas des exceptions qui interrompent brutalement la pile d'appels. Tu les vérifies explicitement avec `if err != nil`.

```go
package main

import (
	"errors"
	"fmt"
)

// Erreur sentinelle réutilisable
var ErrNonTrouve = errors.New("ressource introuvable")

func chargerUtilisateur(id int) (string, error) {
	if id <= 0 {
		// %w enveloppe (wrap) l'erreur d'origine pour garder le contexte
		return "", fmt.Errorf("chargerUtilisateur(%d) : %w", id, ErrNonTrouve)
	}
	return "Alice", nil
}

func main() {
	_, err := chargerUtilisateur(-1)
	if err != nil {
		// errors.Is inspecte toute la chaîne d'erreurs enveloppées !
		if errors.Is(err, ErrNonTrouve) {
			fmt.Println("HTTP 404 ->", err)
		}
	}
}
```

- **`errors.Is(err, cible)`** vérifie si une erreur précise figure dans la chaîne.
- **`errors.As(err, &maStructErr)`** extrait un type d'erreur personnalisé (pour lire un code d'erreur ou des champs structurés).

### `panic` et `recover` : réservés aux bugs critiques

`panic("...")` arrête l'exécution normale et déroule la pile (en exécutant les `defer`). On peut intercepter une panique avec `recover()` dans un `defer`, par exemple dans un middleware HTTP pour éviter qu'une requête ne fasse tomber tout le serveur.

> [!warning] Ne confonds pas `panic` et `error`
> N'utilise **jamais** `panic` pour une erreur métier normale (fichier absent, entrée utilisateur invalide, BDD inaccessible) : retourne toujours une `error`. Réserve `panic` aux situations véritablement impossibles (bug de programmation ou échec de démarrage critique).

---

## 🔗 Liens connexes

- [[00 - Index Go|Index Go]]
- [[00 - Accueil]]
- [[Go - Tableaux, Slices, Maps, Pointeurs et Structs]]
- [[Go - Interfaces, Génériques et Architecture par Packages]]
- [[Rust - Structs, Enums, Pattern Matching et Gestion d'Erreurs]]

> [!nav] Continuer la lecture
> [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[Go - Tableaux, Slices, Maps, Pointeurs et Structs|Slices, Maps & Structs →]]
