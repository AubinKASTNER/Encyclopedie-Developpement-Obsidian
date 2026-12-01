---
langage: VB.NET
categorie: Base de données
niveau: Intermédiaire
tags:
  - vbnet
  - ado-net
  - dataset
  - sql-server
  - injection-sql
  - securite
projets_bts:
  - DATABASE
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Index par Catégorie|Catégories]] · [[VB.NET - WinForms, Événements et Dates|← WinForms & Dates]]

# VB.NET — Connexion Base de Données (ADO.NET)

> [!info] Pourquoi du comment
> ADO.NET propose **deux architectures** complémentaires pour accéder à **SQL Server** (`Imports System.Data.SqlClient`) :
> - Le **mode connecté** (`SqlCommand` + `SqlDataReader` / `ExecuteNonQuery`), léger et rapide, qui garde une connexion ouverte le temps d'une requête.
> - Le **mode déconnecté** (`SqlDataAdapter` + `DataSet` + `SqlCommandBuilder`), qui charge une copie des tables en **mémoire RAM** (`DataSet`), te permet de naviguer librement d'avant en arrière (`Début`, `Précédent`, `Suivant`, `Fin`) sans solliciter le serveur SQL, puis de synchroniser les modifications en une fois via `oAdapter.Update(...)`.

---

## 1. Mode déconnecté vs Mode connecté

| Critère | Mode Connecté (`SqlDataReader` / `ExecuteNonQuery`) | Mode Déconnecté (`SqlDataAdapter` + `DataSet`) |
| :--- | :--- | :--- |
| Sens de lecture | Avant uniquement (*forward-only*) | Libre : index `Rows(i)`, retour arrière, tri, filtrage |
| Mémoire utilisée | Très faible (1 ligne à la fois) | Plus élevée (toute la table en RAM) |
| Connexion SQL | Ouverte pendant la lecture | Ouverte uniquement lors de `.Fill()` et `.Update()` |
| Usage idéal | Hydratation d'objets métier, requêtes CRUD ciblées | Formulaires de navigation fiche par fiche, `DataGridView` éditable |

### Les objets du mode déconnecté
1. **`SqlDataAdapter`** : le pont entre SQL Server et le `DataSet` (`.Fill()` charge les données, `.Update()` renvoie les changements).
2. **`DataSet`** : mini base de données en mémoire contenant une ou plusieurs `DataTable` (`oDataSet.Tables("Vendeurs")`), elles-mêmes composées de `DataRow` (`Rows(i)`).
3. **`SqlCommandBuilder`** : génère automatiquement les requêtes `INSERT`, `UPDATE` et `DELETE` à partir du `SELECT` du `SqlDataAdapter` *(à condition que le `SELECT` inclue la clé primaire de la table !)*.

---

## 2. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`VB/DATABASE/vb/vb/Form1.vb`** (`C:\BTS\TP\****\VB\DATABASE\vb\vb\Form1.vb`), tu as combiné les **deux modes** sur la table `VENDEUR` de `CreditCeleste` :
>
> - **Chargement déconnecté** dans `Form1_Load` :
> ```vbnet
> ' Extrait réel de VB/DATABASE/vb/vb/Form1.vb
> oConnexion.Open()
> oAdapter = New SqlDataAdapter(Requete, oConnexion)
> oBuilder = New SqlCommandBuilder(oAdapter)
>
> oDataSet = New DataSet
> oAdapter.Fill(oDataSet, "Elv")
> TxtNom.Text = oDataSet.Tables("Elv").Rows(i)(0)
> TxtPrenom.Text = oDataSet.Tables("Elv").Rows(i)("prenomVendeur")
> ```
> - **Navigation par curseur `i`** (`BtnDebut`, `BtnPrec`, `BtnSuivant`, `BtnFin`) avec protection contre les valeurs `NULL` SQL :
> ```vbnet
> If ((oDataSet.Tables("Elv").Rows(i)(0)) IsNot DBNull.Value) And (oDataSet.Tables("Elv").Rows(i)(1) IsNot DBNull.Value) Then
>     TxtNom.Text = oDataSet.Tables("Elv").Rows(i)(0)
>     TxtPrenom.Text = oDataSet.Tables("Elv").Rows(i)(1)
> End If
> ```
> - **Ajout en mode connecté** (`BtnAjouter`) via `SqlCommand` + `ExecuteNonQuery()`, et **ajout en mode déconnecté** (`btnAjouterDS`) via `NewRow` + `Rows.Add` + `oAdapter.Update`.

---

## 3. Points de vigilance CRUCIAUX (bugs & faille réels dans `Form1.vb` !)

> [!warning] Point de vigilance — 4 problèmes critiques détectés dans `VB/DATABASE/vb/vb/Form1.vb`
>
> ### 1. 🚨 Faille d'Injection SQL critique (ligne 86)
> ```vbnet
> ' ❌ DANGEREUX : concaténation directe de la saisie utilisateur !
> Dim sql As String = "INSERT INTO VENDEUR(NomVendeur, PrenomVendeur) VALUES ('" + TxtNom.Text + "', '" + TxtPrenom.Text + "')"
> ```
> Si un utilisateur saisit `O'Connor` (une simple apostrophe !) la requête plante ; s'il saisit `', ''); DELETE FROM VENDEUR; --`, il peut **détruire la table** !
>
> **✅ Version corrigée et sécurisée (requête paramétrée + `Using` + `Try/Catch`) :**
> ```vbnet
> Private Sub btnAjout_Click(sender As Object, e As EventArgs) Handles BtnAjouter.Click
>     Dim sql As String = "INSERT INTO VENDEUR (NomVendeur, PrenomVendeur) VALUES (@nom, @prenom)"
>     Try
>         Using oCnn As New SqlConnection(strConnexion)
>             Using cmd As New SqlCommand(sql, oCnn)
>                 cmd.Parameters.AddWithValue("@nom", TxtNom.Text.Trim())
>                 cmd.Parameters.AddWithValue("@prenom", TxtPrenom.Text.Trim())
>                 oCnn.Open()
>                 cmd.ExecuteNonQuery()
>             End Using
>         End Using
>         MessageBox.Show("Vendeur ajouté avec succès !", "Information", MessageBoxButtons.OK, MessageBoxIcon.Information)
>     Catch ex As SqlException
>         MessageBox.Show("Erreur SQL : " & ex.Message, "Erreur", MessageBoxButtons.OK, MessageBoxIcon.Error)
>     End Try
> End Sub
> ```
>
> ### 2. 💥 Incohérence de nom de table dans le `DataSet` (`"Elv"` vs `"Vdr"`)
> - Ligne 19 : tu remplis le `DataSet` sous le nom **`"Elv"`** : `oAdapter.Fill(oDataSet, "Elv")`
> - Lignes 100 et 109 : dans `btnAjouterDS_Click`, tu accèdes à **`"Vdr"`** :
>   ```vbnet
>   ' ❌ Plante avec NullReferenceException car la table "Vdr" n'existe pas !
>   uneLigne = oDataSet.Tables("Vdr").NewRow
>   ...
>   oAdapter.Update(oDataSet, "Vdr")
>   ```
> **✅ Correction** : utilise une constante unique `Private Const NOM_TABLE As String = "Vdr"` partout (`Fill`, `Tables(NOM_TABLE)`, `Update`) !
>
> ### 3. Absence de `Try / Catch` et connexion jamais fermée
> - Dans `btnAjout_Click`, `oCnn.Open()` n'est jamais suivi d'un `oCnn.Close()`, et aucune méthode n'a de `Try / Catch` (si le serveur `10.129.253.209` est injoignable, l'application crashe immédiatement au chargement).
> - Utilise toujours **`Using ... End Using`** et **`Try ... Catch ex As SqlException`**.
>
> ### 4. `And` au lieu de `AndAlso` + `DataTable` vide
> - Si la table `VENDEUR` est vide (`Rows.Count = 0`), `oDataSet.Tables("Elv").Rows(0)(0)` plante au démarrage. Vérifie toujours `If oDataSet.Tables(NOM_TABLE).Rows.Count > 0 Then ...`.

---

## 🔗 Liens connexes
- [[00 - Index VB.NET|Index VB.NET]]
- [[00 - Accueil]]
- [[VB.NET - WinForms, Événements et Dates]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]

> [!nav] Continuer la lecture
> [[VB.NET - WinForms, Événements et Dates|← WinForms & Dates]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Accueil|Accueil]]
