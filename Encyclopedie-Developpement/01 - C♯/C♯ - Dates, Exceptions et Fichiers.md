---
langage: C#
aliases:
  - "C# - Dates, Exceptions et Fichiers"
categorie: Bibliothèque Standard
niveau: Intermédiaire
tags:
  - csharp
  - datetime
  - timespan
  - exceptions
  - fichiers
  - csv
  - json
projets_bts:
  - BTS-BLANC
  - MiniExcursion
  - DataBase
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Connexion Base de Données (ADO.NET)|← ADO.NET]]

# C# — Dates, Exceptions et Fichiers

> [!info] Pourquoi du comment
> Toute application réelle manipule le **temps** (dates de garantie, horaires de départ, durées), doit rester stable face aux **imprévus** (réseau coupé, saisie invalide, fichier introuvable) grâce aux **exceptions**, et a souvent besoin de **persister ou exporter des données** sur disque (fichiers texte, CSV, JSON).

---

## 1. Manipulation des dates et durées (`DateTime` et `TimeSpan`)

### `DateTime` — Un instant précis (date + heure)
`DateTime` est une structure immuable : toute méthode comme `.AddDays()` renvoie une **nouvelle** `DateTime` sans modifier l'originale !

```csharp
DateTime maintenant = DateTime.Now;                // Date et heure locales actuelles
DateTime aujourdhui = DateTime.Today;              // Date du jour à 00:00:00
DateTime finGarantie = new DateTime(2026, 3, 12);  // Année, Mois, Jour

// Formatage
Console.WriteLine(finGarantie.ToShortDateString());         // "12/03/2026" (selon culture)
Console.WriteLine(finGarantie.ToString("dd/MM/yyyy HH:mm")); // Format explicite garanti

// Calculs (attention : immuable !)
DateTime dansDeuxAns = finGarantie.AddYears(2);
bool estExpiree = DateTime.Today > finGarantie;

// Parsing sécurisé
if (DateTime.TryParse("12/03/2026", out DateTime dateSaisie))
{
    Console.WriteLine($"Jour de la semaine : {dateSaisie.DayOfWeek}");
}
```

### `TimeSpan` — Une durée ou une heure dans la journée
Utilisé dans `MiniExcursion` pour représenter `heureDépart` ou une différence entre deux `DateTime` :

```csharp
TimeSpan heureDepart = new TimeSpan(9, 30, 0);          // 09:30:00
TimeSpan dureeExcursion = TimeSpan.FromMinutes(135);    // 02:15:00
TimeSpan heureRetour = heureDepart.Add(dureeExcursion); // 11:45:00

Console.WriteLine($"Durée : {dureeExcursion:hh\\:mm}"); // "02:15"

// Différence entre deux dates
TimeSpan ecart = finGarantie - DateTime.Today;
Console.WriteLine($"Jours restants : {ecart.Days}");
```

---

## 2. Gestion des exceptions (`try / catch / finally / throw`)

Une exception est un objet qui signale une erreur à l'exécution. Sans bloc `try / catch`, elle fait planter immédiatement le programme.

### Attraper du plus précis au plus général
On place **toujours** les exceptions spécialisées avant le `catch (Exception ex)` générique :

```csharp
using System;
using System.Data.SqlClient;

try
{
    int km = int.Parse(saisieUtilisateur);
    if (km < 0)
    {
        // Lever volontairement une exception métier
        throw new ArgumentOutOfRangeException(nameof(km), "Le kilométrage ne peut pas être négatif.");
    }
    // ... opération SQL ou fichier
}
catch (FormatException)
{
    Console.WriteLine("Erreur : veuillez saisir un nombre entier valide.");
}
catch (SqlException sqlEx)
{
    Console.WriteLine($"Erreur SQL Server (code {sqlEx.Number}) : {sqlEx.Message}");
}
catch (Exception ex)
{
    // Filet de sécurité final
    Console.WriteLine($"Erreur inattendue : {ex.Message}");
}
finally
{
    // Toujours exécuté, qu'il y ait eu une exception ou non !
    Console.WriteLine("Fin du traitement.");
}
```

---

## 3. Lecture et écriture de fichiers (`System.IO`)

### Fichiers texte simples (`File`)
```csharp
using System.IO;
using System.Text;

string chemin = "export.txt";

// Écriture complète (écrase) ou ajout (AppendAllText)
File.WriteAllText(chemin, "Première ligne" + Environment.NewLine, Encoding.UTF8);
File.AppendAllText(chemin, "Deuxième ligne" + Environment.NewLine, Encoding.UTF8);

// Lecture complète (vérifier l'existence avant !)
if (File.Exists(chemin))
{
    string[] lignes = File.ReadAllLines(chemin, Encoding.UTF8);
    foreach (string ligne in lignes)
    {
        Console.WriteLine(ligne);
    }
}
```

### Gros fichiers et CSV (`StreamWriter` / `StreamReader` + `using`)
Pour lire ou écrire ligne par ligne sans saturer la RAM :

```csharp
// Export CSV d'une liste d'objets
using (StreamWriter sw = new StreamWriter("vendeurs.csv", false, Encoding.UTF8))
{
    sw.WriteLine("Identite;Nom;Prenom");
    foreach (Vendeur v in vendeurs)
    {
        sw.WriteLine($"{v.Identite};{v.Nom};{v.Prenom}");
    }
}

// Import CSV
using (StreamReader sr = new StreamReader("vendeurs.csv", Encoding.UTF8))
{
    string entete = sr.ReadLine(); // Ignore la 1ère ligne
    string ligne;
    while ((ligne = sr.ReadLine()) != null)
    {
        string[] cols = ligne.Split(';');
        if (cols.Length == 3)
        {
            vendeurs.Add(new Vendeur(cols[0], cols[1], cols[2]));
        }
    }
}
```

### Sérialisation JSON (moderne)
En .NET moderne (ou via le package NuGet `System.Text.Json` / `Newtonsoft.Json` en .NET Framework 4.7.2) :

```csharp
using System.Text.Json;

// Objet → JSON
string json = JsonSerializer.Serialize(vendeurs, new JsonSerializerOptions { WriteIndented = true });
File.WriteAllText("vendeurs.json", json);

// JSON → Objet
string contenu = File.ReadAllText("vendeurs.json");
List<Vendeur> charges = JsonSerializer.Deserialize<List<Vendeur>>(contenu);
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`BTS-BLANC`** (`VehiculeSousGarantie.cs`, `Entretien.cs`, `Program.cs`) : création de dates précises avec `new DateTime(2026, 3, 12)`, utilisation de `DateTime.Now` et affichage formaté via `.ToShortDateString()`.
> - **`MiniExcursion`** (`MiniExcursionPlannifie.cs`) : attribut `TimeSpan heureDépart` pour planifier l'horaire d'une excursion dans une journée.
> - **`DataBase/ConsLecture/Program.cs`** et **`CreditCeleste2partie/CreditCeleste/frmAccueil.cs`** : gestion des erreurs SQL avec `try / catch (Exception ex)` et affichage via `Console.WriteLine` ou `MessageBox.Show("Erreur : " + ex.Message)`.

---

## 5. Points de vigilance

> [!warning] Point de vigilance
> 1. **Jamais de `catch (Exception) { }` vide !** Avaler une exception sans message ni log rend les bugs impossibles à diagnostiquer.
> 2. **`DateTime` est immuable** : écrire `maDate.AddDays(5);` seul ne fait **rien** ! Il faut écrire `maDate = maDate.AddDays(5);`.
> 3. **Chemins de fichiers portables** : utilise `Path.Combine(dossier, "fichier.csv")` plutôt que de concaténer `"\\"` à la main, et utilise des chaînes verbatim `@"C:\BTS\data.csv"` pour ne pas avoir à doubler les antislashs.
> 4. **Encodage UTF-8** : précise `Encoding.UTF8` à l'ouverture des fichiers contenant des accents français (`é`, `è`, `ç`, `à`), surtout pour les CSV ouverts ensuite dans Excel.

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - Bases, Variables et Console]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]
- [[VB.NET - WinForms, Événements et Dates]]

> [!nav] Continuer la lecture
> [[C♯ - Connexion Base de Données (ADO.NET)|← ADO.NET]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]]
