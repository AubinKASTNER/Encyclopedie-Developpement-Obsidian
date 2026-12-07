---
langage: Ruby
categorie: POO
niveau: Intermédiaire
tags:
  - ruby
  - poo
  - classes
  - encapsulation
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[06 - Ruby - Blocs et Procs|← Blocs et Procs]] [[08 - Ruby - Modules et Héritage|Modules et Héritage →]]

# Ruby — Classes

> [!info] Pourquoi du comment
> Ruby étant purement orienté objet, la création de classes y est particulièrement concise : pas de getters/setters verbeux à écrire à la main grâce à **`attr_accessor`**, un constructeur nommé **`initialize`**, et un contrôle précis de la visibilité (`public`, `private`, `protected`).

---

## 1. Anatomie d'une classe Ruby

```ruby
class CompteBancaire
  # Génère automatiquement les getters/setters !
  attr_reader :titulaire, :solde # Lecture seule depuis l'extérieur
  attr_accessor :decouvert_max   # Lecture + écriture (getter + setter)

  # Constructeur (appelé automatiquement par CompteBancaire.new(...))
  def initialize(titulaire, solde_initial = 0.0)
    @titulaire = titulaire       # Variable d'instance (toujours privée par défaut !)
    @solde = solde_initial.to_f
    @decouvert_max = 0.0
  end

  # Méthode d'instance
  def deposer(montant)
    raise ArgumentError, "Montant positif requis" unless montant > 0

    @solde += montant
  end

  def retirer(montant)
    return false if montant <= 0 || (@solde - montant) < -@decouvert_max

    @solde -= montant
    true
  end

  # Équivalent de ToString() (C#) / __str__ (Python)
  def to_s
    "Compte de #{@titulaire} : #{@solde.round(2)} €"
  end

  # Méthode de classe (équivalent de static) avec `self.`
  def self.devise
    "EUR"
  end

  private # Toutes les méthodes ci-dessous sont privées

  def journaliser(action)
    puts "[LOG] #{@titulaire} : #{action}"
  end
end

compte = CompteBancaire.new("Ada", 500)
compte.deposer(150)
puts compte                   # => Compte de Ada : 650.0 €
puts CompteBancaire.devise    # => EUR
```

---

## 2. `attr_reader`, `attr_writer`, `attr_accessor`

En Ruby, les variables d'instance `@nom` ne sont **jamais** directement accessibles de l'extérieur : on passe toujours par des méthodes d'accès générées par ces 3 macros :

| Macro | Génère | Usage |
| :--- | :--- | :--- |
| `attr_reader :x` | `def x; @x; end` | Lecture seule (ex. `@solde`, `@id`) |
| `attr_writer :x` | `def x=(val); @x = val; end` | Écriture seule (rare) |
| `attr_accessor :x` | Getter **et** Setter | Attribut librement modifiable |

Tu peux aussi écrire un **setter personnalisé** avec validation :
```ruby
def email=(valeur)
  raise ArgumentError, "Email invalide" unless valeur.include?("@")

  @email = valeur.strip.downcase
end
```

---

## 3. `Data.define` (Objets de valeur immuables — Ruby 3.2+)

Équivalent moderne du `record` (C#) ou `@dataclass(frozen=True)` (Python) :

```ruby
Point = Data.define(:x, :y)
p1 = Point.new(x: 10, y: 20)
p2 = Point.new(x: 10, y: 20)

puts p1 == p2 # => true (égalité par valeur)
# p1.x = 5    # ❌ NoMethodError : objet immuable !
```

---

> [!nav] Continuer la lecture
> [[06 - Ruby - Blocs et Procs|← Blocs et Procs]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[08 - Ruby - Modules et Héritage|Modules et Héritage →]]
