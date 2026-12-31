// Positions of the sky map (synthèse §2.9 and §3.4 StarMap), computed once from the manifest: no force
// simulation, no randomness, the same manifest always gives the same sky. One star per module, one
// constellation (column) per domain, the phases from top to bottom, a line per prerequisite.
//
// Columns: mathematics in the middle, because most bridges leave it (to physics, finance and computing);
// with the order below the bridges cross the fewest columns (sum of crossed columns over the 78 bridges of
// the merged curriculum: 116, against 154 in the manifest's order).
// Rows: inside a phase, a module sits one row below its prerequisites of the same domain and phase;
// a row of more than MAX_ROW stars wraps. In a row, each star goes as close as it can to the average
// position of its prerequisites of the same domain (fewer crossings), then a small fixed offset drawn
// from its identifier gives the constellation a less regular look.

import type { Domain, Manifest, ModuleInfo } from '../../content/types';
import { shortTitle } from '../../ui/format';

/** Phase names: academy/engine/rules.py PHASES (layout.test.ts checks they stay the same). */
export const PHASE_LABELS: Readonly<Record<number, string>> = {
  1: 'Décollage',
  2: 'Niveau L1',
  3: 'Niveau L2',
  4: 'Niveau L3 et recherche',
  5: 'Spécialisation',
  6: 'Projets de synthèse et carrière',
};

export const DOMAIN_ORDER: readonly Domain[] = ['ia', 'info', 'physique', 'maths', 'finance', 'logistique', 'culture', 'pro'];

export const SLOT = 54;          // horizontal distance between two stars of a row (world units)
export const ROW = 42;           // vertical distance between two rows
const MAX_ROW = 5;
const BAND_PAD = 32;             // empty space above and below the rows of a phase (phase label)
const COL_GAP = 40;
const MARGIN_X = 36;
const GUTTER = 40;              // extra room on the left for the names of the phases
const MARGIN_TOP = 96;           // constellation names, then the name of the first phase
const MARGIN_BOTTOM = 36;

export interface StarNode {
  id: string;
  module: ModuleInfo;
  domain: Domain;
  phase: number;
  x: number;
  y: number;
  r: number;                     // radius in world units, from the module's hours
  label: string[];               // short title, at most 3 lines
  prereqs: string[];             // modules it needs (present in the manifest)
  next: string[];                // modules that need it
}

export interface EdgeNode {
  from: string;
  to: string;
  cross: boolean;                // a bridge between two domains
  main: boolean;                 // the line to the closest prerequisite of the same domain, at most one phase up (the figure)
  d: string;                     // SVG path
}

export interface Column {
  domain: Domain;
  label: string;
  x0: number;
  x1: number;
}

export interface Band {
  phase: number;
  label: string;
  y0: number;
  y1: number;
}

export interface Glow {
  domain: Domain;
  x: number;
  y: number;
  rx: number;
  ry: number;
}

export interface SkyLayout {
  width: number;
  height: number;
  stars: StarNode[];
  byId: Map<string, StarNode>;
  edges: EdgeNode[];
  columns: Column[];
  bands: Band[];
  glows: Glow[];                 // soft light behind the clusters
  field: [string, string, string];   // background stars, three brightnesses (one path each)
}

/** FNV-1a: a stable number from a string. */
function hash(text: string): number {
  let h = 0x811c9dc5;
  for (let k = 0; k < text.length; k += 1) {
    h ^= text.charCodeAt(k);
    h = Math.imul(h, 0x01000193);
  }
  return h >>> 0;
}

/** Two numbers in [-1, 1] drawn from an identifier. */
function offsets(id: string): [number, number] {
  const h = hash(id);
  return [((h & 0xffff) / 0xffff) * 2 - 1, ((h >>> 16) / 0xffff) * 2 - 1];
}

/** Small deterministic generator (mulberry32) for the background stars. */
function generator(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const round = (v: number): number => Math.round(v * 10) / 10;

/** The title before « : », without « (optionnel) », cut into lines of about `width` characters. */
export function shortLabel(title: string, width = 17, maxLines = 3): string[] {
  const head = shortTitle(title).replace(/\s*\(optionnel\)\s*$/i, '').trim();
  const words = head.split(/\s+/);
  const lines: string[] = [];
  let line = '';
  for (const word of words) {
    if (line && (line + ' ' + word).length > width) {
      lines.push(line);
      line = word;
    } else {
      line = line ? line + ' ' + word : word;
    }
  }
  if (line) lines.push(line);
  if (lines.length > maxLines) {
    const kept = lines.slice(0, maxLines);
    kept[maxLines - 1] = kept[maxLines - 1]!.replace(/[\s,;:]*$/, '') + '…';
    return kept;
  }
  return lines;
}

function starRadius(hours: number): number {
  const lo = Math.sqrt(8);
  const hi = Math.sqrt(170);
  const t = Math.max(0, Math.min(1, (Math.sqrt(Math.max(hours, 0)) - lo) / (hi - lo)));
  return 3.2 + 3.4 * t;
}

function edgePath(a: StarNode, b: StarNode, cross: boolean): string {
  if (!cross) return `M${round(a.x)} ${round(a.y)}L${round(b.x)} ${round(b.y)}`;
  const dy = b.y - a.y;
  if (Math.abs(dy) < ROW * 0.6) {
    const lift = Math.min(90, 26 + Math.abs(b.x - a.x) * 0.12);
    const top = Math.min(a.y, b.y) - lift;
    return `M${round(a.x)} ${round(a.y)}C${round(a.x)} ${round(top)} ${round(b.x)} ${round(top)} ${round(b.x)} ${round(b.y)}`;
  }
  const mid = a.y + dy * 0.5;
  return `M${round(a.x)} ${round(a.y)}C${round(a.x)} ${round(mid)} ${round(b.x)} ${round(mid)} ${round(b.x)} ${round(b.y)}`;
}

export function computeLayout(manifest: Manifest): SkyLayout {
  const modules = manifest.modules;
  const byModule = new Map(modules.map((m) => [m.id, m]));
  const order = [...DOMAIN_ORDER.filter((d) => modules.some((m) => m.domain === d)),
    ...[...new Set(modules.map((m) => m.domain))].filter((d) => !DOMAIN_ORDER.includes(d))];
  const phases = [...new Set(modules.map((m) => m.phase))].sort((a, b) => a - b);

  // Depth of a module inside its (domain, phase): longest chain of prerequisites of the same cell.
  const depth = new Map<string, number>();
  const depthOf = (id: string, seen: Set<string>): number => {
    const known = depth.get(id);
    if (known !== undefined) return known;
    const m = byModule.get(id)!;
    let d = 0;
    if (!seen.has(id)) {
      seen.add(id);
      for (const p of m.prerequis) {
        const q = byModule.get(p);
        if (q && q.domain === m.domain && q.phase === m.phase) d = Math.max(d, depthOf(p, seen) + 1);
      }
      seen.delete(id);
    }
    depth.set(id, d);
    return d;
  };
  for (const m of modules) depthOf(m.id, new Set());

  // Visual rows of each (domain, phase): one per depth, wrapped above MAX_ROW stars.
  const cellRows = new Map<string, ModuleInfo[][]>();
  const cellKey = (d: Domain, p: number): string => `${d}|${p}`;
  for (const domain of order) {
    for (const phase of phases) {
      const cell = modules.filter((m) => m.domain === domain && m.phase === phase)
        .sort((a, b) => depth.get(a.id)! - depth.get(b.id)! || a.mois_debut - b.mois_debut || (a.id < b.id ? -1 : 1));
      const rows: ModuleInfo[][] = [];
      const maxDepth = cell.reduce((v, m) => Math.max(v, depth.get(m.id)!), -1);
      for (let d = 0; d <= maxDepth; d += 1) {
        const group = cell.filter((m) => depth.get(m.id) === d);
        if (group.length === 0) continue;
        const parts = Math.ceil(group.length / MAX_ROW);
        const size = Math.ceil(group.length / parts);
        for (let k = 0; k < group.length; k += size) rows.push(group.slice(k, k + size));
      }
      cellRows.set(cellKey(domain, phase), rows);
    }
  }

  // Columns: as wide as their longest row (at least 3 slots).
  const columns: Column[] = [];
  let x = MARGIN_X + GUTTER;
  for (const domain of order) {
    let widest = 3;
    for (const phase of phases) for (const row of cellRows.get(cellKey(domain, phase)) ?? []) widest = Math.max(widest, row.length);
    const w = widest * SLOT;
    columns.push({ domain, label: manifest.domains.find((d) => d.id === domain)?.label ?? domain, x0: x, x1: x + w });
    x += w + COL_GAP;
  }
  const width = x - COL_GAP + MARGIN_X;

  // Bands: as tall as the domain with the most rows in that phase.
  const bands: Band[] = [];
  let y = MARGIN_TOP;
  for (const phase of phases) {
    const rows = Math.max(1, ...order.map((d) => (cellRows.get(cellKey(d, phase)) ?? []).length));
    const h = rows * ROW + 2 * BAND_PAD;
    bands.push({ phase, label: PHASE_LABELS[phase] ?? `Phase ${phase}`, y0: y, y1: y + h });
    y += h;
  }
  const height = y + MARGIN_BOTTOM;

  // Positions, row after row from the top: near the prerequisites of the same domain.
  const pos = new Map<string, { x: number; y: number }>();
  const glows: Glow[] = [];
  for (const band of bands) {
    for (const column of columns) {
      const rows = cellRows.get(cellKey(column.domain, band.phase)) ?? [];
      if (rows.length === 0) continue;
      const inner = band.y1 - band.y0 - 2 * BAND_PAD;
      const lo = column.x0 + SLOT / 2;
      const hi = column.x1 - SLOT / 2;
      const placed: { x: number; y: number }[] = [];
      // Fewer rows than the band holds: closer together (at most 1.5 row apart), in the middle of the band.
      const step = Math.min(ROW * 1.5, inner / rows.length);
      const top = band.y0 + BAND_PAD + (inner - step * rows.length) / 2;
      rows.forEach((row, r) => {
        const rowY = top + (r + 0.5) * step;
        const even = (k: number): number => column.x0 + ((k + 0.5) * (column.x1 - column.x0)) / row.length;
        const wanted = row.map((m, k) => {
          const own = m.prerequis.map((p) => pos.get(p)).filter((q, j) => q !== undefined
            && byModule.get(m.prerequis[j]!)?.domain === m.domain) as { x: number; y: number }[];
          // A star alone in its row, below its prerequisite: half a slot aside, alternately, so that a
          // chain draws a zigzag (a constellation) rather than a vertical line.
          const zig = row.length === 1 && own.length > 0 ? ((depth.get(m.id)! + band.phase) % 2 === 0 ? 1 : -1) * SLOT * 0.5 : 0;
          const target = own.length > 0 ? own.reduce((s, q) => s + q.x, 0) / own.length + zig : even(k);
          return { m, target, k };
        }).sort((a, b) => a.target - b.target || a.k - b.k);
        const gap = Math.min(SLOT * 0.92, (hi - lo) / Math.max(1, row.length - 1));
        const xs = wanted.map((w) => Math.max(lo, Math.min(hi, w.target)));
        for (let k = 1; k < xs.length; k += 1) xs[k] = Math.max(xs[k]!, xs[k - 1]! + gap);
        if (xs.length > 0 && xs[xs.length - 1]! > hi) xs[xs.length - 1] = hi;
        for (let k = xs.length - 2; k >= 0; k -= 1) xs[k] = Math.min(xs[k]!, xs[k + 1]! - gap);
        if (xs.length > 0 && xs[0]! < lo) {
          const shift = lo - xs[0]!;
          for (let k = 0; k < xs.length; k += 1) xs[k] = xs[k]! + shift;
        }
        wanted.forEach((w, k) => {
          const [ox, oy] = offsets(w.m.id);
          const p = { x: xs[k]! + ox * SLOT * 0.13, y: rowY + oy * ROW * 0.2 };
          pos.set(w.m.id, p);
          placed.push(p);
        });
      });
      if (placed.length >= 2) {
        const xs = placed.map((p) => p.x);
        const ys = placed.map((p) => p.y);
        glows.push({
          domain: column.domain,
          x: (Math.min(...xs) + Math.max(...xs)) / 2,
          y: (Math.min(...ys) + Math.max(...ys)) / 2,
          rx: (Math.max(...xs) - Math.min(...xs)) / 2 + SLOT,
          ry: (Math.max(...ys) - Math.min(...ys)) / 2 + ROW * 0.8,
        });
      }
    }
  }

  const stars: StarNode[] = modules.map((m) => ({
    id: m.id,
    module: m,
    domain: m.domain,
    phase: m.phase,
    x: round(pos.get(m.id)!.x),
    y: round(pos.get(m.id)!.y),
    r: round(starRadius(m.heures)),
    label: shortLabel(m.titre),
    prereqs: m.prerequis.filter((p) => byModule.has(p)),
    next: [],
  }));
  const byId = new Map(stars.map((s) => [s.id, s]));
  const edges: EdgeNode[] = [];
  for (const s of stars) {
    let main: string | null = null;
    let mainD = Infinity;
    for (const p of s.prereqs) {
      const from = byId.get(p)!;
      const d = Math.hypot(from.x - s.x, from.y - s.y);
      // The figure joins neighbours: a prerequisite two phases up or more stays a faint line.
      if (from.domain === s.domain && s.phase - from.phase <= 1 && d < mainD) {
        main = p;
        mainD = d;
      }
    }
    for (const p of s.prereqs) {
      const from = byId.get(p)!;
      from.next.push(s.id);
      const cross = from.domain !== s.domain;
      edges.push({ from: p, to: s.id, cross, main: p === main, d: edgePath(from, s, cross) });
    }
  }

  // Background stars: fixed, tiny, three brightnesses; beyond the edges too (the panel is wider than
  // the sky on a large screen).
  const random = generator(0x5ca1ab1e);
  const field: [string[], string[], string[]] = [[], [], []];
  const count = Math.round((width * height * 4) / 6000);
  for (let k = 0; k < count; k += 1) {
    const fx = round(-width / 2 + random() * width * 2);
    const fy = round(-height / 2 + random() * height * 2);
    const b = random();
    field[b < 0.62 ? 0 : b < 0.92 ? 1 : 2].push(`M${fx} ${fy}h0`);
  }

  return {
    width: round(width), height: round(height), stars, byId, edges, columns, bands, glows,
    field: [field[0].join(''), field[1].join(''), field[2].join('')],
  };
}
