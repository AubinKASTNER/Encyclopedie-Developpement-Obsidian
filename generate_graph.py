#!/usr/bin/env python3
"""
Générateur du graphe interactif de l'Encyclopédie du Développement.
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
    "00 - Sommaire": "#ffe082",
    "01 - C♯": "#ff6a00",
    "02 - VB.NET": "#ff9e2c",
    "03 - C++": "#ff3b5c",
    "04 - Python": "#ffb800",
    "05 - PHP": "#e040fb",
    "06 - JavaScript": "#ffd60a",
    "07 - HTML & CSS": "#ff5722",
    "08 - SQL & Bases de Données": "#00d2ff",
    "09 - Rust": "#ff4d00",
    "10 - TypeScript": "#3b82f6",
    "11 - Go": "#22d3ee",
    "12 - JSON": "#a3e635",
    "13 - YAML": "#f472b6",
    "14 - XML": "#fb923c",
    "15 - Diagrammes et Modélisation": "#c084fc",
    "16 - OS": "#10b981",
    "17 - Docker": "#38bdf8",
    "18 - Apache": "#f43f5e",
    "19 - Git": "#fb7185",
}

DEFAULT_COLOR = "#ff8a3d"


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
    # Fallback: first non-empty paragraph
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
            raw = m.group(1)
            # Handle escaped pipe in markdown tables: [[target\|alias]]
            raw = raw.replace("\\|", "|")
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

        # First H1 title
        h1_match = re.search(r"^#\s+(.+)$", body, re.M)
        title = clean_markdown(h1_match.group(1)) if h1_match else stem
        # Short display label for the canvas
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

    # 1. Add note nodes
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

    # 2. Add note-to-note wikilink edges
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
            # Keep strongest kind if duplicate ('body' > 'nav')
            pair = (src, dst)
            if (src, dst, "body") in edge_dedup:
                continue
            if kind == "nav" and (src, dst, "nav") in edge_dedup:
                continue
            edge_dedup.add((src, dst, kind))
            edges.append({"source": src, "target": dst, "kind": kind})

    # 3. Build Tag nodes (colored by dominant chapter of notes using that tag)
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

    # 4. Build Projet BTS nodes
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
<title>Encyclopédie du Développement — Graphe de Connaissances</title>
<style>
  :root {
    --bg: #020205;
    --panel: rgba(10, 11, 18, 0.78);
    --panel-strong: rgba(12, 13, 22, 0.92);
    --border: rgba(255, 255, 255, 0.11);
    --border-hover: rgba(255, 165, 60, 0.45);
    --text: #f3f4f8;
    --muted: #9aa0b4;
    --accent: #ff7a18;
    --accent2: #ffb800;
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
    max-width: 340px;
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
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.55);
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
    background: radial-gradient(circle, #fff 0%, #ff8a00 55%, #ff3b00 100%);
    box-shadow: 0 0 12px #ff7a18, 0 0 24px #ff3b00;
    flex-shrink: 0;
  }
  .brand-stats {
    margin-top: 4px;
    font-size: 11.5px;
    color: var(--muted);
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .brand-stats b { color: #e2e6f3; font-weight: 600; }

  /* Search box */
  .search-wrap {
    position: relative;
  }
  .search-input {
    width: 100%;
    background: var(--panel);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px 38px 10px 14px;
    color: var(--text);
    font-size: 13px;
    outline: none;
    transition: border-color 0.2s, box-shadow 0.2s;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
  }
  .search-input:focus {
    border-color: var(--border-hover);
    box-shadow: 0 0 0 3px rgba(255, 122, 24, 0.16), 0 8px 28px rgba(0, 0, 0, 0.6);
  }
  .search-input::placeholder { color: #757c94; }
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
    box-shadow: 0 18px 48px rgba(0, 0, 0, 0.75);
    z-index: 40;
  }
  .search-results.open { display: block; }
  .search-item {
    display: flex;
    align-items: center;
    gap: 9px;
    padding: 8px 12px;
    cursor: pointer;
    border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    font-size: 12.5px;
  }
  .search-item:hover, .search-item.active {
    background: rgba(255, 122, 24, 0.16);
  }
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
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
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
    background: linear-gradient(135deg, rgba(255, 106, 0, 0.34), rgba(255, 184, 0, 0.22));
    color: #fff;
    box-shadow: inset 0 0 0 1px rgba(255, 154, 60, 0.45);
  }

  /* Collapsible Legend (bottom-left) */
  .legend-wrap {
    position: fixed;
    bottom: 16px;
    left: 16px;
    z-index: 20;
    max-width: 340px;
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
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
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
    box-shadow: 0 16px 48px rgba(0, 0, 0, 0.7);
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
    color: #d8dcec;
    border: 1px solid transparent;
    transition: all 0.15s;
  }
  .legend-chip:hover { background: rgba(255, 255, 255, 0.06); }
  .legend-chip.active {
    background: rgba(255, 255, 255, 0.12);
    border-color: rgba(255, 255, 255, 0.25);
    color: #fff;
  }
  .legend-chip.dim { opacity: 0.35; }
  .legend-dot {
    width: 9px; height: 9px; border-radius: 50%; flex-shrink: 0;
  }
  .legend-count {
    margin-left: auto;
    font-size: 10px;
    color: var(--muted);
  }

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
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
  }
  .ctrl-btn:hover {
    border-color: var(--border-hover);
    background: rgba(25, 27, 42, 0.9);
  }
  .ctrl-btn.active {
    border-color: var(--accent);
    color: var(--accent2);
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
    box-shadow: 0 18px 50px rgba(0, 0, 0, 0.78);
  }
  .settings-panel.open { display: block; }
  .settings-title {
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    color: var(--muted);
    margin-bottom: 10px;
  }
  .setting-row {
    margin-bottom: 11px;
  }
  .setting-row label {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: #d8dcec;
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
    color: #d8dcec;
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
    box-shadow: 0 24px 64px rgba(0, 0, 0, 0.8);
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
  .inspector-actions {
    display: flex;
    gap: 8px;
    margin-top: 2px;
  }
  .btn-primary {
    flex: 1;
    background: linear-gradient(135deg, #ff6a00, #ffb800);
    color: #0b0b10;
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
  .btn-primary:hover { filter: brightness(1.1); }
  .btn-secondary {
    background: rgba(255, 255, 255, 0.07);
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
    color: #d6daea;
    background: rgba(255, 255, 255, 0.04);
    border-left: 2px solid var(--accent);
    padding: 9px 11px;
    border-radius: 0 8px 8px 0;
  }
  .pill-list {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
  }
  .pill {
    font-size: 11px;
    padding: 4px 8px;
    border-radius: 7px;
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.09);
    color: #e2e6f5;
    cursor: pointer;
    transition: all 0.14s;
  }
  .pill:hover {
    background: rgba(255, 122, 24, 0.22);
    border-color: rgba(255, 154, 60, 0.45);
  }
  .heading-list {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 4px;
    font-size: 12px;
    color: #c8cde0;
  }
  .heading-list li::before {
    content: "› ";
    color: var(--accent2);
    font-weight: 700;
  }
  .neighbor-list {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .neighbor-item {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 9px;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.04);
    cursor: pointer;
    font-size: 12px;
    color: #e4e8f7;
    transition: background 0.14s;
  }
  .neighbor-item:hover { background: rgba(255, 122, 24, 0.18); }

  /* Subtle toast */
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
  ::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.16); border-radius: 3px; }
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
  <button id="btn-zoom-in" class="ctrl-btn" title="Zoom +">+</button>
  <button id="btn-zoom-out" class="ctrl-btn" title="Zoom -">−</button>
  <button id="btn-pause" class="ctrl-btn" title="Mettre en pause / reprendre la physique">⏸</button>
  <button id="btn-screenshot" class="ctrl-btn" title="Exporter en image PNG">📷</button>
  <button id="btn-settings" class="ctrl-btn" title="Réglages visuels & physique">⚙</button>
</div>

<!-- Settings Popover -->
<div id="settings-panel" class="settings-panel">
  <div class="settings-title">Rendu & Physique</div>
  <div class="setting-row">
    <label><span>Intensité Glow</span><span id="val-glow">1.25</span></label>
    <input id="rng-glow" type="range" min="0.4" max="2.4" step="0.05" value="1.25" />
  </div>
  <div class="setting-row">
    <label><span>Opacité des liens</span><span id="val-edge">0.20</span></label>
    <input id="rng-edge" type="range" min="0.04" max="0.55" step="0.02" value="0.20" />
  </div>
  <div class="setting-row">
    <label><span>Répulsion</span><span id="val-repel">1.0</span></label>
    <input id="rng-repel" type="range" min="0.4" max="2.2" step="0.1" value="1.0" />
  </div>
  <label class="setting-check">
    <span>Liens de barre de nav</span>
    <input id="chk-nav" type="checkbox" />
  </label>
  <label class="setting-check">
    <span>Afficher les labels clés</span>
    <input id="chk-labels" type="checkbox" checked />
  </label>
  <label class="setting-check">
    <span>Liens courbés (organique)</span>
    <input id="chk-curved" type="checkbox" checked />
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
    glow: 1.25,
    edgeAlpha: 0.20,
    repelScale: 1.0,
    showNavLinks: false,
    showKeyLabels: true,
    curvedEdges: true,
    paused: false,
    activeChapter: null,
  };

  // ---------- Camera ----------
  const cam = {
    x: 0, y: 0, z: 0.65,
    tx: 0, ty: 0, tz: 0.65,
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

  // ---------- Pre-rendered Glow Sprites (for 60 FPS additive bloom) ----------
  const spriteCache = new Map();
  function hexToRgb(hex) {
    const h = hex.replace("#", "");
    const n = parseInt(h.length === 3 ? h.split("").map(c => c + c).join("") : h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }

  function getGlowSprite(color) {
    if (spriteCache.has(color)) return spriteCache.get(color);
    const size = 64;
    const c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    const g = c.getContext("2d");
    const [r, gr, b] = hexToRgb(color);
    const rad = size / 2;
    const grad = g.createRadialGradient(rad, rad, 0, rad, rad, rad);
    grad.addColorStop(0.0, `rgba(255, 250, 240, 1)`);
    grad.addColorStop(0.14, `rgba(${Math.min(255, r + 60)}, ${Math.min(255, gr + 60)}, ${Math.min(255, b + 60)}, 0.92)`);
    grad.addColorStop(0.32, `rgba(${r}, ${gr}, ${b}, 0.52)`);
    grad.addColorStop(0.62, `rgba(${r}, ${gr}, ${b}, 0.14)`);
    grad.addColorStop(1.0, `rgba(${r}, ${gr}, ${b}, 0.0)`);
    g.fillStyle = grad;
    g.fillRect(0, 0, size, size);
    spriteCache.set(color, c);
    return c;
  }

  // ---------- Active Graph Subsets ----------
  let activeNodes = [];
  let activeEdges = [];
  let nodeById = new Map();
  let adjMap = new Map();
  let chapterAnchors = new Map();

  // Assign chapter anchors on a golden-angle spiral so clusters form a balanced cosmic sphere
  function computeChapterAnchors() {
    chapterAnchors.clear();
    const chaps = GRAPH_DATA.chapters;
    const golden = Math.PI * (3 - Math.sqrt(5));
    chaps.forEach((ch, idx) => {
      if (ch.id === "00 - Sommaire") {
        chapterAnchors.set(ch.id, { x: 0, y: 0 });
        return;
      }
      const k = idx;
      const radius = 150 + Math.sqrt(k) * 145;
      const angle = k * golden;
      chapterAnchors.set(ch.id, {
        x: Math.cos(angle) * radius,
        y: Math.sin(angle) * radius,
      });
    });
  }
  computeChapterAnchors();

  // Keep positions persistent across mode switches
  const savedPos = new Map();

  function rebuildActiveGraph(runWarmup = true) {
    // Save existing positions
    for (const n of activeNodes) {
      savedPos.set(n.id, { x: n.x, y: n.y });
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
      const anchor = chapterAnchors.get(raw.chapter) || { x: 0, y: 0 };
      const prev = savedPos.get(raw.id);
      const jitter = raw.type === "index" ? 20 : raw.type === "note" ? 95 : 145;
      const angle = Math.random() * Math.PI * 2;
      const dist = Math.random() * jitter;

      const node = {
        ...raw,
        x: prev ? prev.x : anchor.x + Math.cos(angle) * dist,
        y: prev ? prev.y : anchor.y + Math.sin(angle) * dist,
        vx: 0,
        vy: 0,
        degree: 0,
        radius: 4,
        rgb: hexToRgb(raw.color),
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
      activeEdges.push({
        source: s,
        target: t,
        kind: e.kind,
        curve: ((s.id.length * 13 + t.id.length * 7) % 11 - 5) * 0.035,
      });
    }

    // Compute radii based on type & degree
    for (const n of activeNodes) {
      if (n.type === "index") {
        n.radius = 6.5 + Math.min(7, Math.sqrt(n.degree) * 1.15);
      } else if (n.type === "note") {
        n.radius = 3.8 + Math.min(5.5, Math.sqrt(n.degree) * 0.85);
      } else if (n.type === "project") {
        n.radius = 4.2 + Math.min(4.5, Math.sqrt(n.degree) * 0.9);
      } else {
        // tag
        n.radius = 2.2 + Math.min(3.8, Math.sqrt(n.degree) * 0.72);
      }
    }

    updateStatsBar();

    if (runWarmup) {
      simAlpha = 1.0;
      const steps = activeNodes.length > 500 ? 95 : 130;
      for (let i = 0; i < steps; i++) {
        stepPhysics(true);
      }
      simAlpha = 0.28;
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

  // ---------- Barnes-Hut Quadtree for fast O(N log N) repulsion ----------
  class QuadNode {
    constructor(x, y, size) {
      this.x = x;
      this.y = y;
      this.size = size;
      this.mass = 0;
      this.cx = 0;
      this.cy = 0;
      this.body = null;
      this.children = null;
    }
    insert(b, depth = 0) {
      if (this.mass === 0) {
        this.body = b;
        this.mass = 1;
        this.cx = b.x;
        this.cy = b.y;
        return;
      }
      if (depth > 16) {
        const m = this.mass + 1;
        this.cx = (this.cx * this.mass + b.x) / m;
        this.cy = (this.cy * this.mass + b.y) / m;
        this.mass = m;
        return;
      }
      if (!this.children) {
        const hs = this.size * 0.5;
        this.children = [
          new QuadNode(this.x, this.y, hs),
          new QuadNode(this.x + hs, this.y, hs),
          new QuadNode(this.x, this.y + hs, hs),
          new QuadNode(this.x + hs, this.y + hs, hs),
        ];
        const old = this.body;
        this.body = null;
        this._insertChild(old, depth + 1);
      }
      this._insertChild(b, depth + 1);
      const m = this.mass + 1;
      this.cx = (this.cx * this.mass + b.x) / m;
      this.cy = (this.cy * this.mass + b.y) / m;
      this.mass = m;
    }
    _insertChild(b, depth) {
      const hs = this.size * 0.5;
      const idx = (b.x >= this.x + hs ? 1 : 0) + (b.y >= this.y + hs ? 2 : 0);
      this.children[idx].insert(b, depth);
    }
    applyForce(b, strength, theta) {
      if (this.mass === 0 || this.body === b) return;
      let dx = this.cx - b.x;
      let dy = this.cy - b.y;
      let distSq = dx * dx + dy * dy + 28;
      if (!this.children || (this.size * this.size) / distSq < theta * theta) {
        const invDist = 1 / Math.sqrt(distSq);
        const f = (strength * this.mass) / distSq;
        b.vx -= dx * invDist * f;
        b.vy -= dy * invDist * f;
      } else {
        for (let i = 0; i < 4; i++) {
          this.children[i].applyForce(b, strength, theta);
        }
      }
    }
  }

  let simAlpha = 1.0;

  function stepPhysics(isWarmup = false) {
    const N = activeNodes.length;
    if (N === 0) return;

    // Bounding box for quadtree
    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    for (let i = 0; i < N; i++) {
      const n = activeNodes[i];
      if (n.x < minX) minX = n.x;
      if (n.y < minY) minY = n.y;
      if (n.x > maxX) maxX = n.x;
      if (n.y > maxY) maxY = n.y;
    }
    const size = Math.max(maxX - minX, maxY - minY, 100) + 40;
    const qt = new QuadNode(minX - 20, minY - 20, size);
    for (let i = 0; i < N; i++) qt.insert(activeNodes[i]);

    const repelBase = (activeNodes.length > 500 ? 1150 : 1650) * config.repelScale;
    const alpha = isWarmup ? Math.max(0.35, simAlpha) : simAlpha;

    // 1. Repulsion + Center & Chapter Gravity
    for (let i = 0; i < N; i++) {
      const n = activeNodes[i];
      const rFactor = n.type === "index" ? 1.5 : n.type === "tag" ? 0.72 : 1.0;
      qt.applyForce(n, repelBase * rFactor * alpha, 0.78);

      // Gentle pull toward chapter anchor so clusters stay beautifully grouped like a nebula
      const anc = chapterAnchors.get(n.chapter);
      if (anc) {
        const pull = (n.type === "index" ? 0.022 : n.type === "note" ? 0.014 : 0.008) * alpha;
        n.vx += (anc.x - n.x) * pull;
        n.vy += (anc.y - n.y) * pull;
      }

      // Soft global gravity toward origin
      n.vx -= n.x * 0.0035 * alpha;
      n.vy -= n.y * 0.0035 * alpha;
    }

    // 2. Link Springs
    for (let i = 0; i < activeEdges.length; i++) {
      const e = activeEdges[i];
      const s = e.source;
      const t = e.target;
      let dx = t.x - s.x;
      let dy = t.y - s.y;
      let dist = Math.sqrt(dx * dx + dy * dy) || 0.01;

      let targetDist = 68;
      let k = 0.045;
      if (e.kind === "tag") {
        targetDist = 42;
        k = 0.032;
      } else if (e.kind === "project") {
        targetDist = 75;
        k = 0.026;
      } else if (e.kind === "nav") {
        targetDist = 110;
        k = 0.008;
      } else if (s.chapter === t.chapter) {
        targetDist = 52;
        k = 0.065;
      }

      const force = (dist - targetDist) * k * alpha;
      const fx = (dx / dist) * force;
      const fy = (dy / dist) * force;
      s.vx += fx;
      s.vy += fy;
      t.vx -= fx;
      t.vy -= fy;
    }

    // 3. Integrate velocities with damping
    const damping = isWarmup ? 0.80 : 0.84;
    for (let i = 0; i < N; i++) {
      const n = activeNodes[i];
      if (n === draggedNode) {
        n.vx = 0;
        n.vy = 0;
        continue;
      }
      n.vx *= damping;
      n.vy *= damping;
      const speed = Math.hypot(n.vx, n.vy);
      if (speed > 26) {
        n.vx = (n.vx / speed) * 26;
        n.vy = (n.vy / speed) * 26;
      }
      n.x += n.vx;
      n.y += n.vy;
    }

    simAlpha = Math.max(0.012, simAlpha * 0.992);
  }

  // ---------- Interaction State ----------
  let hoveredNode = null;
  let selectedNode = null;
  let draggedNode = null;
  let isPanning = false;
  let panStart = { x: 0, y: 0, cx: 0, cy: 0 };
  let pointerDownPos = { x: 0, y: 0 };

  function screenToWorld(sx, sy) {
    return {
      x: (sx - W / 2) / cam.z + cam.x,
      y: (sy - H / 2) / cam.z + cam.y,
    };
  }

  function findNodeAt(sx, sy) {
    const p = screenToWorld(sx, sy);
    let best = null;
    let bestDist = Infinity;
    const hitPad = 8 / cam.z;
    for (let i = activeNodes.length - 1; i >= 0; i--) {
      const n = activeNodes[i];
      const dx = n.x - p.x;
      const dy = n.y - p.y;
      const d = Math.hypot(dx, dy);
      if (d < n.radius + hitPad && d < bestDist) {
        best = n;
        bestDist = d;
      }
    }
    return best;
  }

  canvas.addEventListener("mousedown", (e) => {
    if (e.button !== 0) return;
    pointerDownPos = { x: e.clientX, y: e.clientY };
    const hit = findNodeAt(e.clientX, e.clientY);
    if (hit) {
      draggedNode = hit;
      simAlpha = Math.max(simAlpha, 0.25);
      canvas.classList.add("dragging");
    } else {
      isPanning = true;
      panStart = { x: e.clientX, y: e.clientY, cx: cam.tx, cy: cam.ty };
      canvas.classList.add("dragging");
    }
  });

  window.addEventListener("mousemove", (e) => {
    if (draggedNode) {
      const p = screenToWorld(e.clientX, e.clientY);
      draggedNode.x = p.x;
      draggedNode.y = p.y;
      simAlpha = Math.max(simAlpha, 0.18);
      return;
    }
    if (isPanning) {
      const dx = (e.clientX - panStart.x) / cam.z;
      const dy = (e.clientY - panStart.y) / cam.z;
      cam.tx = panStart.cx - dx;
      cam.ty = panStart.cy - dy;
      cam.x = cam.tx;
      cam.y = cam.ty;
      return;
    }
    const hit = findNodeAt(e.clientX, e.clientY);
    hoveredNode = hit;
    canvas.classList.toggle("pointer", !!hit);
  });

  window.addEventListener("mouseup", (e) => {
    const moved = Math.hypot(e.clientX - pointerDownPos.x, e.clientY - pointerDownPos.y);
    if (draggedNode) {
      if (moved < 5) selectNode(draggedNode);
      draggedNode = null;
    } else if (isPanning && moved < 5) {
      // Clicked empty space -> close selection if clicking canvas directly
      if (e.target === canvas) {
        selectNode(null);
      }
    }
    isPanning = false;
    canvas.classList.remove("dragging");
  });

  canvas.addEventListener("wheel", (e) => {
    e.preventDefault();
    const factor = e.deltaY < 0 ? 1.14 : 1 / 1.14;
    const before = screenToWorld(e.clientX, e.clientY);
    cam.tz = Math.max(0.14, Math.min(5.0, cam.tz * factor));
    cam.z = cam.tz;
    const after = screenToWorld(e.clientX, e.clientY);
    cam.tx += before.x - after.x;
    cam.ty += before.y - after.y;
    cam.x = cam.tx;
    cam.y = cam.ty;
  }, { passive: false });

  function fitToScreen(animate = true) {
    if (!activeNodes.length) return;
    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    for (const n of activeNodes) {
      if (config.activeChapter && n.chapter !== config.activeChapter) continue;
      if (n.x < minX) minX = n.x;
      if (n.y < minY) minY = n.y;
      if (n.x > maxX) maxX = n.x;
      if (n.y > maxY) maxY = n.y;
    }
    if (!isFinite(minX)) return;
    const cx = (minX + maxX) / 2;
    const cy = (minY + maxY) / 2;
    const spanX = Math.max(maxX - minX, 200) + 180;
    const spanY = Math.max(maxY - minY, 200) + 180;
    const z = Math.min(W / spanX, H / spanY, 1.5);
    cam.tx = cx;
    cam.ty = cy;
    cam.tz = Math.max(0.18, z);
    if (!animate) {
      cam.x = cam.tx;
      cam.y = cam.ty;
      cam.z = cam.tz;
    }
  }

  function flyToNode(node) {
    if (!node) return;
    cam.tx = node.x;
    cam.ty = node.y;
    cam.tz = Math.max(cam.tz, 1.35);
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

    inspBadge.innerHTML = `<span style="width:8px;height:8px;border-radius:50%;background:${node.color};box-shadow:0 0 8px ${node.color};display:inline-block;"></span> ${typeLabel} · ${node.chapter.replace(/^\d+\s*-\s*/, "")}`;
    inspTitle.textContent = node.title;

    // Action buttons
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

    // Body content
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

    // Connected notes
    const neighbors = Array.from(adjMap.get(node.id) || [])
      .map(id => nodeById.get(id))
      .filter(Boolean)
      .sort((a, b) => (a.type === "tag" ? 1 : 0) - (b.type === "tag" ? 1 : 0) || b.degree - a.degree);

    if (neighbors.length) {
      const shown = neighbors.slice(0, 35);
      html += `<div><div class="sec-label">Connexions (${neighbors.length})</div><div class="neighbor-list">${shown.map(nb => `
        <div class="neighbor-item" data-jump="${escapeAttr(nb.id)}">
          <span class="search-item-dot" style="background:${nb.color};box-shadow:0 0 8px ${nb.color};"></span>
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
    if (!q) {
      searchResults.classList.remove("open");
      return;
    }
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
        <span class="search-item-dot" style="background:${m.color};box-shadow:0 0 8px ${m.color};"></span>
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
        <span class="legend-dot" style="background:${ch.color};box-shadow:0 0 8px ${ch.color};"></span>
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
  document.getElementById("btn-zoom-in").onclick = () => { cam.tz = Math.min(5, cam.tz * 1.3); };
  document.getElementById("btn-zoom-out").onclick = () => { cam.tz = Math.max(0.14, cam.tz / 1.3); };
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
    link.download = "graphe-encyclopedie.png";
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
  document.getElementById("chk-curved").onchange = (e) => {
    config.curvedEdges = e.target.checked;
  };

  // Keyboard shortcuts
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

  // ---------- Render Loop (Obsidian 2.0 Cosmic Glow) ----------
  function render() {
    requestAnimationFrame(render);

    // Smooth camera interpolation
    cam.x += (cam.tx - cam.x) * 0.14;
    cam.y += (cam.ty - cam.y) * 0.14;
    cam.z += (cam.tz - cam.z) * 0.14;

    if (!config.paused && simAlpha > 0.013) {
      stepPhysics(false);
    }

    ctx.save();
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);

    // Deep pitch-black cosmic background with very subtle warm core vignette
    ctx.globalCompositeOperation = "source-over";
    ctx.fillStyle = "#020205";
    ctx.fillRect(0, 0, W, H);

    const bgGrad = ctx.createRadialGradient(W / 2, H / 2, 10, W / 2, H / 2, Math.max(W, H) * 0.62);
    bgGrad.addColorStop(0, "rgba(28, 12, 6, 0.22)");
    bgGrad.addColorStop(0.55, "rgba(8, 8, 18, 0.10)");
    bgGrad.addColorStop(1, "rgba(0, 0, 0, 0)");
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, W, H);

    // Camera transform
    ctx.translate(W / 2, H / 2);
    ctx.scale(cam.z, cam.z);
    ctx.translate(-cam.x, -cam.y);

    const focusNode = hoveredNode || selectedNode;
    const focusSet = focusNode ? adjMap.get(focusNode.id) : null;

    const isHighlighted = (n) => {
      if (focusNode) return n === focusNode || (focusSet && focusSet.has(n.id));
      if (config.activeChapter) return n.chapter === config.activeChapter;
      return true;
    };

    // 1. Draw Edges with Additive Blending ("lighter") -> creates the fiery glowing filaments!
    ctx.globalCompositeOperation = "lighter";
    ctx.lineCap = "round";

    for (let i = 0; i < activeEdges.length; i++) {
      const e = activeEdges[i];
      const s = e.source;
      const t = e.target;

      let alpha = config.edgeAlpha;
      let width = e.kind === "body" ? 1.05 : 0.7;

      if (focusNode) {
        const direct = s === focusNode || t === focusNode;
        if (direct) {
          alpha = Math.min(0.95, config.edgeAlpha * 3.4);
          width = 1.8 / Math.sqrt(cam.z);
        } else {
          alpha = 0.015;
          width = 0.5;
        }
      } else if (config.activeChapter) {
        const inChap = s.chapter === config.activeChapter && t.chapter === config.activeChapter;
        const touchChap = s.chapter === config.activeChapter || t.chapter === config.activeChapter;
        alpha = inChap ? Math.min(0.65, config.edgeAlpha * 2.0) : touchChap ? config.edgeAlpha * 0.45 : 0.014;
      }

      if (alpha < 0.01) continue;

      const [r, g, b] = s.rgb;
      ctx.strokeStyle = `rgba(${r}, ${g}, ${b}, ${alpha})`;
      ctx.lineWidth = width;

      ctx.beginPath();
      ctx.moveTo(s.x, s.y);
      if (config.curvedEdges && e.curve !== 0) {
        const mx = (s.x + t.x) * 0.5 - (t.y - s.y) * e.curve;
        const my = (s.y + t.y) * 0.5 + (t.x - s.x) * e.curve;
        ctx.quadraticCurveTo(mx, my, t.x, t.y);
      } else {
        ctx.lineTo(t.x, t.y);
      }
      ctx.stroke();
    }

    // 2. Draw Glowing Node Halos with Additive Blending
    for (let i = 0; i < activeNodes.length; i++) {
      const n = activeNodes[i];
      const hi = isHighlighted(n);
      const sprite = getGlowSprite(n.color);
      const glowMult = (n.type === "index" ? 4.8 : n.type === "note" ? 4.0 : 3.4) * config.glow;
      const r = n.radius * glowMult;

      ctx.globalAlpha = hi ? (focusNode && n === focusNode ? 1.0 : 0.85) : 0.10;
      ctx.drawImage(sprite, n.x - r, n.y - r, r * 2, r * 2);
    }

    // 3. Draw Crisp Node Cores (normal blending)
    ctx.globalCompositeOperation = "source-over";
    for (let i = 0; i < activeNodes.length; i++) {
      const n = activeNodes[i];
      const hi = isHighlighted(n);
      ctx.globalAlpha = hi ? 0.96 : 0.14;
      ctx.fillStyle = n === focusNode ? "#ffffff" : n.color;

      ctx.beginPath();
      if (n.type === "project") {
        // Diamond shape for BTS Projects
        const r = n.radius * 0.95;
        ctx.moveTo(n.x, n.y - r);
        ctx.lineTo(n.x + r, n.y);
        ctx.lineTo(n.x, n.y + r);
        ctx.lineTo(n.x - r, n.y);
        ctx.closePath();
      } else {
        ctx.arc(n.x, n.y, n.radius * 0.62, 0, Math.PI * 2);
      }
      ctx.fill();

      if (n === selectedNode || n === hoveredNode) {
        ctx.globalAlpha = 0.95;
        ctx.strokeStyle = "#ffffff";
        ctx.lineWidth = 1.6 / cam.z;
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.radius + 3.5 / cam.z, 0, Math.PI * 2);
        ctx.stroke();
      }
    }

    // 4. Draw Crisp Labels (indexes when zoomed out, notes when zoomed in, or focused neighborhood)
    ctx.globalAlpha = 1;
    ctx.textAlign = "center";
    ctx.textBaseline = "top";

    for (let i = 0; i < activeNodes.length; i++) {
      const n = activeNodes[i];
      const isFocused = focusNode && (n === focusNode || (focusSet && focusSet.has(n.id)));
      if (focusNode && !isFocused) continue;

      const showByZoom =
        (n.type === "index" && config.showKeyLabels && cam.z > 0.36) ||
        (n.type === "note" && cam.z > 1.55) ||
        (n.type === "project" && cam.z > 1.75) ||
        (n.type === "tag" && cam.z > 2.35);

      if (!isFocused && !showByZoom) continue;
      if (config.activeChapter && n.chapter !== config.activeChapter && !isFocused) continue;

      const fontSize = Math.max(9.5, Math.min(14, (n.type === "index" ? 13 : 11) / Math.pow(cam.z, 0.35)));
      ctx.font = `${n.type === "index" || n === focusNode ? "700" : "500"} ${fontSize}px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`;

      const labelY = n.y + n.radius + 4 / cam.z;
      ctx.fillStyle = "rgba(2, 2, 5, 0.78)";
      ctx.fillText(n.label, n.x + 1 / cam.z, labelY + 1 / cam.z);

      ctx.fillStyle = n === focusNode ? "#ffffff" : n.type === "index" ? "#fff4e0" : "#e2e6f5";
      ctx.fillText(n.label, n.x, labelY);
    }

    ctx.restore();
  }

  // Init & Start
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
    # Escape </script> just in case a note summary contains it
    json_str = json_str.replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__GRAPH_DATA_JSON__", json_str)
    with open(OUTPUT_HTML, "w", encoding="utf-8") as fp:
        fp.write(html)
    print(f"Graphe généré avec succès : {OUTPUT_HTML}")
    print(
        f"Stats : {data['stats']['notes']} fiches, "
        f"{data['stats']['tags']} tags, "
        f"{data['stats']['projects']} projets BTS, "
        f"{data['stats']['edges']} liens, "
        f"{data['stats']['chapters']} chapitres."
    )


if __name__ == "__main__":
    main()
