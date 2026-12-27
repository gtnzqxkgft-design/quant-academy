import fs from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import type { Manifest, ModuleInfo } from '../../content/types';
import { shortTitle } from '../../ui/format';
import { computeLayout, DOMAIN_ORDER, PHASE_LABELS, shortLabel, SLOT } from './layout';

const ROOT = path.resolve(__dirname, '../../../..');
const COMPILED = path.resolve(__dirname, '../../../public/content/manifest.json');

function mod(id: string, domain: ModuleInfo['domain'], prerequis: string[] = [], heures = 20): ModuleInfo {
  return {
    id, titre: `Module ${id}`, departement: id.split('-')[0]!, domain, phase: Number(id.split('-')[1]![0]), heures,
    statut: 'fiche', optionnel: false, mois_debut: 1, prerequis, objectifs: [], chapitres: [],
  };
}

function manifestOf(modules: ModuleInfo[]): Manifest {
  return {
    version: 't', generated: '2026-12-16',
    domains: DOMAIN_ORDER.map((id) => ({ id, label: id })),
    departments: [], parcours: [], quiz_delais_h: [24, 72], modules,
  };
}

describe('sky layout', () => {
  it('keeps the phase names of academy/engine/rules.py', () => {
    const rules = fs.readFileSync(path.join(ROOT, 'academy/engine/rules.py'), 'utf8');
    const block = /PHASES = \{([^}]*)\}/s.exec(rules)?.[1] ?? '';
    const names = Object.fromEntries([...block.matchAll(/(\d+): '([^']+)'/g)].map((m) => [Number(m[1]), m[2]]));
    expect(names).toEqual(PHASE_LABELS);
  });

  it('is deterministic, puts phases from top to bottom and prerequisites above', () => {
    const modules = [
      mod('MATH-101', 'maths'), mod('MATH-102', 'maths', ['MATH-101']), mod('MATH-201', 'maths', ['MATH-102']),
      mod('PHYS-101', 'physique'), mod('PHYS-201', 'physique', ['PHYS-101', 'MATH-102']),
      mod('FIN-101', 'finance'), mod('FIN-301', 'finance', ['FIN-101', 'MATH-201']),
    ];
    const a = computeLayout(manifestOf(modules));
    const b = computeLayout(manifestOf(modules));
    expect(a.stars.map((s) => [s.x, s.y])).toEqual(b.stars.map((s) => [s.x, s.y]));
    expect(a.field).toEqual(b.field);
    const at = (id: string) => a.byId.get(id)!;
    expect(at('MATH-102').y).toBeGreaterThan(at('MATH-101').y);
    expect(at('MATH-201').y).toBeGreaterThan(at('MATH-102').y);
    for (const band of a.bands) for (const star of a.stars.filter((s) => s.phase === band.phase)) {
      expect(star.y).toBeGreaterThan(band.y0);
      expect(star.y).toBeLessThan(band.y1);
    }
    // One column per domain, mathematics in the middle; stars stay inside their column.
    expect(a.columns.map((c) => c.domain)).toEqual(['physique', 'maths', 'finance']);
    for (const star of a.stars) {
      const column = a.columns.find((c) => c.domain === star.domain)!;
      expect(star.x).toBeGreaterThanOrEqual(column.x0);
      expect(star.x).toBeLessThanOrEqual(column.x1);
    }
    expect(a.edges.filter((e) => e.cross).map((e) => `${e.from}>${e.to}`).sort()).toEqual(['MATH-102>PHYS-201', 'MATH-201>FIN-301']);
    expect(at('MATH-102').next).toEqual(['MATH-201', 'PHYS-201']);
  });

  it('wraps a long row and keeps stars apart', () => {
    const modules = Array.from({ length: 11 }, (_, k) => mod(`FIN-5${String(k).padStart(2, '0')}`, 'finance'));
    const layout = computeLayout(manifestOf(modules));
    const rows = new Set(layout.stars.map((s) => Math.round(s.y / 20)));
    expect(rows.size).toBeGreaterThan(1);
    for (const a of layout.stars) for (const b of layout.stars) {
      if (a.id < b.id) expect(Math.hypot(a.x - b.x, a.y - b.y)).toBeGreaterThan(SLOT * 0.4);
    }
  });

  it('cuts titles into short lines', () => {
    expect(shortLabel('Algèbre : calcul, équations et inéquations')).toEqual(['Algèbre']);
    // As compiled: a narrow non-breaking space before the colon (scripts/render-content.mjs).
    expect(shortLabel('Algèbre\u202f: calcul, équations et inéquations')).toEqual(['Algèbre']);
    expect(shortTitle('Algèbre\u202f: calcul, équations et inéquations')).toBe('Algèbre');
    expect(shortLabel('Introduction au C++ (optionnel)')).toEqual(['Introduction au', 'C++']);
    const long = shortLabel('Machine learning appliqué aux données financières et à bien d\'autres choses encore');
    expect(long.length).toBe(3);
    expect(long[2]!.endsWith('…')).toBe(true);
  });

  it.skipIf(!fs.existsSync(COMPILED))('lays out the whole merged curriculum without overlap', () => {
    const manifest = JSON.parse(fs.readFileSync(COMPILED, 'utf8')) as Manifest;
    const layout = computeLayout(manifest);
    expect(layout.stars).toHaveLength(manifest.modules.length);
    expect(layout.edges).toHaveLength(manifest.modules.reduce((n, m) => n + m.prerequis.length, 0));
    let closest = Infinity;
    for (let i = 0; i < layout.stars.length; i += 1) for (let j = i + 1; j < layout.stars.length; j += 1) {
      const a = layout.stars[i]!;
      const b = layout.stars[j]!;
      closest = Math.min(closest, Math.hypot(a.x - b.x, a.y - b.y));
    }
    expect(closest).toBeGreaterThan(SLOT * 0.45);
    // A prerequisite is never in a later phase, so every line goes down or across.
    for (const e of layout.edges) expect(layout.byId.get(e.from)!.phase).toBeLessThanOrEqual(layout.byId.get(e.to)!.phase);
    console.log(`ciel : ${Math.round(layout.width)} × ${Math.round(layout.height)}, ${layout.edges.length} traits dont ${layout.edges.filter((e) => e.cross).length} ponts, plus proches voisins à ${closest.toFixed(1)}`);
  });
});
