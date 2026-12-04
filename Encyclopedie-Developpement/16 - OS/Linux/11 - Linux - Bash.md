---
langage: Linux
categorie: Scripting & Automatisation
niveau: Avancé
tags:
  - linux
  - bash
  - scripting
  - automatisation
  - bts-sio
projets_bts:
  - eduQuiz
  - COURS_TP_LINUX_2
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[10 - Linux - Pare-feu et LAMP|← Pare-feu et LAMP]] [[12 - Linux - Cron|Cron →]]

# 📜 Linux — Scripts Bash

> [!info] Pourquoi du comment
> Dès qu'une tâche d'administration doit être répétée plus de deux fois (sauvegarde de base de données, nettoyage de logs, déploiement d'un projet, vérification de santé d'un serveur), il faut l'**automatiser**. Un script **Bash** bien écrit élimine les oublis humains et garantit des opérations reproductibles.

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

> [!nav] Continuer la lecture
> [[10 - Linux - Pare-feu et LAMP|← Pare-feu et LAMP]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[12 - Linux - Cron|Cron →]]
