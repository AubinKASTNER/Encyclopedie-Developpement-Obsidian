---
langage: Ruby
categorie: Fondamentaux
niveau: Fondamental
tags:
  - ruby
  - boucles
  - iterateurs
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[02 - Ruby - Conditions|← Conditions]] [[04 - Ruby - Méthodes|Méthodes →]]

# Ruby — Boucles

> [!info] Pourquoi du comment
> Ruby dispose bien des boucles classiques (`while`, `until`, `loop`), mais en Ruby idiomatique on écrit presque **jamais** de boucle `for` à compteur : on préfère les **itérateurs** orientés objet directement sur les nombres et collections (`times`, `upto`, `each`).

---

## 1. Boucles conditionnelles (`while`, `until`, `loop`)

```ruby
# while : tant que la condition est vraie
compteur = 3
while compteur > 0
  puts compteur
  compteur -= 1 # ⚠️ Pas d'opérateur ++ ou -- en Ruby !
end

# until : jusqu'à ce que la condition devienne vraie (inverse de while)
essais = 0
until essais == 3
  puts "Tentative #{essais + 1}"
  essais += 1
end

# loop : boucle infinie propre (équivalent moderne du do...while)
loop do
  print "Commande (q pour quitter) : "
  saisie = gets.chomp
  break if saisie == "q"
end
```

### Contrôle de flux : `break` et `next`
- **`break`** : sort immédiatement de la boucle (et peut même retourner une valeur : `break valeur`).
- **`next`** : passe directement à l'itération suivante (équivalent de `continue` en C#/PHP/Python).

---

## 2. Les itérateurs idiomatiques (le vrai style Ruby)

```ruby
# Répéter N fois (i va de 0 à 4)
5.times do |i|
  puts "Tour n°#{i + 1}"
end

# Compter d'un entier à un autre
1.upto(5)   { |n| print "#{n} " } # 1 2 3 4 5
5.downto(1) { |n| print "#{n} " } # 5 4 3 2 1

# Pas personnalisé avec .step
0.step(10, 2) { |n| print "#{n} " } # 0 2 4 6 8 10

# Parcourir un tableau avec .each (et .each_with_index)
langages = ["Ruby", "Python", "PHP"]
langages.each do |lang|
  puts "Langage : #{lang}"
end

langages.each_with_index do |lang, index|
  puts "#{index + 1}. #{lang}"
end
```

> [!tip] Pourquoi éviter `for x in collection` en Ruby ?
> En Ruby, `for` ne crée **pas** de nouvelle portée locale : la variable `x` reste définie après la boucle ! À l'inverse, `.each { |x| ... }` isole proprement `x` dans son bloc.

---

> [!nav] Continuer la lecture
> [[02 - Ruby - Conditions|← Conditions]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[04 - Ruby - Méthodes|Méthodes →]]
