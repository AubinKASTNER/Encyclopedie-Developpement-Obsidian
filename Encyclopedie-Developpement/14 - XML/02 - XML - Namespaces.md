---
langage: XML
categorie: Format de données
niveau: Fondamental
tags:
  - xml
  - namespaces
  - csproj
  - phpunit
  - bom
  - bts-sio
projets_bts:
  - CreditCeleste2partie
  - CreditCeleste
  - SymfonyProject
---

> [!nav] Navigation
> [[00 - Accueil|Accueil]] [[00 - Index XML|Index XML]] [[00 - Index par Catégorie|Catégories]] · [[01 - XML - Syntaxe|← Syntaxe]] [[03 - XML - DTD et XSD|DTD et XSD →]]

# 🌐 XML — Namespaces et Fichiers BTS

> [!info] Pourquoi du comment
> Dès qu'un document XML combine plusieurs vocabulaires (facturation + livraison, configuration + schéma XSD), les **espaces de noms** (`xmlns`) évitent toute collision entre balises de même nom. On les retrouve au cœur des fichiers `.csproj` et `phpunit.dist.xml` de tes projets BTS.

---

## 1. Espaces de noms (Namespaces `xmlns`)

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

## 2. Tes vrais fichiers XML en BTS

> [!example] Dans tes projets BTS
> Tu as déjà rencontré des fichiers XML riches en namespaces, attributs et références dans tes projets C#/.NET et Symfony :
> - **`CreditCeleste2partie/Crédit/Crédit/Credit.csproj`** : décrit ton projet C# WinForms avec le namespace MSBuild par défaut et les références vers ta DLL VB.NET (`CalculVb.dll`, voir [[00 - Index C♯|Index C#]]).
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

> [!nav] Continuer la lecture
> [[01 - XML - Syntaxe|← Syntaxe]] [[00 - Index XML|Index XML]] [[00 - Accueil|Accueil]] [[03 - XML - DTD et XSD|DTD et XSD →]]
