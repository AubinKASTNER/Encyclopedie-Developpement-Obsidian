---
langage: SQL
categorie: DML, Transactions & Administration
niveau: Intermédiaire
tags:
  - sql
  - dml
  - insert
  - update
  - delete
  - truncate
projets_bts:
  - EDUQUIZ
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[07 - SQL - Agrégations|← Agrégations]] [[09 - SQL - Transactions|Transactions →]]

# 08 - SQL - DML

> [!info] Pourquoi du comment
> Une base de données vit en permanence : le **DML** (*Data Manipulation Language* / LMD) regroupe les instructions qui **insèrent** (`INSERT`), **modifient** (`UPDATE`) et **suppriment** (`DELETE`) les enregistrements.

---

## 1. Insertion (`INSERT INTO`)

Précise **toujours** la liste des colonnes (pour ne pas casser la requête si l'ordre des colonnes change).

> [!example] Dans tes projets BTS
> Dans `****/JPO/JPO.sql`, tu utilises l'`INSERT` multi-lignes pour insérer les 28 formations en une seule requête (beaucoup plus rapide que 28 `INSERT` séparés !). Version propre avec guillemets simples SQL standard :
> ```sql
> INSERT INTO FORMATION (NumFormation, NumSalle, SigleFormation, IntituleFormation)
> VALUES
>     (10, 'C014', 'SIO', 'BTS, Services Informatiques aux Organisations'),
>     (11, 'C119', 'SAM', 'BTS, Support à l''Action Managériale');
> -- Note : pour échapper une apostrophe dans une chaîne SQL, on la double : ''
> ```

---

## 2. Mise à jour (`UPDATE`) et suppression (`DELETE`)

```sql
-- Modifier une ligne précise
UPDATE utilisateur
SET idClasse = 2, emailUtilisateur = 'aubin.kastner@lycee-cassin.fr'
WHERE idUtilisateur = 14;

-- Supprimer une ligne précise
DELETE FROM passer
WHERE idUtilisateur = 14 AND idQcm = 3;
```

> [!warning] Point de vigilance — Le danger mortel d'oublier `WHERE` !
> Un `UPDATE utilisateur SET idRole = 1;` ou `DELETE FROM utilisateur;` **sans clause `WHERE`** modifie ou efface **TOUTE LA TABLE** instantanément !
> **Réflexe de pro** : teste d'abord ta condition avec un `SELECT * FROM ... WHERE ...;` avant de lancer un `UPDATE` ou un `DELETE` en production, ou exécute-le dans une transaction (`START TRANSACTION; ... ROLLBACK;` pour tester).

---

## 3. `DELETE` vs `TRUNCATE`

- **`DELETE FROM table WHERE ...`** : supprime ligne par ligne, respecte les `WHERE`, déclenche les triggers, peut être annulé (`ROLLBACK`), ne remet pas `AUTO_INCREMENT` à 1.
- **`TRUNCATE TABLE table`** : vide **instantanément** toute la table (opération DDL), remet `AUTO_INCREMENT` à 1, ne peut pas être filtré ni annulé par `ROLLBACK`, et est bloqué si une clé étrangère pointe vers la table.

---

> [!nav] Continuer la lecture
> [[07 - SQL - Agrégations|← Agrégations]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[09 - SQL - Transactions|Transactions →]]
