---
langage: C++
categorie: Fonctions et Mémoire
niveau: Intermédiaire
tags:
  - cpp
  - fonctions
  - references
  - pointeurs
  - memoire
  - header
projets_bts:
  - Pizza
  - Date
  - societe_voyage
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[C++ - Bases, Entrées-Sorties, Conditions et Boucles|← Bases & Boucles]] [[C++ - Tableaux 1D-2D et Conteneurs STL|Tableaux & STL →]]

# C++ — Fonctions, Références et Pointeurs

> [!info] Pourquoi du comment
> En C++, comprendre comment les données circulent entre le `main()` et tes fonctions est **vital** : par défaut, C++ passe les paramètres **par valeur (copie)**. Si tu veux modifier une variable de l'appelant — ou éviter de copier inutilement une grosse `string` ou un gros `vector` — tu dois maîtriser les **références (`&`)** et les **pointeurs (`*`)**.

---

## 1. Fonctions, prototypes et modes de passage des paramètres

En C++, une fonction doit être **déclarée avant d'être appelée** (soit définie au-dessus de `main`, soit déclarée via un **prototype**).

### Les 3 modes de passage d'un paramètre

| Mode | Syntaxe | Copie en mémoire ? | Peut modifier l'original ? | Quand l'utiliser |
| :--- | :--- | :--- | :--- | :--- |
| **Par valeur** | `void f(int x)` | Oui | ❌ Non | Petits types primitifs (`int`, `double`, `char`, `bool`) en lecture seule |
| **Par référence** | `void f(double &total)` | ❌ Non (alias direct) | ✅ Oui | Quand la fonction doit **modifier** la variable de l'appelant (`saisirLesInfos`, `calculprix`) |
| **Par référence constante** | `void f(const string &nom)` | ❌ Non (zéro copie !) | ❌ Non (protégé) | **✅ Règle d'or** pour lire des `string`, `vector` ou objets sans les copier ni risquer de les modifier ! |

```cpp
// 1. Lecture seule sans copie (const &)
void afficherClient(const string &nom, const string &ville)
{
    cout << nom << " (" << ville << ")" << endl;
}

// 2. Modification de la variable appelante (&)
void ajouterTVA(double &prixHT, double taux = 0.20) // Paramètre par défaut !
{
    prixHT *= (1.0 + taux);
}
```

### Passage d'un tableau C en paramètre
Un tableau C (`double prixpizza[]`) est **automatiquement transmis par adresse** (il « dégénère » en pointeur `double*`) : la fonction peut donc modifier ses cases directement, mais elle **perd sa taille** ! C'est pourquoi on passe toujours sa taille en paramètre supplémentaire : `void afficher(const double tab[], int taille)`.

---

## 2. Les Pointeurs (`*`, `&`, `nullptr`) et le pointeur `this`

Un **pointeur** est une variable qui stocke l'**adresse mémoire** d'une autre variable.

```cpp
int age = 20;
int *ptr = &age;   // & (opérateur d'adresse) : récupère l'adresse mémoire de "age"

cout << ptr << endl;   // Affiche l'adresse hexadécimale (ex: 0x7ffde8...)
cout << *ptr << endl;  // * (déréférencement) : lit la valeur pointée → 20

*ptr = 21;             // Modifie "age" à travers le pointeur → age vaut maintenant 21 !

int *vide = nullptr;   // ✅ Toujours initialiser un pointeur nul avec nullptr (pas NULL ni 0)
if (vide != nullptr)
{
    cout << *vide << endl; // Toujours vérifier avant de déréférencer !
}
```

### Le pointeur `this` en POO C++
Dans toute méthode de classe C++, **`this`** est un **pointeur** vers l'objet courant (`Date*`), contrairement au C# où `this` est une référence. C'est pourquoi :
- On accède aux membres via la flèche **`->`** : `this->jour = jj;` (équivalent à `(*this).jour`).
- Afficher `cout << this;` affiche l'adresse mémoire exacte de l'objet (comme dans ton `gestionDate2026.cpp` !).

---

## 3. Allocation dynamique : `new`/`delete` vs `std::unique_ptr`

- **Sur la pile (*stack*)** : `Date d(2026, 3, 12);` → détruit automatiquement en fin de bloc `{}`. **À privilégier à 95 % !**
- **Sur le tas (*heap*)** :
  ```cpp
  // ⚠️ Style historique C++98 (risque de fuite mémoire si on oublie delete ou en cas d'exception)
  Date *pDate = new Date(2026, 3, 12);
  pDate->Affiche();
  delete pDate;
  pDate = nullptr;

  // ✅ Style moderne C++14+ (pointeur intelligent RAII — libération automatique !)
  #include <memory>
  auto pDateModerne = make_unique<Date>(2026, 3, 12);
  pDateModerne->Affiche();
  // Aucun delete nécessaire : libéré automatiquement en fin de portée !
  ```

---

## 4. Séparation en fichiers `.h` (en-tête) et `.cpp` (implémentation)

Pour les projets C++ sérieux, on sépare les déclarations (`.h`) du code (`.cpp`) avec des **gardes d'inclusion** (`#pragma once` ou `#ifndef`) :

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

## 5. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`Pizza/facture-tableaux-final 5-Complet.cpp`** : passage de tableaux C + passage par référence pour retourner à la fois le nombre de lignes (`return`) ET le total cumulé (`double &totalprix`) :
>
> ```cpp
> // Extrait réel de facture-tableaux-final 5-Complet.cpp
> int calculprix(double prixpizza[], int quantitepizza[], double &totalprix)
> {
>     totalprix = 0;
>     // ... modifie directement la variable totalprix du main() !
> }
> ```
> - **`Pizza/facture-tableaux-final 5-a-casser.cpp`** : `void menu(string &i)` modifiant le choix par référence.
> - **`Date/gestionDate2026.cpp`** : observation des adresses mémoire des objets avec le pointeur `this` :
> ```cpp
> cout << "constructeur de date avec parametres " << this << endl;
> ```

---

## 6. Points de vigilance (bug réel repéré dans tes TP !)

> [!warning] Point de vigilance — Oubli de `&` dans `saisirLesInfos` (`facture-tableaux-final 5-*.cpp`, ligne 16) !
> Regarde la signature réelle de ta fonction dans le projet Pizza :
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
>
> **Autres pièges classiques :**
> - **Déréférencer un pointeur `nullptr`** ou déjà libéré (*dangling pointer*) → crash immédiat (*Segmentation Fault*).
> - **Oublier `delete[]`** pour un tableau alloué avec `new int[n]` (ou mieux : utiliser `std::vector<int>` et ne jamais écrire `new`/`delete` à la main !).

---

## 🔗 Liens connexes
- [[00 - Index C++|Index C++]]
- [[00 - Accueil]]
- [[C++ - Bases, Entrées-Sorties, Conditions et Boucles]]
- [[C++ - Tableaux 1D-2D et Conteneurs STL]]
- [[C++ - POO (Classes, Surcharge et Héritage)]]
- [[VB.NET - Procédures, Fonctions et POO (DLL)]]

> [!nav] Continuer la lecture
> [[C++ - Bases, Entrées-Sorties, Conditions et Boucles|← Bases & Boucles]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[C++ - Tableaux 1D-2D et Conteneurs STL|Tableaux & STL →]]
