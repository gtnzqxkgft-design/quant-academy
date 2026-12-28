// Python code with a light highlighting (keywords, strings, numbers, comments, calls) and line
// numbers. A tiny tokenizer is enough for the short programs of the cards.

import type { ReactNode } from 'react';

const KEYWORDS = new Set(['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue',
  'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda',
  'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']);

const TOKEN = /(#[^\n]*)|([rRbBfFuU]{0,2}"""[\s\S]*?"""|[rRbBfFuU]{0,2}'''[\s\S]*?'''|[rRbBfFuU]{0,2}"(?:\\.|[^"\\\n])*"|[rRbBfFuU]{0,2}'(?:\\.|[^'\\\n])*')|(\b\d[\d_]*(?:\.\d+)?(?:[eE][+-]?\d+)?\b)|([A-Za-z_][A-Za-z0-9_]*)/g;

export function highlightLine(line: string, keyPrefix: string): ReactNode[] {
  const out: ReactNode[] = [];
  let last = 0;
  let k = 0;
  TOKEN.lastIndex = 0;
  for (let m = TOKEN.exec(line); m !== null; m = TOKEN.exec(line)) {
    if (m.index > last) out.push(line.slice(last, m.index));
    const text = m[0];
    let cls: string | null = null;
    if (m[1]) cls = 'qa-tok-c';
    else if (m[2]) cls = 'qa-tok-s';
    else if (m[3]) cls = 'qa-tok-n';
    else if (m[4]) {
      if (KEYWORDS.has(text)) cls = 'qa-tok-k';
      else if (line[m.index + text.length] === '(') cls = 'qa-tok-f';
    }
    out.push(cls ? <span key={`${keyPrefix}-${k++}`} className={cls}>{text}</span> : text);
    last = m.index + text.length;
  }
  if (last < line.length) out.push(line.slice(last));
  return out;
}

export function CodeBlock({ code, caption = 'Python' }: { code: string; caption?: string }) {
  const lines = code.replace(/\n+$/, '').split('\n');
  return (
    <figure className="qa-code">
      <figcaption className="qa-code-head"><span>{caption}</span><span>{lines.length} ligne{lines.length > 1 ? 's' : ''}</span></figcaption>
      <pre aria-label="Code Python">
        <code>
          {lines.map((line, n) => (
            <span className="qa-code-line" key={n}>{line ? highlightLine(line, String(n)) : '\u200b'}</span>
          ))}
        </code>
      </pre>
    </figure>
  );
}
