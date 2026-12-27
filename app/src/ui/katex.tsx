// KaTeX in the browser, loaded on demand: only for what is computed on the device (the « Lu comme »
// preview of a typed answer, the expected answer). Everything from the content is rendered at build.

import { useEffect, useState } from 'react';

type KatexModule = typeof import('katex');
let katexModule: KatexModule | null = null;
let loading: Promise<KatexModule> | null = null;

export function loadKatex(): Promise<KatexModule> {
  if (katexModule) return Promise.resolve(katexModule);
  if (!loading) {
    loading = import('katex').then((mod) => {
      katexModule = mod;
      return mod;
    });
  }
  return loading;
}

function escapeHtml(text: string): string {
  return text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export function renderLatex(k: KatexModule, latex: string, display = false): string {
  try {
    return k.default.renderToString(latex, { throwOnError: false, displayMode: display, output: 'htmlAndMathml' });
  } catch {
    return escapeHtml(latex);
  }
}

/** Text with $…$ spans (grading.keyText) to HTML. */
export function renderMathText(k: KatexModule, text: string): string {
  const out: string[] = [];
  const re = /\$([^$]+)\$/g;
  let last = 0;
  for (let found = re.exec(text); found !== null; found = re.exec(text)) {
    out.push(escapeHtml(text.slice(last, found.index)));
    out.push(renderLatex(k, found[1]!));
    last = found.index + found[0].length;
  }
  out.push(escapeHtml(text.slice(last)));
  return out.join('');
}

export function useKatex(): KatexModule | null {
  const [mod, setMod] = useState<KatexModule | null>(katexModule);
  useEffect(() => {
    if (mod) return;
    let alive = true;
    void loadKatex().then((m) => { if (alive) setMod(m); });
    return () => { alive = false; };
  }, [mod]);
  return mod;
}

/** Inline maths from LaTeX; shows the source until KaTeX has loaded. */
export function Latex({ latex, className }: { latex: string; className?: string }) {
  const k = useKatex();
  if (!k) return <span className={className}>{latex}</span>;
  return <span className={className} dangerouslySetInnerHTML={{ __html: renderLatex(k, latex) }} />;
}

/** Text with $…$ spans. */
export function MathText({ text, className }: { text: string; className?: string }) {
  const k = useKatex();
  if (!k) return <span className={className}>{text.replace(/\$/g, '')}</span>;
  return <span className={className} dangerouslySetInnerHTML={{ __html: renderMathText(k, text) }} />;
}
