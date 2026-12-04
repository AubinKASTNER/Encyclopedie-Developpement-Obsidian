---
langage: SQL
categorie: DQL (Interrogation de Données)
niveau: Intermédiaire
tags:
  - sql
  - dql
  - select
  - where
  - order-by
  - like
projets_bts:
  - TD2_SQL (Voyages)
  - TP1 SQL (Pizzéria SIONE)
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[04 - SQL - Contraintes|← Contraintes]] [[06 - SQL - Jointures|Jointures →]]

# 05 - SQL - SELECT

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

## 3. Points de vigilance repérés dans tes TD BTS

> [!warning] Point de vigilance — 3 pièges réels vus dans `TD2_SQL` et `JPO.sql`
> 1. **Wildcard Access `*` vs SQL standard `%`** (`TD2_SQL`) :
>    Microsoft Access utilise `LIKE '13*'`, mais **MySQL / PostgreSQL / SQL Server / SQLite** utilisent **`%`** (`LIKE '13%'`) et `_` pour un seul caractère. Ne confonds pas les deux en examen !
> 2. **Oubli de `DISTINCT`, faute de frappe `ORDY BY` et guillemets doubles `"`** :
>    - Ajoute `SELECT DISTINCT` dès qu'une question demande « la liste des villes / catégories » sans doublon (oublié en Q1 de `TD2_SQL`).
>    - En SQL standard, les chaînes de caractères s'écrivent entre **guillemets simples `'SIO'`** (et non doubles `"SIO"` comme dans `JPO.sql` : les guillemets doubles servent aux identifiants de colonnes/tables en SQL ANSI !).
> 3. **Guillemets autour des nombres** (`TD2_SQL`) :
>    ```sql
>    -- ❌ Comparaison alphabétique potentiellement fausse ('200' > '1000' en texte !)
>    WHERE Prix_voyage > '1000'
>    -- ✅ Comparaison numérique directe sans guillemets :
>    WHERE Prix_voyage BETWEEN 1000 AND 2400
>    ```

---

> [!nav] Continuer la lecture
> [[04 - SQL - Contraintes|← Contraintes]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[06 - SQL - Jointures|Jointures →]]
