---
langage: Ruby
categorie: Structures de données
niveau: Fondamental
tags:
  - ruby
  - collections
  - tableaux
  - hash
  - enumerable
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[04 - Ruby - Méthodes|← Méthodes]] [[06 - Ruby - Blocs et Procs|Blocs et Procs →]]

# Ruby — Collections

> [!info] Pourquoi du comment
> Ruby brille par la richesse de ses collections (`Array`, `Hash`, `Range`, `Set`) qui incluent toutes le module **`Enumerable`**. Cela permet d'enchaîner filtres, transformations et agrégations en quelques lignes très lisibles.

---

## 1. Tableaux (`Array`)

```ruby
notes = [12, 18, 9, 15]

notes[0]          # => 12 (premier)
notes[-1]         # => 15 (dernier ; aussi notes.first / notes.last)
notes[1..2]       # => [18, 9] (slicing)
notes << 14       # Ajoute 14 à la fin (alias très utilisé de .push)
notes.pop         # Retire et renvoie le dernier élément
notes.include?(18) # => true
notes.sort        # => [9, 12, 15, 18] (nouveau tableau trié)
notes.uniq        # Supprime les doublons
notes.compact     # Supprime tous les `nil`

# Raccourcis pratiques pour créer des tableaux de mots ou de symboles
mots     = %w[ruby python php] # => ["ruby", "python", "php"]
symboles = %i[get post delete] # => [:get, :post, :delete]
```

---

## 2. Dictionnaires (`Hash`)

En Ruby moderne, on utilise la syntaxe compacte avec des clés **`Symbol`** (`cle: valeur`) :

```ruby
etudiant = {
  nom: "Lovelace",
  prenom: "Ada",
  notes: [17, 19, 16]
}

etudiant[:nom]                # => "Lovelace"
etudiant[:ville]              # => nil (pas d'erreur si la clé manque)
etudiant.fetch(:ville, "N/A") # => "N/A" (ou lève KeyError sans valeur par défaut)
etudiant[:classe] = "2SIO"    # Ajout / modification
etudiant.key?(:nom)           # => true

# Fusion non destructive (retourne un nouveau Hash)
complet = etudiant.merge(actif: true)

# Parcours clé / valeur
etudiant.each { |cle, valeur| puts "#{cle} => #{valeur}" }
```

---

## 3. Intervalles (`Range`) et Ensembles (`Set`)

```ruby
# Range : .. inclut la borne finale, ... l'exclut
(1..5).to_a    # => [1, 2, 3, 4, 5]
(1...5).to_a   # => [1, 2, 3, 4]
('a'..'e').to_a # => ["a", "b", "c", "d", "e"]

# Set : éléments uniques avec recherche O(1) (natif depuis Ruby 3.2)
droits = Set[:lecture, :ecriture, :lecture] # => #<Set: {:lecture, :ecriture}>
```

---

## 4. La puissance d'`Enumerable` (`map`, `select`, `reject`, `reduce`)

```ruby
produits = [
  { nom: "Clavier", prix: 45, stock: 10 },
  { nom: "Écran",   prix: 220, stock: 0 },
  { nom: "Souris",  prix: 30, stock: 5 }
]

# select (filter) : garder selon une condition (inverse : reject)
en_stock = produits.select { |p| p[:stock] > 0 }

# map : transformer chaque élément
noms = en_stock.map { |p| p[:nom].upcase } # => ["CLAVIER", "SOURIS"]

# reduce (inject) : agréger en une seule valeur
valeur_stock = en_stock.reduce(0) { |acc, p| acc + p[:prix] * p[:stock] } # => 600
# Encore plus court avec .sum :
valeur_stock = en_stock.sum { |p| p[:prix] * p[:stock] }

# Raccourci &:methode (Symbol#to_proc)
["ruby", "go", "rust"].map(&:upcase) # => ["RUBY", "GO", "RUST"]

# Prédicats utiles : any?, all?, none?, find, group_by, tally
[12, 15, 8].any? { |n| n < 10 }      # => true
%w[a b a c a].tally                  # => {"a"=>3, "b"=>1, "c"=>1}
```

---

> [!nav] Continuer la lecture
> [[04 - Ruby - Méthodes|← Méthodes]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[06 - Ruby - Blocs et Procs|Blocs et Procs →]]
