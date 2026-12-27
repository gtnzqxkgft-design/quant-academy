// « Je connais cette section » (docs/quant_academy/V2.md §5): three questions on the notions of the section, one try
// each, no hint. Three right: its cards are passed. The first error ends the test: the section starts, with the notion
// missed named.

import { useEffect, useRef, useState } from 'react';
import type { Answers, ChapterContent, ChapterInfo, ChapterPractice } from '../../content/types';
import { PER_SECTION } from '../../engine/known/counts';
import { notionTitle } from '../../engine/lesson/plan';
import { appendAll, cardSkipped, sectionTested } from '../../store/events';
import type { ChapterProgress } from '../../store/derive';
import { ActionBar } from '../../ui/ActionBar';
import { ELSEWHERE, PutAway } from '../../ui/bits';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { Correction, gradePaper, PaperQuestion, type Graded } from '../work/Paper';

export interface SectionPaper {
  section: number;
  tentative: number;
  questions: { kp: string; item: string }[];
}

/** The cards of a section still to do: those a passed test skips. */
export function openCards(chapter: ChapterContent, section: number, progress: ChapterProgress | undefined): string[] {
  return (chapter.sections[section]?.cards ?? []).map((card) => card.id).filter((id) => {
    const record = progress?.cards.get(id);
    return !record?.done && !record?.skipped;
  });
}

/** Its test was closed by itself, handed in elsewhere: the verdict, and the way on when the section is known. */
export function SectionTestedElsewhere({ passed, onNext }: { passed: boolean; onNext: () => void }) {
  return (
    <PutAway focus data-section-elsewhere={passed ? 'connue' : 'manquee'}>
      Cette section a déjà été testée {ELSEWHERE}{passed ? <>{'\u202f'}: elle est connue, ses cartes sont passées.{' '}
        <button type="button" className="font-semibold underline underline-offset-2" onClick={onNext}>Continuer après cette section</button></>
        : ', et manquée. Commence-la ici.'}
    </PutAway>
  );
}

export function SectionTest({ chapter, info, paper, given, practice, progress, onKnown, onPassed, onStart, onElsewhere }: {
  chapter: ChapterContent; info: ChapterInfo; paper: SectionPaper; practice: ChapterPractice; progress: ChapterProgress | undefined;
  given: number;                                                       // tests of this section already in the log
  onKnown: () => void; onPassed: () => void; onStart: () => void;      // onKnown: as soon as it is passed, before the button
  onElsewhere: () => void;                                             // handed in elsewhere while it was open here
}) {
  const [index, setIndex] = useState(0);
  const [result, setResult] = useState<{ passed: boolean; miss: Graded | null; cards: number } | null>(null);
  const graded = useRef<Graded[]>([]);
  const started = useRef(Date.now());
  const section = chapter.sections[paper.section]!;
  const next = chapter.sections[paper.section + 1];
  const current = paper.questions[index]!;
  const question = practice.questions[current.item]!;
  // The same test was handed in elsewhere meanwhile: its verdict stands, and the lesson says what follows.
  const elsewhere = result === null && given >= paper.tentative;
  useEffect(() => { if (elsewhere) onElsewhere(); }, [elsewhere, onElsewhere]);

  const answer = (value: Answers | null) => {
    const [mark] = gradePaper([question], { [question.id]: value }, info, undefined, new Date());
    // The notion is the one the question was drawn for (its review pool), whatever the question says of itself.
    const { repli: _repli, ...entry } = mark!.result;
    const one: Graded = { ...mark!, result: { ...entry, kp: current.kp } };
    graded.current = [...graded.current, one];
    const right = one.result.statut === 'correct';
    if (right && index + 1 < paper.questions.length) {
      setIndex(index + 1);
      return;
    }
    const cards = right ? openCards(chapter, paper.section, progress) : [];
    void appendAll([
      sectionTested({
        section: `${chapter.id}.${section.id}`, chapitre: chapter.id, edition: chapter.edition, tentative: paper.tentative,
        questions: graded.current.map((g) => g.result), reussi: right, duree_ms: Date.now() - started.current,
      }),
      ...cards.map((id) => cardSkipped({ id, edition: chapter.edition }, 'section_connue')),
    ]);
    if (right) onKnown();
    setResult({ passed: right, miss: right ? null : one, cards: cards.length });
  };

  if (result) {
    const missed = result.miss ? notionTitle(chapter, current.kp) : '';
    return (
      <>
        <article className="qa-card qa-enter" data-kind="resultat-section" data-passed={result.passed ? 'true' : 'false'}>
          <span className="qa-tag"><Icon name="flag-check" size={17} strokeWidth={2} />{result.passed ? 'Section connue' : 'Section à faire'}</span>
          <h2 className="qa-card-title">{section.titre}</h2>
          {result.passed ? (
            <>
              <p className="mt-4">{PER_SECTION} réponses justes sur {PER_SECTION}{'\u202f'}: {result.cards > 1 ? `ses ${result.cards} cartes sont passées` : 'sa dernière carte est passée'}. Les notions vérifiées entrent dans tes révisions{'\u202f'}: première révision demain.</p>
              {next && (
                <div className="qa-after">
                  <p className="qa-section-label">Ensuite</p>
                  <p className="mt-1 font-semibold">{next.titre}</p>
                  <p className="qa-hint mt-0.5">{plural(next.cards.length, 'carte')}</p>
                </div>
              )}
            </>
          ) : (
            <>
              <p className="mt-4">{missed ? <>Notion manquée{'\u202f'}: <strong>{missed}</strong>. </> : null}La section la traite{'\u202f'}: tu la commences à sa première carte.</p>
              {result.miss && <div className="mt-5"><Correction graded={result.miss} index={index} points={false} /></div>}
            </>
          )}
        </article>
        <ActionBar primary={result.passed ? { label: next ? 'Section suivante' : 'Continuer', onClick: onPassed, arrow: true, settle: true }
          : { label: 'Commencer la section', onClick: onStart, arrow: true, settle: true }} />
      </>
    );
  }
  return (
    <PaperQuestion key={current.item} tag={`Question ${index + 1} sur ${paper.questions.length}`} question={question} initial={null}
      lastLabel={index + 1 >= paper.questions.length ? 'Terminer' : null} onAnswer={(a) => answer(a)} onSkip={() => answer(null)} />
  );
}
