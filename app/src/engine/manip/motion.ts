// The physics of the « manipuler » cards (docs/quant_academy/V2.md §3.3): pure functions of the settings.

/** Uniform motion: x(t) = x0 + v t. */
export function uniform(x0: number, v: number, t: number): number {
  return x0 + v * t;
}

export interface Motion {
  v: number;
  x: number;
  area: number;               // signed area under v between 0 and t: the change of position
}

/** Constant acceleration: v(t) = v0 + a t, x(t) = x0 + v0 t + a t²/2. */
export function accelerated(x0: number, v0: number, a: number, t: number): Motion {
  const area = v0 * t + (a * t * t) / 2;
  return { v: v0 + a * t, x: x0 + area, area };
}

/** The instants between 0 and tMax where v changes sign (at most one). */
export function turningPoint(v0: number, a: number, tMax: number): number | null {
  if (a === 0) return null;
  const t = -v0 / a;
  return t > 0 && t < tMax ? t : null;
}

export interface Step {
  t: number;
  v: number;
  x: number;
}

/** Number of steps of length dt from 0 to tMax; the last one is shorter when dt does not divide tMax. */
export function stepCount(dt: number, tMax: number): number {
  return Math.max(1, Math.ceil(tMax / dt - 1e-9));
}

/** Step by step: at each step the speed first (v ← v + a dt), then the position with that new speed
 * (x ← x + v dt). The last step ends exactly at tMax, so that two values of dt are compared at the same time. */
export function simulate(x0: number, v0: number, a: number, dt: number, tMax: number): Step[] {
  const n = stepCount(dt, tMax);
  const out: Step[] = [{ t: 0, v: v0, x: x0 }];
  let v = v0;
  let x = x0;
  for (let k = 1; k <= n; k += 1) {
    const before = (k - 1) * dt;
    const t = k === n ? tMax : k * dt;
    v += a * (t - before);
    x += v * (t - before);
    out.push({ t, v, x });
  }
  return out;
}

export interface Vec {
  x: number;
  y: number;
}

export function add(a: Vec, b: Vec): Vec {
  return { x: a.x + b.x, y: a.y + b.y };
}

export function norm(a: Vec): number {
  return Math.hypot(a.x, a.y);
}
