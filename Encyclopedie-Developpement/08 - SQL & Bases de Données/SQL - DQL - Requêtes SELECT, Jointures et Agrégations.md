---
langage: SQL
categorie: DQL (Interrogation de Données)
niveau: Intermédiaire
tags:
  - sql
  - dql
  - select
  - jointures
  - group-by
  - having
  - sous-requetes
projets_bts:
  - LOCAFLOT (SQL_Decouverte_GROUP_BY)
  - TD2_SQL (Voyages)
  - TP1 SQL (Pizzéria SIONE)
  - JPO
  - EDUQUIZ
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[SQL - DDL - Création de Tables, Types et Contraintes|← DDL : Tables]] [[SQL - DML, Transactions, Administration et Sécurité|DML & Transactions →]]

# SQL — DQL : Requêtes `SELECT`, Jointures et Agrégations

> [!info] Pourquoi du comment
> Le **DQL** (*Data Query Language*) repose sur l'instruction **`SELECT`**, qui permet d'extraire, filtrer, croiser, regrouper et trier les données réparties dans plusieurs tables.
> Comprendre l'**ordre logique d'exécution** d'un `SELECT` évite 90 % des erreurs de débutant (comme confondre `WHERE` et `HAVING`).

---

## 1. Syntaxe complète et ordre logique d'exécution

On **écrit** la requête dans cet ordre :
```sql
SELECT DISTINCT colonne1, COUNT(*) AS nb
FROM table_principale AS t1
INNER JOIN autre_table AS t2 ON t1.id = t2.id_t1
WHERE t1.statut = 'ACTIF'
GROUP BY colonne1
HAVING COUNT(*) >= 2
ORDER BY nb DESC
LIMIT 10 OFFSET 0;
```

Mais le SGBDR l'**exécute** logiquement dans cet ordre :
`FROM` + `JOIN` → `WHERE` (filtre les **lignes**) → `GROUP BY` (regroupe) → `HAVING` (filtre les **groupes**) → `SELECT` (+ alias `AS` et `DISTINCT`) → `ORDER BY` → `LIMIT / OFFSET`.

---

## 2. Filtrage (`WHERE`), tri (`ORDER BY`) et dédoublonnage (`DISTINCT`)

> [!example] Dans tes projets BTS
> Tu as pratiqué ces clauses dans `TD2_SQL` (base `AGENCES / VOYAGES / CLIENT / RESERVATIONS`), `TP1 SQL` (pizzéria) et `JPO/get_formation.php` (`SELECT SigleFormation FROM FORMATION`) :
> ```sql
> -- Villes uniques en majuscules, triées par ordre alphabétique
> SELECT DISTINCT UPPER(Ville_agence) AS ville
> FROM AGENCES
> ORDER BY ville ASC;
>
> -- Voyages dans une plage de prix et certaines destinations
> SELECT Code_voyage, Destination, Prix_voyage
> FROM VOYAGES
> WHERE Prix_voyage BETWEEN 1000 AND 2400
>   AND Destination IN ('Rome', 'Madrid', 'Lisbonne')
>   AND Code_agence != 'AG01'
> ORDER BY Prix_voyage DESC
> LIMIT 5;
> ```

### Opérateurs de filtrage à maîtriser
- **Nullité** : `IS NULL` / `IS NOT NULL` (jamais `= NULL`, qui renvoie toujours *inconnu* !).
- **Intervalle** : `BETWEEN a AND b` (bornes incluses).
- **Liste** : `IN ('A', 'B', 'C')` / `NOT IN (...)`.
- **Motifs texte (`LIKE`)** :
  - `%` remplace **0, 1 ou plusieurs caractères** (ex. `LIKE '13%'` → commence par `13` ; `LIKE '%BTS%'` → contient `BTS`).
  - `_` remplace **exactement 1 caractère** (ex. `LIKE 'C___'` → `C` suivi de 3 caractères comme `C014`).

---

## 3. Les Jointures (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`)

Les données étant réparties en tables normalisées, les **jointures** permettent de les réunir selon leurs clés primaires et étrangères.

| Type de jointure | Lignes conservées dans le résultat | Cas d'usage typique |
| :--- | :--- | :--- |
| **`INNER JOIN`** | Uniquement les lignes qui ont une **correspondance des deux côtés**. | Lister les QCM avec leur enseignement et leur professeur. |
| **`LEFT JOIN`** | **Toutes** les lignes de la table de gauche + correspondances à droite (`NULL` sinon). | Lister **tous** les étudiants, même ceux qui n'ont passé aucun QCM ! |
| **`RIGHT JOIN`** | Inverse de `LEFT JOIN` (on préfère réécrire en `LEFT JOIN` pour la lisibilité). | Rare en pratique. |

### Exemple concret sur ton schéma EDUQUIZ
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

## 4. Fonctions d'agrégation, `GROUP BY` et `HAVING`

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

## 5. Les Sous-requêtes (`IN`, `EXISTS`, scalaire)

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

### Exemples réels de tes exercices BDD (`GitHub/Cassin-SIO25-BDD-KastnerAubin`)

Dans tes dossiers **`camping`** et **`parcellesCulturales`**, tu as pratiqué les **fonctions chaînes/dates** (`LEFT`, `MONTH`), les **colonnes calculées avec alias** et les **sous-requêtes imbriquées** :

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

-- Sous-requêtes imbriquées (camping/reqetesSQL.md)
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

-- Colonne calculée avec alias (parcellesCulturales/Requêtes SQL.md)
SELECT Parcelle.nom, Production.nom, (produire.quantite / Parcelle.surface) AS rendement
FROM Parcelle
JOIN produire   ON Parcelle.Id   = produire.IdParcelle
JOIN Production ON Production.Id = produire.IdProduction;
```

---

## 6. Points de vigilance & erreurs rencontrées dans tes TD BTS

> [!warning] Point de vigilance — 4 pièges réels vus dans `TD2_SQL` et `JPO.sql`
>
> 1. **Wildcard Access `*` vs SQL standard `%`** (`TD2_SQL`) :
>    Microsoft Access utilise `LIKE '13*'`, mais **MySQL / PostgreSQL / SQL Server / SQLite** utilisent **`%`** (`LIKE '13%'`) et `_` pour un seul caractère. Ne confonds pas les deux en examen !
>
> 2. **Produit cartésien involontaire** (`TD2_SQL`) :
>    ```sql
>    -- ❌ Sans condition de jointure, chaque agence est combinée avec TOUS les voyages !
>    SELECT * FROM AGENCES, VOYAGES, NBPLACES;
>
>    -- ✅ Toujours utiliser INNER JOIN ... ON ... explicite :
>    SELECT a.Nom_agence, v.Destination
>    FROM AGENCES a
>    INNER JOIN VOYAGES v ON a.Code_agence = v.Code_agence;
>    ```
>
> 3. **Oubli de `DISTINCT`, faute de frappe `ORDY BY` et guillemets doubles `"`** :
>    - Ajoute `SELECT DISTINCT` dès qu'une question demande « la liste des villes / catégories » sans doublon (oublié en Q1 de `TD2_SQL`).
>    - En SQL standard, les chaînes de caractères s'écrivent entre **guillemets simples `'SIO'`** (et non doubles `"SIO"` comme dans `JPO.sql` : les guillemets doubles servent aux identifiants de colonnes/tables en SQL ANSI !).
>
> 4. **Guillemets autour des nombres** (`TD2_SQL`) :
>    ```sql
>    -- ❌ Comparaison alphabétique potentiellement fausse ('200' > '1000' en texte !)
>    WHERE Prix_voyage > '1000'
>    -- ✅ Comparaison numérique directe sans guillemets :
>    WHERE Prix_voyage BETWEEN 1000 AND 2400
>    ```

---

## 🔗 Liens connexes
- [[00 - Index SQL|Index SQL]]
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] — Lire le MLD (PK/FK et tables N-N) pour construire tes `JOIN` sans erreur
- [[00 - Accueil]]
- [[SQL - Modélisation (MCD, MLD, Normalisation et Intégrité)]]
- [[SQL - DDL - Création de Tables, Types et Contraintes]]
- [[SQL - DML, Transactions, Administration et Sécurité]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]

> [!nav] Continuer la lecture
> [[SQL - DDL - Création de Tables, Types et Contraintes|← DDL : Tables]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[SQL - DML, Transactions, Administration et Sécurité|DML & Transactions →]]
