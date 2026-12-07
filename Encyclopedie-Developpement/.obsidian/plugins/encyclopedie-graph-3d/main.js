"use strict";

const { Plugin, ItemView, Notice } = require("obsidian");

const VIEW_TYPE = "encyclopedie-graph-3d-view";

const CHAPTER_COLORS = {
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
};

const VIVID_FALLBACK_PALETTE = [
  "#3b82f6", "#a855f7", "#a3ff12", "#ff5400",
  "#00bbf9", "#ff4d8d", "#ffd43b", "#00ff88",
  "#d946ef", "#00f5d4", "#ff2a6d", "#ff9f1c",
];

function getChapterColor(chapter) {
  if (CHAPTER_COLORS[chapter]) return CHAPTER_COLORS[chapter];
  let hash = 0;
  for (let i = 0; i < chapter.length; i++) hash = ((hash << 5) - hash + chapter.charCodeAt(i)) | 0;
  return VIVID_FALLBACK_PALETTE[Math.abs(hash) % VIVID_FALLBACK_PALETTE.length];
}

function hexToRgb(hex) {
  const h = hex.replace("#", "");
  const n = parseInt(h.length === 3 ? h.split("").map(c => c + c).join("") : h, 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  }[c]));
}

function buildVaultGraphData(app) {
  const files = app.vault.getMarkdownFiles().slice().sort((a, b) => a.path.localeCompare(b.path));
  const resolved = app.metadataCache.resolvedLinks || {};

  const nodes = [];
  const edges = [];
  const edgeDedup = new Set();
  const pathToId = new Map();
  const chapCounts = new Map();
  const tagNotes = new Map();
  const tagChapCounts = new Map();
  const projNotes = new Map();
  const projChapCounts = new Map();

  for (const file of files) {
    const relPath = file.path;
    const stem = file.basename;
    const parts = relPath.split("/");
    // Utilise le sous-dossier (langage/outil : Python, C♯, Docker...) s'il existe, sinon le dossier racine
    const chapter = parts.length >= 3 ? parts[1] : parts.length === 2 ? parts[0] : "Racine";
    const id = `note:${stem}`;
    pathToId.set(relPath, id);

    chapCounts.set(chapter, (chapCounts.get(chapter) || 0) + 1);

    const cache = app.metadataCache.getFileCache(file) || {};
    const fm = cache.frontmatter || {};
    const headingsAll = cache.headings || [];
    const h1 = headingsAll.find(h => h.level === 1);
    const title = h1 ? h1.heading : stem;
    const shortLabel = stem.replace(/^\d+\s*-\s*/, "").trim() || stem;
    const headings = headingsAll.filter(h => h.level === 2).map(h => h.heading).slice(0, 12);

    let tags = [];
    if (Array.isArray(fm.tags)) tags = fm.tags.map(t => String(t).trim().replace(/^#/, "")).filter(Boolean);
    else if (typeof fm.tags === "string") tags = fm.tags.split(/[,\s]+/).map(t => t.trim().replace(/^#/, "")).filter(Boolean);

    let projets = [];
    if (Array.isArray(fm.projets_bts)) projets = fm.projets_bts.map(p => String(p).trim()).filter(Boolean);
    else if (typeof fm.projets_bts === "string") projets = [fm.projets_bts.trim()].filter(Boolean);

    const isIndex = stem.startsWith("00 -");
    const color = getChapterColor(chapter);

    nodes.push({
      id,
      label: shortLabel,
      title,
      type: isIndex ? "index" : "note",
      chapter,
      color,
      langage: fm.langage ? String(fm.langage) : "",
      categorie: fm.categorie ? String(fm.categorie) : "",
      niveau: fm.niveau ? String(fm.niveau) : "",
      relPath,
      file,
      headings,
      tags,
      projets,
    });

    for (const t of tags) {
      const tn = t.toLowerCase();
      if (!tagNotes.has(tn)) { tagNotes.set(tn, []); tagChapCounts.set(tn, new Map()); }
      tagNotes.get(tn).push(id);
      const cm = tagChapCounts.get(tn);
      cm.set(chapter, (cm.get(chapter) || 0) + 1);
    }

    for (const p of projets) {
      if (!projNotes.has(p)) { projNotes.set(p, []); projChapCounts.set(p, new Map()); }
      projNotes.get(p).push(id);
      const cm = projChapCounts.get(p);
      cm.set(chapter, (cm.get(chapter) || 0) + 1);
    }
  }

  // Build wikilink edges from Obsidian's resolvedLinks cache
  for (const [srcPath, targets] of Object.entries(resolved)) {
    const srcId = pathToId.get(srcPath);
    if (!srcId || !targets) continue;
    for (const dstPath of Object.keys(targets)) {
      const dstId = pathToId.get(dstPath);
      if (!dstId || dstId === srcId) continue;

      let kind = "body";
      // Keep Accueil -> Indexes as main galactic core links; treat Accueil -> sub-fiches as nav
      if (srcId === "note:00 - Accueil" && !dstId.startsWith("note:00 -")) {
        kind = "nav";
      }
      // Cross-index nav bars (Index A -> Index B) are nav shortcuts
      if (srcId.startsWith("note:00 - Index") && dstId.startsWith("note:00 - Index")) {
        kind = "nav";
      }

      const key = `${srcId}|${dstId}`;
      if (edgeDedup.has(key)) continue;
      edgeDedup.add(key);
      edges.push({ source: srcId, target: dstId, kind });
    }
  }

  // Tags
  for (const [tn, noteIds] of Array.from(tagNotes.entries()).sort((a, b) => a[0].localeCompare(b[0]))) {
    let domChap = "Racine", best = -1;
    for (const [ch, cnt] of tagChapCounts.get(tn).entries()) {
      if (cnt > best) { best = cnt; domChap = ch; }
    }
    const tagId = `tag:${tn}`;
    nodes.push({
      id: tagId,
      label: `#${tn}`,
      title: `Tag #${tn}`,
      type: "tag",
      chapter: domChap,
      color: getChapterColor(domChap),
      langage: "",
      categorie: "Tag",
      niveau: "",
      relPath: "",
      file: null,
      headings: [],
      tags: [],
      projets: [],
    });
    for (const nid of noteIds) edges.push({ source: nid, target: tagId, kind: "tag" });
  }

  // Projets BTS
  for (const [pn, noteIds] of Array.from(projNotes.entries()).sort((a, b) => a[0].localeCompare(b[0]))) {
    let domChap = "Racine", best = -1;
    for (const [ch, cnt] of projChapCounts.get(pn).entries()) {
      if (cnt > best) { best = cnt; domChap = ch; }
    }
    const projId = `project:${pn}`;
    nodes.push({
      id: projId,
      label: pn,
      title: `Projet BTS : ${pn}`,
      type: "project",
      chapter: domChap,
      color: "#fde68a",
      langage: "",
      categorie: "Projet BTS",
      niveau: "BTS SIO",
      relPath: "",
      file: null,
      headings: [],
      tags: [],
      projets: [],
    });
    for (const nid of noteIds) edges.push({ source: nid, target: projId, kind: "project" });
  }

  const chapters = Array.from(chapCounts.entries())
    .sort((a, b) => a[0].localeCompare(b[0]))
    .map(([id, count]) => ({
      id,
      label: id.replace(/^\d+\s*-\s*/, ""),
      color: getChapterColor(id),
      count,
    }));

  return { chapters, nodes, edges };
}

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
      this.body = b; this.mass = 1;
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
    const idx = (b.x >= this.x + hs ? 1 : 0) + (b.y >= this.y + hs ? 2 : 0) + (b.z >= this.z + hs ? 4 : 0);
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
      for (let i = 0; i < 8; i++) this.children[i].applyForce(b, strength, theta);
    }
  }
}

class EncyclopedieGraph3DView extends ItemView {
  constructor(leaf) {
    super(leaf);
    this._rafId = null;
    this._resizeObserver = null;
    this._cleanupListeners = [];
  }

  getViewType() { return VIEW_TYPE; }
  getDisplayText() { return "Graphe 3D Voie Lactée"; }
  getIcon() { return "sparkles"; }

  async onOpen() {
    const container = this.contentEl;
    container.empty();
    container.addClass("eg3d-container");

    const root = container.createDiv({ cls: "eg3d-root" });
    root.innerHTML = `
      <canvas class="eg3d-canvas"></canvas>

      <div class="eg3d-hud-tl">
        <div class="eg3d-brand-card">
          <div class="eg3d-brand-title">
            <span class="eg3d-brand-dot"></span>
            <span>Encyclopédie du Développement</span>
            <span class="eg3d-tag-3d">3D</span>
          </div>
          <div class="eg3d-brand-stats"></div>
        </div>

        <div class="eg3d-search-wrap">
          <input class="eg3d-search-input" type="text" placeholder="Rechercher une fiche, #tag ou projet..." autocomplete="off" />
          <div class="eg3d-search-results"></div>
        </div>

        <div class="eg3d-mode-bar">
          <button class="eg3d-mode-btn active" data-mode="nebula">Nébuleuse</button>
          <button class="eg3d-mode-btn" data-mode="projects">Fiches & Projets</button>
          <button class="eg3d-mode-btn" data-mode="notes">Fiches seules</button>
        </div>

        <div class="eg3d-hint">Glisser : orbiter 3D · Clic droit / Shift : déplacer · Molette : zoom</div>
      </div>

      <div class="eg3d-legend-wrap">
        <div class="eg3d-legend-panel">
          <div class="eg3d-legend-head">
            <span>Chapitres (filtrer)</span>
            <button class="eg3d-legend-reset">Tout afficher</button>
          </div>
          <div class="eg3d-legend-grid"></div>
        </div>
        <button class="eg3d-legend-toggle">
          <span>✦ Chapitres</span>
          <span class="eg3d-legend-badge" style="color:var(--eg-accent2);font-size:11px;"></span>
        </button>
      </div>

      <div class="eg3d-controls">
        <button class="eg3d-ctrl-btn" data-act="refresh" title="Recharger les notes du coffre">↻ Sync</button>
        <button class="eg3d-ctrl-btn" data-act="replay" title="Rejouer la croissance">✦ Croissance</button>
        <button class="eg3d-ctrl-btn" data-act="fit" title="Centrer la vue">⌖ Centrer</button>
        <button class="eg3d-ctrl-btn active" data-act="rotate" title="Rotation 3D auto">↻</button>
        <button class="eg3d-ctrl-btn" data-act="zin" title="Zoom +">+</button>
        <button class="eg3d-ctrl-btn" data-act="zout" title="Zoom -">−</button>
        <button class="eg3d-ctrl-btn" data-act="pause" title="Pause physique">⏸</button>
        <button class="eg3d-ctrl-btn" data-act="settings" title="Réglages">⚙</button>
      </div>

      <div class="eg3d-settings">
        <div class="eg3d-settings-title">Rendu 3D & Physique</div>
        <div class="eg3d-setting-row">
          <label><span>Halo lumineux</span><span data-val="glow">0.05</span></label>
          <input data-rng="glow" type="range" min="0.0" max="1.0" step="0.05" value="0.05" />
        </div>
        <div class="eg3d-setting-row">
          <label><span>Opacité des liens</span><span data-val="edge">0.26</span></label>
          <input data-rng="edge" type="range" min="0.05" max="0.65" step="0.02" value="0.26" />
        </div>
        <div class="eg3d-setting-row">
          <label><span>Répulsion 3D</span><span data-val="repel">1.0</span></label>
          <input data-rng="repel" type="range" min="0.4" max="2.2" step="0.1" value="1.0" />
        </div>
        <label class="eg3d-setting-check">
          <span>Liens de barre de nav</span>
          <input data-chk="nav" type="checkbox" />
        </label>
        <label class="eg3d-setting-check">
          <span>Toujours afficher les index</span>
          <input data-chk="labels" type="checkbox" />
        </label>
      </div>

      <aside class="eg3d-inspector">
        <div class="eg3d-insp-head">
          <div class="eg3d-insp-top">
            <span class="eg3d-badge"></span>
            <button class="eg3d-close" title="Fermer">×</button>
          </div>
          <div class="eg3d-insp-title"></div>
          <div class="eg3d-insp-actions"></div>
        </div>
        <div class="eg3d-insp-body"></div>
      </aside>
    `;

    this._initEngine(root);
  }

  async onClose() {
    if (this._rafId) cancelAnimationFrame(this._rafId);
    if (this._resizeObserver) this._resizeObserver.disconnect();
    for (const off of this._cleanupListeners) off();
    this._cleanupListeners = [];
  }

  _initEngine(root) {
    const app = this.app;
    const canvas = root.querySelector(".eg3d-canvas");
    const ctx = canvas.getContext("2d", { alpha: false });

    const onWin = (ev, fn, opts) => {
      window.addEventListener(ev, fn, opts);
      this._cleanupListeners.push(() => window.removeEventListener(ev, fn, opts));
    };

    const config = {
      mode: "nebula",
      glow: 0.05,
      edgeAlpha: 0.26,
      repelScale: 1.0,
      showNavLinks: false,
      showKeyLabels: false,
      autoRotate: true,
      paused: false,
      activeChapter: null,
    };

    const cam = {
      yaw: 0.45, pitch: 0.52, dist: 1020, tx: 0, ty: 0, tz: 0,
      tyaw: 0.45, tpitch: 0.52, tdist: 1020, ttx: 0, tty: 0, ttz: 0,
      fov: 760,
    };

    let W = root.clientWidth || 800;
    let H = root.clientHeight || 600;
    let DPR = Math.min(window.devicePixelRatio || 1, 1.5);

    const resize = () => {
      W = Math.max(100, root.clientWidth);
      H = Math.max(100, root.clientHeight);
      DPR = Math.min(window.devicePixelRatio || 1, 1.5);
      canvas.width = Math.floor(W * DPR);
      canvas.height = Math.floor(H * DPR);
      canvas.style.width = W + "px";
      canvas.style.height = H + "px";
    };
    resize();
    this._resizeObserver = new ResizeObserver(resize);
    this._resizeObserver.observe(root);

    // Compact 32x32 sprites
    const sphereCache = new Map();
    const haloCache = new Map();
    const getSphereSprite = (color) => {
      if (sphereCache.has(color)) return sphereCache.get(color);
      const size = 32, c = document.createElement("canvas");
      c.width = size; c.height = size;
      const g = c.getContext("2d");
      const [r, gr, b] = hexToRgb(color);
      const cx = 16, cy = 16, rad = 14.4;
      const grad = g.createRadialGradient(cx - rad * 0.3, cy - rad * 0.3, 0.8, cx, cy, rad);
      grad.addColorStop(0.0, `rgba(${Math.min(255, r + 115)},${Math.min(255, gr + 115)},${Math.min(255, b + 115)},1)`);
      grad.addColorStop(0.4, `rgba(${Math.min(255, r + 25)},${Math.min(255, gr + 25)},${Math.min(255, b + 25)},1)`);
      grad.addColorStop(0.82, `rgba(${r},${gr},${b},1)`);
      grad.addColorStop(1.0, `rgba(${Math.floor(r * 0.45)},${Math.floor(gr * 0.45)},${Math.floor(b * 0.5)},0.96)`);
      g.fillStyle = grad;
      g.beginPath(); g.arc(cx, cy, rad, 0, Math.PI * 2); g.fill();
      sphereCache.set(color, c);
      return c;
    };

    const getHaloSprite = (color) => {
      if (haloCache.has(color)) return haloCache.get(color);
      const size = 32, c = document.createElement("canvas");
      c.width = size; c.height = size;
      const g = c.getContext("2d");
      const [r, gr, b] = hexToRgb(color);
      const grad = g.createRadialGradient(16, 16, 2.5, 16, 16, 16);
      grad.addColorStop(0.0, `rgba(${r},${gr},${b},0.5)`);
      grad.addColorStop(0.5, `rgba(${r},${gr},${b},0.14)`);
      grad.addColorStop(1.0, `rgba(${r},${gr},${b},0)`);
      g.fillStyle = grad; g.fillRect(0, 0, size, size);
      haloCache.set(color, c);
      return c;
    };

    const createNebulaSprite = (c1, c2) => {
      const size = 512, c = document.createElement("canvas");
      c.width = size; c.height = size;
      const g = c.getContext("2d");
      const grad = g.createRadialGradient(256, 256, 20, 256, 256, 256);
      grad.addColorStop(0.0, c1);
      grad.addColorStop(0.45, c2);
      grad.addColorStop(1.0, "rgba(0,0,0,0)");
      g.fillStyle = grad; g.fillRect(0, 0, size, size);
      return c;
    };

    const nebulaClouds = [
      { sprite: createNebulaSprite("rgba(88,60,185,0.16)", "rgba(48,35,120,0.06)"), bx: 0.28, by: 0.36, rx: 0.14, ry: 0.08, sp: 0.00018, ph: 0.0, sc: 1.15 },
      { sprite: createNebulaSprite("rgba(45,95,195,0.14)", "rgba(25,50,125,0.05)"), bx: 0.72, by: 0.62, rx: 0.13, ry: 0.09, sp: 0.00014, ph: 2.1, sc: 1.25 },
      { sprite: createNebulaSprite("rgba(155,65,175,0.11)", "rgba(75,30,115,0.04)"), bx: 0.52, by: 0.48, rx: 0.10, ry: 0.10, sp: 0.00022, ph: 4.3, sc: 1.35 },
    ];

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

    let shootingStar = null;
    let nextShootTime = performance.now() + 3500;

    let graphData = buildVaultGraphData(app);
    const chapterSpiral = new Map();
    const computeGalacticSpiral = () => {
      chapterSpiral.clear();
      const nonRoot = graphData.chapters.filter(c => c.id !== "00 - Sommaire");
      const arms = 3;
      chapterSpiral.set("00 - Sommaire", { x: 0, y: 0, z: 0 });
      nonRoot.forEach((ch, i) => {
        const arm = i % arms;
        const stepOnArm = Math.floor(i / arms);
        const t = (stepOnArm + 1) / Math.max(1, Math.ceil(nonRoot.length / arms));
        const radius = 115 + t * 340;
        const angle = (arm * Math.PI * 2) / arms + t * 2.55;
        const waveY = Math.sin(angle * 1.8 + radius * 0.009) * 68;
        chapterSpiral.set(ch.id, { x: Math.cos(angle) * radius, y: waveY, z: Math.sin(angle) * radius });
      });
    };
    computeGalacticSpiral();

    let activeNodes = [], activeEdges = [];
    let nodeById = new Map(), adjMap = new Map();
    let growthOrder = [], revealedCount = 0, isGrowing = false, growthFitted = false;
    let simAlpha = 1.0;
    let cachedFocusId = null, cachedFirstDegreeIds = null;
    const savedPos = new Map();

    const statsBar = root.querySelector(".eg3d-brand-stats");
    const updateStatsBar = () => {
      const notesCount = activeNodes.filter(n => n.type === "note" || n.type === "index").length;
      const tagsCount = activeNodes.filter(n => n.type === "tag").length;
      const projCount = activeNodes.filter(n => n.type === "project").length;
      const parts = [`<span><b>${notesCount}</b> fiches</span>`];
      if (tagsCount) parts.push(`<span><b>${tagsCount}</b> tags</span>`);
      if (projCount) parts.push(`<span><b>${projCount}</b> projets</span>`);
      parts.push(`<span><b>${activeEdges.length}</b> liens</span>`);
      statsBar.innerHTML = parts.join(" · ");
    };

    const computeGrowthOrder = () => {
      const visited = new Set(), order = [], queue = [];
      const rootNode = nodeById.get("note:00 - Accueil") || activeNodes[0];
      if (rootNode) { visited.add(rootNode.id); queue.push(rootNode); }
      const rank = t => (t === "index" ? 0 : t === "note" ? 1 : t === "project" ? 2 : 3);
      while (queue.length) {
        const cur = queue.shift();
        order.push(cur);
        const nbs = Array.from(adjMap.get(cur.id) || [])
          .map(id => nodeById.get(id))
          .filter(nb => nb && !visited.has(nb.id))
          .sort((a, b) => rank(a.type) - rank(b.type) || b.degree - a.degree);
        for (const nb of nbs) { visited.add(nb.id); nb._parent = cur; queue.push(nb); }
      }
      for (const n of activeNodes) if (!visited.has(n.id)) { visited.add(n.id); order.push(n); }
      return order;
    };

    const startGrowthAnimation = () => {
      growthOrder = computeGrowthOrder();
      for (let i = 0; i < growthOrder.length; i++) {
        const n = growthOrder[i];
        n.born = i === 0;
        n.vx = 0; n.vy = 0; n.vz = 0;
        if (i === 0) { n.x = 0; n.y = 0; n.z = 0; }
      }
      revealedCount = Math.min(1, growthOrder.length);
      isGrowing = growthOrder.length > 1;
      growthFitted = false;
      simAlpha = 1.0;
      cam.ttx = 0; cam.tty = 0; cam.ttz = 0; cam.tdist = 520;
      cam.tx = 0; cam.ty = 0; cam.tz = 0; cam.dist = 520;
    };

    const advanceGrowth = () => {
      if (!isGrowing) return;
      const batch = Math.max(2, Math.ceil(growthOrder.length / 210));
      const nextLimit = Math.min(growthOrder.length, revealedCount + batch);
      for (let i = revealedCount; i < nextLimit; i++) {
        const n = growthOrder[i];
        const p = n._parent && n._parent.born ? n._parent : { x: 0, y: 0, z: 0 };
        const sp = chapterSpiral.get(n.chapter) || { x: 0, y: 0, z: 0 };
        const theta = Math.random() * Math.PI * 2;
        const r = 16 + Math.random() * 26;
        n.x = p.x * 0.78 + sp.x * 0.22 + Math.cos(theta) * r;
        n.z = p.z * 0.78 + sp.z * 0.22 + Math.sin(theta) * r;
        n.y = p.y * 0.78 + sp.y * 0.22 + (Math.random() - 0.5) * 20;
        n.vx = (n.x - p.x) * 0.14; n.vy = (n.y - p.y) * 0.14; n.vz = (n.z - p.z) * 0.14;
        n.born = true;
      }
      revealedCount = nextLimit;
      simAlpha = Math.max(simAlpha, 0.72);
      const progress = revealedCount / Math.max(1, growthOrder.length);
      const targetDist = 460 + progress * 680;
      if (!dragMode && !selectedNode && cam.tdist < targetDist) cam.tdist = targetDist;
      if (revealedCount >= growthOrder.length) {
        isGrowing = false;
        if (!growthFitted && !selectedNode) {
          growthFitted = true;
          setTimeout(() => { if (!selectedNode && !dragMode) fitToScreen(true); }, 650);
        }
      }
    };

    const rebuildActiveGraph = (animateGrowth = true) => {
      for (const n of activeNodes) if (n.born) savedPos.set(n.id, { x: n.x, y: n.y, z: n.z });
      const allowType = t => (t === "note" || t === "index") || config.mode === "nebula" || (config.mode === "projects" && t === "project");

      activeNodes = [];
      nodeById = new Map();
      adjMap = new Map();
      cachedFocusId = null;
      cachedFirstDegreeIds = null;

      for (const raw of graphData.nodes) {
        if (!allowType(raw.type)) continue;
        const prev = savedPos.get(raw.id);
        const sp = chapterSpiral.get(raw.chapter) || { x: 0, y: 0, z: 0 };
        const theta = Math.random() * Math.PI * 2;
        const r = 20 + Math.random() * 80;
        const node = {
          ...raw,
          x: prev ? prev.x : sp.x + Math.cos(theta) * r,
          y: prev ? prev.y : sp.y + (Math.random() - 0.5) * 40,
          z: prev ? prev.z : sp.z + Math.sin(theta) * r,
          vx: 0, vy: 0, vz: 0, degree: 0, radius: 3,
          born: !animateGrowth, _parent: null,
          sx: 0, sy: 0, sz: 0, scale: 1, visible: true,
        };
        activeNodes.push(node);
        nodeById.set(node.id, node);
        adjMap.set(node.id, new Set());
      }

      activeEdges = [];
      for (const e of graphData.edges) {
        if (e.kind === "nav" && !config.showNavLinks) continue;
        const s = nodeById.get(e.source), t = nodeById.get(e.target);
        if (!s || !t) continue;
        s.degree++; t.degree++;
        adjMap.get(s.id).add(t.id); adjMap.get(t.id).add(s.id);
        activeEdges.push({ source: s, target: t, kind: e.kind });
      }

      for (const n of activeNodes) {
        if (n.type === "index") n.radius = 4.2 + Math.min(4.6, Math.sqrt(n.degree) * 0.72);
        else if (n.type === "note") n.radius = 2.4 + Math.min(3.2, Math.sqrt(n.degree) * 0.48);
        else if (n.type === "project") n.radius = 3.0 + Math.min(2.8, Math.sqrt(n.degree) * 0.5);
        else n.radius = 1.6 + Math.min(2.0, Math.sqrt(n.degree) * 0.36);
      }

      updateStatsBar();
      if (animateGrowth) startGrowthAnimation();
      else {
        for (const n of activeNodes) n.born = true;
        isGrowing = false;
        simAlpha = Math.max(simAlpha, 0.45);
      }
    };

    const stepPhysics = () => {
      const bornNodes = [];
      for (let i = 0; i < activeNodes.length; i++) if (activeNodes[i].born) bornNodes.push(activeNodes[i]);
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

      const repelBase = (N > 450 ? 1950 : 2400) * config.repelScale;
      const alpha = simAlpha;

      for (let i = 0; i < N; i++) {
        const n = bornNodes[i];
        const rFactor = n.type === "index" ? 1.65 : n.type === "tag" ? 0.65 : 1.0;
        oct.applyForce(n, repelBase * rFactor * alpha, 0.95);

        const sp = chapterSpiral.get(n.chapter);
        if (sp) {
          const armPull = (n.type === "index" ? 0.026 : n.type === "note" ? 0.011 : 0.005) * alpha;
          n.vx += (sp.x - n.x) * armPull;
          n.vz += (sp.z - n.z) * armPull;
        }
        const rXZ = Math.sqrt(n.x * n.x + n.z * n.z);
        const ang = Math.atan2(n.z, n.x);
        const waveY = Math.sin(ang * 1.8 + rXZ * 0.009) * (24 + Math.min(58, rXZ * 0.14));
        const diskPull = (n.type === "index" ? 0.045 : 0.028) * alpha;
        n.vy += (waveY - n.y) * diskPull;

        n.vx -= n.x * 0.0012 * alpha;
        n.vz -= n.z * 0.0012 * alpha;
      }

      for (let i = 0; i < activeEdges.length; i++) {
        const e = activeEdges[i], s = e.source, t = e.target;
        if (!s.born || !t.born) continue;
        const dx = t.x - s.x, dy = t.y - s.y, dz = t.z - s.z;
        const dist = Math.sqrt(dx * dx + dy * dy + dz * dz) || 0.01;

        let targetDist = 115, k = 0.032;
        if (e.kind === "tag") { targetDist = 28; k = 0.055; }
        else if (e.kind === "project") { targetDist = 64; k = 0.032; }
        else if (e.kind === "nav") { targetDist = 150; k = 0.008; }
        else if (s.chapter === t.chapter) { targetDist = s.type === "index" || t.type === "index" ? 54 : 40; k = 0.072; }
        else if (s.id === "note:00 - Accueil" || t.id === "note:00 - Accueil") { targetDist = 130; k = 0.038; }
        else { targetDist = 135; k = 0.024; }

        const force = (dist - targetDist) * k * alpha;
        const fx = (dx / dist) * force, fy = (dy / dist) * force, fz = (dz / dist) * force;
        s.vx += fx; s.vy += fy; s.vz += fz;
        t.vx -= fx; t.vy -= fy; t.vz -= fz;
      }

      for (let i = 0; i < N; i++) {
        const n = bornNodes[i];
        if (n === draggedNode) { n.vx = 0; n.vy = 0; n.vz = 0; continue; }
        n.vx *= 0.83; n.vy *= 0.83; n.vz *= 0.83;
        const speed = Math.sqrt(n.vx * n.vx + n.vy * n.vy + n.vz * n.vz);
        if (speed > 26) { const sc = 26 / speed; n.vx *= sc; n.vy *= sc; n.vz *= sc; }
        n.x += n.vx; n.y += n.vy; n.z += n.vz;
      }

      simAlpha = Math.max(0.01, simAlpha * (isGrowing ? 0.996 : 0.988));
    };

    const getCameraBasis = () => {
      const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw);
      const cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
      return { rx: cy, ry: 0, rz: -sy, ux: sy * sp, uy: cp, uz: cy * sp, fx: sy * cp, fy: -sp, fz: cy * cp };
    };

    // Interaction
    let hoveredNode = null, selectedNode = null, draggedNode = null, dragMode = null;
    let pointerStart = { x: 0, y: 0, yaw: 0, pitch: 0, tx: 0, ty: 0, tz: 0 };
    let pointerDownPos = { x: 0, y: 0 };

    const getLocalXY = (e) => {
      const rect = canvas.getBoundingClientRect();
      return { x: e.clientX - rect.left, y: e.clientY - rect.top };
    };

    const findNodeAt = (mx, my) => {
      let best = null, bestZ = Infinity;
      for (let i = 0; i < activeNodes.length; i++) {
        const n = activeNodes[i];
        if (!n.visible) continue;
        const r = Math.max(6, n.radius * n.scale + 4);
        const dx = n.sx - mx, dy = n.sy - my;
        if (dx * dx + dy * dy <= r * r && n.sz < bestZ) { best = n; bestZ = n.sz; }
      }
      return best;
    };

    canvas.addEventListener("contextmenu", e => e.preventDefault());
    canvas.addEventListener("mousedown", e => {
      const pt = getLocalXY(e);
      pointerDownPos = pt;
      const hit = e.button === 0 && !e.shiftKey ? findNodeAt(pt.x, pt.y) : null;
      if (hit) {
        draggedNode = hit; dragMode = "node";
        simAlpha = Math.max(simAlpha, 0.22);
        canvas.classList.add("dragging");
        return;
      }
      if (e.button === 2 || e.shiftKey) dragMode = "pan";
      else if (e.button === 0) {
        dragMode = "orbit";
        if (config.autoRotate) {
          config.autoRotate = false;
          root.querySelector('[data-act="rotate"]').classList.remove("active");
        }
      }
      pointerStart = { x: pt.x, y: pt.y, yaw: cam.tyaw, pitch: cam.tpitch, tx: cam.ttx, ty: cam.tty, tz: cam.ttz };
      canvas.classList.add("dragging");
    });

    onWin("mousemove", e => {
      const pt = getLocalXY(e);
      if (dragMode === "node" && draggedNode) {
        const b = getCameraBasis();
        const dx = (e.movementX || 0) / Math.max(0.2, draggedNode.scale);
        const dy = (e.movementY || 0) / Math.max(0.2, draggedNode.scale);
        draggedNode.x += b.rx * dx + b.ux * dy;
        draggedNode.y += b.ry * dx + b.uy * dy;
        draggedNode.z += b.rz * dx + b.uz * dy;
        simAlpha = Math.max(simAlpha, 0.16);
        return;
      }
      if (dragMode === "orbit") {
        cam.tyaw = pointerStart.yaw - (pt.x - pointerStart.x) * 0.0065;
        cam.tpitch = Math.max(-1.45, Math.min(1.45, pointerStart.pitch + (pt.y - pointerStart.y) * 0.0065));
        return;
      }
      if (dragMode === "pan") {
        const b = getCameraBasis();
        const factor = cam.dist / cam.fov;
        const dx = pt.x - pointerStart.x, dy = pt.y - pointerStart.y;
        cam.ttx = pointerStart.tx - (b.rx * dx + b.ux * dy) * factor;
        cam.tty = pointerStart.ty - (b.ry * dx + b.uy * dy) * factor;
        cam.ttz = pointerStart.tz - (b.rz * dx + b.uz * dy) * factor;
        return;
      }
      if (e.target === canvas) {
        const hit = findNodeAt(pt.x, pt.y);
        hoveredNode = hit;
        canvas.classList.toggle("pointer", !!hit);
      } else {
        hoveredNode = null;
      }
    });

    onWin("mouseup", e => {
      if (!dragMode) return;
      const pt = getLocalXY(e);
      const moved = Math.hypot(pt.x - pointerDownPos.x, pt.y - pointerDownPos.y);
      if (dragMode === "node" && draggedNode && moved < 5) selectNode(draggedNode);
      else if (dragMode === "orbit" && moved < 5 && e.target === canvas) selectNode(null);
      draggedNode = null; dragMode = null;
      canvas.classList.remove("dragging");
    });

    canvas.addEventListener("wheel", e => {
      e.preventDefault();
      cam.tdist = Math.max(160, Math.min(2600, cam.tdist * (e.deltaY > 0 ? 1.12 : 1 / 1.12)));
    }, { passive: false });

    const fitToScreen = (animate = true) => {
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
      const targetDist = Math.max(280, Math.min(1800, (maxR * cam.fov) / (Math.min(W, H) * 0.36) + maxR * 0.35));
      cam.ttx = cx; cam.tty = cy; cam.ttz = cz; cam.tdist = targetDist;
      if (!animate) { cam.tx = cx; cam.ty = cy; cam.tz = cz; cam.dist = targetDist; }
    };

    const flyToNode = (node) => {
      if (!node) return;
      cam.ttx = node.x; cam.tty = node.y; cam.ttz = node.z;
      cam.tdist = Math.min(cam.tdist, 420);
      selectNode(node);
    };

    // Inspector
    const inspector = root.querySelector(".eg3d-inspector");
    const inspBadge = root.querySelector(".eg3d-badge");
    const inspTitle = root.querySelector(".eg3d-insp-title");
    const inspActions = root.querySelector(".eg3d-insp-actions");
    const inspBody = root.querySelector(".eg3d-insp-body");
    root.querySelector(".eg3d-close").onclick = () => selectNode(null);

    const selectNode = (node) => {
      selectedNode = node;
      if (!node) { inspector.classList.remove("open"); return; }
      inspector.classList.add("open");

      const typeLabel = node.type === "index" ? "Index" : node.type === "tag" ? "Tag" : node.type === "project" ? "Projet BTS" : "Fiche";
      inspBadge.innerHTML = `<span class="eg3d-dot" style="background:${node.color};"></span> ${typeLabel} · ${escapeHtml(node.chapter.replace(/^\d+\s*-\s*/, ""))}`;
      inspTitle.textContent = node.title;

      inspActions.innerHTML = "";
      if (node.file) {
        const openBtn = document.createElement("button");
        openBtn.className = "eg3d-btn-primary";
        openBtn.textContent = "Ouvrir la fiche";
        openBtn.onclick = () => app.workspace.getLeaf("tab").openFile(node.file);
        inspActions.appendChild(openBtn);

        const splitBtn = document.createElement("button");
        splitBtn.className = "eg3d-btn-secondary";
        splitBtn.textContent = "Ouvrir à côté";
        splitBtn.onclick = () => app.workspace.getLeaf("split").openFile(node.file);
        inspActions.appendChild(splitBtn);
      }

      let html = "";
      if (node.niveau || node.categorie || node.langage) {
        const meta = [node.langage, node.categorie, node.niveau].filter(Boolean);
        html += `<div><div class="eg3d-sec-label">Métadonnées</div><div class="eg3d-pill-list">${meta.map(m => `<span class="eg3d-pill" style="cursor:default">${escapeHtml(m)}</span>`).join("")}</div></div>`;
      }
      if (node.headings && node.headings.length) {
        html += `<div><div class="eg3d-sec-label">Sections (${node.headings.length})</div><ul class="eg3d-headings">${node.headings.map(h => `<li>${escapeHtml(h)}</li>`).join("")}</ul></div>`;
      }
      if (node.tags && node.tags.length) {
        html += `<div><div class="eg3d-sec-label">Tags</div><div class="eg3d-pill-list">${node.tags.map(t => `<span class="eg3d-pill" data-jump="tag:${escapeHtml(t.toLowerCase())}">#${escapeHtml(t)}</span>`).join("")}</div></div>`;
      }
      if (node.projets && node.projets.length) {
        html += `<div><div class="eg3d-sec-label">Projets BTS</div><div class="eg3d-pill-list">${node.projets.map(p => `<span class="eg3d-pill" data-jump="project:${escapeHtml(p)}">📁 ${escapeHtml(p)}</span>`).join("")}</div></div>`;
      }

      const neighbors = Array.from(adjMap.get(node.id) || [])
        .map(id => nodeById.get(id)).filter(Boolean)
        .sort((a, b) => (a.type === "tag" ? 1 : 0) - (b.type === "tag" ? 1 : 0) || b.degree - a.degree);

      if (neighbors.length) {
        html += `<div><div class="eg3d-sec-label">Connexions (${neighbors.length})</div><div class="eg3d-neighbors">${neighbors.slice(0, 35).map(nb => `
          <div class="eg3d-neighbor" data-jump="${escapeHtml(nb.id)}">
            <span class="eg3d-dot" style="background:${nb.color};"></span>
            <span>${escapeHtml(nb.label)}</span>
            <span class="eg3d-meta">${escapeHtml(nb.chapter.replace(/^\d+\s*-\s*/, ""))}</span>
          </div>`).join("")}</div></div>`;
      }

      inspBody.innerHTML = html;
      inspBody.querySelectorAll("[data-jump]").forEach(el => {
        el.addEventListener("click", () => {
          const target = nodeById.get(el.getAttribute("data-jump"));
          if (target) flyToNode(target);
          else new Notice("Active le mode Nébuleuse pour afficher ce nœud.");
        });
      });
    };

    // Search
    const searchInput = root.querySelector(".eg3d-search-input");
    const searchResults = root.querySelector(".eg3d-search-results");
    const updateSearch = () => {
      const q = searchInput.value.trim().toLowerCase();
      if (!q) { searchResults.classList.remove("open"); return; }
      const matches = activeNodes
        .filter(n => n.label.toLowerCase().includes(q) || n.title.toLowerCase().includes(q) || n.chapter.toLowerCase().includes(q))
        .sort((a, b) => (a.type === "note" || a.type === "index" ? -1 : 1) - (b.type === "note" || b.type === "index" ? -1 : 1) || b.degree - a.degree)
        .slice(0, 18);
      if (!matches.length) {
        searchResults.innerHTML = `<div class="eg3d-search-item" style="color:var(--eg-muted);cursor:default;">Aucun résultat</div>`;
      } else {
        searchResults.innerHTML = matches.map(m => `
          <div class="eg3d-search-item" data-id="${escapeHtml(m.id)}">
            <span class="eg3d-dot" style="background:${m.color};"></span>
            <span>${escapeHtml(m.label)}</span>
            <span class="eg3d-meta">${escapeHtml(m.chapter.replace(/^\d+\s*-\s*/, ""))}</span>
          </div>`).join("");
        searchResults.querySelectorAll(".eg3d-search-item[data-id]").forEach(el => {
          el.addEventListener("click", () => {
            const target = nodeById.get(el.getAttribute("data-id"));
            if (target) flyToNode(target);
            searchResults.classList.remove("open");
          });
        });
      }
      searchResults.classList.add("open");
    };
    searchInput.addEventListener("input", updateSearch);
    searchInput.addEventListener("focus", updateSearch);
    onWin("click", e => { if (!e.target.closest(".eg3d-search-wrap")) searchResults.classList.remove("open"); });

    // Legend
    const legendGrid = root.querySelector(".eg3d-legend-grid");
    const legendPanel = root.querySelector(".eg3d-legend-panel");
    const legendBadge = root.querySelector(".eg3d-legend-badge");
    const renderLegend = () => {
      legendGrid.innerHTML = graphData.chapters.map(ch => `
        <div class="eg3d-legend-chip ${config.activeChapter === ch.id ? "active" : config.activeChapter ? "dim" : ""}" data-chap="${escapeHtml(ch.id)}">
          <span class="eg3d-dot" style="background:${ch.color};"></span>
          <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escapeHtml(ch.label)}</span>
          <span class="eg3d-legend-count">${ch.count}</span>
        </div>`).join("");
      legendBadge.textContent = config.activeChapter ? `(${config.activeChapter.replace(/^\d+\s*-\s*/, "")})` : `(${graphData.chapters.length})`;
      legendGrid.querySelectorAll(".eg3d-legend-chip").forEach(el => {
        el.addEventListener("click", () => {
          const chap = el.getAttribute("data-chap");
          config.activeChapter = config.activeChapter === chap ? null : chap;
          renderLegend();
          fitToScreen(true);
        });
      });
    };
    renderLegend();
    root.querySelector(".eg3d-legend-toggle").onclick = () => legendPanel.classList.toggle("open");
    root.querySelector(".eg3d-legend-reset").onclick = () => { config.activeChapter = null; renderLegend(); fitToScreen(true); };

    // Modes (instant switch without growth replay)
    root.querySelectorAll(".eg3d-mode-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        root.querySelectorAll(".eg3d-mode-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        config.mode = btn.dataset.mode;
        selectNode(null);
        rebuildActiveGraph(false);
        fitToScreen(true);
      });
    });

    // Controls
    root.querySelector('[data-act="refresh"]').onclick = () => {
      graphData = buildVaultGraphData(app);
      computeGalacticSpiral();
      renderLegend();
      rebuildActiveGraph(false);
      new Notice("Graphe 3D synchronisé avec ton coffre !");
    };
    root.querySelector('[data-act="replay"]').onclick = () => { selectNode(null); startGrowthAnimation(); };
    root.querySelector('[data-act="fit"]').onclick = () => fitToScreen(true);
    root.querySelector('[data-act="rotate"]').onclick = e => {
      config.autoRotate = !config.autoRotate;
      e.currentTarget.classList.toggle("active", config.autoRotate);
    };
    root.querySelector('[data-act="zin"]').onclick = () => { cam.tdist = Math.max(160, cam.tdist * 0.78); };
    root.querySelector('[data-act="zout"]').onclick = () => { cam.tdist = Math.min(2600, cam.tdist * 1.28); };
    root.querySelector('[data-act="pause"]').onclick = e => {
      config.paused = !config.paused;
      e.currentTarget.textContent = config.paused ? "▶" : "⏸";
      e.currentTarget.classList.toggle("active", config.paused);
    };
    root.querySelector('[data-act="settings"]').onclick = () => root.querySelector(".eg3d-settings").classList.toggle("open");

    root.querySelector('[data-rng="glow"]').oninput = e => { config.glow = parseFloat(e.target.value); root.querySelector('[data-val="glow"]').textContent = config.glow.toFixed(2); };
    root.querySelector('[data-rng="edge"]').oninput = e => { config.edgeAlpha = parseFloat(e.target.value); root.querySelector('[data-val="edge"]').textContent = config.edgeAlpha.toFixed(2); };
    root.querySelector('[data-rng="repel"]').oninput = e => { config.repelScale = parseFloat(e.target.value); root.querySelector('[data-val="repel"]').textContent = config.repelScale.toFixed(1); simAlpha = Math.max(simAlpha, 0.35); };
    root.querySelector('[data-chk="nav"]').onchange = e => { config.showNavLinks = e.target.checked; rebuildActiveGraph(false); };
    root.querySelector('[data-chk="labels"]').onchange = e => { config.showKeyLabels = e.target.checked; };

    const getFirstDegreeLabelIds = (focus) => {
      if (!focus) { cachedFocusId = null; cachedFirstDegreeIds = null; return null; }
      if (focus.id === cachedFocusId && cachedFirstDegreeIds) return cachedFirstDegreeIds;
      const ids = new Set([focus.id]);
      const rawNeighbors = adjMap.get(focus.id);
      if (rawNeighbors) {
        if (focus.id === "note:00 - Accueil") {
          for (const nid of rawNeighbors) { const nb = nodeById.get(nid); if (nb && nb.type === "index") ids.add(nid); }
        } else if (focus.type === "index") {
          for (const nid of rawNeighbors) { const nb = nodeById.get(nid); if (nb && (nb.type === "note" || nb.id === "note:00 - Accueil")) ids.add(nid); }
        } else {
          for (const nid of rawNeighbors) ids.add(nid);
        }
      }
      cachedFocusId = focus.id;
      cachedFirstDegreeIds = ids;
      return ids;
    };

    const visibleNodes = [], edgeNear = [], edgeMid = [], edgeFar = [], edgeFocus = [];

    const render = () => {
      this._rafId = requestAnimationFrame(render);

      if (config.autoRotate && !dragMode && !selectedNode) cam.tyaw += 0.0020;
      cam.yaw += (cam.tyaw - cam.yaw) * 0.12;
      cam.pitch += (cam.tpitch - cam.pitch) * 0.12;
      cam.dist += (cam.tdist - cam.dist) * 0.12;
      cam.tx += (cam.ttx - cam.tx) * 0.12;
      cam.ty += (cam.tty - cam.ty) * 0.12;
      cam.tz += (cam.ttz - cam.tz) * 0.12;

      if (!config.paused) {
        if (isGrowing) advanceGrowth();
        if (simAlpha > 0.015) stepPhysics();
      }

      ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      ctx.globalCompositeOperation = "source-over";
      ctx.globalAlpha = 1;

      const now = performance.now();
      ctx.fillStyle = "#04040a";
      ctx.fillRect(0, 0, W, H);

      const minSide = Math.max(W, H);
      for (let i = 0; i < nebulaClouds.length; i++) {
        const nc = nebulaClouds[i];
        const cx = (nc.bx + Math.sin(now * nc.sp + nc.ph) * nc.rx) * W;
        const cy = (nc.by + Math.cos(now * nc.sp * 0.8 + nc.ph) * nc.ry) * H;
        const rad = minSide * 0.42 * nc.sc;
        ctx.drawImage(nc.sprite, cx - rad, cy - rad, rad * 2, rad * 2);
      }

      const b = getCameraBasis();
      const rx = b.rx, ry = b.ry, rz = b.rz;
      const ux = b.ux, uy = b.uy, uz = b.uz;
      const fx = b.fx, fy = b.fy, fz = b.fz;
      const halfW = W * 0.5, halfH = H * 0.5;
      const ctxX = cam.tx, ctxY = cam.ty, ctxZ = cam.tz;
      const cDist = cam.dist, cFov = cam.fov;

      // 3D parallax twinkling stars
      const starDrift = now * 0.00003;
      const cosD = Math.cos(starDrift), sinD = Math.sin(starDrift);
      for (let i = 0, len = bgStars.length; i < len; i++) {
        const st = bgStars[i];
        const wx = st.x * cosD - st.z * sinD;
        const wz = st.x * sinD + st.z * cosD;
        const cz = wx * fx + st.y * fy + wz * fz + cDist * 0.85;
        if (cz < 40) continue;
        const sc = cFov / cz;
        const sx = halfW + (wx * rx + st.y * ry + wz * rz) * sc;
        const sy = halfH + (wx * ux + st.y * uy + wz * uz) * sc;
        if (sx < -4 || sx > W + 4 || sy < -4 || sy > H + 4) continue;
        ctx.globalAlpha = st.baseAlpha * (0.62 + 0.38 * Math.sin(now * st.twinkleSpeed + st.phase));
        ctx.fillStyle = st.color;
        ctx.fillRect(sx, sy, st.size, st.size);
      }

      if (!shootingStar && now > nextShootTime) {
        shootingStar = {
          x: Math.random() * W * 0.8 + W * 0.1,
          y: Math.random() * H * 0.45 + H * 0.05,
          vx: (Math.random() < 0.5 ? 1 : -1) * (9 + Math.random() * 5),
          vy: 3.5 + Math.random() * 3.5,
          life: 0, maxLife: 24 + Math.random() * 14,
        };
        nextShootTime = now + 5000 + Math.random() * 6500;
      }
      if (shootingStar) {
        const ss = shootingStar;
        ss.x += ss.vx; ss.y += ss.vy; ss.life++;
        const t = 1 - ss.life / ss.maxLife;
        if (t <= 0) shootingStar = null;
        else {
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
        if (sx < -60 || sx > W + 60 || sy < -60 || sy > H + 60) { n.visible = false; continue; }
        n.sx = sx; n.sy = sy; n.sz = cz; n.scale = scale; n.visible = true;
        visibleNodes.push(n);
      }
      visibleNodes.sort((a, b) => b.sz - a.sz);

      const focusNode = hoveredNode || selectedNode;
      const focusSet = focusNode ? adjMap.get(focusNode.id) : null;
      const activeChap = config.activeChapter;

      edgeNear.length = 0; edgeMid.length = 0; edgeFar.length = 0; edgeFocus.length = 0;
      const zNearCut = cDist * 0.88, zMidCut = cDist * 1.18;
      for (let i = 0, len = activeEdges.length; i < len; i++) {
        const e = activeEdges[i], s = e.source, t = e.target;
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
      const drawBatch = (arr, colorStr, lw) => {
        if (!arr.length) return;
        ctx.strokeStyle = colorStr; ctx.lineWidth = lw;
        ctx.beginPath();
        for (let i = 0, len = arr.length; i < len; i++) {
          ctx.moveTo(arr[i].source.sx, arr[i].source.sy);
          ctx.lineTo(arr[i].target.sx, arr[i].target.sy);
        }
        ctx.stroke();
      };

      if (focusNode) {
        drawBatch(edgeFar, "rgba(165,168,195,0.04)", 0.55);
        drawBatch(edgeFocus, `rgba(216,200,255,${Math.min(0.9, ea * 3.1).toFixed(2)})`, 1.25);
      } else if (activeChap) {
        drawBatch(edgeFar, "rgba(165,168,195,0.035)", 0.5);
        drawBatch(edgeMid, `rgba(180,182,210,${(ea * 0.45).toFixed(2)})`, 0.65);
        drawBatch(edgeFocus, `rgba(210,200,250,${Math.min(0.75, ea * 2.0).toFixed(2)})`, 0.95);
      } else {
        drawBatch(edgeFar, `rgba(155,158,184,${(ea * 0.38).toFixed(2)})`, 0.55);
        drawBatch(edgeMid, `rgba(178,180,206,${(ea * 0.72).toFixed(2)})`, 0.72);
        drawBatch(edgeNear, `rgba(205,204,232,${Math.min(0.85, ea * 1.15).toFixed(2)})`, 0.92);
      }

      const glowVal = config.glow;
      const zMin = cDist * 0.45, zRangeInv = 1 / (cDist * 1.15);
      for (let i = 0, len = visibleNodes.length; i < len; i++) {
        const n = visibleNodes[i];
        const hi = focusNode ? (n === focusNode || (focusSet && focusSet.has(n.id))) : (activeChap ? n.chapter === activeChap : true);
        let df = 1.08 - (n.sz - zMin) * zRangeInv * 0.65;
        if (df < 0.30) df = 0.30; else if (df > 1.0) df = 1.0;
        const r = Math.max(1.4, n.radius * n.scale);

        if (glowVal > 0.01 && hi) {
          const hr = r * (1.6 + glowVal * 1.6);
          ctx.globalAlpha = Math.min(0.55, glowVal * 0.7 * df);
          ctx.drawImage(getHaloSprite(n.color), n.sx - hr, n.sy - hr, hr * 2, hr * 2);
        }

        ctx.globalAlpha = hi ? (0.38 + 0.62 * df) : 0.12;
        if (n.type === "project") {
          ctx.fillStyle = n === focusNode ? "#ffffff" : n.color;
          const dr = r * 1.15;
          ctx.beginPath();
          ctx.moveTo(n.sx, n.sy - dr); ctx.lineTo(n.sx + dr, n.sy);
          ctx.lineTo(n.sx, n.sy + dr); ctx.lineTo(n.sx - dr, n.sy);
          ctx.closePath(); ctx.fill();
        } else {
          ctx.drawImage(getSphereSprite(n.color), n.sx - r, n.sy - r, r * 2, r * 2);
        }

        if (n === selectedNode || n === hoveredNode) {
          ctx.globalAlpha = 0.95; ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 1.5;
          ctx.beginPath(); ctx.arc(n.sx, n.sy, r + 3.5, 0, Math.PI * 2); ctx.stroke();
        }
      }

      const firstDegreeLabelIds = getFirstDegreeLabelIds(focusNode);
      if (firstDegreeLabelIds || config.showKeyLabels) {
        ctx.globalAlpha = 1; ctx.textAlign = "center"; ctx.textBaseline = "top";
        for (let i = 0, len = visibleNodes.length; i < len; i++) {
          const n = visibleNodes[i];
          const isPrimary = n === focusNode;
          const isFirstDegree = firstDegreeLabelIds && firstDegreeLabelIds.has(n.id);
          const showAlwaysIndex = config.showKeyLabels && n.type === "index" && n.scale > 0.45 && !focusNode;
          if (!isFirstDegree && !showAlwaysIndex) continue;
          if (activeChap && n.chapter !== activeChap && !isFirstDegree) continue;

          const r = Math.max(2, n.radius * n.scale);
          const fontSize = isPrimary ? 13.5 : 11.5;
          ctx.font = `${isPrimary || n.type === "index" ? "700" : "500"} ${fontSize}px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`;
          const labelY = n.sy + r + (isPrimary ? 7 : 5);

          if (isPrimary) {
            const textW = ctx.measureText(n.label).width;
            ctx.fillStyle = "rgba(10,10,16,0.94)"; ctx.strokeStyle = n.color; ctx.lineWidth = 1.3;
            ctx.beginPath(); ctx.roundRect(n.sx - textW / 2 - 9, labelY - 4, textW + 18, fontSize + 8, 7); ctx.fill(); ctx.stroke();
            ctx.fillStyle = "#ffffff"; ctx.fillText(n.label, n.sx, labelY);
          } else if (isFirstDegree) {
            const textW = ctx.measureText(n.label).width;
            ctx.fillStyle = "rgba(10,10,16,0.80)";
            ctx.beginPath(); ctx.roundRect(n.sx - textW / 2 - 6, labelY - 2.5, textW + 12, fontSize + 5, 5); ctx.fill();
            ctx.fillStyle = "#ececf6"; ctx.fillText(n.label, n.sx, labelY);
          } else {
            ctx.fillStyle = "rgba(5,5,8,0.88)"; ctx.fillText(n.label, n.sx + 1, labelY + 1);
            ctx.fillStyle = "#e6e5f2"; ctx.fillText(n.label, n.sx, labelY);
          }
        }
      }
    };

    rebuildActiveGraph(true);
    this._rafId = requestAnimationFrame(render);
  }
}

module.exports = class EncyclopedieGraph3DPlugin extends Plugin {
  async onload() {
    this.registerView(VIEW_TYPE, (leaf) => new EncyclopedieGraph3DView(leaf));

    this.addRibbonIcon("sparkles", "Ouvrir le Graphe 3D Voie Lactée", () => {
      this.activateView();
    });

    this.addCommand({
      id: "open-encyclopedie-graph-3d",
      name: "Ouvrir le Graphe 3D Voie Lactée",
      callback: () => this.activateView(),
    });

    // Permet d'ouvrir le graphe en 1 clic depuis 00 - Accueil.md via obsidian://encyclopedie-graph-3d
    this.registerObsidianProtocolHandler("encyclopedie-graph-3d", () => {
      this.activateView();
    });
  }

  async onunload() {
    this.app.workspace.detachLeavesOfType(VIEW_TYPE);
  }

  async activateView() {
    const { workspace } = this.app;
    let leaf = workspace.getLeavesOfType(VIEW_TYPE)[0];
    if (!leaf) {
      leaf = workspace.getLeaf("tab");
      await leaf.setViewState({ type: VIEW_TYPE, active: true });
    }
    workspace.revealLeaf(leaf);
  }
};
