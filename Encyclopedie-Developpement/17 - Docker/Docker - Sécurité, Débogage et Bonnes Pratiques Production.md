---
langage: Docker
categorie: Sécurité & Production
niveau: Avancé
tags:
  - docker
  - securite
  - production
  - debogage
  - bonnes-pratiques
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[Docker - Volumes, Réseaux et Docker Compose|← Volumes, Réseaux & Compose]] [[00 - Index Docker|Index Docker →]]

# Docker — Sécurité, Débogage et Bonnes Pratiques Production

## Le pourquoi du comment

> [!info] Pourquoi du comment
> Faire tourner un conteneur en local sur ton PC prend 30 secondes. Le faire tourner **en production de façon fiable et sécurisée** demande de la rigueur : par défaut, un conteneur tourne en `root`, peut consommer 100 % de la RAM du serveur, peut contenir des vulnérabilités système connues (CVE) et ne redémarre pas après un reboot du serveur.
>
> Cette fiche regroupe toutes les pratiques professionnelles pour **durcir tes images**, **protéger tes secrets**, **maîtriser les ressources** et **diagnostiquer rapidement un incident**.

---

## 1. Choisir des images légères, officielles et épinglées

### Jamais `:latest` en production !

Si ton `Dockerfile` ou ton `compose.yaml` indique `FROM php:latest` ou `image: postgres:latest` :
- Ton build de lundi installe PostgreSQL 16.
- Ton build du mois prochain télécharge silencieusement PostgreSQL 17 et **casse tes migrations ou ta compatibilité**.

**Règle d'or** : épingle toujours une version majeure/mineure précise, et privilégie les variantes légères (`-alpine` ou `-slim`) issues d'**images officielles** (*Docker Official Images*) ou vérifiées (*Verified Publisher*).

| Variante | Base OS | Taille typique | Quand la choisir ? |
| :--- | :--- | :---: | :--- |
| `python:3.12` | Debian complet (compilateurs inclus) | ~1 Go | Éviter en prod (trop lourd, trop de paquets = plus de CVE) |
| `python:3.12-slim` | Debian minimal (`glibc`) | ~130 Mo | **Recommandé** pour Python, Node, PHP si des libs C sont nécessaires |
| `postgres:16-alpine` | Alpine Linux (`musl libc`) | ~240 Mo (vs ~430 Mo) | **Idéal** pour les services standards, Nginx, PostgreSQL, Go |
| `scratch` / `distroless` | Aucun OS, aucun shell | ~10–25 Mo | **Production ultime** pour Go, Rust, Java, Node compilé |

> [!warning] Point de vigilance dans ton projet BTS
> Dans `/var/www/html/SymfonyProject/my_project/compose.override.yaml`, on trouve :
> ```yaml
> mailer:
>   image: axllent/mailpit
> ```
> Ici, aucun tag n'est précisé (`:latest` implicite). Pour un outil strictement de **développement local** dans `compose.override.yaml`, c'est acceptable, mais en production il faudrait épingler une version précise (ex. `axllent/mailpit:v1.21`). À l'inverse, `compose.yaml` épingle bien `postgres:${POSTGRES_VERSION:-16}-alpine` !

---

## 2. Ne jamais tourner en `root` dans un conteneur

Par défaut, le processus à l'intérieur d'un conteneur s'exécute avec l'UID `0` (`root`). Si un attaquant exploite une faille dans ton application (injection de commande PHP, RCE…) et parvient à s'échapper du conteneur, il hérite des privilèges `root` sur l'hôte !

**Solution** : créer un utilisateur dédié non privilégié dans le `Dockerfile` et basculer dessus avec `USER` avant `CMD`/`ENTRYPOINT`.

```dockerfile
FROM python:3.12-slim

# 1. Créer un groupe et un utilisateur système sans shell de connexion
RUN groupadd --system appgroup && useradd --system --gid appgroup appuser

WORKDIR /app

# 2. Copier les fichiers en donnant la propriété à appuser
COPY --chown=appuser:appgroup requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY --chown=appuser:appgroup . .

# 3. Basculer sur l'utilisateur non-root AVANT de lancer l'application
USER appuser

EXPOSE 8000
CMD ["python", "app.py"]
```

Pour une image **PHP/Apache** (`php:8.3-apache`), l'utilisateur non-root `www-data` existe déjà : il suffit de l'utiliser avec `USER www-data` (ou de laisser Apache écouter sur un port > 1024 comme `8080`, car seuls les processus `root` peuvent ouvrir les ports < 1024 sans capability dédiée).

---

## 3. Gestion propre des secrets et des fichiers `.env`

> [!warning] Règle absolue : JAMAIS de mot de passe dans un `Dockerfile` ou une image !
> N'écris **jamais** `ENV DB_PASSWORD=SuperSecret123` ou `COPY .env /app/.env` dans un `Dockerfile`.
> Toute personne ayant accès à l'image peut lire toutes ses variables `ENV` et toutes ses couches avec un simple `docker history` ou `docker inspect` !

### Les bonnes méthodes selon l'environnement

1. **En développement local** : utilise un fichier **`.env`** à la racine du projet (ajouté dans `.gitignore` ET `.dockerignore` !), accompagné d'un fichier `.env.example` versionné avec des valeurs factices. Docker Compose lit automatiquement le `.env` situé à côté de `compose.yaml`.
2. **En production avec Docker Compose** : utilise la directive **`secrets`** de Compose, qui monte le secret en mémoire vive sous `/run/secrets/<nom>` (en lecture seule, jamais visible dans `docker inspect` ni dans les variables d'environnement du processus).

```yaml
services:
  database:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: app
      POSTGRES_USER: app
      # PostgreSQL (et MariaDB) supportent le suffixe _FILE pour lire le mot de passe depuis un fichier !
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password

secrets:
  db_password:
    file: ./secrets/db_password.txt   # Fichier présent uniquement sur le serveur (chmod 600), jamais dans Git
```

---

## 4. Limiter les ressources et gérer la résilience

Sans garde-fous, une fuite mémoire dans un seul conteneur peut saturer toute la RAM du serveur et faire tomber tous les autres services (OOM Killer Linux).

### Limites CPU / RAM et politique de redémarrage

En ligne de commande :
```bash
docker run -d \
  --name api-prod \
  --memory="512m" \
  --cpus="1.0" \
  --restart=unless-stopped \
  mon-api:1.0
```

Dans `compose.yaml` :
```yaml
services:
  web:
    image: mon-app:1.0
    restart: unless-stopped
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 512M
        reservations:
          memory: 128M
    logging:
      driver: json-file
      options:
        max-size: "10m"
        max-file: "3"
```

> [!tip] Bonne pratique : la rotation des logs (`max-size` / `max-file`)
> Par défaut, Docker stocke les logs JSON des conteneurs **sans limite de taille**. Sur un serveur en production, un conteneur bavard peut remplir 100 % du disque dur en quelques semaines ! Configurer `max-size: "10m"` et `max-file: "3"` plafonne automatiquement les logs à 30 Mo par conteneur.

### Comparatif des politiques `restart`

| Politique | Comportement |
| :--- | :--- |
| `no` | Ne redémarre jamais (valeur par défaut). |
| `on-failure[:max]` | Redémarre uniquement si le conteneur s'arrête avec un code d'erreur ≠ 0. |
| `always` | Redémarre toujours, même si tu l'as arrêté manuellement (au reboot du daemon). |
| `unless-stopped` | **Recommandé en prod** : redémarre après un crash ou un reboot serveur, **sauf** si tu as explicitement fait `docker stop`. |

---

## 5. Débogage avancé : diagnostiquer un conteneur récalcitrant

Quand un conteneur refuse de démarrer ou se comporte bizarrement, suis cette méthode systématique :

```bash
# 1. Vérifier l'état et le code de sortie (ex. Exited (137) = tué par manque de RAM / OOM !)
docker ps -a
docker compose ps

# 2. Lire les logs complets avec horodatage
docker logs -t --tail 100 mon-conteneur

# 3. Inspecter la configuration complète (IP, volumes montés, healthcheck, variables d'env)
docker inspect mon-conteneur

# Astuce : filtrer directement l'adresse IP ou l'état du healthcheck avec --format
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' mon-conteneur
docker inspect -f '{{json .State.Health}}' mon-conteneur

# 4. Surveiller la consommation CPU / RAM / Réseau / Disque en temps réel (comme htop)
docker stats

# 5. Copier un fichier entre l'hôte et le conteneur (utile pour récupérer un dump ou un log)
docker cp mon-conteneur:/var/log/apache2/error.log ./error.log
docker cp ./php.ini mon-conteneur:/usr/local/etc/php/conf.d/custom.ini

# 6. Si le conteneur crashe immédiatement au démarrage : lancer un shell en remplaçant l'entrypoint
docker run --rm -it --entrypoint sh mon-app:1.0
```

### Codes de sortie courants à connaître

| Code de sortie | Signification | Cause fréquente |
| :---: | :--- | :--- |
| `0` | Arrêt normal | Le processus principal s'est terminé sans erreur (ou mauvaise commande `CMD`). |
| `1` | Erreur applicative | Exception non gérée, erreur de syntaxe, fichier de config manquant. |
| `126` / `127` | Commande non exécutable / introuvable | Script sans `chmod +x`, fin de ligne Windows `CRLF` (`\r\n`), binaire absent. |
| `137` | `SIGKILL` (128 + 9) | `docker kill` ou **OOM Killer** (le conteneur a dépassé sa limite `--memory`). |
| `143` | `SIGTERM` (128 + 15) | Arrêt propre demandé par `docker stop`. |

---

## 6. Scanner les vulnérabilités (CVE) de ses images

Une image construite il y a 6 mois peut contenir des failles critiques dans OpenSSL, `glibc` ou PHP. Avant de déployer en production (et idéalement automatiquement en CI/CD), scanne tes images :

```bash
# Avec Docker Scout (intégré à Docker Desktop / CLI récent)
docker scout quickview mon-app:1.0
docker scout cves mon-app:1.0

# Avec Trivy (outil open-source de référence, très utilisé en CI/CD)
trivy image --severity HIGH,CRITICAL mon-app:1.0
```

Si des vulnérabilités critiques apparaissent :
1. Mets à jour l'image de base (`FROM php:8.3.x-apache`) et reconstruis avec `--no-cache`.
2. Vérifie que tu utilises une variante minimale (`-alpine` ou `-slim`) et un **multi-stage build** pour retirer tout paquet inutile.

---

## Check-list finale avant mise en production

- [ ] Images officielles avec **versions épinglées** (pas de `:latest`), variantes `-alpine` ou `-slim`.
- [ ] **Multi-stage build** + `.dockerignore` complet (pas de `.git`, `.env`, `vendor/` local).
- [ ] Exécution sous un utilisateur **non-root** (`USER appuser` ou `USER www-data`).
- [ ] Aucun secret en dur dans le `Dockerfile` (utilisation de `.env` hors Git ou `secrets`).
- [ ] `healthcheck`, `restart: unless-stopped`, limites `memory`/`cpus` et rotation des logs configurés.
- [ ] Scan de vulnérabilités passé avec `docker scout` ou `trivy`.

---

## Liens connexes

- [[00 - Index Docker|Index Docker]] — Retour à l'index du cours Docker
- [[Docker - Volumes, Réseaux et Docker Compose]] — Fiche précédente : persistance, réseaux et Docker Compose
- [[Linux - Réseau, SSH, Pare-feu et Administration Serveur]] — Sécuriser la machine hôte Linux en production
- [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]] — Aller plus loin vers Kubernetes et l'orchestration à grande échelle
- [[00 - Accueil]] — Retour à l'accueil de l'encyclopédie

> [!nav] Continuer la lecture
> [[Docker - Volumes, Réseaux et Docker Compose|← Volumes, Réseaux & Compose]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker →]]
