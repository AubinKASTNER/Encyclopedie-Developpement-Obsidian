---
langage: Ruby
categorie: POO
niveau: Intermédiaire
tags:
  - ruby
  - heritage
  - modules
  - mixins
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[07 - Ruby - Classes|← Classes]] [[09 - Ruby - Exceptions et Fichiers|Exceptions et Fichiers →]]

# Ruby — Modules et Héritage

> [!info] Pourquoi du comment
> Ruby n'autorise que l'**héritage simple** (`class Fille < Mere`), mais compense brillamment par les **Modules** : ils servent à la fois d'**espaces de noms** (*namespaces*) et de **Mixins** pour partager des comportements entre classes sans héritage multiple complexe.

---

## 1. Héritage simple (`<`) et `super`

```ruby
class Vehicule
  attr_reader :marque

  def initialize(marque)
    @marque = marque
  end

  def decrire
    "Véhicule #{@marque}"
  end
end

class Voiture < Vehicule
  def initialize(marque, portes)
    super(marque) # Appelle Vehicule#initialize
    @portes = portes
  end

  def decrire
    "#{super} (#{@portes} portes)" # super appelle Vehicule#decrire
  end
end

puts Voiture.new("Peugeot", 5).decrire # => Véhicule Peugeot (5 portes)
```

> [!warning] Subtilité de `super` vs `super()`
> En Ruby, `super` **sans parenthèses** transfère automatiquement **tous** les arguments de la méthode courante à la méthode parente ! Si la méthode parente ne prend aucun argument, écris explicitement **`super()`**.

---

## 2. Les Modules : Namespaces (`::`) et Mixins (`include` / `extend`)

Un **`module`** ressemble à une classe, mais **ne peut pas être instancié** (pas de `.new`).

### Rôle 1 : Espace de noms (*Namespace*)
Évite les collisions de noms entre bibliothèques :
```ruby
module Paiement
  class Facture
    def payer = "Facture payée"
  end
end

f = Paiement::Facture.new
```

### Rôle 2 : Mixin (`include`, `extend`, `prepend`)

| Mot-clé | Effet sur la classe |
| :--- | :--- |
| **`include Mod`** | Ajoute les méthodes du module comme **méthodes d'instance** |
| **`extend Mod`** | Ajoute les méthodes du module comme **méthodes de classe** (`static`) |
| **`prepend Mod`** | Ajoute les méthodes d'instance **avant** la classe dans la chaîne d'ancêtres (utile pour décorer/logger) |

```ruby
module Horodatable
  def horodater
    "#{self} [#{Time.now.strftime('%H:%M:%S')}]"
  end
end

class Tache
  include Horodatable
  include Comparable # Fournit <, <=, ==, >=, >, between? dès qu'on définit <=> !

  attr_reader :titre, :priorite

  def initialize(titre, priorite)
    @titre = titre
    @priorite = priorite
  end

  # Opérateur "spaceship" (<=>) requis par Comparable
  def <=>(autre)
    @priorite <=> autre.priorite
  end

  def to_s = @titre
end

t1 = Tache.new("Corriger bug", 1)
t2 = Tache.new("Documenter", 3)
puts t1.horodater # => Corriger bug [13:25:00]
puts t1 < t2      # => true (grâce au mixin Comparable !)
```

*(Tu peux inspecter l'ordre exact de résolution des méthodes d'une classe avec `Tache.ancestors`.)*

---

> [!nav] Continuer la lecture
> [[07 - Ruby - Classes|← Classes]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[09 - Ruby - Exceptions et Fichiers|Exceptions et Fichiers →]]
