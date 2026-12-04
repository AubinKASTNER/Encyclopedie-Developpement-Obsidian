---
langage: Docker
categorie: Sécurité & Production
niveau: Avancé
tags:
  - docker
  - securite
  - production
  - secrets
  - cve
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[07 - Docker - Compose|← Compose]] [[09 - Docker - Débogage|Débogage →]]

# 🛡️ Docker — Sécurité, Secrets et Scan CVE

> [!info] Pourquoi du comment
> Faire tourner un conteneur en local sur ton PC prend 30 secondes. Le faire tourner **en production de façon fiable et sécurisée** demande de la rigueur : par défaut, un conteneur tourne en `root`, peut contenir des vulnérabilités système connues (CVE) ou exposer des secrets dans ses couches.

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

## 4. Scanner les vulnérabilités (CVE) de ses images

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

## 5. Check-list finale avant mise en production

- [ ] Images officielles avec **versions épinglées** (pas de `:latest`), variantes `-alpine` ou `-slim`.
- [ ] **Multi-stage build** + `.dockerignore` complet (pas de `.git`, `.env`, `vendor/` local).
- [ ] Exécution sous un utilisateur **non-root** (`USER appuser` ou `USER www-data`).
- [ ] Aucun secret en dur dans le `Dockerfile` (utilisation de `.env` hors Git ou `secrets`).
- [ ] `healthcheck`, `restart: unless-stopped`, limites `memory`/`cpus` et rotation des logs configurés.
- [ ] Scan de vulnérabilités passé avec `docker scout` ou `trivy`.

---

> [!nav] Continuer la lecture
> [[07 - Docker - Compose|← Compose]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]] [[09 - Docker - Débogage|Débogage →]]
