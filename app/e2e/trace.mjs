// A wrong answer drawn on the figure (engine/manip/attempt.ts), in a real browser: a wrong number, its place on the curve and the
// sentence under it, then the right number, and nothing is left. node e2e/trace.mjs [--url http://localhost:4700/] [--out DIR]
import { mkdirSync } from 'node:fs';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }

const option = (name, otherwise) => { const k = process.argv.indexOf(`--${name}`); return k > 0 ? process.argv[k + 1] : otherwise; };
const URL = option('url', 'http://localhost:4700/');
const OUT = option('out', '');
if (OUT) mkdirSync(OUT, { recursive: true });
let failures = 0;
const check = (ok, what) => { console.log(ok ? '  ok ' : 'ÉCHEC', what); if (!ok) failures++; };
const plain = (text) => text.replace(/[\u00a0\u202f]/g, ' ');

const browser = await playwright.chromium.launch();
await Promise.all([['phone', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }], ['desktop', { viewport: { width: 1440, height: 900 } }]].map(async ([device, options]) => {
  const page = await (await browser.newContext(options)).newPage();
  page.on('pageerror', (error) => check(false, `${device} : ${error.message}`));
  await page.goto(URL);
  await page.locator('.qa-goal').first().click({ timeout: 30_000 });
  await page.waitForSelector('.qa-hero');
  await page.goto(`${URL}#/lecon/MATH-304.C6`);
  await page.locator('article[data-card]').first().waitFor();
  await page.waitForTimeout(800);
  await page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((done) => { open.onsuccess = done; });
    const change = open.result.transaction('kv', 'readwrite');
    const store = change.objectStore('kv');
    const read = store.get('pos:MATH-304.C6');
    read.onsuccess = () => store.put({ key: 'pos:MATH-304.C6', value: { ...(read.result?.value ?? {}), key: 'MATH-304.C6.S4.c04' } });
    await new Promise((done) => { change.oncomplete = done; });
    open.result.close();
  });
  await page.goto('about:blank');
  await page.goto(`${URL}#/lecon/MATH-304.C6`);
  await page.locator('article[data-card="MATH-304.C6.S4.c04"] .qm-svg').first().waitFor({ timeout: 20_000 });
  const answer = async (value) => {
    await page.locator('.qa-stage input.qa-input').first().fill(value);
    const sure = page.locator('.qa-confiance button').first();
    if (await sure.count()) await sure.click(); else await page.locator('.qa-actionbar .qa-btn-primary').last().click();
    await page.waitForTimeout(700);
  };
  check(await page.locator('.qm-essai').count() === 0, `${device} : rien sur la courbe avant de répondre`);
  await answer('4');
  check(await page.locator('.qm-essai circle').count() === 1, `${device} : la réponse fausse est sur la courbe`);
  check(plain(await page.locator('.qm-essai-dit').innerText()) === 'Avec ta réponse, 4, la courbe est à 5 °C. Tu cherches 4 °C.', `${device} : la phrase dit ce que vaut la courbe`);
  if (OUT) await page.screenshot({ path: `${OUT}/trace-${device}.png` });
  check(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${device} : rien ne dépasse`);
  await page.getByRole('button', { name: 'Réessayer' }).last().click();
  await answer('5');
  check(await page.locator('.qm-essai, .qm-essai-dit').count() === 0, `${device} : la bonne réponse efface le tracé`);
}));
await browser.close();
console.log(failures === 0 ? 'Aucun échec.' : `${failures} échec(s).`);
process.exit(failures === 0 ? 0 : 1);
