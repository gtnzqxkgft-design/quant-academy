// Elements to put in order (question type `ordre`, V2.md §3.8). Three ways to move an element, the same result: the
// buttons « Monter » and « Descendre » (keyboard, finger, screen reader), and the grip on the left, dragged. The list
// starts in a wrong order (grading.startOrder): nothing is answered as long as nothing has moved. The lines of a program
// (forme 'code') are shown as they are written, their space at the start included; some can be swapped, and the order nearest
// to the student's says which are at their place.

import './order.css';
import { useEffect, useLayoutEffect, useRef, useState, type PointerEvent as ReactPointerEvent } from 'react';
import type { QPart } from '../content/types';
import { CODE, nearestOrder } from '../engine/grading';
import { highlightLine } from './CodeBlock';
import { spokenText } from './format';
import { Icon } from './icons';

interface Props {
  part: QPart;
  order: number[];                     // the elements as they stand: authored indexes
  onOrder: (order: number[]) => void;
  locked: boolean;
  verdict: 'correct' | 'incorrect' | null;   // after a check
  detail: boolean;                     // the question is closed: say which element is at its place
  label: string;
}

const textOf = (part: QPart, index: number): string => {
  const choice = part.choix[index]!;
  if (part.forme === CODE) return choice.texte_md.trim();
  return spokenText(choice.texte_html ?? choice.texte_md) || choice.texte_md;
};

/** `order` with the element at place `from` put at place `to`; unchanged when there is no such place. */
export function moved(order: readonly number[], from: number, to: number): number[] {
  const next = [...order];
  if (to < 0 || to >= next.length) return next;
  const [element] = next.splice(from, 1);
  next.splice(to, 0, element!);
  return next;
}

export function OrderList({ part, order, onOrder, locked, verdict, detail, label }: Props) {
  const list = useRef<HTMLOListElement | null>(null);
  const [dragged, setDragged] = useState<number | null>(null);        // the element, not its place
  const [said, setSaid] = useState('');
  // The button pressed keeps the focus once its row has moved (moving a node in the page drops it).
  const refocus = useRef<{ element: number; up: boolean } | null>(null);
  const live = useRef(order);
  live.current = order;
  const drop = useRef<(() => void) | null>(null);      // lets go of the element held
  useEffect(() => () => drop.current?.(), []);

  useLayoutEffect(() => {
    const wanted = refocus.current;
    if (wanted === null) return;
    refocus.current = null;
    const row = list.current?.querySelector<HTMLElement>(`[data-element="${wanted.element}"]`);
    row?.querySelectorAll<HTMLButtonElement>('.qa-order-move')[wanted.up ? 0 : 1]?.focus({ preventScroll: true });
    row?.scrollIntoView({ block: 'nearest' });
  }, [order]);

  const put = (element: number, to: number) => {
    const from = live.current.indexOf(element);
    if (to < 0 || to >= live.current.length || from === to) return;
    const next = moved(live.current, from, to);
    live.current = next;
    onOrder(next);
    setSaid(`${textOf(part, element)}\u202f: place ${to + 1} sur ${next.length}.`);
  };

  const step = (element: number, up: boolean) => {
    const to = live.current.indexOf(element) + (up ? -1 : 1);
    if (to < 0 || to >= live.current.length) return;
    refocus.current = { element, up };
    put(element, to);
  };

  const grab = (event: ReactPointerEvent<HTMLElement>, element: number) => {
    if (locked || event.button !== 0) return;
    event.preventDefault();
    const pointer = event.pointerId;
    setDragged(element);
    const move = (at: PointerEvent) => {
      if (at.pointerId !== pointer) return;
      const rows = [...(list.current?.children ?? [])].map((row) => row.getBoundingClientRect());
      const place = live.current.indexOf(element);
      const middle = (k: number) => rows[k]!.top + rows[k]!.height / 2;
      if (place > 0 && at.clientY < middle(place - 1)) put(element, place - 1);
      else if (place < rows.length - 1 && at.clientY > middle(place + 1)) put(element, place + 1);
      // Near an edge of the screen the page follows, one step at a time.
      const bar = document.querySelector('.qa-actionbar')?.getBoundingClientRect().top ?? window.innerHeight;
      if (at.clientY > bar - 40) window.scrollBy(0, 10);
      else if (at.clientY < 90) window.scrollBy(0, -10);
    };
    const end = (at: PointerEvent) => {
      if (at.pointerId === pointer) drop.current?.();
    };
    // On the window, without a pointer capture: the row held is moved in the page, which would end the capture.
    drop.current?.();
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', end);
    window.addEventListener('pointercancel', end);
    drop.current = () => {
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', end);
      window.removeEventListener('pointercancel', end);
      drop.current = null;
      setDragged(null);
    };
  };

  const code = part.forme === CODE;
  const best = detail ? nearestOrder(part, order) : null;
  return (
    <div data-order={order.join(',')} data-code={code || undefined}>
      <ol className="qa-order" aria-label={label} ref={list}>
        {order.map((element, place) => {
          const choice = part.choix[element]!;
          const right = best?.[place] === element;
          const state = verdict === 'correct' || (detail && right) ? 'correct' : verdict === 'incorrect' ? 'wrong' : undefined;
          return (
            <li key={element} className="qa-order-row" data-element={element} data-state={state} data-dragged={dragged === element || undefined}>
              {!locked && (
                <span className="qa-order-grip" aria-hidden="true" onPointerDown={(event) => grab(event, element)}><Icon name="grip" size={18} /></span>
              )}
              <span className="qa-order-place" aria-hidden="true">{place + 1}</span>
              {code ? <code className="qa-order-text">{highlightLine(choice.texte_md, String(element))}</code>
                : <span className="qa-order-text" dangerouslySetInnerHTML={{ __html: choice.texte_html ?? choice.texte_md }} />}
              {!locked && (
                <>
                  {/* At an end the button keeps the focus and does nothing: one press too many must not undo the last one. */}
                  <button type="button" className="qa-order-move" aria-disabled={place === 0} aria-label={`Monter${'\u202f'}: ${textOf(part, element)}`}
                    onClick={() => step(element, true)}><Icon name="chevron-up" size={20} /></button>
                  <button type="button" className="qa-order-move" aria-disabled={place === order.length - 1} aria-label={`Descendre${'\u202f'}: ${textOf(part, element)}`}
                    onClick={() => step(element, false)}><Icon name="chevron-down" size={20} /></button>
                </>
              )}
              {detail && (
                <span className="qa-order-mark"><Icon name={right ? 'check' : 'cross'} size={16} strokeWidth={2.5} />
                  <span className="sr-only">{right ? 'à sa place' : 'pas à sa place'}</span></span>
              )}
            </li>
          );
        })}
      </ol>
      {!locked && <p className="qa-hint qa-order-help">Le premier en haut. Déplace avec les flèches, ou fais glisser par la poignée.</p>}
      <p className="sr-only" role="status" aria-live="polite">{said}</p>
    </div>
  );
}

/** The elements in an order, read back: the answer given, or the one expected. */
export function OrderSaid({ items }: { items: readonly string[] }) {
  return (
    <ol className="qa-order-said">
      {items.map((html, k) => <li key={k}><span dangerouslySetInnerHTML={{ __html: html }} /></li>)}
    </ol>
  );
}
