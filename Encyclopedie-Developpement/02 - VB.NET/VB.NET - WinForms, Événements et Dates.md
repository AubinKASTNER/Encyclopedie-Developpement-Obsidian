---
langage: VB.NET
categorie: Interface Graphique
niveau: Intermédiaire
tags:
  - vbnet
  - winforms
  - evenements
  - handles
  - dates
  - timer
projets_bts:
  - Calcul
  - Chronometre
  - PIZZA_VB
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Index par Catégorie|Catégories]] · [[VB.NET - Procédures, Fonctions et POO (DLL)|← Fonctions & POO (DLL)]] [[VB.NET - Connexion Base de Données (ADO.NET)|ADO.NET →]]

# VB.NET — WinForms, Événements et Dates

> [!info] Pourquoi du comment
> En WinForms VB.NET, la liaison entre un contrôle (bouton, zone de texte, case à cocher) et sa méthode gestionnaire d'événement se fait directement dans le code grâce au mot-clé **`Handles`**. C'est l'un des grands points forts ergonomiques de VB.NET : une **seule** méthode peut écouter simultanément plusieurs contrôles grâce à `Handles chk1.CheckedChanged, chk2.CheckedChanged, ...` et identifier quel contrôle a déclenché l'événement via le paramètre `sender`.

---

## 1. Le mot-clé `Handles` (simple et multi-contrôles)

```vbnet
' Gestionnaire unique pour 6 CheckBox différentes !
Private Sub chkIngredient_CheckedChanged(ByVal sender As Object, ByVal e As EventArgs) _
    Handles chkChampignon.CheckedChanged, chkFromage.CheckedChanged, chkOignons.CheckedChanged,
            chkOlives.CheckedChanged, chkPoivron.CheckedChanged, chkTomate.CheckedChanged

    Dim caseCliquee As CheckBox = TryCast(sender, CheckBox)
    ' ...
End Sub
```

- **`sender`** : contient une référence vers le contrôle exact qui a déclenché l'événement.
- **`TryCast(sender, CheckBox)`** : convertit proprement `sender` en `CheckBox` (renvoie `Nothing` si ce n'est pas une `CheckBox`, sans planter).
- **`e`** : transporte les informations spécifiques de l'événement (ex. `KeyPressEventArgs` contient `e.KeyChar` et `e.Handled`).

---

## 2. Filtrer la saisie clavier (`KeyPress`) et calculs sécurisés

L'événement `KeyPress` s'exécute **avant** que le caractère tapé n'apparaisse dans le `TextBox`. Mettre `e.Handled = True` annule la frappe !

```vbnet
' ✅ Version complète : autorise les chiffres, les touches de contrôle (Backspace !) et une seule virgule
Private Sub txtNombre_KeyPress(sender As Object, e As KeyPressEventArgs) Handles zt1.KeyPress, zt2.KeyPress
    Dim tb As TextBox = TryCast(sender, TextBox)
    Dim estVirguleValide As Boolean = (e.KeyChar = ","c AndAlso tb IsNot Nothing AndAlso Not tb.Text.Contains(","))

    If Not Char.IsDigit(e.KeyChar) AndAlso Not Char.IsControl(e.KeyChar) AndAlso Not estVirguleValide Then
        e.Handled = True ' Bloque le caractère
    End If
End Sub
```

Et lors d'une opération (comme une division), on utilise **`Double.TryParse`** et on vérifie le dénominateur :

```vbnet
Private Sub cmdDivision_Click(sender As Object, e As EventArgs) Handles cmdDivision.Click
    Dim a, b As Double
    If Not Double.TryParse(zt1.Text, a) OrElse Not Double.TryParse(zt2.Text, b) Then
        MessageBox.Show("Veuillez saisir deux nombres valides.", "Erreur", MessageBoxButtons.OK, MessageBoxIcon.Warning)
        Return
    End If
    If b = 0 Then
        MessageBox.Show("Division par zéro impossible !", "Erreur mathématique", MessageBoxButtons.OK, MessageBoxIcon.Error)
        Return
    End If
    lblResultat.Text = (a / b).ToString("F2")
End Sub
```

---

## 3. Dates, Chronomètre et Composant `Timer`

### Manipulation de `DateTime` en VB.NET
- **`Now`** (ou `DateTime.Now`) : date et heure actuelles.
- **`Format(Now, "HH:mm:ss")`** (ou `Now.ToString("HH:mm:ss")`) : ⚠️ **`HH`** majuscule = format **24 heures** (`14:30:05`), tandis que **`hh`** minuscule = format **12 heures** (`02:30:05`) !
- **`DateDiff(DateInterval.Second, Debut, Fin)`** : écart en secondes entre deux dates (ou en .NET moderne : `Dim duree As TimeSpan = Fin - Debut`, puis `duree.TotalSeconds`).

### Complément indispensable : le composant `Timer` (affichage en temps réel !)
Dans ton projet `Chronometre`, le temps écoulé ne s'affiche qu'au clic sur *Fin*. Pour afficher un chronomètre qui défile **en direct chaque seconde**, on glisse un composant `Timer` (`tmrChrono`) sur le formulaire :

```vbnet
Private debut As DateTime

Private Sub cmdDebut_Click(sender As Object, e As EventArgs) Handles cmdDebut.Click
    debut = DateTime.Now
    tmrChrono.Interval = 1000 ' 1000 ms = 1 seconde
    tmrChrono.Start()         ' ou tmrChrono.Enabled = True
End Sub

Private Sub tmrChrono_Tick(sender As Object, e As EventArgs) Handles tmrChrono.Tick
    Dim ecoule As TimeSpan = DateTime.Now - debut
    lblTpsEcoule.Text = ecoule.ToString("hh\:mm\:ss")
End Sub

Private Sub cmdFin_Click(sender As Object, e As EventArgs) Handles cmdFin.Click
    tmrChrono.Stop()
End Sub
```

---

## 4. Ce que tu as pratiqué en BTS

> [!example] Dans tes projets BTS
> - **`Calcul`** (`C:\BTS\TP\****\VB\Calcul\Calcul\Calcul\Form1.vb`) : mini-calculatrice 4 opérations utilisant `KeyPress` (`Char.IsDigit(e.KeyChar)`, `e.Handled = True`) et `Val(zt1.Text)`.
> - **`Chronometre`** (`C:\BTS\TP\****\VB\Chronometre\Chronometre\Chronometre\Form1.vb`) : gestion de l'état des boutons (`cmdDebut.Enabled = False`, `cmdFin.Enabled = True`), capture de `Debut = Now` / `Fin = Now`, `Format(Now, "hh:mm:ss")` et `DateDiff(DateInterval.Second, Debut, Fin)` :
>
> ```vbnet
> ' Extrait réel de Chronometre/Form1.vb
> Private Sub cmdFin_Click(sender As Object, e As EventArgs) Handles cmdFin.Click
>     Fin = Now
>     lblFin.Text = Format(Now, "hh:mm:ss")
>     TempsEcoule = DateDiff(DateInterval.Second, Debut, Fin)
>     lblTpsEcoule.Text = TempsEcoule
>     cmdDebut.Enabled = True
>     cmdFin.Enabled = False
> End Sub
> ```
> - **`PIZZA_VB`** (`C:\BTS\TP\****\VB\PIZZA_VB\PIZZA_VB\Form1.vb`) : `Handles` multi-contrôles sur 6 `CheckBox`, limitation dynamique à 4 ingrédients maximum avec décochage automatique (`chk.Checked = False`) et alerte `MessageBox.Show(..., MessageBoxButtons.OK, MessageBoxIcon.Exclamation)`.

---

## 5. Points de vigilance (bugs réels rencontrés en TP)

> [!warning] Point de vigilance
> 1. **Impossible d'effacer dans `Calcul/Form1.vb` !**
>    ```vbnet
>    ' ❌ Bug réel : bloque aussi la touche Retour arrière (Backspace) !
>    If Not Char.IsDigit(e.KeyChar) Then e.Handled = True
>    ```
>    **Correction** : ajoute `AndAlso Not Char.IsControl(e.KeyChar)` pour autoriser `Backspace` et `Ctrl+C / Ctrl+V`.
> 2. **Division par zéro non contrôlée dans `Calcul/Form1.vb`** : `Val(zt1.Text) / Val(zt2.Text)` affiche `"Infini"` (ou `"NaN"` pour `0 / 0`) si `zt2` est vide ou vaut `0`. Teste toujours `b = 0` avant de diviser !
> 3. **Ne jamais utiliser `End` pour quitter (`Chronometre/Form1.vb`, ligne 35)** : l'instruction VB historique `End` tue brutalement le processus sans déclencher les événements `FormClosing` ni libérer les fichiers/connexions BDD ! Utilise **toujours `Application.Exit()`** (ou `Me.Close()` sur la fenêtre principale).
> 4. **Format 12h vs 24h dans `Chronometre`** : `Format(Now, "hh:mm:ss")` affiche `02:15:00` à 14h15 ! Utilise **`"HH:mm:ss"`** (majuscules) pour avoir l'heure sur 24h.

---

## 🔗 Liens connexes
- [[00 - Index VB.NET|Index VB.NET]]
- [[00 - Accueil]]
- [[VB.NET - Bases, Variables, Conditions et Boucles]]
- [[VB.NET - Connexion Base de Données (ADO.NET)]]
- [[C♯ - WinForms et Événements]]
- [[C♯ - Dates, Exceptions et Fichiers]]

> [!nav] Continuer la lecture
> [[VB.NET - Procédures, Fonctions et POO (DLL)|← Fonctions & POO (DLL)]] [[00 - Index VB.NET|Index VB.NET]] [[00 - Accueil|Accueil]] [[VB.NET - Connexion Base de Données (ADO.NET)|ADO.NET →]]
