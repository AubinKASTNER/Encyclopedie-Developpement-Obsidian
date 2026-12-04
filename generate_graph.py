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

CHAPTER_COLORS = {
    "00 - Sommaire": "#f8e4a0",
    "01 - C♯": "#ff7a33",
    "02 - VB.NET": "#ffa94d",
    "03 - C++": "#ff4d6d",
    "04 - Python": "#ffd147",
    "05 - PHP": "#d966ff",
    "06 - JavaScript": "#ffe066",
    "07 - HTML & CSS": "#ff6b4a",
    "08 - SQL & Bases de Données": "#38d9f5",
    "09 - Rust": "#f76734",
    "10 - TypeScript": "#5c9cff",
    "11 - Go": "#4be0e8",
    "12 - JSON": "#a9e34b",
    "13 - YAML": "#f783ac",
    "14 - XML": "#ff9248",
    "15 - Diagrammes et Modélisation": "#b197fc",
    "16 - OS": "#38d9a9",
    "17 - Docker": "#66b8ff",
    "18 - Apache": "#ff6384",
    "19 - Git": "#ff8787",
}

DEFAULT_COLOR = "#8da2fb"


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
        chapter = rel_path.split("/")[0]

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
            "color": CHAPTER_COLORS.get(chapter, DEFAULT_COLOR),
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
                "color": CHAPTER_COLORS.get(dom_chapter, DEFAULT_COLOR),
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
                "color": CHAPTER_COLORS.get(chap, DEFAULT_COLOR),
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
    --bg: #121633;
    --panel: rgba(20, 22, 50, 0.78);
    --panel-strong: rgba(22, 22, 54, 0.92);
    --border: rgba(180, 175, 255, 0.16);
    --border-hover: rgba(167, 139, 250, 0.55);
    --text: #f2f3fb;
    --muted: #a6acd0;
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
    grid-template-columns: 1fr 1fr;
    gap: 4px;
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
    <label><span>Halo lumineux</span><span id="val-glow">0.30</span></label>
    <input id="rng-glow" type="range" min="0.0" max="1.2" step="0.05" value="0.30" />
  </div>
  <div class="setting-row">
    <label><span>Opacité des liens</span><span id="val-edge">0.24</span></label>
    <input id="rng-edge" type="range" min="0.05" max="0.65" step="0.02" value="0.24" />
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
    glow: 0.30,           // Subtle halo instead of heavy bloom
    edgeAlpha: 0.24,
    repelScale: 1.0,
    showNavLinks: false,
    showKeyLabels: false,
    autoRotate: true,
    paused: false,
    activeChapter: null,
  };

  // ---------- 3D Orbit Camera ----------
  const cam = {
    yaw: 0.45,
    pitch: 0.24,
    dist: 980,
    tx: 0, ty: 0, tz: 0,
    // Target values for smooth interpolation
    tyaw: 0.45,
    tpitch: 0.24,
    tdist: 980,
    ttx: 0, tty: 0, ttz: 0,
    fov: 760,
  };

  let W = window.innerWidth;
  let H = window.innerHeight;
  let DPR = Math.min(window.devicePixelRatio || 1, 2);

  function resize() {
    W = window.innerWidth;
    H = window.innerHeight;
    DPR = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(W * DPR);
    canvas.height = Math.floor(H * DPR);
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";
  }
  window.addEventListener("resize", resize);
  resize();

  // ---------- Pre-rendered 3D Shaded Sphere Sprites ----------
  const sphereCache = new Map();
  const haloCache = new Map();

  function hexToRgb(hex) {
    const h = hex.replace("#", "");
    const n = parseInt(h.length === 3 ? h.split("").map(c => c + c).join("") : h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }

  function getSphereSprite(color) {
    if (sphereCache.has(color)) return sphereCache.get(color);
    const size = 64;
    const c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    const g = c.getContext("2d");
    const [r, gr, b] = hexToRgb(color);
    const cx = size / 2, cy = size / 2, rad = size * 0.46;

    // 3D lit sphere shading (top-left specular highlight -> rich body -> deep rim)
    const grad = g.createRadialGradient(
      cx - rad * 0.32, cy - rad * 0.32, rad * 0.06,
      cx, cy, rad
    );
    grad.addColorStop(0.0, `rgba(${Math.min(255, r + 130)}, ${Math.min(255, gr + 130)}, ${Math.min(255, b + 130)}, 1)`);
    grad.addColorStop(0.32, `rgba(${Math.min(255, r + 35)}, ${Math.min(255, gr + 35)}, ${Math.min(255, b + 35)}, 1)`);
    grad.addColorStop(0.75, `rgba(${r}, ${gr}, ${b}, 1)`);
    grad.addColorStop(1.0, `rgba(${Math.floor(r * 0.42)}, ${Math.floor(gr * 0.42)}, ${Math.floor(b * 0.52)}, 0.98)`);

    g.fillStyle = grad;
    g.beginPath();
    g.arc(cx, cy, rad, 0, Math.PI * 2);
    g.fill();

    // Subtle crisp rim highlight
    g.strokeStyle = `rgba(255, 255, 255, 0.22)`;
    g.lineWidth = 1.2;
    g.stroke();

    sphereCache.set(color, c);
    return c;
  }

  function getHaloSprite(color) {
    if (haloCache.has(color)) return haloCache.get(color);
    const size = 64;
    const c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    const g = c.getContext("2d");
    const [r, gr, b] = hexToRgb(color);
    const rad = size / 2;
    const grad = g.createRadialGradient(rad, rad, rad * 0.15, rad, rad, rad);
    grad.addColorStop(0.0, `rgba(${r}, ${gr}, ${b}, 0.55)`);
    grad.addColorStop(0.45, `rgba(${r}, ${gr}, ${b}, 0.18)`);
    grad.addColorStop(1.0, `rgba(${r}, ${gr}, ${b}, 0.0)`);
    g.fillStyle = grad;
    g.fillRect(0, 0, size, size);
    haloCache.set(color, c);
    return c;
  }

  // Subtle background dust particles in 3D for spatial depth
  const bgStars = Array.from({ length: 140 }, () => {
    const theta = Math.random() * Math.PI * 2;
    const phi = Math.acos(2 * Math.random() - 1);
    const r = 750 + Math.random() * 900;
    return {
      x: r * Math.sin(phi) * Math.cos(theta),
      y: r * Math.sin(phi) * Math.sin(theta),
      z: r * Math.cos(phi),
      size: 0.7 + Math.random() * 1.4,
      alpha: 0.12 + Math.random() * 0.28,
    };
  });

  // ---------- 3D Fibonacci Sphere Anchors for Chapters ----------
  let activeNodes = [];
  let activeEdges = [];
  let nodeById = new Map();
  let adjMap = new Map();
  let chapterAnchors = new Map();

  function computeChapterAnchors() {
    chapterAnchors.clear();
    const chaps = GRAPH_DATA.chapters;
    const nonRoot = chaps.filter(c => c.id !== "00 - Sommaire");
    const N = nonRoot.length;
    const goldenAngle = Math.PI * (3 - Math.sqrt(5));

    chapterAnchors.set("00 - Sommaire", { x: 0, y: 0, z: 0 });
    nonRoot.forEach((ch, i) => {
      const y = 1 - (i / Math.max(1, N - 1)) * 2;
      const rSlice = Math.sqrt(Math.max(0, 1 - y * y));
      const theta = goldenAngle * i;
      const sphereR = 270;
      chapterAnchors.set(ch.id, {
        x: Math.cos(theta) * rSlice * sphereR,
        y: y * sphereR,
        z: Math.sin(theta) * rSlice * sphereR,
      });
    });
  }
  computeChapterAnchors();

  const savedPos = new Map();

  function rebuildActiveGraph(runWarmup = true) {
    for (const n of activeNodes) {
      savedPos.set(n.id, { x: n.x, y: n.y, z: n.z });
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

    for (const raw of GRAPH_DATA.nodes) {
      if (!allowType(raw.type)) continue;
      const anchor = chapterAnchors.get(raw.chapter) || { x: 0, y: 0, z: 0 };
      const prev = savedPos.get(raw.id);
      const jitter = raw.type === "index" ? 18 : raw.type === "note" ? 95 : 135;
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.acos(2 * Math.random() - 1);
      const dist = Math.random() * jitter;

      const node = {
        ...raw,
        x: prev ? prev.x : anchor.x + dist * Math.sin(phi) * Math.cos(theta),
        y: prev ? prev.y : anchor.y + dist * Math.sin(phi) * Math.sin(theta),
        z: prev ? prev.z : anchor.z + dist * Math.cos(phi),
        vx: 0, vy: 0, vz: 0,
        degree: 0,
        radius: 4,
        rgb: hexToRgb(raw.color),
        // Projected screen coords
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

    for (const n of activeNodes) {
      if (n.type === "index") {
        n.radius = 7.5 + Math.min(7, Math.sqrt(n.degree) * 1.15);
      } else if (n.type === "note") {
        n.radius = 4.6 + Math.min(5.2, Math.sqrt(n.degree) * 0.8);
      } else if (n.type === "project") {
        n.radius = 5.0 + Math.min(4.5, Math.sqrt(n.degree) * 0.85);
      } else {
        n.radius = 2.8 + Math.min(3.6, Math.sqrt(n.degree) * 0.65);
      }
    }

    updateStatsBar();

    if (runWarmup) {
      simAlpha = 1.0;
      const steps = activeNodes.length > 500 ? 80 : 115;
      for (let i = 0; i < steps; i++) stepPhysics(true);
      simAlpha = 0.25;
      fitToScreen(false);
    } else {
      simAlpha = Math.max(simAlpha, 0.35);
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
      if (depth > 12) {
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
    const N = activeNodes.length;
    if (N === 0) return;

    let minX = Infinity, minY = Infinity, minZ = Infinity;
    let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;
    for (let i = 0; i < N; i++) {
      const n = activeNodes[i];
      if (n.x < minX) minX = n.x; if (n.x > maxX) maxX = n.x;
      if (n.y < minY) minY = n.y; if (n.y > maxY) maxY = n.y;
      if (n.z < minZ) minZ = n.z; if (n.z > maxZ) maxZ = n.z;
    }
    const size = Math.max(maxX - minX, maxY - minY, maxZ - minZ, 120) + 40;
    const oct = new OctNode(minX - 20, minY - 20, minZ - 20, size);
    for (let i = 0; i < N; i++) oct.insert(activeNodes[i]);

    const repelBase = (activeNodes.length > 500 ? 1500 : 2100) * config.repelScale;
    const alpha = isWarmup ? Math.max(0.38, simAlpha) : simAlpha;

    for (let i = 0; i < N; i++) {
      const n = activeNodes[i];
      const rFactor = n.type === "index" ? 1.45 : n.type === "tag" ? 0.72 : 1.0;
      oct.applyForce(n, repelBase * rFactor * alpha, 0.85);

      const anc = chapterAnchors.get(n.chapter);
      if (anc) {
        const pull = (n.type === "index" ? 0.025 : n.type === "note" ? 0.015 : 0.009) * alpha;
        n.vx += (anc.x - n.x) * pull;
        n.vy += (anc.y - n.y) * pull;
        n.vz += (anc.z - n.z) * pull;
      }

      n.vx -= n.x * 0.003 * alpha;
      n.vy -= n.y * 0.003 * alpha;
      n.vz -= n.z * 0.003 * alpha;
    }

    for (let i = 0; i < activeEdges.length; i++) {
      const e = activeEdges[i];
      const s = e.source, t = e.target;
      const dx = t.x - s.x;
      const dy = t.y - s.y;
      const dz = t.z - s.z;
      const dist = Math.sqrt(dx * dx + dy * dy + dz * dz) || 0.01;

      let targetDist = 80;
      let k = 0.042;
      if (e.kind === "tag") {
        targetDist = 48;
        k = 0.032;
      } else if (e.kind === "project") {
        targetDist = 85;
        k = 0.024;
      } else if (e.kind === "nav") {
        targetDist = 130;
        k = 0.008;
      } else if (s.chapter === t.chapter) {
        targetDist = 58;
        k = 0.062;
      }

      const force = (dist - targetDist) * k * alpha;
      const fx = (dx / dist) * force;
      const fy = (dy / dist) * force;
      const fz = (dz / dist) * force;
      s.vx += fx; s.vy += fy; s.vz += fz;
      t.vx -= fx; t.vy -= fy; t.vz -= fz;
    }

    const damping = isWarmup ? 0.80 : 0.84;
    for (let i = 0; i < N; i++) {
      const n = activeNodes[i];
      if (n === draggedNode) {
        n.vx = 0; n.vy = 0; n.vz = 0;
        continue;
      }
      n.vx *= damping; n.vy *= damping; n.vz *= damping;
      const speed = Math.sqrt(n.vx * n.vx + n.vy * n.vy + n.vz * n.vz);
      if (speed > 28) {
        const s = 28 / speed;
        n.vx *= s; n.vy *= s; n.vz *= s;
      }
      n.x += n.vx; n.y += n.vy; n.z += n.vz;
    }

    simAlpha = Math.max(0.012, simAlpha * 0.992);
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
      if (config.activeChapter && n.chapter !== config.activeChapter) continue;
      cx += n.x; cy += n.y; cz += n.z; count++;
    }
    if (!count) return;
    cx /= count; cy /= count; cz /= count;

    let maxR = 120;
    for (const n of activeNodes) {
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

  // ---------- Mode Switcher ----------
  document.querySelectorAll(".mode-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".mode-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      config.mode = btn.dataset.mode;
      selectNode(null);
      rebuildActiveGraph(true);
    });
  });

  // ---------- Controls & Settings ----------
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

  // ---------- 3D Render Loop ----------
  function render() {
    requestAnimationFrame(render);

    if (config.autoRotate && !dragMode && !selectedNode) {
      cam.tyaw += 0.0022;
    }

    // Smooth camera damping
    cam.yaw += (cam.tyaw - cam.yaw) * 0.12;
    cam.pitch += (cam.tpitch - cam.pitch) * 0.12;
    cam.dist += (cam.tdist - cam.dist) * 0.12;
    cam.tx += (cam.ttx - cam.tx) * 0.12;
    cam.ty += (cam.tty - cam.ty) * 0.12;
    cam.tz += (cam.ttz - cam.tz) * 0.12;

    if (!config.paused && simAlpha > 0.013) {
      stepPhysics(false);
    }

    ctx.save();
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    ctx.globalCompositeOperation = "source-over";

    // Rich midnight-blue to indigo-violet background (less dark, atmospheric)
    const bgLin = ctx.createLinearGradient(0, 0, W, H);
    bgLin.addColorStop(0.0, "#101738");   // Bleu nuit profond
    bgLin.addColorStop(0.48, "#171842");  // Indigo nuit
    bgLin.addColorStop(1.0, "#241646");   // Violet nuit
    ctx.fillStyle = bgLin;
    ctx.fillRect(0, 0, W, H);

    // Soft central violet-blue ambient lift
    const bgRad = ctx.createRadialGradient(W * 0.5, H * 0.48, 20, W * 0.5, H * 0.5, Math.max(W, H) * 0.65);
    bgRad.addColorStop(0.0, "rgba(108, 92, 231, 0.15)");
    bgRad.addColorStop(0.55, "rgba(56, 65, 148, 0.06)");
    bgRad.addColorStop(1.0, "rgba(12, 10, 32, 0.22)");
    ctx.fillStyle = bgRad;
    ctx.fillRect(0, 0, W, H);

    const basis = getCameraBasis();

    // Subtle 3D background stars for parallax depth
    ctx.fillStyle = "#c9d1ff";
    for (let i = 0; i < bgStars.length; i++) {
      const st = bgStars[i];
      const p = projectPoint(st.x, st.y, st.z, basis);
      if (!p || p.sx < -10 || p.sx > W + 10 || p.sy < -10 || p.sy > H + 10) continue;
      ctx.globalAlpha = st.alpha;
      ctx.beginPath();
      ctx.arc(p.sx, p.sy, st.size, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;

    // Project all nodes
    const visibleNodes = [];
    for (let i = 0; i < activeNodes.length; i++) {
      const n = activeNodes[i];
      const p = projectPoint(n.x, n.y, n.z, basis);
      if (!p || p.sx < -80 || p.sx > W + 80 || p.sy < -80 || p.sy > H + 80) {
        n.visible = false;
        continue;
      }
      n.sx = p.sx;
      n.sy = p.sy;
      n.sz = p.sz;
      n.scale = p.scale;
      n.visible = true;
      visibleNodes.push(n);
    }

    // Painter's algorithm: sort back-to-front (largest sz first)
    visibleNodes.sort((a, b) => b.sz - a.sz);

    const focusNode = hoveredNode || selectedNode;
    const focusSet = focusNode ? adjMap.get(focusNode.id) : null;

    const isHighlighted = (n) => {
      if (focusNode) return n === focusNode || (focusSet && focusSet.has(n.id));
      if (config.activeChapter) return n.chapter === config.activeChapter;
      return true;
    };

    // Depth fade helper: nodes closer to camera are crisp, far nodes soften into the night-violet mist
    const depthFactor = (sz) => {
      const norm = (sz - cam.dist * 0.45) / (cam.dist * 1.15);
      return Math.max(0.28, Math.min(1.0, 1.08 - norm * 0.65));
    };

    // 1. Draw crisp 3D edges (normal blending -> no blown-out glow!)
    ctx.lineCap = "round";
    for (let i = 0; i < activeEdges.length; i++) {
      const e = activeEdges[i];
      const s = e.source, t = e.target;
      if (!s.visible || !t.visible) continue;

      const midZ = (s.sz + t.sz) * 0.5;
      const df = depthFactor(midZ);

      let alpha = config.edgeAlpha * df;
      let width = (e.kind === "body" ? 1.15 : 0.75) * Math.min(1.5, (s.scale + t.scale) * 0.55);

      if (focusNode) {
        const direct = s === focusNode || t === focusNode;
        if (direct) {
          alpha = Math.min(0.92, config.edgeAlpha * 3.2);
          width = Math.max(1.5, width * 1.6);
        } else {
          alpha = 0.025;
          width = 0.5;
        }
      } else if (config.activeChapter) {
        const inChap = s.chapter === config.activeChapter && t.chapter === config.activeChapter;
        const touchChap = s.chapter === config.activeChapter || t.chapter === config.activeChapter;
        alpha = inChap ? Math.min(0.6, config.edgeAlpha * 1.9 * df) : touchChap ? config.edgeAlpha * 0.4 * df : 0.02;
      }

      if (alpha < 0.015) continue;

      const [r, g, b] = s.rgb;
      ctx.strokeStyle = `rgba(${r}, ${g}, ${b}, ${alpha.toFixed(3)})`;
      ctx.lineWidth = Math.max(0.45, width);
      ctx.beginPath();
      ctx.moveTo(s.sx, s.sy);
      ctx.lineTo(t.sx, t.sy);
      ctx.stroke();
    }

    // 2. Draw 3D Spheres (back-to-front) with minimal, refined halo
    for (let i = 0; i < visibleNodes.length; i++) {
      const n = visibleNodes[i];
      const hi = isHighlighted(n);
      const df = depthFactor(n.sz);
      const r = Math.max(1.8, n.radius * n.scale);

      // Subtle optional halo (much lighter than before)
      if (config.glow > 0.01 && hi) {
        const halo = getHaloSprite(n.color);
        const hr = r * (1.8 + config.glow * 1.6);
        ctx.globalAlpha = Math.min(0.65, config.glow * 0.75 * df);
        ctx.drawImage(halo, n.sx - hr, n.sy - hr, hr * 2, hr * 2);
      }

      // Crisp 3D shaded sphere (or diamond for BTS projects)
      ctx.globalAlpha = hi ? (0.35 + 0.65 * df) : 0.14;

      if (n.type === "project") {
        ctx.fillStyle = n === focusNode ? "#ffffff" : n.color;
        ctx.beginPath();
        ctx.moveTo(n.sx, n.sy - r * 1.15);
        ctx.lineTo(n.sx + r * 1.15, n.sy);
        ctx.lineTo(n.sx, n.sy + r * 1.15);
        ctx.lineTo(n.sx - r * 1.15, n.sy);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = "rgba(255,255,255,0.45)";
        ctx.lineWidth = 0.9;
        ctx.stroke();
      } else {
        const sprite = getSphereSprite(n.color);
        ctx.drawImage(sprite, n.sx - r, n.sy - r, r * 2, r * 2);
      }

      if (n === selectedNode || n === hoveredNode) {
        ctx.globalAlpha = 0.96;
        ctx.strokeStyle = "#ffffff";
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.arc(n.sx, n.sy, r + 4, 0, Math.PI * 2);
        ctx.stroke();
      }
    }

    // Helper: 1st-degree module labels for the active node (hovered or selected)
    function getFirstDegreeLabelIds(focus) {
      if (!focus) return null;
      const ids = new Set([focus.id]);
      const rawNeighbors = adjMap.get(focus.id);
      if (!rawNeighbors) return ids;

      if (focus.id === "note:00 - Accueil") {
        // Sur Accueil : montrer uniquement les index de langages / chapitres (1er degré)
        for (const nid of rawNeighbors) {
          const nb = nodeById.get(nid);
          if (nb && nb.type === "index") ids.add(nid);
        }
      } else if (focus.type === "index") {
        // Sur un index de langage : montrer ses fiches directes + Accueil
        for (const nid of rawNeighbors) {
          const nb = nodeById.get(nid);
          if (nb && (nb.type === "note" || nb.id === "note:00 - Accueil")) ids.add(nid);
        }
      } else {
        // Sur une fiche, un tag ou un projet : montrer ses voisins directs (1er degré)
        for (const nid of rawNeighbors) {
          ids.add(nid);
        }
      }
      return ids;
    }

    const firstDegreeLabelIds = getFirstDegreeLabelIds(focusNode);

    // 3. Draw Crisp Labels (hovered/selected node + its 1st-degree modules only)
    ctx.globalAlpha = 1;
    ctx.textAlign = "center";
    ctx.textBaseline = "top";

    for (let i = 0; i < visibleNodes.length; i++) {
      const n = visibleNodes[i];
      const isPrimary = n === focusNode;
      const isFirstDegree = firstDegreeLabelIds && firstDegreeLabelIds.has(n.id);
      const showAlwaysIndex = config.showKeyLabels && n.type === "index" && n.scale > 0.45 && !focusNode;

      if (!isFirstDegree && !showAlwaysIndex) continue;
      if (config.activeChapter && n.chapter !== config.activeChapter && !isFirstDegree) continue;

      const r = Math.max(2, n.radius * n.scale);
      const fontSize = isPrimary ? 13.5 : isFirstDegree ? 11.5 : Math.max(10, Math.min(13, 12 * Math.pow(n.scale, 0.25)));
      ctx.font = `${isPrimary || n.type === "index" ? "700" : "500"} ${fontSize.toFixed(1)}px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`;

      const labelY = n.sy + r + (isPrimary ? 7 : 5);

      if (isPrimary) {
        const textW = ctx.measureText(n.label).width;
        const padX = 9, padY = 4;
        const boxX = n.sx - textW / 2 - padX;
        const boxY = labelY - padY;
        const boxW = textW + padX * 2;
        const boxH = fontSize + padY * 2;

        ctx.fillStyle = "rgba(16, 18, 44, 0.94)";
        ctx.strokeStyle = n.color;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.roundRect(boxX, boxY, boxW, boxH, 7);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = "#ffffff";
        ctx.fillText(n.label, n.sx, labelY);
      } else if (isFirstDegree) {
        const textW = ctx.measureText(n.label).width;
        const padX = 6, padY = 2.5;
        ctx.fillStyle = "rgba(16, 18, 44, 0.78)";
        ctx.beginPath();
        ctx.roundRect(n.sx - textW / 2 - padX, labelY - padY, textW + padX * 2, fontSize + padY * 2, 5);
        ctx.fill();

        ctx.fillStyle = "#eef0ff";
        ctx.fillText(n.label, n.sx, labelY);
      } else {
        ctx.fillStyle = "rgba(12, 14, 36, 0.85)";
        ctx.fillText(n.label, n.sx + 1, labelY + 1);
        ctx.fillStyle = "#f4f0ff";
        ctx.fillText(n.label, n.sx, labelY);
      }
    }

    ctx.restore();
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
