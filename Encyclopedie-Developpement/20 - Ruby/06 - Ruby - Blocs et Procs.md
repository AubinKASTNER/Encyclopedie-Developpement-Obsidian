---
langage: Ruby
categorie: Paradigme Fonctionnel
niveau: Intermédiaire
tags:
  - ruby
  - blocs
  - procs
  - lambdas
  - closures
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[05 - Ruby - Collections|← Collections]] [[07 - Ruby - Classes|Classes →]]

# Ruby — Blocs, Procs et Lambdas

> [!info] Pourquoi du comment
> Les **blocs** sont la signature stylistique de Ruby : n'importe quelle méthode peut accepter un morceau de code anonyme passé entre `{ ... }` ou `do ... end` et l'exécuter via **`yield`**. Pour stocker ce code dans une variable ou le passer entre méthodes, Ruby propose les **`Proc`** et les **`lambda`**.

---

## 1. Blocs (`{}` vs `do ... end`) et `yield`

- **Convention Ruby** : `{ |x| ... }` pour une seule ligne ; `do |x| ... end` pour plusieurs lignes.
- Une méthode appelle le bloc qui lui est passé avec **`yield`** (et vérifie sa présence avec `block_given?`).

```ruby
def chronometrer
  debut = Time.now
  resultat = yield if block_given?
  duree = ((Time.now - debut) * 1000).round(2)
  puts "Exécuté en #{duree} ms"
  resultat
end

chronometrer do
  (1..100_000).sum
end

# yield peut aussi transmettre des arguments au bloc
def repeter(n)
  n.times { |i| yield(i + 1) }
end

repeter(3) { |num| puts "Étape #{num}" }
```

### Capturer un bloc explicitement avec `&block`
```ruby
def executer_plus_tard(&block)
  block.call("Ruby") if block
end

executer_plus_tard { |lang| puts "Bonjour #{lang} !" }
```

---

## 2. `Proc` vs `lambda` (`->`)

Un bloc n'est pas un objet autonome. Pour le stocker dans une variable, on utilise une **`lambda`** (recommandée par défaut) ou un **`Proc`**.

```ruby
# Lambda moderne ("stabby lambda" ->)
carre = ->(x) { x * x }
puts carre.call(5) # => 25

# Proc
saluer = Proc.new { |nom| puts "Salut #{nom} !" }
saluer.call("Ada")
```

### Les 2 différences clés entre `lambda` et `Proc`

| Comportement | **`lambda` (`->`)** *(recommandé)* | **`Proc.new`** |
| :--- | :--- | :--- |
| **Nombre d'arguments** | **Strict** : lève `ArgumentError` si mauvais nombre | **Souple** : ignore les arguments en trop, met `nil` aux manquants |
| **Mot-clé `return`** | Sort **uniquement de la lambda** | Sort de la **méthode englobante** ! |

```ruby
def test_lambda
  f = -> { return "depuis lambda" }
  f.call
  "fin de la méthode" # ✅ Cette ligne est atteinte !
end

def test_proc
  p = Proc.new { return "depuis proc" }
  p.call
  "fin de la méthode" # ❌ Jamais atteint : return a quitté test_proc !
end

puts test_lambda # => "fin de la méthode"
puts test_proc   # => "depuis proc"
```

---

## 3. Closures (fermetures)

Les blocs, Procs et lambdas sont des **closures** : ils capturent les variables locales de leur contexte de création.

```ruby
def creer_multiplicateur(facteur)
  ->(n) { n * facteur }
end

tripler = creer_multiplicateur(3)
puts tripler.call(10) # => 30
```

---

> [!nav] Continuer la lecture
> [[05 - Ruby - Collections|← Collections]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[07 - Ruby - Classes|Classes →]]
