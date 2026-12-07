---
langage: Ruby
categorie: Fondamentaux
niveau: Fondamental
tags:
  - ruby
  - bases
  - variables
  - symboles
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[02 - Ruby - Conditions|Conditions →]]

# Ruby — Bases

> [!info] Pourquoi du comment
> En Ruby, **absolument tout est un objet** — y compris les nombres (`5.even?`), les booléens (`true.class`) et `nil`. La syntaxe élimine les points-virgules et les accolades superflues pour rester lisible comme de l'anglais, tout en offrant un interpréteur interactif (`irb`) idéal pour expérimenter.

---

## 1. Lancer Ruby et afficher / lire en console

```bash
ruby -v          # Vérifier la version (ex: ruby 3.3.x)
ruby script.rb   # Exécuter un fichier
irb              # Interactive Ruby (console REPL pour tester en direct)
```

```ruby
# puts ajoute un retour à la ligne ; print n'en ajoute pas ; p affiche la représentation brute (debug)
puts "Bonjour Ruby !"
print "Ton prénom : "
prenom = gets.chomp # gets lit la ligne + '\n', .chomp retire le '\n' final

puts "Bienvenue #{prenom} !"
p [1, "deux", nil]  # Utile en debug : affiche [1, "deux", nil]
```

---

## 2. Variables, constantes et types essentiels

Ruby est **dynamiquement typé** mais **fortement typé** (pas de conversion implicite silencieuse entre `String` et `Integer` : `"5" + 2` lève `TypeError`).

| Convention | Portée | Exemple |
| :--- | :--- | :--- |
| `snake_case` | Variable locale | `age = 20` |
| `MAJUSCULES` | Constante (avertissement si modifiée) | `TAUX_TVA = 0.20` |
| `@variable` | Variable d'instance (dans une classe) | `@nom = "Ada"` |
| `@@variable` | Variable de classe (partagée) | `@@compteur = 0` |
| `$variable` | Variable globale *(à éviter)* | `$debug = false` |

```ruby
entier   = 42              # Integer (précision arbitraire)
flottant = 19.99           # Float
actif    = true            # TrueClass / FalseClass
vide     = nil             # NilClass (absence de valeur)
texte    = "BTS SIO"       # String (guillemets doubles = interpolation active)
brut     = 'Pas #{interp}' # String (guillemets simples = texte littéral)
statut   = :en_cours       # Symbol (identifiant immuable ultra-léger en mémoire)
```

### Guillemets simples vs doubles & Interpolation `#{}`
- **`"..."`** : interprète `#{expression}` et les séquences d'échappement (`\n`, `\t`).
- **`'...'`** : texte brut, aucune interpolation.

```ruby
prix_ht = 50
puts "Prix TTC : #{(prix_ht * 1.2).round(2)} €" # Prix TTC : 60.0 €
```

### `String` vs `Symbol` (`:nom`)
Un **`Symbol`** (`:admin`, `:ok`, `:en_cours`) est une étiquette **immuable** stockée **une seule fois en mémoire** : deux `:admin` pointent exactement sur le même objet (comparaison ultra-rapide par identifiant). On les utilise partout comme **clés de `Hash`** et noms d'options.

```ruby
"ruby".object_id == "ruby".object_id # => false (2 objets différents en mémoire)
:ruby.object_id  == :ruby.object_id  # => true  (1 seul objet partagé)
```

---

## 3. Conversions explicites

```ruby
"42".to_i      # => 42   (Integer)
"3.14".to_f    # => 3.14 (Float)
42.to_s        # => "42" (String)
"admin".to_sym # => :admin (Symbol)
:admin.to_s    # => "admin"
```

> [!warning] Point de vigilance — `"abc".to_i` vaut `0` !
> `"abc".to_i` ne lève **pas** d'erreur : il renvoie silencieusement `0`. Pour une conversion stricte qui lève `ArgumentError` si la chaîne est invalide, utilise **`Integer("42")`** ou **`Float("3.14")`**.

---

> [!nav] Continuer la lecture
> [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[02 - Ruby - Conditions|Conditions →]]
