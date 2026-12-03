---
langage: XML
categorie: Format de données
niveau: Fondamental
tags:
  - xml
  - syntaxe
  - namespaces
  - cdata
  - csproj
  - phpunit
  - bts-sio
projets_bts:
  - CreditCeleste2partie
  - CreditCeleste
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[00 - Index XML|← Index XML]] [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)|Validation & XPath/XSLT →]]

# 🏷️ XML — Syntaxe, Arbre DOM, Attributs et Namespaces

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

## 4. Espaces de noms (Namespaces `xmlns`)

Imagine que tu fusionnes dans un même document un schéma **Facture** (qui possède `<client><nom>`) et un schéma **Livraison** (qui possède aussi `<client><nom>`). Pour éviter toute collision de balises, XML utilise les **espaces de noms** (*Namespaces*), identifiés par une URI unique :

- **Namespace par défaut** : `xmlns="http://exemple.fr/facture"` s'applique à l'élément et ses descendants sans préfixe.
- **Namespace préfixé** : `xmlns:liv="http://exemple.fr/livraison"` qualifie chaque balise avec `liv:`.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<commande xmlns="http://exemple.fr/facture"
          xmlns:liv="http://exemple.fr/livraison">
  <client>
    <nom>Entreprise Cassin</nom>
  </client>
  <liv:client>
    <liv:nom>Entrepôt Strasbourg</liv:nom>
    <liv:codePostal>67000</liv:codePostal>
  </liv:client>
</commande>
```

> [!tip] Bonne pratique : l'URI d'un namespace n'est pas téléchargée !
> Une URI comme `http://schemas.microsoft.com/developer/msbuild/2003` sert uniquement d'**identifiant unique mondial** (comme un nom de package Java `com.entreprise...`). Le parseur XML ne fait pas de requête HTTP vers cette adresse.

---

## 5. Tes vrais fichiers XML en BTS

> [!example] Dans tes projets BTS
> Tu as déjà rencontré des fichiers XML riches en namespaces, attributs et références dans tes projets C#/.NET et Symfony :
> - **`CreditCeleste2partie/Crédit/Crédit/Credit.csproj`** : décrit ton projet C# WinForms avec le namespace MSBuild par défaut et les références vers ta DLL VB.NET (`CalculVb.dll`, voir [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]]).
> - **`SymfonyProject/my_project/phpunit.dist.xml`** : déclare le préfixe `xmlns:xsi` pour lier la configuration de tes tests à son schéma officiel `phpunit.xsd`.
> - **`CreditCeleste/App.config`** : indique la version du runtime `.NET Framework 4.7.2`.

Extrait réel de `CreditCeleste2partie/Crédit/Crédit/Credit.csproj` :

```xml
<?xml version="1.0" encoding="utf-8"?>
<Project ToolsVersion="15.0" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <RootNamespace>Crédit</RootNamespace>
    <AssemblyName>Crédit</AssemblyName>
    <TargetFrameworkVersion>v4.7.2</TargetFrameworkVersion>
  </PropertyGroup>
  <ItemGroup>
    <Reference Include="CalculVb, Version=1.0.0.0, Culture=neutral, processorArchitecture=MSIL">
      <SpecificVersion>False</SpecificVersion>
      <HintPath>..\..\CalculVb\CalculVb\bin\Debug\CalculVb.dll</HintPath>
    </Reference>
    <Reference Include="System" />
  </ItemGroup>
</Project>
```

Extrait réel de `SymfonyProject/my_project/phpunit.dist.xml` :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<phpunit xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="vendor/phpunit/phpunit/phpunit.xsd"
         colors="true"
         failOnWarning="true"
         bootstrap="tests/bootstrap.php">
    <php>
        <server name="APP_ENV" value="test" force="true" />
    </php>
    <testsuites>
        <testsuite name="Project Test Suite">
            <directory>tests</directory>
        </testsuite>
    </testsuites>
</phpunit>
```

Extrait réel de `CreditCeleste/App.config` :

```xml
<?xml version="1.0" encoding="utf-8" ?>
<configuration>
    <startup>
        <supportedRuntime version="v4.0" sku=".NETFramework,Version=v4.7.2" />
    </startup>
</configuration>
```

> [!warning] Point de vigilance : l'encodage et le BOM UTF-8
> Dans `Credit.csproj`, un caractère invisible **BOM UTF-8** (`EF BB BF`) précède `<?xml ...?>` (ajouté par Visual Studio). Sous Linux ou certains parseurs stricts, un espace ou caractère avant `<?xml` provoque une erreur `XML declaration allowed only at the start of the document`. Enregistre toujours tes fichiers XML en **UTF-8 sans BOM** dès que tu les édites à la main.

---

## Liens connexes

- [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)]] — Valider avec XSD, interroger avec XPath et transformer avec XSLT
- [[XML - Parsing (DOM, SAX, StAX), SOAP, SVG et Sécurité (XXE)]] — Parsing en Python/C#/PHP et sécurité XXE
- [[C♯ - Bibliothèques DLL et Interopérabilité VB.NET]] — Comprendre `<Reference>` et `<HintPath>` dans `CreditCeleste2partie`
- [[00 - Index XML|Index XML]]

> [!nav] Continuer la lecture
> [[00 - Index XML|← Index XML]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[XML - Validation (DTD, XSD) et Interrogation (XPath, XSLT)|Validation & XPath/XSLT →]]
