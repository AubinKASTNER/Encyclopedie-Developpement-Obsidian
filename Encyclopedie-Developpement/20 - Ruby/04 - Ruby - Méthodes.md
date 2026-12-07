---
langage: Ruby
categorie: Fondamentaux
niveau: Fondamental
tags:
  - ruby
  - methodes
  - fonctions
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[03 - Ruby - Boucles|← Boucles]] [[05 - Ruby - Collections|Collections →]]

# Ruby — Méthodes

> [!info] Pourquoi du comment
> En Ruby, toute fonction est en réalité une **méthode** rattachée à un objet (même au niveau global, elle appartient à `main`). Ruby se distingue par son **retour implicite** (la dernière expression évaluée est automatiquement retournée), ses **paramètres nommés** très lisibles et ses conventions de nommage expressives (`?` et `!`).

---

## 1. Définir une méthode et retour implicite

```ruby
# La dernière expression évaluée est retournée automatiquement (pas besoin de "return")
def calculer_ttc(prix_ht, taux = 0.20)
  (prix_ht * (1 + taux)).round(2)
end

puts calculer_ttc(100)       # => 120.0
puts calculer_ttc(100, 0.055) # => 105.5

# On utilise "return" uniquement pour sortir tôt (clause de garde)
def diviser(a, b)
  return nil if b == 0

  a.to_f / b
end

# Syntaxe condensée sur une ligne (Ruby 3.0+ : endless method)
def doubler(x) = x * 2
```

---

## 2. Paramètres nommés (*keyword arguments*) et Splat (`*`, `**`)

Les **paramètres nommés** rendent les appels auto-documentés et indépendants de l'ordre :

```ruby
# Paramètre nommé obligatoire (nom:) vs optionnel (role: :etudiant)
def creer_compte(nom:, email:, role: :etudiant)
  { nom: nom, email: email, role: role }
end

compte = creer_compte(email: "ada@sio.fr", nom: "Ada")
# => { nom: "Ada", email: "ada@sio.fr", role: :etudiant }

# *args capture un nombre variable d'arguments positionnels (Array)
def moyenne(*notes)
  return 0.0 if notes.empty?

  notes.sum.to_f / notes.size
end

puts moyenne(14, 16, 12.5) # => 14.166...

# **options capture des arguments nommés supplémentaires (Hash)
def log(message, **meta)
  puts "[INFO] #{message} | #{meta}"
end
```

---

## 3. Conventions de nommage Ruby : `?` et `!`

Ruby autorise les caractères `?` et `!` à la fin des noms de méthodes pour communiquer leur intention au premier coup d'œil :

| Suffixe | Convention officielle | Exemples |
| :--- | :--- | :--- |
| **`?`** | **Prédicat** : retourne un booléen (`true` ou `false`) | `even?`, `empty?`, `nil?`, `include?`, `majeur?` |
| **`!`** | **Méthode « bang »** : version **dangereuse** (modifie l'objet **en place** ou lève une exception en cas d'échec) | `sort!` vs `sort`, `upcase!` vs `upcase`, `save!` (Rails) |

```ruby
def majeur?(age)
  age >= 18
end

nom = "ruby"
nom.upcase   # => "RUBY" (retourne une nouvelle chaîne, `nom` vaut toujours "ruby")
nom.upcase!  # => "RUBY" (modifie `nom` EN PLACE !)
```

> [!warning] Point de vigilance — `upcase!` renvoie `nil` si rien n'a changé !
> Si `nom` vaut déjà `"RUBY"`, `nom.upcase!` renvoie `nil` (et non `"RUBY"`). Ne chaîne donc jamais une méthode bang comme `texte.strip!.upcase!` : préfère `texte.strip.upcase`.

---

> [!nav] Continuer la lecture
> [[03 - Ruby - Boucles|← Boucles]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[05 - Ruby - Collections|Collections →]]
