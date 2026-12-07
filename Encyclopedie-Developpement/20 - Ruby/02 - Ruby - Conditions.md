---
langage: Ruby
categorie: Fondamentaux
niveau: Fondamental
tags:
  - ruby
  - conditions
  - pattern-matching
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[01 - Ruby - Bases|← Bases]] [[03 - Ruby - Boucles|Boucles →]]

# Ruby — Conditions

> [!info] Pourquoi du comment
> Ruby rend les branchements particulièrement expressifs : en plus du classique `if / elsif / else`, il propose **`unless`** (*« sauf si »*), les **modificateurs en fin de ligne** et un **`case`** surpuissant capable de filtrer par intervalles, classes ou **pattern matching** (Ruby 3+).

---

## 1. *Truthiness* : une règle d'or unique !

Contrairement à Python, PHP ou JavaScript, la règle de vérité en Ruby est **ultra-simple** :
- **Seuls `false` et `nil` sont faux (*falsy*)**.
- **TOUT le reste est vrai (*truthy*)** — y compris `0`, `""` (chaîne vide) et `[]` (tableau vide) !

> [!warning] Piège classique venant de Python / JS / PHP
> En Ruby, `if 0` et `if ""` sont **VRAIS** ! Pour tester si une chaîne ou une collection est vide, utilise toujours `.empty?` (ou `.nil?`).

---

## 2. `if / elsif / else`, `unless` et modificateurs inline

```ruby
note = 15

# Attention à l'orthographe : "elsif" (sans 'e' !)
if note >= 16
  mention = "Très bien"
elsif note >= 10
  mention = "Validé"
else
  mention = "À retravailler"
end

# Opérateur ternaire
statut = note >= 10 ? "Admis" : "Ajourné"

# unless = "if !" (uniquement pour des conditions simples, jamais avec else)
unless utilisateur_banni
  puts "Accès autorisé"
end

# Modificateurs en fin de ligne (très idiomatique pour les clauses de garde !)
return if donnees.nil?
puts "Alerte stock faible" unless stock > 5
```

### Opérateurs logiques & navigation sécurisée (`&.`)
- Privilégie **`&&`**, **`||`**, **`!`** (priorité standard) plutôt que `and`/`or` (qui ont une priorité très basse, réservée au contrôle de flux).
- **Safe Navigation Operator `&.` ** (équivalent de `?.` en JS/C#) : évite `NoMethodError` si un objet vaut `nil`.
  ```ruby
  ville = utilisateur&.adresse&.ville || "Inconnue"
  ```
- **Affectation conditionnelle `||=`** : initialise une variable uniquement si elle est `nil` ou `false`.
  ```ruby
  @cache ||= charger_donnees
  ```

---

## 3. `case / when` et Pattern Matching (`case / in`, Ruby 3+)

### `case / when` (pas besoin de `break` !)
`case / when` utilise l'opérateur `===` et accepte valeurs multiples, intervalles (`Range`), expressions régulières et types :

```ruby
case note
when 16..20
  puts "Très bien"
when 10...16
  puts "Validé"
when 0...10
  puts "Insuffisant"
else
  puts "Note hors barème"
end
```

### Pattern Matching moderne (`case / in`, Ruby 3.0+)
Permet de déstructurer un `Hash` ou un `Array` tout en filtrant sa forme :

```ruby
reponse = { statut: 200, utilisateur: { nom: "Ada", role: :admin } }

case reponse
in { statut: 200, utilisateur: { nom:, role: :admin } }
  puts "Admin connecté : #{nom}"
in { statut: 400..499 => code }
  puts "Erreur client HTTP #{code}"
else
  puts "Réponse inattendue"
end
```

---

> [!nav] Continuer la lecture
> [[01 - Ruby - Bases|← Bases]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[03 - Ruby - Boucles|Boucles →]]
