// Opening a course (src/content/loader.ts): the device first, then a network whose answer is believed only when it is the
// course asked for.

import { afterEach, describe, expect, it, vi } from 'vitest';
import { BASE, Browser, chapter, openApp, print, Site, type Failure } from './site';

const A = 'MATH-101.C1';
const B = 'MATH-101.C2';
const text = (content: unknown): string => (content as { text: string }).text[0]!;

afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

const clock = setTimeout;
const really = (ms: number) => new Promise((resolve) => { clock(resolve, ms); });

/** Lets the time of the app pass, faster than ours, until `what` is over; how long it took. */
async function pass(seconds: number, what: Promise<unknown>): Promise<number> {
  let over = false;
  void what.catch(() => undefined).finally(() => { over = true; });
  for (let k = 0; k < seconds * 10; k += 1) {
    await really(4);
    if (over) return k / 10;
    await vi.advanceTimersByTimeAsync(100);
  }
  return seconds;
}

describe('ouverture d\'un cours', () => {
  it('opens what is on the device without asking the network', async () => {
    const [site, browser] = [new Site(A), new Browser()];
    await (await openApp(site, browser, site.list())).bringAll();
    const app = await openApp(site, browser, site.list());
    Object.assign(site, { asked: [], failure: 'hang' });
    expect((await app.loadManifest()).modules).toHaveLength(1);
    expect(text(await app.loadChapter(A))).toBe('a');
    expect(text(await app.loadPractice(A))).toBe('p');
    expect(text(await app.loadQuiz(A))).toBe('q');
    expect(site.asked).toEqual([]);
    expect(app.figureUrl(`/figures/${A}/f.svg`, true)).toBe(`content/figures/${A}/f.sombre.svg?e=${print(site.files[`figures/${A}/f.sombre.svg`]!)}`);
    expect(app.figureUrl('figures/autre.svg')).toBe('content/figures/autre.svg');
  });

  it('keeps what the network gives, for the next time', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    const app = await openApp(site, browser, site.list());
    expect(text(await app.loadChapter(A))).toBe('a');
    await vi.waitFor(() => expect(browser.kept()).toEqual([`chapters/${A}.json?e=${print(site.files[`chapters/${A}.json`]!)}`]));
    await app.keepChapters([B]);
    expect(browser.kept().filter((path) => path.includes(B))).toHaveLength(5);         // with its practice, its quiz and its figures
    expect(browser.kept().filter((path) => path.includes(A))).toHaveLength(1);
  });

  for (const failure of ['cut', 'hang', 'page', 'redirect', 'half', 'down'] as Failure[]) {
    it(`never takes anything else for a course (${failure})`, async () => {
      const [site, browser] = [new Site(A, B), new Browser()];
      await (await openApp(site, browser, site.list())).keepNow([A]);
      const kept = browser.kept();
      const mine = site.list();
      Object.assign(site.files, chapter(A, 'b'));
      vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] });
      const app = await openApp(site, browser, site.list());                 // a newer version is expected, an older one is here
      site.failure = failure;
      const opening = app.loadChapter(A);
      expect(await pass(30, opening)).toBeLessThanOrEqual(8);
      expect(text(await opening)).toBe('a');
      const none = app.loadChapter(B);                                       // nothing of it here: an error that can be tried again
      await pass(30, none);
      await expect(none).rejects.toMatchObject({ network: true });
      expect(browser.kept()).toEqual(kept);
      expect(kept.every((path) => mine.fichiers[path.split('?')[0]!]![0] === path.split('?e=')[1])).toBe(true);
      site.failure = 'ok';
      expect(text(await app.loadChapter(B))).toBe('a');
      vi.useRealTimers();
      await vi.waitFor(() => expect(browser.kept()).toHaveLength(kept.length + 1));
    });
  }

  it('waits only once for a network that says nothing, until it answers', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    await (await openApp(site, browser, site.list())).bringAll();
    Object.assign(site.files, chapter(A, 'b'), chapter(B, 'b'));
    vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] });
    const app = await openApp(site, browser, site.list());                   // updated, and nothing new has arrived yet
    site.failure = 'hang';
    const waited: number[] = [];
    for (const open of [() => app.loadChapter(A), () => app.loadPractice(A), () => app.loadChapter(B)]) waited.push(await pass(30, open()));
    expect(waited[0]).toBeGreaterThanOrEqual(3.9);
    expect(Math.max(...waited.slice(1))).toBeLessThan(0.5);
    const again = await openApp(site, browser, site.list());                 // the next opening of the app
    const opening = again.loadChapter(A);
    expect(await pass(30, opening)).toBeLessThan(0.5);
    expect(text(await opening)).toBe('a');
    site.failure = 'ok';                                                      // the network is back: what it brings is for the next time
    expect(text(await again.loadPractice(A))).toBe('p');
    vi.useRealTimers();
    await vi.waitFor(() => expect(browser.lines.size).toBe(0));
    const last = await openApp(site, browser, site.list());
    expect(text(await last.loadChapter(B))).toBe('b');
    await vi.waitFor(() => expect(browser.kept()).toContain(`chapters/${B}.json?e=${print(site.files[`chapters/${B}.json`]!)}`));      // written in the background: not in the next test
  });

  it('opens what the app before this one had kept, before it is taken over', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    const former = await browser.open('qa-contenu');
    for (const [path, body] of Object.entries(chapter(A))) await former.put(`${BASE}content/${path}`, new Response(body));
    await former.put(`${BASE}content/chapters/${B}.json`, new Response('<!doctype html><title>Accès bloqué</title>'));
    const app = await openApp(site, browser, site.list());
    site.failure = 'hang';
    expect(text(await app.loadChapter(A))).toBe('a');
    expect(text(await app.loadQuiz(A))).toBe('q');
    expect(site.asked).toEqual([]);                                           // the version expected: nobody is asked
    site.failure = 'cut';
    await expect(app.loadChapter(B)).rejects.toMatchObject({ network: true });
    Object.assign(site.files, chapter(A, 'b'));
    const updated = await openApp(site, browser, site.list());
    expect(text(await updated.loadChapter(A))).toBe('a');                    // an older one: better than nothing
  });

  it('says what happened, and does not call « network » a chapter that does not exist', async () => {
    const [site, browser] = [new Site(A), new Browser()];
    const app = await openApp(site, browser, site.list());
    await expect(app.loadChapter(B)).rejects.toMatchObject({ network: false, message: 'Ce contenu est introuvable.' });
    site.failure = 'page';
    await expect(app.loadChapter(A)).rejects.toThrow('page de connexion ou de blocage');
    site.failure = 'cut';
    await expect(app.loadQuiz(A)).rejects.toThrow('Le contenu ne répond pas.');
    app.setOnline(false);
    await expect(app.loadQuiz(A)).rejects.toThrow('ce cours n\'est pas encore sur cet appareil');
  });

  it('refuses the file of another chapter, and forgets a file spoilt on the device', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    const key = `${BASE}content/chapters/${A}.json?e=${print(site.files[`chapters/${A}.json`]!)}`;
    browser.shelves.get('qa-cours')!.entries.get(key)!.bytes = new ArrayBuffer(12);
    const right = site.files[`chapters/${A}.json`]!;
    site.files[`chapters/${A}.json`] = site.files[`chapters/${B}.json`]!;
    await expect(app.loadChapter(A)).rejects.toMatchObject({ network: true });
    expect(browser.kept()).not.toContain(key.slice(`${BASE}content/`.length));
    site.files[`chapters/${A}.json`] = right;
    expect((await app.loadChapter(A)).id).toBe(A);
  });

  it('reads a list only when it is one', async () => {
    const site = new Site(A);
    const app = await openApp(site, new Browser(), site.list());
    const list = site.list();
    expect(app.readList(list)).toEqual(list);
    for (const wrong of [null, 'x', {}, { version: 'v', fichiers: {} }, { ...list, fichiers: { ...list.fichiers, '../index.html': ['0'.repeat(16), 1, 1] } },
      { ...list, fichiers: { [`chapters/${A}.json`]: ['court', 1, 1] } }, { ...list, fichiers: { [`figures/${A}/f.svg`]: ['0'.repeat(16), 1, 1] } }]) {
      expect(app.readList(wrong)).toBeNull();
    }
  });
});
