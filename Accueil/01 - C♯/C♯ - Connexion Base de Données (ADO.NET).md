---
langage: C#
aliases:
  - "C# - Connexion Base de Données (ADO.NET)"
categorie: Base de données
niveau: Intermédiaire
tags:
  - csharp
  - ado-net
  - sql-server
  - bdd
  - securite
  - injection-sql
projets_bts:
  - DataBase
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[_Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - WinForms et Événements|← WinForms & Événements]] [[C♯ - Dates, Exceptions et Fichiers|Dates, Exceptions & Fichiers →]]

# C# — Connexion Base de Données (ADO.NET)

> [!info] Pourquoi du comment
> **ADO.NET** est la bibliothèque native de .NET permettant à une application C# (ou VB.NET) de dialoguer avec une base de données relationnelle comme **SQL Server** (`System.Data.SqlClient`). En mode **connecté**, tu ouvres une connexion, exécutes une commande SQL, lis les résultats ligne par ligne via un `SqlDataReader` pour **hydrater tes objets métier** (`new Vendeur(...)`), puis refermes proprement les ressources.

---

## 1. Les 3 classes clés du mode connecté (`System.Data.SqlClient`)

| Classe | Rôle | Méthode principale |
| :--- | :--- | :--- |
| `SqlConnection` | Gère le lien réseau + authentification vers SQL Server | `.Open()`, `.Close()` |
| `SqlCommand` | Porte la requête SQL (et ses paramètres `SqlParameter`) | `.ExecuteReader()`, `.ExecuteNonQuery()`, `.ExecuteScalar()` |
| `SqlDataReader` | Curseur rapide en lecture seule, avant uniquement (*forward-only*) | `.Read()`, `reader["col"]`, `reader.GetString(i)` |

### Quelle méthode d'exécution choisir ?
- **`ExecuteReader()`** → pour les requêtes **`SELECT`** renvoyant plusieurs lignes/colonnes.
- **`ExecuteNonQuery()`** → pour **`INSERT`**, **`UPDATE`**, **`DELETE`** (renvoie le nombre de lignes affectées `int`).
- **`ExecuteScalar()`** → pour une requête renvoyant **une seule valeur** (`SELECT COUNT(*) FROM Vendeur`, `SCOPE_IDENTITY()`).

---

## 2. Chaînes de connexion (*Connection Strings*)

Tu as pratiqué les deux modes d'authentification SQL Server :

```csharp
// 1. Authentification Windows / Active Directory (SSPI) — pas de mot de passe en clair
string strCnnWindows = "Data Source=10.129.253.209; Initial Catalog=CreditCeleste; Integrated Security=SSPI;";

// 2. Authentification SQL Server (identifiant + mot de passe)
string strCnnSql = "Data Source=10.129.190.140; Initial Catalog=CreditCeleste; User Id=connEleveSio; Password=mdpEleveSio;";
```

> [!tip] Bonne pratique — Externaliser dans `App.config`
> En production, on ne met **jamais** les identifiants en dur dans le code C#. On place la chaîne dans le fichier `App.config` (section `<connectionStrings>`) et on la lit via `ConfigurationManager.ConnectionStrings["CreditCeleste"].ConnectionString` (avec la référence `System.Configuration`).

---

## 3. Le modèle professionnel : `using` + Requêtes paramétrées

Le bloc **`using (...)`** garantit la fermeture et la libération mémoire (`Dispose()`) de la connexion et du lecteur **même si une exception survient** au milieu de la lecture ! Et les **`SqlParameter`** protègent totalement contre l'**injection SQL** (exactement comme `prepare()` / `execute()` en PDO — voir [[PHP - Connexion Base de Données (PDO et mysqli)]]).

### Exemple complet CRUD sécurisé

```csharp
using System;
using System.Collections.Generic;
using System.Data.SqlClient;

public class VendeurDAO
{
    private readonly string strConnexion;

    public VendeurDAO(string strConnexion)
    {
        this.strConnexion = strConnexion;
    }

    // READ (SELECT + hydratation)
    public List<Vendeur> GetVendeursParNom(string filtreNom)
    {
        List<Vendeur> resultat = new List<Vendeur>();
        string sql = "SELECT idtVendeur, nomVendeur, prenomVendeur FROM Vendeur WHERE nomVendeur LIKE @nom";

        using (SqlConnection conn = new SqlConnection(strConnexion))
        using (SqlCommand cmd = new SqlCommand(sql, conn))
        {
            cmd.Parameters.AddWithValue("@nom", "%" + filtreNom + "%");
            conn.Open();

            using (SqlDataReader reader = cmd.ExecuteReader())
            {
                while (reader.Read())
                {
                    string idt = reader["idtVendeur"] == DBNull.Value ? "" : reader["idtVendeur"].ToString();
                    string nom = reader.GetString(reader.GetOrdinal("nomVendeur"));
                    string prenom = reader.GetString(reader.GetOrdinal("prenomVendeur"));
                    resultat.Add(new Vendeur(idt, nom, prenom));
                }
            }
        } // conn.Close() et reader.Close() sont appelés AUTOMATIQUEMENT ici !

        return resultat;
    }

    // CREATE (INSERT sécurisé avec ExecuteNonQuery)
    public int AjouterVendeur(string idt, string nom, string prenom)
    {
        string sql = "INSERT INTO Vendeur (idtVendeur, nomVendeur, prenomVendeur) VALUES (@idt, @nom, @prenom)";

        using (SqlConnection conn = new SqlConnection(strConnexion))
        using (SqlCommand cmd = new SqlCommand(sql, conn))
        {
            cmd.Parameters.AddWithValue("@idt", idt);
            cmd.Parameters.AddWithValue("@nom", nom);
            cmd.Parameters.AddWithValue("@prenom", prenom);

            conn.Open();
            return cmd.ExecuteNonQuery(); // Retourne 1 si l'insertion a réussi
        }
    }

    // AGRÉGATION (ExecuteScalar)
    public int CompterVendeurs()
    {
        using (SqlConnection conn = new SqlConnection(strConnexion))
        using (SqlCommand cmd = new SqlCommand("SELECT COUNT(*) FROM Vendeur", conn))
        {
            conn.Open();
            return Convert.ToInt32(cmd.ExecuteScalar());
        }
    }
}
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`DataBase/ConsLecture/ConsLecture/Program.cs`** : lecture en mode Console avec authentification Windows (`Integrated Security=SSPI`) et affichage via `oReader["nomvendeur"]` :
>
> ```csharp
> // Extrait réel de ConsLecture/Program.cs
> string strConnexion = "Data Source=10.129.253.209; Integrated Security=SSPI; Initial Catalog=CreditCeleste";
> string strRequete = "SELECT nomvendeur, prenomvendeur FROM vendeur";
>
> try
> {
>     SqlConnection oConnexion = new SqlConnection(strConnexion);
>     SqlCommand oCommande = new SqlCommand(strRequete, oConnexion);
>     oConnexion.Open();
>     SqlDataReader oReader = oCommande.ExecuteReader();
>     while (oReader.Read())
>     {
>         Console.WriteLine(oReader["nomvendeur"] + " " + oReader["prenomvendeur"]);
>     }
>     oReader.Close();
>     oConnexion.Close();
> }
> ```
> - **`CreditCeleste2partie/CreditCeleste/CreditCeleste/frmAccueil.cs`** (`getBDD()`) : connexion SQL Server depuis WinForms, lecture par index `oReader.GetString(0)` et **hydratation** de ta collection métier `Globales.uneConcession.AjouterVendeur(new Vendeur(...))` :
>
> ```csharp
> // Extrait réel de frmAccueil.cs
> while (oReader.Read())
> {
>     Vendeur unVendeur = new Vendeur(oReader.GetString(0), oReader.GetString(1), oReader.GetString(2));
>     Globales.uneConcession.AjouterVendeur(unVendeur);
> }
> ```

---

## 5. Points de vigilance

> [!warning] Point de vigilance
> 1. **Fuite de connexion sans `using` ni `finally`** : dans `frmAccueil.cs` et `ConsLecture`, si une erreur survient pendant `oReader.Read()` (ex. une colonne `NULL` dans la BDD fait planter `oReader.GetString(0)`), l'exécution saute directement dans `catch`, et `oConnexion.Close()` **n'est jamais exécuté** ! Le bloc `using` règle définitivement ce problème.
> 2. **Valeurs `NULL` SQL (`DBNull.Value`)** : appeler `oReader.GetString(0)` sur une colonne `NULL` lève une `SqlNullValueException`. Vérifie toujours avec `oReader.IsDBNull(0)` avant de lire.
> 3. **Injection SQL** : ne concatène **jamais** une saisie utilisateur dans une chaîne SQL (`"... VALUES ('" + txtNom.Text + "')"`). Utilise systématiquement `@parametre` avec `cmd.Parameters.AddWithValue(...)` (ou `cmd.Parameters.Add("@nom", SqlDbType.VarChar, 50).Value = ...`).

---

## 🔗 Liens connexes
- [[_Index C♯]]
- [[00 - Accueil]]
- [[C♯ - WinForms et Événements]]
- [[C♯ - Dates, Exceptions et Fichiers]]
- [[VB.NET - Connexion Base de Données (ADO.NET)]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]

> [!nav] Continuer la lecture
> [[C♯ - WinForms et Événements|← WinForms & Événements]] [[_Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - Dates, Exceptions et Fichiers|Dates, Exceptions & Fichiers →]]
