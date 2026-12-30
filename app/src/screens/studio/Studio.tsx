// #/studio and #/studio/:experience — the Studio: a question, a real program to change, what it gives, and the runs kept side by side.
// Nothing is simulated: Python runs on the device (src/python). Computer: three panels; phone: one after the other.

import { useCallback, useEffect, useMemo, useRef, useState, type KeyboardEvent } from 'react';
import { Link, useLocation } from 'wouter';
import type { Manifest, Programme } from '../../content/types';
import { loadManifest } from '../../content/loader';
import { hasLessons } from '../../engine/path';
import { CodeEditor } from '../../python/CodeEditor';
import { stop } from '../../python/python';
import { Explication, Phrase, Sortie } from '../../python/Sortie';
import { useLancer } from '../../python/useLancer';
import { usePython } from '../../python/usePython';
import { getKv, setKv } from '../../store/db';
import { useTitre } from '../../ui/annonce';
import { Icon } from '../../ui/icons';
import '../../python/python.css';
import './studio.css';
import { EXPERIENCES, experienceOf, type Experience } from './experiences';

/** A workshop, not a question: ten times the loops of an exercise, and more time (academy/lab/epreuve.py reads `tours`). */
const ATELIER: Programme & { tours: number } = { depart: '', corrige: '', limite_s: 12, tours: 2_000_000, fichiers: {}, interdit: [], tests: [], pieges: [] };
const KEPT = 6;
const cle = (id: string): string => `studio:${id}`;
const THEMES = [...new Set(EXPERIENCES.map((one) => one.theme))];

const MAC = /Mac|iPhone|iPad/.test(navigator.platform);
/** French spaces: a sign never starts a line. */
const liee = (text: string): string => text.replace(/ ([?:;!»%])/g, '\u202f$1').replace(/« /g, '«\u202f');

/** `code` between back quotes. */
function Texte({ texte }: { texte: string }) {
  return <>{texte.split('`').map((part, k) => (k % 2 === 1 ? <code key={k} className="qa-codeword">{part}</code> : liee(part)))}</>;
}

export function Studio({ experience }: { experience?: string }) {
  const one = experienceOf(experience);
  const [kept, setKept] = useState<{ id: string; source: string } | null>(null);
  useEffect(() => {
    let alive = true;
    const own = (source: string | undefined) => { if (alive) setKept({ id: one.id, source: source ?? one.code }); };
    getKv<string>(cle(one.id)).then(own, () => own(undefined));
    return () => { alive = false; };
  }, [one]);
  useTitre(`Studio : ${one.titre}`);
  return (
    <div className="qa-studio" data-experience={one.id}>
      <Liste current={one.id} />
      {kept?.id === one.id ? <Etabli key={one.id} one={one} start={kept.source} /> : <div className="qa-studio-vide" aria-busy="true" />}
    </div>
  );
}

function Liste({ current }: { current: string }) {
  const [, navigate] = useLocation();
  return (
    <nav className="qa-studio-liste" aria-label="Expériences">
      <p className="qa-studio-nom"><Icon name="code" size={20} />Studio</p>
      <label className="qa-studio-choix">
        <span className="sr-only">Choisir une expérience</span>
        <select value={current} onChange={(event) => navigate(`/studio/${event.target.value}`)}>
          {THEMES.map((theme) => (
            <optgroup key={theme} label={theme}>
              {EXPERIENCES.filter((e) => e.theme === theme).map((e) => <option key={e.id} value={e.id}>{e.titre}</option>)}
            </optgroup>
          ))}
        </select>
      </label>
      <div className="qa-studio-rayons">
        {THEMES.map((theme) => (
          <section key={theme}>
            <h2>{theme}</h2>
            <ul>
              {EXPERIENCES.filter((e) => e.theme === theme).map((e) => (
                <li key={e.id}><Link href={`/studio/${e.id}`} aria-current={e.id === current ? 'page' : undefined}>{e.titre}</Link></li>
              ))}
            </ul>
          </section>
        ))}
      </div>
    </nav>
  );
}

interface Essai { n: number; source: string; seen: NonNullable<ReturnType<typeof useLancer>['seen']> }

function Etabli({ one, start }: { one: Experience; start: string }) {
  const [source, setSource] = useState(start);
  const { seen, running, slow, launch } = useLancer(ATELIER, source);
  const python = usePython(true, source);
  const [runs, setRuns] = useState<Essai[]>([]);
  const [shown, setShown] = useState<number | null>(null);
  const sent = useRef('');
  const result = useRef<HTMLElement | null>(null);
  const stopping = slow && python.etat === 'ici';
  const can = python.etat === 'ici' || python.etat === 'demarre';

  useEffect(() => {
    if (source === start) return undefined;
    const timer = setTimeout(() => void setKv(cle(one.id), source).catch(() => undefined), 300);
    return () => clearTimeout(timer);
  }, [source, start, one.id]);
  // a run that ends takes its place in front of the others
  useEffect(() => {
    if (!seen) return;
    setRuns((before) => [{ n: (before[0]?.n ?? 0) + 1, source: sent.current, seen }, ...before].slice(0, KEPT));
    setShown(null);
    if (matchMedia('(max-width: 1023.98px)').matches) requestAnimationFrame(() => result.current?.scrollIntoView({ block: 'start', behavior: 'smooth' }));
  }, [seen]);

  const lancer = useCallback(() => {
    if (stopping) return stop();
    if (running || !can) return;
    sent.current = source;
    void launch();
  }, [stopping, running, can, source, launch]);
  const keys = (event: KeyboardEvent) => {
    if (event.key !== 'Enter' || !(event.ctrlKey || event.metaKey)) return;
    event.preventDefault();
    lancer();
  };
  const run = runs.find((r) => r.n === shown) ?? runs[0] ?? null;
  const label = stopping ? 'Arrêter' : running && python.etat === 'demarre' ? 'Python démarre…' : running ? 'Calcul en cours…' : 'Lancer';
  return (
    <>
      <section className="qa-studio-code" aria-label="Programme" onKeyDown={keys}>
        <header>
          <h1>{one.titre}</h1>
          <p><Texte texte={one.question} /></p>
        </header>
        <div className="qa-studio-editeur"><CodeEditor id="qa-studio-source" value={source} onChange={setSource} locked={running} marked={run && run.source === source ? run.seen.dit?.ligne ?? null : null} /></div>
        <div className="qa-studio-gestes">
          <button type="button" className="qa-btn qa-btn-primary" onClick={lancer} disabled={!can} aria-busy={running || undefined} data-action="lancer">
            <Icon name={stopping ? 'close' : 'play'} size={18} />{label}<kbd aria-hidden="true">{MAC ? '⌘' : 'Ctrl'} ↵</kbd>
          </button>
          <button type="button" className="qa-btn qa-btn-quiet" disabled={running || source === one.code} onClick={() => setSource(one.code)} data-action="depart">Rétablir</button>
          {python.titre !== '' && (
            <p className="qa-studio-python" role="status">{python.titre} {python.texte}{' '}
              {python.geste && <button type="button" className="underline underline-offset-4" onClick={python.geste.faire}>{python.geste.label}</button>}
            </p>
          )}
        </div>
      </section>
      <section className="qa-studio-cote" aria-label="Résultats" ref={result}>
        <div className="qa-studio-resultat" aria-live="polite">
          <header>
            <h2>Résultat</h2>
            {runs.length > 1 && (
              <div className="qa-studio-essais" role="group" aria-label="Essais gardés">
                {[...runs].reverse().map((r) => (
                  <button key={r.n} type="button" aria-pressed={r === run} onClick={() => setShown(r.n)} aria-label={`Essai ${r.n}`}>{r.n}</button>
                ))}
              </div>
            )}
          </header>
          {run ? (
            <div key={run.n} className="qa-rise">
              {run.seen.dit && <div className="qa-program-said"><p className="qa-section-label">{run.seen.dit.titre}</p><Explication dit={run.seen.dit} /></div>}
              {run.seen.warning && <p className="qa-notice"><Icon name="alert" size={18} /><span><Phrase pieces={run.seen.warning} /></span></p>}
              <Sortie lancer={run.seen.lancer} appels={[]} />
              {run.source !== source && (
                <button type="button" className="qa-btn qa-btn-secondary mt-4" disabled={running} onClick={() => setSource(run.source)} data-action="reprendre">
                  <Icon name="rewind" size={18} />Reprendre le programme de l'essai {run.n}
                </button>
              )}
            </div>
          ) : <p className="qa-studio-attente">Lance le programme tel quel. Puis change une seule chose à la fois.</p>}
        </div>
        <div className="qa-studio-taches">
          <h2>À essayer</h2>
          <ol>{one.essais.map((texte) => <li key={texte}><span><Texte texte={texte} /></span></li>)}</ol>
          <Explique one={one} />
        </div>
      </section>
    </>
  );
}

/** The module that explains the experiment, once its lessons are there. */
function Explique({ one }: { one: Experience }) {
  const [manifest, setManifest] = useState<Manifest | null>(null);
  useEffect(() => {
    let alive = true;
    loadManifest().then((m) => { if (alive) setManifest(m); }).catch(() => undefined);
    return () => { alive = false; };
  }, []);
  const module = useMemo(() => manifest?.modules.find((m) => m.id === one.module && hasLessons(m)) ?? null, [manifest, one.module]);
  if (!module) return null;
  return <Link href={`/cours/${module.id}`} className="qa-studio-module"><Icon name="book" size={18} /><span>Le cours : {module.titre}</span></Link>;
}
