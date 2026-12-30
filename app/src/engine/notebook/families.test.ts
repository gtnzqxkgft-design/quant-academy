import fs from 'node:fs';
import path from 'node:path';
import { expect, it } from 'vitest';
import { CONSEILS } from './families';

it('chaque famille du carnet existe dans academy/content/erreurs.toml', () => {
  const toml = fs.readFileSync(path.resolve(process.cwd(), '../academy/content/erreurs.toml'), 'utf8');
  const known = new Set([...toml.matchAll(/^id = '(\w+)'/gm)].map((m) => m[1]));
  expect(Object.keys(CONSEILS).filter((id) => !known.has(id))).toEqual([]);
});
