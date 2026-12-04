---
langage: Docker
categorie: Sécurité & Production
niveau: Avancé
tags:
  - docker
  - debogage
  - production
  - ressources
  - logs
projets_bts:
  - SymfonyProject (my_project)
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Docker|Index Docker]] [[00 - Index par Catégorie|Catégories]] · [[08 - Docker - Sécurité|← Sécurité]] [[00 - Index Docker|Index Docker →]]

# 🔧 Docker — Résilience, Ressources et Débogage

> [!info] Pourquoi du comment
> Sans garde-fous, une fuite mémoire dans un seul conteneur peut saturer toute la RAM du serveur et faire tomber tous les autres services (OOM Killer Linux). Savoir plafonner les ressources, configurer le redémarrage automatique et diagnostiquer un conteneur récalcitrant est indispensable en production.

---

## 1. Limiter les ressources et gérer la résilience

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

## 2. Débogage avancé : diagnostiquer un conteneur récalcitrant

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

---

## 3. Codes de sortie courants à connaître

| Code de sortie | Signification | Cause fréquente |
| :---: | :--- | :--- |
| `0` | Arrêt normal | Le processus principal s'est terminé sans erreur (ou mauvaise commande `CMD`). |
| `1` | Erreur applicative | Exception non gérée, erreur de syntaxe, fichier de config manquant. |
| `126` / `127` | Commande non exécutable / introuvable | Script sans `chmod +x`, fin de ligne Windows `CRLF` (`\r\n`), binaire absent. |
| `137` | `SIGKILL` (128 + 9) | `docker kill` ou **OOM Killer** (le conteneur a dépassé sa limite `--memory`). |
| `143` | `SIGTERM` (128 + 15) | Arrêt propre demandé par `docker stop`. |

---

> [!nav] Continuer la lecture
> [[08 - Docker - Sécurité|← Sécurité]] [[00 - Index Docker|Index Docker]] [[00 - Accueil|Accueil]]
