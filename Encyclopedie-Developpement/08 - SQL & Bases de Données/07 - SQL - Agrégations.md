---
langage: SQL
categorie: DQL (Interrogation de Données)
niveau: Intermédiaire
tags:
  - sql
  - dql
  - group-by
  - having
  - agregations
  - sous-requetes
projets_bts:
  - LOCAFLOT (SQL_Decouverte_GROUP_BY)
  - EDUQUIZ
  - Cassin-SIO25-BDD-KastnerAubin
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[06 - SQL - Jointures|← Jointures]] [[08 - SQL - DML|DML →]]

# 07 - SQL - Agrégations

> [!info] Pourquoi du comment
> Les fonctions d'agrégation (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`), les regroupements (`GROUP BY` / `HAVING`) et les **sous-requêtes** (`IN`, `EXISTS`, scalaires) permettent de produire des statistiques, des classements et des filtres avancés sur tes données.

---

## 1. Fonctions d'agrégation, `GROUP BY` et `HAVING`

Les 5 fonctions d'agrégation standard : `COUNT(*)` (ou `COUNT(colonne)` qui ignore les `NULL`), `SUM()`, `AVG()`, `MIN()`, `MAX()`.

> [!example] Dans tes projets BTS
> Dans `SQL_Decouverte_GROUP_BY` (base **LOCAFLOT**), tu as découvert les regroupements sur les embarcations :
> ```sql
> -- Nombre d'embarcations par couleur
> SELECT couleur, COUNT(numembarcation) AS nb_embarcations
> FROM embarcation
> GROUP BY couleur;
>
> -- Nombre d'embarcations par type (avec jointure explicite sur typembarcation)
> SELECT t.nomtype, COUNT(e.numembarcation) AS total
> FROM typembarcation AS t
> LEFT JOIN embarcation AS e ON t.codetype = e.codetype
> GROUP BY t.codetype, t.nomtype
> HAVING COUNT(e.numembarcation) >= 3
> ORDER BY total DESC;
> ```

### Différence cruciale : `WHERE` vs `HAVING`
- **`WHERE`** filtre les lignes **avant** le regroupement (on ne peut pas y mettre `COUNT()` ou `AVG()`).
- **`HAVING`** filtre les groupes **après** le `GROUP BY` (ex. `HAVING AVG(noteObtenue) >= 12`).

> [!tip] Bonne pratique — Règle du `GROUP BY`
> Toute colonne présente dans le `SELECT` qui n'est **pas** dans une fonction d'agrégation (`COUNT`, `SUM`, `AVG`...) **doit** apparaître dans le `GROUP BY` (mode strict `ONLY_FULL_GROUP_BY` de MySQL 8 et PostgreSQL).

---

## 2. Les Sous-requêtes (`IN`, `EXISTS`, scalaire)

Une sous-requête est un `SELECT` imbriqué dans un autre `SELECT`.

```sql
-- 1. Sous-requête avec IN : QCM déjà passés par au moins un étudiant
SELECT titreQcm
FROM qcm
WHERE idQcm IN (SELECT DISTINCT idQcm FROM passer);

-- 2. Sous-requête corrélée avec EXISTS (souvent plus rapide sur de gros volumes)
-- Étudiants qui n'ont encore passé AUCUN QCM
SELECT u.nomUtilisateur, u.prenomUtilisateur
FROM utilisateur u
WHERE NOT EXISTS (
    SELECT 1
    FROM passer p
    WHERE p.idUtilisateur = u.idUtilisateur
);

-- 3. Sous-requête scalaire : notes strictement supérieures à la moyenne générale
SELECT idUtilisateur, idQcm, noteObtenue
FROM passer
WHERE noteObtenue > (SELECT AVG(noteObtenue) FROM passer);
```

### Exemple réel de sous-requêtes imbriquées (`camping/reqetesSQL.md`)

```sql
SELECT E.numEmplacement
FROM Emplacements E
JOIN TypesEmplacements TE ON E.idType = TE.idType
WHERE TE.typeEmplacement LIKE '%ombre%'
  AND E.numEmplacement IN (
      SELECT numEmplacement
      FROM ACommeServices
      WHERE idTypeService = (
          SELECT idTypeService FROM TypesServices WHERE nomTypeService = 'Électricité'
      )
  );
```

---

> [!nav] Continuer la lecture
> [[06 - SQL - Jointures|← Jointures]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[08 - SQL - DML|DML →]]
