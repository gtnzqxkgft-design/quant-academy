// The « manipuler » card's figure and its sliders (docs/quant_academy/V2.md §3.3). The student moves a slider
// to answer the question written under it; the sliders stay free after the answer. Everything here is drawn
// from the spec of the content; the arithmetic is in engine/manip/. This file is a chunk of its own, loaded
// with the first chapter that has such a card.

import { useCallback, useEffect, useId, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { attemptOn, type Tried } from '../../../engine/manip/attempt';
import type { ManipSlider, ManipSpec } from '../../../content/types';
import {
  axesOf, givenTexts, hasSecond, isAnalysis, isMaths, labelOf, labelText, mobileRows, rank, readouts, runner, settingAt, settingText, slider, snap,
  spokenValues, steps, vectorRows, val, type Label, type Values,
} from '../../../engine/manip/figure';
import { coefficient, combinationRows, isHidden, pair } from '../../../engine/manip/analyseFigure';
import { figureHeight, SCENE_PAD } from '../../../engine/manip/heights';
import { curveName, formulas } from '../../../engine/manip/mathsFigure';
import { clean, decimalsOf, frNumber } from '../../../engine/manip/scale';
import { Html } from '../../../ui/Html';
import { ManipFigure } from './figures';
import { bubbleId, pulled } from './frame';
import './manip.css';

const RUN_MS = 4500;            // « Lancer »: the whole slider of t or n

export interface ManipProps {
  spec: ManipSpec;
  /** The question is answered: the values it asked for are written. */
  open: boolean;
  /** The numbers refused at the last check: drawn on the curve when they have a place there. */
  tried?: readonly Tried[];
}

const NONE: readonly Tried[] = [];

function useWidth(): [{ current: HTMLDivElement | null }, number] {
  const ref = useRef<HTMLDivElement | null>(null);
  const [width, setWidth] = useState(0);
  useLayoutEffect(() => {
    const element = ref.current;
    if (!element) return undefined;
    const read = () => setWidth(Math.floor(element.clientWidth));
    read();
    if (typeof ResizeObserver === 'undefined') return undefined;
    const observer = new ResizeObserver(read);
    observer.observe(element);
    return () => observer.disconnect();
  }, []);
  return [ref, width];
}

function Sign({ label }: { label: Label }) {
  if (!label.sign) return null;
  return <i className="qm-sign">{label.sign}{label.sub && <sub>{label.sub}</sub>}</i>;
}

const HOLD_MS = 420;            // a finger that stays on « + »: the value goes on by itself
const REPEAT_MS = 75;

function StepButton({ name, sign, disabled, onClick }: { name: string; sign: 1 | -1; disabled: boolean; onClick: () => void }) {
  const timer = useRef(0);
  const held = useRef(false);
  const now = useRef({ disabled, onClick });
  now.current = { disabled, onClick };
  const stop = () => window.clearTimeout(timer.current);
  useEffect(() => stop, []);
  const start = () => {
    held.current = false;
    const again = () => {
      if (now.current.disabled) return;
      held.current = true;
      now.current.onClick();
      timer.current = window.setTimeout(again, REPEAT_MS);
    };
    stop();
    timer.current = window.setTimeout(again, HOLD_MS);
  };
  // Out of the tab order: with a keyboard, the arrows on the slider do the same.
  return (
    <button type="button" className="qm-step" tabIndex={-1} disabled={disabled} aria-label={`${sign > 0 ? 'Augmenter' : 'Diminuer'} : ${name}`}
      onPointerDown={start} onPointerUp={stop} onPointerLeave={stop} onPointerCancel={stop} onContextMenu={(event) => event.preventDefault()}
      onClick={() => { if (!held.current) onClick(); held.current = false; }}>
      <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
        <path d={sign > 0 ? 'M4 10h12M10 4v12' : 'M4 10h12'} />
      </svg>
    </button>
  );
}

/** '45 jours' -> '45' and 'jours': the number is large, its unit beside it is small. */
function cutUnit(text: string): [string, string] {
  const at = text.indexOf('\u00a0');
  return at < 0 ? [text, ''] : [text.slice(0, at), text.slice(at + 1)];
}

/** One setting. Alone, it is a large number between « − » and « + », and its slider is on the figure itself when the
 * figure can be pulled (`onFigure`): the range input is still there, over the number, for a keyboard or a screen reader. */
function SliderRow({ spec, s, value, hidden, live, onChange, play, bare, solo, onFigure }: {
  spec: ManipSpec; s: ManipSlider; value: number; hidden: boolean; live: boolean; onChange: (value: number) => void;
  play?: { running: boolean; toggle: () => void }; bare: boolean; solo: boolean; onFigure: boolean;
}) {
  const id = useId();
  const label = labelOf(spec, s.nom);
  const name = labelText(label);
  const text = hidden ? '?' : settingText(spec, s.nom, value);
  const [number, unit] = cutUnit(text);
  // « jours gagnés » already says the unit; no letter when no expression of f is written.
  const told = label.words.toLocaleLowerCase('fr').split(/[\s,]+/).includes(unit.toLocaleLowerCase('fr'));
  const lettered = !(label.words && s.nom === 'x' && spec.sans?.includes('formule'));
  // A slider given as a list moves from one position to the next, whatever the distance between them.
  const at = (setting: number) => (s.crans ? rank(s, setting) : setting);
  const [low, high] = s.crans ? [0, steps(s)] : [s.min, s.max];
  const share = (at(value) - low) / (high - low);
  const middle = s.crans ? s.crans.filter((setting) => setting < 0).length - 0.5 : 0;
  const zero = s.min < 0 && s.max > 0 ? (middle - low) / (high - low) : 0;
  const next = (way: 1 | -1) => onChange(s.crans ? settingAt(s, rank(s, value) + way) : snap(s, value + way * s.pas));
  // A finger that lands on the slider to scroll the page moves the thumb first, then the browser takes the
  // gesture back (pointercancel): the setting is put back as it was.
  const before = useRef<number | null>(null);
  const stepper = !play && !bare;
  return (
    <div className="qm-slider" data-tone={label.tone} data-grandeur={s.nom} data-solo={solo ? 'true' : undefined}
      data-figure={solo && onFigure && stepper ? 'true' : undefined} data-play={play ? 'true' : undefined}>
      <label htmlFor={id}>
        <span className="qm-slider-name">{!bare && label.words && <span>{label.words} </span>}{(bare || lettered) && <Sign label={label} />}</span>
        <span className="qm-slider-value" aria-hidden="true">{number}{unit && !told && <small>{unit === '%' ? '\u202f' : '\u00a0'}{unit}</small>}</span>
      </label>
      {play ? (
        <button type="button" className="qm-play" onClick={play.toggle} data-running={play.running ? 'true' : undefined}>
          <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
            {play.running ? <path d="M4.5 3h2.5v10H4.5zM9 3h2.5v10H9z" />
              : share >= 1 ? <path className="qm-play-again" d="M3 8.2a5 5 0 1 0 1.7-3.8L3 6M3 2.6V6h3.4" /> : <path d="M4 2.5v11L13 8z" />}
          </svg>
          {play.running ? 'Pause' : share >= 1 ? 'Rejouer' : 'Lancer'}
        </button>
      ) : stepper && <StepButton name={name} sign={-1} disabled={value <= s.min} onClick={() => next(-1)} />}
      <div className="qm-slider-mid" style={{ ['--from' as string]: `${Math.min(share, zero) * 100}%`, ['--to' as string]: `${Math.max(share, zero) * 100}%` }}>
        <input id={id} className="qm-range" type="range" min={low} max={high} step={live ? 'any' : s.crans ? 1 : s.pas} value={at(value)}
          aria-label={name} aria-valuetext={hidden ? 'valeur à trouver' : text}
          onPointerDown={() => { before.current = value; }}
          onPointerUp={() => { before.current = null; }}
          onPointerCancel={() => { if (before.current !== null) onChange(snap(s, before.current)); before.current = null; }}
          onChange={(event) => onChange(s.crans ? settingAt(s, Number(event.target.value)) : snap(s, Number(event.target.value)))} />
      </div>
      {stepper && <StepButton name={name} sign={1} disabled={value >= s.max} onClick={() => next(1)} />}
    </div>
  );
}

function Value({ text, exact }: { text: string | null; exact: boolean }) {
  if (text === null) return <span className="qm-ask">?<span className="sr-only"> (à trouver)</span></span>;
  return <>{!exact && <span className="qm-about">≈ </span>}{text}</>;
}

/** A letter with its small arrow: u, v, e₁. */
function Vec({ children }: { children: string }) {
  return <b className="qm-vec"><span>{children}</span></b>;
}

/** « combinaison »: the calculation, line by line. */
function CombinationTable({ spec, values, open }: { spec: ManipSpec; values: Values; open: boolean }) {
  const gap = readouts(spec, values, open).find((r) => r.id === 'ecart')!;
  return (
    <table className="qm-table qm-sum">
      <thead><tr>{['vecteur', 'calcul', 'coordonnées'].map((name) => <th key={name} scope="col"><span className="sr-only">{name}</span></th>)}</tr></thead>
      <tbody>
        {combinationRows(spec, values, open).map((row) => (
          <tr key={row.id} data-tone={row.tone} data-valeur={row.id}>
            <th scope="row"><i className="qm-swatch" aria-hidden="true" data-round={row.id === 'cible' ? 'true' : undefined} />
              {row.id === 'somme' ? 'somme' : row.id === 'cible' ? 'cible' : <>{coefficient(spec, row.id)} <Vec>{row.id === 'a' ? 'u' : 'v'}</Vec></>}</th>
            <td>{row.vector && <><Value text={row.factor} exact /> × <span className="qm-pair">{pair(row.vector)}</span></>}</td>
            <td><Value text={row.text} exact /></td>
          </tr>
        ))}
        <tr>
          <th scope="row" colSpan={2} className="qm-gap-text">distance à la cible</th>
          <td data-valeur="ecart"><Value text={gap.text} exact={gap.exact} /></td>
        </tr>
      </tbody>
    </table>
  );
}

/** « matrice »: the matrix as it is written, then what becomes of the plane. */
function MatrixPanel({ spec, values, open }: { spec: ManipSpec; values: Values; open: boolean }) {
  const effect = givenTexts(spec, values, open);
  const written = (name: string) => (isHidden(spec, name, open) ? null : frNumber(val(values, name)));
  const rows = [['a', 'b'], ['c', 'd']];
  return (
    <div className="qm-values qm-linear">
      <div className="qm-matrix" role="img" aria-label={`Matrice : ${rows.map((row, k) => `ligne ${k + 1}, ${row.map((name) => written(name) ?? 'à trouver').join(' et ')}`).join(' ; ')}`}>
        {rows.flat().map((name) => <span key={name} data-tone={'ac'.includes(name) ? 'a' : 'b'}>{written(name) ?? '?'}</span>)}
      </div>
      <dl>
        {readouts(spec, values, open).map((r) => (
          <div key={r.id} data-tone={r.tone} data-valeur={r.id}>
            <dt>{r.label}</dt>
            <dd><Value text={r.text} exact={r.exact} /></dd>
          </div>
        ))}
      </dl>
      {effect.length > 0 && <p className="qm-givens">{effect.map((text) => <span key={text}>{text}</span>)}</p>}
    </div>
  );
}

function Panel({ spec, values, open }: { spec: ManipSpec; values: Values; open: boolean }) {
  if (spec.modele === 'combinaison') return <CombinationTable spec={spec} values={values} open={open} />;
  if (spec.modele === 'matrice') return <MatrixPanel spec={spec} values={values} open={open} />;
  if (spec.modele === 'vecteurs') {
    return (
      <table className="qm-table">
        <thead><tr><th scope="col">vecteur</th><th scope="col">composantes</th><th scope="col">norme</th></tr></thead>
        <tbody>
          {vectorRows(spec, values, open).map((row) => (
            <tr key={row.id} data-tone={row.tone}>
              <th scope="row"><i className="qm-swatch" aria-hidden="true" />
                <b className="qm-vec">{row.id === 'somme' ? <><span>a</span> + <span>b</span></> : <span>{row.id}</span>}</b>
                {row.name && <span className="qm-vec-name">{row.name}</span>}</th>
              <td><Value text={row.parts} exact /></td>
              <td><Value text={row.norm} exact={row.exact} /></td>
            </tr>
          ))}
        </tbody>
      </table>
    );
  }
  if (hasSecond(spec)) {
    return (
      <table className="qm-table">
        <thead><tr><th scope="col">mobile</th><th scope="col">départ</th><th scope="col">vitesse</th><th scope="col">position {spec.lettre}</th></tr></thead>
        <tbody>
          {mobileRows(spec, values, open).map((row) => (
            <tr key={row.id} data-tone={row.id}>
              <th scope="row"><i className="qm-swatch" aria-hidden="true" />{row.name}</th>
              {row.cells.map((cell) => <td key={cell.id} data-valeur={cell.id}><Value text={cell.text} exact={cell.exact} /></td>)}
            </tr>
          ))}
        </tbody>
      </table>
    );
  }
  const fixed = givenTexts(spec, values, open);
  // The bubble of the figure says its value itself, and what the question asks for is written once it is found.
  const said = spec.compare || spec.modele === 'loi' ? null : bubbleId(spec);
  const shown = readouts(spec, values, open).filter((r) => r.text !== null && r.id !== said);
  // The two roots of a parabola, three values with their unit: too long to be side by side on a phone.
  const wide = (spec.famille === 'trinome' && shown.length > 2) || isAnalysis(spec)
    || (isMaths(spec) && shown.length > 2 && Boolean(spec.compare || spec.unites['x'] || spec.unites['y'] || 'niveau' in spec.valeurs));
  const written = formulas(spec, values, open);
  const own = spec.fonction && !spec.sans?.includes('formule') ? spec.fonction : null;
  if (shown.length + fixed.length + written.length === 0 && !own) return null;
  return (
    <div className="qm-values" data-maths={isMaths(spec) ? 'true' : undefined}>
      {own && <Html html={own.formule_html ?? own.formule_md} className="qm-formula" />}
      {written.length > 0 && (
        <p className="qm-formulas">
          {written.map((f, k) => (
            <span key={k} data-tone={k === 0 ? 'a' : 'b'}>
              {written.length > 1 && <i className="qm-swatch" aria-hidden="true" />}
              {spec.noms[k === 0 ? 'a' : 'b'] && <span className="sr-only">{curveName(spec, k === 0 ? 'a' : 'b')} : </span>}
              <b>{f.text}{f.sup && <sup>{f.sup}</sup>}</b>
            </span>
          ))}
        </p>
      )}
      {shown.length > 0 && (
        <dl className="qm-panel" data-wide={wide ? 'true' : undefined} data-count={shown.length}>
          {shown.map((r) => (
            <div key={r.id} data-tone={r.tone} data-valeur={r.id} data-mark={r.mark}>
              <dt>{r.label}</dt>
              <dd data-long={r.text !== null && r.text.length > 15 ? 'true' : undefined}><Value text={r.text} exact={r.exact} /></dd>
            </div>
          ))}
        </dl>
      )}
      {fixed.length > 0 && <p className="qm-givens">{fixed.map((text) => <span key={text}>{text}</span>)}</p>}
    </div>
  );
}

export function Manip({ spec, open, tried = NONE }: ManipProps) {
  const [values, setValues] = useState<Values>(spec.valeurs);
  const [running, setRunning] = useState(false);
  const [spoken, setSpoken] = useState('');
  const [ref, width] = useWidth();
  // Read once: the bars of a phone's browser come and go, the drawing must not change size.
  const [height] = useState(() => figureHeight(spec.modele, window.innerHeight) - SCENE_PAD);
  const axes = useMemo(() => axesOf(spec), [spec]);
  // What « Lancer » moves: the time, or the number of repetitions (whole numbers, slower at the start: the first
  // results are seen one by one).
  const moving = runner(spec);
  const time = moving === null ? undefined : slider(spec, moving);
  const counts = moving === 'n';
  // Four numbers on a phone: two by two, without the step buttons (the tips of the arrows can be pulled).
  const dense = (spec.modele === 'vecteurs' || spec.modele === 'matrice') && spec.curseurs.length > 2 && width < 480;
  // One thing drawn: a line in the colour of the text and a green handle, as on the approved screen.
  const single = !spec.compare && !hasSecond(spec) && ['fonction', 'position', 'acceleration', 'frequence', 'loi'].includes(spec.modele);
  const now = useRef(0);
  now.current = moving === null ? 0 : val(values, moving);
  const touched = useRef(false);

  const set = useCallback((changes: Record<string, number>) => {
    touched.current = true;
    if (moving !== null && moving in changes) setRunning(false);
    setValues((previous) => (Object.entries(changes).some(([name, value]) => previous[name] !== value)
      ? { ...previous, ...changes } : previous));
  }, [moving]);

  // « Lancer »: the time runs at a constant pace from where it is, and stops on a position of the slider.
  useEffect(() => {
    if (!running || !time) return undefined;
    const power = counts ? 2 : 1;
    const from = ((now.current - time.min) / (time.max - time.min)) ** (1 / power);
    const started = performance.now();
    let frame = requestAnimationFrame(function tick(at: number) {
      const share = from + Math.max(0, at - started) / RUN_MS;
      if (share >= 1) {
        setValues((previous) => ({ ...previous, [time.nom]: time.max }));
        setRunning(false);
        return;
      }
      const value = time.min + (time.max - time.min) * share ** power;
      setValues((previous) => ({ ...previous, [time.nom]: counts ? Math.floor(value) : value }));
      frame = requestAnimationFrame(tick);
    });
    return () => cancelAnimationFrame(frame);
  }, [running, time, counts]);

  const toggle = () => {
    if (!time) return;
    touched.current = true;
    if (running) {
      setRunning(false);
      setValues((previous) => ({ ...previous, [time.nom]: snap(time, val(previous, time.nom)) }));
      return;
    }
    const over = now.current >= time.max;
    // Without animation: straight to the end, then back to the start.
    if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
      setValues((previous) => ({ ...previous, [time.nom]: over ? time.min : time.max }));
      return;
    }
    if (over) {
      now.current = time.min;
      setValues((previous) => ({ ...previous, [time.nom]: time.min }));
    }
    setRunning(true);
  };

  // While the time runs, the values are written at the precision of the slider: they stay readable.
  const written = useMemo(() => {
    if (!running || !time) return values;
    const digits = Math.max(decimalsOf(time.pas), decimalsOf(time.min));
    return { ...values, [time.nom]: clean(Number(val(values, time.nom).toFixed(digits))) };
  }, [values, running, time]);

  // Read aloud once the slider rests; its own value is read by the slider itself.
  useEffect(() => {
    if (running || !touched.current) return undefined;
    const timer = window.setTimeout(() => setSpoken(spokenValues(spec, values, open)), 700);
    return () => window.clearTimeout(timer);
  }, [spec, values, open, running]);

  const attempt = useMemo(() => attemptOn(spec, values, axes, tried), [spec, values, axes, tried]);

  return (
    <section className="qm" data-modele={spec.modele} data-un={single ? 'true' : undefined} data-open={open ? 'true' : undefined} aria-label="Figure à manipuler">
      <div className="qm-figure">
        <div ref={ref} style={{ height }}>
          {width > 0 && <ManipFigure spec={spec} values={values} width={width} height={height} open={open} axes={axes} set={set} attempt={attempt} />}
        </div>
      </div>
      {attempt && <p className="qm-essai-dit" role="status">{attempt.text}</p>}
      <div className="qm-sliders" data-dense={dense ? 'true' : undefined} data-count={spec.curseurs.length}>
        {spec.curseurs.map((s) => (
          <SliderRow key={s.nom} spec={spec} s={s} value={val(values, s.nom)} live={running && s.nom === moving}
            bare={dense} solo={spec.curseurs.length === 1} onFigure={pulled(spec, s.nom)} hidden={!open && spec.masquer.includes(s.nom)} onChange={(value) => set({ [s.nom]: value })}
            play={s.nom === moving ? { running, toggle } : undefined} />
        ))}
      </div>
      <Panel spec={spec} values={written} open={open} />
      <p className="sr-only" aria-live="polite">{spoken}</p>
    </section>
  );
}
