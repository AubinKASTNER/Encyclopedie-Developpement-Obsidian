---
langage: Ruby
categorie: Persistance & Robustesse
niveau: Intermédiaire
tags:
  - ruby
  - exceptions
  - fichiers
  - json
  - csv
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[08 - Ruby - Modules et Héritage|← Modules et Héritage]] [[10 - Ruby - Gems et Rails|Gems et Rails →]]

# Ruby — Exceptions et Fichiers

> [!info] Pourquoi du comment
> En Ruby, la gestion des erreurs repose sur **`begin / rescue / ensure / raise`**, et la manipulation de fichiers (`File`, `JSON`, `CSV`) tire parti des blocs pour **fermer automatiquement** les ressources même en cas d'exception.

---

## 1. Gestion des exceptions (`begin / rescue / ensure / raise`)

```ruby
def lire_entier(texte)
  Integer(texte)
rescue ArgumentError => e
  puts "Erreur de conversion : #{e.message}"
  nil
ensure
  # Toujours exécuté (équivalent de finally en C#/Python/PHP)
  puts "Fin de la tentative."
end

# Lever une exception personnalisée
class SoldeInsuffisantError < StandardError; end

def debiter(solde, montant)
  raise SoldeInsuffisantError, "Solde insuffisant (#{solde} €)" if montant > solde

  solde - montant
end
```

> [!warning] Ne capture jamais `Exception` nue !
> Par défaut, `rescue` sans classe capture `StandardError` (et ses sous-classes) — c'est parfait. N'écris **jamais** `rescue Exception` : cela intercepterait même `Ctrl+C` (`Interrupt`) et les erreurs mémoire critiques !

---

## 2. Lire et écrire des fichiers (`File`)

```ruby
# Lecture simple d'un petit fichier entier
contenu = File.read("notes.txt", encoding: "UTF-8")

# Écriture simple (crée ou écrase)
File.write("notes.txt", "Bonjour Ruby\n", encoding: "UTF-8")

# Avec un bloc : fermeture automatique garantie (comme `with open` en Python)
File.open("journal.log", "a", encoding: "UTF-8") do |fichier|
  fichier.puts "[#{Time.now}] Démarrage du script"
end

# Lecture ligne par ligne (économe en RAM pour les gros fichiers)
File.foreach("journal.log") do |ligne|
  puts ligne.chomp
end
```

---

## 3. Manipuler `JSON` et `CSV` (bibliothèque standard)

```ruby
require "json"
require "csv"

# --- JSON ---
donnees = { projet: "Encyclopédie", langage: "Ruby", fiches: 10 }
File.write("config.json", JSON.pretty_generate(donnees))

lu = JSON.parse(File.read("config.json"), symbolize_names: true)
puts lu[:langage] # => Ruby

# --- CSV ---
CSV.open("etudiants.csv", "w", col_sep: ";") do |csv|
  csv << ["nom", "note"]
  csv << ["Ada", 19]
  csv << ["Alan", 18]
end

CSV.foreach("etudiants.csv", headers: true, col_sep: ";") do |ligne|
  puts "#{ligne['nom']} : #{ligne['note']}/20"
end
```

*(Voir aussi [[00 - Index JSON|Index JSON]] pour les bonnes pratiques autour de JSON.)*

---

> [!nav] Continuer la lecture
> [[08 - Ruby - Modules et Héritage|← Modules et Héritage]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]] [[10 - Ruby - Gems et Rails|Gems et Rails →]]
