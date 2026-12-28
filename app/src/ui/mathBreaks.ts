// Where a line may break around and inside a formula. KaTeX draws inline math as inline blocks, and the
// browser may break a line between any of them: before a full stop, in the middle of « (2x + 1) », between
// « 18 » and « € ». Three rules:
// - a formula, the bracket before it, the unit and the punctuation after it go into a span that does not wrap
//   (.qa-nobr); in a long formula (more than 16 characters drawn, .qa-nobr-long) a <wbr> between its own parts lets
//   it wrap there, so that it never overflows. Letting the whole formula wrap would also free the break between
//   its last part and the unit: after an inline block, the browser looks at the block's own parent;
// - a short formula never wraps, and a long one never wraps inside a short pair of parentheses;
// - a short code span (an example of what to type: `-4x + 3`) never wraps.
// Only what comes from rendered HTML is touched (content, KaTeX output), never nodes React manages.

const PUNCTUATION = '[.,;:!?)\\]»%…]+';
const UNITS = '(?:M|k)?€(?:\\/jour)?|EUR|%|°C|°|km\\/h|km\\/s|[cm]?m\\/s²?|m\\/min|m²|m³|km²|km|cm|mm|m|kg|g|t|L|min|ms|h|s|J|kWh|MJ|N|kW|W|hPa|kPa|Pa|K|kpc|Mpc|pc|al|ua|ans?|jours?|secondes?|minutes?|heures?';
const LEADING = new RegExp(`^(?:[\\u202f\\u00a0 ](?:${UNITS})(?![\\p{L}\\d²³/])(?:[\\u202f\\u00a0]?${PUNCTUATION})?|[\\u202f\\u00a0]?${PUNCTUATION})`, 'u');
const OPENING = /(?:[([]|«[\u202f\u00a0 ]?)+$/u;
/** What the text after a formula starts with and must stay on its line: « km/h, », « ). », « ? ». */
export function attachedAfter(text: string): string {
  return LEADING.exec(text)?.[0] ?? '';
}
/** What the text before a formula ends with and must stay on its line: « ( », « « ». */
export function attachedBefore(text: string): string {
  return OPENING.exec(text)?.[0] ?? '';
}
/** Class of the parts of a formula in KaTeX's output (older versions: `base`); styles.css uses it as well. */
export const KATEX_PART = 'katex-base';
/** A formula, or a number alone written in the letters of the text (scripts/render-content.mjs). */
const FORMULA = '.katex, .qa-n';
const SHORT = 16;           // characters of the drawn formula: at most about 200 px wide
const SHORT_CODE = 24;

/** Parts of a long formula drawn between two parentheses go together: « (2x + 1) » is not cut. */
function groupParentheses(html: Element): void {
  const parts = [...html.children].filter((part) => part.classList.contains(KATEX_PART));
  let depth = 0;
  let group: Element[] = [];
  for (const part of parts) {
    group.push(part);
    for (const char of part.textContent ?? '') depth += char === '(' ? 1 : char === ')' ? -1 : 0;
    if (depth > 0) continue;
    if (group.length > 1 && group.reduce((sum, p) => sum + (p.textContent ?? '').length, 0) <= SHORT) {
      const wrapper = html.ownerDocument.createElement('span');
      wrapper.className = 'qa-nobr';
      html.insertBefore(wrapper, group[0]!);
      wrapper.append(...group);
    }
    depth = 0;
    group = [];
  }
}

/** In a span that does not wrap, the only places where a long formula may be cut: between its own parts. */
function openBetweenParts(html: Element): void {
  for (const part of [...html.children].slice(1)) html.insertBefore(html.ownerDocument.createElement('wbr'), part);
}

function glue(formula: Element): void {
  const parent = formula.parentElement;
  if (parent === null || parent.classList.contains('katex-display') || parent.classList.contains('qa-nobr')) return;
  const html = formula.querySelector('.katex-html');
  const long = (html?.textContent ?? '').length > SHORT;
  if (html !== null && long) groupParentheses(html);
  const next = formula.nextSibling;
  const before = formula.previousSibling;
  const after = next !== null && next.nodeType === Node.TEXT_NODE ? attachedAfter(next.nodeValue ?? '') : '';
  const ahead = before !== null && before.nodeType === Node.TEXT_NODE ? attachedBefore(before.nodeValue ?? '') : '';
  if (after === '' && ahead === '') {
    if (!long) formula.classList.add('qa-nobr');
    return;
  }
  const wrapper = formula.ownerDocument.createElement('span');
  wrapper.className = long ? 'qa-nobr qa-nobr-long' : 'qa-nobr';
  if (html !== null && long) openBetweenParts(html);
  parent.insertBefore(wrapper, formula);
  if (ahead !== '') {
    wrapper.append(formula.ownerDocument.createTextNode(ahead));
    before!.nodeValue = (before!.nodeValue ?? '').slice(0, -ahead.length);
  }
  wrapper.append(formula);
  if (after !== '') {
    wrapper.append(formula.ownerDocument.createTextNode(after));
    next!.nodeValue = (next!.nodeValue ?? '').slice(after.length);
  }
}

function keepCode(code: Element): void {
  if (code.closest('pre') === null && (code.textContent ?? '').length <= SHORT_CODE) code.classList.add('qa-nobr');
}

function scan(node: Node): void {
  if (node.nodeType !== Node.ELEMENT_NODE) return;
  const element = node as Element;
  if (element.matches(FORMULA)) glue(element);
  if (element.localName === 'code') keepCode(element);
  element.querySelectorAll(FORMULA).forEach(glue);
  element.querySelectorAll('code').forEach(keepCode);
}

/** Watches the app's tree: every formula added later (cards, reading, feedback) is glued as well. */
export function watchMathBreaks(root: HTMLElement): void {
  scan(root);
  new MutationObserver((records) => {
    for (const record of records) record.addedNodes.forEach(scan);
  }).observe(root, { childList: true, subtree: true });
}
