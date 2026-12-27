// The line breaks of formulas (mathBreaks.ts, styles.css) rely on a class name of KaTeX's output. KaTeX 0.19
// writes `katex-base` where older versions wrote `base`: a rule written for the old name does nothing, and nothing else fails.

import { readFileSync } from 'node:fs';
import katex from 'katex';
import { describe, expect, it } from 'vitest';
import { attachedAfter, attachedBefore, KATEX_PART } from './mathBreaks';

describe('line breaks in formulas', () => {
  it('uses the class name that this version of KaTeX gives to the parts of a formula', () => {
    const html = katex.renderToString('\\dfrac{90}{1} \\times \\sqrt{9} = \\Big(270\\Big)', { output: 'html' });
    expect(html.split(`class="${KATEX_PART}"`).length - 1).toBe(3);
    for (const name of ['mfrac', 'sqrt', 'delimsizing']) expect(html).toMatch(new RegExp(`class="[^"]*\\b${name}\\b`));
    expect(readFileSync(new URL('../styles.css', import.meta.url), 'utf-8')).toContain(`.katex-html .${KATEX_PART}:has(.mfrac, .sqrt, .delimsizing) {`);
  });
  it('keeps the unit and the punctuation after a formula, and the bracket before it', () => {
    for (const unit of ['cm/s', 'm/s', 'm/s²', 'km/h', 'km/s', 'm', 's', '€', '€/jour', '%']) {
      expect(attachedAfter(` ${unit} depuis le quai`)).toBe(` ${unit}`);
      expect(attachedAfter(`\u00a0${unit}, puis`)).toBe(`\u00a0${unit},`);
    }
    expect(attachedAfter(') et')).toBe(')');
    expect(attachedAfter('\u202f; puis')).toBe('\u202f;');
    for (const text of [' monte', ' sur la piste', ' m/s³', ' à 3 s']) expect(attachedAfter(text)).toBe('');
    expect(attachedBefore('la vitesse (')).toBe('(');
    expect(attachedBefore('le signe «\u202f')).toBe('«\u202f');
    expect(attachedBefore('la vitesse ')).toBe('');
  });
});
