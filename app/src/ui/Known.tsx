// « Je connais déjà » (docs/quant_academy/V2.md §5): one quiet action that opens two choices, each explained in one
// sentence: check it with questions, or set it aside without a test. No further confirmation: both can be undone.

import { useEffect, useId, useRef, useState, type RefObject } from 'react';
import { Link } from 'wouter';
import { dateTimeText } from './format';
import { Icon, type IconName } from './icons';

export interface KnownChoice {
  title: string;
  text: string;
  icon: IconName;
  action: string;             // data-action, for the tests
  href?: string;
  onClick?: () => void;
  sub?: readonly KnownChoice[];   // the row opens these choices under it
}                             // neither href, onClick nor sub: said, not offered (the text gives the date)

function ChoiceRow({ choice }: { choice: KnownChoice }) {
  const [open, setOpen] = useState(false);
  const id = useId();
  const sub = useRef<HTMLDivElement>(null);
  useEffect(() => { if (open) sub.current?.scrollIntoView({ block: 'nearest', behavior: 'auto' }); }, [open]);
  const active = choice.href !== undefined || choice.onClick !== undefined || choice.sub !== undefined;
  const inner = (
    <>
      <span className="qa-block-icon" aria-hidden="true"><Icon name={choice.icon} size={19} /></span>
      <span className="flex-1 min-w-0">
        <span className="qa-row-title block">{choice.title}</span>
        <span className="qa-row-meta block">{choice.text}</span>
      </span>
      {active && <Icon name="chevron-right" size={18} className="qa-known-mark text-ink-2 flex-none" />}
    </>
  );
  if (!active) return <div className="qa-row" data-action={choice.action} data-locked="true">{inner}</div>;
  if (choice.href) return <Link href={choice.href} className="qa-row" data-action={choice.action}>{inner}</Link>;
  if (!choice.sub) return <button type="button" className="qa-row w-full text-left" data-action={choice.action} onClick={choice.onClick}>{inner}</button>;
  return (
    <>
      <button type="button" className="qa-row w-full text-left" data-action={choice.action} aria-expanded={open} aria-controls={open ? id : undefined}
        onClick={() => setOpen((value) => !value)}>{inner}</button>
      {open && <div className="qa-known-sub" id={id} ref={sub}>{choice.sub.map((c) => <ChoiceRow key={c.action} choice={c} />)}</div>}
    </>
  );
}

/** The choices, one row each (a link or a button). */
export function KnownChoices({ choices, id }: { choices: readonly KnownChoice[]; id?: string }) {
  const list = useRef<HTMLDivElement>(null);
  // Opened at the bottom of the screen, the choices come into view: nothing opens out of sight.
  useEffect(() => { list.current?.scrollIntoView({ block: 'nearest', behavior: 'auto' }); }, []);
  return <div className="qa-list qa-known-list" id={id} ref={list}>{choices.map((choice) => <ChoiceRow key={choice.action} choice={choice} />)}</div>;
}

export function Known({ label, choices, action, className = '' }: { label: string; choices: readonly KnownChoice[]; action: string; className?: string }) {
  const [open, setOpen] = useState(false);
  const id = useId();
  return (
    <div className={`qa-known ${className}`} data-open={open ? 'true' : undefined}>
      <button type="button" className="qa-btn qa-btn-quiet qa-known-toggle" aria-expanded={open} aria-controls={open ? id : undefined}
        data-action={action} onClick={() => setOpen((value) => !value)}>
        {label}<Icon name="chevron-right" size={16} strokeWidth={2.25} className="qa-known-mark" />
      </button>
      {open && <KnownChoices id={id} choices={choices} />}
    </div>
  );
}

/** The two choices of a chapter. `opens`: its quiz was missed, the next try waits until then. */
export function chapterChoices(chapterId: string, hasQuiz: boolean, opens: Date | null, onAside: () => void): KnownChoice[] {
  const verify: KnownChoice = opens
    ? { title: 'Le vérifier', icon: 'flag', action: 'verifier-attend',
      text: `Quiz manqué\u202f: prochain essai ${dateTimeText(opens)}. D'ici là, la leçon traite ce que tu as manqué.` }
    : { title: 'Le vérifier', icon: 'flag', action: 'verifier-chapitre', href: `/quiz/${chapterId}`,
      text: 'Le quiz du chapitre, sans faire les cartes\u202f: réussi, le chapitre est compris.' };
  return [
    ...(hasQuiz ? [verify] : []),
    { title: 'Passer sans test', icon: 'arrow-right', action: 'passer-chapitre', onClick: onAside,
      text: 'Il n\'est plus proposé, n\'allume aucune étoile et n\'ajoute aucune révision. Tu le reprends quand tu veux.' },
  ];
}

/** A gesture that takes its own button off the screen hands the focus over: call the function returned with the
 * selector of what comes next, inside `root`; it gets the focus as soon as it is there, and is brought into view (with
 * its whole card on the home page): the choices that were open above or below it are gone, so the page has moved. */
export function useFocusNext(root: RefObject<HTMLElement | null>): (selector: string) => void {
  const wanted = useRef<string | null>(null);
  useEffect(() => {
    if (wanted.current === null) return;
    const target = root.current?.querySelector<HTMLElement>(wanted.current);
    if (!target) return;
    wanted.current = null;
    target.focus({ preventScroll: true });
    (target.closest('.qa-hero') ?? target).scrollIntoView({ block: 'nearest' });
  });
  return (selector) => { wanted.current = selector; };
}
