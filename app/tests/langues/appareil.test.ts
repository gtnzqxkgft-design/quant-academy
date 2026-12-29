// The languages kept on this device (src/offline/langues.ts): a cache of their own, a bundle of sounds spoilt on the device or on
// the way, the network that breaks, a new version of the week; and the words of the card in « Moi ». The browser and the network
// are those of the tests of the courses (tests/offline/site.ts), with the files of the languages added.

import { afterEach, describe, expect, it, vi } from 'vitest';
import { INDEX_LANGUES, type FichiersLangues, type Semaine } from '../../src/content/langues';
import type { LanguesState } from '../../src/offline/langues';
import { BASE, Browser, openApp, print, Site } from '../offline/site';
import { bytesOf, files, info, week } from './semaine';

const SONS = week.sons.chemin;
const WEEK = info.chemin;

/** The site of the courses, with the languages: their files, their list, and what happens to them. */
class SiteLangues extends Site {
  langues = new Map<string, Buffer>([INDEX_LANGUES, WEEK, SONS].map((path) => [path, bytesOf(path)]));
  bad = new Map<string, 'cut' | 'hang' | 'page' | '404' | Buffer>();
  got: string[] = [];

  override list(): FichiersLangues {
    const entry = (path: string): [string, [string, number, number]] => { const bytes = this.langues.get(path)!; return [path, [print(bytes), bytes.length, bytes.length]]; };
    const all = [...this.langues.keys()].map(entry);
    return { ...super.list(), langues: Object.fromEntries(all.filter(([path]) => path.endsWith('.json'))), sons: Object.fromEntries(all.filter(([path]) => path.endsWith('.bin'))) };
  }

  override answer(path: string, signal: AbortSignal | null | undefined): Promise<Response> {
    const bytes = this.langues.get(path);
    if (!/^(langues|sons)\//.test(path)) return super.answer(path, signal);
    this.got.push(path);
    const failure = this.bad.get(path) ?? this.bad.get('*');
    if (failure === 'cut') return Promise.reject(new TypeError('Failed to fetch'));
    if (failure === 'hang') return new Promise((_, reject) => { signal?.addEventListener('abort', () => reject(new DOMException('', 'AbortError'))); });
    if (failure === 'page') return Promise.resolve(new Response('<!doctype html><title>Connexion</title>', { headers: { 'content-type': 'text/html' } }));
    if (failure === '404' || bytes === undefined) return Promise.resolve(new Response('', { status: 404 }));
    return Promise.resolve(new Response(new Uint8Array(failure ?? bytes)));
  }
}

async function open(site: SiteLangues, browser: Browser, link: Record<string, unknown> = {}) {
  const app = await openApp(site, browser, site.list(), link);
  return { ...app, ...await import('../../src/offline/langues'), ...await import('../../src/offline/LanguesCard') };
}
const entries = (browser: Browser) => browser.shelves.get('qa-langues')?.entries ?? new Map<string, { bytes: ArrayBuffer }>();
const names = (browser: Browser): string[] => [...entries(browser).keys()].map((url) => url.slice(`${BASE}content/`.length)).sort();
const spoil = (browser: Browser, path: string): void => {
  const [, entry] = [...entries(browser)].find(([url]) => url.includes(path))!;
  new Uint8Array(entry.bytes)[200]! ^= 0xff;
};
const flipped = (path: string): Buffer => { const bytes = Buffer.from(bytesOf(path)); bytes[300]! ^= 0xff; return bytes; };
/** The week corrected and published again: its new sounds have another address, the former ones are gone from the site. */
function republish(site: SiteLangues): string {
  const sounds = Buffer.concat([bytesOf(SONS), Buffer.from([0])]);
  const chemin = `sons/zh/S1.${print(sounds).slice(0, 8)}.bin`;
  const next: Semaine = { ...week, titre: 'Se présenter, corrigé', sons: { ...week.sons, chemin, octets: sounds.length, empreinte: print(sounds) } };
  site.langues.delete(SONS);
  site.langues.set(chemin, sounds).set(WEEK, Buffer.from(JSON.stringify(next)));
  return chemin;
}
const whole = [INDEX_LANGUES, SONS, WEEK].map((path) => `${path}?e=${{ ...files.langues, ...files.sons }[path]![0]}`).sort();

afterEach(async () => {
  vi.useRealTimers();
  await new Promise((resolve) => { setTimeout(resolve, 30); });             // what the last opening still notes of the device
  vi.unstubAllGlobals();
});

describe('le chinois sur l\'appareil', () => {
  it('is kept whole, in a cache of its own, and opens afterwards without the network', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    const app = await open(site, browser);
    await app.keepAll(false);
    expect(names(browser)).toEqual(whole);
    expect(browser.kept()).toEqual([]);                                            // the courses are not concerned
    expect(app.languesState()).toMatchObject({ read: true, possible: true, total: 3, here: 3, left: 0, busy: false, trouble: null, wait: null });

    [site.got, site.failure] = [[], 'cut'];
    site.bad.set('*', 'cut');
    const later = await open(site, browser);
    const index = await later.loadIndex();
    const read = await later.loadWeek(index!.langues[0]!.semaines[0]!);
    const sounds = await later.loadSounds(read);
    expect(Buffer.from(await sounds.arrayBuffer())).toEqual(bytesOf(SONS));
    expect(site.got).toEqual([]);
  });

  it('keeps what is opened, without waiting for the rest', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    const app = await open(site, browser);
    await app.loadWeek((await app.loadIndex())!.langues[0]!.semaines[0]!);
    expect(names(browser)).toEqual(whole.filter((name) => !name.includes('sons/')));
    // the count of what is kept follows the page by a moment
    await vi.waitFor(() => expect(app.languesWords({ ...app.languesState(), read: true }, 'Chinois').text).toBe('Une partie du chinois est sur cet appareil.'));
  });

  it('throws away a bundle spoilt here, and asks for it once', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    await (await open(site, browser)).keepAll(false);
    spoil(browser, SONS);
    site.got = [];
    const app = await open(site, browser);
    expect(Buffer.from(await (await app.loadSounds(week)).arrayBuffer())).toEqual(bytesOf(SONS));
    expect(site.got).toEqual([SONS]);
    expect(names(browser)).toEqual(whole);
  });

  it('never plays a bundle spoilt on the way, nor the page of a network, and takes the good one afterwards', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    const app = await open(site, browser);
    for (const failure of [flipped(SONS), Buffer.from(bytesOf(SONS)).subarray(0, 900), 'page'] as const) {
      site.bad.set(SONS, failure);
      await expect(app.loadSounds(week)).rejects.toMatchObject({ kind: 'page' });
      await app.keepAll(true);
      expect(app.languesState()).toMatchObject({ trouble: 'page', here: 2, total: 3 });
      expect(names(browser).some((name) => name.startsWith('sons/'))).toBe(false);
    }
    site.bad.clear();
    expect((await app.loadSounds(week)).size).toBe(week.sons.octets);
    await app.askLangues();
    expect(app.languesState()).toMatchObject({ trouble: null, here: 3 });
  });

  it('says what stopped it: no network, a mute site, a file that is gone', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    const app = await open(site, browser);
    site.bad.set(SONS, 'cut');
    await expect(app.loadSounds(week)).rejects.toMatchObject({ kind: 'silence' });
    app.setOnline(false);
    await expect(app.loadSounds(week)).rejects.toMatchObject({ kind: 'offline' });
    app.setOnline(true);
    site.bad.set(SONS, '404');
    await expect(app.loadSounds(week)).rejects.toMatchObject({ kind: 'absent' });
    vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] });
    site.bad.set(SONS, 'hang');
    const mute = expect(app.loadSounds(week)).rejects.toMatchObject({ kind: 'silence' });
    await vi.advanceTimersByTimeAsync(25_000);
    await mute;
  });

  it('waits for the button when the network costs money, and says so when there is no room', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    const saving = await open(site, browser, { saveData: true });
    await saving.keepAll(false);
    expect([names(browser), saving.languesState().wait]).toEqual([[], 'economie']);
    await saving.askLangues();
    expect(names(browser)).toEqual(whole);

    const full = new Browser();
    full.quota = 10_000_000 + 20_000;                                              // the reserve, the lessons, not the sounds
    const app = await open(site, full);
    await app.askLangues();
    expect(app.languesState()).toMatchObject({ trouble: 'place', here: 2 });
    expect((await app.loadSounds(week)).size).toBe(week.sons.octets);              // heard all the same
  });

  it('takes a new version of the week with its own sounds, then lets the former one go', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    await (await open(site, browser)).keepAll(false);
    const chemin = republish(site);
    const app = await open(site, browser);
    expect((await app.loadWeek(info)).titre).toBe('Se présenter, corrigé');
    await app.keepAll(false);
    expect(names(browser)).toHaveLength(3);
    expect(names(browser).some((name) => name.startsWith(chemin))).toBe(true);
    expect(names(browser).some((name) => name.startsWith(SONS))).toBe(false);
  });

  it('keeps the former week with its own sounds while the new one has none', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    await (await open(site, browser)).keepAll(false);
    const chemin = republish(site);
    site.bad.set(chemin, 'cut');                                                   // the update stops after the week, before its sounds
    const app = await open(site, browser);
    const next = await app.loadWeek(info);
    expect(next.sons.chemin).toBe(chemin);
    await expect(app.loadSounds(next)).rejects.toMatchObject({ kind: 'silence' });
    await app.keepAll(true);
    expect(names(browser).some((name) => name.startsWith(SONS))).toBe(true);       // nothing leaves before everything is here
    const former = await app.semaineEntiere(info);
    expect(former?.week).toEqual(week);
    expect(Buffer.from(await former!.bytes.arrayBuffer())).toEqual(bytesOf(SONS));

    spoil(browser, SONS);
    expect(await app.semaineEntiere(info)).toBeNull();                             // a spoilt bundle is never played, former or not
  });

  it('does not say it is here when a file is spoilt, even without a network', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    await (await open(site, browser)).keepAll(false);
    spoil(browser, SONS);
    site.bad.set('*', 'cut');
    const app = await open(site, browser);
    await app.lookAgain();
    expect(app.languesState()).toMatchObject({ read: true, here: 2, total: 3 });
    expect(app.languesWords(app.languesState(), 'Chinois').done).toBe(false);
  });

  it('is nothing at all on a site without languages, or in an app that keeps nothing', async () => {
    const [site, browser] = [new SiteLangues('MATH-101.C1'), new Browser()];
    site.langues.clear();
    const app = await open(site, browser);
    expect(await app.loadIndex()).toBeNull();
    await app.keepAll(false);
    expect([site.got, app.languesState().total]).toEqual([[], 0]);

    const other = new SiteLangues('MATH-101.C1');
    const closed = await open(other, new Browser());
    vi.stubGlobal('caches', undefined);
    expect((await closed.loadWeek(info)).id).toBe('zh.S1');
    await closed.lookAgain();
    expect(closed.languesState().possible).toBe(false);
  });
});

describe('ce que dit la carte de « Moi »', () => {
  const state = (change: Partial<LanguesState> = {}): LanguesState =>
    ({ read: true, possible: true, total: 3, here: 0, size: 0, left: 1_400_000, busy: false, trouble: null, wait: null, ...change });
  it('one sentence, and a button only when it serves', async () => {
    const { languesWords } = await open(new SiteLangues('MATH-101.C1'), new Browser());
    const said = (change?: Partial<LanguesState>) => languesWords(state(change), 'Chinois');
    expect(said()).toMatchObject({ tone: 'wait', button: 'Garder le chinois', text: 'Le chinois n\'est pas encore sur cet appareil.' });
    expect(said({ busy: true })).toMatchObject({ button: '', text: 'Le chinois arrive.' });
    expect(said({ here: 3, left: 0, size: 1_400_000 })).toMatchObject({ tone: 'ok', done: true, button: '' });
    expect(said({ here: 3, left: 0, size: 20_000 }).more).toMatch(/^Moins de 0,1/);
    expect(said({ trouble: 'page' })).toMatchObject({ tone: 'off', button: 'Réessayer' });
    expect(said({ wait: 'mobile' }).button).toBe('Garder le chinois');
    expect(said({ possible: false })).toMatchObject({ tone: 'off', button: '' });
    for (const trouble of ['offline', 'silence', 'page', 'absent', 'place'] as const) {
      expect(said({ trouble }).more).not.toMatch(/undefined|cache|erreur|qa-/i);
    }
  });
});
