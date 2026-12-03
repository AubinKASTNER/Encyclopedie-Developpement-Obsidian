---
langage: SQL
categorie: DML, Transactions & Administration
niveau: Intermédiaire
tags:
  - sql
  - dml
  - dcl
  - transactions
  - acid
  - triggers
  - securite
  - mysqldump
projets_bts:
  - EDUQUIZ
  - JPO
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations|← DQL : SELECT & JOIN]]

# SQL — DML, Transactions, Administration et Sécurité

> [!info] Pourquoi du comment
> Une base de données vit en permanence : on y **insère**, **modifie** et **supprime** des enregistrements (**DML** : *Data Manipulation Language*), on regroupe les opérations critiques en **transactions** pour éviter les états incohérents en cas de panne, et on verrouille l'accès via des **privilèges utilisateurs** (**DCL** : *Data Control Language*) et des requêtes préparées.

---

## 1. Manipulation des données (DML : `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE`)

### Insertion (`INSERT INTO`)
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

### Mise à jour (`UPDATE`) et suppression (`DELETE`)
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

### `DELETE` vs `TRUNCATE`
- **`DELETE FROM table WHERE ...`** : supprime ligne par ligne, respecte les `WHERE`, déclenche les triggers, peut être annulé (`ROLLBACK`), ne remet pas `AUTO_INCREMENT` à 1.
- **`TRUNCATE TABLE table`** : vide **instantanément** toute la table (opération DDL), remet `AUTO_INCREMENT` à 1, ne peut pas être filtré ni annulé par `ROLLBACK`, et est bloqué si une clé étrangère pointe vers la table.

---

## 2. Transactions et propriétés ACID

Imagine un virement bancaire (débiter A, créditer B) ou la création d'un QCM + ses 20 questions : si le serveur plante entre les deux requêtes, la base devient incohérente !
Une **transaction** garantit le « **tout ou rien** » :

```sql
START TRANSACTION;

INSERT INTO qcm (titreQcm, nbQuestionsRequises, idEnseignement)
VALUES ('Évaluation SQL', 10, 1);

SET @dernier_qcm = LAST_INSERT_ID();

INSERT INTO composer (idQcm, idQuestion) VALUES (@dernier_qcm, 1), (@dernier_qcm, 2);

-- Si tout s'est bien passé : on valide définitivement
COMMIT;

-- En cas d'erreur détectée par l'application : on annule TOUT le bloc !
-- ROLLBACK;
```

### Les 4 propriétés **ACID** (incontournable à l'examen BTS SIO !)
- **A — Atomicité** : toutes les instructions de la transaction réussissent ensemble ou aucune n'est appliquée.
- **C — Cohérence** : la base passe d'un état valide à un autre état valide (toutes les contraintes PK/FK/CHECK restent respectées).
- **I — Isolation** : deux transactions concurrentes ne s'interfèrent pas mutuellement.
- **D — Durabilité** : une fois `COMMIT` validé, les données survivent même à une coupure de courant.

---

## 3. Déclencheurs (*Triggers*)

Un **trigger** est un bout de code SQL exécuté automatiquement par le SGBDR `BEFORE` ou `AFTER` un `INSERT`, `UPDATE` ou `DELETE` (ex. audit, contrôle métier, mise à jour d'un compteur).

```sql
DELIMITER //

CREATE TRIGGER trg_verifier_note_before_insert
BEFORE INSERT ON passer
FOR EACH ROW
BEGIN
    IF NEW.noteObtenue < 0 OR NEW.noteObtenue > 20 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Erreur : la note doit être comprise entre 0 et 20.';
    END IF;
END //

DELIMITER ;
```
*(Dans un trigger, `NEW.colonne` représente la nouvelle valeur en cours d'insertion/modification, et `OLD.colonne` l'ancienne valeur lors d'un `UPDATE` ou `DELETE`.)*

---

## 4. Administration (DCL), Sauvegardes et Sécurité

### Gestion des utilisateurs et principe du moindre privilège

> [!example] Dans tes projets BTS
> Dans `EDUQUIZ/database/init.sql`, tu as créé un utilisateur dédié à la base :
> ```sql
> CREATE USER IF NOT EXISTS 'Eduquiz'@'localhost' IDENTIFIED BY '0000';
> GRANT ALL PRIVILEGES ON EDUQUIZ.* TO 'Eduquiz'@'localhost';
> FLUSH PRIVILEGES;
> ```

> [!warning] Point de vigilance — Sécurité DCL dans `init.sql`
> Deux points à corriger impérativement avant toute mise en production :
> 1. **Mot de passe faible en dur (`'0000'`) et versionné dans Git** : utilise un mot de passe fort stocké hors dépôt (fichier `.env` ou variables d'environnement serveur).
> 2. **Principe du moindre privilège** : `GRANT ALL PRIVILEGES` donne à l'application Web le droit de faire `DROP TABLE` ou `ALTER TABLE` ! Si une faille est exploitée, l'attaquant peut détruire toute la base. Un compte applicatif ne doit recevoir que les droits strictement nécessaires (DML) :
> ```sql
> -- ✅ Compte applicatif restreint au strict nécessaire
> CREATE USER IF NOT EXISTS 'eduquiz_app'@'localhost' IDENTIFIED BY 'MotDePasseLongEtAleatoire!2026';
> GRANT SELECT, INSERT, UPDATE, DELETE ON EDUQUIZ.* TO 'eduquiz_app'@'localhost';
> FLUSH PRIVILEGES;
>
> -- Révoquer un privilège ou vérifier les droits accordés :
> REVOKE DELETE ON EDUQUIZ.role FROM 'eduquiz_app'@'localhost';
> SHOW GRANTS FOR 'eduquiz_app'@'localhost';
> ```

### Sauvegardes et restauration avec `mysqldump`
En administration de BDD, une sauvegarde n'existe vraiment que si tu as testé sa restauration !
```bash
# Sauvegarde complète (avec transactions cohérentes InnoDB et routines/triggers)
mysqldump -u root -p --single-transaction --routines --triggers EDUQUIZ > backup_eduquiz_2026-11-30.sql

# Restauration depuis la sauvegarde
mysql -u root -p EDUQUIZ < backup_eduquiz_2026-11-30.sql
```

### Protection contre les injections SQL côté applicatif
La sécurité ne s'arrête pas au serveur SQL : côté code (PHP, Python, C#, VB.NET), **n'insère jamais** une variable utilisateur directement dans une chaîne SQL. Utilise **systématiquement des requêtes préparées / paramétrées** :
- **PHP (PDO)** : `$stmt = $pdo->prepare('SELECT * FROM utilisateur WHERE emailUtilisateur = :email');` → voir [[PHP - Connexion Base de Données (PDO et mysqli)]] et [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]].
- **C# / VB.NET (ADO.NET)** : `cmd.Parameters.AddWithValue("@email", email);` → voir [[C♯ - Connexion Base de Données (ADO.NET)]] et [[VB.NET - Connexion Base de Données (ADO.NET)]].
- **Python (`sqlite3`)** : `cur.execute("SELECT * FROM rendez_vous WHERE email = ?", (email,))` → voir [[Python - Fichiers, JSON, Dates, SMTP et SQLite]].

---

## 🔗 Liens connexes
- [[00 - Index SQL|Index SQL]]
- [[Diagrammes - Merise (MCD, MLD, MPD et Dictionnaire de Données)]] — Contraintes d'intégrité définies dès la conception Merise
- [[00 - Accueil]]
- [[SQL - DDL - Création de Tables, Types et Contraintes]]
- [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations]]
- [[PHP - Connexion Base de Données (PDO et mysqli)]]
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]]
- [[C♯ - Connexion Base de Données (ADO.NET)]]

> [!nav] Continuer la lecture
> [[SQL - DQL - Requêtes SELECT, Jointures et Agrégations|← DQL : SELECT & JOIN]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]]
