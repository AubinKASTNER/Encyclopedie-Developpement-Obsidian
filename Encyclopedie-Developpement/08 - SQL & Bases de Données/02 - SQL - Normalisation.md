---
langage: SQL
categorie: Modélisation & Conception
niveau: Fondamental
tags:
  - sql
  - normalisation
  - integrite
  - 1fn-2fn-3fn
projets_bts:
  - TP1 SQL (Pizzéria SIONE)
  - EDUQUIZ
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[01 - SQL - Modélisation|← Modélisation]] [[03 - SQL - DDL|DDL →]]

# 02 - SQL - Normalisation

> [!info] Pourquoi du comment
> La **normalisation** (formes normales 1FN, 2FN, 3FN) et les **règles d'intégrité** garantissent qu'une base de données relationnelle reste cohérente, sans doublons inutiles ni anomalies lors des insertions, modifications ou suppressions.

---

## 1. La Normalisation (1FN, 2FN, 3FN)

Tu l'as travaillée notamment dans `TP1 SQL` (pizzéria **SIONE**). Les trois formes normales garantissent une base saine :

1. **1re Forme Normale (1FN — Atomicité)** :
   - Chaque table possède une **clé primaire**.
   - Chaque colonne contient une **valeur atomique** (une seule information, pas de liste séparée par des virgules comme `"Reine, 4 Fromages"` dans une cellule, ni de colonnes répétées `Ingredient1, Ingredient2, Ingredient3`).
2. **2e Forme Normale (2FN — Dépendance pleine à la clé)** :
   - Déjà en 1FN.
   - Si la clé primaire est **composite** `(idCommande, idPizza)`, tout attribut non-clé doit dépendre de **toute** la clé, pas seulement d'une partie.
   - *Exemple* : le `prixPizza` dépend uniquement de `idPizza` (pas de `idCommande`) → il va dans `PIZZA`, tandis que `quantite` dépend du couple `(idCommande, idPizza)` → il reste dans `LIGNECOMMANDE`.
3. **3e Forme Normale (3FN — Pas de dépendance transitive)** :
   - Déjà en 2FN.
   - Aucun attribut non-clé ne doit dépendre d'un autre attribut non-clé.
   - *Exemple* : dans `CLIENT(idClient, nom, codePostal, ville)`, `ville` dépend de `codePostal` et non directement de `idClient`. En 3FN stricte, on sépare une table `VILLE(codePostal, nomVille)`. *(Moyen mnémotechnique célèbre : « chaque attribut dépend de la clé, toute la clé, et rien que la clé ! »)*

---

## 2. Les 3 grands types d'intégrité

| Type d'intégrité | Rôle | Traduction SQL |
| :--- | :--- | :--- |
| **Intégrité d'entité** | Chaque ligne est identifiable de façon unique et non nulle. | `PRIMARY KEY` |
| **Intégrité référentielle** | Toute clé étrangère pointe vers une ligne qui existe vraiment dans la table parente (ou vaut `NULL` si facultative). | `FOREIGN KEY (...) REFERENCES ...` |
| **Intégrité de domaine** | Chaque valeur respecte son type, sa plage ou son format autorisé. | Types (`INT`, `DATE`), `NOT NULL`, `UNIQUE`, `CHECK`, `ENUM` |

> [!tip] Bonne pratique — Clé naturelle vs clé artificielle (*surrogate key*)
> Préfère généralement un identifiant technique auto-incrémenté (`idUtilisateur INT AUTO_INCREMENT`) comme clé primaire plutôt qu'une donnée métier susceptible de changer (comme un e-mail ou un nom), tout en posant une contrainte `UNIQUE` sur l'e-mail (comme tu l'as très bien fait dans `EDUQUIZ` : `UNIQUE(emailUtilisateur)`).

---

> [!nav] Continuer la lecture
> [[01 - SQL - Modélisation|← Modélisation]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[03 - SQL - DDL|DDL →]]
