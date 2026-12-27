// The figures of functions, chance, calculus and linear algebra compute what academy/tools/manip_maths.py and
// manip_analyse.py compute for the authors: same images, same probabilities, same series of draws, same exits of a band. The cases are written by
//     python3 -m academy.tools.golden_web --out app/tests/golden
// (not versioned): without them, this file is skipped.

import { existsSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import type { ManipSpec } from '../src/content/types';
import { numbers } from '../src/engine/manip/analyse';
import { isAnalysis, val, type Values } from '../src/engine/manip/base';
import { deviation, image, lawOf, mean, tail, totals } from '../src/engine/manip/maths';
import { mainCurve } from '../src/engine/manip/mathsFigure';

const FILE = new URL('./golden/manip.json', import.meta.url).pathname;

interface Case {
  valeurs: Values;
  montre: Record<string, number | null>;
}

function shown(spec: ManipSpec, values: Values): Record<string, number | null> {
  if (isAnalysis(spec)) return numbers(spec, values);
  if (spec.modele === 'fonction') {
    const y = image(mainCurve(spec, values), val(values, 'x'));
    return { image: Number.isNaN(y) ? null : y };
  }
  if (spec.modele === 'loi') {
    const law = lawOf(spec, values);
    return { esperance: mean(law), ecart_type: deviation(law), ...('seuil' in values ? { cumul: tail(law, val(values, 'seuil'), spec.cote!) } : {}) };
  }
  return { total: totals(spec)[val(values, 'n')]! };
}

describe.skipIf(!existsSync(FILE))('figures à manipuler : mêmes valeurs qu\'en Python', () => {
  const figures = existsSync(FILE) ? JSON.parse(readFileSync(FILE, 'utf-8')) as { figure: string; spec: ManipSpec; cas: Case[] }[] : [];
  for (const { figure, spec, cas } of figures) {
    it(figure, () => {
      for (const { valeurs, montre } of cas) {
        const got = shown(spec, valeurs);
        expect(Object.keys(got).sort()).toEqual(Object.keys(montre).sort());
        for (const [name, value] of Object.entries(montre)) {
          const where = `${name} pour ${JSON.stringify(valeurs)}`;
          if (value === null) expect(got[name], where).toBeNull();
          else expect(Math.abs(got[name]! - value), where).toBeLessThanOrEqual(1e-9 * Math.max(1, Math.abs(value)));
        }
      }
    });
  }
});
