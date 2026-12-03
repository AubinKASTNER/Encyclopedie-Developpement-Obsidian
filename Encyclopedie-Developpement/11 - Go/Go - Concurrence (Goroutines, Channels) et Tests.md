---
langage: Go
categorie: Concurrence & Qualité
niveau: Avancé
tags:
  - go
  - goroutines
  - channels
  - context
  - concurrence
  - worker-pool
  - tests
  - race-detector
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[Go - Serveurs HTTP, API REST et JSON|← Serveurs HTTP & JSON]]

# 🐹 Go — Concurrence (Goroutines, Channels) et Tests

> [!info] Pourquoi du comment
> La concurrence est la **signature** de Go. Inspirée du modèle théorique **CSP** (*Communicating Sequential Processes*), sa philosophie se résume en une phrase célèbre de Rob Pike :
>
> *« Don't communicate by sharing memory; share memory by communicating. »*
>
> Au lieu de jongler en permanence avec des verrous complexes et des threads système lourds, tu lances des milliers de **goroutines** légères qui s'échangent des messages typés via des **channels**.

---

## 1. Goroutines (`go fn()`) et Channels (`chan T`)

Une **goroutine** est une tâche concurrente gérée par le runtime Go (ordonnanceur M:N). Elle ne consomme qu'environ **2 Ko** de pile au démarrage (contre 1 à 8 Mo pour un thread OS !) : un programme Go peut lancer 100 000 goroutines sans sourciller.

Un **channel** (`chan T`) est un tuyau typé et *thread-safe* pour transmettre des valeurs entre goroutines :
- **Non bufferisé** (`make(chan int)`) : l'émetteur bloque tant qu'un récepteur n'est pas prêt (synchronisation directe).
- **Bufferisé** (`make(chan int, 10)`) : l'émetteur peut pousser jusqu'à 10 valeurs avant de bloquer.

```go
package main

import "fmt"

func main() {
	// Channel bufferisé pouvant contenir 3 messages
	ch := make(chan string, 3)

	// Lance une goroutine anonyme en arrière-plan
	go func() {
		defer close(ch) // Seul l'émetteur doit fermer le channel !
		ch <- "Tâche A terminée"
		ch <- "Tâche B terminée"
	}()

	// `range` lit le channel jusqu'à ce qu'il soit fermé avec close(ch)
	for msg := range ch {
		fmt.Println("Reçu :", msg)
	}
}
```

### Multiplexage et timeout avec `select`

L'instruction `select` attend simultanément sur plusieurs channels et exécute le premier qui est prêt — idéal pour ajouter un timeout !

```go
select {
case resultat := <-chResultat:
	fmt.Println("Succès :", resultat)
case <-time.After(2 * time.Second):
	fmt.Println("Timeout : opération trop lente !")
}
```

---

## 2. Synchronisation (`sync.WaitGroup`, `Mutex`, `Once`) et Worker Pool

Quand tu veux juste attendre la fin de plusieurs goroutines ou protéger un compteur partagé, le package **`sync`** fournit les briques classiques :
- **`sync.WaitGroup`** : attend que N goroutines aient appelé `Done()`.
- **`sync.Mutex` / `sync.RWMutex`** : verrou d'exclusion mutuelle pour protéger une variable partagée.
- **`sync.Once`** : garantit qu'une initialisation s'exécute **une seule fois**, même appelée depuis 50 goroutines.

### Le pattern incontournable : le *Worker Pool*

Pour traiter 1 000 tâches avec un maximum de 4 travailleurs simultanés (afin de ne pas saturer ta BDD ou une API externe) :

```go
package main

import (
	"fmt"
	"sync"
)

func worker(id int, jobs <-chan int, resultats chan<- int, wg *sync.WaitGroup) {
	defer wg.Done()
	for job := range jobs {
		fmt.Printf("Worker %d traite job #%d\n", id, job)
		resultats <- job * job
	}
}

func main() {
	jobs := make(chan int, 10)
	resultats := make(chan int, 10)

	var wg sync.WaitGroup
	// 1. Démarrer 3 workers
	for w := 1; w <= 3; w++ {
		wg.Add(1)
		go worker(w, jobs, resultats, &wg)
	}

	// 2. Envoyer les tâches puis fermer `jobs` pour signaler la fin
	for j := 1; j <= 6; j++ {
		jobs <- j
	}
	close(jobs)

	// 3. Fermer `resultats` dès que tous les workers ont fini
	go func() {
		wg.Wait()
		close(resultats)
	}()

	// 4. Collecter les résultats
	for r := range resultats {
		fmt.Println("Résultat :", r)
	}
}
```

---

## 3. Annulation et timeouts avec `context`

Comment arrêter proprement toutes les goroutines en cours quand un utilisateur annule une requête HTTP ou qu'un délai expire ? Avec le package standard **`context`** (`context.WithTimeout`, `context.WithCancel`), passé par convention en **premier paramètre** `ctx context.Context`.

```go
func tacheLongue(ctx context.Context) error {
	select {
	case <-time.After(3 * time.Second):
		fmt.Println("Travail terminé !")
		return nil
	case <-ctx.Done():
		// Annulation propagée proprement : libère les ressources !
		return fmt.Errorf("tâche annulée : %w", ctx.Err())
	}
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 1*time.Second)
	defer cancel() // ⚠️ Toujours appeler cancel() pour éviter une fuite mémoire !

	if err := tacheLongue(ctx); err != nil {
		fmt.Println(err) // "tâche annulée : context deadline exceeded"
	}
}
```

> [!warning] Piège classique : la fuite de goroutines (*goroutine leak*)
> Contrairement à la mémoire classique, le Garbage Collector **ne détruit jamais** une goroutine bloquée indéfiniment en attente sur un channel. Assure-toi toujours qu'une goroutine a un chemin de sortie garanti (fermeture du channel ou `<-ctx.Done()`).

---

## 4. Tests natifs, *Table-Driven Tests*, Benchmarks et `-race`

Comme Rust, Go intègre tout son outillage de test dans la bibliothèque standard **`testing`**. Il suffit de nommer le fichier **`*_test.go`** et les fonctions **`TestXxx(t *testing.T)`**.

### Le standard d'or Go : les *Table-Driven Tests* + `t.Run`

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

### Commandes indispensables de test et de détection de bugs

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

## 🔗 Liens connexes

- [[00 - Index Go|Index Go]]
- [[00 - Accueil]]
- [[Go - Serveurs HTTP, API REST et JSON]]
- [[Go - Connexion Base de Données (database-sql et pgx)]]
- [[Rust - Concurrence, Asynchrone et Concepts Avancés]]

> [!nav] Continuer la lecture
> [[Go - Serveurs HTTP, API REST et JSON|← Serveurs HTTP & JSON]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]]
