// A program to write (docs/quant_academy/V2.md §4.1), with the same pieces as any other question: useQuestionRun.tsx hands over to this hook when a
// question is one. « Lancer » is free and never counted; « Vérifier » runs the tests, and only « juste » and « faux » count as a try.
// The card never closes by itself: the student corrects as long as he likes, and may see the solution after two counted tries, or
// four checks of any kind. What he types is kept on the device (table kv, `code:<id>`) until the question is over.

import { Fragment, useEffect, useRef, useState, type ReactNode } from 'react';
import type { Programme, Question, TestCode } from '../content/types';
import { grade } from '../engine/grading';
import { HYPERCORRECTION, HYPERCORRECTION_LATER, MAX_TRIES, solutionHtml } from '../engine/lesson/attempt';
import type { QuestionRun, RunOptions } from '../screens/lesson/useQuestionRun';
import { db, dropKv, getKv, setKv } from '../store/db';
import { append, cardAnswered, hintRevealed, solutionRevealed, type CardStatus, type Confidence as Level } from '../store/events';
import { Sheet, type Action } from '../ui/ActionBar';
import { CodeBlock } from '../ui/CodeBlock';
import { Confidence } from '../ui/Confidence';
import { Html } from '../ui/Html';
import { Icon } from '../ui/icons';
import { plural } from '../ui/format';
import { CodeEditor } from './CodeEditor';
import { verdictDit, virgule, type Dit } from './erreurs';
import { lastRight } from './mine';
import { check, stop, type Verdict } from './python';
import { Dessins, Explication, Phrase, Sortie } from './Sortie';
import { TryIt } from './TryIt';
import { leave, useLancer } from './useLancer';
import { usePython } from './usePython';

const DRAFT_MS = 500;
const SHORT_OUTPUT = 8;                             // a longer expected output has a line of its own
const CHECKS_MAX = 4;                              // « Voir la solution » at this check, whatever the verdicts

export const programOf = (question: Question): Programme | null => (question.parts.length === 1 ? question.parts[0]!.programme ?? null : null);

/** What is kept of a program being written. The one that was right is in his answer. */
const draftKey = (question: Question): string => `code:${question.id}`;

function Test({ test, ok }: { test: TestCode; ok: boolean | undefined }) {
  const about = test.tolerance === '0' ? '' : ' environ';
  const lines = test.attendu.replace(/\n+$/, '').split('\n');
  const alone = test.sortie && (lines.length > 1 || lines[0]!.length > SHORT_OUTPUT);
  return (
    <li data-ok={ok}>
      <span className="qa-tests-mark" aria-hidden="true">{ok === undefined ? null : <Icon name={ok ? 'check' : 'cross'} size={16} strokeWidth={2.5} />}</span>
      <span>
        {test.avec !== null && <>Avec {test.avec.trim().split('\n').map((line) => <Fragment key={line}><code className="qa-codeword">{line}</code>, </Fragment>)}</>}
        {test.sortie ? <>{test.avec === null ? 'Le' : 'le'} programme doit afficher</> : <><code className="qa-codeword">{test.appel}</code> doit donner{about}</>}
        {alone ? <>{'\u202f'}:<code className="qa-codeword qa-tests-lines">{lines.join('\n')}</code></> : <>{' '}<code className="qa-codeword">{lines[0]}</code></>}
        {ok !== undefined && <span className="sr-only">{ok ? ', réussi' : ', pas encore'}</span>}
      </span>
    </li>
  );
}

export function useCodeRun(question: Question, options: RunOptions, reviewable: boolean): QuestionRun {
  const { card, kp, confiance, closesCard, context = 'lecon' } = options;
  const collect = options.mode === 'collect';
  const part = question.parts[0]!;
  const programme = part.programme!;
  const given = options.initial?.[part.id];
  const [source, setSource] = useState(typeof given === 'string' && given !== '' ? given : programme.depart);
  const [undo, setUndo] = useState<string | null>(null);         // what « Repartir du début » put away
  const [before, setBefore] = useState<string | null>(null);     // his program, when he comes back to a card already done
  const [verdict, setVerdict] = useState<{ verdict: Verdict; dit: Dit; warning: Dit['phrase'] | null } | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [tries, setTries] = useState(0);
  const [checks, setChecks] = useState(0);
  const [firstTry, setFirstTry] = useState<boolean | null>(null);
  const [ended, setEnded] = useState<'juste' | 'lu' | null>(null);
  const [hintsShown, setHintsShown] = useState(0);
  const [confidence, setConfidence] = useState<Level | null>(null);
  const [asked, setAsked] = useState(false);                     // « Vérifier » without a confidence: it is below the program, often out of sight
  const [typing, setTyping] = useState(false);
  const since = useRef(performance.now());
  const counted = useRef<string | null>(null);                    // the program of the last counted try
  const after = useRef<HTMLDivElement | null>(null);
  const root = useRef<HTMLDivElement | null>(null);
  const python = usePython(true, programme.depart);
  const free = useLancer(programme, source);
  const running = free.running;
  const closed = ended !== null;
  const answers = { [part.id]: source === programme.depart && collect ? '' : source };

  // ---- the draft ------------------------------------------------------------------------------------------------

  const key = draftKey(question);
  const draft = useRef<{ text: string | null; dirty: boolean }>({ text: null, dirty: false });
  useEffect(() => {
    if (collect) return undefined;                 // the paper keeps its own answers
    let alive = true;
    void getKv<string>(key).then((text) => {
      if (alive && typeof text === 'string' && !draft.current.dirty) setSource(text);
    }).catch(() => undefined);
    const save = () => {
      const { text, dirty } = draft.current;
      if (!dirty) return;
      draft.current.dirty = false;
      void (text === null ? dropKv(key) : setKv(key, text)).catch(() => undefined);
    };
    const hidden = () => { if (document.visibilityState === 'hidden') save(); };
    const timer = window.setInterval(save, DRAFT_MS);
    document.addEventListener('visibilitychange', hidden);
    window.addEventListener('pagehide', save);
    return () => {
      alive = false;
      window.clearInterval(timer);
      document.removeEventListener('visibilitychange', hidden);
      window.removeEventListener('pagehide', save);
      save();
    };
  }, [key, collect]);
  const keep = (text: string | null) => { draft.current = { text, dirty: true }; };
  const [cardId, edition] = [card?.id ?? '', card?.edition ?? 0];
  const mine = context === 'lecon' && !collect && card !== null && !card.hors_lecon && options.carte !== 'recap';      // elsewhere he has to find it again
  useEffect(() => {
    if (!mine) return undefined;
    let alive = true;
    void db.events.where('ref_id').equals(cardId).toArray().then((events) => { if (alive) setBefore(lastRight(events, question.id, edition, part.id)); }).catch(() => undefined);
    return () => { alive = false; };
  }, [question.id, part.id, mine, cardId, edition]);

  const write = (text: string) => {
    setSource(text);
    setUndo(null);
    setVerdict(null);                              // the marked line and the ticks were those of the program before
    setNotice(null);
    free.clear();
    keep(text === programme.depart ? null : text);
  };
  const onAnswers = useRef(options.onAnswers);
  onAnswers.current = options.onAnswers;
  useEffect(() => { onAnswers.current?.({ [part.id]: source }); }, [source, part.id]);

  const replace = (text: string) => {
    const now = source;
    write(text);
    setUndo(now === programme.depart ? null : now);
  };

  // ---- a check ----------------------------------------------------------------------------------------------------

  /** One try, or the end on the solution, for the lesson or for the screen that keeps its own events. */
  const say = (statut: CardStatus, essai: number, final: boolean, errorTag: string | null) => {
    const elapsed = Math.round(performance.now() - since.current);
    since.current = performance.now();
    if (context === 'lecon' && card !== null) {
      void append(cardAnswered({
        card_id: card.id, edition: card.edition, question_id: question.id, raw: { [part.id]: source.slice(0, 8000) }, statut, essai, confiance: confidence, error_tag: errorTag,
        duree_ms: elapsed, final: closesCard && final, kp, ...(options.carte ? { carte: options.carte } : {}),
        ...(hintsShown > 0 ? { indices: hintsShown } : {}), ...(card.hors_lecon ? { hors_lecon: true as const } : {}),
      }));
      return;
    }
    options.onTry?.({
      attempt: essai, statut, right: statut === 'correct', final, raw: { [part.id]: source.slice(0, 8000) }, confidence, errorTag, hints: hintsShown, elapsed, solution: statut === 'lu',
    });
  };

  const verify = async () => {
    if (running) return;
    leave();
    setNotice(null);
    if (source.trim() === programme.depart.trim()) {
      setNotice('Change d\'abord le programme : c\'est encore celui du départ.');
      return;
    }
    if (confiance && confidence === null) {
      setAsked(true);
      root.current?.querySelector('.qa-program-sure')?.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      return;
    }
    const found = await free.go(() => check(source, programme));
    if (found === null) return;
    free.clear();
    setChecks((n) => n + 1);
    const dit = verdictDit(found, programme, source);
    const result = grade(question, { [part.id]: source }, found).parts[0]!;
    const right = result.status === 'correct';
    const same = counted.current === source;
    setVerdict({ verdict: found, dit: same && !right ? { ...dit, note: 'C\'est le même programme qu\'à ton dernier essai : il ne compte pas deux fois.' } : dit, warning: right ? null : virgule(source)?.dit ?? null });
    if (result.status !== 'correct' && (result.status !== 'incorrect' || same)) return;
    counted.current = source;
    const attempt = tries + 1;
    setTries(attempt);
    if (attempt === 1) setFirstTry(right);
    say(right ? 'correct' : 'incorrect', attempt, right, result.error_tag);
    if (!right) return;
    setEnded('juste');
    keep(null);
  };

  const showSolution = () => {
    leave();
    void append(solutionRevealed(context === 'lecon' ? card : null, question.id, context));
    say('lu', Math.max(1, tries), true, null);
    if (firstTry === null) setFirstTry(false);
    setEnded('lu');
    keep(null);
  };

  const hintsHtml = question.indices_html ?? [];
  const showHint = () => {
    void append(hintRevealed(context === 'lecon' ? card : null, question.id, hintsShown, context));
    setHintsShown((n) => n + 1);
  };

  // What the program printed is what to look at, just above the sheet; else the program, whole when there is room for it, from its first line
  // otherwise, and at least the line said wrong. Then the solution, once it is there.
  useEffect(() => {
    if (verdict === null && free.seen === null) return undefined;
    const frame = requestAnimationFrame(() => {
      const bar = document.querySelector('.qa-actionbar')?.getBoundingClientRect().top ?? window.innerHeight;
      const place = (selector: string) => root.current?.querySelector(selector)?.getBoundingClientRect();
      const [printed, program, marked] = [place('.qa-run'), place('.qa-editor'), place('.qa-editor-numbers [data-marked]')];
      const ceiling = (document.querySelector('.qa-lessonbar')?.getBoundingClientRect().bottom ?? 0) + 8;
      const floor = bar - 12;
      const overlap = printed ? printed.bottom - floor
        : program ? Math.max(Math.min(program.bottom - floor, program.top - ceiling), marked ? marked.bottom - floor : -Infinity) : 0;
      if (overlap > 0) window.scrollBy({ top: overlap, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
    return () => cancelAnimationFrame(frame);
  }, [verdict, free.seen]);
  useEffect(() => {
    if (ended === null) return;
    after.current?.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }, [ended]);

  // ---- view -----------------------------------------------------------------------------------------------------------

  const said = verdict?.dit ?? free.seen?.dit ?? null;
  const warning = verdict?.warning ?? free.seen?.warning ?? null;
  const visible = programme.tests.map((test, k) => ({ test, k })).filter(({ test }) => !test.cache);
  const hidden = programme.tests.length - visible.length;
  const results = verdict?.verdict.etat === 'juste' || verdict?.verdict.etat === 'faux' ? verdict.verdict.tests : [];
  const files = Object.entries(programme.fichiers);
  const solution = solutionHtml(question);
  const mayRead = !closed && !collect && (tries >= MAX_TRIES || checks >= CHECKS_MAX);
  const mayHint = !closed && !collect && hintsShown < hintsHtml.length && (options.hintButton || checks > 0);
  const waiting = python.etat === 'demarre' && running;
  const stopping = free.slow && python.etat === 'ici';
  const cannot = python.etat !== 'ici' && python.etat !== 'demarre';
  const pythonButton = python.geste && <button type="button" className="qa-btn qa-btn-secondary mt-3" onClick={python.geste.faire}>{python.geste.label}</button>;
  const launchButton = (
    <button type="button" className="qa-btn qa-btn-secondary" onClick={() => (stopping ? stop() : void free.launch())} disabled={cannot} data-action="lancer">
      {stopping ? 'Arrêter' : 'Lancer'}
    </button>
  );

  const view: ReactNode = (
    <div className="qa-question qa-program" ref={root} data-python={python.etat} data-verdict={verdict?.verdict.etat} data-tries={tries}>
      {options.number && <p className="qa-section-label">{options.number}</p>}
      {options.showStatement !== false && <Html html={question.enonce_html} className="qa-prose" />}
      {files.map(([name, text]) => (
        <details key={name} className="qa-program-file" open={text.split('\n').length <= 6}>
          <summary>Fichier <code className="qa-codeword">{name}</code></summary>
          <pre className="qa-output" tabIndex={0}>{text.replace(/\n$/, '')}</pre>
        </details>
      ))}
      <CodeEditor id={`${question.id}-code`} value={source} onChange={write} locked={closed || running} marked={said?.ligne ?? null} onTyping={setTyping} model={programme.corrige} />
      <p className="qa-hint qa-keyboard-only mt-2">Tab décale la ligne. Échap, puis Tab, sort du programme.{collect ? '' : ' Ctrl + Entrée vérifie.'}</p>
      {!closed && (undo !== null || source !== programme.depart || mayHint || mayRead || collect || before !== null) && (
        <div className="qa-program-acts">
          {collect && launchButton}
          {undo !== null ? <button type="button" className="qa-btn qa-btn-quiet" onClick={() => write(undo)}>Annuler</button>
            : source !== programme.depart && <button type="button" className="qa-btn qa-btn-quiet" onClick={() => replace(programme.depart)} disabled={running}><Icon name="rewind" size={16} />Repartir du début</button>}
          {before !== null && before !== source && undo === null && <button type="button" className="qa-btn qa-btn-quiet" onClick={() => replace(before)} disabled={running} data-action="reprendre"><Icon name="code" size={16} />Reprendre mon programme</button>}
          {mayHint && <button type="button" className="qa-btn qa-btn-quiet" onClick={showHint}><Icon name="help" size={16} />{hintsShown === 0 ? 'Un indice' : 'Indice suivant'}</button>}
          {mayRead && <button type="button" className="qa-btn qa-btn-quiet" onClick={showSolution} disabled={running} data-action="solution"><Icon name="eye" size={16} />Voir la solution</button>}
        </div>
      )}
      {hintsShown > 0 && (
        <div className="qa-hints">
          {hintsHtml.slice(0, hintsShown).map((html, k) => (
            <div key={k} className="qa-hint-box qa-rise">
              <p className="qa-section-label">{hintsHtml.length > 1 ? `Indice ${k + 1} sur ${hintsHtml.length}` : 'Indice'}</p>
              <Html html={html} className="qa-prose" />
            </div>
          ))}
        </div>
      )}
      {notice !== null && <p className="qa-notice" role="alert"><Icon name="help" size={18} />{notice}</p>}
      {/* Under the program while the keys take the place of the sheet, and in a quiz, whose bar has none. */}
      {said === null && !closed && (typing || collect) && python.titre !== '' && (
        <div className="qa-program-said"><p className="qa-section-label">{python.titre}</p><p>{python.texte}</p>{!running && pythonButton}</div>
      )}
      {said !== null && !closed && (typing || collect) && (
        <div className="qa-program-said"><p className="qa-section-label">{said.titre}</p><Explication dit={said} /></div>
      )}
      {warning !== null && <p className="qa-notice"><Icon name="alert" size={18} /><span><Phrase pieces={warning} /></span></p>}
      {free.seen !== null && <Sortie lancer={free.seen.lancer} appels={free.appels} />}
      {verdict !== null && 'dessins' in verdict.verdict && <Dessins dessins={verdict.verdict.dessins} />}
      <ul className="qa-tests" aria-label="Ce que ton programme doit donner">
        {visible.map(({ test, k }) => <Test key={k} test={test} ok={results[k]?.ok} />)}
        {hidden > 0 && (
          <li className="qa-hint" data-ok={ended === 'juste' || undefined}>
            <span className="qa-tests-mark" aria-hidden="true">{ended === 'juste' && <Icon name="check" size={16} strokeWidth={2.5} />}</span>
            <span>Et {plural(hidden, 'test')} que tu ne {ended === 'juste' ? 'voyais' : 'vois'} pas{ended === 'juste' && <span className="sr-only">, réussi{hidden > 1 ? 's' : ''}</span>}.</span>
          </li>
        )}
      </ul>
      {confiance && (
        <div className="qa-program-sure">
          {asked && confidence === null && <p className="qa-notice" role="alert"><Icon name="help" size={18} />Avant de vérifier, dis si tu es sûr de ton programme.</p>}
          <Confidence value={confidence} onChange={setConfidence} locked={closed || tries > 0} />
        </div>
      )}
      {closed && (
        <div className="qa-after qa-rise" ref={after}>
          <p className="qa-section-label">{ended === 'juste' ? 'Méthode' : 'Solution'}</p>
          {source.trim() !== programme.corrige.trim() && <CodeBlock code={programme.corrige} caption={ended === 'juste' ? 'Une autre écriture juste' : 'Un programme juste'} />}
          {solution && <Html html={solution} className="qa-prose mt-3" />}
          <TryIt code={source} programme={programme} mine />
        </div>
      )}
    </div>
  );

  // ---- sheet and actions ------------------------------------------------------------------------------------------------

  const sure = confidence === 'sur';
  let sheet: ReactNode | null = null;
  if (ended === 'juste') sheet = <Sheet tone="ok" verdict="Juste." />;
  else if (ended === 'lu') sheet = <Sheet tone="neutral" verdict="Solution affichée">Compare-la avec ton programme, ligne par ligne.</Sheet>;
  else if (said !== null) {
    const wrong = verdict?.verdict.etat === 'faux';
    sheet = <Sheet tone={wrong ? 'retry' : 'neutral'} verdict={said.titre} note={wrong && sure ? (reviewable ? HYPERCORRECTION : HYPERCORRECTION_LATER) : undefined}><Explication dit={said} /></Sheet>;
  } else if (waiting) sheet = <Sheet tone="neutral" verdict="Python démarre…" />;
  else if (python.titre !== '') {
    sheet = (
      <Sheet tone="neutral" verdict={python.titre}>
        <p>{python.texte}</p>
        {options.onLater && pythonButton}
      </Sheet>
    );
  }

  let primary: Action = { label: 'Vérifier', onClick: () => void verify(), disabled: cannot || source.trim() === '' };
  let secondary: Action | null = { label: 'Lancer', onClick: () => void free.launch(), disabled: cannot || source.trim() === '' };
  if (closed) secondary = null;
  else if (stopping && !collect) {
    primary = { label: 'Arrêter', onClick: stop };
    secondary = null;
  } else if (collect) {
    primary = { label: 'Valider', onClick: () => options.onCollect?.(answers), disabled: source.trim() === '' || source === programme.depart || running };
    secondary = null;
  } else if (cannot && python.etat !== 'lecture') {
    // Nothing can be run here now. The lesson goes on, and offers this card again (« Plus tard »).
    if (options.onLater) secondary = { label: 'Plus tard', onClick: options.onLater };
    else secondary = null;
    if (!options.onLater && python.geste) primary = { label: python.geste.label, onClick: python.geste.faire };
  }

  return {
    view, sheet, primary, secondary, closed, right: ended === 'juste', firstTry, hadError: firstTry === false, solutionShown: ended === 'lu', methodShown: false, confidence, answers,
    tried: [],
  };
}
