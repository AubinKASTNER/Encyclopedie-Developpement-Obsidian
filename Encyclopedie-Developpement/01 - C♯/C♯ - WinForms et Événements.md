---
langage: C#
aliases:
  - "C# - WinForms et Événements"
categorie: Interface Graphique
niveau: Intermédiaire
tags:
  - csharp
  - winforms
  - evenements
  - ihm
  - formulaires
projets_bts:
  - CreditCeleste
  - CreditCeleste2partie
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index C♯|Index C#]] [[00 - Index par Catégorie|Catégories]] · [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET|← DLL & Interop VB.NET]] [[C♯ - Connexion Base de Données (ADO.NET)|ADO.NET →]]

# C# — WinForms et Événements

> [!info] Pourquoi du comment
> **Windows Forms (WinForms)** est le framework graphique historique de .NET pour créer des applications bureau Windows. Contrairement à un programme Console linéaire (du début à la fin du `Main`), une application WinForms fonctionne en **programmation événementielle** : elle reste en attente dans une boucle de messages Windows (`Application.Run(...)`) et déclenche tes méthodes dès que l'utilisateur clique, tape du texte, sélectionne un élément ou ferme une fenêtre.

---

## 1. Cycle de vie et anatomie d'un formulaire

### Point d'entrée (`Program.cs`)
```csharp
static class Program
{
    [STAThread] // Obligatoire en WinForms (Single-Threaded Apartment pour l'UI et le presse-papiers)
    static void Main()
    {
        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        Application.Run(new frmAccueil()); // Lance la boucle d'événements sur la fenêtre principale
    }
}
```

### Classe partielle (`partial class`)
Chaque formulaire est découpé en **deux fichiers** qui forment une seule classe à la compilation :
- `frmAccueil.Designer.cs` : code généré automatiquement par le concepteur visuel (`InitializeComponent()`, position et propriétés des contrôles). **Ne pas modifier à la main !**
- `frmAccueil.cs` : ton code métier et tes gestionnaires d'événements.

---

## 2. Contrôles essentiels et conventions de nommage

En BTS SIO, tu utilises la notation hongroise légère pour nommer proprement tes contrôles :

| Préfixe | Contrôle WinForms | Propriété clé | Événement principal |
| :--- | :--- | :--- | :--- |
| `frm` | `Form` | `.Text` (titre) | `_Load`, `_FormClosing` |
| `lbl` | `Label` | `.Text` | — |
| `txt` | `TextBox` | `.Text` | `_TextChanged`, `_KeyPress` |
| `btn` | `Button` | `.Enabled`, `.Text` | `_Click` |
| `cbo` | `ComboBox` | `.Items`, `.SelectedItem`, `.Text` | `_SelectedIndexChanged` |
| `grp` | `GroupBox` | `.Controls` (conteneur de radios) | — |
| `rdb` | `RadioButton` | `.Checked`, `.Text` | `_CheckedChanged` |
| `chk` | `CheckBox` | `.Checked` | `_CheckedChanged` |
| `lst` | `ListBox` | `.Items`, `.SelectedItem` | `_SelectedIndexChanged` |
| `dgv` | `DataGridView` | `.DataSource`, `.SelectedRows` | `_CellClick` |
| `dtp` | `DateTimePicker` | `.Value` (`DateTime`) | `_ValueChanged` |
| `tmr` | `Timer` | `.Interval` (ms), `.Enabled` | `_Tick` |

---

## 3. Navigation entre fenêtres et partage d'état

### Non-modal (`Show`) vs Modal (`ShowDialog`)
- **`fen.Show()`** : ouvre la fenêtre en parallèle (l'utilisateur peut cliquer sur l'autre fenêtre si elle n'est pas masquée avec `this.Hide()`).
- **`fen.ShowDialog()`** *(complément indispensable)* : ouvre une boîte de dialogue **modale** (bloque la fenêtre parente tant que l'enfant n'est pas fermé et peut renvoyer un `DialogResult.OK` / `DialogResult.Cancel`).

```csharp
// Exemple avec boîte de dialogue modale + OpenFileDialog
using (OpenFileDialog ofd = new OpenFileDialog())
{
    ofd.Filter = "Fichiers CSV (*.csv)|*.csv|Tous les fichiers (*.*)|*.*";
    if (ofd.ShowDialog() == DialogResult.OK)
    {
        string chemin = ofd.FileName;
        MessageBox.Show($"Fichier sélectionné : {chemin}");
    }
}
```

### Affichage de tableaux avec `DataGridView` (complément)
Pour afficher une `List<Vendeur>` dans un tableau interactif en une seule ligne :
```csharp
dgvVendeurs.DataSource = null;
dgvVendeurs.DataSource = Globales.uneConcession.GetVendeurs(); // Exploite les propriétés publiques (get;) !
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> Dans **`CreditCeleste`** et **`CreditCeleste2partie`** (`C:\BTS\TP\****\C#\CreditCeleste2partie\CreditCeleste\CreditCeleste\`), tu as construit une application WinForms complète multi-fenêtres (`frmAccueil`, `frmIntroduction`, `frmVoiture`, plus `Credit`) :
>
> 1. **Chargement initial (`_Load`) et alimentation d'une `ComboBox`** (`frmIntroduction.cs`) :
> ```csharp
> private void frmIntroduction_Load(object sender, EventArgs e)
> {
>     foreach (Vendeur xVendeur in Globales.uneConcession.GetVendeurs())
>     {
>         cboVendeur.Items.Add(xVendeur.GetInfoVendeur());
>     }
>
>     if (Globales.unClient != null)
>     {
>         cboIdt.Text = Globales.unClient.GetIdentite();
>         txtNom.Text = Globales.unClient.GetNom();
>         txtPrenom.Text = Globales.unClient.GetPrenom();
>     }
> }
> ```
> 2. **Validation de formulaire avec `Focus()` et `MessageBox.Show()`** (`frmIntroduction.cs`) :
> ```csharp
> Boolean verifSaisie()
> {
>     if (string.IsNullOrWhiteSpace(cboIdt.Text))
>     {
>         cboIdt.Focus();
>         MessageBox.Show("Veuillez renseigner votre identité", "Champ manquant",
>             MessageBoxButtons.OK, MessageBoxIcon.Warning);
>         return false;
>     }
>     // ... autres champs
>     return true;
> }
> ```
> 3. **Partage d'état entre formulaires** via `internal static class Globales` (`Globales.uneConcession`, `Globales.unClient`, `Globales.uneVoiture`, `Globales.fenAccueil`, `Globales.fenIntroduction`).
> 4. **Lecture des `RadioButton` d'un `GroupBox`** avec LINQ (`grpAgeVehicule.Controls.OfType<RadioButton>()`).

---

## 5. Points de vigilance

> [!warning] Point de vigilance
> 1. **Processus fantôme lors de `this.Hide()`** : dans `frmAccueil.cs`, si tu caches la fenêtre principale avec `this.Hide()` et que l'utilisateur clique sur la croix rouge `[X]` de `frmIntroduction`, `frmAccueil` reste ouverte mais **invisible** en mémoire : l'application ne se ferme jamais ! Pense à gérer `FormClosed` (ex. `Globales.fenAccueil.Show();` ou `Application.Exit();`).
> 2. **Éviter les instances multiples** : cliquer plusieurs fois sur un bouton faisant `new frmIntroduction().Show()` ouvre plusieurs fenêtres identiques. Utilise soit `ShowDialog()`, soit le pattern **Singleton** (voir [[C♯ - POO - Classes, Encapsulation et Composition]]).
> 3. **Ne jamais supprimer un événement dans `.cs` sans le débrancher dans le Designer** : sinon Visual Studio génère une erreur de compilation dans `.Designer.cs`. Passe par l'onglet *Événements (éclair ⚡)* de la fenêtre Propriétés pour le détacher proprement.
> 4. **Séparer l'IHM du métier** : évite d'écrire les requêtes SQL ou calculs complexes directement dans un `_Click`. Place-les dans des classes dédiées (DAO / Métier).

---

## 🔗 Liens connexes
- [[00 - Index C♯|Index C♯]]
- [[00 - Accueil]]
- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]
- [[VB.NET - WinForms, Événements et Dates]]
- [[C♯ - Tableaux, Listes et LINQ]]

> [!nav] Continuer la lecture
> [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET|← DLL & Interop VB.NET]] [[00 - Index C♯|Index C#]] [[00 - Accueil|Accueil]] [[C♯ - Connexion Base de Données (ADO.NET)|ADO.NET →]]
