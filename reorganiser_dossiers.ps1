# Script de réorganisation thématique du coffre Obsidian
# Exécuter depuis PowerShell (ferme Obsidian avant, puis rouvre-le après) :
#   cd C:\Users\OB1\Documents\Encyclopedie-Developpement
#   powershell -ExecutionPolicy Bypass -File .\reorganiser_dossiers.ps1

$vault = Join-Path $PSScriptRoot "Encyclopedie-Developpement"

$categories = @(
    "01 - Programmation",
    "02 - Bases de Données",
    "03 - Formats de Données",
    "04 - Conception & Modélisation",
    "05 - OS",
    "06 - Infrastructure & DevOps"
)

foreach ($cat in $categories) {
    $dir = Join-Path $vault $cat
    if (-not (Test-Path -LiteralPath $dir)) {
        New-Item -ItemType Directory -Path $dir | Out-Null
    }
}

$moves = @(
    # 01 - Programmation
    @{ Src = "01 - C♯";                         Dst = "01 - Programmation\C♯" },
    @{ Src = "02 - VB.NET";                     Dst = "01 - Programmation\VB.NET" },
    @{ Src = "03 - C++";                        Dst = "01 - Programmation\C++" },
    @{ Src = "04 - Python";                     Dst = "01 - Programmation\Python" },
    @{ Src = "05 - PHP";                        Dst = "01 - Programmation\PHP" },
    @{ Src = "06 - JavaScript";                 Dst = "01 - Programmation\JavaScript" },
    @{ Src = "07 - HTML & CSS";                 Dst = "01 - Programmation\HTML & CSS" },
    @{ Src = "09 - Rust";                       Dst = "01 - Programmation\Rust" },
    @{ Src = "10 - TypeScript";                 Dst = "01 - Programmation\TypeScript" },
    @{ Src = "11 - Go";                         Dst = "01 - Programmation\Go" },
    @{ Src = "20 - Ruby";                       Dst = "01 - Programmation\Ruby" },

    # 02 - Bases de Données
    @{ Src = "08 - SQL & Bases de Données";     Dst = "02 - Bases de Données\SQL" },

    # 03 - Formats de Données
    @{ Src = "12 - JSON";                       Dst = "03 - Formats de Données\JSON" },
    @{ Src = "13 - YAML";                       Dst = "03 - Formats de Données\YAML" },
    @{ Src = "14 - XML";                        Dst = "03 - Formats de Données\XML" },

    # 04 - Conception & Modélisation
    @{ Src = "15 - Diagrammes et Modélisation"; Dst = "04 - Conception & Modélisation\Diagrammes" },

    # 05 - OS
    @{ Src = "16 - OS\Linux";                   Dst = "05 - OS\Linux" },

    # 06 - Infrastructure & DevOps
    @{ Src = "17 - Docker";                     Dst = "06 - Infrastructure & DevOps\Docker" },
    @{ Src = "18 - Apache";                     Dst = "06 - Infrastructure & DevOps\Apache" },
    @{ Src = "19 - Git";                        Dst = "06 - Infrastructure & DevOps\Git" }
)

$moved = 0
foreach ($m in $moves) {
    $srcPath = Join-Path $vault $m.Src
    $dstPath = Join-Path $vault $m.Dst
    if (Test-Path -LiteralPath $srcPath) {
        if (-not (Test-Path -LiteralPath $dstPath)) {
            Move-Item -LiteralPath $srcPath -Destination $dstPath
            Write-Host "[OK] $($m.Src) -> $($m.Dst)" -ForegroundColor Green
            $moved++
        } else {
            Write-Host "[SKIP] Destination existe déjà : $($m.Dst)" -ForegroundColor Yellow
        }
    } else {
        Write-Host "[ABSENT] $($m.Src)" -ForegroundColor DarkGray
    }
}

# Supprimer l'ancien dossier vide "16 - OS"
$oldOs = Join-Path $vault "16 - OS"
if ((Test-Path -LiteralPath $oldOs) -and ((Get-ChildItem -LiteralPath $oldOs).Count -eq 0)) {
    Remove-Item -LiteralPath $oldOs -Force
    Write-Host "[CLEAN] Ancien dossier vide '16 - OS' supprimé." -ForegroundColor Cyan
}

Write-Host "`nRéorganisation terminée : $moved dossiers déplacés." -ForegroundColor Green
Write-Host "Tu peux maintenant rouvrir Obsidian, supprimer ce script et faire Git: Commit-and-sync." -ForegroundColor Cyan
