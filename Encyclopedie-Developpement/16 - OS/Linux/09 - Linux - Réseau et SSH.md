---
langage: Linux
categorie: Réseau & Administration Serveur
niveau: Intermédiaire
tags:
  - linux
  - reseau
  - ssh
  - scp
  - rsync
  - administration
  - bts-sio
projets_bts:
  - TP-SYSTEME_LINUX
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[08 - Linux - Systemd|← Systemd]] [[10 - Linux - Pare-feu et LAMP|Pare-feu et LAMP →]]

# 🌐 Linux — Réseau, SSH et Transferts (`scp`, `rsync`)

> [!info] Pourquoi du comment
> Un serveur Linux vit en réseau : on diagnostique ses interfaces et ses ports ouverts en ligne de commande, on l'administre à distance de manière chiffrée via **SSH** (clés Ed25519) et on synchronise ses fichiers proprement avec `rsync`.

---

## 1. Diagnostic réseau en ligne de commande

Les anciens outils `ifconfig` et `netstat` sont aujourd'hui obsolètes et remplacés par **`ip`** et **`ss`**.

```bash
# Afficher les interfaces réseau, adresses IPv4/IPv6 et adresses MAC
ip a

# Afficher la table de routage (notamment la passerelle par défaut "default via ...")
ip r

# Lister tous les ports TCP/UDP EN ÉCOUTE avec le processus associé (remplace netstat)
# -t TCP | -u UDP | -l Listening | -n Numérique | -p Processus
sudo ss -tulnp
```

Exemple de sortie de `sudo ss -tulnp` sur un serveur LAMP :

```text
Netid  State   Local Address:Port   Process
tcp    LISTEN  0.0.0.0:22           users:(("sshd",pid=812,fd=3))
tcp    LISTEN  0.0.0.0:80           users:(("apache2",pid=1042,fd=4))
tcp    LISTEN  127.0.0.1:3306       users:(("mariadbd",pid=915,fd=21))
```

Notice importante : MariaDB écoute sur **`127.0.0.1:3306`** (uniquement en local), ce qui est excellent pour la sécurité !

### Tester la connectivité, le DNS et HTTP

```bash
# Vérifier qu'une machine répond (-c 4 limite à 4 paquets, sinon ping tourne à l'infini !)
ping -c 4 8.8.8.8

# Suivre le chemin réseau (routeurs traversés) jusqu'à une cible
traceroute github.com

# Interroger le DNS pour résoudre un nom de domaine
dig eduquiz.local
nslookup google.com

# Consulter la résolution DNS locale prioritaire (/etc/hosts)
cat /etc/hosts

# Inspecter uniquement les en-têtes HTTP d'un site (-I)
curl -I http://localhost/eduquiz/

# Tester une API REST en POST avec du JSON
curl -X POST http://localhost/api/login \
     -H "Content-Type: application/json" \
     -d '{"email":"admin@eduquiz.fr","password":"secret"}'

# Télécharger un fichier depuis le terminal
wget https://example.com/archive.tar.gz
```

> [!example] Dans ton TP `TP-SYSTEME_LINUX`
> Sur VirtualBox, tu as configuré la carte réseau en mode **Accès par pont** (*Bridged*) : ta VM reçoit alors une vraie IP sur le réseau local de la salle, ce qui te permet de t'y connecter en SSH depuis Windows et d'afficher ses pages Apache dans ton navigateur hôte.

---

## 2. Administration distante sécurisée : SSH, `scp` et `rsync`

**SSH** (*Secure Shell*, port TCP `22`) chiffre intégralement la connexion au terminal d'un serveur distant.

### Se connecter et configurer les clés asymétriques (Ed25519)

Plutôt qu'un mot de passe vulnérable au force brute, on s'authentifie par **paire de clés** : ta **clé privée** reste secrète sur ton PC (`chmod 600`), et ta **clé publique** est copiée dans `~/.ssh/authorized_keys` sur le serveur.

```bash
# 1. Connexion SSH classique par mot de passe
ssh admin@192.168.1.50 -p 22

# 2. Générer une paire de clés moderne Ed25519 sur ton poste client
ssh-keygen -t ed25519 -C "aubin@bts-sio"

# 3. Copier ta clé publique sur le serveur distant en une commande
ssh-copy-id admin@192.168.1.50

# 4. Te connecter désormais sans taper le mot de passe du serveur !
ssh admin@192.168.1.50
```

### Durcir le serveur SSH (`/etc/ssh/sshd_config`)

Après avoir vérifié que ta connexion par clé fonctionne, sécurise le démon SSH :

```ini
# /etc/ssh/sshd_config (extraits essentiels)
Port 22
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
AllowUsers admin ob1
```

Teste toujours la syntaxe avant de recharger SSH pour ne jamais te verrouiller dehors :

```bash
sudo sshd -t && sudo systemctl reload ssh
```

### Transférer et synchroniser des fichiers (`scp` & `rsync`)

```bash
# Copier un fichier unique vers un serveur distant via SSH (scp)
scp backup.sql admin@192.168.1.50:/home/admin/

# Copier un dossier entier (-r) depuis le serveur vers ton PC
scp -r admin@192.168.1.50:/var/log/apache2 ./logs_serveur/

# Synchronisation incrémentale intelligente avec rsync (ne transfère que les différences !)
# -a archive (droits/dates) | -v verbose | -z compression | --delete supprime les fichiers disparus
rsync -avz --delete --exclude '.git' --exclude '.env' \
      ./eduQuiz/ admin@192.168.1.50:/var/www/html/eduquiz/
```

> [!tip] Privilégie `rsync` à `scp` pour déployer un site !
> Si tu modifies 2 fichiers PHP sur 500, `scp -r` renvoie tout le projet alors que `rsync -avz` ne transfère que les 2 fichiers modifiés, et peut exclure `.git/` ou `.env`.

---

> [!nav] Continuer la lecture
> [[08 - Linux - Systemd|← Systemd]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[10 - Linux - Pare-feu et LAMP|Pare-feu et LAMP →]]
