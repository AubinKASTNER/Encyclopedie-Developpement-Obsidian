---
langage: SQL
categorie: DQL (Interrogation de Données)
niveau: Intermédiaire
tags:
  - sql
  - dql
  - jointures
  - inner-join
  - left-join
projets_bts:
  - EDUQUIZ
  - TD2_SQL (Voyages)
  - Cassin-SIO25-BDD-KastnerAubin
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[05 - SQL - SELECT|← SELECT]] [[07 - SQL - Agrégations|Agrégations →]]

# 06 - SQL - Jointures

> [!info] Pourquoi du comment
> Les données étant réparties en tables normalisées, les **jointures** (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`) permettent de les réunir selon leurs clés primaires et étrangères.

---

## 1. Les types de jointures

| Type de jointure | Lignes conservées dans le résultat | Cas d'usage typique |
| :--- | :--- | :--- |
| **`INNER JOIN`** | Uniquement les lignes qui ont une **correspondance des deux côtés**. | Lister les QCM avec leur enseignement et leur professeur. |
| **`LEFT JOIN`** | **Toutes** les lignes de la table de gauche + correspondances à droite (`NULL` sinon). | Lister **tous** les étudiants, même ceux qui n'ont passé aucun QCM ! |
| **`RIGHT JOIN`** | Inverse de `LEFT JOIN` (on préfère réécrire en `LEFT JOIN` pour la lisibilité). | Rare en pratique. |

---

## 2. Exemple concret sur ton schéma EDUQUIZ

```sql
-- Tous les utilisateurs avec le nom de leur rôle et leur classe éventuelle
-- (LEFT JOIN sur classe car un enseignant/admin peut avoir idClasse = NULL !)
SELECT
    u.prenomUtilisateur,
    u.nomUtilisateur,
    r.nomRole,
    c.nomClasse
FROM utilisateur AS u
INNER JOIN role AS r   ON u.idRole = r.idRole
LEFT JOIN  classe AS c ON u.idClasse = c.idClasse
ORDER BY u.nomUtilisateur ASC;
```

---

## 3. Exemples réels de tes exercices BDD (`GitHub/Cassin-SIO25-BDD-KastnerAubin`)

> [!example] Dans tes projets BTS
> Dans tes dossiers **`camping`** et **`parcellesCulturales`**, tu as pratiqué les jointures multiples, les **fonctions chaînes/dates** (`LEFT`, `MONTH`) et les **colonnes calculées avec alias** :

```sql
-- Fonctions chaînes & dates (camping/reqetesSQL.md)
SELECT nomClient, prenomClient
FROM Clients
WHERE LEFT(codePostal, 2) IN ('75', '77', '78', '91', '92', '93', '94', '95');

SELECT DISTINCT C.nomClient, C.prenomClient
FROM Clients C
JOIN Reservations R ON C.idClient = R.idClient
JOIN Concerne Cc ON R.idReservation = Cc.idReservation
WHERE MONTH(Cc.dateDebutSejour) = 7;

-- Colonne calculée avec alias (parcellesCulturales/Requêtes SQL.md)
SELECT Parcelle.nom, Production.nom, (produire.quantite / Parcelle.surface) AS rendement
FROM Parcelle
JOIN produire   ON Parcelle.Id   = produire.IdParcelle
JOIN Production ON Production.Id = produire.IdProduction;
```

---

## 4. Point de vigilance : produit cartésien involontaire

> [!warning] Point de vigilance — Produit cartésien involontaire (`TD2_SQL`)
> ```sql
> -- ❌ Sans condition de jointure, chaque agence est combinée avec TOUS les voyages !
> SELECT * FROM AGENCES, VOYAGES, NBPLACES;
>
> -- ✅ Toujours utiliser INNER JOIN ... ON ... explicite :
> SELECT a.Nom_agence, v.Destination
> FROM AGENCES a
> INNER JOIN VOYAGES v ON a.Code_agence = v.Code_agence;
> ```

---

> [!nav] Continuer la lecture
> [[05 - SQL - SELECT|← SELECT]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[07 - SQL - Agrégations|Agrégations →]]
