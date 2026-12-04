---
langage: SQL
categorie: DML, Transactions & Administration
niveau: Intermédiaire
tags:
  - sql
  - dcl
  - securite
  - mysqldump
  - injection-sql
projets_bts:
  - EDUQUIZ
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[09 - SQL - Transactions|← Transactions]]

# 10 - SQL - Sécurité

> [!info] Pourquoi du comment
> Sécuriser une base de données repose sur 3 piliers : verrouiller les comptes avec le **principe du moindre privilège** (**DCL** : *Data Control Language*), assurer des **sauvegardes testées** (`mysqldump`), et empêcher les **injections SQL** côté applicatif via des requêtes préparées.

---

## 1. Gestion des utilisateurs et principe du moindre privilège (DCL)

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

---

## 2. Sauvegardes et restauration avec `mysqldump`

En administration de BDD, une sauvegarde n'existe vraiment que si tu as testé sa restauration !
```bash
# Sauvegarde complète (avec transactions cohérentes InnoDB et routines/triggers)
mysqldump -u root -p --single-transaction --routines --triggers EDUQUIZ > backup_eduquiz_2026-11-30.sql

# Restauration depuis la sauvegarde
mysql -u root -p EDUQUIZ < backup_eduquiz_2026-11-30.sql
```

---

## 3. Protection contre les injections SQL côté applicatif

La sécurité ne s'arrête pas au serveur SQL : côté code (PHP, Python, C#, VB.NET), **n'insère jamais** une variable utilisateur directement dans une chaîne SQL. Utilise **systématiquement des requêtes préparées / paramétrées** :
- **PHP (PDO)** : `$stmt = $pdo->prepare('SELECT * FROM utilisateur WHERE emailUtilisateur = :email');` → voir [[00 - Index PHP|Index PHP]].
- **C# / VB.NET (ADO.NET)** : `cmd.Parameters.AddWithValue("@email", email);` → voir [[00 - Index C♯|Index C#]] et [[00 - Index VB.NET|Index VB.NET]].
- **Python (`sqlite3`)** : `cur.execute("SELECT * FROM rendez_vous WHERE email = ?", (email,))` → voir [[00 - Index Python|Index Python]].

---

> [!nav] Continuer la lecture
> [[09 - SQL - Transactions|← Transactions]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]]
