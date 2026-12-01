---
langage: Linux
categorie: Scripting & Automatisation
niveau: Avancé
tags:
  - linux
  - bash
  - scripting
  - automatisation
  - cron
  - crontab
  - sauvegarde
  - mysqldump
  - bts-sio
projets_bts:
  - eduQuiz
  - COURS_TP_LINUX_2
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[Linux - Réseau, SSH, Pare-feu et Administration Serveur|← Réseau, SSH & LAMP]] [[00 - Index Linux|Index Linux →]]

# 🤖 Linux — Scripts Bash et Automatisation (`Cron`)

> [!info] Pourquoi du comment
> Dès qu'une tâche d'administration doit être répétée plus de deux fois (sauvegarde de base de données, nettoyage de logs, déploiement d'un projet, vérification de santé d'un serveur), il faut l'**automatiser**. Un script **Bash** fiable planifié avec **Cron** élimine les oublis humains et garantit des opérations reproductibles.

---

## 1. Anatomie d'un script Bash propre

Un script Bash est un simple fichier texte exécutable contenant une suite de commandes. Trois éléments sont indispensables dès le départ :

1. **Le shebang (`#!`)** en toute première ligne : indique au noyau quel interpréteur utiliser (`#!/usr/bin/env bash` est plus portable que `#!/bin/bash`).
2. **Le mode strict** (`set -euo pipefail`) : évite qu'un script continue silencieusement après une erreur.
3. **Le droit d'exécution** (`chmod +x mon_script.sh`) puis lancement via `./mon_script.sh`.

```bash
#!/usr/bin/env bash
set -euo pipefail
# -e : arrête le script immédiatement si une commande échoue
# -u : échoue si une variable non définie est utilisée
# -o pipefail : un pipe échoue si n'importe quelle commande de la chaîne échoue

echo "Script exécuté par $USER le $(date '+%Y-%m-%d %H:%M:%S')"
```

```bash
# Rendre exécutable et lancer
chmod +x hello.sh
./hello.sh
```

---

## 2. Variables, guillemets et paramètres spéciaux

### Règles d'or des variables Bash

- **Jamais d'espace autour du signe `=`** lors de l'affectation (`NOM="Aubin"` ✅, `NOM = "Aubin"` ❌).
- **Double-quotes `"$VAR"`** : interprètent les variables et protègent les espaces dans les noms de fichiers.
- **Simple-quotes `'$VAR'`** : texte 100 % littéral (affiche littéralement `$VAR`).
- **Substitution de commande `$(...)`** : capture la sortie d'une commande dans une variable.

```bash
NOM="Aubin"
DATE_JOUR=$(date +%F)           # Ex: 2026-11-30
readonly DOSSIER="/var/backups" # Constante en lecture seule

echo "Bonjour $NOM ($DATE_JOUR)" # Bonjour Aubin (2026-11-30)
echo 'Bonjour $NOM'              # Bonjour $NOM
```

### Paramètres et variables spéciales

| Variable | Signification | Exemple |
| :---: | :--- | :--- |
| `$0` | Nom du script exécuté | `./backup.sh` |
| `$1`, `$2`... | 1ᵉʳ, 2ᵉ argument passé au script | `./backup.sh EDUQUIZ` → `$1` = `EDUQUIZ` |
| `$#` | Nombre total d'arguments passés | `1` |
| `$@` | Tous les arguments (préserve les espaces avec `"$@"`) | `for arg in "$@"` |
| `$?` | Code retour de la dernière commande (`0` = succès, `≠ 0` = erreur) | `0` |

---

## 3. Conditions, boucles et fonctions

### Tests et branchements (`if` / `case`)

En Bash moderne, préfère les doubles crochets **`[[ ... ]]`** (plus sûrs que `[ ... ]` face aux variables vides ou contenant des espaces). Attention à toujours mettre des espaces autour de `[[` et `]]` !

| Catégorie | Opérateurs principaux | Exemple |
| :--- | :--- | :--- |
| **Fichiers / Dossiers** | `-f` (fichier), `-d` (dossier), `-e` (existe), `-r` (lisible), `-w` (inscriptible) | `[[ -d "$DIR" ]]` |
| **Nombres** | `-eq` (`==`), `-ne` (`!=`), `-gt` (`>`), `-ge` (`>=`), `-lt` (`<`), `-le` (`<=`) | `[[ $# -lt 1 ]]` |
| **Chaînes de texte** | `==`, `!=`, `-z` (chaîne vide), `-n` (non vide) | `[[ -z "$ENV" ]]` |
| **Logique** | `&&` (ET), `\|\|` (OU), `!` (NON) | `[[ -f "$F" && -r "$F" ]]` |

```bash
#!/usr/bin/env bash
set -euo pipefail

# Exemple if / elif / else
FICHIER="${1:-}"   # Valeur vide par défaut si $1 n'est pas fourni

if [[ -z "$FICHIER" ]]; then
    echo "Usage : $0 <chemin_fichier>" >&2
    exit 1
elif [[ -f "$FICHIER" ]]; then
    echo "Fichier trouvé : $FICHIER"
elif [[ -d "$FICHIER" ]]; then
    echo "C'est un répertoire : $FICHIER"
else
    echo "Introuvable : $FICHIER" >&2
    exit 2
fi

# Exemple case ... esac (idéal pour un menu ou des sous-commandes)
ACTION="${2:-status}"
case "$ACTION" in
    start)   echo "Démarrage..." ;;
    stop)    echo "Arrêt..." ;;
    status)  echo "Vérification de l'état..." ;;
    *)       echo "Action inconnue : $ACTION" >&2; exit 1 ;;
esac
```

### Boucles (`for`, `while`) et fonctions

```bash
# Boucle for sur une liste ou des fichiers
for SERVICE in apache2 mariadb ssh; do
    if systemctl is-active --quiet "$SERVICE"; then
        echo "[OK] $SERVICE est actif"
    else
        echo "[ALERTE] $SERVICE est arrêté !"
    fi
done

# Boucle while pour lire un fichier ligne par ligne proprement (-r garde les '\')
while IFS= read -r LIGNE; do
    echo "Ligne lue : $LIGNE"
done < /etc/hosts

# Définir et appeler une fonction avec variables locales
log_info() {
    local message="$1"
    echo "[$(date '+%H:%M:%S')] INFO : $message"
}

log_info "Vérification terminée."
```

> [!warning] Toujours entourer ses variables de guillemets `"$VAR"` !
> Si une variable contient un espace (par exemple `DOSSIER="Mes Documents"`), `rm -r $DOSSIER` sera découpé en deux arguments distincts (`Mes` et `Documents`) ! En écrivant `rm -r "$DOSSIER"`, le chemin reste intact.

---

## 4. Cas pratique de production : sauvegarde automatique MariaDB (`EDUQUIZ`)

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

## 5. Planification automatique avec `cron`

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

## 🔗 Liens connexes

- [[Linux - Redirections, Pipes, Processus et Services (systemd)]] — Maîtriser `>>`, `2>&1` et `|` utilisés dans les scripts et `cron`
- [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)]] — Comprendre `chmod +x`, `chmod 600` et `/root/.my.cnf`
- [[SQL - DML, Transactions, Administration et Sécurité]] — Syntaxe `mysqldump` et restauration d'une base MariaDB
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — Scripts Bash exécutés automatiquement dans GitHub Actions

> [!nav] Continuer la lecture
> [[Linux - Réseau, SSH, Pare-feu et Administration Serveur|← Réseau, SSH & LAMP]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]]
