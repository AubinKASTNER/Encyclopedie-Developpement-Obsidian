---
langage: Python
categorie: Fondamentaux
niveau: Fondamental
tags:
  - python
  - exceptions
  - logging
projets_bts:
  - AgendaCoachSportif
  - QuizMathFariat
  - calcul_matriciel
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Python|Index Python]] [[00 - Index par Catégorie|Catégories]] · [[03 - Python - Boucles|← Boucles]] [[05 - Python - Fonctions|Fonctions →]]

# Python — Exceptions et Journalisation (`logging`)

> [!info] Pourquoi du comment
> Plutôt que de laisser un imprévu (saisie utilisateur invalide, fichier corrompu, division par zéro) faire planter brutalement le programme (`Traceback`), on intercepte précisément les exceptions attendues et on trace les événements importants avec `logging`.

---

## 1. Gestion des exceptions (`try / except / else / finally`)

```python
try:
    a = int(input("Numérateur : "))
    b = int(input("Dénominateur : "))
    resultat = a / b
except ValueError:
    print("Erreur : veuillez saisir uniquement des entiers.")
except ZeroDivisionError:
    print("Erreur : impossible de diviser par zéro.")
except (OSError, MemoryError) as err:  # Intercepter plusieurs types d'erreurs
    print(f"Erreur système : {err}")
else:
    # Exécuté UNIQUEMENT si aucune exception n'a été levée dans le try
    print(f"Résultat = {resultat:.2f}")
finally:
    # Exécuté TOUJOURS (erreur ou non) : idéal pour fermer une ressource
    print("Fin du calcul.")
```

### Lever volontairement une exception avec `raise`
Dans `MATH/Python/calcul_matriciel/main.py`, tu utilises `raise ValueError(...)` pour signaler qu'une matrice n'est pas inversible :
```python
def inverse(A):
    d = determinant(A)
    if d == 0:
        raise ValueError("Matrice non inversible")
```

> [!tip] Bonne pratique
> Ne fais **jamais** un `except:` nu (sans type d'exception) : il masquerait même `KeyboardInterrupt` (Ctrl+C) ou des bugs de syntaxe (`NameError`). Capture toujours la classe d'exception la plus précise possible, comme tu l'as fait dans `agenda_coach.py` avec `except (json.JSONDecodeError, OSError):`.

---

## 2. Journalisation avec `logging` (plutôt que `print` partout)

En production, `logging` permet de gérer des niveaux de gravité (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`), d'horodater les messages et d'écrire dans un fichier de logs :
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logging.info("Démarrage de l'agenda")
logging.warning("Mode simulation SMTP actif")
logging.error("Échec de lecture du fichier JSON")
```

---

## 3. Point de vigilance

> [!warning] Point de vigilance — Division par zéro non protégée
> Dans `MATH/Projet/QuizMathFariat/main.py` :
> `y = randint(0, 100)` puis `answer = calcul[0] / calcul[1]`. Si `y == 0` et l'opérateur est `/`, le programme lève `ZeroDivisionError` !
> **Correction** : tirer `y = randint(1, 100)` pour la division, ou relancer le tirage si `y == 0`.

> [!nav] Continuer la lecture
> [[03 - Python - Boucles|← Boucles]] [[00 - Index Python|Index Python]] [[00 - Accueil|Accueil]] [[05 - Python - Fonctions|Fonctions →]]
