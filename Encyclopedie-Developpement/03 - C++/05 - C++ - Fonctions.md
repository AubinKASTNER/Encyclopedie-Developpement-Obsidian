---
langage: C++
categorie: Fonctions et Mémoire
niveau: Intermédiaire
tags:
  - cpp
  - fonctions
  - references
  - header
projets_bts:
  - Pizza
  - societe_voyage
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[04 - C++ - Boucles|← Boucles]] [[06 - C++ - Pointeurs|Pointeurs →]]

# C++ — Fonctions

> [!info] Pourquoi du comment
> En C++, comprendre comment les données circulent entre le `main()` et tes fonctions est **vital** : par défaut, C++ passe les paramètres **par valeur (copie)**. Pour modifier une variable de l'appelant — ou éviter de copier inutilement une grosse `string` ou un `vector` — tu dois maîtriser les **références (`&`)**.

---

## 1. Prototypes et modes de passage des paramètres

En C++, une fonction doit être **déclarée avant d'être appelée** (soit définie au-dessus de `main`, soit déclarée via un **prototype**).

| Mode | Syntaxe | Copie en mémoire ? | Modifie l'original ? | Quand l'utiliser |
| :--- | :--- | :--- | :--- | :--- |
| **Par valeur** | `void f(int x)` | Oui | ❌ Non | Petits types primitifs (`int`, `double`, `char`, `bool`) en lecture seule |
| **Par référence** | `void f(double &total)` | ❌ Non (alias direct) | ✅ Oui | Quand la fonction doit **modifier** la variable de l'appelant (`saisirLesInfos`, `calculprix`) |
| **Par référence constante** | `void f(const string &nom)` | ❌ Non (zéro copie) | ❌ Non (protégé) | **✅ Règle d'or** pour lire des `string`, `vector` ou objets sans copie ni risque de modification |

```cpp
// 1. Lecture seule sans copie (const &)
void afficherClient(const string &nom, const string &ville)
{
    cout << nom << " (" << ville << ")" << endl;
}

// 2. Modification de la variable appelante (&) + paramètre par défaut
void ajouterTVA(double &prixHT, double taux = 0.20)
{
    prixHT *= (1.0 + taux);
}
```

### Passage d'un tableau C en paramètre
Un tableau C (`double prixpizza[]`) est **automatiquement transmis par adresse** (il « dégénère » en pointeur `double*`) : la fonction peut modifier ses cases directement, mais elle **perd sa taille**. Passe toujours la taille en paramètre supplémentaire : `void afficher(const double tab[], int taille)`.

---

## 2. Séparation en fichiers `.h` (en-tête) et `.cpp` (implémentation)

Pour structurer un vrai projet C++, on sépare les déclarations (`.h`) du code (`.cpp`) avec une **garde d'inclusion** (`#pragma once` ou `#ifndef`) :

```cpp
// Date.h (déclaration uniquement)
#pragma once
class Date {
public:
    Date(int aa, int mm, int jj);
    void Affiche() const;
private:
    int jour, mois, annee;
};
```
```cpp
// Date.cpp (implémentation)
#include "Date.h"
#include <iostream>

Date::Date(int aa, int mm, int jj) : jour(jj), mois(mm), annee(aa) {}
void Date::Affiche() const {
    std::cout << annee << "/" << mois << "/" << jour << '\n';
}
```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`Pizza/facture-tableaux-final 5-Complet.cpp`** : passage de tableaux C + passage par référence pour retourner à la fois le nombre de lignes (`return`) ET le total cumulé (`double &totalprix`) :
>   ```cpp
>   int calculprix(double prixpizza[], int quantitepizza[], double &totalprix)
>   {
>       totalprix = 0;
>       // ... modifie directement la variable totalprix du main() !
>   }
>   ```
> - **`Pizza/facture-tableaux-final 5-a-casser.cpp`** : `void menu(string &i)` modifiant le choix par référence.

---

## 4. Points de vigilance (bug réel repéré dans tes TP !)

> [!warning] Point de vigilance — Oubli de `&` dans `saisirLesInfos` (`facture-tableaux-final 5-*.cpp`, ligne 16)
> ```cpp
> // ❌ BUG RÉEL : paramètres passés PAR VALEUR (copie) !
> void saisirLesInfos(string civilite, string nom, string prenom, string rue, string cpos, string ville)
> {
>     cout << "nom : ";
>     getline(cin, nom); // Modifie uniquement la copie locale détruite à la fin de la fonction !
> }
> ```
> Dès que `saisirLesInfos(...)` se termine, toutes les coordonnées saisies sont **perdues** : les variables du `main()` restent vides !
>
> **✅ Version corrigée (avec `&` sur chaque paramètre de sortie) :**
> ```cpp
> void saisirLesInfos(string &civilite, string &nom, string &prenom, string &rue, string &cpos, string &ville)
> ```

---

> [!nav] Continuer la lecture
> [[04 - C++ - Boucles|← Boucles]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[06 - C++ - Pointeurs|Pointeurs →]]
