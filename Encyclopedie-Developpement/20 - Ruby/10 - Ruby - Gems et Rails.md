---
langage: Ruby
categorie: Écosystème & Frameworks
niveau: Intermédiaire
tags:
  - ruby
  - gems
  - bundler
  - rspec
  - rails
  - mvc
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Ruby|Index Ruby]] · [[09 - Ruby - Exceptions et Fichiers|← Exceptions et Fichiers]]

# Ruby — Gems, RSpec et Ruby on Rails

> [!info] Pourquoi du comment
> L'écosystème Ruby est très mature : les bibliothèques s'appellent des **Gems**, gérées par **Bundler** (`Gemfile`), les tests s'écrivent de façon ultra-lisible avec **RSpec**, et le framework web **Ruby on Rails** permet de bâtir une application MVC complète avec base de données en un temps record.

---

## 1. Gems et Bundler (`Gemfile` / `Gemfile.lock`)

**Bundler** est l'équivalent exact de `Composer` (PHP), `npm` (JS) ou `Cargo` (Rust) :

```ruby
# Gemfile
source "https://rubygems.org"

gem "httparty", "~> 0.22" # Client HTTP simple
gem "sqlite3",  "~> 2.0"

group :development, :test do
  gem "rspec",   "~> 3.13"
  gem "rubocop", "~> 1.65" # Linter / formateur officiel Ruby
end
```

```bash
bundle install            # Installe les gems et fige les versions dans Gemfile.lock
bundle exec rspec         # Exécute RSpec avec les versions exactes du projet
bundle exec rubocop       # Vérifie la qualité et le style du code
```

---

## 2. Tests unitaires expressifs avec **RSpec**

RSpec privilégie une syntaxe proche du langage naturel (*BDD — Behavior-Driven Development*) :

```ruby
# spec/calculatrice_spec.rb
RSpec.describe "Calculatrice" do
  describe "#calculer_ttc" do
    it "ajoute 20 % de TVA par défaut" do
      expect(calculer_ttc(100)).to eq(120.0)
    end

    it "lève une erreur si le montant est négatif" do
      expect { calculer_ttc(-10) }.to raise_error(ArgumentError)
    end
  end
end
```

---

## 3. Découvrir **Ruby on Rails** (MVC & ActiveRecord)

**Ruby on Rails** repose sur deux grands principes :
1. **DRY** (*Don't Repeat Yourself*) : chaque règle existe à un seul endroit.
2. **Convention over Configuration** : si tu nommes ta classe `Article`, Rails sait automatiquement que la table SQL s'appelle `articles`, le contrôleur `ArticlesController` et les vues `app/views/articles/` — zéro XML de configuration !

```bash
# Créer un projet Rails complet (avec SQLite/PostgreSQL et tests)
rails new mon_blog
cd mon_blog

# Générer Modèle + Migration SQL + Contrôleur + Vues + Routes REST en 1 commande !
rails generate scaffold Article titre:string contenu:text
rails db:migrate   # Applique la migration SQL
rails server       # Lance le serveur sur http://localhost:3000
```

### ActiveRecord (l'ORM intégré de Rails)
```ruby
# app/models/article.rb
class Article < ApplicationRecord
  belongs_to :auteur
  validates :titre, presence: true, length: { minimum: 3 }
end

# Requêtes sécurisées (toujours paramétrées contre l'injection SQL !)
Article.where("titre LIKE ?", "%Ruby%").order(created_at: :desc).limit(5)
```

*(Pour comparer avec l'architecture MVC en PHP/Symfony, voir [[09 - PHP - MVC]] et [[14 - PHP - Symfony]].)*

---

> [!nav] Continuer la lecture
> [[09 - Ruby - Exceptions et Fichiers|← Exceptions et Fichiers]] [[00 - Index Ruby|Index Ruby]] [[00 - Accueil|Accueil]]
