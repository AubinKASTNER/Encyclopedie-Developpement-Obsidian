---
langage: XML
categorie: Format de données
niveau: Fondamental
tags:
  - xml
  - syntaxe
  - cdata
  - entites
  - bts-sio
projets_bts:
  - CreditCeleste2partie
  - CreditCeleste
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index XML|← Index XML]] [[02 - XML - Namespaces|Namespaces →]]

# 🏷️ XML — Syntaxe, Attributs et CDATA

> [!info] Pourquoi du comment
> **XML** (*eXtensible Markup Language*) a été conçu par le W3C pour représenter des données hiérarchiques sous forme d'**arbre** tout en séparant la structure (les balises que **tu** inventes) de la présentation. Contrairement à HTML (tolérant face aux erreurs), un parseur XML applique une tolérance zéro : une seule balise mal fermée rend tout le document inutilisable, ce qui garantit l'intégrité des échanges entre ERP, banques et systèmes d'entreprise.

---

## 1. Anatomie d'un document XML « bien formé »

Pour être **bien formé** (*well-formed*), un document XML doit respecter 6 règles absolues :

1. **Prolog facultatif mais recommandé** en toute première ligne (sans espace ni ligne vide avant !) : `<?xml version="1.0" encoding="UTF-8"?>`.
2. **Un seul élément racine** englobe tout le reste du document.
3. **Toute balise ouverte doit être fermée** (`<nom>...</nom>`) ou **auto-fermante** (`<Reference Include="System" />`).
4. **Sensibilité stricte à la casse** : `<Client>` et `<client>` sont deux balises différentes.
5. **Imbrication propre** : `<a><b></b></a>` est valide ; `<a><b></a></b>` est interdit.
6. **Valeurs d'attributs toujours entre guillemets** (doubles `"..."` ou simples `'...'`).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!-- Commentaire XML : ne jamais mettre "--" à l'intérieur -->
<concession id="CONC-01" devise="EUR">
  <vehicule disponible="true">
    <marque>Peugeot</marque>
    <modele>308</modele>
    <prix>24900</prix>
  </vehicule>
</concession>
```

---

## 2. Attributs vs Éléments enfants : comment choisir ?

C'est la grande question de modélisation en XML. Voici la règle d'or appliquée dans l'industrie :

| Utilise un **attribut** (`id="42"`) | Utilise un **élément enfant** (`<nom>...</nom>`) |
| :--- | :--- |
| Métadonnées courtes et atomiques (`id`, `lang`, `type`, `devise`) | Données métier principales (texte long, prix, adresse) |
| Valeur unique (un attribut ne peut pas se répéter) | Valeurs répétables (liste de `<vehicule>` ou `<tag>`) |
| Identifiants techniques ou drapeaux booléens | Contenu appelé à s'enrichir de sous-éléments plus tard |

---

## 3. Caractères spéciaux et sections `CDATA`

Certains caractères ont un sens syntaxique pour le parseur XML. Dans un texte ou un attribut, tu dois les remplacer par leurs **5 entités prédéfinies** :

| Caractère | Entité XML | Usage typique |
| :--- | :--- | :--- |
| `<` | `&lt;` | Inférieur (`prix < 50` → `prix &lt; 50`) |
| `>` | `&gt;` | Supérieur |
| `&` | `&amp;` | Esperluette (`R&D` → `R&amp;D`) |
| `"` | `&quot;` | Guillemet double dans un attribut |
| `'` | `&apos;` | Apostrophe dans un attribut entouré de `'...'` |

Si tu dois embarquer un bloc entier de code SQL, HTML ou JavaScript rempli de `<` et de `&`, utilise une section **`<![CDATA[ ... ]]>`** : le parseur traite tout son contenu comme du texte brut littéral sans interpréter les balises.

```xml
<requete nom="clients_vip">
  <![CDATA[
    SELECT id, nom FROM clients WHERE solde > 1000 AND actif = 1;
  ]]>
</requete>
```

---

> [!nav] Continuer la lecture
> [[00 - Index XML|← Index XML]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[02 - XML - Namespaces|Namespaces →]]
