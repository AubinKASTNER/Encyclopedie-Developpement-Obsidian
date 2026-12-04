---
langage: Python
categorie: Fondamentaux
niveau: Fondamental
tags:
  - python
  - conditions
  - match-case
projets_bts:
  - AgendaCoachSportif
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[01 - Python - Bases|← Bases]] [[03 - Python - Boucles|Boucles →]]

# Python — Conditions et `match / case`

> [!info] Pourquoi du comment
> Les structures conditionnelles permettent au programme de **décider** quel chemin d'exécution emprunter selon l'état des données. Python privilégie une syntaxe lisible basée sur des mots-clés anglais et des comparaisons chaînées.

---

## 1. `if / elif / else` et opérateurs logiques

Python privilégie des mots-clés anglais lisibles : `and`, `or`, `not`, `in`, `not in`, `is None`, `is not None`.
Particularité très élégante de Python : les **comparaisons chaînées**, que tu as utilisées dans `agenda_coach.py` :
```python
if choix.isdigit() and 1 <= int(choix) <= len(rendez_vous):
    rdv_choisi = rendez_vous[int(choix) - 1]
```

---

## 2. Expression conditionnelle (opérateur ternaire)

```python
expediteur = smtp_user if smtp_user else "noreply@coach-sportif.local"
```

---

## 3. Le filtrage par motif : `match / case` (Python 3.10+)

Équivalent surpuissant du `switch / case` de C#/PHP/C++, sans besoin de `break` et capable de filtrer des valeurs multiples ou des structures :
```python
choix = input("Action (1-4) : ").strip()

match choix:
    case "1":
        print("Afficher les rendez-vous")
    case "2" | "3":
        print("Réserver ou annuler")
    case "q" | "Q":
        print("Au revoir !")
    case _:  # Cas par défaut (wildcard)
        print("Choix invalide.")
```

> [!nav] Continuer la lecture
> [[01 - Python - Bases|← Bases]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[03 - Python - Boucles|Boucles →]]
