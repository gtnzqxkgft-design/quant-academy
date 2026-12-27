// « Travail personnel » : something to write, record or build outside the app, then a checklist the student goes through
// alone (V2.md §3.3). It proves nothing to the app and says so: no notion, no star, nothing blocked. It can be put off,
// and what is ticked is kept in the log, so on every device. Until « C'est fait » or « plus tard », the ticks are a draft on
// this device: closing the card or the page loses none.

import { useEffect, useRef, useState } from 'react';
import { dropKv, getKv, setKv } from '../../store/db';
import { append, workSaid } from '../../store/events';
import { useWork } from '../../store/useWorks';
import { ActionBar, Sheet } from '../../ui/ActionBar';
import { FileOffer } from '../../ui/FileOffer';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { plural } from '../../ui/format';
import { After, CardFrame, continueAction, refOf, type CardProps } from './cards';
import { LATER, leaveLabel } from './FileCard';
import '../../ui/works.css';

interface Draft { edition: number; coches: number[] }

export function WorkCard({ chapter, card, domains, onNext, away = false }: CardProps) {
  const criteria = card.grille_html ?? card.grille_md ?? [];
  const record = useWork(chapter, card.id);
  const [ticked, setTicked] = useState<ReadonlySet<number>>(new Set());
  const [closed, setClosed] = useState(false);
  const touched = useRef(false);
  const startedAt = useRef(performance.now());

  const draftKey = `travail:${card.id}`;
  const sorted = (of: ReadonlySet<number>) => [...of].sort((a, b) => a - b);

  // What was ticked before, here or on another device, as long as nothing is changed on this screen: the draft first.
  useEffect(() => {
    let alive = true;
    void getKv<Draft>(draftKey).catch(() => undefined).then((draft) => {
      if (!alive || touched.current) return;
      const coches = draft?.edition === chapter.edition ? draft.coches : record?.coches;
      if (coches) setTicked(new Set(coches.filter((k) => k < criteria.length)));
    });
    return () => { alive = false; };
  }, [draftKey, chapter.edition, record, criteria.length]);

  const say = (etat: 'fait' | 'reporte') => {
    touched.current = true;
    void append(workSaid(refOf(chapter, card, away), 'travail', { etat, coches: sorted(ticked) },
      Math.round(performance.now() - startedAt.current)));
    void dropKv(draftKey).catch(() => undefined);
    startedAt.current = performance.now();
  };
  const toggle = (k: number) => {
    touched.current = true;
    const next = new Set(ticked);
    if (!next.delete(k)) next.add(k);
    setTicked(next);
    void setKv(draftKey, { edition: chapter.edition, coches: sorted(next) } satisfies Draft).catch(() => undefined);
  };
  const left = criteria.length - ticked.size;
  // Done once stays done: nothing is put off any more, the card only closes.
  const later = record?.etat === 'fait' ? { label: leaveLabel(away), onClick: () => onNext() }
    : { label: LATER, onClick: () => { say('reporte'); onNext(); } };

  return (
    <>
      <CardFrame card={card} domains={domains}
        headExtra={<span className="qa-hint qa-num">{plural(card.duree_min ?? 0, 'minute')}</span>}>
        {card.fichier && <FileOffer file={card.fichier} />}
        <fieldset className="qa-grid-list" disabled={closed}>
          <legend className="qa-section-label">Quand c'est fait, coche ce que ton travail contient vraiment</legend>
          {criteria.map((html, k) => (
            <label key={k} className="qa-check-row" data-on={ticked.has(k) ? 'true' : undefined}>
              {/* Entrée ticks too: it must not press « C'est fait » (ActionBar) while a criterion has the focus. */}
              <input type="checkbox" checked={ticked.has(k)} onChange={() => toggle(k)}
                onKeyDown={(event) => { if (event.key === 'Enter') { event.preventDefault(); toggle(k); } }} />
              <span className="qa-check-box" aria-hidden="true">{ticked.has(k) && <Icon name="check" size={15} strokeWidth={3} />}</span>
              <Html as="span" html={html} />
            </label>
          ))}
        </fieldset>
        <p className="qa-hint mt-4">Ici, c'est toi qui vérifies{'\u202f'}: ce travail ne rend aucune notion acquise et ne bloque pas la suite.</p>
        {closed && <After label="Et maintenant" html={card.apres_html} />}
      </CardFrame>
      <ActionBar
        sheet={closed ? (
          <Sheet tone="neutral" verdict={`${ticked.size} critère${ticked.size > 1 ? 's' : ''} sur ${criteria.length}`}>
            {left > 0 ? `Ce qui n'est pas coché reste à reprendre. Tu retrouves ce travail dans « Moi », à faire hors de l'app.`
              : 'Tous les critères y sont. Garde ce travail à portée de main.'}
          </Sheet>
        ) : null}
        secondary={closed ? null : later}
        primary={closed ? { ...continueAction(() => onNext()), settle: true }
          : { label: 'C\'est fait', onClick: () => { say('fait'); setClosed(true); }, disabled: ticked.size === 0 }} />
    </>
  );
}
