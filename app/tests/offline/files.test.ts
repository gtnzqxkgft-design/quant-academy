// The spreadsheet files (src/content/files.ts, src/offline/): kept with the courses without being opened, given back byte
// for byte, never asked twice, never replaced by a page of the network.

import { createHash } from 'node:crypto';
import { createElement } from 'react';
import { renderToString } from 'react-dom/server';
import { afterEach, describe, expect, it, vi } from 'vitest';
import type { CardFile, ChapterContent } from '../../src/content/types';
import { BASE, Browser, chapter, openApp, print, Site, type Failure } from './site';

const [A, B] = ['PRO-104.C1', 'PRO-104.C2'] as const;
// As a French Excel wants it (mark at the beginning, CRLF), and the first bytes of a real workbook, which are not a text.
const CSV = Buffer.from('\ufeffdate;client;montant\r\n2025-03-04;Dupré;1250,50\r\n');
const XLSX = Buffer.from([0x50, 0x4b, 3, 4, 20, 0, 6, 0, 8, 0, 0, 0, 0x21, 0, 0xff, 0xfe, 0xef, 0xbb, 0xbf, 0x0d, 0x0a, 0x80, 0x00, 0xc3]);

function sheet(id: string, nom: string, bytes: Buffer): CardFile {
  const [stem, type] = nom.split('.') as [string, CardFile['type']];
  const hash = createHash('sha256').update(bytes).digest('hex').slice(0, 8);
  return { nom, type, octets: bytes.length, chemin: `classeurs/${id}/${stem}.${hash}.${type}` };
}
const [data, model] = [sheet(A, 'releve.csv', CSV), sheet(A, 'carnet.xlsx', XLSX)];

function published(...ids: string[]): Site {
  const site = new Site(...ids);
  site.sheets = { [data.chemin]: CSV, [model.chemin]: XLSX };
  return site;
}
const keys = (site: Site): string[] => Object.entries({ ...site.files, ...site.sheets }).map(([path, bytes]) => `${path}?e=${print(bytes)}`).sort();
const askedFor = (site: Site, file: CardFile): number => site.asked.filter((path) => path === file.chemin).length;

async function open(...given: Parameters<typeof openApp>) {
  const app = await openApp(...given);
  return { ...app, ...await import('../../src/content/files') };
}
const bytesOf = async (blob: Blob): Promise<Buffer> => Buffer.from(await blob.arrayBuffer());

afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

describe('fichiers de tableur sur l\'appareil', () => {
  it('come with the courses, are counted with them, and open without the network, byte for byte', async () => {
    const [site, browser] = [published(A, B), new Browser()];
    const app = await open(site, browser, site.list());
    await app.bringAll();
    expect(browser.kept()).toEqual(keys(site));
    expect([...browser.shelves.keys()]).toEqual(['qa-cours']);                 // one place for everything
    expect(app.coursesState()).toMatchObject({ total: 2, here: 2, older: 0, left: 0, trouble: null });
    expect(app.coursesState().size).toBe(browser.usage() - browser.shelves.get('qa-cours')!.entries.get(`${BASE}content/fichiers.json`)!.bytes.byteLength);

    const away = await open(site, browser, site.list());
    Object.assign(site, { failure: 'cut', asked: [] });
    const [csv, xlsx] = [await away.openFile(data), await away.openFile(model)];
    expect([await bytesOf(csv), await bytesOf(xlsx)]).toEqual([CSV, XLSX]);
    expect([csv.type, xlsx.type]).toEqual(['text/csv;charset=utf-8', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet']);
    expect(site.asked).toEqual([]);
  });

  it('are missing courses when they are not there, and the only thing asked for', async () => {
    const [site, browser] = [published(A, B), new Browser()];
    site.rule = (path) => (path === model.chemin ? '404' : undefined);
    const app = await open(site, browser, site.list());
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ total: 2, here: 1, older: 0, trouble: 'partie' });
    expect(app.coursesState().left).toBe(site.list().classeurs![model.chemin]![2]);
    Object.assign(site, { rule: null, asked: [] });
    await app.bringAll();
    expect(site.asked.filter((path) => !path.startsWith('fichiers.json'))).toEqual([model.chemin]);
    expect(app.coursesState()).toMatchObject({ here: 2, left: 0, trouble: null });
  });

  it('go on where a cut stopped them', async () => {
    const [site, browser] = [published(A), new Browser()];
    const app = await open(site, browser, site.list());
    Object.assign(site, { failure: 'cut', failsAfter: 6 });
    await app.bringAll();
    expect(browser.kept()).toHaveLength(6);
    expect(app.coursesState()).toMatchObject({ total: 1, here: 0, older: 0 });
    Object.assign(site, { failure: 'ok', asked: [] });
    await app.bringAll();
    expect(site.asked.filter((path) => !path.startsWith('fichiers.json'))).toHaveLength(1);
    expect(browser.kept()).toEqual(keys(site));
  });

  it('are asked once, whoever wants them and when', async () => {
    for (const opens of ['before', 'card first', 'courses first', 'after'] as const) {
      const [site, browser] = [published(A, B), new Browser()];
      const app = await open(site, browser, site.list());
      if (opens === 'before') await app.openFile(model);
      // The first one that asks waits for its answer until the other one wants the file too.
      let answer: () => void = () => undefined;
      const answered = new Promise<void>((resolve) => { answer = resolve; });
      if (opens === 'card first' || opens === 'courses first') site.slow = (path) => (path === model.chemin ? answered : undefined);
      const asked = () => vi.waitFor(() => expect(askedFor(site, model)).toBe(1), { interval: 1 });
      const early = opens === 'card first' ? app.openFile(model) : null;
      if (early) await asked();
      const all = app.bringAll();
      if (opens === 'courses first') await asked();
      const late = opens === 'courses first' ? app.openFile(model) : null;
      const others = keys(site).length - 1;
      if (early ?? late) {
        await vi.waitFor(() => expect(browser.kept().length).toBe(others), { interval: 1 });           // everything else came meanwhile
        await new Promise((resolve) => { setTimeout(resolve, 20); });
        answer();
        expect(await bytesOf(await (early ?? late)!)).toEqual(XLSX);
      }
      await all;
      if (opens === 'after') await Promise.all([app.openFile(model), app.openFile(model), app.keepChapters([A])]);
      expect([opens, askedFor(site, model), askedFor(site, data)]).toEqual([opens, 1, 1]);
      expect(browser.kept()).toEqual(keys(site));
      expect(app.coursesState()).toMatchObject({ here: 2, left: 0 });
    }
  });

  it('come with the lesson on screen, without waiting for the other courses', async () => {
    const [site, browser] = [published(A, B), new Browser()];
    const app = await open(site, browser, site.list());
    let go: () => void = () => undefined;
    const network = new Promise<void>((resolve) => { go = resolve; });
    site.slow = (path) => (path in site.files ? network : undefined);                                  // every course is on its way
    const { [data.chemin]: _csv, ...others } = site.sheets;
    site.sheets = others;                                                                              // the list of the site does not name it yet
    const all = app.bringAll();
    await vi.waitFor(() => expect(site.asked.filter((path) => path in site.files).length).toBeGreaterThan(1), { interval: 1 });
    site.sheets = { ...others, [data.chemin]: CSV };
    const waits = app.keepChapters([A]);
    const lesson = { id: A, sections: [{ id: 'S1', titre: '', cards: [{ id: `${A}.S1.c01`, fichier: data, corrige: model }] }] } as unknown as ChapterContent;
    app.openFiles(lesson);
    await vi.waitFor(() => expect(browser.kept().filter((key) => key.startsWith('classeurs/'))).toHaveLength(2), { interval: 1 });
    expect(browser.kept()).toHaveLength(2);
    site.failure = 'cut';
    expect([await bytesOf(await app.openFile(data)), await bytesOf(await app.openFile(model))]).toEqual([CSV, XLSX]);
    app.setOnline(false);
    go();
    await Promise.all([all, waits]);
  });

  it('have no address to follow until they are read', async () => {
    await open(published(A), new Browser(), null);
    const { FileOffer } = await import('../../src/ui/FileOffer');
    const html = renderToString(createElement(FileOffer, { file: data }));
    expect(html).toContain('Télécharger');
    expect(html).not.toMatch(/href=|content\/|classeurs\//);              // from the network, the link would save whatever answers
  });

  it('come with the lesson when the rest waits, and open without a service worker', async () => {
    const [site, browser] = [published(A, B), new Browser()];
    const app = await open(site, browser, null, { saveData: true });
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ wait: 'economie', here: 0, app: false });
    await app.keepChapters([A]);
    expect(browser.kept().filter((key) => key.startsWith('classeurs/'))).toHaveLength(2);
    site.failure = 'cut';
    expect(await bytesOf(await app.openFile(data))).toEqual(CSV);

    vi.stubGlobal('caches', undefined);                                       // and without any storage: from the network, once per page
    Object.assign(site, { failure: 'ok', asked: [] });
    const bare = await open(site, browser, null);
    vi.stubGlobal('caches', undefined);
    expect([await bytesOf(await bare.openFile(data)), await bytesOf(await bare.openFile(data))]).toEqual([CSV, CSV]);
    expect(askedFor(site, data)).toBe(1);
  });

  for (const [failure, message] of [['page', 'page de connexion ou de blocage'], ['redirect', 'page de connexion ou de blocage'], ['half', 'page de connexion ou de blocage'],
    ['down', 'le site ne répond pas'], ['cut', 'Reconnecte-toi'], ['hang', 'Reconnecte-toi']] as [Failure, string][]) {
    it(`are never something else (${failure})`, async () => {
      const [site, browser] = [published(A), new Browser()];
      const list = site.list();
      vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] });
      const app = await open(site, browser, list);
      site.failure = failure;
      for (const file of [data, model]) {
        const opening = app.openFile(file);
        opening.catch(() => undefined);
        for (let k = 0; k < 25; k += 1) await vi.advanceTimersByTimeAsync(1000);      // a network that says nothing is given up
        await expect(opening).rejects.toThrow(message);
      }
      vi.useRealTimers();
      if (failure === 'hang') return;                                        // the download of every course gives it up too (courses.test.ts)
      site.failure = 'ok';
      site.rule = (path) => (path.startsWith('classeurs/') ? failure : undefined);
      await app.bringAll();
      expect(browser.kept().filter((key) => key.startsWith('classeurs/'))).toEqual([]);
      expect(app.coursesState()).toMatchObject({ here: 0, trouble: 'partie' });
      site.rule = null;
      expect(await bytesOf(await app.openFile(data))).toEqual(CSV);
    });
  }

  it('leave with the lesson that used them, never before', async () => {
    const [site, browser] = [published(A), new Browser()];
    await (await open(site, browser, site.list())).bringAll();
    const fixed = Buffer.from(CSV.toString().replace('1250,50', '1250,55'));
    const newer = sheet(A, 'releve.csv', fixed);
    Object.assign(site.files, chapter(A, 'b'));
    site.sheets = { [newer.chemin]: fixed, [model.chemin]: XLSX };
    const [before, own] = [browser.kept(), site.list()];

    // The app was updated, nothing comes any more: the former lesson opens, with its former file.
    const cut = await open(site, browser, own);
    site.failure = 'cut';
    await cut.bringAll();
    expect(browser.kept()).toEqual(before);
    expect(cut.coursesState()).toMatchObject({ total: 1, here: 0, older: 1 });
    expect(await bytesOf(await cut.openFile(data))).toEqual(CSV);

    site.failure = 'ok';
    await cut.bringAll();
    expect(browser.kept()).toEqual(keys(site));
    expect(await bytesOf(await cut.openFile(newer))).toEqual(fixed);
  });

  it('come before the lesson that names them, and a lesson here without its file is not said to be here', async () => {
    const fixed = Buffer.from(CSV.toString().replace('1250,50', '1250,55'));
    const newer = sheet(A, 'releve.csv', fixed);
    /** The site corrects the file, and one of the two does not come: the app in place downloads the rest, then the next one opens. */
    const without = async (missing: string) => {
      const [site, browser] = [published(A), new Browser()];
      const app = await open(site, browser, site.list());
      await app.bringAll();
      Object.assign(site.files, chapter(A, 'b'));
      site.sheets = { [newer.chemin]: fixed, [model.chemin]: XLSX };
      Object.assign(site, { asked: [], rule: (path: string) => (path === missing ? '404' : undefined) });
      await app.bringAll();
      const next = await open(site, browser, site.list());
      await next.lookAgain();
      return { asked: site.asked, next };
    };
    const { next: bare } = await without(newer.chemin);
    expect(bare.coursesState()).toMatchObject({ total: 1, here: 0, older: 0 });          // the lesson names a file that is not here
    const { asked, next: former } = await without(`chapters/${A}.json`);
    expect(former.coursesState()).toMatchObject({ total: 1, here: 0, older: 1 });        // the former lesson, with its former file
    expect(await bytesOf(await former.openFile(data))).toEqual(CSV);
    expect(asked.indexOf(newer.chemin)).toBeLessThan(asked.indexOf(`chapters/${A}.json`));
  });

  it('are asked again when the copy is spoilt', async () => {
    const [site, browser] = [published(A), new Browser()];
    await (await open(site, browser, site.list())).bringAll();
    browser.shelves.get('qa-cours')!.entries.get(`${BASE}content/${data.chemin}?e=${print(CSV)}`)!.bytes = new ArrayBuffer(3);
    const app = await open(site, browser, site.list());
    site.failure = 'cut';
    await expect(app.openFile(data)).rejects.toThrow('Reconnecte-toi');
    site.failure = 'ok';
    expect(await bytesOf(await app.openFile(data))).toEqual(CSV);
    expect(browser.kept()).toEqual(keys(site));
  });
});

describe('liste des fichiers', () => {
  it('has the spreadsheet files apart, and is still read without them', async () => {
    const site = published(A);
    const app = await open(site, new Browser(), site.list());
    const { version, fichiers, classeurs } = site.list();
    expect(Object.keys(classeurs!)).toHaveLength(2);
    expect(app.readList({ version, fichiers, classeurs })).toEqual({ version, fichiers, classeurs });
    expect(app.readList({ version, fichiers })).toEqual({ version, fichiers });
    const file = classeurs![data.chemin]!;
    for (const wrong of [{ '../index.html': file }, { 'classeurs/PRO-104.C1/releve.csv': file }, { [data.chemin]: ['court', 1, 1] }, 'x']) {
      expect(app.readList({ version, fichiers, classeurs: wrong })).toBeNull();
    }
    expect(app.readList({ version, fichiers: { ...fichiers, ...classeurs } })).toBeNull();      // as the app before this one would: never published so
  });

  it('knows a spreadsheet file from a page', async () => {
    const { looksRight } = await open(published(A), new Browser(), null);
    const buffer = (text: string | Buffer): ArrayBuffer => new Uint8Array(Buffer.from(text)).buffer;
    expect([looksRight(data.chemin, buffer(CSV)), looksRight(model.chemin, buffer(XLSX))]).toEqual([true, true]);
    for (const page of ['<!doctype html><title>Accès bloqué</title>', '\ufeff<!doctype html>', '', 'PK', '{"id":"PRO-104.C1"}']) {
      expect([page, looksRight(data.chemin, buffer(page)), looksRight(model.chemin, buffer(page))]).toEqual([page, false, false]);
    }
  });
});
