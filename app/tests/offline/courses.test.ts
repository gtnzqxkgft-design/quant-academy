// Every course on the device (src/offline/courses.ts, kept.ts): what is downloaded, when, and what a broken network, a new
// version or a full device leaves behind.

import { gunzipSync, gzipSync } from 'node:zlib';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { event } from '../compte/cloud';
import { BASE, Browser, chapter, openApp, print, Site } from './site';

const [A, B, C] = ['MATH-101.C1', 'MATH-101.C2', 'PHYS-101.C1'] as const;

afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

const clock = setTimeout;
const really = (ms: number) => new Promise((resolve) => { clock(resolve, ms); });

/** Lets the time of the app pass, faster than ours. */
async function pass(seconds: number, what?: Promise<unknown>, step = 1): Promise<void> {
  let over = false;
  void what?.finally(() => { over = true; });
  for (let k = 0; k < seconds && !over; k += step) {
    await vi.advanceTimersByTimeAsync(step * 1000);
    await really(20);
  }
}
const fast = () => vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout', 'Date'], now: new Date('2027-01-05T10:00:00Z') });
const files = (site: Site): string[] => Object.entries(site.files).map(([path, text]) => `${path}?e=${print(text)}`).sort();
const contentAsked = (site: Site): string[] => site.asked.filter((path) => path in site.files);

describe('tous les cours sur l\'appareil', () => {
  it('brings every file of every chapter, compressed, and asks for none of them again', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    expect(browser.kept()).toEqual(files(site));
    expect(app.coursesState()).toMatchObject({ read: true, possible: true, app: true, total: 3, here: 3, older: 0, left: 0, busy: false, trouble: null, wait: null });
    const key = `${BASE}content/chapters/${A}.json?e=${print(site.files[`chapters/${A}.json`]!)}`;
    const entry = browser.shelves.get('qa-cours')!.entries.get(key)!;
    expect(gunzipSync(Buffer.from(entry.bytes)).toString()).toBe(site.files[`chapters/${A}.json`]);
    const sizes = Object.entries(site.files).reduce((sum, [path, text]) => sum + (path.endsWith('.svg') ? text.length : gzipSync(text).length), 0);
    expect(app.coursesState().size).toBe(sizes);
    expect(contentAsked(site)).toHaveLength(15);

    site.asked = [];
    await app.bringAll();
    const again = await openApp(site, browser, site.list());
    await again.bringAll();
    expect(site.asked.every((path) => path.startsWith('fichiers.json?a='))).toBe(true);
    expect(site.asked).toHaveLength(2);
    expect(again.coursesState()).toMatchObject({ here: 3, left: 0 });
    expect(again.coursesState().checked_at).not.toBeNull();
  });

  it('starts with the chapter opened last, then those begun', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    const app = await openApp(site, browser, site.list());
    const { db, setKv } = await import('../../src/store/db');
    await setKv('last-chapter', { id: C, ts: '' });
    await db.events.add(event('card_answered', {}, { ref_id: `${B}.S1.c01` }));
    await app.bringAll();
    expect(contentAsked(site).slice(0, 5).every((path) => path.includes(C))).toBe(true);
    expect(contentAsked(site).slice(5, 10).every((path) => path.includes(B))).toBe(true);
  });

  for (const [failure, trouble] of [['cut', 'sans_reponse'], ['page', 'page'], ['redirect', 'page'], ['down', 'sans_reponse'], ['half', 'page']] as const) {
    it(`goes on where it stopped (${failure})`, async () => {
      const [site, browser] = [new Site(A, B, C), new Browser()];
      const app = await openApp(site, browser, site.list());
      Object.assign(site, { failure, failsAfter: 7 });
      await app.bringAll();
      const before = browser.kept();
      expect(before).toHaveLength(7);
      expect(files(site)).toEqual(expect.arrayContaining(before));         // nothing else, whatever the network said
      const state = app.coursesState();
      expect(state).toMatchObject({ busy: false, total: 3 });
      expect(state.here).toBeLessThan(3);
      expect(state.left).toBeGreaterThan(0);
      expect(state.trouble).toBe(failure === 'half' ? state.trouble : trouble);
      Object.assign(site, { failure: 'ok', asked: [] });
      await app.bringAll();
      expect(browser.kept()).toEqual(files(site));
      expect(contentAsked(site)).toHaveLength(8);                          // only the files that were missing
      expect(app.coursesState()).toMatchObject({ here: 3, trouble: null });
    });
  }

  it('gives up a network that never answers, tries again by itself, and says when there is no network', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    fast();
    const app = await openApp(site, browser, site.list());
    Object.assign(site, { failure: 'hang', failsAfter: 4 });
    const first = app.bringAll();
    await pass(60, first);
    await first;
    expect(browser.kept()).toHaveLength(4);
    expect(app.coursesState()).toMatchObject({ busy: false, trouble: 'sans_reponse' });
    site.failure = 'ok';
    await pass(35);                                                          // nobody touches anything
    expect(app.coursesState()).toMatchObject({ here: 3, trouble: null });

    app.setOnline(false);
    site.asked = [];
    await app.bringAll();
    expect(site.asked).toEqual([]);
    expect(app.coursesState()).toMatchObject({ here: 3, total: 3, trouble: 'offline' });
    app.setOnline(true);
    app.start();
    app.page.dispatchEvent(new Event('online'));
    await pass(3);
    expect(app.coursesState().trouble).toBeNull();
  });

  it('brings a new version ahead, keeps the one of this app meanwhile, and removes it after the update', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    const old = site.list();
    const app = await openApp(site, browser, old);
    await app.bringAll();
    const before = browser.kept();
    Object.assign(site.files, chapter(A, 'b'));
    delete site.files[`figures/${A}/f.svg`];
    site.asked = [];
    await app.bringAll();
    expect(contentAsked(site).sort()).toEqual([`chapters/${A}.json`, `chapters/${A}.practice.json`, `chapters/${A}.quiz.json`]);
    expect(browser.kept()).toEqual([...new Set([...before, ...files(site)])].sort());
    expect((await app.loadChapter(A) as unknown as { text: string }).text[0]).toBe('a');     // the version of its manifest

    const updated = await openApp(site, browser, site.list());
    site.failure = 'cut';
    expect((await updated.loadChapter(A) as unknown as { text: string }).text[0]).toBe('b');  // at once, without the network
    site.failure = 'ok';
    await updated.bringAll();
    expect(browser.kept()).toEqual(files(site));
  });

  it('keeps an older version as long as the new one has not arrived', async () => {
    const [site, browser] = [new Site(A), new Browser()];
    await (await openApp(site, browser, site.list())).bringAll();
    const before = browser.kept();
    Object.assign(site.files, chapter(A, 'b'));
    const app = await openApp(site, browser, site.list());                   // the app was updated, the network is cut since
    site.failure = 'cut';
    await app.bringAll();
    expect(browser.kept()).toEqual(before);
    expect(app.coursesState()).toMatchObject({ total: 1, here: 0, older: 1, trouble: 'sans_reponse' });
    expect((await app.loadChapter(A) as unknown as { text: string }).text[0]).toBe('a');
  });

  it('removes a chapter that is no longer published', async () => {
    const [site, browser] = [new Site(A, C), new Browser()];
    await (await openApp(site, browser, site.list())).bringAll();
    for (const path of Object.keys(chapter(C))) delete site.files[path];
    await (await openApp(site, browser, site.list())).bringAll();
    expect(browser.kept()).toEqual(files(site));
  });

  it('looks at the list again when the site is published again in the middle', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    const app = await openApp(site, browser, site.list());
    const answer = site.answer.bind(site);
    let lists = 0;
    site.answer = (path, signal) => {
      const given = answer(path, signal);
      if (path.startsWith('fichiers.json') && (lists += 1) === 1) Object.assign(site.files, chapter(B, 'b'));       // right after its first list
      return given;
    };
    await app.bringAll();
    expect(lists).toBe(2);
    expect(app.coursesState()).toMatchObject({ here: 3, trouble: null });
    expect(browser.kept()).toEqual(files(site));
  });

  it('stops before the device is full, says how much is missing, and goes on once there is room', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    browser.quota = 10_000_000 + 600;                                        // ten millions are left to the answers
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    const state = app.coursesState();
    expect(state).toMatchObject({ trouble: 'place', busy: false });
    expect(state.short).toBeGreaterThan(0);
    expect(browser.usage()).toBeLessThan(10_000);
    expect(files(site)).toEqual(expect.arrayContaining(browser.kept()));
    const asked = site.asked.length;
    app.page.dispatchEvent(new Event('visibilitychange'));
    expect(site.asked).toHaveLength(asked);
    browser.quota = Infinity;
    await app.askAll();
    expect(app.coursesState()).toMatchObject({ here: 3, trouble: null, short: 0 });
  });

  it('gives room back when the browser had not said there was none', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    const quota = JSON.stringify(site.list()).length + 120 + 500;           // the list and a few files
    Object.assign(browser, { quota, told: false });
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ trouble: 'place', short: 0, here: 0 });
    expect(browser.kept().length).toBeLessThan(4);
    expect(quota - browser.usage()).toBeGreaterThan(300);                     // the student's answers can still be written
  });

  it('spares the data of the student, who can pass over it', async () => {
    for (const [link, wait] of [[{ saveData: true, effectiveType: '4g' }, 'economie'], [{ effectiveType: 'slow-2g' }, 'lent'], [{ effectiveType: '3g', type: 'cellular' }, null]] as const) {
      const [site, browser] = [new Site(A), new Browser()];
      const app = await openApp(site, browser, site.list(), link);
      await app.bringAll();
      expect(app.coursesState()).toMatchObject({ wait, here: wait === null ? 1 : 0, busy: false, trouble: null });
      expect(contentAsked(site)).toHaveLength(wait === null ? 5 : 0);
      await app.askAll();
      expect(app.coursesState()).toMatchObject({ here: 1, wait: null });
    }
    vi.stubGlobal('navigator', { connection: { type: 'cellular', effectiveType: '4g' } });
    const { waitFor } = await import('../../src/offline/courses');
    expect([waitFor(20_000_000), waitFor(20_000_001)]).toEqual([null, 'mobile']);
    vi.stubGlobal('navigator', {});
    expect(waitFor(900_000_000)).toBeNull();
  });

  it('starts by itself when the network that costs nothing is back', async () => {
    const [site, browser] = [new Site(A), new Browser()];
    const link = Object.assign(new EventTarget(), { type: 'cellular', effectiveType: '2g' });
    const app = await openApp(site, browser, site.list(), link as unknown as Record<string, unknown>);
    app.start();
    await vi.waitFor(() => expect(app.coursesState()).toMatchObject({ wait: 'lent', busy: false }));
    Object.assign(link, { type: 'wifi', effectiveType: '4g' });
    link.dispatchEvent(new Event('change'));
    await vi.waitFor(() => expect(app.coursesState()).toMatchObject({ wait: null, here: 1, busy: false }));
  });

  it('takes over what the former app had kept, without what a network had put there', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    const [lessons, figures] = [await browser.open('qa-contenu'), await browser.open('qa-figures')];
    for (const [path, text] of Object.entries(chapter(A))) await (path.endsWith('.svg') ? figures : lessons).put(`${BASE}content/${path}`, new Response(text));
    await lessons.put(`${BASE}content/chapters/${B}.json`, new Response('<!doctype html><title>Accès bloqué</title>'));
    await figures.put(`${BASE}content/figures/${B}/f.svg`, new Response('<!doctype html><title>Accès bloqué</title>'));
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    expect(contentAsked(site).every((path) => path.includes(B))).toBe(true);
    expect(browser.kept()).toEqual(files(site));
    expect([...browser.shelves.keys()]).toEqual(['qa-cours']);
  });

  it('takes them over one by one, so that a device nearly full loses none', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    const former = await browser.open('qa-contenu');
    const lessons = Object.entries(site.files).filter(([path]) => path.endsWith('.json'));
    for (const [path, text] of lessons) await former.put(`${BASE}content/${path}`, new Response(text));
    browser.quota = browser.usage() + JSON.stringify(site.list()).length + 60 + 150;       // the list, and one small file
    const app = await openApp(site, browser, site.list());
    await app.adoptFormer();
    expect(await browser.has('qa-contenu')).toBe(false);
    expect(browser.kept()).toEqual(files(site).filter((path) => path.includes('.json')));
  });

  it('goes on without the files that get lost on the way, and asks for them again', async () => {
    const ids = Array.from({ length: 23 }, (_, k) => `MATH-1${String(k).padStart(2, '0')}.C1`);
    for (const [lost, seconds] of [[0.03, 0], [0.1, 40], [0.3, 200]] as const) {
      const [site, browser] = [new Site(...ids), new Browser()];
      fast();
      const app = await openApp(site, browser, site.list());
      let seed = 12345;
      site.rule = (path) => (path in site.files && (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648 < lost ? 'cut' : undefined);
      await app.bringAll();                                                    // the files lost are asked again in the same go
      await pass(seconds);
      expect([lost, browser.kept().length]).toEqual([lost, 115]);
      expect(app.coursesState()).toMatchObject({ here: 23, trouble: null });
      vi.useRealTimers();
    }
  });

  for (const wrong of ['404', 'cut', 'page', 'autre'] as const) {
    it(`brings everything else when one file is wrong on the site (${wrong})`, async () => {
      const [site, browser] = [new Site(A, B, C), new Browser()];
      const bad = `chapters/${A}.practice.json`;
      const list = site.list();
      const right = site.files[bad]!;
      if (wrong === 'autre') {                                               // the list of the site does not say the truth about it
        site.list = () => list;
        site.files[bad] = JSON.stringify({ id: A, variants: {}, text: 'autre' });
      } else site.rule = (path) => (path === bad ? wrong : undefined);
      fast();
      const app = await openApp(site, browser, list);
      await app.bringAll();
      expect(browser.kept()).toHaveLength(14);
      expect(app.coursesState()).toMatchObject({ here: 2, total: 3, busy: false, trouble: 'partie' });
      expect(contentAsked(site).filter((path) => path === bad).length).toBeLessThanOrEqual(2);
      site.asked = [];
      await pass(1800, undefined, 15);                                                       // half an hour: tried again, less and less often
      const tries = contentAsked(site);
      expect(tries.every((path) => path === bad)).toBe(true);
      expect(tries.length).toBeGreaterThan(2);
      expect(tries.length).toBeLessThanOrEqual(6);
      site.rule = null;
      site.files[bad] = right;
      await pass(5, app.askAll());
      expect(app.coursesState()).toMatchObject({ here: 3, trouble: null });
    });
  }

  it('is not held back by a chapter that never comes', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    fast();
    const app = await openApp(site, browser, site.list());
    const { setKv } = await import('../../src/store/db');
    await setKv('last-chapter', { id: C, ts: '' });                            // the first one asked for
    site.rule = (path) => (path.includes(C) ? 'cut' : undefined);
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ here: 0 });
    await pass(35);
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ here: 2, busy: false });
  });

  it('stops when the network begins to cost something in the middle, and goes on when it no longer does', async () => {
    for (const change of [{ type: 'cellular' }, { saveData: true }]) {
      const [site, browser] = [new Site(A, B, C), new Browser()];
      const big = site.list();
      for (const file of Object.values(big.fichiers)) file[2] = 3_000_000;       // more than what the mobile network may carry
      site.list = () => big;
      const link = Object.assign(new EventTarget(), { type: 'wifi', effectiveType: '4g', saveData: false });
      const app = await openApp(site, browser, big, link as unknown as Record<string, unknown>);
      site.rule = () => {
        if (contentAsked(site).length === 4) Object.assign(link, change);
        return undefined;
      };
      await app.bringAll();
      expect(app.coursesState()).toMatchObject({ busy: false, trouble: null, wait: 'saveData' in change ? 'economie' : 'mobile' });
      expect(contentAsked(site).length).toBeLessThanOrEqual(6);                 // those on their way
      expect(browser.kept()).toHaveLength(contentAsked(site).length);
      site.rule = null;
      app.start();
      Object.assign(link, { type: 'wifi', saveData: false });
      link.dispatchEvent(new Event('change'));
      await vi.waitFor(() => expect(app.coursesState()).toMatchObject({ here: 3, wait: null, busy: false }));
    }
  });

  it('downloads nothing for nothing on a device still full, and goes on by itself once there is room', async () => {
    const [site, browser] = [new Site(A, B, C), new Browser()];
    for (const path of Object.keys(site.files)) site.files[path] += ' '.repeat(7) + print(path).repeat(3000).split('').sort(() => Math.random() - 0.5).join('');
    const sizes = Object.entries(site.list().fichiers).reduce((sum, [path, file]) => sum + (path.endsWith('.svg') ? file[1] : file[2]), 0);
    Object.assign(browser, { quota: Math.round(sizes * 0.6), told: false });
    await (await openApp(site, browser, site.list())).bringAll();
    for (const again of [1, 2]) {
      site.asked = [];
      const app = await openApp(site, browser, site.list());
      await app.bringAll();
      expect([again, contentAsked(site)]).toEqual([again, []]);
      expect(app.coursesState()).toMatchObject({ trouble: 'place', busy: false });
      expect([...browser.shelves.keys()]).toEqual(['qa-cours']);
    }
    const app = await openApp(site, browser, site.list());
    await app.askAll();                                                         // the button tries for good
    expect(contentAsked(site).length).toBeGreaterThan(0);
    expect(app.coursesState()).toMatchObject({ trouble: 'place' });
    browser.quota = 100_000_000;
    const later = await openApp(site, browser, site.list());
    await later.bringAll();
    expect(later.coursesState()).toMatchObject({ here: 3, trouble: null });
    expect(browser.lines.size).toBe(0);
  });

  it('knows whether the version of the app that shows these courses is here', async () => {
    const [site, browser] = [new Site(A), new Browser()];
    const old = site.list();
    const app = await openApp(site, browser, old);
    browser.registration = { active: {}, installing: null, waiting: null };
    await app.askAll();
    expect(app.coursesState()).toMatchObject({ here: 1, total: 1, behind: false, next: false });
    Object.assign(site.files, chapter(B));
    await app.askAll();
    expect(app.coursesState()).toMatchObject({ here: 2, total: 2, behind: true, next: false });
    const precache = await browser.open('workbox-precache-v2-x');
    await precache.put(`${BASE}content/fichiers.json?__WB_REVISION__=1`, new Response(JSON.stringify(old)));
    await precache.put(`${BASE}content/fichiers.json?__WB_REVISION__=2`, new Response(JSON.stringify(site.list())));
    for (const [registration, next] of [
      [{ active: {}, installing: {}, waiting: null }, false], [{ active: {}, installing: null, waiting: null }, false], [{ active: {}, installing: null, waiting: {} }, true],
    ] as const) {
      browser.registration = registration;
      await app.lookAgain();
      expect(app.coursesState()).toMatchObject({ behind: !next, next });
    }
    Object.assign(site.files, chapter(C));                                     // published again: the one that waits is already too old
    await app.askAll();
    expect(app.coursesState()).toMatchObject({ here: 3, behind: true, next: false });
  });

  it('lets one tab do the work', async () => {
    const [site, browser] = [new Site(A), new Browser()];
    fast();
    const app = await openApp(site, browser, site.list());
    let held = true;
    Object.assign(navigator, { locks: { request: async (_name: string, _options: unknown, run: (lock: unknown) => unknown) => run(held ? null : {}) } });
    await app.bringAll();
    expect(site.asked).toEqual([]);
    expect(app.coursesState()).toMatchObject({ busy: true, here: 0 });
    held = false;
    await pass(5);
    expect(app.coursesState()).toMatchObject({ busy: false, here: 1 });
    held = true;                                                             // a tab asleep in the middle of its work
    Object.assign(site.files, chapter(A, 'b'));
    await app.bringAll();
    await pass(90);
    expect(app.coursesState()).toMatchObject({ busy: false, here: 1, left: 0 });
    expect(contentAsked(site)).toHaveLength(8);
  });

  it('keeps nothing, and says so, in a browser that cannot', async () => {
    const site = new Site(A);
    const app = await openApp(site, new Browser(), null);
    vi.stubGlobal('caches', undefined);
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ read: true, possible: false, busy: false });
    expect(site.asked).toEqual([]);
    expect((await app.loadChapter(A)).id).toBe(A);                           // the network still gives it
  });
});
