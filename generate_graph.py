#!/usr/bin/env python3
"""
Générateur du graphe 3D interactif de l'Encyclopédie du Développement.
Scanne toutes les notes Markdown du coffre Obsidian et génère un fichier HTML
autonome (graph-encyclopedie.html) ouvrable instantanément en local sans serveur.

Usage:
    python3 generate_graph.py
"""

import glob
import json
import os
import re
from collections import Counter, defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.join(BASE_DIR, "Encyclopedie-Developpement")
OUTPUT_HTML = os.path.join(BASE_DIR, "graph-encyclopedie.html")

# Couleurs vives et bien distinctes par langage / module (avec fallback vif automatique)
CHAPTER_COLORS = {
    "00 - Sommaire": "#ffffff",
    "C♯": "#a855f7",
    "VB.NET": "#6366f1",
    "C++": "#3b82f6",
    "Python": "#ffe600",
    "PHP": "#d946ef",
    "JavaScript": "#ffb703",
    "HTML & CSS": "#ff5400",
    "Ruby": "#ff1744",
    "Rust": "#ff7b00",
    "TypeScript": "#00a8ff",
    "Go": "#00f5d4",
    "SQL": "#00e5ff",
    "JSON": "#a3ff12",
    "YAML": "#ff4d8d",
    "XML": "#ff9f1c",
    "Diagrammes": "#c77dff",
    "Linux": "#00ff88",
    "Docker": "#00bbf9",
    "Apache": "#ff2a6d",
    "Git": "#ff6b4a",
}

VIVID_FALLBACK_PALETTE = [
    "#3b82f6", "#a855f7", "#a3ff12", "#ff5400",
    "#00bbf9", "#ff4d8d", "#ffd43b", "#00ff88",
    "#d946ef", "#00f5d4", "#ff2a6d", "#ff9f1c",
]


def get_chapter_color(chapter: str) -> str:
    if chapter in CHAPTER_COLORS:
        return CHAPTER_COLORS[chapter]
    h = 0
    for ch in chapter:
        h = ((h << 5) - h + ord(ch)) & 0xFFFFFFFF
    return VIVID_FALLBACK_PALETTE[h % len(VIVID_FALLBACK_PALETTE)]


def parse_frontmatter_fallback(raw: str) -> dict:
    """Parseur YAML minimal sans dépendance externe pour le frontmatter Obsidian."""
    data = {}
    current_key = None
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        list_match = re.match(r"^\s*-\s+(.*)$", line)
        if list_match and current_key is not None:
            val = list_match.group(1).strip().strip('"').strip("'")
            if not isinstance(data.get(current_key), list):
                data[current_key] = []
            if val:
                data[current_key].append(val)
            continue
        kv_match = re.match(r"^([A-Za-z0-9_\-]+)\s*:\s*(.*)$", line)
        if kv_match:
            key = kv_match.group(1).strip()
            val = kv_match.group(2).strip()
            current_key = key
            if val == "":
                data[key] = []
            elif val.startswith("[") and val.endswith("]"):
                items = [
                    x.strip().strip('"').strip("'")
                    for x in val[1:-1].split(",")
                    if x.strip()
                ]
                data[key] = items
            else:
                data[key] = val.strip('"').strip("'")
    return data


def parse_frontmatter(text: str):
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?", text, re.S)
    if not m:
        return {}, text
    raw_fm = m.group(1)
    body = text[m.end():]
    try:
        import yaml  # type: ignore

        fm = yaml.safe_load(raw_fm) or {}
        if not isinstance(fm, dict):
            fm = {}
    except Exception:
        fm = parse_frontmatter_fallback(raw_fm)
    return fm, body


def clean_markdown(text: str) -> str:
    text = re.sub(r"\[\[([^\]|]+?)(?:\\?\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_summary(body: str) -> str:
    lines = body.splitlines()
    in_info = False
    buf = []
    for line in lines:
        if re.match(r"^\s*>\s*\[!info\]", line, re.I):
            in_info = True
            continue
        if in_info:
            if line.strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", line))
            else:
                break
    if buf:
        summary = clean_markdown(" ".join(buf))
        return summary[:320] + ("…" if len(summary) > 320 else "")
    for line in lines:
        s = line.strip()
        if s and not s.startswith("#") and not s.startswith(">") and not s.startswith("---") and not s.startswith("|"):
            summary = clean_markdown(s)
            return summary[:260] + ("…" if len(summary) > 260 else "")
    return ""


def extract_wikilinks(body: str):
    """Retourne une liste de tuples (target_stem, kind) avec kind in {'nav', 'body'}."""
    results = []
    in_nav = False
    for line in body.splitlines():
        stripped = line.strip()
        if re.match(r"^>\s*\[!nav\]", stripped, re.I):
            in_nav = True
        elif in_nav and not stripped.startswith(">"):
            in_nav = False

        kind = "nav" if in_nav else "body"
        for m in re.finditer(r"\[\[([^\]]+)\]\]", line):
            raw = m.group(1).replace("\\|", "|")
            target = raw.split("|", 1)[0].split("#", 1)[0].strip()
            if target:
                results.append((target, kind))
    return results


def build_graph_data():
    md_files = sorted(glob.glob(os.path.join(VAULT_DIR, "**", "*.md"), recursive=True))
    if not md_files:
        raise FileNotFoundError(f"Aucun fichier .md trouvé dans {VAULT_DIR}")

    notes_by_stem = {}
    notes_by_lower = {}
    alias_map = {}
    raw_notes = []

    for fpath in md_files:
        rel_path = os.path.relpath(fpath, VAULT_DIR).replace("\\", "/")
        stem = os.path.splitext(os.path.basename(fpath))[0]
        parts = rel_path.split("/")
        chapter = parts[1] if len(parts) >= 3 else parts[0]

        with open(fpath, "r", encoding="utf-8", errors="ignore") as fp:
            text = fp.read()

        fm, body = parse_frontmatter(text)
        h1_match = re.search(r"^#\s+(.+)$", body, re.M)
        title = clean_markdown(h1_match.group(1)) if h1_match else stem
        short_label = re.sub(r"^\d+\s*-\s*", "", stem).strip()

        headings = [
            clean_markdown(h)
            for h in re.findall(r"^##\s+(.+)$", body, re.M)
        ][:12]

        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        tags = [str(t).strip().lstrip("#") for t in tags if str(t).strip()]

        projets = fm.get("projets_bts") or []
        if isinstance(projets, str):
            projets = [projets]
        projets = [str(p).strip() for p in projets if str(p).strip()]

        aliases = fm.get("aliases") or []
        if isinstance(aliases, str):
            aliases = [aliases]
        aliases = [str(a).strip() for a in aliases if str(a).strip()]

        is_index = stem.startswith("00 -")

        note_obj = {
            "id": f"note:{stem}",
            "stem": stem,
            "label": short_label,
            "title": title,
            "type": "index" if is_index else "note",
            "chapter": chapter,
            "color": get_chapter_color(chapter),
            "langage": str(fm.get("langage") or ""),
            "categorie": str(fm.get("categorie") or ""),
            "niveau": str(fm.get("niveau") or ""),
            "relPath": rel_path,
            "summary": extract_summary(body),
            "headings": headings,
            "tags": tags,
            "projets": projets,
            "raw_links": extract_wikilinks(body),
        }

        raw_notes.append(note_obj)
        notes_by_stem[stem] = note_obj["id"]
        notes_by_lower[stem.lower()] = note_obj["id"]
        notes_by_lower[rel_path[:-3].lower()] = note_obj["id"]
        for al in aliases:
            alias_map[al.lower()] = note_obj["id"]

    nodes = []
    edges = []
    edge_dedup = set()

    for n in raw_notes:
        nodes.append(
            {
                "id": n["id"],
                "label": n["label"],
                "title": n["title"],
                "type": n["type"],
                "chapter": n["chapter"],
                "color": n["color"],
                "langage": n["langage"],
                "categorie": n["categorie"],
                "niveau": n["niveau"],
                "relPath": n["relPath"],
                "summary": n["summary"],
                "headings": n["headings"],
                "tags": n["tags"],
                "projets": n["projets"],
            }
        )

    for n in raw_notes:
        src = n["id"]
        for target_raw, kind in n["raw_links"]:
            target_key = target_raw.split("/")[-1]
            dst = (
                notes_by_stem.get(target_raw)
                or notes_by_stem.get(target_key)
                or notes_by_lower.get(target_raw.lower())
                or notes_by_lower.get(target_key.lower())
                or alias_map.get(target_raw.lower())
            )
            if not dst or dst == src:
                continue
            # Les liens du menu déroulant d'Accueil vers les sous-fiches sont des raccourcis de nav :
            # on garde Accueil -> Index comme structure principale pour éviter l'effet "boule"
            if src == "note:00 - Accueil" and not dst.startswith("note:00 -"):
                kind = "nav"
            if (src, dst, "body") in edge_dedup:
                continue
            if kind == "nav" and (src, dst, "nav") in edge_dedup:
                continue
            edge_dedup.add((src, dst, kind))
            edges.append({"source": src, "target": dst, "kind": kind})

    tag_notes = defaultdict(list)
    tag_chapters = defaultdict(Counter)
    for n in raw_notes:
        for t in n["tags"]:
            t_norm = t.lower()
            tag_notes[t_norm].append(n["id"])
            tag_chapters[t_norm][n["chapter"]] += 1

    for t_norm, note_ids in sorted(tag_notes.items()):
        dom_chapter = tag_chapters[t_norm].most_common(1)[0][0]
        tag_id = f"tag:{t_norm}"
        nodes.append(
            {
                "id": tag_id,
                "label": f"#{t_norm}",
                "title": f"Tag #{t_norm}",
                "type": "tag",
                "chapter": dom_chapter,
                "color": get_chapter_color(dom_chapter),
                "langage": "",
                "categorie": "Tag",
                "niveau": "",
                "relPath": "",
                "summary": f"Tag utilisé dans {len(note_ids)} fiche(s) de l'encyclopédie.",
                "headings": [],
                "tags": [],
                "projets": [],
            }
        )
        for nid in note_ids:
            edges.append({"source": nid, "target": tag_id, "kind": "tag"})

    proj_notes = defaultdict(list)
    proj_chapters = defaultdict(Counter)
    for n in raw_notes:
        for p in n["projets"]:
            proj_notes[p].append(n["id"])
            proj_chapters[p][n["chapter"]] += 1

    for proj_name, note_ids in sorted(proj_notes.items()):
        dom_chapter = proj_chapters[proj_name].most_common(1)[0][0]
        proj_id = f"project:{proj_name}"
        nodes.append(
            {
                "id": proj_id,
                "label": proj_name,
                "title": f"Projet BTS : {proj_name}",
                "type": "project",
                "chapter": dom_chapter,
                "color": "#fde68a",
                "langage": "",
                "categorie": "Projet BTS",
                "niveau": "BTS SIO",
                "relPath": "",
                "summary": f"Projet BTS SIO référencé dans {len(note_ids)} fiche(s).",
                "headings": [],
                "tags": [],
                "projets": [],
            }
        )
        for nid in note_ids:
            edges.append({"source": nid, "target": proj_id, "kind": "project"})

    chapters = []
    chap_counts = Counter(n["chapter"] for n in raw_notes)
    for chap in sorted(chap_counts.keys()):
        chapters.append(
            {
                "id": chap,
                "label": re.sub(r"^\d+\s*-\s*", "", chap),
                "color": get_chapter_color(chap),
                "count": chap_counts[chap],
            }
        )

    return {
        "vaultName": "Encyclopedie-Developpement",
        "stats": {
            "notes": len(raw_notes),
            "tags": len(tag_notes),
            "projects": len(proj_notes),
            "edges": len(edges),
            "chapters": len(chapters),
        },
        "chapters": chapters,
        "nodes": nodes,
        "edges": edges,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Encyclopédie du Développement — Graphe 3D</title>
<style>
  :root {
    --bg: #050508;
    --panel: rgba(14, 14, 20, 0.80);
    --panel-strong: rgba(16, 16, 24, 0.94);
    --border: rgba(255, 255, 255, 0.11);
    --border-hover: rgba(167, 139, 250, 0.55);
    --text: #f2f2f7;
    --muted: #9898ad;
    --accent: #a78bfa;
    --accent2: #c4b5fd;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%; height: 100%;
    overflow: hidden;
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
    user-select: none;
  }

  #graph-canvas {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
    cursor: grab;
  }
  #graph-canvas.dragging { cursor: grabbing; }
  #graph-canvas.pointer { cursor: pointer; }

  /* Top-left HUD */
  .hud-top-left {
    position: fixed;
    top: 16px;
    left: 16px;
    z-index: 20;
    display: flex;
    flex-direction: column;
    gap: 10px;
    max-width: 345px;
    pointer-events: none;
  }
  .hud-top-left > * { pointer-events: auto; }

  .brand-card {
    background: var(--panel);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 12px 15px;
    box-shadow: 0 12px 36px rgba(8, 8, 28, 0.45);
  }
  .brand-title {
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.2px;
  }
  .brand-dot {
    width: 10px; height: 10px; border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #ffffff 0%, #c4b5fd 45%, #7c3aed 100%);
    box-shadow: 0 0 8px rgba(167, 139, 250, 0.65);
    flex-shrink: 0;
  }
  .tag-3d {
    font-size: 10px;
    font-weight: 700;
    padding: 2px 6px;
    border-radius: 6px;
    background: rgba(167, 139, 250, 0.2);
    border: 1px solid rgba(167, 139, 250, 0.4);
    color: var(--accent2);
    margin-left: auto;
  }
  .brand-stats {
    margin-top: 5px;
    font-size: 11.5px;
    color: var(--muted);
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .brand-stats b { color: #e8ebff; font-weight: 600; }

  /* Search box */
  .search-wrap { position: relative; }
  .search-input {
    width: 100%;
    background: var(--panel);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px 48px 10px 14px;
    color: var(--text);
    font-size: 13px;
    outline: none;
    transition: border-color 0.2s, box-shadow 0.2s;
    box-shadow: 0 8px 24px rgba(8, 8, 28, 0.38);
  }
  .search-input:focus {
    border-color: var(--border-hover);
    box-shadow: 0 0 0 3px rgba(167, 139, 250, 0.18), 0 8px 28px rgba(8, 8, 28, 0.5);
  }
  .search-input::placeholder { color: #8b92b8; }
  .search-kbd {
    position: absolute;
    right: 10px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 10px;
    color: var(--muted);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 2px 5px;
    pointer-events: none;
  }
  .search-results {
    position: absolute;
    top: calc(100% + 6px);
    left: 0; right: 0;
    background: var(--panel-strong);
    backdrop-filter: blur(18px);
    border: 1px solid var(--border);
    border-radius: 12px;
    max-height: 300px;
    overflow-y: auto;
    display: none;
    box-shadow: 0 18px 44px rgba(8, 8, 28, 0.65);
    z-index: 40;
  }
  .search-results.open { display: block; }
  .search-item {
    display: flex;
    align-items: center;
    gap: 9px;
    padding: 8px 12px;
    cursor: pointer;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    font-size: 12.5px;
  }
  .search-item:hover { background: rgba(167, 139, 250, 0.18); }
  .search-item-dot {
    width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0;
  }
  .search-item-meta {
    margin-left: auto;
    font-size: 10.5px;
    color: var(--muted);
    white-space: nowrap;
  }

  /* Mode pills */
  .mode-bar {
    display: flex;
    gap: 5px;
    background: var(--panel);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 4px;
    box-shadow: 0 8px 24px rgba(8, 8, 28, 0.38);
  }
  .mode-btn {
    flex: 1;
    background: transparent;
    border: none;
    color: var(--muted);
    font-size: 11.5px;
    font-weight: 600;
    padding: 6px 8px;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.18s;
    white-space: nowrap;
  }
  .mode-btn:hover { color: var(--text); }
  .mode-btn.active {
    background: linear-gradient(135deg, rgba(124, 58, 237, 0.42), rgba(99, 102, 241, 0.34));
    color: #fff;
    box-shadow: inset 0 0 0 1px rgba(196, 181, 253, 0.45);
  }

  .hint-bar {
    font-size: 11px;
    color: rgba(186, 192, 228, 0.72);
    padding-left: 4px;
  }

  /* Collapsible Legend (bottom-left) */
  .legend-wrap {
    position: fixed;
    bottom: 16px;
    left: 16px;
    z-index: 20;
    max-width: 345px;
  }
  .legend-toggle {
    background: var(--panel);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    color: var(--text);
    font-size: 12px;
    font-weight: 600;
    padding: 8px 13px;
    border-radius: 10px;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    box-shadow: 0 8px 24px rgba(8, 8, 28, 0.42);
  }
  .legend-toggle:hover { border-color: var(--border-hover); }
  .legend-panel {
    margin-bottom: 8px;
    background: var(--panel-strong);
    backdrop-filter: blur(16px);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 12px;
    max-height: 46vh;
    overflow-y: auto;
    display: none;
    box-shadow: 0 16px 44px rgba(8, 8, 28, 0.62);
  }
  .legend-panel.open { display: block; }
  .legend-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    color: var(--muted);
  }
  .legend-reset {
    background: none;
    border: none;
    color: var(--accent2);
    font-size: 11px;
    cursor: pointer;
    font-weight: 600;
  }
  .legend-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 3px;
  }
  .legend-chip {
    display: flex;
    align-items: center;
    gap: 7px;
    padding: 5px 8px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 11.5px;
    color: #dde0f5;
    border: 1px solid transparent;
    transition: all 0.15s;
  }
  .legend-chip:hover { background: rgba(255, 255, 255, 0.07); }
  .legend-chip.active {
    background: rgba(167, 139, 250, 0.18);
    border-color: rgba(196, 181, 253, 0.42);
    color: #fff;
  }
  .legend-chip.dim { opacity: 0.35; }
  .legend-dot { width: 9px; height: 9px; border-radius: 50%; flex-shrink: 0; }
  .legend-count { margin-left: auto; font-size: 10px; color: var(--muted); }

  /* Bottom-right quick controls */
  .controls-bar {
    position: fixed;
    bottom: 16px;
    right: 16px;
    z-index: 20;
    display: flex;
    gap: 6px;
    align-items: center;
  }
  .ctrl-btn {
    background: var(--panel);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    color: var(--text);
    height: 36px;
    min-width: 36px;
    padding: 0 11px;
    border-radius: 10px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    transition: all 0.16s;
    box-shadow: 0 8px 24px rgba(8, 8, 28, 0.42);
  }
  .ctrl-btn:hover {
    border-color: var(--border-hover);
    background: rgba(34, 34, 74, 0.9);
  }
  .ctrl-btn.active {
    border-color: var(--accent);
    color: var(--accent2);
    background: rgba(124, 58, 237, 0.25);
  }

  /* Settings popover */
  .settings-panel {
    position: fixed;
    bottom: 62px;
    right: 16px;
    z-index: 25;
    width: 270px;
    background: var(--panel-strong);
    backdrop-filter: blur(18px);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 14px;
    display: none;
    box-shadow: 0 18px 48px rgba(8, 8, 28, 0.68);
  }
  .settings-panel.open { display: block; }
  .settings-title {
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    color: var(--muted);
    margin-bottom: 10px;
  }
  .setting-row { margin-bottom: 11px; }
  .setting-row label {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: #dde0f5;
    margin-bottom: 4px;
  }
  .setting-row input[type="range"] {
    width: 100%;
    accent-color: var(--accent);
    cursor: pointer;
  }
  .setting-check {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 12px;
    color: #dde0f5;
    padding: 4px 0;
    cursor: pointer;
  }
  .setting-check input { accent-color: var(--accent); cursor: pointer; }

  /* Right Inspector Drawer */
  .inspector {
    position: fixed;
    top: 16px;
    right: 16px;
    bottom: 64px;
    width: 360px;
    max-width: calc(100vw - 32px);
    z-index: 30;
    background: var(--panel-strong);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: 16px;
    box-shadow: 0 24px 60px rgba(8, 8, 28, 0.7);
    display: flex;
    flex-direction: column;
    transform: translateX(calc(100% + 24px));
    transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1);
    overflow: hidden;
  }
  .inspector.open { transform: translateX(0); }
  .inspector-head {
    padding: 16px 16px 12px;
    border-bottom: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .inspector-top-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.14);
  }
  .close-btn {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid var(--border);
    color: var(--muted);
    width: 28px; height: 28px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 15px;
    line-height: 1;
  }
  .close-btn:hover { color: #fff; border-color: var(--border-hover); }
  .inspector-title {
    font-size: 16px;
    font-weight: 700;
    line-height: 1.3;
    user-select: text;
  }
  .inspector-actions { display: flex; gap: 8px; margin-top: 2px; }
  .btn-primary {
    flex: 1;
    background: linear-gradient(135deg, #7c3aed, #6366f1);
    color: #ffffff;
    border: none;
    border-radius: 9px;
    padding: 8px 12px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    text-decoration: none;
    text-align: center;
    transition: filter 0.15s;
  }
  .btn-primary:hover { filter: brightness(1.12); }
  .btn-secondary {
    background: rgba(255, 255, 255, 0.08);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 8px 11px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }
  .btn-secondary:hover { border-color: var(--border-hover); }

  .inspector-body {
    padding: 14px 16px;
    overflow-y: auto;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 14px;
    user-select: text;
  }
  .sec-label {
    font-size: 10.5px;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: var(--muted);
    margin-bottom: 6px;
    font-weight: 700;
  }
  .summary-box {
    font-size: 12.5px;
    line-height: 1.55;
    color: #dde1f7;
    background: rgba(255, 255, 255, 0.05);
    border-left: 2px solid var(--accent);
    padding: 9px 11px;
    border-radius: 0 8px 8px 0;
  }
  .pill-list { display: flex; flex-wrap: wrap; gap: 5px; }
  .pill {
    font-size: 11px;
    padding: 4px 8px;
    border-radius: 7px;
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #e4e8fb;
    cursor: pointer;
    transition: all 0.14s;
  }
  .pill:hover {
    background: rgba(167, 139, 250, 0.24);
    border-color: rgba(196, 181, 253, 0.5);
  }
  .heading-list {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 4px;
    font-size: 12px;
    color: #cfd4ef;
  }
  .heading-list li::before {
    content: "› ";
    color: var(--accent2);
    font-weight: 700;
  }
  .neighbor-list { display: flex; flex-direction: column; gap: 4px; }
  .neighbor-item {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 9px;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.05);
    cursor: pointer;
    font-size: 12px;
    color: #e6e9fc;
    transition: background 0.14s;
  }
  .neighbor-item:hover { background: rgba(167, 139, 250, 0.2); }

  .toast {
    position: fixed;
    top: 16px;
    left: 50%;
    transform: translateX(-50%) translateY(-60px);
    background: var(--panel-strong);
    border: 1px solid var(--border-hover);
    color: #fff;
    padding: 8px 14px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 600;
    z-index: 50;
    transition: transform 0.25s ease;
    pointer-events: none;
  }
  .toast.show { transform: translateX(-50%) translateY(0); }

  ::-webkit-scrollbar { width: 6px; height: 6px; }
  ::-webkit-scrollbar-track { background: transparent; }
  ::-webkit-scrollbar-thumb { background: rgba(196, 181, 253, 0.22); border-radius: 3px; }
</style>
</head>
<body>

<canvas id="graph-canvas"></canvas>

<!-- Top-Left HUD -->
<div class="hud-top-left">
  <div class="brand-card">
    <div class="brand-title">
      <span class="brand-dot"></span>
      <span>Encyclopédie du Développement</span>
      <span class="tag-3d">3D</span>
    </div>
    <div class="brand-stats" id="stats-bar"></div>
  </div>

  <div class="search-wrap">
    <input id="search-input" class="search-input" type="text" placeholder="Rechercher une fiche, #tag ou projet..." autocomplete="off" />
    <span class="search-kbd">Ctrl+K</span>
    <div id="search-results" class="search-results"></div>
  </div>

  <div class="mode-bar">
    <button class="mode-btn active" data-mode="nebula" title="Notes + Tags + Projets BTS">Nébuleuse</button>
    <button class="mode-btn" data-mode="projects" title="Fiches + Projets BTS">Fiches & Projets</button>
    <button class="mode-btn" data-mode="notes" title="Uniquement les 214 fiches">Fiches seules</button>
  </div>

  <div class="hint-bar">Glisser : orbiter 3D · Clic droit / Shift : déplacer · Molette : zoom</div>
</div>

<!-- Bottom-Left Chapter Legend -->
<div class="legend-wrap">
  <div id="legend-panel" class="legend-panel">
    <div class="legend-header">
      <span>Chapitres (cliquer pour filtrer)</span>
      <button id="legend-reset" class="legend-reset">Tout afficher</button>
    </div>
    <div id="legend-grid" class="legend-grid"></div>
  </div>
  <button id="legend-toggle" class="legend-toggle">
    <span>✦ Chapitres</span>
    <span id="legend-badge" style="color:var(--accent2);font-size:11px;"></span>
  </button>
</div>

<!-- Bottom-Right Controls -->
<div class="controls-bar">
  <button id="btn-replay" class="ctrl-btn" title="Rejouer l'animation de croissance">✦ Croissance</button>
  <button id="btn-fit" class="ctrl-btn" title="Centrer la vue (F)">⌖ Centrer</button>
  <button id="btn-rotate" class="ctrl-btn active" title="Rotation 3D automatique">↻</button>
  <button id="btn-zoom-in" class="ctrl-btn" title="Zoom +">+</button>
  <button id="btn-zoom-out" class="ctrl-btn" title="Zoom -">−</button>
  <button id="btn-pause" class="ctrl-btn" title="Pause / reprendre la physique">⏸</button>
  <button id="btn-screenshot" class="ctrl-btn" title="Exporter en image PNG">📷</button>
  <button id="btn-settings" class="ctrl-btn" title="Réglages visuels & physique">⚙</button>
</div>

<!-- Settings Popover -->
<div id="settings-panel" class="settings-panel">
  <div class="settings-title">Rendu 3D & Physique</div>
  <div class="setting-row">
    <label><span>Halo lumineux</span><span id="val-glow">0.05</span></label>
    <input id="rng-glow" type="range" min="0.0" max="1.0" step="0.05" value="0.05" />
  </div>
  <div class="setting-row">
    <label><span>Opacité des liens</span><span id="val-edge">0.26</span></label>
    <input id="rng-edge" type="range" min="0.05" max="0.65" step="0.02" value="0.26" />
  </div>
  <div class="setting-row">
    <label><span>Répulsion 3D</span><span id="val-repel">1.0</span></label>
    <input id="rng-repel" type="range" min="0.4" max="2.2" step="0.1" value="1.0" />
  </div>
  <label class="setting-check">
    <span>Liens de barre de nav</span>
    <input id="chk-nav" type="checkbox" />
  </label>
  <label class="setting-check">
    <span>Toujours afficher les index</span>
    <input id="chk-labels" type="checkbox" />
  </label>
</div>

<!-- Right Inspector Drawer -->
<aside id="inspector" class="inspector">
  <div class="inspector-head">
    <div class="inspector-top-row">
      <span id="insp-badge" class="badge"></span>
      <button id="insp-close" class="close-btn" title="Fermer (Échap)">×</button>
    </div>
    <div id="insp-title" class="inspector-title"></div>
    <div id="insp-actions" class="inspector-actions"></div>
  </div>
  <div id="insp-body" class="inspector-body"></div>
</aside>

<div id="toast" class="toast"></div>

<script>
const GRAPH_DATA = __GRAPH_DATA_JSON__;

(() => {
  const canvas = document.getElementById("graph-canvas");
  const ctx = canvas.getContext("2d", { alpha: false });

  // ---------- Config State ----------
  const config = {
    mode: "nebula",       // "nebula" | "projects" | "notes"
    glow: 0.05,           // Ultra-crisp Obsidian look from video
    edgeAlpha: 0.26,
    repelScale: 1.0,
    showNavLinks: false,
    showKeyLabels: false,
    autoRotate: true,
    paused: false,
    activeChapter: null,
  };

  // ---------- 3D Orbit Camera (tilted galactic view) ----------
  const cam = {
    yaw: 0.45,
    pitch: 0.52,
    dist: 1020,
    tx: 0, ty: 0, tz: 0,
    // Target values for smooth interpolation
    tyaw: 0.45,
    tpitch: 0.52,
    tdist: 1020,
    ttx: 0, tty: 0, ttz: 0,
    fov: 760,
  };

  let W = window.innerWidth;
  let H = window.innerHeight;
  let DPR = Math.min(window.devicePixelRatio || 1, 1.5);

  function resize() {
    W = window.innerWidth;
    H = window.innerHeight;
    DPR = Math.min(window.devicePixelRatio || 1, 1.5);
    canvas.width = Math.floor(W * DPR);
    canvas.height = Math.floor(H * DPR);
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";
  }
  window.addEventListener("resize", resize);
  resize();

  // ---------- Pre-rendered Compact 32x32 3D Sphere Sprites (high FPS) ----------
  const sphereCache = new Map();
  const haloCache = new Map();

  function hexToRgb(hex) {
    const h = hex.replace("#", "");
    const n = parseInt(h.length === 3 ? h.split("").map(c => c + c).join("") : h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }

  function getSphereSprite(color) {
    if (sphereCache.has(color)) return sphereCache.get(color);
    const size = 32;
    const c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    const g = c.getContext("2d");
    const [r, gr, b] = hexToRgb(color);
    const cx = size / 2, cy = size / 2, rad = size * 0.45;

    const grad = g.createRadialGradient(
      cx - rad * 0.3, cy - rad * 0.3, rad * 0.05,
      cx, cy, rad
    );
    grad.addColorStop(0.0, `rgba(${Math.min(255, r + 115)}, ${Math.min(255, gr + 115)}, ${Math.min(255, b + 115)}, 1)`);
    grad.addColorStop(0.4, `rgba(${Math.min(255, r + 25)}, ${Math.min(255, gr + 25)}, ${Math.min(255, b + 25)}, 1)`);
    grad.addColorStop(0.82, `rgba(${r}, ${gr}, ${b}, 1)`);
    grad.addColorStop(1.0, `rgba(${Math.floor(r * 0.45)}, ${Math.floor(gr * 0.45)}, ${Math.floor(b * 0.5)}, 0.96)`);

    g.fillStyle = grad;
    g.beginPath();
    g.arc(cx, cy, rad, 0, Math.PI * 2);
    g.fill();
    sphereCache.set(color, c);
    return c;
  }

  function getHaloSprite(color) {
    if (haloCache.has(color)) return haloCache.get(color);
    const size = 32;
    const c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    const g = c.getContext("2d");
    const [r, gr, b] = hexToRgb(color);
    const rad = size / 2;
    const grad = g.createRadialGradient(rad, rad, rad * 0.15, rad, rad, rad);
    grad.addColorStop(0.0, `rgba(${r}, ${gr}, ${b}, 0.5)`);
    grad.addColorStop(0.5, `rgba(${r}, ${gr}, ${b}, 0.14)`);
    grad.addColorStop(1.0, `rgba(${r}, ${gr}, ${b}, 0.0)`);
    g.fillStyle = grad;
    g.fillRect(0, 0, size, size);
    haloCache.set(color, c);
    return c;
  }

  // ---------- Animated Cosmic Backdrop (Pre-rendered Nebula Clouds + 3D Twinkling Stars) ----------
  function createNebulaSprite(c1, c2, size = 512) {
    const c = document.createElement("canvas");
    c.width = size; c.height = size;
    const g = c.getContext("2d");
    const rad = size * 0.5;
    const grad = g.createRadialGradient(rad, rad, rad * 0.04, rad, rad, rad);
    grad.addColorStop(0.0, c1);
    grad.addColorStop(0.45, c2);
    grad.addColorStop(1.0, "rgba(0, 0, 0, 0)");
    g.fillStyle = grad;
    g.fillRect(0, 0, size, size);
    return c;
  }

  const nebulaClouds = [
    { sprite: createNebulaSprite("rgba(88, 60, 185, 0.16)", "rgba(48, 35, 120, 0.06)"), bx: 0.28, by: 0.36, rx: 0.14, ry: 0.08, sp: 0.00018, ph: 0.0, sc: 1.15 },
    { sprite: createNebulaSprite("rgba(45, 95, 195, 0.14)", "rgba(25, 50, 125, 0.05)"), bx: 0.72, by: 0.62, rx: 0.13, ry: 0.09, sp: 0.00014, ph: 2.1, sc: 1.25 },
    { sprite: createNebulaSprite("rgba(155, 65, 175, 0.11)", "rgba(75, 30, 115, 0.04)"), bx: 0.52, by: 0.48, rx: 0.10, ry: 0.10, sp: 0.00022, ph: 4.3, sc: 1.35 },
  ];

  // 320 multi-tinted 3D parallax stars with twinkling phases
  const STAR_COLORS = ["#ffffff", "#dce8ff", "#e6dcff", "#fff2d6", "#b8d8ff"];
  const bgStars = Array.from({ length: 320 }, (_, idx) => {
    const theta = Math.random() * Math.PI * 2;
    const phi = Math.acos(2 * Math.random() - 1);
    const r = 820 + Math.random() * 1400;
    return {
      x: r * Math.sin(phi) * Math.cos(theta),
      y: r * Math.sin(phi) * Math.sin(theta),
      z: r * Math.cos(phi),
      size: Math.random() < 0.14 ? 1.5 + Math.random() * 1.1 : 0.6 + Math.random() * 0.9,
      baseAlpha: 0.18 + Math.random() * 0.55,
      twinkleSpeed: 0.0012 + Math.random() * 0.0026,
      phase: Math.random() * Math.PI * 2,
      color: STAR_COLORS[idx % STAR_COLORS.length],
    };
  });

  // Occasional subtle shooting star across the cosmic background
  let shootingStar = null;
  let nextShootTime = performance.now() + 3500;

  // ---------- Milky Way Spiral Arms + 3D Spatial Wave Anchors ----------
  const chapterSpiral = new Map();
  function computeGalacticSpiral() {
    chapterSpiral.clear();
    const chaps = GRAPH_DATA.chapters;
    const nonRoot = chaps.filter(c => c.id !== "00 - Sommaire");
    const arms = 3; // 3 sweeping Milky Way spiral arms
    chapterSpiral.set("00 - Sommaire", { x: 0, y: 0, z: 0, arm: 0, r: 0 });

    nonRoot.forEach((ch, i) => {
      const arm = i % arms;
      const stepOnArm = Math.floor(i / arms);
      const t = (stepOnArm + 1) / Math.ceil(nonRoot.length / arms); // 0.14 -> 1.0
      const radius = 115 + t * 340;
      const armOffset = (arm * Math.PI * 2) / arms;
      const spiralTwist = t * 2.55; // Graceful logarithmic-like spiral sweep
      const angle = armOffset + spiralTwist;
      // Spatial wave undulation along the galactic disk (warped Milky Way wave!)
      const waveY = Math.sin(angle * 1.8 + radius * 0.009) * 68;
      chapterSpiral.set(ch.id, {
        x: Math.cos(angle) * radius,
        y: waveY,
        z: Math.sin(angle) * radius,
        arm,
        r: radius,
      });
    });
  }
  computeGalacticSpiral();

  // ---------- Active Graph & Organic 3D Growth State ----------
  let activeNodes = [];
  let activeEdges = [];
  let nodeById = new Map();
  let adjMap = new Map();
  let growthOrder = [];
  let revealedCount = 0;
  let isGrowing = false;
  let growthFitted = false;

  const savedPos = new Map();

  function computeGrowthOrder() {
    // BFS from Accueil so the graph blossoms organically: Accueil -> Indexes -> Fiches -> Tags & Projets
    const visited = new Set();
    const order = [];
    const queue = [];
    const root = nodeById.get("note:00 - Accueil") || activeNodes[0];
    if (root) {
      visited.add(root.id);
      queue.push(root);
    }

    while (queue.length) {
      const cur = queue.shift();
      order.push(cur);
      const nbs = Array.from(adjMap.get(cur.id) || [])
        .map(id => nodeById.get(id))
        .filter(nb => nb && !visited.has(nb.id));
      // Reveal indexes first, then notes, then projects, then tags
      const rank = t => (t === "index" ? 0 : t === "note" ? 1 : t === "project" ? 2 : 3);
      nbs.sort((a, b) => rank(a.type) - rank(b.type) || b.degree - a.degree);
      for (const nb of nbs) {
        visited.add(nb.id);
        nb._parent = cur;
        queue.push(nb);
      }
    }

    // Any disconnected nodes at the end
    for (const n of activeNodes) {
      if (!visited.has(n.id)) {
        visited.add(n.id);
        order.push(n);
      }
    }
    return order;
  }

  function startGrowthAnimation() {
    growthOrder = computeGrowthOrder();
    for (let i = 0; i < growthOrder.length; i++) {
      const n = growthOrder[i];
      n.born = false;
      n.vx = 0; n.vy = 0; n.vz = 0;
      if (i === 0) {
        n.x = 0; n.y = 0; n.z = 0;
        n.born = true;
      }
    }
    revealedCount = Math.min(1, growthOrder.length);
    isGrowing = growthOrder.length > 1;
    growthFitted = false;
    simAlpha = 1.0;
    cam.ttx = 0; cam.tty = 0; cam.ttz = 0;
    cam.tdist = 520;
    cam.tx = 0; cam.ty = 0; cam.tz = 0;
    cam.dist = 520;
  }

  function advanceGrowth() {
    if (!isGrowing) return;
    // Smooth progressive blossoming (~4 seconds total for full 848-node graph)
    const batch = Math.max(2, Math.ceil(growthOrder.length / 210));
    const nextLimit = Math.min(growthOrder.length, revealedCount + batch);
    for (let i = revealedCount; i < nextLimit; i++) {
      const n = growthOrder[i];
      const p = n._parent && n._parent.born ? n._parent : { x: 0, y: 0, z: 0 };
      const sp = chapterSpiral.get(n.chapter) || { x: 0, y: 0, z: 0 };
      // Spawn near parent, biased subtly toward the node's galactic spiral arm
      const theta = Math.random() * Math.PI * 2;
      const r = 16 + Math.random() * 26;
      n.x = p.x * 0.78 + sp.x * 0.22 + Math.cos(theta) * r;
      n.z = p.z * 0.78 + sp.z * 0.22 + Math.sin(theta) * r;
      n.y = p.y * 0.78 + sp.y * 0.22 + (Math.random() - 0.5) * 20;
      n.vx = (n.x - p.x) * 0.14;
      n.vy = (n.y - p.y) * 0.14;
      n.vz = (n.z - p.z) * 0.14;
      n.born = true;
    }
    revealedCount = nextLimit;
    simAlpha = Math.max(simAlpha, 0.72);

    // Gently pull camera back as the constellation expands
    const progress = revealedCount / Math.max(1, growthOrder.length);
    const targetDist = 460 + progress * 680;
    if (!dragMode && !selectedNode && cam.tdist < targetDist) {
      cam.tdist = targetDist;
    }

    if (revealedCount >= growthOrder.length) {
      isGrowing = false;
      if (!growthFitted && !selectedNode) {
        growthFitted = true;
        setTimeout(() => { if (!selectedNode && !dragMode) fitToScreen(true); }, 650);
      }
    }
  }

  function rebuildActiveGraph(animateGrowth = true) {
    for (const n of activeNodes) {
      if (n.born) savedPos.set(n.id, { x: n.x, y: n.y, z: n.z });
    }

    const allowType = (t) => {
      if (t === "note" || t === "index") return true;
      if (config.mode === "nebula") return true;
      if (config.mode === "projects") return t === "project";
      return false;
    };

    activeNodes = [];
    nodeById = new Map();
    adjMap = new Map();
    cachedFocusId = null;
    cachedFirstDegreeIds = null;

    for (const raw of GRAPH_DATA.nodes) {
      if (!allowType(raw.type)) continue;
      const prev = savedPos.get(raw.id);
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.acos(2 * Math.random() - 1);
      const dist = 40 + Math.random() * 140;

      const node = {
        ...raw,
        x: prev ? prev.x : dist * Math.sin(phi) * Math.cos(theta),
        y: prev ? prev.y : dist * Math.sin(phi) * Math.sin(theta),
        z: prev ? prev.z : dist * Math.cos(phi),
        vx: 0, vy: 0, vz: 0,
        degree: 0,
        radius: 3,
        rgb: hexToRgb(raw.color),
        born: !animateGrowth,
        _parent: null,
        sx: 0, sy: 0, sz: 0, scale: 1, visible: true,
      };
      activeNodes.push(node);
      nodeById.set(node.id, node);
      adjMap.set(node.id, new Set());
    }

    activeEdges = [];
    for (const e of GRAPH_DATA.edges) {
      if (e.kind === "nav" && !config.showNavLinks) continue;
      const s = nodeById.get(e.source);
      const t = nodeById.get(e.target);
      if (!s || !t) continue;
      s.degree++;
      t.degree++;
      adjMap.get(s.id).add(t.id);
      adjMap.get(t.id).add(s.id);
      activeEdges.push({ source: s, target: t, kind: e.kind });
    }

    // Finer, crisper node sizes matching the delicate neural-constellation look
    for (const n of activeNodes) {
      if (n.type === "index") {
        n.radius = 4.2 + Math.min(4.6, Math.sqrt(n.degree) * 0.72);
      } else if (n.type === "note") {
        n.radius = 2.4 + Math.min(3.2, Math.sqrt(n.degree) * 0.48);
      } else if (n.type === "project") {
        n.radius = 3.0 + Math.min(2.8, Math.sqrt(n.degree) * 0.5);
      } else {
        n.radius = 1.6 + Math.min(2.0, Math.sqrt(n.degree) * 0.36);
      }
    }

    updateStatsBar();

    if (animateGrowth) {
      startGrowthAnimation();
    } else {
      for (const n of activeNodes) n.born = true;
      isGrowing = false;
      simAlpha = Math.max(simAlpha, 0.45);
    }
  }

  function updateStatsBar() {
    const notesCount = activeNodes.filter(n => n.type === "note" || n.type === "index").length;
    const tagsCount = activeNodes.filter(n => n.type === "tag").length;
    const projCount = activeNodes.filter(n => n.type === "project").length;
    const parts = [`<span><b>${notesCount}</b> fiches</span>`];
    if (tagsCount) parts.push(`<span><b>${tagsCount}</b> tags</span>`);
    if (projCount) parts.push(`<span><b>${projCount}</b> projets</span>`);
    parts.push(`<span><b>${activeEdges.length}</b> liens</span>`);
    document.getElementById("stats-bar").innerHTML = parts.join(" · ");
  }

  // ---------- 3D Barnes-Hut Octree for fast O(N log N) 3D repulsion ----------
  class OctNode {
    constructor(x, y, z, size) {
      this.x = x; this.y = y; this.z = z;
      this.size = size;
      this.mass = 0;
      this.cx = 0; this.cy = 0; this.cz = 0;
      this.body = null;
      this.children = null;
    }
    insert(b, depth = 0) {
      if (this.mass === 0) {
        this.body = b;
        this.mass = 1;
        this.cx = b.x; this.cy = b.y; this.cz = b.z;
        return;
      }
      if (depth > 10) {
        const m = this.mass + 1;
        this.cx = (this.cx * this.mass + b.x) / m;
        this.cy = (this.cy * this.mass + b.y) / m;
        this.cz = (this.cz * this.mass + b.z) / m;
        this.mass = m;
        return;
      }
      if (!this.children) {
        const hs = this.size * 0.5;
        this.children = new Array(8);
        for (let i = 0; i < 8; i++) {
          this.children[i] = new OctNode(
            this.x + (i & 1 ? hs : 0),
            this.y + (i & 2 ? hs : 0),
            this.z + (i & 4 ? hs : 0),
            hs
          );
        }
        const old = this.body;
        this.body = null;
        this._insertChild(old, depth + 1);
      }
      this._insertChild(b, depth + 1);
      const m = this.mass + 1;
      this.cx = (this.cx * this.mass + b.x) / m;
      this.cy = (this.cy * this.mass + b.y) / m;
      this.cz = (this.cz * this.mass + b.z) / m;
      this.mass = m;
    }
    _insertChild(b, depth) {
      const hs = this.size * 0.5;
      const idx =
        (b.x >= this.x + hs ? 1 : 0) +
        (b.y >= this.y + hs ? 2 : 0) +
        (b.z >= this.z + hs ? 4 : 0);
      this.children[idx].insert(b, depth);
    }
    applyForce(b, strength, theta) {
      if (this.mass === 0 || this.body === b) return;
      const dx = this.cx - b.x;
      const dy = this.cy - b.y;
      const dz = this.cz - b.z;
      const distSq = dx * dx + dy * dy + dz * dz + 45;
      if (!this.children || (this.size * this.size) / distSq < theta * theta) {
        const invDist = 1 / Math.sqrt(distSq);
        const f = (strength * this.mass) / distSq;
        b.vx -= dx * invDist * f;
        b.vy -= dy * invDist * f;
        b.vz -= dz * invDist * f;
      } else {
        for (let i = 0; i < 8; i++) {
          this.children[i].applyForce(b, strength, theta);
        }
      }
    }
  }

  let simAlpha = 1.0;

  function stepPhysics(isWarmup = false) {
    const bornNodes = [];
    for (let i = 0; i < activeNodes.length; i++) {
      if (activeNodes[i].born) bornNodes.push(activeNodes[i]);
    }
    const N = bornNodes.length;
    if (N <= 1) return;

    let minX = Infinity, minY = Infinity, minZ = Infinity;
    let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;
    for (let i = 0; i < N; i++) {
      const n = bornNodes[i];
      if (n.x < minX) minX = n.x; if (n.x > maxX) maxX = n.x;
      if (n.y < minY) minY = n.y; if (n.y > maxY) maxY = n.y;
      if (n.z < minZ) minZ = n.z; if (n.z > maxZ) maxZ = n.z;
    }
    const size = Math.max(maxX - minX, maxY - minY, maxZ - minZ, 120) + 40;
    const oct = new OctNode(minX - 20, minY - 20, minZ - 20, size);
    for (let i = 0; i < N; i++) oct.insert(bornNodes[i]);

    // Galactic Milky Way spiral + 3D spatial wave physics
    const repelBase = (N > 450 ? 1950 : 2400) * config.repelScale;
    const alpha = isWarmup ? Math.max(0.38, simAlpha) : simAlpha;

    for (let i = 0; i < N; i++) {
      const n = bornNodes[i];
      const rFactor = n.type === "index" ? 1.65 : n.type === "tag" ? 0.65 : 1.0;
      oct.applyForce(n, repelBase * rFactor * alpha, 0.95);

      // Gentle pull toward the chapter's Milky Way spiral arm
      const sp = chapterSpiral.get(n.chapter);
      if (sp) {
        const armPull = (n.type === "index" ? 0.026 : n.type === "note" ? 0.011 : 0.005) * alpha;
        n.vx += (sp.x - n.x) * armPull;
        n.vz += (sp.z - n.z) * armPull;
      }

      // 3D Spatial Wave (warped Milky Way galactic plane!)
      const rXZ = Math.sqrt(n.x * n.x + n.z * n.z);
      const ang = Math.atan2(n.z, n.x);
      const waveY = Math.sin(ang * 1.8 + rXZ * 0.009) * (24 + Math.min(58, rXZ * 0.14));
      const diskPull = (n.type === "index" ? 0.045 : 0.028) * alpha;
      n.vy += (waveY - n.y) * diskPull;

      // Subtle galactic core gravity
      n.vx -= n.x * 0.0012 * alpha;
      n.vz -= n.z * 0.0012 * alpha;
    }

    for (let i = 0; i < activeEdges.length; i++) {
      const e = activeEdges[i];
      const s = e.source, t = e.target;
      if (!s.born || !t.born) continue;
      const dx = t.x - s.x;
      const dy = t.y - s.y;
      const dz = t.z - s.z;
      const dist = Math.sqrt(dx * dx + dy * dy + dz * dz) || 0.01;

      let targetDist = 115;
      let k = 0.032;
      if (e.kind === "tag") {
        // Tight delicate petal fans around notes
        targetDist = 28;
        k = 0.055;
      } else if (e.kind === "project") {
        targetDist = 64;
        k = 0.032;
      } else if (e.kind === "nav") {
        targetDist = 150;
        k = 0.008;
      } else if (s.chapter === t.chapter) {
        // Cohesive chapter sub-constellations
        targetDist = s.type === "index" || t.type === "index" ? 54 : 40;
        k = 0.072;
      } else if (s.id === "note:00 - Accueil" || t.id === "note:00 - Accueil") {
        // Accueil -> Chapter Indexes backbone
        targetDist = 130;
        k = 0.038;
      } else {
        // Cross-chapter bridges (long sweeping filaments)
        targetDist = 135;
        k = 0.024;
      }

      const force = (dist - targetDist) * k * alpha;
      const fx = (dx / dist) * force;
      const fy = (dy / dist) * force;
      const fz = (dz / dist) * force;
      s.vx += fx; s.vy += fy; s.vz += fz;
      t.vx -= fx; t.vy -= fy; t.vz -= fz;
    }

    const damping = isWarmup ? 0.80 : 0.83;
    for (let i = 0; i < N; i++) {
      const n = bornNodes[i];
      if (n === draggedNode) {
        n.vx = 0; n.vy = 0; n.vz = 0;
        continue;
      }
      n.vx *= damping; n.vy *= damping; n.vz *= damping;
      const speed = Math.sqrt(n.vx * n.vx + n.vy * n.vy + n.vz * n.vz);
      if (speed > 26) {
        const sc = 26 / speed;
        n.vx *= sc; n.vy *= sc; n.vz *= sc;
      }
      n.x += n.vx; n.y += n.vy; n.z += n.vz;
    }

    simAlpha = Math.max(0.01, simAlpha * (isGrowing ? 0.996 : 0.988));
  }

  // ---------- 3D Projection Helpers ----------
  function getCameraBasis() {
    const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw);
    const cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    // Right, Up, Forward vectors in world space
    return {
      rx: cy, ry: 0, rz: -sy,
      ux: sy * sp, uy: cp, uz: cy * sp,
      fx: sy * cp, fy: -sp, fz: cy * cp,
    };
  }

  function projectPoint(wx, wy, wz, basis) {
    const dx = wx - cam.tx;
    const dy = wy - cam.ty;
    const dz = wz - cam.tz;

    const cx = dx * basis.rx + dy * basis.ry + dz * basis.rz;
    const cy = dx * basis.ux + dy * basis.uy + dz * basis.uz;
    const cz = dx * basis.fx + dy * basis.fy + dz * basis.fz + cam.dist;

    if (cz < 20) return null;
    const scale = cam.fov / cz;
    return {
      sx: W * 0.5 + cx * scale,
      sy: H * 0.5 + cy * scale,
      sz: cz,
      scale,
    };
  }

  // ---------- Interaction State ----------
  let hoveredNode = null;
  let selectedNode = null;
  let draggedNode = null;
  let dragMode = null; // "orbit" | "pan" | "node"
  let pointerStart = { x: 0, y: 0, yaw: 0, pitch: 0, tx: 0, ty: 0, tz: 0 };
  let pointerDownPos = { x: 0, y: 0 };

  function findNodeAt(mx, my) {
    // Check from front to back (smallest sz)
    let best = null;
    let bestZ = Infinity;
    for (let i = 0; i < activeNodes.length; i++) {
      const n = activeNodes[i];
      if (!n.visible) continue;
      const r = Math.max(6, n.radius * n.scale + 4);
      const dx = n.sx - mx;
      const dy = n.sy - my;
      if (dx * dx + dy * dy <= r * r && n.sz < bestZ) {
        best = n;
        bestZ = n.sz;
      }
    }
    return best;
  }

  canvas.addEventListener("contextmenu", (e) => e.preventDefault());

  canvas.addEventListener("mousedown", (e) => {
    pointerDownPos = { x: e.clientX, y: e.clientY };
    const hit = e.button === 0 && !e.shiftKey ? findNodeAt(e.clientX, e.clientY) : null;

    if (hit) {
      draggedNode = hit;
      dragMode = "node";
      simAlpha = Math.max(simAlpha, 0.22);
      canvas.classList.add("dragging");
      return;
    }

    if (e.button === 2 || e.shiftKey) {
      dragMode = "pan";
    } else if (e.button === 0) {
      dragMode = "orbit";
      // Pause auto-rotate when user manually orbits
      if (config.autoRotate) {
        config.autoRotate = false;
        document.getElementById("btn-rotate").classList.remove("active");
      }
    }

    pointerStart = {
      x: e.clientX, y: e.clientY,
      yaw: cam.tyaw, pitch: cam.tpitch,
      tx: cam.ttx, ty: cam.tty, tz: cam.ttz,
    };
    canvas.classList.add("dragging");
  });

  window.addEventListener("mousemove", (e) => {
    if (dragMode === "node" && draggedNode) {
      const basis = getCameraBasis();
      const dx = (e.movementX || 0) / Math.max(0.2, draggedNode.scale);
      const dy = (e.movementY || 0) / Math.max(0.2, draggedNode.scale);
      draggedNode.x += basis.rx * dx + basis.ux * dy;
      draggedNode.y += basis.ry * dx + basis.uy * dy;
      draggedNode.z += basis.rz * dx + basis.uz * dy;
      simAlpha = Math.max(simAlpha, 0.16);
      return;
    }
    if (dragMode === "orbit") {
      const dx = e.clientX - pointerStart.x;
      const dy = e.clientY - pointerStart.y;
      cam.tyaw = pointerStart.yaw - dx * 0.0065;
      cam.tpitch = Math.max(-1.45, Math.min(1.45, pointerStart.pitch + dy * 0.0065));
      return;
    }
    if (dragMode === "pan") {
      const basis = getCameraBasis();
      const dx = e.clientX - pointerStart.x;
      const dy = e.clientY - pointerStart.y;
      const factor = cam.dist / cam.fov;
      cam.ttx = pointerStart.tx - (basis.rx * dx + basis.ux * dy) * factor;
      cam.tty = pointerStart.ty - (basis.ry * dx + basis.uy * dy) * factor;
      cam.ttz = pointerStart.tz - (basis.rz * dx + basis.uz * dy) * factor;
      return;
    }

    const hit = findNodeAt(e.clientX, e.clientY);
    hoveredNode = hit;
    canvas.classList.toggle("pointer", !!hit);
  });

  window.addEventListener("mouseup", (e) => {
    const moved = Math.hypot(e.clientX - pointerDownPos.x, e.clientY - pointerDownPos.y);
    if (dragMode === "node" && draggedNode) {
      if (moved < 5) selectNode(draggedNode);
    } else if (dragMode === "orbit" && moved < 5 && e.target === canvas) {
      selectNode(null);
    }
    draggedNode = null;
    dragMode = null;
    canvas.classList.remove("dragging");
  });

  canvas.addEventListener("wheel", (e) => {
    e.preventDefault();
    const factor = e.deltaY > 0 ? 1.12 : 1 / 1.12;
    cam.tdist = Math.max(160, Math.min(2600, cam.tdist * factor));
  }, { passive: false });

  function fitToScreen(animate = true) {
    let cx = 0, cy = 0, cz = 0, count = 0;
    for (const n of activeNodes) {
      if (!n.born) continue;
      if (config.activeChapter && n.chapter !== config.activeChapter) continue;
      cx += n.x; cy += n.y; cz += n.z; count++;
    }
    if (!count) return;
    cx /= count; cy /= count; cz /= count;

    let maxR = 120;
    for (const n of activeNodes) {
      if (!n.born) continue;
      if (config.activeChapter && n.chapter !== config.activeChapter) continue;
      const d = Math.hypot(n.x - cx, n.y - cy, n.z - cz);
      if (d > maxR) maxR = d;
    }

    const minDim = Math.min(W, H);
    const targetDist = Math.max(280, Math.min(1800, (maxR * cam.fov) / (minDim * 0.36) + maxR * 0.35));

    cam.ttx = cx; cam.tty = cy; cam.ttz = cz;
    cam.tdist = targetDist;
    if (!animate) {
      cam.tx = cx; cam.ty = cy; cam.tz = cz;
      cam.dist = targetDist;
    }
  }

  function flyToNode(node) {
    if (!node) return;
    cam.ttx = node.x;
    cam.tty = node.y;
    cam.ttz = node.z;
    cam.tdist = Math.min(cam.tdist, 420);
    selectNode(node);
  }

  // ---------- Inspector Drawer ----------
  const inspector = document.getElementById("inspector");
  const inspBadge = document.getElementById("insp-badge");
  const inspTitle = document.getElementById("insp-title");
  const inspActions = document.getElementById("insp-actions");
  const inspBody = document.getElementById("insp-body");

  function showToast(msg) {
    const t = document.getElementById("toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(t._timer);
    t._timer = setTimeout(() => t.classList.remove("show"), 2000);
  }

  function selectNode(node) {
    selectedNode = node;
    if (!node) {
      inspector.classList.remove("open");
      return;
    }
    inspector.classList.add("open");

    const typeLabel =
      node.type === "index" ? "Index de chapitre" :
      node.type === "tag" ? "Tag" :
      node.type === "project" ? "Projet BTS" : "Fiche";

    inspBadge.innerHTML = `<span style="width:8px;height:8px;border-radius:50%;background:${node.color};display:inline-block;"></span> ${typeLabel} · ${node.chapter.replace(/^\d+\s*-\s*/, "")}`;
    inspTitle.textContent = node.title;

    inspActions.innerHTML = "";
    if (node.relPath) {
      const obsUrl = `obsidian://open?vault=${encodeURIComponent(GRAPH_DATA.vaultName)}&file=${encodeURIComponent(node.relPath.replace(/\.md$/, ""))}`;
      const a = document.createElement("a");
      a.className = "btn-primary";
      a.href = obsUrl;
      a.textContent = "Ouvrir dans Obsidian";
      inspActions.appendChild(a);

      const copyBtn = document.createElement("button");
      copyBtn.className = "btn-secondary";
      copyBtn.textContent = "Copier chemin";
      copyBtn.onclick = () => {
        navigator.clipboard?.writeText(node.relPath);
        showToast("Chemin copié : " + node.relPath);
      };
      inspActions.appendChild(copyBtn);
    }

    let html = "";
    if (node.summary) {
      html += `<div><div class="sec-label">Résumé</div><div class="summary-box">${escapeHtml(node.summary)}</div></div>`;
    }
    if (node.niveau || node.categorie) {
      const meta = [node.langage, node.categorie, node.niveau].filter(Boolean);
      html += `<div><div class="sec-label">Métadonnées</div><div class="pill-list">${meta.map(m => `<span class="pill" style="cursor:default">${escapeHtml(m)}</span>`).join("")}</div></div>`;
    }
    if (node.headings && node.headings.length) {
      html += `<div><div class="sec-label">Sections (${node.headings.length})</div><ul class="heading-list">${node.headings.map(h => `<li>${escapeHtml(h)}</li>`).join("")}</ul></div>`;
    }
    if (node.tags && node.tags.length) {
      html += `<div><div class="sec-label">Tags</div><div class="pill-list">${node.tags.map(t => `<span class="pill" data-jump="tag:${escapeAttr(t.toLowerCase())}">#${escapeHtml(t)}</span>`).join("")}</div></div>`;
    }
    if (node.projets && node.projets.length) {
      html += `<div><div class="sec-label">Projets BTS</div><div class="pill-list">${node.projets.map(p => `<span class="pill" data-jump="project:${escapeAttr(p)}">📁 ${escapeHtml(p)}</span>`).join("")}</div></div>`;
    }

    const neighbors = Array.from(adjMap.get(node.id) || [])
      .map(id => nodeById.get(id))
      .filter(Boolean)
      .sort((a, b) => (a.type === "tag" ? 1 : 0) - (b.type === "tag" ? 1 : 0) || b.degree - a.degree);

    if (neighbors.length) {
      const shown = neighbors.slice(0, 35);
      html += `<div><div class="sec-label">Connexions (${neighbors.length})</div><div class="neighbor-list">${shown.map(nb => `
        <div class="neighbor-item" data-jump="${escapeAttr(nb.id)}">
          <span class="search-item-dot" style="background:${nb.color};"></span>
          <span>${escapeHtml(nb.label)}</span>
          <span class="search-item-meta">${escapeHtml(nb.chapter.replace(/^\d+\s*-\s*/, ""))}</span>
        </div>`).join("")}</div></div>`;
    }

    inspBody.innerHTML = html;
    inspBody.querySelectorAll("[data-jump]").forEach(el => {
      el.addEventListener("click", () => {
        const target = nodeById.get(el.getAttribute("data-jump"));
        if (target) flyToNode(target);
        else showToast("Active le mode Nébuleuse pour voir ce nœud");
      });
    });
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }
  function escapeAttr(s) { return escapeHtml(s); }

  document.getElementById("insp-close").onclick = () => selectNode(null);

  // ---------- Search ----------
  const searchInput = document.getElementById("search-input");
  const searchResults = document.getElementById("search-results");

  function updateSearch() {
    const q = searchInput.value.trim().toLowerCase();
    if (!q) { searchResults.classList.remove("open"); return; }
    const matches = activeNodes
      .filter(n =>
        n.label.toLowerCase().includes(q) ||
        n.title.toLowerCase().includes(q) ||
        n.chapter.toLowerCase().includes(q) ||
        (n.tags && n.tags.some(t => t.toLowerCase().includes(q)))
      )
      .sort((a, b) => (a.type === "note" || a.type === "index" ? -1 : 1) - (b.type === "note" || b.type === "index" ? -1 : 1) || b.degree - a.degree)
      .slice(0, 18);

    if (!matches.length) {
      searchResults.innerHTML = `<div class="search-item" style="color:var(--muted);cursor:default;">Aucun résultat</div>`;
      searchResults.classList.add("open");
      return;
    }

    searchResults.innerHTML = matches.map(m => `
      <div class="search-item" data-id="${escapeAttr(m.id)}">
        <span class="search-item-dot" style="background:${m.color};"></span>
        <span>${escapeHtml(m.label)}</span>
        <span class="search-item-meta">${escapeHtml(m.chapter.replace(/^\d+\s*-\s*/, ""))}</span>
      </div>
    `).join("");
    searchResults.classList.add("open");

    searchResults.querySelectorAll(".search-item[data-id]").forEach(el => {
      el.addEventListener("click", () => {
        const target = nodeById.get(el.getAttribute("data-id"));
        if (target) flyToNode(target);
        searchResults.classList.remove("open");
      });
    });
  }

  searchInput.addEventListener("input", updateSearch);
  searchInput.addEventListener("focus", updateSearch);
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".search-wrap")) searchResults.classList.remove("open");
  });

  // ---------- Legend ----------
  const legendGrid = document.getElementById("legend-grid");
  const legendPanel = document.getElementById("legend-panel");
  const legendBadge = document.getElementById("legend-badge");

  function renderLegend() {
    legendGrid.innerHTML = GRAPH_DATA.chapters.map(ch => `
      <div class="legend-chip ${config.activeChapter === ch.id ? "active" : config.activeChapter ? "dim" : ""}" data-chap="${escapeAttr(ch.id)}">
        <span class="legend-dot" style="background:${ch.color};"></span>
        <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escapeHtml(ch.label)}</span>
        <span class="legend-count">${ch.count}</span>
      </div>
    `).join("");

    legendBadge.textContent = config.activeChapter
      ? `(${config.activeChapter.replace(/^\d+\s*-\s*/, "")})`
      : `(${GRAPH_DATA.chapters.length})`;

    legendGrid.querySelectorAll(".legend-chip").forEach(el => {
      el.addEventListener("click", () => {
        const chap = el.getAttribute("data-chap");
        config.activeChapter = config.activeChapter === chap ? null : chap;
        renderLegend();
        fitToScreen(true);
      });
    });
  }
  renderLegend();

  document.getElementById("legend-toggle").onclick = () => legendPanel.classList.toggle("open");
  document.getElementById("legend-reset").onclick = () => {
    config.activeChapter = null;
    renderLegend();
    fitToScreen(true);
  };

  // ---------- Mode Switcher (NO growth replay when switching modes!) ----------
  document.querySelectorAll(".mode-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".mode-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      config.mode = btn.dataset.mode;
      selectNode(null);
      rebuildActiveGraph(false);
      fitToScreen(true);
    });
  });

  // ---------- Controls & Settings ----------
  document.getElementById("btn-replay").onclick = () => {
    selectNode(null);
    startGrowthAnimation();
  };
  document.getElementById("btn-fit").onclick = () => fitToScreen(true);
  document.getElementById("btn-rotate").onclick = (e) => {
    config.autoRotate = !config.autoRotate;
    e.currentTarget.classList.toggle("active", config.autoRotate);
  };
  document.getElementById("btn-zoom-in").onclick = () => { cam.tdist = Math.max(160, cam.tdist * 0.78); };
  document.getElementById("btn-zoom-out").onclick = () => { cam.tdist = Math.min(2600, cam.tdist * 1.28); };
  document.getElementById("btn-pause").onclick = (e) => {
    config.paused = !config.paused;
    e.currentTarget.textContent = config.paused ? "▶" : "⏸";
    e.currentTarget.classList.toggle("active", config.paused);
  };
  document.getElementById("btn-settings").onclick = () => {
    document.getElementById("settings-panel").classList.toggle("open");
  };
  document.getElementById("btn-screenshot").onclick = () => {
    const link = document.createElement("a");
    link.download = "graphe-3d-encyclopedie.png";
    link.href = canvas.toDataURL("image/png");
    link.click();
    showToast("Capture PNG téléchargée !");
  };

  document.getElementById("rng-glow").oninput = (e) => {
    config.glow = parseFloat(e.target.value);
    document.getElementById("val-glow").textContent = config.glow.toFixed(2);
  };
  document.getElementById("rng-edge").oninput = (e) => {
    config.edgeAlpha = parseFloat(e.target.value);
    document.getElementById("val-edge").textContent = config.edgeAlpha.toFixed(2);
  };
  document.getElementById("rng-repel").oninput = (e) => {
    config.repelScale = parseFloat(e.target.value);
    document.getElementById("val-repel").textContent = config.repelScale.toFixed(1);
    simAlpha = Math.max(simAlpha, 0.35);
  };
  document.getElementById("chk-nav").onchange = (e) => {
    config.showNavLinks = e.target.checked;
    rebuildActiveGraph(false);
  };
  document.getElementById("chk-labels").onchange = (e) => {
    config.showKeyLabels = e.target.checked;
  };

  window.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      searchInput.focus();
      searchInput.select();
    } else if (e.key === "Escape") {
      selectNode(null);
      searchResults.classList.remove("open");
      document.getElementById("settings-panel").classList.remove("open");
    } else if (e.key.toLowerCase() === "f" && document.activeElement !== searchInput) {
      fitToScreen(true);
    }
  });

  // Cached 1st-degree label set (avoids re-allocating a Set every animation frame)
  let cachedFocusId = null;
  let cachedFirstDegreeIds = null;

  function getFirstDegreeLabelIds(focus) {
    if (!focus) {
      cachedFocusId = null;
      cachedFirstDegreeIds = null;
      return null;
    }
    if (focus.id === cachedFocusId && cachedFirstDegreeIds) {
      return cachedFirstDegreeIds;
    }
    const ids = new Set([focus.id]);
    const rawNeighbors = adjMap.get(focus.id);
    if (rawNeighbors) {
      if (focus.id === "note:00 - Accueil") {
        for (const nid of rawNeighbors) {
          const nb = nodeById.get(nid);
          if (nb && nb.type === "index") ids.add(nid);
        }
      } else if (focus.type === "index") {
        for (const nid of rawNeighbors) {
          const nb = nodeById.get(nid);
          if (nb && (nb.type === "note" || nb.id === "note:00 - Accueil")) ids.add(nid);
        }
      } else {
        for (const nid of rawNeighbors) ids.add(nid);
      }
    }
    cachedFocusId = focus.id;
    cachedFirstDegreeIds = ids;
    return ids;
  }

  // Reusable projection buffer & edge buckets (zero GC pressure per frame)
  const visibleNodes = [];
  const edgeNear = [];
  const edgeMid = [];
  const edgeFar = [];
  const edgeFocus = [];

  // ---------- 3D Render Loop (Batched & Optimized for 60 FPS) ----------
  function render() {
    requestAnimationFrame(render);

    if (config.autoRotate && !dragMode && !selectedNode) {
      cam.tyaw += 0.0020;
    }

    // Smooth camera damping
    cam.yaw += (cam.tyaw - cam.yaw) * 0.12;
    cam.pitch += (cam.tpitch - cam.pitch) * 0.12;
    cam.dist += (cam.tdist - cam.dist) * 0.12;
    cam.tx += (cam.ttx - cam.tx) * 0.12;
    cam.ty += (cam.tty - cam.ty) * 0.12;
    cam.tz += (cam.ttz - cam.tz) * 0.12;

    if (!config.paused) {
      if (isGrowing) advanceGrowth();
      if (simAlpha > 0.015) stepPhysics(false);
    }

    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    ctx.globalCompositeOperation = "source-over";
    ctx.globalAlpha = 1;

    // Deep cosmic space background with gently drifting pre-rendered nebula clouds
    const now = performance.now();
    ctx.fillStyle = "#04040a";
    ctx.fillRect(0, 0, W, H);

    // Subtle moving nebula clouds (only 3 fast drawImage calls -> 60 FPS!)
    const minSide = Math.max(W, H);
    for (let i = 0; i < nebulaClouds.length; i++) {
      const nc = nebulaClouds[i];
      const cx = (nc.bx + Math.sin(now * nc.sp + nc.ph) * nc.rx) * W;
      const cy = (nc.by + Math.cos(now * nc.sp * 0.8 + nc.ph) * nc.ry) * H;
      const rad = minSide * 0.42 * nc.sc;
      ctx.drawImage(nc.sprite, cx - rad, cy - rad, rad * 2, rad * 2);
    }

    const basis = getCameraBasis();
    const rx = basis.rx, ry = basis.ry, rz = basis.rz;
    const ux = basis.ux, uy = basis.uy, uz = basis.uz;
    const fx = basis.fx, fy = basis.fy, fz = basis.fz;
    const halfW = W * 0.5, halfH = H * 0.5;
    const ctxX = cam.tx, ctxY = cam.ty, ctxZ = cam.tz;
    const cDist = cam.dist, cFov = cam.fov;

    // 3D parallax twinkling starfield (subtle cosmic drift)
    const starDrift = now * 0.00003;
    const cosD = Math.cos(starDrift), sinD = Math.sin(starDrift);
    for (let i = 0, len = bgStars.length; i < len; i++) {
      const st = bgStars[i];
      // Slow background cosmic drift
      const wx = st.x * cosD - st.z * sinD;
      const wz = st.x * sinD + st.z * cosD;
      const cz = wx * fx + st.y * fy + wz * fz + cDist * 0.85;
      if (cz < 40) continue;
      const sc = cFov / cz;
      const sx = halfW + (wx * rx + st.y * ry + wz * rz) * sc;
      const sy = halfH + (wx * ux + st.y * uy + wz * uz) * sc;
      if (sx < -4 || sx > W + 4 || sy < -4 || sy > H + 4) continue;

      const twinkle = 0.62 + 0.38 * Math.sin(now * st.twinkleSpeed + st.phase);
      ctx.globalAlpha = st.baseAlpha * twinkle;
      ctx.fillStyle = st.color;
      ctx.fillRect(sx, sy, st.size, st.size);
    }

    // Occasional sleek shooting star
    if (!shootingStar && now > nextShootTime) {
      shootingStar = {
        x: Math.random() * W * 0.8 + W * 0.1,
        y: Math.random() * H * 0.45 + H * 0.05,
        vx: (Math.random() < 0.5 ? 1 : -1) * (9 + Math.random() * 5),
        vy: 3.5 + Math.random() * 3.5,
        life: 0,
        maxLife: 24 + Math.random() * 14,
      };
      nextShootTime = now + 5000 + Math.random() * 6500;
    }
    if (shootingStar) {
      const ss = shootingStar;
      ss.x += ss.vx; ss.y += ss.vy; ss.life++;
      const t = 1 - ss.life / ss.maxLife;
      if (t <= 0) {
        shootingStar = null;
      } else {
        ctx.globalAlpha = t * 0.65;
        ctx.strokeStyle = "#e2dcff";
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(ss.x, ss.y);
        ctx.lineTo(ss.x - ss.vx * 4.5, ss.y - ss.vy * 4.5);
        ctx.stroke();
      }
    }
    ctx.globalAlpha = 1;

    // Project all born nodes in-place (zero object allocations)
    visibleNodes.length = 0;
    for (let i = 0, len = activeNodes.length; i < len; i++) {
      const n = activeNodes[i];
      if (!n.born) { n.visible = false; continue; }
      const dx = n.x - ctxX, dy = n.y - ctxY, dz = n.z - ctxZ;
      const cz = dx * fx + dy * fy + dz * fz + cDist;
      if (cz < 20) { n.visible = false; continue; }
      const scale = cFov / cz;
      const sx = halfW + (dx * rx + dy * ry + dz * rz) * scale;
      const sy = halfH + (dx * ux + dy * uy + dz * uz) * scale;
      if (sx < -60 || sx > W + 60 || sy < -60 || sy > H + 60) {
        n.visible = false;
        continue;
      }
      n.sx = sx; n.sy = sy; n.sz = cz; n.scale = scale; n.visible = true;
      visibleNodes.push(n);
    }

    // Painter's algorithm: sort back-to-front
    visibleNodes.sort((a, b) => b.sz - a.sz);

    const focusNode = hoveredNode || selectedNode;
    const focusSet = focusNode ? adjMap.get(focusNode.id) : null;
    const activeChap = config.activeChapter;

    // 1. Batched 3D Edges: 4 stroke() calls total instead of 1,800 -> massive FPS boost!
    edgeNear.length = 0;
    edgeMid.length = 0;
    edgeFar.length = 0;
    edgeFocus.length = 0;

    const zNearCut = cDist * 0.88;
    const zMidCut = cDist * 1.18;

    for (let i = 0, len = activeEdges.length; i < len; i++) {
      const e = activeEdges[i];
      const s = e.source, t = e.target;
      if (!s.visible || !t.visible) continue;

      if (focusNode) {
        if (s === focusNode || t === focusNode) edgeFocus.push(e);
        else edgeFar.push(e);
      } else if (activeChap) {
        if (s.chapter === activeChap && t.chapter === activeChap) edgeFocus.push(e);
        else if (s.chapter === activeChap || t.chapter === activeChap) edgeMid.push(e);
        else edgeFar.push(e);
      } else {
        const midZ = (s.sz + t.sz) * 0.5;
        if (midZ < zNearCut) edgeNear.push(e);
        else if (midZ < zMidCut) edgeMid.push(e);
        else edgeFar.push(e);
      }
    }

    const ea = config.edgeAlpha;
    const drawEdgeBatch = (arr, colorStr, lineW) => {
      if (!arr.length) return;
      ctx.strokeStyle = colorStr;
      ctx.lineWidth = lineW;
      ctx.beginPath();
      for (let i = 0, len = arr.length; i < len; i++) {
        const e = arr[i];
        ctx.moveTo(e.source.sx, e.source.sy);
        ctx.lineTo(e.target.sx, e.target.sy);
      }
      ctx.stroke();
    };

    if (focusNode) {
      drawEdgeBatch(edgeFar, "rgba(165, 168, 195, 0.04)", 0.55);
      drawEdgeBatch(edgeFocus, `rgba(216, 200, 255, ${Math.min(0.9, ea * 3.1).toFixed(2)})`, 1.25);
    } else if (activeChap) {
      drawEdgeBatch(edgeFar, "rgba(165, 168, 195, 0.035)", 0.5);
      drawEdgeBatch(edgeMid, `rgba(180, 182, 210, ${(ea * 0.45).toFixed(2)})`, 0.65);
      drawEdgeBatch(edgeFocus, `rgba(210, 200, 250, ${Math.min(0.75, ea * 2.0).toFixed(2)})`, 0.95);
    } else {
      // Crisp silvery-lavender Obsidian web filaments in 3 depth tiers
      drawEdgeBatch(edgeFar, `rgba(155, 158, 184, ${(ea * 0.38).toFixed(2)})`, 0.55);
      drawEdgeBatch(edgeMid, `rgba(178, 180, 206, ${(ea * 0.72).toFixed(2)})`, 0.72);
      drawEdgeBatch(edgeNear, `rgba(205, 204, 232, ${Math.min(0.85, ea * 1.15).toFixed(2)})`, 0.92);
    }

    // 2. Draw Crisp 3D Nodes (back-to-front)
    const glowVal = config.glow;
    const zMin = cDist * 0.45;
    const zRangeInv = 1 / (cDist * 1.15);

    for (let i = 0, len = visibleNodes.length; i < len; i++) {
      const n = visibleNodes[i];
      const hi = focusNode
        ? (n === focusNode || (focusSet && focusSet.has(n.id)))
        : (activeChap ? n.chapter === activeChap : true);

      let df = 1.08 - (n.sz - zMin) * zRangeInv * 0.65;
      if (df < 0.30) df = 0.30;
      else if (df > 1.0) df = 1.0;

      const r = Math.max(1.4, n.radius * n.scale);

      if (glowVal > 0.01 && hi) {
        const halo = getHaloSprite(n.color);
        const hr = r * (1.6 + glowVal * 1.6);
        ctx.globalAlpha = Math.min(0.55, glowVal * 0.7 * df);
        ctx.drawImage(halo, n.sx - hr, n.sy - hr, hr * 2, hr * 2);
      }

      ctx.globalAlpha = hi ? (0.38 + 0.62 * df) : 0.12;

      if (n.type === "project") {
        ctx.fillStyle = n === focusNode ? "#ffffff" : n.color;
        ctx.beginPath();
        const dr = r * 1.15;
        ctx.moveTo(n.sx, n.sy - dr);
        ctx.lineTo(n.sx + dr, n.sy);
        ctx.lineTo(n.sx, n.sy + dr);
        ctx.lineTo(n.sx - dr, n.sy);
        ctx.closePath();
        ctx.fill();
      } else {
        const sprite = getSphereSprite(n.color);
        ctx.drawImage(sprite, n.sx - r, n.sy - r, r * 2, r * 2);
      }

      if (n === selectedNode || n === hoveredNode) {
        ctx.globalAlpha = 0.95;
        ctx.strokeStyle = "#ffffff";
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.arc(n.sx, n.sy, r + 3.5, 0, Math.PI * 2);
        ctx.stroke();
      }
    }

    const firstDegreeLabelIds = getFirstDegreeLabelIds(focusNode);

    // 3. Draw Crisp Labels (hovered/selected node + its 1st-degree modules only)
    if (firstDegreeLabelIds || config.showKeyLabels) {
      ctx.globalAlpha = 1;
      ctx.textAlign = "center";
      ctx.textBaseline = "top";

      for (let i = 0, len = visibleNodes.length; i < len; i++) {
        const n = visibleNodes[i];
        const isPrimary = n === focusNode;
        const isFirstDegree = firstDegreeLabelIds && firstDegreeLabelIds.has(n.id);
        const showAlwaysIndex = config.showKeyLabels && n.type === "index" && n.scale > 0.45 && !focusNode;

        if (!isFirstDegree && !showAlwaysIndex) continue;
        if (activeChap && n.chapter !== activeChap && !isFirstDegree) continue;

        const r = Math.max(2, n.radius * n.scale);
        const fontSize = isPrimary ? 13.5 : isFirstDegree ? 11.5 : 11.5;
        ctx.font = `${isPrimary || n.type === "index" ? "700" : "500"} ${fontSize}px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`;

        const labelY = n.sy + r + (isPrimary ? 7 : 5);

        if (isPrimary) {
          const textW = ctx.measureText(n.label).width;
          const padX = 9, padY = 4;
          ctx.fillStyle = "rgba(10, 10, 16, 0.94)";
          ctx.strokeStyle = n.color;
          ctx.lineWidth = 1.3;
          ctx.beginPath();
          ctx.roundRect(n.sx - textW / 2 - padX, labelY - padY, textW + padX * 2, fontSize + padY * 2, 7);
          ctx.fill();
          ctx.stroke();
          ctx.fillStyle = "#ffffff";
          ctx.fillText(n.label, n.sx, labelY);
        } else if (isFirstDegree) {
          const textW = ctx.measureText(n.label).width;
          const padX = 6, padY = 2.5;
          ctx.fillStyle = "rgba(10, 10, 16, 0.80)";
          ctx.beginPath();
          ctx.roundRect(n.sx - textW / 2 - padX, labelY - padY, textW + padX * 2, fontSize + padY * 2, 5);
          ctx.fill();
          ctx.fillStyle = "#ececf6";
          ctx.fillText(n.label, n.sx, labelY);
        } else {
          ctx.fillStyle = "rgba(5, 5, 8, 0.88)";
          ctx.fillText(n.label, n.sx + 1, labelY + 1);
          ctx.fillStyle = "#e6e5f2";
          ctx.fillText(n.label, n.sx, labelY);
        }
      }
    }
  }

  rebuildActiveGraph(true);
  requestAnimationFrame(render);
})();
</script>
</body>
</html>
"""


def main():
    data = build_graph_data()
    json_str = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    json_str = json_str.replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__GRAPH_DATA_JSON__", json_str)
    with open(OUTPUT_HTML, "w", encoding="utf-8") as fp:
        fp.write(html)
    print(f"Graphe 3D généré avec succès : {OUTPUT_HTML}")
    print(
        f"Stats : {data['stats']['notes']} fiches, "
        f"{data['stats']['tags']} tags, "
        f"{data['stats']['projects']} projets BTS, "
        f"{data['stats']['edges']} liens, "
        f"{data['stats']['chapters']} chapitres."
    )


if __name__ == "__main__":
    main()
