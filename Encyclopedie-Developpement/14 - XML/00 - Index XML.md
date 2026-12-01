---
langage: XML
categorie: Index
niveau: Fondamental
tags:
  - xml
  - index
  - format-donnees
  - xsd
  - xpath
  - securite
  - bts-sio
projets_bts:
  - CreditCeleste2partie
  - SymfonyProject
  - CreditCeleste
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index par Catégorie|Par Catégorie]] · [[00 - Index C♯|C#]] [[00 - Index VB.NET|VB.NET]] [[00 - Index C++|C++]] [[00 - Index Python|Python]] [[00 - Index PHP|PHP]] [[00 - Index JavaScript|JavaScript]] [[00 - Index HTML & CSS|HTML & CSS]] [[00 - Index SQL|SQL]] [[00 - Index Rust|Rust]] [[00 - Index TypeScript|TypeScript]] [[00 - Index Go|Go]] [[00 - Index JSON|JSON]] [[00 - Index YAML|YAML]] [[00 - Index XML|XML]] [[00 - Index Diagrammes|Diagrammes]] [[00 - Index Linux|Linux]] [[00 - Index Docker|Docker]] [[00 - Index Apache|Apache]] [[00 - Index Git|Git]]

# 🏷️ Index — XML (eXtensible Markup Language)

> [!info] Pourquoi du comment
> **XML** (*eXtensible Markup Language*, standard W3C) est un langage à balises extensible conçu pour structurer, valider et échanger des documents riches avec une rigueur maximale. Même si JSON a pris le dessus sur les API REST publiques, XML reste omniprésent dans le monde professionnel : projets `.NET` (`.csproj`), suites de tests (`phpunit.dist.xml`), graphiques vectoriels (**SVG**), bureautique (**DOCX/XLSX**), facturation électronique (**Factur-X**), ERP et services bancaires (**SOAP**).

---

## 🗺️ Parcours de lecture recommandé

### 1. Syntaxe stricte, arbre et namespaces
- [[XML - Syntaxe, Arbre DOM, Attributs et Namespaces]] — Prolog XML, règles d'un document bien formé, attributs vs éléments enfants, entités prédéfinies, blocs `CDATA`, espaces de noms (`xmlns`) et analyse de tes vrais fichiers BTS (`.csproj`, `phpunit.dist.xml`, `App.config`).

### 2. Validation de schéma et interrogation
- [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)]] — Différence entre XML *bien formé* et *valide*, DTD vs **XSD** typé (`xs:restriction`, `pattern`, cardinalités), requêtes **XPath** et transformations **XSLT** vers HTML ou un autre XML.

### 3. Parsing performant, écosystème et sécurité XXE
- [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)]] — Comparatif DOM vs SAX/StAX, parsing concret en Python (`ElementTree`/`defusedxml`), C# (`XDocument` / LINQ to XML) et PHP (`SimpleXML`/`DOMDocument`), formats basés sur XML (SVG, RSS, SOAP, Maven, DOCX) et protection contre la faille critique **XXE (OWASP)**.

---

## 📂 Cartographie de tes fichiers XML en BTS

> [!example] Dans tes projets BTS
> XML pilote discrètement la compilation, l'exécution et les tests de tes projets C# et PHP :
>
> | Projet | Fichier | Rôle concret |
> | :--- | :--- | :--- |
> | **CreditCeleste2partie** | `CreditCeleste.csproj`, `Client.csproj`, `Credit.csproj` | Descripteur MSBuild (namespace MSBuild 2003, dépendances vers `Client.dll` et `CalculVb.dll`) |
> | **SymfonyProject** | `SymfonyProject/my_project/phpunit.dist.xml` | Configuration PHPUnit validée par schéma XSD (`xsi:noNamespaceSchemaLocation="...phpunit.xsd"`) |
> | **CreditCeleste / Projets .NET** | `App.config` | Configuration d'exécution du runtime `.NET Framework 4.7.2` |

---

## 🔗 Passerelles avec les autres fiches

- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]] — Références `<Reference Include="CalculVb...">` dans les `.csproj`
- [[PHP - Tests Unitaires (PHPUnit), Documentation et CI-CD]] — Utilisation de PHPUnit en contexte PHP
- [[PHP - Sécurité Web (XSS, CSRF, Injection SQL, RBAC)]] — Panorama sécurité OWASP (complémentaire à XXE)
- [[00 - Index HTML & CSS|Index HTML & CSS]] — HTML5 et SVG (XML embarqué dans le Web)
- [[00 - Index JSON|Index JSON]] · [[00 - Index YAML|Index YAML]] · [[00 - Accueil]]
