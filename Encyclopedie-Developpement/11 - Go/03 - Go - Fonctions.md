---
langage: Go
categorie: Fondamentaux
niveau: Fondamental
tags:
  - go
  - fonctions
  - defer
  - erreurs
  - panic
  - recover
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[02 - Go - Conditions et Boucles|← Conditions et Boucles]] [[04 - Go - Slices et Maps|Slices et Maps →]]

# 🐹 Go — Fonctions, `defer` et Gestion d'Erreurs

> [!info] Pourquoi du comment
> En Go, il n'y a pas d'exceptions `try/catch` : les fonctions renvoient **plusieurs valeurs** `(résultat, error)`, le mot-clé **`defer`** garantit la libération propre des ressources, et les erreurs sont traitées explicitement comme des valeurs ordinaires.

---

## 1. Fonctions, retours multiples et `defer`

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

## 2. Gestion d'erreurs idiomatique (`%w`, `errors.Is`, `errors.As`)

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

---

## 3. `panic` et `recover` : réservés aux bugs critiques

`panic("...")` arrête l'exécution normale et déroule la pile (en exécutant les `defer`). On peut intercepter une panique avec `recover()` dans un `defer`, par exemple dans un middleware HTTP pour éviter qu'une requête ne fasse tomber tout le serveur.

> [!warning] Ne confonds pas `panic` et `error`
> N'utilise **jamais** `panic` pour une erreur métier normale (fichier absent, entrée utilisateur invalide, BDD inaccessible) : retourne toujours une `error`. Réserve `panic` aux situations véritablement impossibles (bug de programmation ou échec de démarrage critique).

---

> [!nav] Continuer la lecture
> [[02 - Go - Conditions et Boucles|← Conditions et Boucles]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[04 - Go - Slices et Maps|Slices et Maps →]]
