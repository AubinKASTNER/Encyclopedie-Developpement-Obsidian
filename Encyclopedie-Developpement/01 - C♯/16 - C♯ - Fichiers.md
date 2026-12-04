---
langage: C#
aliases:
  - "C# - Fichiers"
categorie: Bibliothèque Standard
niveau: Intermédiaire
tags:
  - csharp
  - fichiers
  - csv
  - json
  - io
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[15 - C♯ - Exceptions|← Exceptions]]

# C# — Lecture et Écriture de Fichiers (`System.IO`, CSV, JSON)

> [!info] Pourquoi du comment
> Pour persister, importer ou exporter des données sur disque sans base de données, C# fournit l'espace de noms **`System.IO`** (`File`, `StreamReader`, `StreamWriter`, `Path`) ainsi que la sérialisation **JSON** (`System.Text.Json`).

---

## 1. Fichiers texte simples (`File`)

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

---

## 2. Gros fichiers et CSV (`StreamWriter` / `StreamReader` + `using`)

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

---

## 3. Sérialisation JSON (moderne)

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

## 4. Points de vigilance

> [!warning] Point de vigilance
> 1. **Chemins de fichiers portables** : utilise `Path.Combine(dossier, "fichier.csv")` plutôt que de concaténer `"\\"` à la main, et utilise des chaînes verbatim `@"C:\BTS\data.csv"` pour ne pas avoir à doubler les antislashs.
> 2. **Encodage UTF-8** : précise `Encoding.UTF8` à l'ouverture des fichiers contenant des accents français (`é`, `è`, `ç`, `à`), surtout pour les CSV ouverts ensuite dans Excel.

---

> [!nav] Continuer la lecture
> [[15 - C♯ - Exceptions|← Exceptions]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]]
