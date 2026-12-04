---
langage: Linux
categorie: Scripting & Automatisation
niveau: Avancé
tags:
  - linux
  - cron
  - crontab
  - sauvegarde
  - mysqldump
  - automatisation
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[11 - Linux - Bash|← Bash]] [[00 - Index Linux|Index Linux →]]

# ⏰ Linux — Automatisation (`Cron`) et Sauvegarde MariaDB

> [!info] Pourquoi du comment
> Écrire un script de sauvegarde est une bonne première étape, mais il ne protège vraiment tes données que s'il tourne **automatiquement** chaque nuit sans intervention humaine. C'est le rôle du démon **`cron`** et de sa table **`crontab`**.

---

## 1. Cas pratique de production : sauvegarde automatique MariaDB (`EDUQUIZ`)

Voici un vrai script d'administration prêt pour la production : il sauvegarde la base `EDUQUIZ` en compressé `.sql.gz`, protège le dump en `chmod 600` (RGPD / sécurité) et purge automatiquement les sauvegardes de plus de 7 jours.

```bash
#!/usr/bin/env bash
set -euo pipefail

# === Configuration ===
readonly DB_NAME="EDUQUIZ"
readonly BACKUP_ROOT="/var/backups/mariadb"
readonly RETENTION_DAYS=7
readonly DATE_STAMP=$(date '+%Y-%m-%d_%H-%M-%S')
readonly DAY_DIR="${BACKUP_ROOT}/$(date '+%Y-%m-%d')"
readonly ARCHIVE="${DAY_DIR}/${DB_NAME}_${DATE_STAMP}.sql.gz"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1"
}

# 1. Créer le dossier daté avec droits restreints (root uniquement)
mkdir -p "$DAY_DIR"
chmod 700 "$BACKUP_ROOT" "$DAY_DIR"

# 2. Exporter la base de données de façon cohérente (--single-transaction pour InnoDB)
# Remarque : les identifiants sont lus dans /root/.my.cnf (chmod 600), JAMAIS en clair ici !
log "Début de la sauvegarde de la base ${DB_NAME}..."
mysqldump --single-transaction --routines --triggers "$DB_NAME" | gzip -9 > "$ARCHIVE"

# 3. Sécuriser le fichier de sauvegarde (lecture/écriture propriétaire uniquement)
chmod 600 "$ARCHIVE"

# 4. Vérifier que l'archive n'est pas vide (-s = taille > 0)
if [[ ! -s "$ARCHIVE" ]]; then
    log "ERREUR : l'archive générée est vide !" >&2
    exit 1
fi

log "Sauvegarde réussie : ${ARCHIVE} ($(du -h "$ARCHIVE" | cut -f1))"

# 5. Rotation : supprimer les sauvegardes de plus de 7 jours et les dossiers vides
find "$BACKUP_ROOT" -type f -name "*.sql.gz" -mtime +"$RETENTION_DAYS" -delete
find "$BACKUP_ROOT" -type d -empty -delete
log "Nettoyage des archives de plus de ${RETENTION_DAYS} jours effectué."
```

> [!tip] Ne mets JAMAIS un mot de passe SQL en dur dans un script !
> Si tu tapes `mysqldump -u root -pMonMotDePasse`, n'importe quel utilisateur qui lance `ps aux` pendant la sauvegarde voit le mot de passe en clair ! Stocke plutôt les identifiants dans `/root/.my.cnf` avec `chmod 600` : `mysqldump` le lit automatiquement.

---

## 2. Planification automatique avec `cron`

Le démon **`cron`** exécute automatiquement des commandes à date et heure fixes selon une table appelée **`crontab`**.

```bash
# Éditer sa propre table cron (ou celle de root avec sudo)
crontab -e
sudo crontab -e

# Lister les tâches planifiées actives
crontab -l
```

### Syntaxe des 5 champs temporels

```text
┌───────────── minute        (0 - 59)
│ ┌─────────── heure         (0 - 23)
│ │ ┌───────── jour du mois  (1 - 31)
│ │ │ ┌─────── mois          (1 - 12)
│ │ │ │ ┌───── jour semaine  (0 - 7, 0 et 7 = dimanche, 1 = lundi)
│ │ │ │ │
* * * * *  /chemin/absolu/vers/commande
```

### Exemples classiques à connaître par cœur

| Expression Cron | Fréquence |
| :--- | :--- |
| `30 2 * * *` | **Tous les jours à 02h30** (heure creuse idéale pour les sauvegardes) |
| `*/15 * * * *` | **Toutes les 15 minutes** |
| `0 8 * * 1` | **Chaque lundi à 08h00** |
| `0 0 1 * *` | **Le 1ᵉʳ de chaque mois à minuit** |
| `0 9-18 * * 1-5` | **Toutes les heures de 9h à 18h, du lundi au vendredi** |
| `@reboot` | **Une fois à chaque démarrage du serveur** |

### Planifier notre sauvegarde `EDUQUIZ` avec journalisation

Dans `sudo crontab -e`, utilise toujours des **chemins absolus** (car `cron` a un `PATH` très minimal) et redirige `stdout` + `stderr` vers un fichier de log :

```text
# Sauvegarde quotidienne de MariaDB EDUQUIZ chaque nuit à 02h30
30 2 * * * /usr/local/sbin/backup_eduquiz.sh >> /var/log/backup_eduquiz.log 2>&1
```

Tu peux ensuite vérifier le bon déroulement des exécutions avec :

```bash
sudo grep CRON /var/log/syslog
tail -n 30 /var/log/backup_eduquiz.log
```

---

> [!nav] Continuer la lecture
> [[11 - Linux - Bash|← Bash]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]]
