// Every experiment of the Studio runs to its end in the real Python of the app, shows something, and depends on nothing that is not there.

import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { loadPyodide } from 'pyodide';
import { beforeAll, describe, expect, it } from 'vitest';
import type { Lancer } from '../../src/python/python';
import { outilsDe } from '../../src/python/python';
import { morceaux } from '../../src/python/Graphique';
import { EXPERIENCES } from '../../src/screens/studio/experiences';

const lab = (name: string): string => readFileSync(fileURLToPath(new URL(`../../../academy/lab/${name}.py`, import.meta.url)), 'utf-8');
let lancer: (source: string) => Lancer;

beforeAll(async () => {
  const python = await loadPyodide();
  for (const name of ['epreuve', 'terminal', 'graphique', 'scipy_court', 'pytest_court']) python.FS.writeFile(`/home/pyodide/${name}.py`, lab(name));
  python.runPython(`
import json, os, epreuve
def appelle(source):
    os.makedirs('/essai', exist_ok=True)
    os.chdir('/essai')
    return json.dumps(epreuve.lancer(source, {'limite_s': 12, 'tours': 2_000_000}, []), ensure_ascii=False)
`);
  const call = python.globals.get('appelle') as (source: string) => string;
  lancer = (source) => JSON.parse(call(source)) as Lancer;
}, 60_000);

describe('Studio', () => {
  it('has one name each', () => {
    expect(new Set(EXPERIENCES.map((one) => one.id)).size).toBe(EXPERIENCES.length);
  });
  it.each(EXPERIENCES.map((one) => [one.id, one] as const))('%s', (_id, one) => {
    expect(outilsDe(one.code)).toBeNull();
    const seen = lancer(one.code);
    expect(seen.erreur, JSON.stringify(seen.erreur)).toBeNull();
    expect(seen.etat).toBe('fini');
    expect(seen.sortie.trim()).not.toBe('');
    const drawn = morceaux(seen.sortie).filter((part) => typeof part !== 'string').length + (seen.dessins?.length ?? 0);
    if (one.code.includes('plt.show()')) expect(drawn).toBeGreaterThan(0);
    if (process.env.VOIR) console.log(`== ${one.id}\n${morceaux(seen.sortie).filter((part) => typeof part === 'string').join('')}`);
  });
});
