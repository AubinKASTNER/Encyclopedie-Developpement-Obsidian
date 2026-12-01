---
langage: XML
categorie: Parsing & Sécurité
niveau: Avancé
tags:
  - xml
  - dom
  - sax
  - stax
  - soap
  - svg
  - xxe
  - owasp
  - securite
projets_bts:
  - CreditCeleste2partie
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)|← Validation & XPath/XSLT]] [[00 - Accueil|Accueil →]]

# 🛡️ XML — Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)

> [!info] Pourquoi du comment
> Pour exploiter un document XML dans ton code, deux grandes stratégies s'opposent : charger **tout l'arbre en mémoire** (**DOM**) pour le parcourir librement, ou lire le fichier **en flux continu** (**SAX / StAX**) pour traiter des exports de plusieurs gigaoctets sans saturer la RAM. Côté cybersécurité, tout développeur doit connaître la faille **XXE (XML External Entity)**, classée parmi les vulnérabilités critiques de l'OWASP.

---

## 1. DOM vs SAX vs StAX : quelle stratégie de parsing ?

| Approche | Fonctionnement | Empreinte RAM | Modification / XPath | Quand l'utiliser ? |
| :--- | :--- | :--- | :--- | :--- |
| **DOM** (*Document Object Model*) | Charge **tout** le XML sous forme d'arbre en RAM | Élevée (~3 à 5× la taille du fichier) | Oui (lecture aléatoire, XPath, écriture) | Fichiers petits/moyens (< 50 Mo), config, API |
| **SAX** (*Simple API for XML*) | Modèle **Push** : déclenche des callbacks (`startElement`, `endElement`) au fil de la lecture | **Minuscule** (constante) | Non (lecture séquentielle seule) | Très gros fichiers (plusieurs Go) en lecture seule |
| **StAX** (*Streaming API for XML*) | Modèle **Pull** : ton code demande l'événement suivant via un itérateur (`XMLReader`, `iterparse`) | **Minuscule** (constante) | Non (mais contrôle fin, on peut s'arrêter tôt) | Gros flux XML quand on veut un code plus lisible que SAX |

---

## 2. Exemples concrets de parsing (Python, C#, PHP)

### Python (`defusedxml` & `xml.etree.ElementTree`)
La bibliothèque standard `xml.etree.ElementTree` est simple pour du XML interne maîtrisé, mais dès que le XML provient d'une source externe, utilise **`defusedxml`** (même API, protection anti-XXE et anti-bombe mémoire intégrée !).

```python
import defusedxml.ElementTree as ET

# Lecture sécurisée d'un fichier .csproj ou catalogue.xml
arbre = ET.parse("catalogue.xml")
racine = arbre.getroot()

for produit in racine.findall("produit"):
    pid = produit.attrib["id"]
    nom = produit.findtext("nom", default="Inconnu")
    prix = float(produit.attrib["prix"])
    print(f"[{pid}] {nom} — {prix:.2f} €")
```

### C# (`XDocument` / LINQ to XML)
En C#, **`System.Xml.Linq`** (`XDocument`) — déjà référencé dans tes projets `CreditCeleste.csproj` via `<Reference Include="System.Xml.Linq" />` ! — combine le parsing DOM avec la puissance de **LINQ**.

```csharp
using System.Xml.Linq;

XDocument doc = XDocument.Load("catalogue.xml");

var abordables = doc.Descendants("produit")
    .Where(p => (decimal)p.Attribute("prix")! < 50m)
    .Select(p => new
    {
        Id = (int)p.Attribute("id")!,
        Nom = (string)p.Element("nom")!
    });

foreach (var item in abordables)
{
    Console.WriteLine($"{item.Id} : {item.Nom}");
}
```

### PHP (`SimpleXML` & `DOMDocument`)
PHP propose **`SimpleXML`** pour une lecture concise et **`DOMDocument`** (+ `DOMXPath`) pour les besoins avancés (XPath, validation XSD, manipulation fine).

```php
<?php
declare(strict_types=1);

$xml = simplexml_load_file('catalogue.xml', 'SimpleXMLElement', LIBXML_NONET);
if ($xml === false) {
    throw new RuntimeException('XML invalide');
}

foreach ($xml->produit as $produit) {
    echo sprintf(
        "[%s] %s (%s €)\n",
        (string) $produit['id'],
        (string) $produit->nom,
        (string) $produit['prix']
    );
}
```

---

## 3. Les formats majeurs bâtis sur XML

Tu utilises XML tous les jours, souvent sans même le savoir :

- **SVG (*Scalable Vector Graphics*)** : images vectorielles redimensionnables à l'infini, intégrables directement dans du HTML et stylables en CSS (voir [[00 - Index HTML & CSS|Index HTML & CSS]]).
- **RSS / Atom** : flux de syndication pour suivre les actualités et podcasts.
- **SOAP / WSDL** : protocole de services Web d'entreprise (banques, assurances, santé) où WSDL décrit le contrat des méthodes et XSD valide chaque enveloppe SOAP.
- **Maven (`pom.xml`) & MSBuild (`.csproj`)** : descripteurs de build et dépendances en Java et .NET.
- **DOCX, XLSX, PPTX, ODT** : ce sont en réalité des **archives ZIP** contenant des fichiers XML ! Renomme ton `RAPPORT DE STAGE.docx` en `.zip` et ouvre-le : tu découvriras `word/document.xml`.

Exemple d'une icône vectorielle **SVG** (pur XML !) :

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="64" height="64">
  <circle cx="50" cy="50" r="45" fill="#2563eb" />
  <text x="50" y="58" text-anchor="middle" fill="#ffffff" font-size="28">XML</text>
</svg>
```

---

## 4. Sécurité critique : la faille XXE (XML External Entity — OWASP)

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

### Comment bloquer définitivement XXE dans chaque langage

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

## Liens connexes

- [[XML - Syntaxe, Arbre DOM, Attributs et Namespaces]] — Syntaxe, namespaces et tes vrais fichiers `.csproj` / `phpunit.dist.xml`
- [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)]] — Schémas XSD, XPath et transformations XSLT
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] — Autres failles OWASP incontournables
- [[YAML - Concepts Avancés (Kubernetes, OpenAPI, Ansible et Parsing)]] — Comparer XXE avec la faille `yaml.load()`
- [[C♯ - Dates, Exceptions et Fichiers]] · [[00 - Index Python|Index Python]]

> [!nav] Continuer la lecture
> [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)|← Validation & XPath/XSLT]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Catégories →]]
