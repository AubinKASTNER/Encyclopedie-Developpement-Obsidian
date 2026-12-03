---
langage: Linux
categorie: Flux, Processus & Services
niveau: Intermédiaire
tags:
  - linux
  - pipes
  - redirections
  - processus
  - systemd
  - systemctl
  - journalctl
  - monitoring
  - bts-sio
projets_bts:
  - COURS_TP_LINUX_2
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)|← Utilisateurs & Droits]] [[Linux - Réseau, SSH, Pare-feu et Administration Serveur|Réseau, SSH & LAMP →]]

# 🔄 Linux — Redirections, Pipes, Processus et Services (`systemd`)

> [!info] Pourquoi du comment
> La véritable puissance de Linux vient de la **philosophie Unix** : *« chaque programme fait une seule chose, mais la fait bien, et tous peuvent travailler ensemble via des flux de texte »*. En maîtrisant les redirections, les pipes, les processus et `systemd`, tu peux diagnostiquer n'importe quelle panne serveur en quelques secondes.

---

## 1. Les 3 flux standard (descripteurs de fichiers)

Chaque processus lancé sous Linux ouvre automatiquement trois canaux numérotés :

| Descripteur | Nom | Signification | Destination par défaut |
| :---: | :--- | :--- | :--- |
| **`0`** | `stdin` | Entrée standard | Le clavier |
| **`1`** | `stdout` | Sortie standard (résultat normal) | L'écran du terminal |
| **`2`** | `stderr` | Sortie d'erreur (messages d'alerte/erreur) | L'écran du terminal |

Séparer `stdout` (`1`) et `stderr` (`2`) est génial : tu peux enregistrer le résultat propre d'une commande dans un fichier tout en gardant les erreurs dans un journal dédié (ou les masquer).

---

## 2. Redirections de flux

| Opérateur | Effet | Exemple |
| :---: | :--- | :--- |
| `>` | Redirige `stdout` vers un fichier (**écrase** le fichier) | `ls -la > liste.txt` |
| `>>` | Redirige `stdout` vers un fichier (**ajoute** à la fin) | `date >> journal.log` |
| `<` | Lit `stdin` depuis un fichier | `mysql -u root -p EDUQUIZ < backup.sql` |
| `2>` | Redirige uniquement les erreurs (`stderr`) | `find / -name "*.conf" 2> erreurs.log` |
| `2> /dev/null` | Jette les messages d'erreur à la poubelle | `find / -name "eduquiz*" 2> /dev/null` |
| `2>&1` ou `&>` | Fusionne `stderr` dans `stdout` (tout au même endroit) | `script.sh > run.log 2>&1` |

> [!tip] Ordre critique avec `2>&1` !
> Écris toujours `commande > fichier.log 2>&1` et non l'inverse. Le shell lit de gauche à droite : il redirige d'abord `1` vers `fichier.log`, puis branche `2` sur la nouvelle destination de `1`. En Bash moderne, `&> fichier.log` est un raccourci équivalent.

---

## 3. Chaîner des commandes : Pipes (`|`), `tee` et `xargs`

Le **pipe (`|`)** connecte directement la sortie standard (`stdout`) de la commande de gauche à l'entrée standard (`stdin`) de la commande de droite, sans créer de fichier temporaire.

### Exemples réels d'analyse de logs Apache (`eduQuiz`)

```bash
# 1. Compter le nombre total d'erreurs HTTP 404 dans les logs Apache
grep " 404 " /var/log/apache2/access.log | wc -l

# 2. Afficher le Top 10 des adresses IP les plus actives sur le serveur
awk '{print $1}' /var/log/apache2/access.log | sort | uniq -c | sort -nr | head -n 10

# 3. Afficher la sortie à l'écran ET l'enregistrer simultanément avec tee (-a = append)
./deploy.sh 2>&1 | tee -a /var/log/deploy.log

# 4. Passer les résultats d'un pipe en arguments d'une commande avec xargs
find /var/www/html/eduquiz -name "*.php" | xargs wc -l
```

---

## 4. Gestion des processus

Un **processus** est un programme en cours d'exécution. Le noyau lui attribue un identifiant unique **PID** (*Process ID*) et mémorise son processus parent (**PPID**). Le tout premier processus lancé au démarrage (PID `1`) est `systemd`.

### États principaux d'un processus

- **`R` (*Running*)** : en cours d'exécution ou prêt à tourner sur le CPU.
- **`S` (*Sleeping*)** : en attente d'un événement (entrée clavier, requête réseau).
- **`T` (*Stopped*)** : mis en pause (`Ctrl+Z`).
- **`Z` (*Zombie*)** : terminé, mais son parent n'a pas encore lu son code retour.

### Observer et piloter les processus

```bash
# Lister tous les processus de la machine (a=tous, u=utilisateur, x=sans terminal)
ps aux

# Filtrer un processus précis (ex. Apache ou MariaDB)
ps aux | grep -i apache2

# Moniteur temps réel (top est natif ; htop est plus lisible et coloré)
top
htop

# Lancer une tâche longue en arrière-plan (&)
tar -czf backup.tar.gz /var/www/html &

# Gérer les tâches du terminal courant
jobs          # Liste les tâches en arrière-plan / stoppées
fg %1         # Ramener la tâche n°1 au premier plan
bg %1         # Reprendre la tâche n°1 stoppée (Ctrl+Z) en arrière-plan
```

### Envoyer des signaux (`kill`, `pkill`)

Contrairement à son nom, `kill` envoie un **signal** à un processus.

| Signal | Numéro | Raccourci / Commande | Comportement |
| :--- | :---: | :--- | :--- |
| **`SIGINT`** | `2` | `Ctrl + C` | Interrompt proprement le programme au premier plan |
| **`SIGTERM`** | `15` | `kill <PID>` (par défaut) | Demande une **fermeture propre** (ferme fichiers et BDD) |
| **`SIGKILL`** | `9` | `kill -9 <PID>` | **Arrêt brutal immédiat** par le noyau (dernier recours !) |
| **`SIGHUP`** | `1` | `kill -1 <PID>` | Demande au service de recharger sa configuration |

```bash
# Arrêter proprement le processus PID 4812
kill 4812

# S'il est complètement bloqué : arrêt forcé
kill -9 4812

# Tuer par nom de processus
pkill -f mon_script.py
```

> [!warning] Toujours essayer `kill` (15) avant `kill -9` !
> Un `kill -9` sur une base MariaDB coupe le processus net sans enregistrer les tampons en mémoire, ce qui risque de corrompre les tables. N'utilise `-9` que si `SIGTERM` n'a eu aucun effet.

---

## 5. Services système avec `systemd` (`systemctl` & `journalctl`)

Les programmes serveurs qui tournent en continu en arrière-plan s'appellent des **démons** (*daemons* : `apache2`, `mariadb`, `ssh`, `cron`). Sur presque toutes les distributions modernes, ils sont gérés par **`systemd`**.

```bash
# Vérifier l'état détaillé d'un service (actif, PID, dernières lignes de log)
sudo systemctl status apache2

# Démarrer, arrêter, redémarrer un service
sudo systemctl start mariadb
sudo systemctl stop mariadb
sudo systemctl restart apache2

# Recharger la configuration SANS couper les connexions en cours (idéal en prod !)
sudo systemctl reload apache2

# Activer / désactiver le lancement automatique au démarrage du serveur
sudo systemctl enable apache2
sudo systemctl disable apache2

# Lister tous les services actifs qui ont échoué (diagnostic express)
systemctl --failed
```

### Lire les journaux avec `journalctl`

`systemd` centralise les logs des services dans un journal binaire consultable avec **`journalctl`** (en plus des fichiers classiques dans `/var/log/`).

```bash
# Voir les 50 dernières lignes de log du service Apache
sudo journalctl -u apache2 -n 50

# Suivre les logs d'Apache en temps réel (-f = follow)
sudo journalctl -u apache2 -f

# Afficher uniquement les erreurs depuis le dernier démarrage (-b = boot, -p err = priorité erreur)
sudo journalctl -b -p err

# Filtrer par fenêtre temporelle
sudo journalctl -u mariadb --since "1 hour ago"
```

---

## 6. Surveiller les ressources système

Avant de déployer ou quand un serveur ralentit, vérifie ces quatre indicateurs :

```bash
# Espace disque libre par partition (-h = lisible)
df -h

# Taille occupée par chaque dossier du répertoire courant (-s = résumé)
du -sh * | sort -h

# Mémoire RAM et Swap disponibles
free -h

# Durée de fonctionnement et charge moyenne CPU (1 min, 5 min, 15 min)
uptime

# Détails de l'architecture processeur (cœurs, threads, modèle)
lscpu
```

> [!tip] Un serveur web bloqué à cause du disque plein !
> C'est une panne très fréquente en entreprise : `/var/log` remplit 100 % de la partition `/`, et MariaDB ou Apache ne peuvent plus écrire de sessions. Le réflexe : `df -h` pour repérer la partition à `100%`, puis `sudo du -sh /var/* | sort -h` pour identifier le dossier coupable.

---

## 🔗 Liens connexes

- [[Linux - Commandes Utiles et Manipulation de Fichiers]] — Maîtriser `grep`, `sort`, `uniq` et `tail -f` utilisés dans les pipes
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Piloter Apache2 et MariaDB avec `systemctl` lors du déploiement `eduQuiz`
- [[Linux - Scripts Bash et Automatisation (Cron)]] — Rediriger la sortie des tâches planifiées `cron` dans un fichier de log

> [!nav] Continuer la lecture
> [[Linux - Utilisateurs, Groupes et Droits (chmod, chown, sudo)|← Utilisateurs & Droits]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[Linux - Réseau, SSH, Pare-feu et Administration Serveur|Réseau, SSH & LAMP →]]
