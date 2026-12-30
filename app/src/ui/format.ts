// French wording helpers for numbers, durations and dates.

/** Between the parts of a duration: « 1 h 55 » never breaks. */
const NBSP = '\u00a0';
export const NNBSP = ' ';

export function plural(n: number, one: string, many: string = one + 's'): string {
  return `${n.toLocaleString('fr-FR')} ${n > 1 ? many : one}`;
}

/** 180 -> 'environ 3 h', 150 -> 'environ 2 h 30', 25 -> 'environ 25 min' (the spaces inside are non-breaking). */
export function aboutDuration(minutes: number): string {
  if (minutes < 60) return `environ ${Math.max(1, Math.round(minutes))}${NBSP}min`;
  const h = Math.floor(minutes / 60);
  const m = Math.round((minutes - h * 60) / 5) * 5;
  return m > 0 && m < 60 ? `environ ${h}${NBSP}h${NBSP}${String(m).padStart(2, '0')}` : `environ ${m === 60 ? h + 1 : h}${NBSP}h`;
}

export function capitalize(text: string): string {
  return text.charAt(0).toLocaleUpperCase('fr-FR') + text.slice(1);
}

/** 'Mercredi 16 décembre'. */
export function longDate(date: Date = new Date()): string {
  return capitalize(new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).format(date));
}

/** Plain text of rendered HTML (for titles in short lines). */
export function plainText(html: string | null | undefined): string {
  if (!html) return '';
  const doc = new DOMParser().parseFromString(html, 'text/html');
  doc.querySelectorAll('.katex-mathml').forEach((node) => node.remove());
  return (doc.body.textContent ?? '').replace(/\s+/g, ' ').trim();
}

// --- an accessible name for rendered HTML whose only content is a formula (a sorting pill: ℕ, ℤ, …) ---

const DOUBLE_STRUCK: Record<string, string> = { N: 'ℕ', Z: 'ℤ', Q: 'ℚ', R: 'ℝ', C: 'ℂ' };

function grouped(text: string): string {
  return text.length > 1 ? `(${text})` : text;
}

/** Linear text of a MathML tree: -2^2, (-12)/4, √2, ℕ. */
function speak(node: Element): string {
  const kids = [...node.children];
  switch (node.localName) {
    case 'annotation':
      return '';
    case 'mi': case 'mn': case 'mo': case 'mtext': {
      const text = node.textContent ?? '';
      return node.getAttribute('mathvariant') === 'double-struck' ? [...text].map((c) => DOUBLE_STRUCK[c] ?? c).join('') : text;
    }
    case 'msup':
      return `${speak(kids[0]!)}^${grouped(speak(kids[1]!))}`;
    case 'msub':
      return `${speak(kids[0]!)}_${grouped(speak(kids[1]!))}`;
    case 'mfrac':
      return `${grouped(speak(kids[0]!))}/${grouped(speak(kids[1]!))}`;
    case 'msqrt':
      return `√${grouped(kids.map(speak).join(''))}`;
    default:
      return kids.map(speak).join('');
  }
}

/** Text of rendered HTML with each formula written out linearly (for aria-label). */
export function spokenText(html: string | null | undefined): string {
  if (!html) return '';
  const doc = new DOMParser().parseFromString(html, 'text/html');
  doc.querySelectorAll('.katex').forEach((formula) => {
    const math = formula.querySelector('math');
    formula.replaceWith(doc.createTextNode(math ? speak(math) : formula.textContent ?? ''));
  });
  return (doc.body.textContent ?? '').replace(/\s+/g, ' ').trim();
}

// Units of the content as the student reads them: the content writes currency codes ('EUR', 'M EUR'),
// the screen says it in words. Any other unit is shown as written.
const UNIT_WORDS: Record<string, string> = {
  EUR: 'euros',
  'M EUR': 'millions d\'euros',
  'millions EUR': 'millions d\'euros',
  'Md EUR': 'milliards d\'euros',
};

export function unitLabel(unite: string): string {
  return UNIT_WORDS[unite.trim()] ?? unite;
}

/** Minutes as hours: 250 -> '4 h 10', 720 -> '12 h', 25 -> '25 min'. */
export function hoursText(minutes: number): string {
  const total = Math.max(0, Math.round(minutes));
  if (total < 60) return `${total}${NBSP}min`;
  const h = Math.floor(total / 60);
  const m = total - h * 60;
  return m === 0 ? `${h}${NBSP}h` : `${h}${NBSP}h${NBSP}${String(m).padStart(2, '0')}`;
}

/** 'aujourd'hui à 10 h 05', 'demain à 9 h 00', else 'jeudi 17 décembre à 10 h 05'; the day alone at midnight. */
export function dateTimeText(date: Date, now: Date = new Date()): string {
  const start = (d: Date) => new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
  const days = Math.round((start(date) - start(now)) / 86_400_000);
  const day = days === 0 ? 'aujourd\'hui' : days === 1 ? 'demain'
    : new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).format(date);
  if (date.getHours() === 0 && date.getMinutes() === 0) return day;
  return `${day} à ${date.getHours()}${NBSP}h${NBSP}${String(date.getMinutes()).padStart(2, '0')}`;
}

/** 'Algèbre : calcul, équations et inéquations' -> 'Algèbre' (a module named in a button, a sentence or the sky). The space
 * before the colon is a non-breaking one in the compiled content (scripts/render-content.mjs). */
export function daysAgo(days: number): string {
  if (days <= 0) return "aujourd'hui";
  if (days === 1) return 'hier';
  if (days < 14) return `il y a ${days} jours`;
  return days < 60 ? `il y a ${Math.round(days / 7)} semaines` : `il y a ${Math.round(days / 30)} mois`;
}

export function shortTitle(title: string): string {
  return title.split(/\s:\s/)[0]!;
}

/** Module codes never reach the screen: « démontrée en PHYS-202 » reads « démontrée en « Mécanique » ». */
export function namedModules(text: string, modules: readonly { id: string; titre: string }[]): string {
  return text.replace(/\b[A-Z]{2,5}-\d{3}\b/g, (code) => {
    const title = shortTitle(modules.find((module) => module.id === code)?.titre ?? '').replace(/\s*\(optionnel\)\s*$/, '');
    return title ? `«\u00a0${title}\u00a0»` : 'un autre module';
  });
}

/** The first ones by name, the rest counted: 'Fractions ; Puissances et 3 autres'. */
export function someOf(names: readonly string[], shown = 2): string {
  const rest = names.length - shown;
  return names.slice(0, shown).join(' ; ') + (rest > 0 ? ` et ${rest} autre${rest > 1 ? 's' : ''}` : '');
}
