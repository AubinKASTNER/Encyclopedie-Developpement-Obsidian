---
langage: Rust
categorie: Concurrence & Avancé
niveau: Avancé
tags:
  - rust
  - concurrence
  - threads
  - mpsc
  - mutex
  - arc
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[10 - Rust - Axum|← Axum]] [[12 - Rust - Async|Async →]]

# 🦀 Rust — Concurrence et Multithreading

> [!info] Pourquoi du comment
> Dans beaucoup de langages, la programmation multithread est redoutée à cause des *data races* : deux threads qui modifient la même variable en même temps et corrompent les données de façon aléatoire.
>
> Rust appelle son approche la ***Fearless Concurrency*** (concurrence sans peur) : les mêmes règles d'Ownership et de Borrowing qui protègent ta mémoire sur un seul thread empêchent **à la compilation** toute *data race* entre threads !

---

## 1. Lancer un thread avec `std::thread::spawn` et `move`

```rust
use std::thread;

fn main() {
    let message = String::from("Travail en arrière-plan");

    // `move` transfère la propriété de `message` dans le nouveau thread
    let handle = thread::spawn(move || {
        println!("Thread secondaire : {message}");
        42
    });

    // Attendre la fin du thread et récupérer son résultat
    let resultat = handle.join().expect("Le thread a paniqué");
    println!("Résultat reçu : {resultat}");
}
```

---

## 2. Communication par canaux (`std::sync::mpsc`)

`mpsc` signifie *Multiple Producer, Single Consumer*. Un thread envoie des données (en transférant leur propriété !) et le consommateur les reçoit sans aucun verrou manuel.

```rust
use std::sync::mpsc;
use std::thread;

fn main() {
    let (tx, rx) = mpsc::channel();

    thread::spawn(move || {
        for msg in ["Tâche 1", "Tâche 2", "Tâche 3"] {
            tx.send(String::from(msg)).unwrap();
        }
    });

    for recu in rx {
        println!("Reçu : {recu}");
    }
}
```

---

## 3. Partager un état mutable : le duo `Arc<Mutex<T>>`

Pour modifier une donnée depuis plusieurs threads :
- **`Mutex<T>`** garantit qu'un seul thread à la fois accède à `T` (le verrou se libère automatiquement à la sortie du scope !).
- **`Arc<T>`** (*Atomic Reference Counted*) permet à plusieurs threads de partager la propriété du `Mutex`.

```rust
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let compteur = Arc::new(Mutex::new(0));
    let mut handles = vec![];

    for _ in 0..5 {
        let compteur_clone = Arc::clone(&compteur);
        handles.push(thread::spawn(move || {
            let mut valeur = compteur_clone.lock().unwrap();
            *valeur += 1;
        })); // Le verrou MutexGuard est libéré automatiquement ici !
    }

    for h in handles {
        h.join().unwrap();
    }
    println!("Compteur final : {}", *compteur.lock().unwrap()); // Toujours 5 !
}
```

> [!info] Les traits marqueurs `Send` et `Sync`
> Rust vérifie la sûreté multithread grâce à deux traits automatiques :
> - **`Send`** : un type peut être *transféré* d'un thread à un autre.
> - **`Sync`** : un type peut être *référencé* (`&T`) par plusieurs threads simultanément.
>
> Si tu essaies de passer un `Rc<T>` (non atomique) dans un thread, le compilateur refuse immédiatement car `Rc<T>` n'implémente pas `Send` et te suggère `Arc<T>`.

---

> [!nav] Continuer la lecture
> [[10 - Rust - Axum|← Axum]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[12 - Rust - Async|Async →]]
