---
langage: Go
categorie: Web & API REST
niveau: Intermédiaire
tags:
  - go
  - http
  - api-rest
  - json
  - middleware
  - graceful-shutdown
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Go|Index Go]] [[00 - Index par Catégorie|Catégories]] · [[Go - Connexion Base de Données (database-sql et pgx)|← Base de Données]] [[Go - Concurrence (Goroutines, Channels) et Tests|Concurrence & Tests →]]

# 🐹 Go — Serveurs HTTP, API REST et JSON

> [!info] Pourquoi du comment
> Contrairement à [[00 - Index PHP|PHP]] (qui s'appuie sur Apache/Nginx + Symfony) ou [[00 - Index Python|Python]] (FastAPI/Django + Uvicorn), Go intègre dans sa **bibliothèque standard (`net/http`)** un serveur HTTP de niveau production, capable de gérer nativement HTTP/2 et des dizaines de milliers de connexions simultanées.
>
> Depuis **Go 1.22**, le routeur intégré `http.ServeMux` supporte directement les **méthodes HTTP** (`GET`, `POST`, `DELETE`) et les **paramètres d'URL** (`{id}`), rendant les frameworks tiers souvent superflus !

---

## 1. Routeur moderne Go 1.22+ (`net/http`) et JSON (`encoding/json`)

En Go, chaque requête HTTP entrante est automatiquement exécutée dans sa propre **goroutine** par le serveur. Un *handler* est simplement une fonction `func(w http.ResponseWriter, r *http.Request)`.

```go
package main

import (
	"encoding/json"
	"log/slog"
	"net/http"
	"strconv"
	"sync"
)

type Utilisateur struct {
	ID    int    `json:"id"`
	Nom   string `json:"nom"`
	Email string `json:"email"`
}

// Petit store en mémoire protégé par un Mutex (remplacé par SQL en production)
type ServeurAPI struct {
	mu    sync.RWMutex
	users map[int]Utilisateur
	seq   int
}

// Helper réutilisable pour envoyer une réponse JSON propre
func ecrireJSON(w http.ResponseWriter, statut int, payload any) {
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	w.WriteHeader(statut)
	if err := json.NewEncoder(w).Encode(payload); err != nil {
		slog.Error("échec encodage JSON", "err", err)
	}
}

// GET /api/users/{id}
func (s *ServeurAPI) handleObtenirUser(w http.ResponseWriter, r *http.Request) {
	// Go 1.22+ : récupération directe du segment {id}
	id, err := strconv.Atoi(r.PathValue("id"))
	if err != nil {
		ecrireJSON(w, http.StatusBadRequest, map[string]string{"erreur": "id invalide"})
		return
	}

	s.mu.RLock()
	user, ok := s.users[id]
	s.mu.RUnlock()

	if !ok {
		ecrireJSON(w, http.StatusNotFound, map[string]string{"erreur": "introuvable"})
		return
	}
	ecrireJSON(w, http.StatusOK, user)
}

// POST /api/users
func (s *ServeurAPI) handleCreerUser(w http.ResponseWriter, r *http.Request) {
	// Limite la taille du corps JSON à 1 Mo (protection anti-DoS !)
	r.Body = http.MaxBytesReader(w, r.Body, 1<<20)

	var entree struct {
		Nom   string `json:"nom"`
		Email string `json:"email"`
	}
	dec := json.NewDecoder(r.Body)
	dec.DisallowUnknownFields() // Rejette les champs JSON inattendus
	if err := dec.Decode(&entree); err != nil {
		ecrireJSON(w, http.StatusBadRequest, map[string]string{"erreur": "JSON invalide"})
		return
	}

	s.mu.Lock()
	s.seq++
	user := Utilisateur{ID: s.seq, Nom: entree.Nom, Email: entree.Email}
	s.users[user.ID] = user
	s.mu.Unlock()

	ecrireJSON(w, http.StatusCreated, user)
}
```

> [!info] `json.Marshal`/`Unmarshal` vs `NewEncoder`/`NewDecoder`
> - **`json.Marshal` / `json.Unmarshal`** travaillent sur un `[]byte` déjà en mémoire (parfait pour les tests ou petits payloads).
> - **`json.NewEncoder(w)` / `json.NewDecoder(r.Body)`** lisent et écrivent directement en **streaming** sur des `io.Writer` / `io.Reader` (idéal pour les requêtes/réponses HTTP).

---

## 2. Middlewares chaînés (Logging, CORS, Auth)

En Go, un middleware n'a rien de magique : c'est simplement une fonction qui prend un `http.Handler` et en retourne un nouveau qui l'enveloppe !

```go
// Middleware de journalisation (mesure aussi la durée de chaque requête)
func middlewareLogging(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		debut := time.Now()
		next.ServeHTTP(w, r) // Passe la main au handler suivant
		slog.Info("requête HTTP",
			"methode", r.Method,
			"chemin", r.URL.Path,
			"duree", time.Since(debut),
		)
	})
}

// Middleware CORS basique pour autoriser un front JavaScript
func middlewareCORS(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Access-Control-Allow-Origin", "http://localhost:5173")
		w.Header().Set("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
		w.Header().Set("Access-Control-Allow-Headers", "Content-Type, Authorization")
		if r.Method == http.MethodOptions {
			w.WriteHeader(http.StatusNoContent)
			return
		}
		next.ServeHTTP(w, r)
	})
}
```

Tu peux chaîner autant de middlewares que tu veux autour de ton routeur : `handler := middlewareLogging(middlewareCORS(mux))`.

---

## 3. Timeouts serveur et *Graceful Shutdown* (arrêt propre)

> [!warning] Ne mets jamais `http.ListenAndServe(":8080", mux)` tel quel en production !
> Le serveur par défaut n'a **aucun timeout** : un client lent ou malveillant (attaque *Slowloris*) peut garder une connexion ouverte indéfiniment et saturer ton serveur. Configure toujours un `&http.Server{ ... }` explicite !

De plus, lors d'un redéploiement (Docker / Kubernetes / `Ctrl+C`), tu veux que le serveur cesse d'accepter de nouvelles requêtes tout en laissant les requêtes en cours se terminer proprement : c'est le ***Graceful Shutdown***.

```go
package main

import (
	"context"
	"errors"
	"log/slog"
	"net/http"
	"os/signal"
	"syscall"
	"time"
)

func main() {
	api := &ServeurAPI{users: make(map[int]Utilisateur)}

	mux := http.NewServeMux()
	mux.HandleFunc("GET /api/users/{id}", api.handleObtenirUser)
	mux.HandleFunc("POST /api/users", api.handleCreerUser)

	srv := &http.Server{
		Addr:              ":8080",
		Handler:           middlewareLogging(middlewareCORS(mux)),
		ReadHeaderTimeout: 5 * time.Second,  // Protège contre Slowloris
		ReadTimeout:       10 * time.Second, // Lecture complète de la requête
		WriteTimeout:      15 * time.Second, // Écriture de la réponse
		IdleTimeout:       60 * time.Second, // Connexions Keep-Alive au repos
	}

	// Contexte automatiquement annulé sur SIGINT (Ctrl+C) ou SIGTERM (Docker/systemd)
	ctx, stop := signal.NotifyContext(context.Background(), syscall.SIGINT, syscall.SIGTERM)
	defer stop()

	// Démarrage du serveur dans une goroutine dédiée
	go func() {
		slog.Info("serveur démarré", "addr", srv.Addr)
		if err := srv.ListenAndServe(); err != nil && !errors.Is(err, http.ErrServerClosed) {
			slog.Error("erreur fatale serveur", "err", err)
		}
	}()

	// Attente du signal d'arrêt
	<-ctx.Done()
	slog.Info("arrêt propre en cours...")

	// On laisse 10 secondes max aux requêtes en cours pour se terminer
	ctxShutdown, cancel := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancel()
	if err := srv.Shutdown(ctxShutdown); err != nil {
		slog.Error("arrêt forcé", "err", err)
	}
	slog.Info("serveur arrêté proprement.")
}
```

---

## 🔗 Liens connexes

- [[00 - Index Go|Index Go]]
- [[00 - Accueil]]
- [[Go - Connexion Base de Données (database-sql et pgx)]]
- [[Go - Concurrence (Goroutines, Channels) et Tests]]
- [[JSON - Sérialisation Multi-Langages et API REST]]
- [[Rust - Connexion Base de Données et API Web (SQLx et Axum)]]

> [!nav] Continuer la lecture
> [[Go - Connexion Base de Données (database-sql et pgx)|← Base de Données]] [[00 - Index Go|Index Go]] [[00 - Accueil|Accueil]] [[Go - Concurrence (Goroutines, Channels) et Tests|Concurrence & Tests →]]
