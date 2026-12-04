---
langage: Linux
categorie: Flux, Processus & Services
niveau: Intermédiaire
tags:
  - linux
  - processus
  - kill
  - monitoring
  - ressources
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[06 - Linux - Flux et Pipes|← Flux et Pipes]] [[08 - Linux - Systemd|Systemd →]]

# ⚙️ Linux — Processus, Signaux et Ressources Système

> [!info] Pourquoi du comment
> Un serveur qui ralentit ou se bloque a presque toujours une cause identifiable : un processus qui sature le CPU, un service bloqué ou un disque rempli à 100 %. Savoir inspecter les processus, envoyer les bons signaux et vérifier les ressources permet de diagnostiquer n'importe quelle panne en quelques secondes.

---

## 1. Gestion des processus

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

---

## 2. Envoyer des signaux (`kill`, `pkill`)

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

## 3. Surveiller les ressources système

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

> [!nav] Continuer la lecture
> [[06 - Linux - Flux et Pipes|← Flux et Pipes]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[08 - Linux - Systemd|Systemd →]]
