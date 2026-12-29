// Python on this device (src/python/paquet.ts, with src/offline/): twelve slices of the site, brought after the courses by the same
// rules, whole or not at all, repaired when one is spoilt, and left out by the switch of « Moi ».

import { afterEach, describe, expect, it, vi } from 'vitest';
import type { ContentFiles } from '../../src/content/types';
import { Browser, openApp, Site } from './site';

const [A, B] = ['MATH-101.C1', 'INFO-101.C1'] as const;
afterEach(() => { vi.unstubAllGlobals(); });

const slices = (browser: Browser): string[] => browser.kept().filter((path) => path.startsWith('moteur/')).map((path) => path.split('?')[0]!);
const asked = (site: Site): string[] => site.asked.filter((path) => path in site.slices);
const device = (): [Site, Browser] => [new Site(A, B).python(), new Browser()];

describe('Python sur l\'appareil', () => {
  it('comes after every course, and is whole before it is offered', async () => {
    const [site, browser] = device();
    const app = await openApp(site, browser, site.list());
    expect(await app.pythonHere()).toBe(false);
    await app.bringAll();
    const order = site.asked.filter((path) => path in site.files || path in site.slices);
    expect(order.slice(-4).every((path) => path in site.slices)).toBe(true);
    expect(slices(browser)).toEqual(Object.keys(site.slices).sort());
    expect(app.coursesState()).toMatchObject({ here: 2, total: 2, trouble: null });
    expect(app.coursesState().python).toMatchObject({ on: true, ready: true });
    expect(app.coursesState().python.here).toBe(app.coursesState().python.total);
    expect(await app.pythonHere()).toBe(true);
    const boot = (await app.bootFiles())!;
    expect(Object.keys(boot.morceaux)).toEqual(['python_stdlib.zip', 'pyodide.asm.wasm']);
    expect(boot.morceaux['pyodide.asm.wasm']!.map((key) => /\.(\d\d)\.bin/.exec(key)![1])).toEqual(['00', '01', '02']);

    site.asked = [];
    await (await openApp(site, browser, site.list())).bringAll();
    expect(asked(site)).toEqual([]);                                     // never downloaded twice
  });

  it('comes first when a program waits for it', async () => {
    const [site, browser] = device();
    const app = await openApp(site, browser, site.list());
    await app.bringPython();
    expect(site.asked.filter((path) => path in site.files || path in site.slices).slice(0, 4).every((path) => path in site.slices)).toBe(true);
    expect(await app.pythonHere()).toBe(true);
  });

  it('a cut costs one slice, and nothing is offered in the meantime', async () => {
    const [site, browser] = device();
    const app = await openApp(site, browser, site.list());
    Object.assign(site, { failure: 'cut', failsAfter: 12 });               // ten files of courses, then two slices
    await app.bringAll();
    expect(slices(browser)).toHaveLength(2);
    expect(app.coursesState()).toMatchObject({ here: 2, total: 2 });
    expect(app.coursesState().python).toMatchObject({ on: true, ready: false });
    expect(await app.pythonHere()).toBe(false);
    expect(await app.bootFiles()).toBeNull();
    Object.assign(site, { failure: 'ok', failsAfter: Infinity, asked: [] });
    await app.bringAll();
    expect(asked(site)).toHaveLength(2);
    expect(await app.pythonHere()).toBe(true);
  });

  it('a page in the place of a slice is not kept', async () => {
    const [site, browser] = device();
    const app = await openApp(site, browser, site.list());
    site.rule = (path) => (path.endsWith('pyodide.asm.wasm.01.bin') ? 'page' : undefined);
    await app.bringAll();
    expect(slices(browser)).toHaveLength(3);
    expect(await app.pythonHere()).toBe(false);
    expect(app.coursesState()).toMatchObject({ here: 2, total: 2 });
  });

  it('a slice spoilt on the device is found, asked again alone, and the others stay', async () => {
    const [site, browser] = device();
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    expect(await app.mend()).toBe(false);                                  // every slice is right: nothing is thrown away
    const [key] = [...browser.shelves.get('qa-cours')!.entries.keys()].filter((url) => url.includes('pyodide.asm.wasm.02'));
    browser.shelves.get('qa-cours')!.entries.get(key!)!.bytes = new TextEncoder().encode('autre chose').buffer as ArrayBuffer;
    site.asked = [];
    expect(await app.mend()).toBe(true);
    expect(asked(site)).toEqual(['moteur/11aa/pyodide.asm.wasm.02.bin']);
  });

  it('the switch takes it away at once, nothing counts it any more, and it comes back', async () => {
    const [site, browser] = device();
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    await app.switchPython(false);
    expect(slices(browser)).toEqual([]);
    expect(app.pythonOn()).toBe(false);
    expect(await app.pythonHere()).toBe(false);
    site.asked = [];
    const again = await openApp(site, browser, site.list());
    await again.bringAll();
    expect(asked(site)).toEqual([]);
    expect(again.coursesState()).toMatchObject({ here: 2, left: 0, trouble: null });
    expect(again.coursesState().python).toMatchObject({ on: false, ready: false });
    await again.switchPython(true);
    expect(await again.pythonHere()).toBe(true);
  });

  it('a new Python replaces the former one once it is whole, and the app goes on with its own until then', async () => {
    const [site, browser] = device();
    const own = site.list();
    await (await openApp(site, browser, own)).bringAll();
    site.python('22bb');
    Object.assign(site, { failure: 'cut', failsAfter: 2, asked: [] });
    const app = await openApp(site, browser, own);
    await app.bringAll();
    expect(slices(browser).filter((path) => path.includes('/11aa/'))).toHaveLength(4);
    expect(await app.pythonHere()).toBe(true);                              // the Python of this version of the app
    Object.assign(site, { failure: 'ok', failsAfter: Infinity });
    const next = await openApp(site, browser, site.list());
    await next.bringAll();
    expect(slices(browser)).toEqual(Object.keys(site.slices).sort());
    expect(await next.pythonHere()).toBe(true);
  });

  it('NumPy and pandas come after Python, which does not wait for them', async () => {
    const [site, browser] = device();
    site.tools();
    const app = await openApp(site, browser, site.list());
    await app.bringPython();
    expect(app.coursesState().python).toMatchObject({ ready: true });
    await app.bringAll();
    expect(asked(site).slice(-2).every((path) => path.includes('-outils/'))).toBe(true);
    expect(slices(browser)).toEqual(Object.keys(site.slices).sort());
    const { python } = app.coursesState();
    expect(python).toMatchObject({ ready: true, tools: true });
    expect(python.here).toBe(python.total);
    expect(Object.keys((await app.bootFiles())!.morceaux).sort()).toEqual(['numpy.zip', 'pandas.zip', 'pyodide.asm.wasm', 'python_stdlib.zip']);
  });

  it('a program with NumPy waits for them, and a cut leaves Python itself', async () => {
    const [site, browser] = device();
    site.tools();
    site.rule = (path) => (path.includes('-outils/') ? 'cut' : undefined);
    const app = await openApp(site, browser, site.list());
    await app.bringPython(true, true);
    expect(app.coursesState().python).toMatchObject({ ready: true, tools: false });
    expect(await app.pythonHere()).toBe(true);
    site.rule = null;
    await app.bringPython(true, true);
    expect(app.coursesState().python).toMatchObject({ ready: true, tools: true });
    expect(slices(browser)).toHaveLength(6);
  });

  it('a site without Python counts nothing, and an app that does not know it passes over it', async () => {
    const [site, browser] = [new Site(A, B), new Browser()];
    const app = await openApp(site, browser, site.list());
    await app.bringAll();
    expect(app.coursesState()).toMatchObject({ here: 2, left: 0 });
    expect(app.coursesState().python).toEqual({ on: true, total: 0, here: 0, ready: false, tools: false });
    // The keys an app already installed reads are the same with and without Python.
    const bare = (list: ContentFiles) => [list.fichiers, list.classeurs];
    expect(bare(new Site(A, B).python().list())).toEqual(bare(site.list()));
  });
});
