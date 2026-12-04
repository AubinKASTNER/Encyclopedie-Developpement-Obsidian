---
langage: Rust
categorie: Concurrence & Avancé
niveau: Avancé
tags:
  - rust
  - async
  - tokio
  - smart-pointers
  - macros
  - unsafe
  - tests
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[11 - Rust - Concurrence|← Concurrence]]

# 🦀 Rust — Asynchrone (Tokio) et Concepts Avancés

> [!info] Pourquoi du comment
> Les threads OS sont parfaits pour les calculs lourds (CPU-bound), mais coûteux pour gérer 10 000 connexions réseau en attente (IO-bound). C'est le rôle de la programmation asynchrone avec **Tokio**, complétée par les pointeurs intelligents, les macros, `unsafe` et les tests unitaires intégrés.

---

## 1. Programmation asynchrone : `async`/`await` et Tokio

Une fonction `async fn` ne s'exécute pas immédiatement : elle retourne une **`Future`** paresseuse qui progresse uniquement quand on l'attend avec `.await`.

```rust
use tokio::time::{sleep, Duration};

async fn requete_api(nom: &str, delai_ms: u64) -> String {
    sleep(Duration::from_millis(delai_ms)).await;
    format!("Réponse de {nom}")
}

#[tokio::main]
async fn main() {
    // 1. Exécuter plusieurs tâches en parallèle et attendre TOUTES les réponses
    let (r1, r2) = tokio::join!(
        requete_api("Service Utilisateurs", 120),
        requete_api("Service Commandes", 80),
    );
    println!("{r1} | {r2}");

    // 2. Lancer une tâche asynchrone indépendante en arrière-plan
    let tache = tokio::spawn(async {
        requete_api("Cache", 50).await
    });
    println!("Spawn : {}", tache.await.unwrap());

    // 3. `tokio::select!` : réagir à la PREMIÈRE tâche terminée (idéal pour un timeout !)
    tokio::select! {
        res = requete_api("API lente", 500) => println!("Succès : {res}"),
        _ = sleep(Duration::from_millis(200)) => println!("Timeout dépassé !"),
    }
}
```

> [!warning] Ne bloque jamais un thread Tokio !
> Dans une fonction `async`, n'utilise jamais `std::thread::sleep` ni de longs calculs synchrones directement : cela bloquerait d'autres tâches sur le même worker. Utilise `tokio::time::sleep` ou `tokio::task::spawn_blocking` pour le code bloquant.

---

## 2. Pointeurs intelligents : `Box<T>`, `Rc<T>` et `RefCell<T>`

Quand les règles de propriété standard ne suffisent pas (types récursifs, graphe, partage sur un seul thread), Rust propose des pointeurs intelligents sûrs :

| Pointeur | Usage principal | Thread-safe ? |
| :--- | :--- | :--- |
| **`Box<T>`** | Alloue `T` sur le tas avec propriété unique (indispensable pour un type récursif comme une liste chaînée ou `Box<dyn Trait>`) | Oui (si `T: Send`) |
| **`Rc<T>`** | Propriété partagée sur **un seul thread** via compteur de références | Non (utiliser `Arc<T>` en multithread) |
| **`RefCell<T>`** | **Mutabilité intérieure** : déplace la vérification du Borrow Checker de la compilation à l'exécution (mono-thread) | Non (utiliser `Mutex<T>` en multithread) |

```rust
// Sans Box<T>, un type récursif aurait une taille infinie à la compilation !
enum Liste {
    Noeud(i32, Box<Liste>),
    Fin,
}
```

---

## 3. Aperçu des Macros (`macro_rules!`) et du bloc `unsafe`

### Macros déclaratives (`macro_rules!`)

Les macros génèrent du code Rust *avant* la compilation (métaprogrammation). Elles permettent par exemple un nombre variable d'arguments comme `println!` ou `vec!`.

```rust
macro_rules! creer_vecteur {
    ( $( $x:expr ),* ) => {
        {
            let mut v = Vec::new();
            $( v.push($x); )*
            v
        }
    };
}

fn main() {
    let nombres = creer_vecteur![1, 2, 3];
    println!("{nombres:?}");
}
```

### Le mot-clé `unsafe` : une trappe de secours contrôlée

Rust autorise à lever **uniquement 5 restrictions** dans un bloc `unsafe { ... }` (déréférencer un pointeur brut `*const T`, appeler une fonction C via FFI, etc.). Il ne désactive **pas** le Borrow Checker ! Il sert à encapsuler du code bas niveau derrière une API publique 100 % sûre.

---

## 4. Tests unitaires intégrés (`cargo test`)

En Rust, le framework de tests est **intégré nativement** : pas besoin d'installer xUnit, pytest ou PHPUnit. Les tests unitaires vivent directement à la fin du fichier qu'ils testent, dans un module `#[cfg(test)]` qui n'est **pas compilé** dans le binaire final.

```rust
pub fn addition(a: i32, b: i32) -> i32 {
    a + b
}

pub fn diviser(a: i32, b: i32) -> Result<i32, String> {
    if b == 0 {
        return Err(String::from("Division par zéro"));
    }
    Ok(a / b)
}

#[cfg(test)]
mod tests {
    use super::*; // Importe les fonctions du module parent (même privées !)

    #[test]
    fn test_addition() {
        assert_eq!(addition(2, 3), 5);
        assert_ne!(addition(2, 2), 5);
    }

    #[test]
    fn test_division_par_zero() {
        assert!(diviser(10, 0).is_err());
        assert_eq!(diviser(10, 2), Ok(5));
    }
}
```

Exécute toute ta suite de tests avec une seule commande :

```bash
cargo test
```

> [!tip] Tests de documentation (*doctests*)
> Les exemples de code écrits dans les commentaires `///` de ta documentation Rust sont **automatiquement compilés et exécutés** par `cargo test`. Ta documentation ne peut jamais devenir obsolète !

---

> [!nav] Continuer la lecture
> [[11 - Rust - Concurrence|← Concurrence]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]]
