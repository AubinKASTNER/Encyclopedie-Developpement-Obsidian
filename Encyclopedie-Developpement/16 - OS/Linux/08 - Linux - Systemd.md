---
langage: Linux
categorie: Flux, Processus & Services
niveau: Intermédiaire
tags:
  - linux
  - systemd
  - systemctl
  - journalctl
  - services
  - bts-sio
projets_bts:
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[07 - Linux - Processus|← Processus]] [[09 - Linux - Réseau et SSH|Réseau et SSH →]]

# 🔧 Linux — Services Système avec `systemd`

> [!info] Pourquoi du comment
> Les programmes serveurs qui tournent en continu en arrière-plan s'appellent des **démons** (*daemons* : `apache2`, `mariadb`, `ssh`, `cron`). Sur presque toutes les distributions modernes, ils sont gérés par **`systemd`** via `systemctl` et leurs journaux sont centralisés dans `journalctl`.

---

## 1. Piloter les services avec `systemctl`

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

---

## 2. Lire les journaux avec `journalctl`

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

> [!nav] Continuer la lecture
> [[07 - Linux - Processus|← Processus]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[09 - Linux - Réseau et SSH|Réseau et SSH →]]
