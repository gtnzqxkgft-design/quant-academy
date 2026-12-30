// #/carte — the sky map (synthèse §2.9 and §3.2 rule 4): the whole merged curriculum, one star per module,
// one constellation per domain, the phases from top to bottom, a line per prerequisite and thinner
// bridges between domains. Always on the dark « sky » panel, even in the light theme. A star lights up
// only with verified mastery (notions acquired, then solid), derived from the progress log; its state is
// also written in words (the sheet, and the list « en mots » under the map). Near goals rather than a
// far counter.

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import { loadChapter, pathOf } from '../content/loader';
import type { ChapterContent, Domain } from '../content/types';
import { getKv, setKv, useLive } from '../store/db';
import { deriveProgress } from '../store/derive';
import { editionsOf } from '../store/editions';
import { todayQueue } from '../store/review';
import { useLearner, useNow } from '../store/useLearner';
import { DomainChip } from '../ui/bits';
import { plural } from '../ui/format';
import { Icon } from '../ui/icons';
import '../ui/sky.css';
import { LoadError, useManifest } from './Today';
import { computeLayout, PHASE_LABELS } from './sky/layout';
import { SkyMap, type Area, type SkyMapHandle } from './sky/SkyMap';
import { StarGlyph, StarSheet } from './sky/StarSheet';
import { currentStar, dueByModule, levelWords, moduleStatus, nearGoals, openSection, sectionGoalText, skyStates, STATUS_WORDS, type StarState } from './sky/state';

interface LastChapter {
  id: string;
  ts: string;
}

const SHEET_TITLE = 'qa-starsheet-title';
const smooth = (): ScrollBehavior => (matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth');

function Legend({ path }: { path: string | null }) {
  const sample = (level: StarState['level'], light: number, written: boolean): StarState => ({
    id: level, level, written, started: false, notions: 1, acquired: 0, solid: 0, light, bright: level === 'brillante' ? 1 : 0,
    complete: written, compris: 0, chapters: [], lastTs: null,
  });
  const items: [StarState, string][] = [
    [sample('redaction', 0, false), 'Pas encore rédigé'],
    [sample('eteinte', 0, true), 'Disponible'],
    [sample('partielle', 0.4, true), 'En cours'],
    [sample('allumee', 1, true), 'Maîtrisé'],
    [sample('brillante', 1, true), 'Maîtrisé et solide'],
  ];
  const here = <li key="ici"><svg width="18" height="18" viewBox="-12 -12 24 24" aria-hidden="true"><circle r="3" className="qa-glyph-core" /><circle r="8" className="qa-glyph-here" /></svg>Tu es ici</li>;
  const glyphs = items.map(([s, text]) => <li key={s.level}><StarGlyph state={s} size={18} />{text}</li>);
  return (
    <ul className="qa-sky-legend" aria-label="Légende">
      {glyphs.slice(0, 2)}{here}{glyphs.slice(2, 3)}
      <li key="revoir"><svg width="18" height="18" viewBox="-12 -12 24 24" aria-hidden="true"><circle r="3" className="qa-glyph-core" /><circle r="8" className="qa-glyph-due" /></svg>À revoir</li>
      {glyphs.slice(3)}
      {path && <li><svg width="26" height="18" viewBox="-17 -12 34 24" aria-hidden="true"><path d="M-9 0H9" className="qa-glyph-line" /><circle cx="-10" r="3.4" className="qa-glyph-core" /><circle cx="10" r="3.4" className="qa-glyph-core" /></svg>Parcours {path}</li>}
      {path && <li><svg width="18" height="18" viewBox="-12 -12 24 24" aria-hidden="true"><circle r="3" className="qa-glyph-core qa-glyph-off" /></svg>Hors parcours, en retrait</li>}
    </ul>
  );
}

export function Sky() {
  const { manifest, error, retry } = useManifest();
  const { events, learner } = useLearner();
  const last = useLive(() => getKv<LastChapter>('last-chapter'), []);
  const progress = useMemo(() => deriveProgress(events ?? [], editionsOf(manifest)), [events, manifest]);
  const layout = useMemo(() => (manifest ? computeLayout(manifest) : null), [manifest]);
  const states = useMemo(() => (manifest ? skyStates(manifest, learner, progress) : new Map<string, StarState>()), [manifest, learner, progress]);
  const now = useNow();
  const due = useMemo(() => (manifest && learner ? dueByModule(todayQueue(manifest, learner, now).entries) : new Map<string, number>()), [manifest, learner, now]);
  const lastId = last?.id ?? null;
  const parcours = learner?.settings.parcours ?? null;
  const path = useMemo(() => (manifest ? pathOf(manifest, parcours) : null), [manifest, parcours]);
  const onPath = useMemo(() => (path ? new Set(path.modules) : null), [path]);
  const current = useMemo(() => (manifest ? currentStar(manifest, states, lastId, path) : null), [manifest, states, lastId, path]);
  const baseGoals = useMemo(() => (manifest ? nearGoals(manifest, states, lastId, path) : []), [manifest, states, lastId, path]);
  // The chapter of the « cartes » goal: its open section names a nearer goal (« 3 cartes avant de finir
  // « Fractions » »). Same file as the lesson, usually already in the cache.
  const goalChapter = baseGoals.find((g) => g.kind === 'cartes')?.chapter ?? null;
  const [content, setContent] = useState<ChapterContent | null>(null);
  useEffect(() => {
    if (!goalChapter) return;
    let alive = true;
    loadChapter(goalChapter).then((c) => { if (alive) setContent(c); }).catch(() => undefined);
    return () => { alive = false; };
  }, [goalChapter]);
  const goals = useMemo(() => baseGoals.map((g) => (g.chapter && content?.id === g.chapter
    ? sectionGoalText(g, content.titre, openSection(content, progress.get(g.chapter))) : g)), [baseGoals, content, progress]);
  const [selected, setSelected] = useState<string | null>(null);
  const [fresh, setFresh] = useState<ReadonlySet<string>>(new Set());
  const map = useRef<SkyMapHandle>(null);
  const stage = useRef<HTMLDivElement>(null);
  const sheet = useRef<HTMLElement>(null);
  const opener = useRef<HTMLElement | null>(null);
  const fromList = useRef(false);

  // Stars lit since the last visit: a short light-up (400 ms), once.
  const ready = manifest !== null && learner !== undefined;
  useEffect(() => {
    if (!ready) return;
    let alive = true;
    const lights: Record<string, number> = {};
    for (const [id, s] of states) if (s.light > 0) lights[id] = Math.round(s.light * 1000) / 1000;
    void getKv<Record<string, number>>('sky-lights').then((seen) => {
      if (!alive) return;
      const now = new Set(Object.keys(lights).filter((id) => lights[id]! > (seen?.[id] ?? 0)));
      if (now.size > 0) setFresh(now);
      void setKv('sky-lights', lights).catch(() => undefined);
    }).catch(() => undefined);
    return () => { alive = false; };
  }, [ready, states]);

  const freeArea = useCallback((): Area | undefined => {
    const panel = stage.current?.querySelector('.qa-skymap');
    if (!panel) return undefined;
    const r = panel.getBoundingClientRect();
    const s = sheet.current?.getBoundingClientRect();
    if (!s) return { x0: 0, y0: 0, x1: r.width, y1: r.height };
    if (getComputedStyle(sheet.current!).position === 'fixed') {
      const y0 = Math.max(0, -r.top);
      const y1 = Math.min(r.height, s.top - r.top);
      return y1 - y0 > 90 ? { x0: 0, y0, x1: r.width, y1 } : { x0: 0, y0: 0, x1: r.width, y1: r.height };
    }
    return { x0: 0, y0: 0, x1: r.width, y1: r.height };
  }, []);

  const select = useCallback((id: string | null) => {
    if (id === null && selected !== null && fromList.current && opener.current?.isConnected) opener.current.focus();
    if (id === null) fromList.current = false;
    setSelected(id);
  }, [selected]);

  /** From the list or a chip of the sheet: open the sheet, bring the sky and the star into view. */
  const pick = useCallback((id: string, source: HTMLElement | null) => {
    if (source) {
      opener.current = source;
      fromList.current = true;
    }
    setSelected(id);
  }, []);

  useEffect(() => {
    if (!selected) return;
    const frame = requestAnimationFrame(() => {
      // A phone: the sheet covers the bottom of the screen. Bring the top of the sky up to the top of the
      // screen, then centre the star in what stays visible above the sheet.
      const el = sheet.current;
      const panel = stage.current?.querySelector('.qa-skymap');
      if (el && panel && getComputedStyle(el).position === 'fixed') {
        const r = panel.getBoundingClientRect();
        const top = window.innerHeight - (parseFloat(getComputedStyle(el).bottom) || 0) - el.offsetHeight;
        const shift = r.top < 0 || top - r.top < 240 ? r.top : 0;
        if (shift !== 0) window.scrollBy({ top: shift, behavior: smooth() });
        const y0 = Math.max(0, -(r.top - shift));
        const y1 = Math.min(r.height, top - (r.top - shift));
        map.current?.flyTo(selected, y1 - y0 > 90 ? { x0: 0, y0, x1: r.width, y1 } : undefined);
      } else {
        if (fromList.current) stage.current?.scrollIntoView({ block: 'start', behavior: smooth() });
        map.current?.flyTo(selected);
      }
      if (fromList.current) document.getElementById(SHEET_TITLE)?.focus({ preventScroll: true });
    });
    const escape = (e: KeyboardEvent) => { if (e.key === 'Escape') select(null); };
    window.addEventListener('keydown', escape);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener('keydown', escape);
    };
  }, [selected, select]);

  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!manifest || !layout || learner === undefined) {
    return (
      <div className="qa-page qa-sky-page" aria-busy="true">
        <div className="qa-skeleton h-9 w-56 mt-2" />
        <div className="qa-sky-stage mt-5"><div className="qa-sky-panel qa-sky-loading" style={{ ['--ar' as string]: '0.95' }} /></div>
      </div>
    );
  }

  const lit = [...states.values()].filter((s) => s.light > 0).length;
  const domains = layout.columns.map((c) => c.domain);
  const byDomain = (domain: Domain) => layout.stars.filter((s) => s.domain === domain)
    .sort((a, b) => a.phase - b.phase || a.y - b.y || a.x - b.x);

  return (
    <div className="qa-page qa-sky-page">
      <header className="qa-sky-head">
        <h1 className="qa-h1">Carte du ciel</h1>
        <p className="qa-hint mt-2">
          Une étoile par module. Elle s'allume avec des notions vérifiées{'\u202f'}: touche-la pour voir ce qu'elle demande et ce qu'elle ouvre.
        </p>
      </header>

      <div className="qa-sky-layout">
        <div className="qa-sky-stage" ref={stage}>
          <section className="qa-sky-panel" aria-label="Carte du ciel" style={{ ['--ar' as string]: `${layout.width} / ${layout.height}` }}>
            <SkyMap ref={map} layout={layout} states={states} path={onPath} selected={selected} current={current} due={due} fresh={fresh}
              onSelect={select} freeArea={freeArea} />
            <Legend path={path?.titre ?? null} />
          </section>
        </div>
        <div className="qa-sky-side" data-sheet={selected ? 'true' : undefined}>
          <section className="qa-sky-goals" aria-labelledby="qa-sky-goals">
            <h2 className="qa-h2" id="qa-sky-goals">Buts proches</h2>
            <ul className="qa-list mt-3">
              {goals.map((g, k) => {
                const inner = (
                  <>
                    <span className="qa-block-icon" aria-hidden="true"><Icon name={g.kind === 'premiere' ? 'sparkle' : g.kind === 'cartes' ? 'cards' : g.kind === 'quiz' ? 'flag-check' : 'sky'} size={19} /></span>
                    <span className="flex-1 min-w-0">
                      <span className="qa-row-title block">{g.text}</span>
                      {g.detail && <span className="qa-row-meta block">{g.detail}</span>}
                    </span>
                    {g.href && <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />}
                  </>
                );
                return <li key={k}>{g.href ? <Link href={g.href} className="qa-row">{inner}</Link> : <div className="qa-row">{inner}</div>}</li>;
              })}
            </ul>
          </section>
          {selected && (
            <aside ref={sheet} className="qa-starsheet" role="dialog" aria-modal="false" aria-labelledby={SHEET_TITLE}>
              <StarSheet id={selected} manifest={manifest} layout={layout} states={states} path={path} current={current} due={due.get(selected) ?? 0} goals={goals}
                onPick={(id) => { fromList.current = true; setSelected(id); }} onClose={() => select(null)} labelledBy={SHEET_TITLE} />
            </aside>
          )}
        </div>
      </div>

      <section className="qa-sky-words" id="qa-sky-words" aria-labelledby="qa-sky-words-h">
        <h2 className="qa-h2" id="qa-sky-words-h">Toutes les étoiles, en mots</h2>
        <p className="qa-hint mt-1">
          {plural(layout.stars.length, 'module')} en {plural(domains.length, 'constellation')}
          {lit > 0 ? ` ; ${plural(lit, 'étoile')} déjà ${lit > 1 ? 'allumées' : 'allumée'}, au moins en partie.` : ' ; aucune étoile allumée pour l\'instant.'}
        </p>
        <div className="mt-4 flex flex-col gap-3">
          {domains.map((domain) => {
            const stars = byDomain(domain);
            const hours = stars.reduce((h, s) => h + (s.module.optionnel && !onPath?.has(s.id) ? 0 : s.module.heures), 0);
            const label = layout.columns.find((c) => c.domain === domain)?.label ?? domain;
            let phase = 0;
            return (
              <details key={domain} className="qa-sky-domain">
                <summary>
                  <DomainChip domain={domain} label={label} />
                  <span className="qa-hint qa-num">{plural(stars.length, 'module')} · environ {hours.toLocaleString('fr-FR')} h</span>
                  <Icon name="chevron-right" size={18} className="qa-sky-domain-chev" />
                </summary>
                <ul>
                  {stars.map((s) => {
                    const st = states.get(s.id)!;
                    const head = s.phase !== phase;
                    phase = s.phase;
                    return (
                      <li key={s.id}>
                        {head && <p className="qa-sky-words-phase">Phase {s.phase} · {PHASE_LABELS[s.phase] ?? ''}</p>}
                        <button type="button" className="qa-sky-words-row" aria-current={selected === s.id ? 'true' : undefined}
                          onClick={(e) => pick(s.id, e.currentTarget)}>
                          <span className="qa-sky-words-glyph"><StarGlyph state={st} size={20} domain={s.domain} /></span>
                          <span className="min-w-0 flex-1">
                            <span className="qa-row-title block">{s.module.titre}</span>
                            <span className="qa-row-meta block">
                              {st.written && `${STATUS_WORDS[moduleStatus(st, s.prereqs, states, due.get(s.id))]} · `}{levelWords(st)} · environ {s.module.heures.toLocaleString('fr-FR')} h{s.module.optionnel && !onPath?.has(s.id) ? ' · optionnel' : ''}
                              {onPath?.has(s.id) ? ` · module ${path!.modules.indexOf(s.id) + 1} du parcours ${path!.titre}` : ''}
                              {s.id === current ? ' · tu es ici' : ''}
                            </span>
                          </span>
                        </button>
                      </li>
                    );
                  })}
                </ul>
              </details>
            );
          })}
        </div>
      </section>
    </div>
  );
}
