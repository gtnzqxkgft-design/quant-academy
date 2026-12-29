// What is asked, set apart from what is told. The statements of the courses end with their question: « Exemple fictif. Un fonds
// vaut 100 M€. Combien vaut-il ? » The last sentence is then drawn large, the rest stays a text to read.

const TOLD = 210;             // longer than that, a last paragraph is a text, not a question

const SHORT = 110;            // a statement alone and that short is what is asked, whatever its last sign

const letters = (html: string): string => html.replace(/<span class="katex-mathml">[\s\S]*?<\/math><\/span>/g, '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();

const QUOTED = /^(\s*»)\s+\S/;

/** Where the last sentence starts in the inside of a paragraph, out of every tag and formula; -1 when there is only one. */
function lastSentence(inside: string): number {
  let depth = 0;
  let at = -1;
  for (let k = 0; k < inside.length; k += 1) {
    if (inside[k] === '<') {
      const end = inside.indexOf('>', k);
      if (end < 0) return -1;
      const tag = inside.slice(k, end + 1);
      if (tag.startsWith('</')) depth -= 1;
      else if (!tag.endsWith('/>') && !/^<(br|img|hr|wbr)\b/.test(tag)) depth += 1;
      k = end;
    } else if (depth === 0 && /[.!?]/.test(inside[k]!) && QUOTED.test(inside.slice(k + 1))) {
      k += QUOTED.exec(inside.slice(k + 1))![1]!.length;      // « … 11 %. » Quel est le problème ? : the quote closes its own sentence
      at = k + 1;
    } else if (depth === 0 && /[.!:]/.test(inside[k]!) && /^\s+\S/.test(inside.slice(k + 1)) && !/(^|\s)\p{Lu}$/u.test(inside.slice(0, k))) {
      if (inside[k] !== ':') at = k + 1;
    }
  }
  return at;
}

/** The HTML of a statement with its question marked `qa-demande`; the same HTML when nothing is clearly a question.
 *  `below` says that the parts below ask for themselves: the statement then only tells, unless it ends with a question. */
export function withQuestion(html: string | null | undefined, below = false): string {
  if (!html) return '';
  // A statement of one paragraph is written without its <p>; a table or a list at the end is no question.
  const alone = !/<(p|div|table|ul|ol|pre|figure|blockquote|h\d)\b/.test(html);
  const found = alone ? null : /<p>((?:(?!<\/?p\b)[\s\S])*)<\/p>\s*$/.exec(html);
  if (!alone && !found) return html;
  const before = found ? html.slice(0, found.index) : '';
  const inside = found ? found[1]! : html;
  const said = letters(inside);
  if (!/\?$/.test(said)) return alone && !below && said.length <= SHORT ? `<p class="qa-demande">${html}</p>` : html;      // « Calcule 15 - 5 + 3. »
  const cut = lastSentence(inside);
  const asked = cut < 0 ? inside : inside.slice(cut).trimStart();
  if (letters(asked).length > TOLD || asked === '') return html;
  return `${before}${cut < 0 ? '' : `<p>${inside.slice(0, cut)}</p>`}<p class="qa-demande">${asked}</p>`;
}
