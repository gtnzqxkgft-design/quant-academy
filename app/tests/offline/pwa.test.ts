// The app itself on the device (src/ui/pwa.ts): a first installation that fails is tried again, a new version is looked
// for on demand, and a page whose version was changed by another window reloads at the next change of screen.

import Dexie from 'dexie';
import { IDBFactory, IDBKeyRange } from 'fake-indexeddb';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { event } from '../compte/cloud';

class Worker extends EventTarget {
  state = 'installing';
  said: unknown[] = [];
  become(state: string): void {
    this.state = state;
    this.dispatchEvent(new Event('statechange'));
  }
  postMessage(message: unknown): void { this.said.push(message); }
}
class Registration extends EventTarget {
  installing: Worker | null = null;
  waiting: Worker | null = null;
  active: Worker | null = null;
  checks = 0;
  found: Worker | null = null;                                 // what the next check brings
  async update(): Promise<void> {
    this.checks += 1;
    if (this.found) this.begin(this.found);
    this.found = null;
  }
  begin(worker: Worker): Worker {
    this.installing = worker;
    this.dispatchEvent(new Event('updatefound'));
    return worker;
  }
  end(state: 'installed' | 'activated' | 'redundant'): void {
    const worker = this.installing!;
    this.installing = null;
    if (state === 'installed') this.waiting = worker;
    if (state === 'activated') this.active = worker;
    worker.become(state);
  }
}

const courses = vi.fn();
vi.mock('../../src/offline/courses', () => ({ start: courses }));

function open(controller: Worker | null) {
  const page = Object.assign(new EventTarget(), { setTimeout, clearTimeout, visibilityState: 'visible', readyState: 'complete', querySelector: () => null, querySelectorAll: () => [] });
  const place = { hash: '#/quiz/MATH-101.C1', reload: vi.fn() };
  let ready: () => void = () => undefined;
  const container = Object.assign(new EventTarget(), { controller, ready: new Promise<void>((resolve) => { ready = resolve; }), register: vi.fn<() => Promise<Registration>>() });
  vi.stubGlobal('window', page);
  vi.stubGlobal('document', page);
  vi.stubGlobal('location', place);
  vi.stubGlobal('navigator', { onLine: true, serviceWorker: container });
  const see = (state: 'visible' | 'hidden') => {
    page.visibilityState = state;
    page.dispatchEvent(new Event('visibilitychange'));
  };
  const go = (hash: string) => {
    place.hash = hash;
    page.dispatchEvent(new Event('hashchange'));
  };
  return { page, place, container, see, go, ready: () => ready() };
}

beforeEach(() => {
  Dexie.dependencies.indexedDB = new IDBFactory();
  Dexie.dependencies.IDBKeyRange = IDBKeyRange;
  vi.stubEnv('PROD', true);
  vi.resetModules();
  vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout', 'Date'] });
  courses.mockClear();
});
afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
  vi.unstubAllEnvs();
});

const seconds = (n: number) => vi.advanceTimersByTimeAsync(n * 1000);

describe('l\'app sur l\'appareil', () => {
  it('tries the first installation again until it works, and does not hold the courses back meanwhile', async () => {
    const { container } = open(null);
    const lost = [new Registration(), new Registration()];
    const good = new Registration();
    for (const one of [...lost, good]) container.register.mockImplementationOnce(async () => { one.begin(new Worker()); return one; });
    const { registerServiceWorker } = await import('../../src/ui/pwa');
    registerServiceWorker();
    await seconds(5);
    expect(container.register).toHaveBeenCalledTimes(1);
    expect(courses).not.toHaveBeenCalled();                                    // the app first
    lost[0]!.end('redundant');                                                 // one file lost on the way
    await seconds(4);
    expect(courses).toHaveBeenCalledTimes(1);
    await seconds(27);
    expect(container.register).toHaveBeenCalledTimes(2);
    lost[1]!.end('redundant');
    await seconds(100);
    expect(container.register).toHaveBeenCalledTimes(2);                        // less and less often
    await seconds(21);
    expect(container.register).toHaveBeenCalledTimes(3);
    good.end('activated');
    await seconds(3600);
    expect(container.register).toHaveBeenCalledTimes(3);
  });

  it('tries again when the site did not give the first file, and brings the courses after a while when nothing answers', async () => {
    const { container, page } = open(null);
    container.register.mockRejectedValueOnce(new TypeError('Failed to fetch')).mockReturnValue(new Promise(() => undefined));
    const { registerServiceWorker } = await import('../../src/ui/pwa');
    registerServiceWorker();
    await seconds(5);
    expect(container.register).toHaveBeenCalledTimes(1);
    page.dispatchEvent(new Event('online'));
    expect(container.register).toHaveBeenCalledTimes(2);
    await seconds(18);
    expect(courses).not.toHaveBeenCalled();
    await seconds(6);
    expect(courses).toHaveBeenCalledTimes(1);
  });

  it('looks for a new version on demand, and waits until it is installed', async () => {
    const { container } = open(new Worker());
    const registration = new Registration();
    registration.active = container.controller;
    container.register.mockResolvedValue(registration);
    const { onApp, updateApp } = await import('../../src/ui/pwa');
    const heard = vi.fn();
    onApp(heard);
    await updateApp();
    expect(registration.checks).toBe(1);                                       // nothing new
    registration.found = new Worker();
    let over = false;
    const update = updateApp().then(() => { over = true; });
    await seconds(10);
    expect([registration.checks, over]).toEqual([2, false]);
    registration.end('installed');
    await update;
    expect(heard).toHaveBeenCalled();
    registration.update = () => Promise.reject(new TypeError('Failed to fetch'));
    await updateApp();                                                          // no network: over, without an error
  });

  it('reloads at the next change of screen when another window changed the version, never before', async () => {
    const { container, place, see, go } = open(new Worker());
    const registration = new Registration();
    registration.active = container.controller;
    container.register.mockResolvedValue(registration);
    const { appMoved, registerServiceWorker } = await import('../../src/ui/pwa');
    registerServiceWorker();
    await seconds(1);
    go('#/quiz/MATH-101.C2');
    container.dispatchEvent(new Event('controllerchange'));
    see('hidden');                                                             // in the middle of a quiz
    see('visible');
    await seconds(60);
    expect(appMoved()).toBe(true);
    expect(place.reload).not.toHaveBeenCalled();
    go('#/lecon/MATH-101.C1');
    await vi.waitFor(() => expect(place.reload).toHaveBeenCalledTimes(1));
  });

  it('never reloads over an answer the device could not write', async () => {
    const { container, place, see, go } = open(new Worker());
    const registration = new Registration();
    registration.active = container.controller;
    registration.waiting = new Worker();
    container.register.mockResolvedValue(registration);
    const { registerServiceWorker } = await import('../../src/ui/pwa');
    const { clearUnsaved, keepUnsaved } = await import('../../src/store/unsaved');
    registerServiceWorker();
    await seconds(1);
    keepUnsaved([event('card_answered', {}, { ref_id: 'MATH-101.C1.S1.c01' })], new DOMException('', 'QuotaExceededError'));
    go('#/');
    see('hidden');
    expect(registration.waiting.said).toEqual([]);
    container.dispatchEvent(new Event('controllerchange'));                     // another window did it
    see('hidden');
    go('#/carte');
    await seconds(5);
    expect(place.reload).not.toHaveBeenCalled();
    clearUnsaved();
    go('#/');
    await vi.waitFor(() => expect(place.reload).toHaveBeenCalledTimes(1));
  });

  it('does not take the first version for a change', async () => {
    const { container, place, go } = open(null);
    container.register.mockResolvedValue(new Registration());
    const { appMoved, registerServiceWorker } = await import('../../src/ui/pwa');
    registerServiceWorker();
    container.dispatchEvent(new Event('controllerchange'));                     // the first installation takes the page over
    go('#/');
    await seconds(5);
    expect(appMoved()).toBe(false);
    expect(place.reload).not.toHaveBeenCalled();
    container.dispatchEvent(new Event('controllerchange'));
    expect(appMoved()).toBe(true);
  });
});
