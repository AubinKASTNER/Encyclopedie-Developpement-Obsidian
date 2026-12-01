---
langage: Diagrammes & Modélisation
categorie: Analyse & Conception
niveau: Fondamental
tags:
  - modelisation
  - contexte-statique
  - contexte-dynamique
  - diagramme-flux
  - uml
  - analyse
  - bts-sio
projets_bts:
  - eduQuiz
  - JPO
  - Crédit Céleste
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Index par Catégorie|Catégories]] · [[Diagrammes - Cas d'Utilisation (Use Case UML)|Cas d'Utilisation →]]

# Diagrammes — Contexte Statique et Contexte Dynamique

> [!info] Pourquoi du comment
> Avant de détailler les écrans, les classes ou les tables SQL, il faut répondre à deux questions simples : **où commence et où s'arrête mon application ?** et **avec qui échange-t-elle ?** Les diagrammes de contexte posent ce cadre dès la phase d'avant-projet et du cahier des charges.

---

## 1. Le rôle des diagrammes de contexte

En analyse fonctionnelle, le système étudié est représenté comme une **boîte noire** (*black box*). On ignore volontairement son fonctionnement interne (langage, framework, base de données interne) pour se concentrer sur son **environnement extérieur**.

On utilise ces diagrammes au tout début d'un projet :
- Lors de la rédaction de l'expression de besoin ou du cahier des charges.
- En introduction d'un dossier de conception technique (comme dans la section 4 de `docs/technique/conception.md` d'**eduQuiz**).
- En soutenance E5/E6 pour présenter rapidement le périmètre de la solution au jury.

---

## 2. Le diagramme de contexte statique

Le **diagramme de contexte statique** montre les **acteurs** (humains ou systèmes externes) qui interagissent avec le système, ainsi que le **nombre d'instances** possibles (multiplicités).

### Éléments autorisés et éléments interdits

| À inclure obligatoirement | À NE PAS inclure (hors sujet !) |
| :--- | :--- |
| Le **système central** (une seule boîte, nom clair) | Les modules internes (Contrôleurs, Modèles, Vues) |
| Les **acteurs humains** (rôles, pas des prénoms) | La base de données interne du système (elle fait partie du système) |
| Les **systèmes externes** (ex. Serveur SMTP, API paiement, LDAP) | Les fonctionnalités détaillées (réservées au Use Case) |
| Les **liens d'interaction** et leurs **multiplicités** (`1`, `0..*`, `1..*`) | Les flux chronologiques détaillés (réservés au diagramme de séquence) |

> [!warning] Point de vigilance — Base de données interne vs système externe
> Si la base de données MariaDB d'**eduQuiz** appartient entièrement à ton application, elle est **à l'intérieur** de la boîte noire : elle ne figure PAS comme acteur externe. En revanche, un **annuaire LDAP de l'établissement** ou un **serveur SMTP externe** d'envoi d'e-mails est bien un acteur externe !

### Exemple concret : contexte statique d'eduQuiz

> [!example] Dans tes projets BTS
> Dans `Cassin-SIO25-AP-PHP-KastnerAubin-NisanciAlihan/docs/technique/conception.md`, ton tout premier diagramme UML est le **Contexte statique** (`./media/contexteStatique.png`). Voici la représentation claire des acteurs d'**eduQuiz** et de leurs multiplicités :

```mermaid
flowchart LR
    ETU["Étudiant<br/>(Acteur humain)"] ---|"1..*          1"| SYS(["Système<br/>eduQuiz"])
    FORM["Formateur<br/>(Acteur humain)"] ---|"1..*          1"| SYS
    ADMIN["Administrateur<br/>(Acteur humain)"] ---|"1..*          1"| SYS
    SYS ---|"1          0..1"| SMTP["Serveur SMTP<br/>(Système externe)"]
```

**Lecture des multiplicités :**
- `1..*` côté Étudiant, Formateur et Administrateur : plusieurs utilisateurs de chaque rôle interagissent avec l'instance unique (`1`) du système **eduQuiz**.
- `0..1` côté Serveur SMTP : le système peut s'appuyer sur un serveur de messagerie externe pour envoyer les notifications ou réinitialisations de mot de passe.

---

## 3. Le diagramme de contexte dynamique (ou diagramme de flux)

Une fois les acteurs identifiés, le **diagramme de contexte dynamique** (aussi appelé **diagramme de flux** en Merise / analyse structurée) répond à la question : **quelles informations circulent entre le système et ses acteurs ?**

Chaque flèche est **orientée** (sens du flux) et **nommée** avec la donnée ou le message échangé :
- **Flux entrant** : information fournie par un acteur vers le système.
- **Flux sortant** : réponse, document ou notification renvoyée par le système vers l'acteur.

### Exemple 1 : contexte dynamique d'eduQuiz

```mermaid
flowchart LR
    ETU["Étudiant"] -->|"1. Identifiants, réponses QCM"| SYS(["Système<br/>eduQuiz"])
    SYS -->|"2. Liste QCM, sujets, notes"| ETU

    FORM["Formateur"] -->|"3. Questions, paramètres QCM"| SYS
    SYS -->|"4. QCM générés, stats classes"| FORM

    ADMIN["Administrateur"] -->|"5. Comptes, classes, matières, mots-clés"| SYS
    SYS -->|"6. Confirmations, listes de gestion"| ADMIN

    SYS -->|"7. Demande d'envoi d'e-mail"| SMTP["Serveur SMTP"]
    SMTP -->|"8. Statut d'envoi (OK / Erreur)"| SYS
```

### Exemple 2 : contexte dynamique du projet JPO

> [!example] Dans tes projets BTS
> Dans ton TP **JPO** (`TP/****/JPO/JPO.html`, `JPO_resultat.php`, `JPO.sql`), l'application enregistre les fiches de passage des visiteurs des Journées Portes Ouvertes et associe chaque visiteur à une formation du lycée.

```mermaid
flowchart LR
    VIS["Visiteur JPO"] -->|"Fiche renseignée (nom, établissement,<br/>formation souhaitée, intérêt)"| JPO(["Application Web<br/>JPO"])
    JPO -->|"Confirmation d'enregistrement<br/>et salle de la formation"| VIS

    ORG["Équipe pédagogique /<br/>Organisateur"] -->|"Consultation des statistiques<br/>par formation"| JPO
    JPO -->|"Liste des visiteurs et<br/>taux d'intérêt par filière"| ORG
```

---

## 4. Bien distinguer les 3 diagrammes d'analyse

En examen BTS SIO, il est fréquent de confondre le contexte statique, le contexte dynamique et le diagramme de cas d'utilisation. Ce tableau résume leur rôle exact :

| Critère | Contexte Statique | Contexte Dynamique (Flux) | Cas d'Utilisation (Use Case) |
| :--- | :--- | :--- | :--- |
| **Question clé** | *Qui* parle au système ? | *Quelles données* circulent ? | *Quelles fonctionnalités* rend le système ? |
| **Le système est...** | Une boîte noire | Une boîte noire | Une frontière contenant des bulles d'actions |
| **Liens** | Traits simples + multiplicités | Flèches orientées + noms de données | Associations + `<<include>>` / `<<extend>>` |
| **Niveau de détail** | Macro (périmètre global) | Macro (échanges entrants/sortants) | Fonctionnel (besoins métier détaillés) |

> [!tip] Bonne pratique en soutenance et en copie d'examen
> Vérifie toujours la **cohérence inter-diagrammes** : tout acteur présent dans ton diagramme de contexte statique doit se retrouver dans ton diagramme de contexte dynamique et dans ton diagramme de cas d'utilisation, avec exactement le même nom de rôle !

---

## 5. Erreurs classiques en examen BTS SIO

1. **Mettre des noms de personnes physiques au lieu de rôles** : écris `Formateur` ou `Étudiant`, jamais `M. ****` ou `Aubin`.
2. **Relier deux acteurs entre eux sans passer par le système** : un diagramme de contexte ne modélise que les échanges qui concernent le système informatique (exception : en diagramme de flux d'organisation Merise, on peut montrer un flux manuel externe en pointillés, mais pas en contexte système UML).
3. **Confondre acteur et matériel** : l'acteur n'est pas le `Navigateur Web` ou le `PC`, mais l'`Étudiant` qui utilise le navigateur. En revanche, un lecteur de badge RFID ou un serveur SMTP externe est bien un acteur système.
4. **Oublier un flux retour** : si un acteur soumet un formulaire ou une demande, le système renvoie presque toujours une confirmation, un résultat ou un message d'erreur.

---

## 🔗 Liens connexes

- [[00 - Index Diagrammes|Index Diagrammes]]
- [[Diagrammes - Cas d'Utilisation (Use Case UML)]]
- [[Diagrammes - Séquence, Activité et États-Transitions]]
- [[00 - Accueil]]

> [!nav] Continuer la lecture
> [[00 - Index Diagrammes|Index Diagrammes]] [[00 - Accueil|Accueil]] [[Diagrammes - Cas d'Utilisation (Use Case UML)|Cas d'Utilisation →]]
