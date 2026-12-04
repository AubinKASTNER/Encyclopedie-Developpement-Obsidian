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
- [[01 - XML - Syntaxe]] — Prolog XML, règles d'un document bien formé, attributs vs éléments enfants, entités prédéfinies et blocs `CDATA`.
- [[02 - XML - Namespaces]] — Espaces de noms (`xmlns`), analyse de tes vrais fichiers BTS (`.csproj`, `phpunit.dist.xml`, `App.config`) et encodage BOM UTF-8.

### 2. Validation de schéma et interrogation
- [[03 - XML - DTD et XSD]] — Différence entre XML *bien formé* et *valide*, DTD historique vs **XSD** typé (`xs:restriction`, `pattern`, cardinalités) et `xmllint`.
- [[04 - XML - XPath et XSLT]] — Requêtes **XPath** (indexation à `1`, filtres, fonctions) et transformations **XSLT** vers HTML ou un autre XML.

### 3. Parsing performant, écosystème et sécurité XXE
- [[05 - XML - Parsing]] — Comparatif DOM vs SAX/StAX, parsing concret en Python (`defusedxml`), C# (`XDocument` / LINQ to XML) et PHP (`SimpleXML`/`DOMDocument`), et formats XML (SVG, RSS, SOAP, Maven, DOCX).
- [[06 - XML - Sécurité XXE]] — Mécanisme de la faille critique **XXE (OWASP / CWE-611)**, bombe *Billion Laughs* et défense par langage.

---

## 📂 Cartographie de tes fichiers XML en BTS

> [!example] Dans tes projets BTS
> XML pilote discrètement la compilation, l'exécution et les tests de tes projets C# et PHP :
>
> | Projet | Fichier | Rôle concret | Fiche associée |
> | :--- | :--- | :--- | :--- |
> | **CreditCeleste2partie** | `CreditCeleste.csproj`, `Client.csproj`, `Credit.csproj` | Descripteur MSBuild (namespace MSBuild 2003, dépendances vers `Client.dll` et `CalculVb.dll`) | [[02 - XML - Namespaces]] · [[05 - XML - Parsing]] |
> | **SymfonyProject** | `SymfonyProject/my_project/phpunit.dist.xml` | Configuration PHPUnit validée par schéma XSD (`xsi:noNamespaceSchemaLocation="...phpunit.xsd"`) | [[02 - XML - Namespaces]] · [[03 - XML - DTD et XSD]] |
> | **CreditCeleste / Projets .NET** | `App.config` | Configuration d'exécution du runtime `.NET Framework 4.7.2` | [[02 - XML - Namespaces]] |
