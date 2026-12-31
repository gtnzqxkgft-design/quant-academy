// How a device moves on to a new version of the app (src/ui/pwa.ts, public/sw-ouverture.js), in a real browser.
//   node e2e/maj.mjs --neuf <build> [--ancien <build>] [--port 4490]
// `ancien`: a build made before this mechanism, left open on a device; without it, those checks are skipped.
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = (() => { try { return require('playwright'); } catch { return require('/opt/node-tools/node_modules/playwright'); } })();
const arg = (name, value) => { const i = process.argv.indexOf(`--${name}`); return i < 0 ? value : process.argv[i + 1]; };
const APP = path.resolve(import.meta.dirname, '..');
const NEW = path.resolve(arg('neuf', path.join(APP, 'dist')));
const OLD = arg('ancien', null) && path.resolve(arg('ancien'));
const PORT = Number(arg('port', 4490));
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json', '.png': 'image/png' };
const site = { root: NEW, suffix: '' };
const server = http.createServer((req, res) => {
  const rel = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = path.join(site.root, rel === '/' ? 'index.html' : rel);
  if (!file.startsWith(site.root) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404).end(); return; }
  let data = fs.readFileSync(file);
  if (rel === '/sw.js') data = Buffer.concat([data, Buffer.from(site.suffix)]);
  res.writeHead(200, { 'content-type': TYPES[path.extname(file)] ?? 'application/octet-stream', 'cache-control': 'no-cache' }).end(data);
});
await new Promise((resolve) => server.listen(PORT, resolve));
const URL0 = `http://localhost:${PORT}/#`;

const script = (root) => /src="\.\/(assets\/index-[^"]+\.js)"/.exec(fs.readFileSync(path.join(root, 'index.html'), 'utf8'))[1];
let failures = 0;
const check = (ok, what) => { console.log(`${ok ? 'ok ' : 'NON'} ${what}`); if (!ok) failures += 1; };
const until = async (test, ms = 20_000) => { const end = Date.now() + ms; while (Date.now() < end) { if (await test().catch(() => false)) return true; await new Promise((r) => setTimeout(r, 150)); } return false; };
const rest = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const browser = await chromium.launch();
/** A device that has the version now served, installed and in control, and left on this route. */
async function device(route) {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const page = await context.newPage();
  await page.goto(URL0 + '/');
  await until(() => page.evaluate(() => navigator.serviceWorker.controller !== null), 40_000);
  await page.goto('about:blank');
  await page.goto(URL0 + route);
  await page.locator('main h1, main h2, .qa-lecon, main').first().waitFor();
  return { context, page };
}
const running = (page) => page.evaluate(() => document.querySelector('script[type="module"][src]').getAttribute('src').slice(2));
const mark = (page) => page.evaluate(() => { window.__same = true; });
const same = (page) => page.evaluate(() => window.__same === true);
const reopen = async (page, route) => { await page.goto('about:blank'); await page.goto(URL0 + route); };
const newer = () => { site.suffix = `\n// version ${Date.now()}\n`; };
const settled = (page) => page.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return r.waiting === null && r.installing === null && r.active?.state === 'activated'; });
const waits = (page) => page.evaluate(async () => (await navigator.serviceWorker.getRegistration()).waiting !== null);
const LESSON = '/lecon/MATH-101.C1';

if (OLD) await Promise.all([
  (async () => {
    site.root = OLD;
    const one = await device('/cours'), two = await device(LESSON);
    check(await running(one.page) === script(OLD), 'ancienne version installée');
    site.root = NEW;
    await reopen(one.page, '/cours');
    check(await until(async () => await settled(one.page) && await one.page.evaluate(async (s) => (await caches.keys()).length > 0 && (await caches.match(s, { ignoreSearch: true })) !== undefined, script(NEW))), 'ancienne version ouverte sur « Cours » : la nouvelle prend sa place');
    await rest(500);
    await one.page.evaluate(() => { location.hash = '#/carte'; });
    check(await until(async () => await running(one.page) === script(NEW)), 'ancienne version : le nouveau design au premier changement d\'écran');
    await mark(two.page);
    await two.page.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
    check(await until(() => waits(two.page)), 'ancienne version en pleine leçon : la nouvelle attend');
    await rest(3_000);
    check(await waits(two.page) && await same(two.page), 'ancienne version en pleine leçon : rien n\'est coupé');
    await one.context.close(); await two.context.close();
  })(),
]);

site.root = NEW;
{
  const { context, page } = await device('/');
  newer();
  await reopen(page, '/');
  await mark(page);
  check(await until(async () => !(await same(page)), 30_000), 'à l\'ouverture : la nouvelle version s\'affiche sans rien toucher');
  await rest(1_500);
  await mark(page);
  await rest(4_000);
  check(await same(page), 'une seule fois : la page ne se recharge pas en boucle');

  await reopen(page, LESSON);
  await page.locator('main').first().waitFor();
  await mark(page);
  newer();
  await page.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
  check(await until(() => waits(page)), 'en pleine leçon : la nouvelle version attend');
  await rest(3_000);
  check(await same(page), 'en pleine leçon : la page ne bouge pas');
  await page.evaluate(() => { location.hash = '#/cours'; });
  const out = await until(async () => !(await same(page)));
  check(out, 'en sortant de la leçon : la nouvelle version s\'affiche');
  if (!out) console.log(await page.evaluate(async () => { const g = await navigator.serviceWorker.getRegistration(); return JSON.stringify({ waiting: g.waiting?.state, active: g.active?.state, fields: [...document.querySelectorAll('textarea,select,input,[role="dialog"],[role="alertdialog"],[contenteditable]')].map((f) => `${f.tagName} ${f.type ?? ''} ${f.value ?? ''} ${f === document.activeElement}`) }); }));
  check((await page.evaluate(() => location.hash)) === '#/cours', 'et sur l\'écran demandé');

  await page.evaluate(() => { location.hash = '#/moi'; });
  const button = page.getByRole('button', { name: 'Chercher une mise à jour' });
  await button.waitFor();
  await button.click();
  check(await until(() => page.getByText('Tu as la dernière version.').isVisible()), '« Moi » : la dernière version est déjà là');
  if (arg('out')) await page.locator('#qa-version').locator('..').screenshot({ path: arg('out') });
  await mark(page);
  newer();
  await button.click();
  check(await until(async () => !(await same(page))), '« Moi » : une version plus récente s\'installe sur demande');

  await reopen(page, '/cours');
  await rest(1_000);
  await page.locator('input[type="search"], input').first().fill('dérivée');
  await mark(page);
  newer();
  await page.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
  await until(() => waits(page));
  await rest(2_000);
  check(await same(page) && await waits(page), 'un champ rempli : la page ne bouge pas');
  const band = page.locator('.qa-maj');
  check(await until(() => band.getByText('Une nouvelle version est prête.').isVisible()), 'un champ rempli : une ligne dit que la nouvelle version est prête');
  await page.evaluate(() => { location.hash = '#/lecon/MATH-101.C1'; });
  await page.locator('main').first().waitFor();
  await rest(500);
  check(await band.count() === 0, 'en leçon : cette ligne ne se montre pas');
  await reopen(page, '/cours');
  await rest(3_000);
  await page.locator('input[type="search"], input').first().fill('dérivée');
  newer();
  await page.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
  await until(() => band.getByRole('button', { name: 'Mettre à jour' }).isVisible());
  if (arg('bande')) await page.screenshot({ path: arg('bande') });
  await mark(page);
  await band.getByRole('button', { name: 'Mettre à jour' }).click();
  check(await until(async () => !(await same(page))), 'son bouton passe à la nouvelle version tout de suite');
  await context.close();
}
await browser.close();
server.close();
console.log(failures === 0 ? 'aucun échec' : `${failures} échec(s)`);
process.exit(failures === 0 ? 0 : 1);
