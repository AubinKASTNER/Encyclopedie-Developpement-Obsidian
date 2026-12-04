---
langage: Apache
categorie: Serveur Web & Infrastructure
niveau: Fondamental
tags:
  - apache
  - installation
  - http
  - systemd
projets_bts:
  - AP-PHP eduQuiz
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Apache|Index Apache]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index Apache|← Index Apache]] [[02 - Apache - Arborescence|Arborescence →]]

# 🌐 Apache — Fonctionnement et Installation

## 1. Le rôle d'un serveur HTTP

> [!info] Pourquoi du comment
> Quand un utilisateur tape `http://eduquiz.local/quiz/42` dans son navigateur, ce dernier envoie une **requête HTTP** vers le port `80` (ou `443` en HTTPS) du serveur. Un système d'exploitation Linux ne sait pas tout seul quoi répondre à une requête HTTP : il a besoin d'un programme qui écoute en permanence sur ces ports, analyse la requête et renvoie une **réponse HTTP** (code `200 OK`, `404 Not Found`, `500 Internal Server Error`, etc.). C'est exactement le rôle d'**Apache HTTP Server**.

### Cycle complet d'une requête HTTP

```text
[Navigateur]
     │  1. Requête HTTP : GET /quiz/42 HTTP/1.1 (Host: eduquiz.local)
     ▼
[Apache (port 80 / 443)]
     ├──► Fichier statique existant (CSS, JS, image, PDF) ?
     │        └──► Apache lit le fichier sur le disque et le renvoie directement (rapide)
     │
     └──► Script dynamique (.php) ou route MVC ?
              └──► Apache transmet la requête à PHP-FPM (ou mod_php)
                       └──► PHP exécute le code, interroge MySQL, génère le HTML
                       └──► Apache renvoie le HTML au navigateur (200 OK)
```

---

## 2. Installation sur Debian / Ubuntu

Sur les distributions de la famille Debian (Debian, Ubuntu, WSL Ubuntu), le paquet s'appelle **`apache2`**.

```bash
# Mettre à jour l'index des paquets
sudo apt update

# Installer Apache HTTP Server
sudo apt install apache2

# Vérifier que le service est actif et démarré au boot
sudo systemctl status apache2
```

Si le pare-feu UFW est activé (voir [[10 - Linux - Pare-feu et LAMP]]), autorise le trafic HTTP et HTTPS :

```bash
sudo ufw allow 'Apache Full'   # Ouvre les ports 80 (HTTP) et 443 (HTTPS)
sudo ufw status
```

En ouvrant `http://localhost` dans ton navigateur, tu obtiens la page par défaut d'Apache servie depuis `/var/www/html/index.html`.

---

## 3. Tester et recharger la configuration sans casser la prod

> [!tip] Bonne pratique
> **Ne redémarre JAMAIS Apache sans tester ta configuration avant !** Une faute de frappe dans un fichier `.conf` empêchera Apache de redémarrer et mettra tous tes sites hors ligne.

```bash
# Étape 1 : Valider la syntaxe de tous les fichiers actifs
sudo apache2ctl configtest
# Si tout va bien :
# Syntax OK

# Étape 2 : Appliquer les changements proprement
sudo systemctl reload apache2
```

### `reload` vs `restart`

- **`systemctl reload apache2`** : demande à Apache de relire sa configuration **sans interrompre les connexions en cours**. À privilégier après une modification de VirtualHost ou de certificat SSL.
- **`systemctl restart apache2`** : arrête complètement le processus puis le relance. Nécessaire uniquement lors de l'activation/désactivation d'un module (`a2enmod`) ou d'un changement de port dans `ports.conf`.

---

> [!nav] Continuer la lecture
> [[00 - Index Apache|← Index Apache]] [[00 - Index Apache|Index Apache]] [[00 - Accueil|Accueil]] [[02 - Apache - Arborescence|Arborescence →]]
