---
langage: XML
categorie: Parsing & Sécurité
niveau: Avancé
tags:
  - xml
  - xxe
  - owasp
  - cwe-611
  - securite
projets_bts:
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[05 - XML - Parsing|← Parsing]] [[00 - Index Diagrammes|Diagrammes →]]

# 🛡️ XML — Sécurité et Faille XXE

> [!info] Pourquoi du comment
> Côté cybersécurité, tout développeur doit connaître la faille **XXE (XML External Entity)**, classée parmi les vulnérabilités critiques de l'OWASP. Mal configuré, un simple parseur XML peut exposer les secrets du serveur ou faire tomber l'application en quelques millisecondes.

---

## 1. La faille XXE (XML External Entity — OWASP)

> [!warning] Vulnérabilité critique (OWASP Top 10 / CWE-611)
> La spécification XML permet de définir dans un bloc `<!DOCTYPE ...>` des **entités externes** pointant vers un fichier local (`file:///...`) ou une URL réseau (`http://...`). Si un parseur résout ces entités par défaut sur un XML fourni par un utilisateur (import de fichier, upload SVG, API SOAP), un attaquant peut **lire des fichiers sensibles du serveur** (`/etc/passwd`, `.env`, clés SSH) ou lancer une attaque **SSRF** sur ton réseau interne !

### Mécanisme de l'attaque (lecture de fichier local)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE foo [
  <!ENTITY secret SYSTEM "file:///etc/passwd">
]>
<utilisateur>
  <nom>&secret;</nom>
</utilisateur>
```

Si l'application renvoie ensuite le champ `<nom>` dans sa réponse ou dans un message d'erreur, le serveur substitue `&secret;` par le **contenu intégral de `/etc/passwd`** (ou effectue une requête HTTP interne via `http://169.254.169.254/latest/meta-data/` sur le cloud pour voler les identifiants AWS/Azure) !

Autre attaque liée aux DTD : la **bombe *Billion Laughs***, où une dizaine d'entités imbriquées font gonfler un fichier de 1 Ko à plusieurs gigaoctets en RAM, provoquant un **déni de service (DoS)** instantané.

---

## 2. Comment bloquer définitivement XXE dans chaque langage

La défense universelle consiste à **désactiver complètement les DTD (`DOCTYPE`) et la résolution d'entités externes** dans ton parseur :

- **Python** : utilise **`defusedxml`** (qui bloque DTD et entités externes par défaut) au lieu des modules standards `xml.dom` / `xml.sax` / `lxml` non durcis.
- **PHP (8.0+)** : le chargement d'entités externes est désactivé par défaut depuis PHP 8.0 (`libxml` moderne), mais passe toujours **`LIBXML_NONET`** et ne passe **jamais** `LIBXML_NOENT` ni `LIBXML_DTDLOAD` !
- **C# (.NET)** : depuis .NET 4.5.2+, `XmlReaderSettings.DtdProcessing` vaut `Prohibit` par défaut ; garde-le explicitement à **`DtdProcessing.Prohibit`** et **`XmlResolver = null`**.

```csharp
using System.Xml;
using System.Xml.Linq;

// ✅ Configuration C# blindée contre XXE et Billion Laughs
var settings = new XmlReaderSettings
{
    DtdProcessing = DtdProcessing.Prohibit, // Interdit totalement <!DOCTYPE>
    XmlResolver = null,                     // Interdit toute résolution externe
    MaxCharactersFromEntities = 1024
};

using var reader = XmlReader.Create("entree_utilisateur.xml", settings);
XDocument doc = XDocument.Load(reader);
```

```php
<?php
// ✅ PHP sécurisé : rejette les requêtes réseau et interdit la substitution d'entités
$dom = new DOMDocument();
// Ne JAMAIS passer LIBXML_NOENT ou LIBXML_DTDLOAD sur une entrée non fiable !
$dom->loadXML($xmlUtilisateur, LIBXML_NONET);
```

> [!tip] Bonne pratique : pense aux uploads cachés (SVG, DOCX, XLSX) !
> Beaucoup de développeurs oublient que les fichiers **SVG**, **DOCX** et **XLSX** contiennent du XML. Si ton application convertit un SVG uploadé en PNG ou importe un tableau Excel côté serveur, les parseurs sous-jacents doivent impérativement être à jour et protégés contre XXE.

---

> [!nav] Continuer la lecture
> [[05 - XML - Parsing|← Parsing]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[00 - Index Diagrammes|Diagrammes →]]
