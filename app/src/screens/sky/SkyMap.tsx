// The sky panel: an SVG of the whole curriculum, moved and zoomed by hand (one finger or the mouse to
// move, two fingers, ctrl + wheel or the buttons to zoom). During a gesture nothing goes through React:
// the view is written straight into the SVG (transform of the world, CSS variables that keep the stars
// and the labels at a readable size), once per frame.
//
// On a phone, the whole sky first fits the width: a vertical swipe then scrolls the page as usual, and the
// map takes the swipes only once zoomed in. A tap on a star selects it (and zooms in when the sky is seen
// from far); a tap on the empty sky closes the sheet. Keyboard: arrows move, + and − zoom, 0 shows all.

import { forwardRef, useCallback, useEffect, useImperativeHandle, useMemo, useRef, useState } from 'react';
import type { Domain } from '../../content/types';
import { Icon } from '../../ui/icons';
import { SLOT, type SkyLayout, type StarNode } from './layout';
import { levelWords, moduleStatus, type ModuleStatus, type StarState } from './state';

export interface Area { x0: number; y0: number; x1: number; y1: number }

export interface SkyMapHandle {
  /** Bring a star into the free part of the panel (in panel pixels), zooming in when it is seen from far. */
  flyTo(id: string, area?: Area): void;
}

interface Props {
  layout: SkyLayout;
  states: ReadonlyMap<string, StarState>;
  path: ReadonlySet<string> | null;      // modules of the learning path followed: the others stand back
  selected: string | null;
  current: string | null;
  due: ReadonlyMap<string, number>;      // reviews due today, by module
  fresh: ReadonlySet<string>;
  onSelect: (id: string | null) => void;
  freeArea: () => Area | undefined;
}

interface View { k: number; x: number; y: number }

const K_MAX = 3.2;
const READ_K = 1.75;                 // zoom at which every name is readable (a slot of ~105 px)
const OPEN_K = 1.15;                 // zoom of the first view, around the star he stands on
const SHORT: Record<Domain, string> = {
  maths: 'Maths', physique: 'Physique', info: 'Info', ia: 'IA', logistique: 'Logistique', finance: 'Finance', culture: 'Culture', pro: 'Pro',
};

const reduceMotion = (): boolean => typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
const easeOut = (t: number): number => 1 - Math.pow(1 - t, 3);

function sparkPath(r: number): string {
  const a = r * 0.22;
  return `M0 ${-r}L${a} ${-a}L${r} 0L${a} ${a}L0 ${r}L${-a} ${a}L${-r} 0L${-a} ${-a}Z`;
}

function Star({ star, state, status, selected, current, fresh, onPath }:
  { star: StarNode; state: StarState | undefined; status: ModuleStatus; selected: boolean; current: boolean; fresh: boolean; onPath: boolean | null }) {
  const level = state?.level ?? 'redaction';
  const light = state?.light ?? 0;
  const lit = light > 0;
  const r = star.r;
  return (
    <g className="qa-star" data-level={level} data-etat={status} data-domain={star.domain} data-id={star.id}
      data-path={onPath === null ? undefined : onPath ? 'in' : 'out'}
      data-selected={selected ? 'true' : undefined} data-current={current ? 'true' : undefined}
      data-fresh={fresh ? 'true' : undefined} data-featured={selected || current || state?.written || lit ? 'true' : undefined}
      transform={`translate(${star.x} ${star.y})`} style={{ ['--c' as string]: `var(--qa-sky-${star.domain})` }}>
      <g className="qa-star-s">
        {!lit && <circle className="qa-star-glow" r={r * 2.6} fill={`url(#qa-glow-${star.domain})`} />}
        {lit && (
          <g className="qa-star-light" style={{ opacity: 0.72 + 0.28 * light }}>
            <circle className="qa-star-halo" r={r * (5 + 2.6 * (state?.bright ?? 0))} fill={`url(#qa-glow-${star.domain})`} />
            {light >= 1 && <circle className="qa-star-white" r={r * 2.4} fill="url(#qa-glow-blanc)" />}
            <path className="qa-star-spark" d={sparkPath(r * (2.3 + 1.5 * light))} />
          </g>
        )}
        <circle className="qa-star-core" r={lit ? r * 0.92 : r * (level === 'redaction' ? 0.78 : 0.9)} />
        {state?.written && <circle className="qa-star-ring" r={r + 3.6} />}
        {status === 'a-revoir' && <circle className="qa-star-due" r={r + 5.6} />}
        {current && <circle className="qa-star-here" r={r + 7.5} />}
        {selected && <circle className="qa-star-sel" r={r + 11} />}
      </g>
      <g className="qa-star-l">
        <text className="qa-star-label" y={21} textAnchor="middle">
          {star.label.map((line, k) => <tspan key={k} x={0} dy={k === 0 ? 0 : 13}>{line}</tspan>)}
        </text>
      </g>
    </g>
  );
}

export const SkyMap = forwardRef<SkyMapHandle, Props>(function SkyMap(
  { layout, states, path, selected, current, due, fresh, onSelect, freeArea }, ref) {
  const wrap = useRef<HTMLDivElement>(null);
  const svg = useRef<SVGSVGElement>(null);
  const world = useRef<SVGGElement>(null);
  const pins = useRef<SVGGElement>(null);
  const view = useRef<View>({ k: 1, x: 0, y: 0 });
  const size = useRef({ w: 0, h: 0 });
  const moved = useRef(false);           // the student moved the map: no automatic refit on resize
  const anim = useRef<number | null>(null);
  const frame = useRef<number | null>(null);
  const [hover, setHover] = useState<{ id: string; x: number; y: number } | null>(null);
  const onSelectRef = useRef(onSelect);
  onSelectRef.current = onSelect;
  const freeRef = useRef(freeArea);
  freeRef.current = freeArea;

  // ---- view: limits, writing it into the SVG --------------------------------------------------------------

  const kFit = useCallback((): number => {
    const { w, h } = size.current;
    return Math.min(w / layout.width, h / layout.height);
  }, [layout]);
  const kMin = useCallback((): number => kFit() * 0.92, [kFit]);

  const clamp = useCallback((v: View): View => {
    const { w, h } = size.current;
    const k = Math.max(kMin(), Math.min(K_MAX, v.k));
    const W = layout.width * k;
    const H = layout.height * k;
    const px = w * 0.35;
    const py = h * 0.45;
    const xLo = Math.min(w - W - px, (w - W) / 2);
    const xHi = Math.max(px, (w - W) / 2);
    const yLo = Math.min(h - H - py, (h - H) / 2);
    const yHi = Math.max(py * 0.5, (h - H) / 2);
    return { k, x: Math.max(xLo, Math.min(xHi, v.x)), y: Math.max(yLo, Math.min(yHi, v.y)) };
  }, [layout, kMin]);

  const write = useCallback(() => {
    frame.current = null;
    const s = svg.current;
    const g = world.current;
    if (!s || !g) return;
    const { k, x, y } = view.current;
    g.setAttribute('transform', `translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${k.toFixed(5)})`);
    s.style.setProperty('--inv', (1 / k).toFixed(5));
    s.style.setProperty('--sz', Math.pow(k, -0.62).toFixed(5));
    const zoom = k * SLOT < 64 ? 'far' : k * SLOT < 100 ? 'mid' : 'near';
    if (s.dataset.zoom !== zoom) s.dataset.zoom = zoom;
    const narrow = size.current.w < 560 ? 'true' : 'false';
    if (s.dataset.narrow !== narrow) s.dataset.narrow = narrow;
    // Whole sky in view: the page scrolls with a vertical swipe (the map keeps pinches and side swipes).
    const all = layout.height * k <= size.current.h + 1 && layout.width * k <= size.current.w + 1;
    const touch = all ? 'pan-y' : 'none';
    if (wrap.current && wrap.current.style.touchAction !== touch) wrap.current.style.touchAction = touch;
    // Names of the constellations stay at the top, names of the phases on the left.
    const p = pins.current;
    if (p) {
      const top = Math.max(18, (layout.bands[0]?.y0 ?? 0) * 0.42 * k + y);
      layout.columns.forEach((c, i) => {
        const el = p.children[i] as SVGGElement | undefined;
        el?.setAttribute('transform', `translate(${(((c.x0 + c.x1) / 2) * k + x).toFixed(1)} ${top.toFixed(1)})`);
      });
      layout.bands.forEach((b, i) => {
        const el = p.children[layout.columns.length + i] as SVGGElement | undefined;
        el?.setAttribute('transform', `translate(${Math.max(6, 8 * k + x).toFixed(1)} ${(b.y0 * k + y).toFixed(1)})`);
      });
    }
  }, [layout]);

  const schedule = useCallback(() => {
    if (frame.current === null) frame.current = requestAnimationFrame(write);
  }, [write]);

  const setView = useCallback((v: View) => {
    view.current = clamp(v);
    schedule();
  }, [clamp, schedule]);

  const stop = useCallback(() => {
    if (anim.current !== null) cancelAnimationFrame(anim.current);
    anim.current = null;
  }, []);

  const animateTo = useCallback((target: View, ms = 340) => {
    stop();
    const to = clamp(target);
    if (reduceMotion()) {
      setView(to);
      return;
    }
    const from = { ...view.current };
    const t0 = performance.now();
    // Zoom moves geometrically, so a zoom-in reads as a steady approach.
    const step = (now: number) => {
      const t = Math.min(1, (now - t0) / ms);
      const e = easeOut(t);
      const k = from.k * Math.pow(to.k / from.k, e);
      // Keep the straight path of the point at the centre between the two views.
      const { w, h } = size.current;
      const cx0 = (w / 2 - from.x) / from.k;
      const cy0 = (h / 2 - from.y) / from.k;
      const cx1 = (w / 2 - to.x) / to.k;
      const cy1 = (h / 2 - to.y) / to.k;
      const cx = cx0 + (cx1 - cx0) * e;
      const cy = cy0 + (cy1 - cy0) * e;
      view.current = { k, x: w / 2 - cx * k, y: h / 2 - cy * k };
      write();
      anim.current = t < 1 ? requestAnimationFrame(step) : null;
    };
    anim.current = requestAnimationFrame(step);
  }, [clamp, setView, stop, write]);

  const zoomAt = useCallback((factor: number, sx: number, sy: number, animate = false) => {
    const v = view.current;
    const k = Math.max(kMin(), Math.min(K_MAX, v.k * factor));
    const next = { k, x: sx - ((sx - v.x) / v.k) * k, y: sy - ((sy - v.y) / v.k) * k };
    moved.current = true;
    if (animate) animateTo(next, 260);
    else setView(next);
  }, [animateTo, kMin, setView]);

  /** First view: the whole sky, centred. */
  const home = useCallback((animate: boolean) => {
    const { w, h } = size.current;
    const k = Math.min(kFit(), K_MAX);
    const target = { k, x: (w - layout.width * k) / 2, y: (h - layout.height * k) / 2 };
    if (animate) animateTo(target);
    else setView(target);
  }, [animateTo, kFit, layout, setView]);

  /** The first view: where he stands, close enough to read the names; the whole sky when there is nowhere to stand. */
  const open = useCallback(() => {
    const star = current ? layout.byId.get(current) : undefined;
    const { w, h } = size.current;
    if (!star || w === 0) { home(false); return; }
    const k = Math.min(K_MAX, Math.max(kFit(), OPEN_K));
    setView({ k, x: w / 2 - star.x * k, y: h * 0.36 - star.y * k });
  }, [current, home, kFit, layout, setView]);
  const openRef = useRef(open);
  openRef.current = open;
  useEffect(() => { if (!moved.current) openRef.current(); }, [current]);

  const flyTo = useCallback((id: string, area?: Area) => {
    const star = layout.byId.get(id);
    if (!star) return;
    const { w, h } = size.current;
    const free = area ?? freeRef.current() ?? { x0: 0, y0: 0, x1: w, y1: h };
    const v = view.current;
    const k = v.k < READ_K * 0.62 ? Math.min(K_MAX, Math.max(v.k, 1.15)) : v.k;
    const sx = star.x * v.k + v.x;
    const sy = star.y * v.k + v.y;
    const margin = 36;
    const inside = sx > free.x0 + margin && sx < free.x1 - margin && sy > free.y0 + margin && sy < free.y1 - margin;
    if (inside && k === v.k) return;
    const cx = (free.x0 + free.x1) / 2;
    const cy = (free.y0 + free.y1) / 2;
    moved.current = true;
    animateTo({ k, x: cx - star.x * k, y: cy - star.y * k });
  }, [animateTo, layout]);

  useImperativeHandle(ref, () => ({ flyTo }), [flyTo]);

  // ---- size --------------------------------------------------------------------------------------------

  useEffect(() => {
    const el = wrap.current;
    if (!el) return;
    const measure = () => {
      const r = el.getBoundingClientRect();
      if (r.width === size.current.w && r.height === size.current.h) return;
      const first = size.current.w === 0;
      size.current = { w: r.width, h: r.height };
      if (first || !moved.current) openRef.current();
      else setView(view.current);
    };
    measure();
    if (typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(measure);
    observer.observe(el);
    return () => observer.disconnect();
  }, [setView]);

  // ---- pointer, wheel, keyboard --------------------------------------------------------------------------

  const nearest = useCallback((sx: number, sy: number, radius: number): StarNode | null => {
    const { k, x, y } = view.current;
    let best: StarNode | null = null;
    let bestD = radius * radius;
    for (const star of layout.stars) {
      const dx = star.x * k + x - sx;
      const dy = star.y * k + y - sy;
      const d = dx * dx + dy * dy;
      if (d < bestD) {
        best = star;
        bestD = d;
      }
    }
    return best;
  }, [layout]);

  useEffect(() => {
    const el = wrap.current;
    if (!el) return;
    const points = new Map<number, { x: number; y: number }>();
    let gesture: { x: number; y: number; t: number; travel: number; multi: boolean } | null = null;
    let pinch: { d: number; k: number; mx: number; my: number; vx: number; vy: number } | null = null;
    let trail: { x: number; y: number; t: number }[] = [];
    let lastTap: { x: number; y: number; t: number } | null = null;
    let glide: number | null = null;

    const local = (e: PointerEvent | WheelEvent | MouseEvent) => {
      const r = el.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    };
    const stopGlide = () => {
      if (glide !== null) cancelAnimationFrame(glide);
      glide = null;
    };
    const startPinch = () => {
      const [a, b] = [...points.values()];
      if (!a || !b) return;
      const v = view.current;
      pinch = { d: Math.hypot(a.x - b.x, a.y - b.y) || 1, k: v.k, mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2, vx: v.x, vy: v.y };
    };

    // The zoom buttons sit on the map: their presses are theirs, not a tap or a drag of the sky.
    const onTool = (e: Event) => e.target instanceof Element && e.target.closest('button, a') !== null;

    const down = (e: PointerEvent) => {
      if (e.button !== 0 && e.pointerType === 'mouse') return;
      if (onTool(e)) return;
      stop();
      stopGlide();
      el.setPointerCapture(e.pointerId);
      const p = local(e);
      points.set(e.pointerId, p);
      setHover(null);
      if (points.size === 1) {
        gesture = { x: p.x, y: p.y, t: performance.now(), travel: 0, multi: false };
        trail = [{ ...p, t: performance.now() }];
      } else if (points.size === 2) {
        if (gesture) gesture.multi = true;
        startPinch();
      }
    };

    const move = (e: PointerEvent) => {
      const p = local(e);
      if (!points.has(e.pointerId)) {
        if (e.pointerType === 'mouse') {
          const star = onTool(e) ? null : nearest(p.x, p.y, 16);
          el.style.cursor = star ? 'pointer' : 'grab';
          setHover((h) => (star ? (h?.id === star.id ? h : { id: star.id, x: star.x, y: star.y }) : null));
        }
        return;
      }
      const prev = points.get(e.pointerId)!;
      points.set(e.pointerId, p);
      if (points.size >= 2 && pinch) {
        const [a, b] = [...points.values()];
        if (!a || !b) return;
        const d = Math.hypot(a.x - b.x, a.y - b.y) || 1;
        const mx = (a.x + b.x) / 2;
        const my = (a.y + b.y) / 2;
        const k = Math.max(kMin(), Math.min(K_MAX, pinch.k * (d / pinch.d)));
        const wx = (pinch.mx - pinch.vx) / pinch.k;
        const wy = (pinch.my - pinch.vy) / pinch.k;
        moved.current = true;
        setView({ k, x: mx - wx * k, y: my - wy * k });
        return;
      }
      if (!gesture) return;
      const dx = p.x - prev.x;
      const dy = p.y - prev.y;
      gesture.travel += Math.abs(dx) + Math.abs(dy);
      if (gesture.travel > 6) {
        moved.current = true;
        el.dataset.dragging = 'true';
        const v = view.current;
        setView({ k: v.k, x: v.x + dx, y: v.y + dy });
      }
      trail.push({ ...p, t: performance.now() });
      if (trail.length > 6) trail.shift();
    };

    const up = (e: PointerEvent) => {
      if (!points.has(e.pointerId)) return;
      const p = local(e);
      points.delete(e.pointerId);
      if (points.size === 1) {
        // From two fingers to one: go on moving with the finger left.
        pinch = null;
        const [rest] = [...points.values()];
        if (rest && gesture) {
          gesture.x = rest.x;
          gesture.y = rest.y;
        }
        trail = [];
        return;
      }
      if (points.size > 0) return;
      delete el.dataset.dragging;
      const g = gesture;
      gesture = null;
      pinch = null;
      if (!g || e.type === 'pointercancel') return;
      const now = performance.now();
      if (!g.multi && g.travel <= 6 && now - g.t < 600) {
        // A tap: on a star, select it; twice on the empty sky, zoom in.
        const star = nearest(p.x, p.y, Math.max(22, 14 + view.current.k * 6));
        if (star) {
          onSelectRef.current(star.id);
          lastTap = null;
        } else if (lastTap && now - lastTap.t < 320 && Math.hypot(p.x - lastTap.x, p.y - lastTap.y) < 30) {
          zoomAt(2, p.x, p.y, true);
          lastTap = null;
        } else {
          onSelectRef.current(null);
          lastTap = { ...p, t: now };
        }
        return;
      }
      // A flick: the sky glides on and slows down.
      const first = trail[0];
      const last = trail[trail.length - 1];
      if (g.multi || !first || !last || reduceMotion()) return;
      const dt = Math.max(1, last.t - first.t);
      let vx = (last.x - first.x) / dt;
      let vy = (last.y - first.y) / dt;
      if (now - last.t > 80 || Math.hypot(vx, vy) < 0.25) return;
      let t0 = now;
      const step = (t: number) => {
        const dtf = Math.min(40, t - t0);
        t0 = t;
        const decay = Math.pow(0.94, dtf / 16);
        vx *= decay;
        vy *= decay;
        const v = view.current;
        setView({ k: v.k, x: v.x + vx * dtf, y: v.y + vy * dtf });
        glide = Math.hypot(vx, vy) > 0.02 ? requestAnimationFrame(step) : null;
      };
      glide = requestAnimationFrame(step);
    };

    const wheel = (e: WheelEvent) => {
      stop();
      stopGlide();
      setHover(null);
      const p = local(e);
      const unit = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? size.current.h : 1;
      if (e.ctrlKey || e.metaKey) {
        e.preventDefault();
        zoomAt(Math.exp(-e.deltaY * unit * 0.0022), p.x, p.y);
        return;
      }
      // Without a modifier the wheel scrolls the sky; at its edge, the page scrolls instead.
      const v = view.current;
      const next = clamp({ k: v.k, x: v.x - e.deltaX * unit, y: v.y - e.deltaY * unit });
      if (Math.abs(next.x - v.x) < 0.5 && Math.abs(next.y - v.y) < 0.5) return;
      e.preventDefault();
      moved.current = true;
      setView(next);
    };

    const dbl = (e: MouseEvent) => {
      if (onTool(e)) return;
      const p = local(e);
      e.preventDefault();
      zoomAt(1.9, p.x, p.y, true);
    };

    const leave = () => setHover(null);

    el.addEventListener('pointerdown', down);
    el.addEventListener('pointermove', move);
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
    el.addEventListener('pointerleave', leave);
    el.addEventListener('wheel', wheel, { passive: false });
    el.addEventListener('dblclick', dbl);
    return () => {
      stopGlide();
      el.removeEventListener('pointerdown', down);
      el.removeEventListener('pointermove', move);
      el.removeEventListener('pointerup', up);
      el.removeEventListener('pointercancel', up);
      el.removeEventListener('pointerleave', leave);
      el.removeEventListener('wheel', wheel);
      el.removeEventListener('dblclick', dbl);
    };
  }, [clamp, kMin, nearest, setView, stop, zoomAt]);

  useEffect(() => () => {
    stop();
    if (frame.current !== null) cancelAnimationFrame(frame.current);
    frame.current = null;   // or the map mounted again would wait for a frame that never comes
  }, [stop]);

  const key = (e: React.KeyboardEvent) => {
    const v = view.current;
    const { w, h } = size.current;
    const step = 80;
    const moves: Record<string, [number, number]> = {
      ArrowLeft: [step, 0], ArrowRight: [-step, 0], ArrowUp: [0, step], ArrowDown: [0, -step],
    };
    const by = moves[e.key];
    if (by) {
      e.preventDefault();
      moved.current = true;
      animateTo({ k: v.k, x: v.x + by[0], y: v.y + by[1] }, 160);
    } else if (e.key === '+' || e.key === '=') {
      e.preventDefault();
      zoomAt(1.5, w / 2, h / 2, true);
    } else if (e.key === '-' || e.key === '_') {
      e.preventDefault();
      zoomAt(1 / 1.5, w / 2, h / 2, true);
    } else if (e.key === '0') {
      e.preventDefault();
      moved.current = true;
      home(true);
    } else if (e.key === 'Escape') {
      onSelect(null);
    }
  };

  // ---- drawing ---------------------------------------------------------------------------------------------

  // Lines: the figure of each constellation (each star to its closest prerequisite of the same domain);
  // the other prerequisites and the bridges between domains come in when they help: once zoomed in, for
  // the selected star, and the bridges that leave a lit star or the current one (« what this opens »).
  const paths = useMemo(() => {
    const light = (id: string) => states.get(id)?.light ?? 0;
    const both = (e: { from: string; to: string }) => path !== null && path.has(e.from) && path.has(e.to);
    const out: { domain: Domain; own: string; more: string; lit: string; path: string }[] = [];
    for (const domain of layout.columns.map((c) => c.domain)) {
      let own = '';
      let more = '';
      let lit = '';
      let onPath = '';
      for (const e of layout.edges) {
        if (e.cross || layout.byId.get(e.to)?.domain !== domain) continue;
        if (light(e.from) > 0 && light(e.to) > 0) lit += e.d;
        else if (e.main && both(e)) onPath += e.d;
        else if (e.main) own += e.d;
        else more += e.d;
      }
      out.push({ domain, own, more, lit, path: onPath });
    }
    let bridges = '';
    let otherBridges = '';
    for (const e of layout.edges) {
      if (!e.cross) continue;
      if (light(e.from) > 0 || e.from === current) bridges += e.d;
      else otherBridges += e.d;
    }
    return { byDomain: out, bridges, otherBridges };
  }, [layout, states, current, path]);

  const focus = useMemo(() => {
    if (!selected) return null;
    const star = layout.byId.get(selected);
    if (!star) return null;
    const into = layout.edges.filter((e) => e.to === selected).map((e) => e.d).join('');
    const out = layout.edges.filter((e) => e.from === selected).map((e) => e.d).join('');
    return { into, out };
  }, [layout, selected]);

  const hovered = hover ? layout.byId.get(hover.id) : null;
  const hoverState = hovered ? states.get(hovered.id) : undefined;
  const v = view.current;

  return (
    <div className="qa-skymap-box">
    <div ref={wrap} className="qa-skymap" tabIndex={0} onKeyDown={key} role="group"
      aria-label="Carte du ciel, une étoile par module. Flèches : se déplacer ; plus et moins : zoomer ; zéro : tout le ciel."
      aria-describedby="qa-sky-words">
      <svg ref={svg} className="qa-skymap-svg" data-zoom="far" data-path={path ? 'true' : undefined} data-focus={focus ? 'true' : undefined} aria-hidden="true">
        <defs>
          <radialGradient id="qa-glow-blanc">
            <stop offset="0%" style={{ stopColor: '#FFFFFF', stopOpacity: 0.7 }} />
            <stop offset="45%" style={{ stopColor: '#FFFFFF', stopOpacity: 0.16 }} />
            <stop offset="100%" style={{ stopColor: '#FFFFFF', stopOpacity: 0 }} />
          </radialGradient>
          {layout.columns.map((c) => (
            <radialGradient key={c.domain} id={`qa-glow-${c.domain}`}>
              <stop offset="0%" style={{ stopColor: `var(--qa-sky-${c.domain})`, stopOpacity: 0.55 }} />
              <stop offset="35%" style={{ stopColor: `var(--qa-sky-${c.domain})`, stopOpacity: 0.16 }} />
              <stop offset="100%" style={{ stopColor: `var(--qa-sky-${c.domain})`, stopOpacity: 0 }} />
            </radialGradient>
          ))}
          {layout.columns.map((c) => (
            <radialGradient key={c.domain} id={`qa-neb-${c.domain}`}>
              <stop offset="0%" style={{ stopColor: `var(--qa-sky-${c.domain})`, stopOpacity: 0.085 }} />
              <stop offset="100%" style={{ stopColor: `var(--qa-sky-${c.domain})`, stopOpacity: 0 }} />
            </radialGradient>
          ))}
        </defs>
        <g ref={world} className="qa-sky-world">
          <g className="qa-sky-nebulae">
            {layout.glows.map((g, k) => <ellipse key={k} cx={g.x} cy={g.y} rx={g.rx} ry={g.ry} fill={`url(#qa-neb-${g.domain})`} />)}
          </g>
          <path className="qa-sky-field" data-b="0" d={layout.field[0]} />
          <path className="qa-sky-field" data-b="1" d={layout.field[1]} />
          <path className="qa-sky-field" data-b="2" d={layout.field[2]} />
          <g className="qa-sky-bands">
            {layout.bands.slice(1).map((b) => <line key={b.phase} x1={0} x2={layout.width} y1={b.y0} y2={b.y0} />)}
          </g>
          <path className="qa-sky-bridges-more" d={paths.otherBridges} />
          {paths.bridges && <path className="qa-sky-bridges" d={paths.bridges} />}
          {paths.byDomain.map((p) => (
            <g key={p.domain} style={{ ['--c' as string]: `var(--qa-sky-${p.domain})` }}>
              <path className="qa-sky-edges-more" d={p.more} />
              <path className="qa-sky-edges" d={p.own} />
              {p.path && <path className="qa-sky-edges qa-sky-edges-path" d={p.path} />}
              {p.lit && <path className="qa-sky-edges-lit" d={p.lit} />}
            </g>
          ))}
          {focus && <path className="qa-sky-focus-in" d={focus.into} />}
          {focus && <path className="qa-sky-focus-out" d={focus.out} />}
          {layout.stars.map((star) => (
            <Star key={star.id} star={star} state={states.get(star.id)} status={states.has(star.id) ? moduleStatus(states.get(star.id)!, star.prereqs, states, due.get(star.id)) : 'redaction'} selected={star.id === selected}
              current={star.id === current} fresh={fresh.has(star.id)} onPath={path ? path.has(star.id) : null} />
          ))}
        </g>
        <g ref={pins} className="qa-sky-pins">
          {layout.columns.map((c) => (
            <g key={c.domain} className="qa-sky-const" style={{ ['--c' as string]: `var(--qa-sky-${c.domain})` }}>
              <text className="qa-sky-const-full" textAnchor="middle">{c.label}</text>
              <text className="qa-sky-const-short" textAnchor="middle">{SHORT[c.domain] ?? c.label}</text>
            </g>
          ))}
          {layout.bands.map((b) => (
            <g key={b.phase} className="qa-sky-phase">
              <text className="qa-sky-phase-full" y={4}>{`Phase ${b.phase} · ${b.label}`}</text>
              <text className="qa-sky-phase-short" y={4}>{`Phase ${b.phase}`}</text>
              <g className="qa-sky-phase-num"><circle cx={9} cy={0} r={8.5} /><text x={9} y={3.6} textAnchor="middle">{b.phase}</text></g>
            </g>
          ))}
        </g>
      </svg>
      {hovered && (
        <div className="qa-skymap-tip" aria-hidden="true"
          style={{ left: hovered.x * v.k + v.x, top: hovered.y * v.k + v.y }}>
          <span className="qa-skymap-tip-title">{hovered.module.titre}</span>
          {hoverState && <span className="qa-skymap-tip-state">{levelWords(hoverState)}</span>}
        </div>
      )}
    </div>
      <div className="qa-skymap-tools">
        <button type="button" className="qa-skymap-tool" aria-label="Zoomer" onClick={() => zoomAt(1.6, size.current.w / 2, size.current.h / 2, true)}>
          <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14" stroke="currentColor" strokeWidth="2" strokeLinecap="round" /></svg>
        </button>
        <button type="button" className="qa-skymap-tool" aria-label="Dézoomer" onClick={() => zoomAt(1 / 1.6, size.current.w / 2, size.current.h / 2, true)}>
          <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14" stroke="currentColor" strokeWidth="2" strokeLinecap="round" /></svg>
        </button>
        <button type="button" className="qa-skymap-tool" aria-label="Voir tout le ciel" onClick={() => { moved.current = true; home(true); }}>
          <Icon name="sky" size={18} />
        </button>
      </div>
      <p className="qa-skymap-hint" aria-hidden="true">Pince pour zoomer, touche une étoile</p>
    </div>
  );
});
