// Heights of the « manipuler » card, in CSS pixels, known before its script is loaded: the room is kept, and
// the question under the figure never moves.

import type { ManipSpec } from '../../content/types';

const FIGURE_HEIGHT: Readonly<Record<ManipSpec['modele'], number>> = {
  position: 292, vecteurs: 280, acceleration: 316, pas_a_pas: 264, fonction: 292, loi: 268, frequence: 288,
  secante: 300, limite: 288, combinaison: 280, matrice: 284,
};
export const SLIDER_ROW = 70;
/** Under this height of the screen (a short phone, a laptop), the drawing is a little lower: the slider comes sooner. */
export const LOW_SCREEN = 850;

export function figureHeight(modele: ManipSpec['modele'], screen: number): number {
  return FIGURE_HEIGHT[modele] - (screen > 0 && screen < LOW_SCREEN ? 40 : 0);
}

/** The values and the formulas under a figure: one row of values on most screens, two when they are long. */
function valuesRoom(spec: ManipSpec): number {
  const less = (spec.sans ?? []).filter((name) => name !== 'formule').length;      // values that this figure does not write
  if (spec.modele === 'loi' && less === 2 && !spec.cote) return 28;
  // Measured on phones 360 and 390 px wide (app/e2e/manipuler.mjs, « analyse-etroit »).
  const written = spec.sans?.includes('formule') ? 0 : spec.fonction?.formule_md.includes('frac{') ? 53 : 34;
  if (spec.modele === 'secante') {
    const values = 2 + (spec.sans?.includes('image') ? 0 : 2) - (spec.sans?.includes('derivee') ? 1 : 0) + (spec.approximation ? 2 : 0);
    return written + 14 + 54 * Math.ceil(values / 2) + (spec.curseurs.some((s) => s.nom === 'a') ? 0 : 27);
  }
  if (spec.modele === 'limite') return written + ('delta' in spec.valeurs ? 100 : 152);
  if (spec.modele === 'combinaison') return 193;
  if (spec.modele === 'matrice') {
    const [v, area] = ['vx' in spec.valeurs, !spec.sans?.includes('aire')];
    return Math.max(70, 33 * (2 + Number(v) + Number(area))) + 12 + (v || (area && !spec.masquer.includes('aire')) ? 28 : 0);
  }
  if (spec.modele !== 'fonction') return spec.famille === 'pari' || (spec.unites['x'] && spec.cote) ? 122 : 72;
  return ((spec.famille === 'trinome' && less < 2) || (spec.compare && less === 0) ? 122 : 72) + (spec.sans?.includes('formule') ? 0 : spec.compare ? 48 : 28);
}

/** The room to keep while the figure loads. */
export function roomFor(spec: ManipSpec, screen: number): number {
  const rows = spec.modele === 'matrice' ? Math.ceil(spec.curseurs.length / 2) : spec.curseurs.length;      // two by two, as the matrix
  return figureHeight(spec.modele, screen) + valuesRoom(spec) + rows * SLIDER_ROW;
}
