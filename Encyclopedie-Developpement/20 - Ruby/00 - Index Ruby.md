---
langage: Ruby
categorie: Index
niveau: Fondamental
tags:
  - ruby
  - index
  - poo
  - web
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index Ruby|Ruby]] · [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 💎 Index — Ruby

> [!info] Pourquoi du comment
> **Ruby** est un langage interprété, dynamiquement typé et **100 % orienté objet** (même un entier comme `5` ou `nil` est un objet !), conçu par Yukihiro « Matz » Matsumoto pour le **plaisir et la productivité du développeur**. Célèbre pour sa syntaxe expressive proche de l'anglais et son framework phare **Ruby on Rails** (qui a popularisé le MVC moderne, les migrations BDD et la philosophie *Convention over Configuration*), Ruby reste très apprécié pour le web, le scripting et le DevOps (Homebrew, Vagrant, Chef, Fastlane).

---

## 🗺️ Parcours d'apprentissage (10 fiches atomiques)

### Fondamentaux
1. [[01 - Ruby - Bases|Bases]] — Philosophie « tout est objet », `irb`, variables, constantes, types, `Symbol` et interpolation `#{}`.
2. [[02 - Ruby - Conditions|Conditions]] — `if`/`elsif`/`else`, `unless`, modificateurs inline, `case/when`, pattern matching `case/in` et *truthiness*.
3. [[03 - Ruby - Boucles|Boucles]] — `while`, `until`, `loop`, itérateurs idiomatiques (`times`, `upto`, `each`), `break` et `next`.
4. [[04 - Ruby - Méthodes|Méthodes]] — `def`, retour implicite, paramètres nommés, `*args`/`**kwargs`, conventions `?` et `!`.

### Structures de données & Programmation Fonctionnelle
5. [[05 - Ruby - Collections|Collections]] — `Array`, `Hash`, `Range`, `Set`, et transformations `Enumerable` (`map`, `select`, `reject`, `reduce`).
6. [[06 - Ruby - Blocs et Procs|Blocs et Procs]] — Blocs (`do...end` / `{}`), `yield`, `&block`, `Proc` vs `lambda` et closures.

### Programmation Orientée Objet & Écosystème
7. [[07 - Ruby - Classes|Classes]] — `class`, `initialize`, `@attribut`, `attr_accessor`, visibilité et `self`.
8. [[08 - Ruby - Modules et Héritage|Modules et Héritage]] — Héritage simple (`<`), `super`, namespaces `::` et **Mixins** (`include`, `extend`, `prepend`).
9. [[09 - Ruby - Exceptions et Fichiers|Exceptions et Fichiers]] — `begin`/`rescue`/`ensure`/`raise`, fichiers (`File.open`), `JSON` et `CSV`.
10. [[10 - Ruby - Gems et Rails|Gems et Rails]] — `gem`, `Bundler` (`Gemfile`), tests **RSpec** et découverte de **Ruby on Rails** (MVC & ActiveRecord).

---

## ⚡ Repères rapides par rapport à Python / PHP

| Concept | Python | PHP | Ruby |
| :--- | :--- | :--- | :--- |
| **Afficher** | `print("Salut")` | `echo "Salut\n";` | `puts "Salut"` |
| **Interpolation** | `f"Bonjour {nom}"` | `"Bonjour $nom"` | `"Bonjour #{nom}"` |
| **Valeur nulle** | `None` | `null` | `nil` |
| **Dictionnaire** | `{"nom": "Ada"}` | `['nom' => 'Ada']` | `{ nom: "Ada" }` *(clés Symbol)* |
| **Définir méthode** | `def f(x):` | `function f($x) {}` | `def f(x) ... end` |
| **Gestionnaire paquets** | `pip` / `venv` | `Composer` | `gem` / `Bundler` (`Gemfile`) |
| **Framework MVC phare** | Django / FastAPI | Symfony / Laravel | **Ruby on Rails** |
