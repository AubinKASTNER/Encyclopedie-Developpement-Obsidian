---
langage: Rust
categorie: Abstraction & Collections
niveau: Intermédiaire
tags:
  - rust
  - traits
  - generiques
  - polymorphisme
projets_bts: []
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Rust|Index Rust]] [[00 - Index par Catégorie|Catégories]] · [[06 - Rust - Erreurs|← Erreurs]] [[08 - Rust - Collections|Collections →]]

# 🦀 Rust — Traits et Génériques

> [!info] Pourquoi du comment
> Sans héritage de classes, comment Rust permet-il d'écrire du code réutilisable, polymorphe et expressif sans sacrifier les performances ?
>
> Sa réponse tient en deux mécanismes complémentaires : les **Génériques** (`<T>`) compilés par monomorphisation, et les **Traits** (sortes d'interfaces surpuissantes héritées de Haskell et C#) utilisables en dispatch statique ou dynamique.

---

## 1. Génériques (`<T>`) : zéro duplication, zéro surcoût

Comme les génériques de [[00 - Index C♯|C#]] ou les templates de [[00 - Index C++|C++]], les génériques permettent d'écrire une fonction ou une structure valable pour plusieurs types.

À la compilation, Rust effectue une **monomorphisation** : il génère une version machine spécialisée pour chaque type concret utilisé (`i32`, `f64`, etc.). Résultat : **aucun coût à l'exécution**.

```rust
// T doit implémenter PartialOrd pour pouvoir comparer avec `>`
fn maximum<T: PartialOrd>(tranche: &[T]) -> Option<&T> {
    let mut plus_grand = tranche.first()?;
    for element in tranche {
        if element > plus_grand {
            plus_grand = element;
        }
    }
    Some(plus_grand)
}

fn main() {
    let entiers = [4, 19, 7, 42, 12];
    let mots = ["go", "rust", "python"];
    println!("Max entier : {:?}", maximum(&entiers)); // Some(42)
    println!("Max mot : {:?}", maximum(&mots));       // Some("rust")
}
```

---

## 2. Les Traits : le polymorphisme à la Rust

Un **Trait** définit un comportement partagé par plusieurs types (très proche d'une `interface` en [[00 - Index C♯|C#]]). Particularité puissante : tu peux implémenter tes propres traits sur des types existants (même `i32` ou `String`), et fournir des méthodes par défaut.

```rust
trait Facturable {
    fn montant_ht(&self) -> f64;

    // Implémentation par défaut réutilisable par tous les types
    fn montant_ttc(&self, taux_tva: f64) -> f64 {
        self.montant_ht() * (1.0 + taux_tva)
    }
}

struct Produit {
    nom: String,
    prix: f64,
}

struct Abonnement {
    mois: u32,
    tarif_mensuel: f64,
}

impl Facturable for Produit {
    fn montant_ht(&self) -> f64 {
        self.prix
    }
}

impl Facturable for Abonnement {
    fn montant_ht(&self) -> f64 {
        f64::from(self.mois) * self.tarif_mensuel
    }
}
```

---

## 3. Dispatch statique (`impl Trait` / `where`) vs Dispatch dynamique (`Box<dyn Trait>`)

```rust
// 1. Dispatch STATIQUE (recommandé par défaut) : résolu à la compilation, ultra rapide
fn imprimer_facture(element: &impl Facturable) {
    println!("Total TTC : {:.2} €", element.montant_ttc(0.20));
}

// Syntaxe `where` pour des contraintes lisibles quand il y a plusieurs traits
fn afficher_et_facturer<T>(item: &T)
where
    T: Facturable + std::fmt::Debug,
{
    println!("{item:?} -> {:.2} €", item.montant_ttc(0.20));
}

// 2. Dispatch DYNAMIQUE (`dyn Trait`) : indispensable pour stocker des types
// différents dans une MÊME collection (vtable à l'exécution, comme en C#/C++)
fn total_panier(panier: &[Box<dyn Facturable>]) -> f64 {
    panier.iter().map(|item| item.montant_ttc(0.20)).sum()
}
```

> [!info] Quand utiliser `impl Trait` vs `dyn Trait` ?
> - **`impl Trait` / `<T: Trait>`** : choix par défaut. Zéro coût d'indirection, *inlining* maximal.
> - **`Box<dyn Trait>` ou `&dyn Trait`** : quand tu as besoin d'une liste hétérogène (ex. un panier contenant à la fois des `Produit` et des `Abonnement`) ou d'un système de plugins.

---

> [!nav] Continuer la lecture
> [[06 - Rust - Erreurs|← Erreurs]] [[00 - Index Rust|Index Rust]] [[00 - Accueil|Accueil]] [[08 - Rust - Collections|Collections →]]
