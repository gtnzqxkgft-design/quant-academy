// Displays HTML rendered at build time by render-content.mjs (Markdown + KaTeX, html: false in
// markdown-it, so the only markup is the renderer's). Never used for text typed by the student.

import { useEffect, useRef, type ElementType } from 'react';

const SCROLLERS = 'pre, .katex-display, table';

/** A block that scrolls sideways (long formula, code, table) must be reachable with the keyboard. */
function markScrollers(root: HTMLElement): void {
  root.querySelectorAll<HTMLElement>(SCROLLERS).forEach((el) => {
    if (el.scrollWidth > el.clientWidth + 1) {
      if (el.tabIndex !== 0) el.tabIndex = 0;
    } else if (el.hasAttribute('tabindex')) {
      el.removeAttribute('tabindex');
    }
  });
}

export function Html({ html, as: Tag = 'div', className }: { html: string | null | undefined; as?: ElementType; className?: string }) {
  const ref = useRef<HTMLElement | null>(null);
  useEffect(() => {
    const root = ref.current;
    if (!root || !html || !root.querySelector(SCROLLERS)) return;
    markScrollers(root);
    if (typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(() => markScrollers(root));
    observer.observe(root);
    return () => observer.disconnect();
  }, [html]);
  if (!html) return null;
  return <Tag ref={ref} className={className} dangerouslySetInnerHTML={{ __html: html }} />;
}
