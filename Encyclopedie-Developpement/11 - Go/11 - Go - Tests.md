---
langage: Go
categorie: Concurrence & Qualité
niveau: Avancé
tags:
  - go
  - tests
  - benchmarks
  - race-detector
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[10 - Go - Goroutines|← Goroutines]]

# 🐹 Go — Tests, Benchmarks et Détecteur `-race`

> [!info] Pourquoi du comment
> Comme [[00 - Index Rust|Rust]], Go intègre tout son outillage de test, de couverture, de benchmark et de détection de *data races* directement dans sa bibliothèque standard **`testing`** et la commande `go test`.

---

## 1. Le standard d'or Go : les *Table-Driven Tests* + `t.Run`

Il suffit de nommer le fichier **`*_test.go`** et les fonctions **`TestXxx(t *testing.T)`**.

Au lieu de dupliquer 10 fonctions de test, on définit une slice de cas de test et on crée un sous-test nommé avec `t.Run` :

```go
// Fichier : calc_test.go
package calc

import "testing"

func TestAddition(t *testing.T) {
	cas := []struct {
		nom     string
		a, b    int
		attendu int
	}{
		{nom: "positifs", a: 2, b: 3, attendu: 5},
		{nom: "avec zéro", a: 7, b: 0, attendu: 7},
		{nom: "négatifs", a: -4, b: -6, attendu: -10},
	}

	for _, c := range cas {
		t.Run(c.nom, func(t *testing.T) {
			obtenu := Addition(c.a, c.b)
			if obtenu != c.attendu {
				t.Errorf("Addition(%d, %d) = %d ; attendu %d", c.a, c.b, obtenu, c.attendu)
			}
		})
	}
}

// Benchmark natif : mesure le temps en nanosecondes et les allocations mémoire !
func BenchmarkAddition(b *testing.B) {
	for b.Loop() { // Go 1.24+ (ou `for i := 0; i < b.N; i++`)
		_ = Addition(42, 58)
	}
}
```

---

## 2. Commandes indispensables de test et de détection de bugs

```bash
# Exécuter tous les tests avec sortie détaillée
go test -v ./...

# 🚨 Détecteur de data races intégré : INDISPENSABLE sur tout code concurrent !
go test -race ./...

# Mesurer la couverture de code
go test -cover ./...

# Lancer les benchmarks avec statistiques d'allocations mémoire
go test -bench=. -benchmem ./...
```

> [!tip] Active toujours `-race` dans ta CI et en local !
> Contrairement à [[00 - Index Rust|Rust]] qui interdit les *data races* à la compilation, Go les laisse compiler mais offre un **détecteur dynamique redoutablement précis (`-race`)**. Lancer `go test -race ./...` repère instantanément deux goroutines qui accèdent à la même variable sans synchronisation.

---

> [!nav] Continuer la lecture
> [[10 - Go - Goroutines|← Goroutines]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]]
