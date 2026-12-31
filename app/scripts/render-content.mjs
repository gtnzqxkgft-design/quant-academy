#!/usr/bin/env node
// Renders the compiled content of the v2 app (docs/quant_academy/V2.md §3.1).
//
//   node scripts/render-content.mjs public/content        (from app/, after academy.tools.export_web)
//
// For every JSON file under the folder, every field whose name ends in `_md` (a string, an array of
// strings, or null) gets a sibling `_html` field placed right after it:
// - maths first: each $…$ and $$…$$ outside code is cut out (same reading as
//   academy/engine/content.py math_spans: a backslash escapes the next character, an unclosed $ opens
//   nothing), replaced by a marker, and rendered by KaTeX (output 'htmlAndMathml', throwOnError: true);
// - then Markdown by markdown-it (html: false): inline (no <p>) for titre_md, texte_md and the short
//   one-line strings, block otherwise;
// - French typography on the text outside maths and code: narrow no-break space (U+202F) before
//   ; : ! ? and inside « », no-break space before % and € (« 25 % », « en k€ »); the decimal comma is already in the content ({,} in maths);
//   the same spaces in the `titre` of a module, a chapter or a section, plain text the app shows as it is: a phone never
//   begins a line with « : »;
// - the KaTeX HTML is put back in place of the markers. KaTeX's MathML stays (screen readers read it);
//   only its <annotation> (a copy of the LaTeX source, read by no screen reader) is dropped, for size.
// - a number alone in a sentence ($1\,250{,}5$, $-3$) is written in the letters of the text, <span class="qa-n">: the digits of
//   KaTeX are smaller and thinner than the words around them. A fraction, a power, a unit, a percentage stay a formula.
// Same KaTeX input as v1 (Streamlit's st.markdown): no macros, \dfrac and {,} kept as written.
// An invalid formula stops the build with the file, the field and the formula. Files are rewritten in
// place, deterministically (same input, same bytes).
//
// A file with a `lang` (langues/<code>/S<n>.json, docs/quant_academy/LANGUES.md) has its characters wrapped in
// <span lang="zh-Hans">: without it, a phone may draw the Japanese form of some of them. Same for Japanese, Russian and Arabic.
//
// Last, fichiers.json (type ContentFiles): every chapter file, figure and spreadsheet file, and every language file and bundle
// of sounds, as the app will receive it, with its fingerprint and its size, and what python-engine.mjs prepared, when it did.
// The app keeps the courses on the device with it (src/offline/): it is written here because this script gives the files their
// last bytes.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import zlib from 'node:zlib';
import { createHash } from 'node:crypto';
import katex from 'katex';
import MarkdownIt from 'markdown-it';
import { ENGINE_DIR, ENGINE_FILE } from './python-engine.mjs';

const INLINE_FIELDS = new Set(['titre_md', 'texte_md']);
const SHORT_LINE = 240;                   // a one-line string at most this long is rendered inline
const NNBSP = ' ';
const MARK_OPEN = '';
const MARK_CLOSE = '';
const MARK_RE = /(\d+)/g;
const ANNOTATION_RE = /<annotation encoding="application\/x-tex">[\s\S]*?<\/annotation>/g;

const md = new MarkdownIt({ html: false, linkify: false, typographer: false, breaks: false });

// Inline code wraps between its words only: without this, a phone cuts a formula of a spreadsheet after
// any sign ( "<" at the end of a line, "&$F$1 on the next ). A longer word keeps the browser's breaks.
const CODE_WORD = 22;
const CODE_LONG = 12;                     // beyond, the verdict goes under a choice on a phone (.qa-word-long)
md.renderer.rules.code_inline = (tokens, index) => {
  const words = tokens[index].content.split(/( +)/).map((word) => {
    const safe = md.utils.escapeHtml(word);
    if (word.length > CODE_WORD || !/[^\p{L}\p{N}_ ]./u.test(word)) return safe;
    return `<span class="qa-word${word.length > CODE_LONG ? ' qa-word-long' : ''}">${safe}</span>`;
  });
  return `<code>${words.join('')}</code>`;
};

// « peut-on », « dis-tu », « y a-t-il » : a line never ends on the hyphen of a pronoun.
const PRONOUN = /(?<![\p{L}\p{N}-])\p{L}+(?:-t)?-(?:je|tu|ils?|elles?|on|ce|nous|vous|moi|toi|l[aeà]|les|être)(?![\p{L}\p{N}-])/gu;
// An error message of Python goes to the next line, as in a terminal: its most useful words are at the end of its longest line.
const PYTHON_SAYS = /^\s*(?:Traceback \(most recent call last\)|File "|\w+Error: )/m;
const fence = md.renderer.rules.fence;
md.renderer.rules.fence = (tokens, index, ...rest) => {
  const html = fence(tokens, index, ...rest);
  return tokens[index].info.trim() === 'text' && PYTHON_SAYS.test(tokens[index].content) ? html.replace('<pre>', '<pre class="qa-wrap">') : html;
};
md.renderer.rules.text = (tokens, index) =>
  md.utils.escapeHtml(tokens[index].content).replace(PRONOUN, '<span class="qa-word">$&</span>');

export class RenderError extends Error {}

// --- Maths segments (port of academy/engine/content.py code_spans and math_spans) --------------------

const FENCE_RE = /^(`{3,}|~{3,})(.*)$/;

function fenceOpen(line) {
  const found = FENCE_RE.exec(line);
  if (!found) return null;
  const fence = found[1];
  if (fence[0] === '`' && found[2].includes('`')) return null;
  return { char: fence[0], length: fence.length };
}

function fenceCloses(line, char, length) {
  const stripped = line.replace(/ +$/, '');
  return stripped.length >= length && stripped === char.repeat(stripped.length);
}

export function codeSpans(text) {
  const spans = [];
  let fence = null;
  let offset = 0;
  for (const line of text.split('\n')) {
    const end = offset + line.length;
    if (fence === null) {
      const opened = fenceOpen(line);
      if (opened) fence = { ...opened, start: offset };
    } else if (fenceCloses(line, fence.char, fence.length)) {
      spans.push([fence.start, end]);
      fence = null;
    }
    offset = end + 1;
  }
  if (fence !== null) spans.push([fence.start, text.length]);
  const blocks = spans.slice();
  let index = 0;
  while (index < text.length) {
    const inside = blocks.find(([start, stop]) => start <= index && index < stop);
    if (inside) {
      index = inside[1];
      continue;
    }
    if (text[index] === '`') {
      let run = 0;
      while (text[index + run] === '`') run += 1;
      const closing = new RegExp('(?<!`)`{' + run + '}(?!`)', 'g');
      closing.lastIndex = index + run;
      const found = closing.exec(text);
      if (found) {
        spans.push([index, found.index + found[0].length]);
        index = found.index + found[0].length;
        continue;
      }
      index += run;
      continue;
    }
    index += 1;
  }
  return spans.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
}

// [{start, end, tex, display}] with start/end around the delimiters.
export function mathSegments(text) {
  const code = codeSpans(text);
  const out = [];
  let index = 0;
  const size = text.length;
  while (index < size) {
    const inside = code.find(([start, stop]) => start <= index && index < stop);
    if (inside) {
      index = inside[1];
      continue;
    }
    const char = text[index];
    if (char === '\\') {
      index += 2;
      continue;
    }
    if (char === '$') {
      const delimiter = text.startsWith('$$', index) ? '$$' : '$';
      let cursor = index + delimiter.length;
      while (cursor < size && !text.startsWith(delimiter, cursor)) {
        cursor += text[cursor] === '\\' ? 2 : 1;
      }
      if (cursor >= size) {
        index += 1;
        continue;
      }
      out.push({
        start: index,
        end: cursor + delimiter.length,
        tex: text.slice(index + delimiter.length, cursor),
        display: delimiter === '$$',
      });
      index = cursor + delimiter.length;
      continue;
    }
    index += 1;
  }
  return out;
}

// --- French typography ---------------------------------------------------------------------------------

// « 69 EUR » is the content's plain-text notation (also in the v1): on screen, the French one, « 69 € »,
// « en euros », « 2 millions d'euros ». The pair « EUR/USD » and code are left as they are.
function frenchCurrency(text) {
  return text
    .replace(/\b(millions?|milliards?) EUR\b(?![\/A-Za-z])/g, "$1 d'euros")
    .replace(/\bM EUR\b(?![\/A-Za-z])/g, 'M€')
    .replace(/\ben EUR\b(?![\/A-Za-z])/g, 'en euros')
    .replace(new RegExp(`(\\d|${MARK_CLOSE})[   ]?EUR\\b(?![\\/A-Za-z])`, 'g'), '$1 €');
}

function frenchText(text) {
  return frenchCurrency(text)
    .replace(/[  ]+([;:!?])/g, NNBSP + '$1')
    .replace(new RegExp(`(\\ben|\\d|${MARK_CLOSE}) (?=[kM]?€|%)`, 'g'), '$1\u00a0')
    // « 30 000 » : un grand nombre ne se coupe pas en fin de ligne.
    .replace(/(\d) (?=\d{3}(?!\d))/g, '$1' + NNBSP)
    .replace(/«[  ]*/g, '«' + NNBSP)
    .replace(/[  ]*»/g, NNBSP + '»');
}

// Applies frenchText to the text between tags, outside <code> and <pre>.
function frenchHtml(html) {
  let depth = 0;
  return html.replace(/(<[^>]*>)|([^<]+)/g, (whole, tag, text) => {
    if (tag) {
      const found = /^<(\/?)(code|pre)\b/i.exec(tag);
      if (found) depth += found[1] ? -1 : 1;
      return tag;
    }
    return depth > 0 ? text : frenchText(text);
  });
}

// --- One Markdown string ---------------------------------------------------------------------------------

const warnings = [];
let currentLabel = '';            // file being rendered, for the warnings
let currentLang = '';             // `lang` of the file being rendered: the language of its Chinese characters

// Characters with the punctuation between them: 你好！我叫……。
const HAN_RUN = /[\p{Script=Han}《「『（](?:[\p{Script=Han}\u3001-\u303f\uff01-\uff5e…—]*[\p{Script=Han}\u3001-\u303f\uff01-\uff5e])?/gu;

// The other writings: whole phrases, spaces included. A Latin alphabet needs no mark to be drawn right.
const RUNS = {
  zh: HAN_RUN,
  ja: /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}「『](?:[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}ー\u3001-\u303f\uff01-\uff5e]*[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}ー\u3001-\u303f\uff01-\uff5e])?/gu,
  ru: /\p{Script=Cyrillic}[\p{Script=Cyrillic}\u0301]*(?:[ ,!?.-]+\p{Script=Cyrillic}[\p{Script=Cyrillic}\u0301]*)*/gu,
  ar: /[\u0600-\u06ff]+(?:[ .!]+[\u0600-\u06ff]+)*/gu,
};

/** The characters of `html` in a span with their language, outside the tags. Arabic also says its direction. */
export function markHan(html, lang) {
  const run = RUNS[lang.slice(0, 2)];
  if (!run) return html;
  const open = lang === 'ar' ? `<bdi lang="${lang}" dir="rtl">` : `<span lang="${lang}">`;
  const close = lang === 'ar' ? '</bdi>' : '</span>';
  return html.replace(/(<[^>]*>)|([^<]+)/g, (whole, tag, text) => tag ?? text.replace(run, `${open}$&${close}`));
}

const NUMBER = /^([+-])?(\d+(?:(?:\\[,; ]|~)\d{3})*)(?:\{,\}(\d+(?:(?:\\[,; ]|~)\d{1,3})*))?$/;

/** The number written in text when the formula is nothing more ('-1\,250{,}5' -> '−1 250,5'), else null. */
export function numberAlone(tex) {
  const found = NUMBER.exec(tex.trim());
  if (!found) return null;
  const [, sign, whole, decimals] = found;
  const digits = (part) => part.replace(/\\[,; ]|~/g, '\u202f');
  return (sign === '-' ? '\u2212' : sign ?? '') + digits(whole) + (decimals === undefined ? '' : `,${digits(decimals)}`);
}

export function renderMarkdown(source, { inline, where = '' } = {}) {
  const segments = mathSegments(source);
  const rendered = [];
  let text = '';
  let last = 0;
  for (const segment of segments) {
    text += source.slice(last, segment.start) + MARK_OPEN + rendered.length + MARK_CLOSE;
    last = segment.end;
    const number = segment.display ? null : numberAlone(segment.tex);
    if (number !== null) {
      rendered.push(`<span class="qa-n">${number}</span>`);
      continue;
    }
    try {
      rendered.push(
        katex.renderToString(segment.tex, {
          displayMode: segment.display,
          output: 'htmlAndMathml',
          throwOnError: true,
          strict: (code, message) => {
            warnings.push(`${currentLabel}${currentLabel ? ' : ' : ''}${where} : ${code} : ${message}`);
            return 'ignore';
          },
          trust: false,
        }).replace(ANNOTATION_RE, ''),
      );
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      throw new RenderError(`${where} : formule invalide « ${segment.tex} » : ${message}`);
    }
  }
  text += source.slice(last);
  let html = inline ? md.renderInline(text) : md.render(text).replace(/\n+$/, '');
  html = frenchHtml(html);
  if (currentLang) html = markHan(html, currentLang);
  return html.replace(MARK_RE, (whole, index) => {
    const value = rendered[Number(index)];
    if (value === undefined) throw new RenderError(`${where} : marqueur de formule perdu`);
    return value;
  });
}

function isInline(field, value) {
  if (INLINE_FIELDS.has(field)) return true;
  if (value.includes('\n') || value.length > SHORT_LINE) return false;
  return !/^\s*(?:[-*+]\s|\d{1,3}[.)]\s|#|>|\||```|~~~|\$\$)/.test(value);
}

function renderField(field, value, where) {
  if (value === null || value === undefined) return null;
  if (typeof value === 'string') {
    return renderMarkdown(value, { inline: isInline(field, value), where });
  }
  if (Array.isArray(value)) {
    return value.map((entry, index) => {
      if (typeof entry !== 'string') throw new RenderError(`${where}[${index}] : chaîne attendue`);
      return renderMarkdown(entry, { inline: isInline(field, entry), where: `${where}[${index}]` });
    });
  }
  throw new RenderError(`${where} : chaîne, tableau de chaînes ou null attendu`);
}

// Returns a copy of `value` with every `x_md` followed by `x_html` (an existing `x_html` is replaced), and French spaces in every `titre`.
export function renderValue(value, where) {
  if (Array.isArray(value)) return value.map((entry, index) => renderValue(entry, `${where}[${index}]`));
  if (value === null || typeof value !== 'object') return value;
  const out = {};
  const keys = Object.keys(value);
  for (const key of keys) {
    if (key.endsWith('_html') && keys.includes(key.slice(0, -5) + '_md')) continue;
    const entry = value[key];
    const here = where ? `${where}.${key}` : key;
    if (key.endsWith('_md')) {
      out[key] = entry;
      out[key.slice(0, -3) + '_html'] = renderField(key, entry, here);
    } else {
      out[key] = key === 'titre' && typeof entry === 'string' ? frenchText(entry) : renderValue(entry, here);
    }
  }
  return out;
}

// --- Files -------------------------------------------------------------------------------------------------

const FILES = 'fichiers.json';
const FINGERPRINT_HEX = 16;               // of the SHA-256, like the version of the manifest

function filesUnder(folder, suffix) {
  const found = [];
  for (const entry of fs.readdirSync(folder, { withFileTypes: true })) {
    const full = path.join(folder, entry.name);
    if (entry.isDirectory()) found.push(...filesUnder(full, suffix));
    else if (entry.isFile() && entry.name.endsWith(suffix)) found.push(full);
  }
  return found.sort();
}

const fingerprint = (data) => createHash('sha256').update(data).digest('hex').slice(0, FINGERPRINT_HEX);

/** Every file the app keeps under `folder`: path -> [fingerprint, bytes, bytes once compressed]. The spreadsheet files have a
 * key of their own: the app of 23 December 2026 refuses the whole list when `fichiers` names anything but a chapter file or a
 * figure, and passes over a key it does not know. A new kind of file goes under a new key, for the same reason: `langues` and
 * `sons`, left out while no language is published; `moteur`, Python, left out when python-engine.mjs has not run. */
export function contentFiles(folder) {
  const under = (part, suffix) => {
    const from = path.join(folder, part);
    return !fs.existsSync(from) ? [] : filesUnder(from, suffix).map((file) => {
      const data = fs.readFileSync(file);
      return [path.relative(folder, file).split(path.sep).join('/'), [fingerprint(data), data.length, zlib.gzipSync(data).length]];
    });
  };
  const files = {
    fichiers: Object.fromEntries([...under('chapters', '.json'), ...under('figures', '.svg')]),
    classeurs: Object.fromEntries(under('classeurs', '')),
  };
  for (const [key, suffix] of [['langues', '.json'], ['sons', '.bin']]) {
    const found = under(key, suffix);
    if (found.length > 0) files[key] = Object.fromEntries(found);
  }
  const engine = path.join(folder, ENGINE_DIR, ENGINE_FILE);
  if (fs.existsSync(engine)) files.moteur = JSON.parse(fs.readFileSync(engine, 'utf8'));
  return { version: fingerprint(JSON.stringify(files)), ...files };
}

export function renderFile(file, label = file) {
  currentLabel = label;
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  currentLang = typeof data.lang === 'string' ? data.lang : '';
  const out = renderValue(data, '');
  const text = JSON.stringify(out) + '\n';
  fs.writeFileSync(file, text, 'utf8');
  return Buffer.byteLength(text);
}

function main(argv) {
  const folder = argv[0];
  if (!folder || argv.length > 1) {
    process.stderr.write('usage : node scripts/render-content.mjs <dossier du contenu compilé>\n');
    return 2;
  }
  if (!fs.existsSync(folder) || !fs.statSync(folder).isDirectory()) {
    process.stderr.write(`dossier introuvable : ${folder}\n`);
    return 2;
  }
  const files = filesUnder(folder, '.json').filter((file) => ![FILES, path.join(ENGINE_DIR, ENGINE_FILE)].includes(path.relative(folder, file)));
  let total = 0;
  for (const file of files) {
    const label = path.relative(folder, file);
    try {
      total += renderFile(file, label);
    } catch (error) {
      if (error instanceof RenderError) {
        process.stderr.write(`Rendu refusé : ${label} : ${error.message}\n`);
        return 1;
      }
      throw error;
    }
  }
  if (warnings.length) {
    process.stderr.write(`${warnings.length} avertissement(s) KaTeX (mode strict) :\n`);
    for (const warning of warnings.slice(0, 20)) process.stderr.write(`  ${warning}\n`);
  }
  const index = contentFiles(folder);
  fs.writeFileSync(path.join(folder, FILES), JSON.stringify(index) + '\n', 'utf8');
  process.stdout.write(`${files.length} fichier(s) rendu(s) dans ${folder} (${(total / 1024).toFixed(0)} Ko).\n`);
  return 0;
}

const invoked = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(new URL(import.meta.url).pathname);
if (invoked) process.exitCode = main(process.argv.slice(2));
