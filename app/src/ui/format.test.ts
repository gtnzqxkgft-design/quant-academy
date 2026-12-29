// Durations never break at the end of a line, and a number alone is written in the letters of the text.
import { describe, expect, it } from 'vitest';
import { aboutDuration, dateTimeText, hoursText } from './format';
import { sentenceCase } from './bits';
// @ts-expect-error a script of the build, without types
import { numberAlone, renderMarkdown } from '../../scripts/render-content.mjs';

describe('durations', () => {
  it('keep their parts together', () => {
    expect(hoursText(25)).toBe('25\u00a0min');
    expect(hoursText(720)).toBe('12\u00a0h');
    expect(hoursText(115)).toBe('1\u00a0h\u00a055');
    expect(hoursText(65)).toBe('1\u00a0h\u00a005');
    expect(aboutDuration(25)).toBe('environ 25\u00a0min');
    expect(aboutDuration(150)).toBe('environ 2\u00a0h\u00a030');
    expect(aboutDuration(178)).toBe('environ 3\u00a0h');
    for (const words of [hoursText(115), dateTimeText(new Date(2026, 11, 17, 10, 5), new Date(2026, 11, 17)).split(' à ')[1]!]) expect(words).not.toContain(' ');
  });
});

describe('a number alone', () => {
  it('leaves KaTeX, with its sign and its spaces', () => {
    expect(numberAlone('9')).toBe('9');
    expect(numberAlone(' -3{,}5 ')).toBe('\u22123,5');
    expect(numberAlone('+1\\,250{,}75')).toBe('+1\u202f250,75');
    expect(numberAlone('19\\,068\\,840')).toBe('19\u202f068\u202f840');
    expect(numberAlone('0{,}333\\,3')).toBe('0,333\u202f3');
  });
  it('anything more stays a formula', () => {
    for (const tex of ['\\dfrac{1}{2}', '10^3', '5\\,\\%', '3\\,\\text{m}', 'x', '1 + 2', '4, 9', '-x', '1\\,2', '\\sqrt{2}', '3,5']) expect(numberAlone(tex)).toBeNull();
  });
});

it('the kind of a card reads in the letters of a sentence', () => {
  expect(sentenceCase('À RETENIR')).toBe('À retenir');
  expect(sentenceCase('Méthode')).toBe('Méthode');
});

describe('large numbers in a text', () => {
  it('stay on one line', () => {
    expect(renderMarkdown('Un bateau porte 30 000 tonnes et vaut 1 250 000 €.', { inline: true })).toContain('30\u202f000 tonnes et vaut 1\u202f250\u202f000');
    expect(renderMarkdown('En 2026 2027 et `10 000`', { inline: true })).toContain('10 000');
  });
});
