---
langage: Linux
categorie: Flux, Processus & Services
niveau: Intermédiaire
tags:
  - linux
  - pipes
  - redirections
  - flux
  - bts-sio
projets_bts:
  - COURS_TP_LINUX_2
  - eduQuiz
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Linux|Index Linux]] [[00 - Index par Catégorie|Catégories]] · [[05 - Linux - Droits|← Droits]] [[07 - Linux - Processus|Processus →]]

# 🔀 Linux — Flux Standard, Redirections et Pipes

> [!info] Pourquoi du comment
> La véritable puissance de Linux vient de la **philosophie Unix** : *« chaque programme fait une seule chose, mais la fait bien, et tous peuvent travailler ensemble via des flux de texte »*. En combinant redirections et pipes (`|`), tu peux analyser des milliers de lignes de logs en une seule commande.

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

> [!nav] Continuer la lecture
> [[05 - Linux - Droits|← Droits]] [[00 - Index Linux|Index Linux]] [[00 - Accueil|Accueil]] [[07 - Linux - Processus|Processus →]]
