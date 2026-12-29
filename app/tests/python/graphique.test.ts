import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import { Graphique, MARQUE, morceaux, type Dessin } from '../../src/python/Graphique';

const LINE: Dessin = { s: [{ g: 'courbe', x: [0, 1], y: [100, 110, null, 120], t: '-', r: true, n: 'Alba' }, { g: 'niveau', x: [0, 1], y: [100, 100], t: '--' }], titre: 'Base 100', legende: true };
const draw = (dessin: Dessin) => renderToStaticMarkup(createElement(Graphique, { dessin }));

describe('le dessin d\'un programme', () => {
  it('sépare ce qui est écrit de ce qui est dessiné', () => {
    expect(morceaux(`avant\n${MARQUE}${JSON.stringify(LINE)}\n1\n2`)).toEqual(['avant', LINE, '1\n2']);
    expect(morceaux('graphique {}')).toEqual(['graphique {}']);
    expect(morceaux(`${MARQUE}{coupé`)).toEqual([`${MARQUE}{coupé`]);
  });

  it('coupe la courbe là où une valeur manque', () => {
    const html = draw(LINE);
    expect(html).toContain('aria-label="Graphique : Base 100. 2 séries : Alba."');
    expect(html.match(/ d="(M[^"]*L[^"]*M[^"]*)"/)).not.toBeNull();
    expect(html).not.toContain('NaN');
  });

  it.each<[string, Dessin]>([
    ['un histogramme', { s: [{ g: 'histogramme', x: [1, 2, 3], y: [1, 3], t: '' }] }],
    ['des barres nommées', { s: [{ g: 'barres', x: [0, 1], y: [4, -2], t: '' }], noms: ['banque', 'santé'] }],
    ['un nuage', { s: [{ g: 'points', x: [1, 2], y: [3, null], t: '', p: true }] }],
    ['une échelle logarithmique', { s: [{ g: 'courbe', x: [0, 1], y: [0, 10, 1000], t: '-', r: true }], ly: true }],
    ['une seule valeur', { s: [{ g: 'courbe', x: [2], y: [5], t: '-' }] }],
    ['rien de lisible', { s: [{ g: 'courbe', x: [0], y: [null], t: '-' }] }],
  ])('dessine %s sans nombre impossible', (_, dessin) => {
    expect(draw(dessin)).not.toMatch(/NaN|Infinity/);
  });
});
