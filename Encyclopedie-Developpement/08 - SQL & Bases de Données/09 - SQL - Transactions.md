---
langage: SQL
categorie: DML, Transactions & Administration
niveau: Intermédiaire
tags:
  - sql
  - transactions
  - acid
  - triggers
projets_bts:
  - EDUQUIZ
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index SQL|Index SQL]] [[00 - Index par Catégorie|Catégories]] · [[08 - SQL - DML|← DML]] [[10 - SQL - Sécurité|Sécurité →]]

# 09 - SQL - Transactions

> [!info] Pourquoi du comment
> Imagine un virement bancaire (débiter A, créditer B) ou la création d'un QCM + ses 20 questions : si le serveur plante entre les deux requêtes, la base devient incohérente ! Les **transactions** garantissent le « **tout ou rien** », tandis que les **triggers** automatisent des contrôles métier côté SGBDR.

---

## 1. Transactions (`START TRANSACTION`, `COMMIT`, `ROLLBACK`)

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

## 2. Déclencheurs (*Triggers*)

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

> [!nav] Continuer la lecture
> [[08 - SQL - DML|← DML]] [[00 - Index SQL|Index SQL]] [[00 - Accueil|Accueil]] [[10 - SQL - Sécurité|Sécurité →]]
