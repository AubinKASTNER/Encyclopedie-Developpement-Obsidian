---
langage: C++
categorie: POO
niveau: Intermédiaire
tags:
  - cpp
  - poo
  - classes
  - surcharge
projets_bts:
  - Date
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C++|Index C++]] [[00 - Index par Catégorie|Catégories]] · [[09 - C++ - Fichiers|← Fichiers]] [[11 - C++ - Héritage|Héritage →]]

# C++ — Classes

> [!info] Pourquoi du comment
> La POO en **C++** repose sur les mêmes piliers qu'en C# (encapsulation, constructeurs, surcharge), mais avec des mécanismes propres au langage : **point-virgule `;` obligatoire après la classe**, définition des méthodes hors classe avec **`::`**, **destructeur déterministe (`~NomClasse()`)**, **listes d'initialisation** et qualification **`const`**.

---

## 1. Anatomie d'une classe C++ moderne

```cpp
#include <iostream>
using namespace std;

class Date
{
protected: // Accessible aux classes filles (ex: DateFrance), caché de l'extérieur
    int jour;
    int mois;
    int annee;

public:
    // Constructeur avec liste d'initialisation (plus rapide et obligatoire pour const/références)
    Date(int aa = 2020, int mm = 1, int jj = 1) : jour(jj), mois(mm), annee(aa) {}

    // Destructeur VIRTUEL obligatoire dès que la classe peut être héritée !
    virtual ~Date() = default;

    // Méthodes const : garantissent qu'elles ne modifient PAS l'objet
    int getJour() const { return jour; }
    int getMois() const { return mois; }
    int getAnnee() const { return annee; }

    // Surcharge de méthode (3 signatures différentes)
    void rajout(int jj);
    void rajout(int jj, int mm);
    void rajout(int jj, int mm, int aa);

    // Surcharge d'opérateur (spécificité élégante du C++ !)
    bool operator>(const Date &autre) const;
}; // ⚠️ Point-virgule OBLIGATOIRE après une classe en C++ !
```

### Définition hors classe (`Date::`) et Liste d'initialisation
- `void Date::Affiche() const { ... }` lie l'implémentation à la classe `Date`.
- La **liste d'initialisation** `: jour(jj), mois(mm), annee(aa)` initialise directement les attributs avant d'entrer dans le corps `{ ... }` du constructeur, au lieu de les construire par défaut puis de les écraser.

---

## 2. `struct` vs `class` et `enum class`

- **`struct` vs `class`** : en C++, la **seule différence** est la visibilité par défaut (`public` pour `struct`, `private` pour `class`). On utilise `struct` pour un simple regroupement de données (`struct Eleve { string nom; string prenom; bool present; };`).
- **`enum class`** (C++11) : énumération fortement typée qui ne pollue pas l'espace global :
  ```cpp
  enum class Mois { Janvier = 1, Fevrier, Mars, Avril };
  Mois m = Mois::Mars;
  ```

---

## 3. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> **`Date/gestionDate2026.cpp`** (`C:\BTS\TP\****\C++\Date\gestionDate2026.cpp`) est ton projet phare de POO en C++ (618 lignes) :
> - Déclaration de `class Date` avec `public:` / `private:`, constructeurs surchargés `Date()` et `Date(int aa, int mm, int jj)`, destructeur `~Date()`, et pointeur `this`.
> - Définition de toutes les méthodes hors classe avec `Date::...` (`bissextile()`, `totJourAnnee()`, `NbjourAnnee()`, `CtrlDate()`).
> - **Surcharge de méthode** : `rajout(int jj)`, `rajout(int jj, int mm)`, `rajout(int jj, int mm, int aa)`.
> - **Passage d'objet en paramètre** : `bool Date::compareDate(Date AutreDate)` *(à optimiser avec `const Date &AutreDate` pour éviter la copie !)*.

---

## 4. Points de vigilance (bugs réels dans `gestionDate2026.cpp` !)

> [!warning] Point de vigilance — Bugs réels repérés dans `gestionDate2026.cpp`
> 1. **🔥 Faute de signe fatale dans `rajout(...)` (lignes 260, 302 et 347)** :
>    ```cpp
>    // ❌ BUG RÉEL : "-= - 28" fait jour = jour - (-28) = jour + 28 !! (BOUCLE INFINIE en février !)
>    jour -= - 28;
>    ```
>    **✅ Correction** : `jour -= 28;` (et évite de dupliquer la logique : `rajout(jj, mm)` peut faire `mois += mm; rajout(jj);`).
>
> 2. **💥 Fonction non-`void` sans `return` dans `compteJourDate` (lignes 384-405)** :
>    `int Date::compteJourDate(Date AutreDate)` déclare retourner un `int`, mais ne contient **aucun `return`** (*Undefined Behavior*). Active toujours `-Wall -Wextra`.
>
> 3. **Astuce pro pour `AfficheMois()` (lignes 449-496)** : remplace les 12 `if` par un tableau constant :
>    ```cpp
>    static const string nomsMois[12] = {
>        "Janvier", "Fevrier", "Mars", "Avril", "Mai", "Juin",
>        "Juillet", "Aout", "Septembre", "Octobre", "Novembre", "Decembre"
>    };
>    if (getMois() >= 1 && getMois() <= 12)
>        cout << "Nous sommes en " << nomsMois[getMois() - 1] << endl;
>    ```

---

> [!nav] Continuer la lecture
> [[09 - C++ - Fichiers|← Fichiers]] [[00 - Index C++|Index C++]] [[00 - Accueil|Accueil]] [[11 - C++ - Héritage|Héritage →]]
