// Where a program is written, on a phone first (docs/quant_academy/V2.md §4.1): a transparent text field over the coloured
// code, so that the keyboard, the selection and the undo of the device stay those of any text; the signs of Python on keys of
// their own, just above the keyboard (in the bar of the card, ui/ActionBar.tsx), with the names already used. Letters are 16 px: under that,
// an iPhone zooms in.

import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState, type ChangeEvent, type KeyboardEvent as ReactKeyboardEvent } from 'react';
import { createPortal } from 'react-dom';
import { useCoarsePointer } from '../ui/answerField';
import { highlightLine } from '../ui/CodeBlock';
import { propres, noms, retrait, decale, TROU, hasBlock } from './texte';
import './python.css';

const LINE = 24;                                   // px, as in python.css
const MIN_LINES = 4;
const PAD = 10;

interface Key { label: string; aria?: string; act: (editor: Editor) => void }
interface Editor { insert: (before: string, after?: string) => void; shift: (right: boolean) => void }

const write = (before: string, after = '', aria?: string): Key => ({ label: after ? `${before} ${after}` : before.trim() || before, aria, act: (editor) => editor.insert(before, after) });
/** Signs written with two keys: the second touch goes against the first, without the spaces that each one brings. */
const PAIRS = new Set(['**', '//', '==', '<=', '>=', '+=', '-=', '*=', '/=']);
const RIGHT: Key = { label: '⇥', aria: 'décaler à droite', act: (editor) => editor.shift(true) };
const LEFT: Key = { label: '⇤', aria: 'décaler à gauche', act: (editor) => editor.shift(false) };
const [COLON, ROUND, QUOTES, EQUAL, UNDERSCORE, SQUARE] = [write(':', '', 'deux-points'), write('(', ')', 'parenthèses'), write('"', '"', 'guillemets'), write(' = ', '', 'égal'),
  write('_', '', 'tiret bas'), write('[', ']', 'crochets')];
const [CURLY, PLUS, MINUS, TIMES, OVER] = [write('{', '}', 'accolades'), write(' + ', '', 'plus'), write(' - ', '', 'moins'), write(' * ', '', 'fois'), write(' / ', '', 'divisé par')];
const [LESS, MORE, PERCENT, HASH, DOT, COMMA] = [write(' < ', '', 'plus petit que'), write(' > ', '', 'plus grand que'), write('%', '', 'pour cent'),
  write('#', '', 'dièse, pour un commentaire'), write('.', '', 'point'), write(', ', '', 'virgule')];
/** The first page has what the program needs most: with a block (a line that ends with « : »), the shift and its colon; without, the sums. */
const BLOCKS: Key[][] = [[RIGHT, COLON, ROUND, QUOTES, EQUAL, UNDERSCORE, SQUARE], [LEFT, CURLY, PLUS, MINUS, TIMES, OVER, LESS, MORE, PERCENT, HASH, DOT, COMMA]];
const SUMS: Key[][] = [[ROUND, QUOTES, EQUAL, PLUS, MINUS, TIMES, CURLY], [OVER, DOT, UNDERSCORE, COLON, COMMA, HASH, PERCENT, LESS, MORE, SQUARE, RIGHT, LEFT]];

function Keys({ source, caret, editor, blocks }: { source: string; caret: number; editor: Editor; blocks: boolean }) {
  const [page, setPage] = useState(0);
  const pages = blocks ? BLOCKS : SUMS;
  const { debut, liste } = useMemo(() => noms(source, caret), [source, caret]);
  return (
    <div className="qa-codekeys" role="group" aria-label="Signes de Python">
      {liste.length > 0 && (
        <div className="qa-codekeys-names">
          {liste.map((name) => <button key={name} type="button" tabIndex={-1} onClick={() => editor.insert(name.slice(debut.length))}>{name}</button>)}
        </div>
      )}
      <div className="qa-codekeys-signs" data-page={page}>
        {pages[page]!.map((key) => (
          <button key={key.label} type="button" tabIndex={-1} aria-label={key.aria} onClick={() => key.act(editor)}>{key.label}</button>
        ))}
        <button type="button" tabIndex={-1} aria-label={page === 0 ? 'autres signes' : 'premiers signes'} onClick={() => setPage(1 - page)}>⋯</button>
      </div>
    </div>
  );
}

/** How much of the bottom of the page the keyboard covers, kept in --qa-keyboard for the bar of the card. */
function useKeyboard(typing: boolean, onMove: () => void): void {
  useEffect(() => {
    const view = window.visualViewport;
    if (!typing || !view) return undefined;
    const root = document.documentElement;
    const place = () => {
      root.style.setProperty('--qa-keyboard', `${Math.max(0, Math.round(window.innerHeight - view.offsetTop - view.height))}px`);
      onMove();
    };
    place();
    view.addEventListener('resize', place);
    view.addEventListener('scroll', place);
    return () => {
      view.removeEventListener('resize', place);
      view.removeEventListener('scroll', place);
      root.style.removeProperty('--qa-keyboard');
    };
  }, [typing, onMove]);
}

export function CodeEditor({ id, value, onChange, locked = false, marked = null, onTyping, label = 'Ton programme', model = '' }: {
  id: string; value: string; onChange: (value: string) => void; locked?: boolean;
  marked?: number | null;                          // the line Python stopped at
  onTyping?: (typing: boolean) => void;            // typing on a touch screen: the keyboard is there
  label?: string;
  model?: string;                                  // a right program: which signs come first on the keys
}) {
  const area = useRef<HTMLTextAreaElement | null>(null);
  const zone = useRef<HTMLDivElement | null>(null);
  const coarse = useCoarsePointer();
  const [focused, setFocused] = useState(false);
  const [caret, setCaret] = useState(0);
  const reached = useRef(false);                   // touched once: the first blank is only selected then
  const leaving = useRef(false);                   // Escape, then Tab goes to the next control
  const wanted = useRef<number | null>(null);      // where the caret goes once the cleaned text is in place
  const typing = focused && coarse && !locked;
  const lines = value.split('\n');

  useEffect(() => { onTyping?.(typing); }, [typing, onTyping]);

  useLayoutEffect(() => {
    if (wanted.current === null) return;
    area.current?.setSelectionRange(wanted.current, wanted.current);
    wanted.current = null;
  }, [value]);

  /** The line being typed stays between the top bar and the keys, and its column inside the frame. */
  const follow = useCallback(() => {
    const field = area.current;
    const frame = zone.current;
    if (!field || !frame || document.activeElement !== field) return;
    const before = field.value.slice(0, field.selectionEnd);
    const top = field.getBoundingClientRect().top + PAD + (before.split('\n').length - 1) * LINE;
    const floor = (document.querySelector('.qa-actionbar')?.getBoundingClientRect().top ?? window.innerHeight) - 6;
    const ceiling = (document.querySelector('.qa-lessonbar')?.getBoundingClientRect().bottom ?? 0) + 6;
    if (top + LINE > floor) window.scrollBy(0, top + LINE - floor);
    else if (top < ceiling) window.scrollBy(0, top - ceiling);
    const letter = field.clientWidth > 0 ? Number.parseFloat(getComputedStyle(frame).getPropertyValue('--qa-letter')) || 9.6 : 9.6;
    const x = (before.length - before.lastIndexOf('\n') - 1) * letter;
    if (x < frame.scrollLeft) frame.scrollLeft = Math.max(0, x - 40);
    else if (x > frame.scrollLeft + frame.clientWidth - 30) frame.scrollLeft = x - frame.clientWidth + 60;
  }, []);
  useKeyboard(typing, follow);
  // A button touched while the keyboard is there does not take the focus: the bar would go down before the end of the touch, which
  // would then fall beside the button. What closes the keyboard is the action itself (useLancer.ts, leave).
  useEffect(() => {
    if (!typing) return undefined;
    const hold = (event: MouseEvent) => { if (event.target instanceof Element && event.target.closest('button')) event.preventDefault(); };
    document.addEventListener('mousedown', hold, true);
    return () => document.removeEventListener('mousedown', hold, true);
  }, [typing]);
  useEffect(follow, [value, caret, follow]);

  // The width of a letter of this font, to follow the caret sideways.
  useEffect(() => {
    const frame = zone.current;
    const context = document.createElement('canvas').getContext('2d');
    if (!frame || !context) return;
    context.font = getComputedStyle(area.current!).font;
    frame.style.setProperty('--qa-letter', String(context.measureText('0'.repeat(20)).width / 20));
  }, []);

  useEffect(() => {
    const moved = () => { if (document.activeElement === area.current && area.current) setCaret(area.current.selectionEnd); };
    document.addEventListener('selectionchange', moved);
    return () => document.removeEventListener('selectionchange', moved);
  }, []);

  /** Writes at the caret, as the keyboard would: the device can undo it. */
  const type = (text: string) => {
    const field = area.current!;
    field.focus({ preventScroll: true });
    if (text === '' ? document.execCommand('delete') : document.execCommand('insertText', false, text)) return;
    field.setRangeText(text, field.selectionStart, field.selectionEnd, 'end');
    field.dispatchEvent(new Event('input', { bubbles: true }));
  };
  const editor: Editor = {
    insert: (before, after = '') => {
      const field = area.current!;
      const to = field.selectionEnd;
      let from = field.selectionStart;
      if (from === to && field.value.slice(0, to).endsWith(TROU)) {          // just after a blank: it is what gets filled
        from -= TROU.length;
        field.setSelectionRange(from, to);
      }
      const chosen = field.value.slice(from, to).replace(TROU, '');
      const first = / (\S) $/.exec(field.value.slice(0, from))?.[1];
      if (chosen === '' && first !== undefined && PAIRS.has(first + before.trim())) {
        field.setSelectionRange(from - 2, to);
        type(`${first}${before.trim()} `);
        return;
      }
      // A sign between spaces does not double the one already there.
      const text = before.startsWith(' ') && /\s$/.test(field.value.slice(0, from)) && chosen === '' ? before.slice(1) : before;
      type(text + (after ? chosen : '') + after);
      if (after) {
        const at = from + text.length + chosen.length;
        field.setSelectionRange(at, at);
        setCaret(at);
      }
    },
    shift: (right) => {
      const field = area.current!;
      const change = decale(field.value, field.selectionStart, field.selectionEnd, right);
      if (change === null) return;
      field.setSelectionRange(change.de, change.a);
      type(change.texte);
      field.setSelectionRange(...change.choix);
      setCaret(change.choix[1]);
    },
  };

  /** The text of the field, with the signs of Python, and the caret after the same letter. */
  const put = (field: HTMLTextAreaElement, at: number): string => {
    const clean = propres(field.value);
    const caretAt = clean === field.value ? at : propres(field.value.slice(0, at)).length;
    if (clean !== field.value && clean === value) {                  // only a sign nobody sees was typed: nothing changes, so nothing would put the caret back
      field.value = clean;
      field.setSelectionRange(caretAt, caretAt);
    } else if (clean !== field.value) wanted.current = caretAt;
    onChange(clean);
    setCaret(caretAt);
    return clean;
  };
  const changed = (event: ChangeEvent<HTMLTextAreaElement>) => {
    const field = event.currentTarget;
    const native = event.nativeEvent as InputEvent;
    reached.current = true;
    const at = field.selectionEnd;
    if (native.isComposing) {
      onChange(field.value);
      return;
    }
    const clean = put(field, at);
    // A keyboard that says nothing of « Entrée » before the line is there: the next line gets its place now.
    if (native.inputType === 'insertLineBreak' || (native.inputType === 'insertText' && native.data === '\n')) {
      const space = retrait(clean.slice(0, at - 1));
      if (space !== '' && clean[at - 1] === '\n') setTimeout(() => type(space), 0);
    }
  };

  const pressed = (event: ReactKeyboardEvent<HTMLTextAreaElement>) => {
    if (event.nativeEvent.isComposing || event.ctrlKey || event.metaKey || event.altKey) return;
    const field = event.currentTarget;
    if (event.key === 'Escape') leaving.current = true;
    else if (event.key === 'Tab' && !leaving.current) {
      event.preventDefault();
      editor.shift(!event.shiftKey);
    } else if (event.key === 'Enter' && field.selectionStart === field.selectionEnd) {
      event.preventDefault();
      type(`\n${retrait(field.value.slice(0, field.selectionStart))}`);
    }
    if (event.key !== 'Escape' && event.key !== 'Shift') leaving.current = false;
  };

  /** The first time, the first blank is chosen: typing replaces it. */
  const reach = () => {
    const field = area.current;
    if (reached.current || !field || locked) return;
    reached.current = true;
    const at = field.value.indexOf(TROU);
    if (at >= 0) field.setSelectionRange(at, at + TROU.length);
  };

  const keys = typing ? document.querySelector('.qa-actionbar-keys') : null;
  return (
    <div className="qa-editor" data-locked={locked || undefined}>
      <div className="qa-editor-numbers" aria-hidden="true">
        {lines.map((_, k) => <span key={k} data-marked={marked === k + 1 || undefined}>{k + 1}</span>)}
      </div>
      <div className="qa-editor-zone" ref={zone}>
        <div className="qa-editor-page" style={{ minHeight: Math.max(MIN_LINES, lines.length) * LINE + 2 * PAD }}>
          <pre aria-hidden="true">
            {lines.map((line, k) => <span key={k} data-marked={marked === k + 1 || undefined}>{line ? highlightLine(line, String(k)) : '\u200b'}</span>)}
          </pre>
          <textarea id={id} ref={area} value={value} readOnly={locked} onChange={changed} onKeyDown={pressed} aria-label={label}
            onFocus={() => { setFocused(true); leaving.current = false; }} onBlur={() => setFocused(false)} onClick={reach}
            onKeyUp={(event) => { if (event.key === 'Tab') reach(); }}
            onCompositionEnd={(event) => put(event.currentTarget, event.currentTarget.selectionEnd)}      // a word of a keyboard with suggestions, or in Chinese, ends without another change
            maxLength={8000} rows={1} wrap="off" spellCheck={false} autoCapitalize="off" autoCorrect="off" autoComplete="off" inputMode="text" enterKeyHint="enter"
            data-gramm="false" />
        </div>
      </div>
      {keys && createPortal(<Keys source={value} caret={caret} editor={editor} blocks={hasBlock(model) || hasBlock(value)} />, keys)}
    </div>
  );
}
