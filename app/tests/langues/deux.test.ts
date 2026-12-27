// Two weeks published (tests/academy/fixtures/semaine_zh with semaine_zh_s2 laid over it, compiled into contenu2/): the words and
// the pairs of every week begun, the sounds of several bundles, the passage from a week to the next, and the device that keeps
// them all, even when one of them is missing.

import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { INDEX_LANGUES, type FichiersLangues, type IndexLangues, type Semaine } from '../../src/content/langues';
import { tiragePaires } from '../../src/engine/langues/tirage';
import { reunir, semainesDites } from '../../src/engine/langues/reunir';
import { dayOf, daysOf, deriveLangue, doseDone, semainesCommencees, wordCards, wordQueue, wordReviewed, type DayInfo } from '../../src/store/langues';
import { BASE, Browser, openApp, print, Site } from '../offline/site';
import { at, sept } from './semaine';

const folder = fileURLToPath(new URL('./contenu2/', import.meta.url));
const bytesOf = (path: string): Buffer => readFileSync(folder + path);
const read = <T>(path: string): T => JSON.parse(bytesOf(path).toString('utf8')) as T;
const files = read<FichiersLangues>('fichiers.json');
const langue = read<IndexLangues>(INDEX_LANGUES).langues[0]!;
const [un, deux] = langue.semaines.map((info) => read<Semaine>(info.chemin)) as [Semaine, Semaine];

const jour = (n: number, quand: string) => at(doseDone({ langue: 'zh', jour: `zh.J${n}`, court: false, duree_ms: 1000 }), quand);

describe('deux semaines', () => {
  it('keeps the words and the reviews of the first week beside those of the second', () => {
    const events = [jour(1, '2026-12-28T10:00'), at(wordReviewed({ item: 'zh.m.谢谢', sens: 1, note: 'good', duree_ms: 5000 }), '2026-12-29T10:00'), jour(8, '2026-12-30T10:00')];
    const state = deriveLangue(events);
    expect(semainesCommencees(langue, deriveLangue(events.slice(0, 1))).map((one) => one.id)).toEqual(['zh.S1']);
    expect(semainesCommencees(langue, state).map((one) => one.id)).toEqual(['zh.S1', 'zh.S2']);
    const alone = wordCards(state, [un]).find((card) => card.mot.cle === 'zh.m.谢谢' && card.sens === 1)!;
    const both = wordCards(state, [reunir([un, deux])]);
    expect(both.find((card) => card.mot.cle === 'zh.m.谢谢' && card.sens === 1)).toEqual(alone);
    expect(new Set(both.map((card) => card.mot.jour))).toEqual(new Set([1, 8]));
    const due = wordQueue(both, state, new Date('2027-01-05T09:00')).cards.map((card) => card.mot.cle);
    expect(due).toContain('zh.m.老师');
    expect(due).toContain('zh.m.你好');
  });

  it('gathers every sound and every pair, each one once', () => {
    const all = reunir([un, deux]);
    for (const week of [un, deux]) for (const key of Object.keys(week.sons.table)) expect(all.sons.table[key], key).toBeDefined();
    for (const mot of all.mots) expect(all.sons.table[mot.son], mot.cle).toBeDefined();
    expect(all.paires.map((one) => one.id)).toEqual(['ma1-ma4', 'bao3-pao3', 'shu1-shu4']);
    expect(reunir([un, un]).mots).toHaveLength(un.mots.length);
    const drawn = new Set(tiragePaires(all.paires, 60, 'x').map((one) => one.paire));
    expect(drawn).toEqual(new Set(['ma1-ma4', 'bao3-pao3', 'shu1-shu4']));
    expect(semainesDites([langue.semaines[1]!])).toBe('de la semaine 2');
    expect(semainesDites(langue.semaines)).toBe('des semaines 1 et 2');
  });

  it('counts once a word, a pair or a scene that the second week quotes, with its own day', () => {
    expect(deux.mots.find((mot) => mot.cle === 'zh.m.谢谢')?.jour).toBe(1);
    expect(deux.dialogues.map((one) => one.cle)).toEqual(['zh.d02']);
    expect(deux.jours[0]!.mots).toEqual(['zh.m.老师', 'zh.m.朋友']);
    for (const all of [reunir([un, deux]), reunir([deux, un])]) {
      expect(all.mots.filter((mot) => mot.cle === 'zh.m.谢谢').map((mot) => mot.jour)).toEqual([1]);
      expect(all.dialogues.filter((one) => one.cle === 'zh.d02').map((one) => one.jour)).toEqual([2]);
      expect(all.mots).toHaveLength(un.mots.length + 2);
    }
    const state = deriveLangue([jour(1, '2026-12-28T10:00'), jour(8, '2026-12-29T10:00')]);
    const cards = wordCards(state, [reunir([un, deux])]).map((card) => `${card.mot.cle} ${card.sens}`);
    expect(new Set(cards).size).toBe(cards.length);
  });

  it('goes from day 7 to day 8 by itself, and ends without a date', () => {
    const days: DayInfo[] = [...sept, ...sept.map((day) => ({ ...day, id: `zh.J${day.n + 7}`, n: day.n + 7, semaine: 'zh.S2' }))];
    const done = sept.map((day) => jour(day.n, `2026-12-${20 + day.n}T10:00`));
    expect(dayOf(deriveLangue(done), days, new Date('2026-12-28T09:00'))).toMatchObject({ kind: 'nouveau', day: { n: 8 } });
    expect(daysOf(langue).map((day) => day.n)).toEqual([1, 2, 8]);
  });
});

/** The site of the courses with the two weeks. */
class DeuxSemaines extends Site {
  langues = new Map<string, Buffer>([...Object.keys(files.langues!), ...Object.keys(files.sons!)].map((path) => [path, bytesOf(path)]));
  gone = new Set<string>();
  got: string[] = [];

  override list(): FichiersLangues {
    const all = [...this.langues].map(([path, bytes]): [string, [string, number, number]] => [path, [print(bytes), bytes.length, bytes.length]]);
    return { ...super.list(), langues: Object.fromEntries(all.filter(([path]) => path.endsWith('.json'))), sons: Object.fromEntries(all.filter(([path]) => path.endsWith('.bin'))) };
  }

  override answer(path: string, signal: AbortSignal | null | undefined): Promise<Response> {
    if (!/^(langues|sons)\//.test(path)) return super.answer(path, signal);
    this.got.push(path);
    const bytes = this.langues.get(path);
    return Promise.resolve(bytes === undefined || this.gone.has(path) ? new Response('', { status: 404 }) : new Response(new Uint8Array(bytes)));
  }
}

async function open(site: DeuxSemaines, browser: Browser) {
  const app = await openApp(site, browser, site.list(), {});
  return { ...app, ...await import('../../src/offline/langues'), ...await import('../../src/offline/LanguesCard') };
}
const names = (browser: Browser): string[] => [...browser.shelves.get('qa-langues')!.entries.keys()].map((url) => url.slice(`${BASE}content/`.length).split('?')[0]!).sort();

describe('deux semaines sur l\'appareil', () => {
  afterEach(async () => {
    await new Promise((resolve) => { setTimeout(resolve, 30); });
    vi.unstubAllGlobals();
  });

  it('is said to be here only with both weeks and their sounds', async () => {
    const [site, browser] = [new DeuxSemaines('MATH-101.C1'), new Browser()];
    const app = await open(site, browser);
    await app.keepAll(false);
    expect(names(browser)).toEqual([...site.langues.keys()].sort());
    expect(app.languesState()).toMatchObject({ total: 5, here: 5 });
    expect(app.languesWords(app.languesState(), 'Chinois').done).toBe(true);
  });

  it('keeps the other weeks when one is missing or damaged', async () => {
    for (const path of [deux.sons.chemin, langue.semaines[0]!.chemin]) {
      const [site, browser] = [new DeuxSemaines('MATH-101.C1'), new Browser()];
      site.gone.add(path);
      const app = await open(site, browser);
      await app.keepAll(true);
      expect(names(browser), path).toEqual([...site.langues.keys()].filter((one) => one !== path).sort());
      expect(app.languesState()).toMatchObject({ trouble: 'absent', total: 5, here: 4 });
      expect(app.languesWords(app.languesState(), 'Chinois').done).toBe(false);
    }
  });

  it('downloads a week published later without touching the former one', async () => {
    const [site, browser] = [new DeuxSemaines('MATH-101.C1'), new Browser()];
    const later = [...site.langues].filter(([path]) => path.includes('S2'));
    for (const [path] of later) site.langues.delete(path);
    await (await open(site, browser)).keepAll(false);
    for (const [path, bytes] of later) site.langues.set(path, bytes);
    site.got = [];
    const app = await open(site, browser);
    await app.keepAll(false);
    expect(site.got.sort()).toEqual(later.map(([path]) => path).sort());
    expect(app.languesState()).toMatchObject({ total: 5, here: 5 });
  });
});

describe('les sons de plusieurs semaines', () => {
  afterEach(() => { vi.unstubAllGlobals(); });

  it('plays a word of the first week in a lesson of the second, without stopping what plays', async () => {
    const played: number[] = [];
    const sizes: number[] = [];
    vi.stubGlobal('URL', Object.assign(class extends URL {}, { createObjectURL: (blob: Blob) => { sizes.push(blob.size); return `blob:${sizes.length}`; }, revokeObjectURL: () => undefined }));
    vi.stubGlobal('Audio', class {
      onended: (() => void) | null = null;
      onerror: (() => void) | null = null;
      src = '';
      play() { played.push(sizes.length); setTimeout(() => this.onended?.(), 1); return Promise.resolve(); }
      pause() {}
    });
    vi.resetModules();
    const sons = await import('../../src/audio/sons');
    const blob = (week: Semaine) => new Blob([new Uint8Array(bytesOf(week.sons.chemin))]);
    const [a, b] = [blob(un), blob(deux)];
    sons.brancher(deux, b);
    expect(await sons.jouer('x', [{ son: 'zh.m.再见' }])).toBe(false);
    sons.brancherTout([{ week: deux, bytes: b }, { week: un, bytes: a }]);
    expect(await sons.jouer('x', [{ son: 'zh.m.再见' }, { son: 'zh.m.老师' }])).toBe(true);
    expect(sizes).toEqual([un.sons.table['zh.m.再见']!.octets, deux.sons.table['zh.m.老师']!.octets]);
    expect([sons.branche(un), sons.branche(deux), sons.duree('zh.m.再见')]).toEqual([true, true, un.sons.table['zh.m.再见']!.duree_ms]);
  });
});
