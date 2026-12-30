// Browser check of the account (src/account/, docs/quant_academy/V2.md §5): one computer, one phone, one online
// account, and everything that can go wrong between them. It never talks to the real project: it needs the
// throwaway stack (Postgres, Auth, PostgREST, edge function) and its gateway, given by --pile <folder>, which holds
// passerelle.mjs and cles.json (public key and test admin key).
//
//   node app/e2e/compte.mjs --pile <folder> [--only etape,etape] [--out <folder>] [--dist <folder>] [--no-build]
//
// The app is built apart (default app/test-results/compte-dist) against this script's own gateway (port 54431),
// whose faults are switched on and off here, and served on port 4397. Accounts are compte-…@example.com, removed at the start
// and at the end. Whole logs are compared, event by event, never counters alone; the step « connaissances » (« Je connais
// déjà », tests, path) also compares the whole home screen of the two devices. Exits with code 1 on failure.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import { randomBytes } from 'node:crypto';
import { execFileSync, spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import {
  VIEWPORTS, auditText, checkOverflow, clickPrimary, currentCard, fail, failures, fillParts, playCard, readJson, settle, waitForChange,
} from './parcours.mjs';
import { choosePath } from './gestes.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const PILE = arg('pile', process.env.QA_PILE ?? '');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'compte')));
const DIST = path.resolve(arg('dist', path.join(APP, 'test-results', 'compte-dist')));
const ONLY = arg('only', '').split(',').filter(Boolean);
const GATE_PORT = Number(arg('port-passerelle', '54431'));
const WEB_PORT = Number(arg('port', '4397'));
const GATE = `http://localhost:${GATE_PORT}`;
const BASE = `http://localhost:${WEB_PORT}/`;
if (!PILE || !fs.existsSync(path.join(PILE, 'cles.json'))) {
  console.error('Pile d\'essai absente : donne son dossier avec --pile (passerelle.mjs, cles.json).');
  process.exit(2);
}
const KEYS = readJson(path.join(PILE, 'cles.json'));
const CODE = 'ESSAI-ESSAI-ESSAI-ESSAI';
const chapter = (id, kind = '') => readJson(path.join(APP, 'public', 'content', 'chapters', `${id}${kind}.json`));
const mail = (name) => `compte-${name}-${process.pid}@example.com`;
const secret = () => `mots ${randomBytes(9).toString('hex')}`;        // new at each run, never printed

const ok = (text) => console.log(`  ok     ${text}`);
const check = (good, text, seen = '') => (good ? ok(text) : fail(`${text}${seen === '' ? '' : ` : ${seen}`}`));
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// ---- the online side ---------------------------------------------------------------------------------

const admin = (url, init = {}) => fetch(`${GATE}${url}`, {
  ...init, headers: { apikey: KEYS.service_role, authorization: `Bearer ${KEYS.service_role}`, 'content-type': 'application/json' },
});
const users = async () => (await (await admin('/auth/v1/admin/users?per_page=200')).json()).users;
async function clean() {
  for (const user of await users()) if (/^compte-.*@example\.com$/.test(user.email)) await admin(`/auth/v1/admin/users/${user.id}`, { method: 'DELETE' });
}
async function userId(email) { return (await users()).find((user) => user.email === email)?.id ?? null; }
async function cloudLog(email) {
  const id = await userId(email);
  const all = [];
  for (let after = 0; ;) {
    const rows = await (await admin(`/rest/v1/qa_events?user_id=eq.${id}&seq=gt.${after}&order=seq.asc&limit=1000`)).json();
    if (rows.length === 0) return all;
    all.push(...rows);
    after = rows[rows.length - 1].seq;
  }
}
const fault = (mode) => fetch(`${GATE}/__panne`, { method: 'POST', body: JSON.stringify({ mode }) });
const requests = async () => (await fetch(`${GATE}/__journal`)).json();

// ---- comparing ---------------------------------------------------------------------------------------

const sorted = (value) => (Array.isArray(value) ? value.map(sorted) : value !== null && typeof value === 'object'
  ? Object.fromEntries(Object.entries(value).sort(([a], [b]) => (a < b ? -1 : 1)).map(([k, v]) => [k, sorted(v)])) : value);
/** One line per event, without what belongs to the storage (account, arrival number). */
const canonical = (events) => events.map(({ user_id: _u, seq: _s, received_at: _r, ...event }) => JSON.stringify(sorted(event))).sort();
const same = (a, b) => a.length === b.length && a.every((line, k) => line === b[k]);

const deviceLog = (page) => page.evaluate(() => new Promise((resolve, reject) => {
  const open = indexedDB.open('quant-academy-v2');
  open.onerror = () => reject(open.error);
  open.onsuccess = () => {
    const ask = open.result.transaction('events').objectStore('events').getAll();
    ask.onerror = () => reject(ask.error);
    ask.onsuccess = () => { open.result.close(); resolve(ask.result); };
  };
}));

let derive = null;                     // the reducers of the app itself, run here on each device's own log
async function derived(page) {
  const events = await deviceLog(page);
  const plain = (value) => (value instanceof Map ? [...value.entries()].map(([k, v]) => [k, plain(v)]).sort((a, b) => (String(a[0]) < String(b[0]) ? -1 : 1))
    : value instanceof Set ? [...value].map(plain).sort() : value instanceof Date ? value.toISOString()
      : Array.isArray(value) ? value.map(plain) : value !== null && typeof value === 'object' ? Object.fromEntries(Object.entries(value).map(([k, v]) => [k, plain(v)])) : value);
  return JSON.stringify(sorted(plain({ learner: derive.deriveLearner(events), progress: derive.deriveProgress(events) })));
}

/** Back on screen, for the app: what happens when the student returns to it. */
const back = (page) => page.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));

/** Exchanges until every device and the account hold the same events; says so, or shows what is missing where. */
async function together(pages, email, where, { state = true } = {}) {
  let logs = [];
  for (let k = 0; k < 40; k += 1) {
    if (k % 6 === 0) for (const page of pages) await back(page);
    await wait(400);
    logs = [canonical(await cloudLog(email)), ...await Promise.all(pages.map(async (page) => canonical(await deviceLog(page))))];
    if (logs.every((log) => same(log, logs[0]))) break;
  }
  if (!logs.every((log) => same(log, logs[0]))) {
    fail(`${where} : journaux différents, en ligne ${logs[0].length}, appareils ${logs.slice(1).map((l) => l.length).join(' et ')}`);
    return false;
  }
  const ids = new Set(logs[0].map((line) => JSON.parse(line).event_id));
  check(ids.size === logs[0].length, `${where} : les ${logs[0].length} mêmes événements partout, sans doublon`, `${logs[0].length - ids.size} doublons`);
  if (state && pages.length > 1) {
    const [a, ...others] = await Promise.all(pages.map(derived));
    check(others.every((one) => one === a), `${where} : même état calculé sur les appareils (${a.length} signes comparés)`);
  }
  return true;
}

// ---- the devices ---------------------------------------------------------------------------------------

let browser;
const contexts = [];
async function device(kind, { dark = false, small = null } = {}) {
  const context = await browser.newContext({ ...VIEWPORTS[kind], ...(small ? { viewport: small } : {}), locale: 'fr-FR', timezoneId: 'Europe/Paris', colorScheme: dark ? 'dark' : 'light' });
  contexts.push(context);
  return context;
}
/** A page whose console is watched; only the requests of the account may fail, and only as this script makes them. */
async function open(context, hash = '#/', where = '') {
  const page = await context.newPage();
  page.on('console', (m) => {
    if (m.type() !== 'error' && m.type() !== 'warning') return;
    const from = m.location().url;
    if (/Failed to load resource/.test(m.text()) && (from.startsWith(GATE) || /ERR_INTERNET_DISCONNECTED|ERR_NETWORK_CHANGED/.test(m.text()))) return;
    fail(`${where} : console ${m.type()} « ${m.text()} » (${from})`);
  });
  page.on('pageerror', (e) => fail(`${where} : erreur JavaScript « ${e.message} »`));
  await page.goto(BASE + hash);
  return page;
}
let shots = 0;
async function shoot(page, name) {
  shots += 1;
  await settle(page);
  await page.screenshot({ path: path.join(OUT, `${String(shots).padStart(2, '0')}-${name}.png`), fullPage: false });
}

const account = (page) => page.locator('.qa-account');
const state = (page) => account(page).getAttribute('data-account');
const words = async (page) => ((await account(page).locator('.qa-account-state').first().textContent()) ?? '').replace(/\s/g, ' ');
const alertText = async (page) => (await account(page).locator('.qa-account-error, .qa-notice').allTextContents()).join(' ').replace(/\s+/g, ' ');
const press = (page, name) => account(page).getByRole('button', { name, exact: true }).click();

async function toMe(page) {
  await page.goto(`${BASE}#/moi`);
  await account(page).waitFor();
}
async function fill(page, values) {
  const form = account(page).locator('form');
  if (values.email !== undefined) await form.locator('[name="email"]').fill(values.email);
  if (values.password !== undefined) await form.locator('[name="mot_de_passe"]').fill(values.password);
  if (values.code !== undefined) await form.locator('[name="code"]').fill(values.code);
}
const send = (page) => account(page).locator('form button[type="submit"]').click();
async function saved(page, where, ms = 20_000) {
  const good = await page.waitForFunction(() => document.querySelector('[data-account-state="ok"]') !== null, null, { timeout: ms }).then(() => true).catch(() => false);
  if (!good) fail(`${where} : jamais « Tout est enregistré en ligne » (« ${await account(page).textContent().catch(() => '')} »)`);
  return good;
}
async function signIn(page, email, password) {
  await toMe(page);
  await press(page, 'J\'ai déjà un compte');
  await fill(page, { email, password });
  await send(page);
}
async function refused(page, words_, where) {
  await account(page).locator('.qa-account-error, .qa-notice').first().waitFor({ timeout: 12_000 }).catch(() => undefined);
  const said = await alertText(page);
  const loud = await account(page).locator('[aria-live="assertive"]').textContent();
  check(said.includes(words_), `${where} : « ${words_} »`, `« ${said} »`);
  check(((loud ?? '').trim().length > 0), `${where} : dit au lecteur d'écran`);
}

async function firstOpen(page) {
  const goal = page.locator('.qa-choice, button', { hasText: /30 h/ }).first();
  await goal.click();
  await page.waitForSelector('.qa-hero');
}
/** Plays n cards of the open lesson and returns the card on screen. */
async function play(page, n, plans = {}) {
  const id = await page.evaluate(() => location.hash.split('/').pop());
  const content = chapter(id);
  let here = await currentCard(page);
  for (let k = 0; k < n; k += 1) {
    const before = here;
    if (here.slot === 'section_end') {                          // the summary between two sections
      await clickPrimary(page);
      here = await waitForChange(page, before);
      k -= 1;
      continue;
    }
    await playCard(page, content, here, plans, async () => undefined);
    here = await waitForChange(page, before);
  }
  await page.waitForTimeout(150);
  return here;
}
async function lesson(page, id) {
  await page.goto(`${BASE}#/lecon/${id}`);
  await page.waitForSelector('.qa-stage article.qa-card');
}
async function resume(page) {
  await page.goto(`${BASE}#/`);
  await page.waitForSelector('.qa-hero a.qa-btn-primary');
  await settle(page);
  await page.locator('.qa-hero a.qa-btn-primary').click();
  await page.waitForSelector('.qa-stage article.qa-card');
  await settle(page);
  return { chapter: await page.evaluate(() => location.hash.split('/').pop()), ...await currentCard(page) };
}
const session = (page, change) => page.evaluate((c) => {
  const now = JSON.parse(localStorage.getItem('qa-compte-session'));
  localStorage.setItem('qa-compte-session', JSON.stringify({ ...now, ...c }));
}, change);

// ---- steps ------------------------------------------------------------------------------------------------

const world = { email: mail('un'), password: secret() };

/** Progress without an account, account created on the computer, everything found on the phone. */
async function deuxAppareils() {
  await requests();                                            // this script's own ones
  world.pcContext = await device('desktop', { dark: true });
  const pc = world.pc = await open(world.pcContext, '#/', 'ordinateur');
  await pc.waitForSelector('.qa-choice, .qa-page button');
  check(await pc.getByText('Retrouver ma progression').count() === 1, 'première ouverture : un compte existant peut être retrouvé');
  await firstOpen(pc);
  check(await pc.locator('[data-account]').count() === 0, 'accueil sans réponse : rien sur le compte');
  await pc.locator('.qa-hero a.qa-btn-primary').click();
  await pc.waitForSelector('.qa-stage article.qa-card');
  const here = await play(pc, 6, { predire: 'wrong-right' });
  await pc.goto(`${BASE}#/`);
  const hint = pc.locator('[data-account="aucun"]');
  await hint.waitFor();
  await shoot(pc, 'accueil-sans-compte');
  await auditText(pc, 'accueil sans compte');
  await pc.getByRole('link', { name: 'L\'enregistrer en ligne' }).click();
  await account(pc).waitFor();
  check(await state(pc) === 'aucun', 'la ligne de l\'accueil mène à « Mon compte »');
  await shoot(pc, 'compte-aucun-ordinateur');
  check((await requests()).length === 0, 'sans compte : aucune requête en ligne');
  check(!(await pc.locator('.qa-page').textContent()).includes('nulle part ailleurs'), 'carte Sauvegarde : phrase corrigée');

  await press(pc, 'Créer mon compte');
  await fill(pc, { email: 'pas une adresse', password: world.password, code: CODE });
  await send(pc);
  await refused(pc, 'Cette adresse e-mail n\'est pas complète.', 'adresse incomplète');
  await fill(pc, { email: world.email, password: 'court' });
  await send(pc);
  await refused(pc, 'Choisis un mot de passe de 10 caractères au moins.', 'mot de passe court');
  await fill(pc, { password: world.password, code: 'AAAAA-AAAAA-AAAAA-AAAAA' });
  await send(pc);
  await refused(pc, 'Ce code d\'activation n\'est pas le bon.', 'mauvais code');
  await pc.waitForTimeout(50);
  check(await pc.evaluate(() => document.activeElement?.getAttribute('name')) === 'code', 'mauvais code : le champ à corriger est actif');
  await auditText(pc, 'formulaire de création');
  await shoot(pc, 'creation-erreur-ordinateur');
  await fill(pc, { code: CODE.toLowerCase().replaceAll('-', ' ') });
  await send(pc);
  await saved(pc, 'création');
  check(await state(pc) === 'ok', 'compte créé et ouvert sur l\'ordinateur');
  await shoot(pc, 'compte-connecte-ordinateur-sombre');
  await together([pc], world.email, 'après la création');

  world.phoneContext = await device('phone');
  const phone = world.phone = await open(world.phoneContext, '#/', 'téléphone');
  await phone.getByRole('link', { name: 'Retrouver ma progression' }).click();
  await account(phone).waitFor();
  await press(phone, 'J\'ai déjà un compte');
  await fill(phone, { email: world.email, password: 'ce n\'est pas lui' });
  await send(phone);
  await refused(phone, 'Cette adresse et ce mot de passe ne vont pas ensemble.', 'mauvais mot de passe');
  await shoot(phone, 'connexion-erreur-telephone');
  await fill(phone, { password: world.password });
  await send(phone);
  await saved(phone, 'connexion du téléphone');
  await shoot(phone, 'compte-connecte-telephone-clair');
  await checkOverflow(phone, 'compte téléphone');
  await auditText(phone, 'compte connecté');
  await together([pc, phone], world.email, 'premier échange');
  const there = await resume(phone);
  check(there.chapter === 'MATH-101.C1' && there.id === here.id && there.slot === here.slot, `« Continuer » du téléphone mène à la carte de l'ordinateur (${here.id})`, `${there.chapter} ${there.id}`);
  await phone.goto(`${BASE}#/`);
  await phone.waitForSelector('.qa-hero');
  check(await phone.locator('[data-account]').count() === 0, 'accueil avec un compte : plus de ligne sur le compte');

  const taken = await open(await device('phone'), '#/moi', 'autre appareil');
  await account(taken).waitFor();
  await press(taken, 'Créer mon compte');
  await fill(taken, { email: world.email, password: 'une autre phrase', code: CODE });
  await send(taken);
  await refused(taken, 'Un compte existe déjà avec cette adresse.', 'adresse déjà prise');
  await shoot(taken, 'adresse-prise-telephone');
  await taken.context().close();
}

/** Both devices offline, each goes on; then the network comes back. */
async function horsLigne() {
  const { pc, phone, pcContext, phoneContext } = world;
  await lesson(pc, 'MATH-101.C1');
  await lesson(phone, 'MATH-101.C2');
  await wait(1500);
  await Promise.all([pcContext.setOffline(true), phoneContext.setOffline(true)]);
  const start = Date.now();
  await play(pc, 3);
  await play(phone, 3);
  const phoneAt = await currentCard(phone);
  ok(`six cartes faites hors ligne (${Math.round((Date.now() - start) / 1000)} s)`);
  await pc.evaluate(() => { location.hash = '#/moi'; });
  await account(pc).waitFor();
  await pc.waitForFunction(() => /Hors connexion/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 5000 }).catch(() => undefined);
  const said = await words(pc);
  check(/^Hors connexion : (tes \d+ réponses partiront|ta réponse partira|tes derniers changements partiront) au retour du réseau\.$/.test(said), `hors ligne : « ${said} »`, said);
  await shoot(pc, 'hors-connexion-ordinateur');
  await pc.evaluate(() => { location.hash = '#/lecon/MATH-101.C1'; });
  await Promise.all([pcContext.setOffline(false), phoneContext.setOffline(false)]);
  await together([pc, phone], world.email, 'retour du réseau');
  await pc.goto(`${BASE}#/`);
  await pc.waitForSelector('.qa-hero');
  await wait(600);
  const there = await resume(pc);
  check(there.chapter === 'MATH-101.C2' && there.id === phoneAt.id, `« Continuer » de l'ordinateur mène au dernier chapitre fait, sur le téléphone (${phoneAt.id})`, `${there.chapter} ${there.id}`);

  // The lesson open on the computer while the phone goes further in it.
  await lesson(phone, 'MATH-101.C2');
  const further = await play(phone, 1);
  await together([pc, phone], world.email, 'même leçon sur les deux');
  const offer = pc.getByRole('button', { name: 'Reprendre à cet endroit' });
  await offer.waitFor({ timeout: 10_000 }).catch(() => undefined);
  if (await offer.count() === 0) fail('leçon ouverte : pas de proposition de reprendre plus loin');
  else {
    await shoot(pc, 'reprendre-plus-loin-ordinateur');
    await auditText(pc, 'reprendre plus loin');
    await offer.click();
    await settle(pc);
    check((await currentCard(pc)).id === further.id, 'leçon ouverte : « Reprendre à cet endroit » mène à la carte du téléphone');
  }

  // A setting: the most recent wins.
  await toMe(phone);
  const rest = (page) => page.locator('.qa-field-row', { hasText: 'Jour de repos' }).locator('select');
  await phone.locator('.qa-groupe').first().evaluate((one) => { one.open = true; });   // « Objectif et rythme »
  const chosen = await rest(phone).inputValue() === '3' ? '2' : '3';
  await rest(phone).selectOption(chosen);
  await wait(300);
  await together([pc, phone], world.email, 'réglage changé sur le téléphone');
  await toMe(pc);
  await settle(pc);
  check(await rest(pc).inputValue() === chosen, 'réglage du téléphone repris sur l\'ordinateur', await rest(pc).inputValue());
}

/** The network or the service fails in the middle: no answer waits, none is lost, none is sent twice. */
async function pannes() {
  const { pc, phone } = world;
  await lesson(pc, 'MATH-101.C1');
  for (const mode of ['coupe', '500', 'lent', 'perdu']) {
    await fault(mode);
    const before = (await deviceLog(pc)).length;
    const start = Date.now();
    await play(pc, 1);
    const spent = Date.now() - start;
    check((await deviceLog(pc)).length > before && spent < 4000, `panne « ${mode} » : la carte se fait sans attendre (${spent} ms)`);
    if (mode === 'coupe' || mode === '500') {
      await back(pc);
      await pc.evaluate(() => { location.hash = '#/moi'; });
      await account(pc).waitFor();
      await pc.waitForFunction(() => /ne marche pas pour le moment/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 15_000 }).catch(() => undefined);
      const said = await words(pc);
      check(/^L'enregistrement en ligne ne marche pas pour le moment\. (Ta réponse reste|Tes \d+ réponses restent) sur cet appareil/.test(said), `panne « ${mode} » : « ${said} »`, said);
      if (mode === '500') await shoot(pc, 'panne-ordinateur');
      await pc.evaluate(() => { location.hash = '#/lecon/MATH-101.C1'; });
      await pc.waitForSelector('.qa-stage article.qa-card');
    } else await wait(mode === 'lent' ? 9000 : 4000);
    if (mode === 'perdu') {
      // The time measured is written every 30 s: written just after the lost sending, it leaves with the next try.
      let [online, local] = [[], ['']];
      for (let k = 0; k < 24 && !same(online, local); k += 1) {
        if (k > 0) await wait(500);
        [online, local] = [canonical(await cloudLog(world.email)), canonical(await deviceLog(pc))];
      }
      check(same(online, local), 'réponse perdue : tout est arrivé en ligne alors que l\'appareil ne le sait pas', `${online.length} / ${local.length}`);
    }
    await fault('ok');
    await toMe(pc);
    await press(pc, 'Enregistrer maintenant');
    await saved(pc, `après la panne « ${mode} »`);
    await together([pc, phone], world.email, `après la panne « ${mode} »`);
    await lesson(pc, 'MATH-101.C1');
  }

  // The page is left right after an answer. The service worker is there, as in real life: it carries this sending.
  check(await pc.evaluate(() => navigator.serviceWorker.controller !== null), 'service worker en place avant de quitter la page');
  await requests();
  await play(pc, 1);
  const log = canonical(await deviceLog(pc));
  const left = Date.now();
  await pc.goto('about:blank');
  let online = [];
  for (let k = 0; k < 20 && !log.every((line) => online.includes(line)); k += 1) { await wait(300); online = canonical(await cloudLog(world.email)); }
  check(log.every((line) => online.includes(line)), 'page quittée juste après une réponse : elle est partie en ligne', `${log.filter((l) => !online.includes(l)).length} manquent`);
  check((await requests()).some((r) => r.m === 'POST' && r.t >= left - 50), 'page quittée : l\'envoi s\'est fait après le départ');
  await pc.goto(`${BASE}#/`);
  await pc.waitForSelector('.qa-hero');
  await together([pc, phone], world.email, 'après la fermeture');
}

/** Two tabs of the same browser: one exchange at a time, both up to date. */
async function deuxOnglets() {
  const { pc, phone, pcContext } = world;
  const other = await open(pcContext, '#/moi', 'deuxième onglet');
  await account(other).waitFor();
  await saved(other, 'deuxième onglet');
  await wait(1500);
  await requests();
  await lesson(pc, 'MATH-101.C1');
  await play(pc, 2);
  await wait(4500);
  const seen = (await requests()).filter((r) => r.u.startsWith('/rest/'));
  const posts = seen.filter((r) => r.m === 'POST').length;
  check(posts >= 1 && posts <= 4, `deux onglets : ${posts} envois pour deux cartes`);
  await Promise.all([back(pc), back(other)]);
  await wait(2500);
  const both = (await requests()).filter((r) => r.u.startsWith('/rest/') && r.m === 'HEAD').map((r) => r.t);
  check(both.length >= 1, `deux onglets de retour ensemble : ${both.length} contrôle(s), l'un après l'autre`);
  await together([pc, phone], world.email, 'deux onglets');
  check(same(canonical(await deviceLog(other)), canonical(await deviceLog(pc))), 'deux onglets : même journal');
  check(/Tout est enregistré en ligne/.test(await words(other)), 'deuxième onglet : état à jour');
  await other.close();
}

/** The session ends: silently renewed when it can be, asked for when it cannot. The password is changed meanwhile. */
async function sessions() {
  const { pc, phone } = world;
  await toMe(pc);
  await saved(pc, 'avant le jeton expiré');
  await session(pc, { access_token: 'perime', expires_at: 1000 });
  await pc.reload();
  await account(pc).waitFor();
  await press(pc, 'Enregistrer maintenant');
  await saved(pc, 'jeton expiré');
  check(await state(pc) === 'ok', 'jeton expiré : renouvelé sans rien demander');
  await lesson(pc, 'MATH-101.C1');
  await play(pc, 1);
  await together([pc, phone], world.email, 'après un jeton expiré');

  // Forgotten password, from the phone.
  await toMe(phone);
  await press(phone, 'Se déconnecter');
  await phone.locator('#qa-leave').waitFor();
  await shoot(phone, 'deconnexion-telephone');
  await phone.locator('.qa-account-choice').getByRole('button', { name: 'Se déconnecter', exact: true }).click();
  await phone.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'aucun', null, { timeout: 15_000 });
  await settle(phone);
  const said = (await account(phone).locator('[role="status"]').textContent()) ?? '';
  check(/Ta progression reste sur cet appareil/.test(said), `déconnexion : « ${said} »`);
  check((await deviceLog(phone)).length > 0 && await phone.evaluate(() => localStorage.getItem('qa-compte-session')) === null, 'déconnexion : la progression reste, la session est effacée');
  await press(phone, 'J\'ai déjà un compte');
  await account(phone).getByRole('button', { name: /Mot de passe oublié/ }).click();
  const next = secret();
  await fill(phone, { email: world.email, password: next, code: 'BBBBB-BBBBB-BBBBB-BBBBB' });
  await send(phone);
  await refused(phone, 'Ce code d\'activation n\'est pas le bon.', 'mot de passe oublié, mauvais code');
  await shoot(phone, 'mot-de-passe-oublie-telephone');
  await fill(phone, { email: mail('inconnu'), code: CODE });
  await send(phone);
  await refused(phone, 'Aucun compte n\'existe avec cette adresse.', 'mot de passe oublié, adresse inconnue');
  await fill(phone, { email: world.email });
  await send(phone);
  await saved(phone, 'nouveau mot de passe');
  world.former = world.password;
  world.password = next;
  check(await state(phone) === 'ok', 'mot de passe oublié : changé, et le téléphone est connecté');

  // The computer still holds the former session: at its next renewal it is refused.
  await session(pc, { expires_at: 1000 });
  await pc.reload();
  await pc.waitForSelector('.qa-stage article.qa-card');
  await play(pc, 1);
  await pc.waitForFunction(() => JSON.parse(localStorage.getItem('qa-compte'))?.status === 'expired', null, { timeout: 20_000 }).catch(() => undefined);
  await play(pc, 1);
  await pc.goto(`${BASE}#/`);
  const told = pc.locator('[data-account="expired"]');
  await told.waitFor({ timeout: 10_000 }).catch(() => undefined);
  check(await told.count() === 1, 'session fermée : l\'accueil le dit et l\'app continue');
  await shoot(pc, 'session-finie-accueil-ordinateur');
  await pc.getByRole('link', { name: 'Me reconnecter' }).click();
  await account(pc).waitFor();
  await shoot(pc, 'session-finie-compte-ordinateur');
  await auditText(pc, 'session finie');
  await fill(pc, { password: world.former });
  await send(pc);
  await refused(pc, 'Cette adresse et ce mot de passe ne vont pas ensemble.', 'ancien mot de passe');
  await fill(pc, { password: world.password });
  await send(pc);
  await saved(pc, 'reconnexion');

  // The session ends under the button itself: the keyboard and the screen reader are not left alone.
  // Ended and pressed in the same instant: an exchange that starts by itself in between would take the button away.
  await account(pc).getByRole('button', { name: 'Enregistrer maintenant', exact: true }).evaluate((button) => {
    const now = JSON.parse(localStorage.getItem('qa-compte-session'));
    localStorage.setItem('qa-compte-session', JSON.stringify({ ...now, access_token: 'perime', refresh_token: 'perime', expires_at: 1000 }));
    button.focus();
    button.click();
  });
  await pc.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'expired', null, { timeout: 15_000 }).catch(() => undefined);
  await settle(pc);
  const active = () => pc.evaluate(() => document.activeElement?.getAttribute('name') ?? document.activeElement?.textContent?.trim());
  const spoken = (await account(pc).locator('[role="status"]').first().textContent()) ?? '';
  check(await active() === 'Mon compte' && spoken.includes('Il faut te reconnecter'), `session finie pendant « Enregistrer maintenant » : « ${spoken} »`, String(await active()));
  await account(pc).getByRole('button', { name: /Mot de passe oublié/ }).click();
  await settle(pc);
  check(await active() === 'mot_de_passe', 'reconnexion, mot de passe oublié : le curseur est dans le nouveau mot de passe', String(await active()));
  await pc.reload();
  await account(pc).waitFor();
  await fill(pc, { password: world.password });
  await send(pc);
  await saved(pc, 'deuxième reconnexion');
  await together([pc, phone], world.email, 'après la reconnexion');
}

/** Another account on the computer: a question, nothing mixed; then « Effacer de cet appareil ». */
async function autreCompte() {
  const { pc, phone } = world;
  const other = { email: mail('deux'), password: secret() };
  const code = await fetch(`${GATE}/functions/v1/compte`, {
    method: 'POST', headers: { apikey: KEYS.anon, 'content-type': 'application/json' }, body: JSON.stringify({ action: 'creer', email: other.email, mot_de_passe: other.password, code: CODE }),
  });
  check(code.status === 200, 'deuxième compte créé');
  await pc.goto(`${BASE}#/test/FIN-101`);                                      // a module test in progress on this computer
  await pc.locator('[data-action="commencer-test"]').click();
  await pc.waitForSelector('article[data-kind="quiz"]');
  await wait(300);
  await paper(pc, chapter((await kv(pc, 'test:FIN-101')).paper.chapter, '.quiz').questions, 1, () => 'right');
  await toMe(pc);
  await press(pc, 'Enregistrer maintenant');
  await saved(pc, 'avant de changer de compte');
  await press(pc, 'Se déconnecter');
  await pc.locator('.qa-account-choice').getByRole('button', { name: 'Se déconnecter', exact: true }).click();
  await pc.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'aucun');
  const mine = canonical(await deviceLog(pc));
  const online = canonical(await cloudLog(world.email));
  await signIn(pc, other.email, other.password);
  await pc.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'question', null, { timeout: 15_000 }).catch(() => undefined);
  check(await state(pc) === 'question', 'autre compte : une question est posée');
  await pc.locator('[data-tests-lost]').waitFor({ timeout: 5000 }).catch(() => undefined);
  const lost = clean1(await pc.locator('[data-tests-lost]').textContent().catch(() => ''));
  check(/^Ton test en cours sur « .+ » \(1 réponse\) n'est pas en ligne : il sera perdu\./.test(lost), `autre compte : « ${lost} »`);
  await shoot(pc, 'autre-compte-ordinateur');
  await auditText(pc, 'autre compte');
  await back(pc);
  await wait(3000);
  check((await cloudLog(other.email)).length === 0 && same(canonical(await cloudLog(world.email)), online) && same(canonical(await deviceLog(pc)), mine), 'avant la réponse : rien n\'a bougé, ni en ligne ni sur l\'appareil');
  await press(pc, 'Garder seulement ce compte');
  await pc.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'ok', null, { timeout: 15_000 });
  await saved(pc, 'autre compte');
  check((await deviceLog(pc)).length === 0, 'autre compte gardé seul : sa progression, vide, est à l\'écran', String((await deviceLog(pc)).length));
  check(await kv(pc, 'test:FIN-101') === null, 'autre compte gardé seul : le test en cours du premier n\'est plus là');
  check(same(canonical(await cloudLog(world.email)), online), 'le premier compte garde tout en ligne');
  await pc.goto(`${BASE}#/`);
  await firstOpen(pc);
  await pc.locator('.qa-hero a.qa-btn-primary').click();
  await pc.waitForSelector('.qa-stage article.qa-card');
  await play(pc, 2);
  await together([pc], other.email, 'progression du deuxième compte');
  check(same(canonical(await cloudLog(world.email)), online), 'le premier compte n\'a rien reçu du deuxième');

  await toMe(pc);
  await saved(pc, 'avant d\'effacer');
  await press(pc, 'Se déconnecter');
  await press(pc, 'Annuler');
  await settle(pc);
  check(await pc.evaluate(() => document.activeElement?.textContent) === 'Se déconnecter', 'déconnexion annulée : retour sur le bouton');
  const beside = await open(world.pcContext, '#/lecon/MATH-101.C1', 'onglet à côté');          // a lesson in progress there
  await beside.waitForSelector('.qa-stage article.qa-card');
  await beside.mouse.click(5, 300);
  await wait(1500);
  await beside.mouse.click(5, 300);
  await pc.bringToFront();
  await press(pc, 'Se déconnecter');
  await press(pc, 'Effacer aussi de cet appareil');
  await shoot(pc, 'effacer-ordinateur');
  await press(pc, 'Effacer et se déconnecter');
  await pc.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'aucun', null, { timeout: 20_000 });
  await wait(500);
  await beside.waitForFunction(() => location.hash === '#/', null, { timeout: 5000 }).catch(() => undefined);
  check(await beside.evaluate(() => location.hash) === '#/', 'effacer : l\'onglet à côté quitte la leçon');
  await beside.close();
  await wait(300);
  check((await deviceLog(pc)).length === 0, 'effacer de cet appareil : le journal est vide, même avec une leçon ouverte à côté');
  await signIn(pc, world.email, world.password);
  await saved(pc, 'retour au premier compte');
  await together([pc, phone], world.email, 'retour au premier compte');

  await toMe(phone);
  await fault('coupe');
  await lesson(phone, 'MATH-101.C2');
  await play(phone, 1);
  await toMe(phone);
  await press(phone, 'Se déconnecter');
  await phone.locator('#qa-leave').waitFor();
  check(await account(phone).getByRole('button', { name: 'Effacer aussi de cet appareil' }).count() === 0, 'effacer n\'est pas proposé tant que tout n\'est pas en ligne');
  await press(phone, 'Annuler');
  await fault('ok');
  await together([pc, phone], world.email, 'fin du changement de compte');
}

/** Forms: nothing is carried from one to another, the cursor and the messages are where the student looks. The keyboard
 * of the phone takes half of the screen. */
async function formulaires() {
  const small = await open(await device('phone', { small: { width: 360, height: 640 } }), '#/moi', 'formulaires');
  await account(small).waitFor();
  const active = () => small.evaluate(() => document.activeElement?.getAttribute('name') ?? document.activeElement?.textContent?.trim() ?? '');
  await press(small, 'Créer mon compte');
  check((await account(small).locator('form').textContent()).includes('il sert aussi à changer ton mot de passe'), 'création : le code est à garder, c\'est dit');
  await press(small, 'Annuler');
  await settle(small);
  check(await active() === 'Créer mon compte', '« Annuler » : retour sur le bouton de départ', await active());

  await press(small, 'J\'ai déjà un compte');
  await small.setViewportSize({ width: 360, height: 330 });
  await fill(small, { email: world.email });
  await account(small).locator('[name="email"]').press('Enter');
  await refused(small, 'Écris ton mot de passe.', 'connexion sans mot de passe');
  await small.waitForTimeout(50);
  check(await active() === 'mot_de_passe', 'connexion sans mot de passe : le champ à remplir est actif', await active());
  const missed = 'mon ancien mot de pase';
  await fill(small, { password: missed });
  await account(small).locator('[name="mot_de_passe"]').press('Enter');
  await account(small).locator('.qa-notice').waitFor({ timeout: 12_000 });
  await settle(small);
  const seen = await account(small).locator('.qa-notice').evaluate((node) => {
    const box = node.getBoundingClientRect();
    return [0.1, 0.5, 0.9].map((part) => node.contains(document.elementFromPoint(box.left + box.width / 2, box.top + box.height * part)));
  });
  check(seen.every(Boolean), '360 × 330 : le message d\'erreur est visible en entier', JSON.stringify(seen));
  await shoot(small, 'connexion-erreur-telephone-360-clavier');
  await account(small).getByRole('button', { name: /Mot de passe oublié/ }).click();
  await settle(small);
  check(await account(small).locator('[name="mot_de_passe"]').inputValue() === '' && await account(small).locator('[name="email"]').inputValue() === world.email, 'mot de passe oublié : l\'adresse suit, l\'essai raté non');
  check(await active() === 'mot_de_passe', 'mot de passe oublié : le curseur est dans le nouveau mot de passe', await active());
  await fill(small, { password: missed, code: CODE });
  await press(small, 'Annuler');
  await settle(small);
  check(await active() === 'J\'ai déjà un compte', '« Annuler » : retour sur le bouton de départ', await active());
  await press(small, 'Créer mon compte');
  check(await account(small).locator('[name="mot_de_passe"]').inputValue() === '' && await account(small).locator('[name="code"]').inputValue() === '', 'création : ni mot de passe ni code repris');
  await fill(small, { password: 'mots visibles' });
  await account(small).getByRole('button', { name: 'Afficher le mot de passe', exact: true }).click();
  check(await account(small).getByRole('button', { name: 'Masquer le mot de passe', exact: true }).count() === 1, 'le bouton porte le mot qu\'il montre');
  await small.context().close();
}

/** What is said is true at the moment it is said: service down after the sign-in, event refused, empty account. */
async function promesses() {
  const third = world.third = { email: mail('trois'), password: secret() };
  await fetch(`${GATE}/functions/v1/compte`, {
    method: 'POST', headers: { apikey: KEYS.anon, 'content-type': 'application/json' }, body: JSON.stringify({ action: 'creer', email: third.email, mot_de_passe: third.password, code: CODE }),
  });
  const context = await device('phone');
  const page = await open(context, '#/', 'promesses');
  await page.getByRole('link', { name: 'Retrouver ma progression' }).click();
  await account(page).waitFor();
  await context.route(/\/rest\/v1\//, (route) => route.abort());                      // the session opens, the exchange fails
  await press(page, 'J\'ai déjà un compte');
  await fill(page, third);
  await send(page);
  await page.waitForFunction(() => /ne marche pas/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 15_000 }).catch(() => undefined);
  const all = async () => (await page.locator('.qa-page').textContent()).replace(/\s/g, ' ');
  check(/Tu es connecté\./.test(await all()) && /dit où elle en est/.test(await all()) && !/est réuni\.|et en ligne dans ton compte|Tout est enregistré/.test(await all()), 'connexion pendant une panne : rien n\'est annoncé comme fait');
  await shoot(page, 'connexion-panne-telephone');
  await page.goto(`${BASE}#/`);
  await page.getByText('n\'a pas encore pu arriver de ton compte').waitFor({ timeout: 5000 }).catch(() => fail('première page pendant une panne : phrase attendue absente'));
  await context.unroute(/\/rest\/v1\//);
  await toMe(page);
  await press(page, 'Enregistrer maintenant');
  await saved(page, 'après la panne');
  await page.goto(`${BASE}#/`);
  await page.getByText('Ton compte n\'a pas encore d\'objectif').waitFor({ timeout: 5000 }).catch(() => fail('compte vide : la première page fait attendre'));
  await shoot(page, 'premiere-page-compte-vide');
  await auditText(page, 'première page, compte vide');

  await firstOpen(page);
  await page.evaluate(() => new Promise((resolve, reject) => {                       // an event the database refuses: too large
    const ask = indexedDB.open('quant-academy-v2');
    ask.onsuccess = () => {
      const write = ask.result.transaction('events', 'readwrite');
      write.objectStore('events').add({ event_id: 'refus-0001', user_id: 'default', ts: '2026-12-01T10:00:00.000000Z', kind: 'note_libre', module_id: null, ref_id: null, schema_v: 3, payload: { texte: 'x'.repeat(70_000) } });
      write.oncomplete = () => { ask.result.close(); resolve(); };
      write.onerror = () => reject(write.error);
    };
  }));
  await page.reload();
  await toMe(page);
  await page.waitForFunction(() => /1 élément reste/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 15_000 }).catch(() => undefined);
  await press(page, 'Enregistrer maintenant');
  await wait(1500);
  const loud = async () => ((await account(page).locator('[role="status"]').textContent()) ?? '').replace(/\s/g, ' ');
  check((await words(page)) === 'Presque tout est enregistré en ligne : 1 élément reste seulement sur cet appareil.', `événement refusé : « ${await words(page)} »`);
  check((await loud()) === (await words(page)), 'événement refusé : la même phrase est dite au lecteur d\'écran', await loud());
  await shoot(page, 'evenement-refuse-telephone');
  await auditText(page, 'événement refusé');

  // Every opening is cut after three pages: the first reception ends all the same.
  const id = await userId(third.email);
  const many = 7000;
  for (let k = 0; k < many; k += 1000) {
    const rows = Array.from({ length: 1000 }, (_, j) => ({
      user_id: id, event_id: `long-${String(k + j).padStart(6, '0')}`, ts: new Date(Date.parse('2026-09-01T08:00:00Z') + (k + j) * 240_000).toISOString().slice(0, 19) + '.000000Z', kind: 'block_logged', module_id: null, ref_id: null, schema_v: 3,
      payload: { block_id: `long-${k + j}`, type: 'lecon', debut: '2026-09-01T10:00:00.000Z', fin: '2026-09-01T10:00:30.000Z', active_ms: 30_000 },
    }));
    const answer = await admin('/rest/v1/qa_events', { method: 'POST', body: JSON.stringify(rows) });
    if (!answer.ok) fail(`longue réception : dépôt refusé (${answer.status})`);
  }
  let left = 0;
  await context.route(/\/rest\/v1\/qa_events.*order=seq/, (route) => { left -= 1; return left < 0 ? route.abort() : route.continue(); });
  const counts = [];
  for (let opening = 0; opening < 4; opening += 1) {
    left = 3;
    await page.reload();
    await account(page).waitFor();
    for (let k = 0; k < 40 && left >= 0 && (await deviceLog(page)).length < many; k += 1) await wait(250);
    await wait(700);
    counts.push((await deviceLog(page)).length);
  }
  check(counts[0] < many && counts[counts.length - 1] >= many, `réception coupée toutes les 3 pages : ${counts.join(', ')} événements au fil des ouvertures`);
  await context.unroute(/\/rest\/v1\/qa_events.*order=seq/);
  await context.close();
}

/** The device has no room left: said at once, the answer goes online all the same, and comes back here later. The first
 * screen of this new device does not replace the goal of the account. */
async function sansPlace() {
  const context = await device('phone');
  const page = await open(context, '#/', 'sans place');
  await page.locator('button', { hasText: /15 h/ }).first().click();
  await page.waitForSelector('.qa-hero');
  await signIn(page, world.email, world.password);
  await account(page).getByText('va être réuni.').waitFor({ timeout: 10_000 }).catch(() => fail('connexion avec une progression : phrase attendue absente'));
  await saved(page, 'troisième appareil');
  await together([world.pc, page], world.email, 'troisième appareil');
  const goal = derive.deriveLearner(await deviceLog(world.pc)).settings.objectif_h;
  check(goal === 30, 'l\'objectif choisi au premier écran d\'un nouvel appareil ne remplace pas celui du compte', `${goal} h`);

  // A module test begun: its answers are only on this device.
  const answered = async () => Object.keys((await kv(page, 'test:PHYS-101'))?.paper?.answers ?? {}).length;
  await page.goto(`${BASE}#/test/PHYS-101`);
  await page.locator('[data-action="commencer-test"]').click();
  await page.waitForSelector('article[data-kind="quiz"]');
  await wait(300);
  const pool = chapter((await kv(page, 'test:PHYS-101')).paper.chapter, '.quiz').questions;
  await paper(page, pool, 1, () => 'right');
  await wait(300);
  check(await answered() === 1, 'test de module commencé : 1 réponse sur l\'appareil');

  const cdp = await context.newCDPSession(page);
  const origin = new URL(BASE).origin;
  const fillUp = () => page.evaluate(() => new Promise((resolve) => {
    const ask = indexedDB.open('quant-academy-v2');
    ask.onsuccess = () => {
      const write = ask.result.transaction('kv', 'readwrite');
      write.objectStore('kv').put({ key: 'remplissage', value: Math.random() });
      const end = (full) => () => { ask.result.close(); resolve(full); };
      write.oncomplete = end(false);
      write.onabort = end(true);
    };
  }));
  await cdp.send('Storage.overrideQuotaForOrigin', { origin, quotaSize: 1000 });          // the browser looks again within 30 s
  let full = false;
  for (let k = 0; k < 45 && !full; k += 1) { full = await fillUp(); if (!full) await wait(1000); }
  check(full, 'stockage de l\'appareil plein');
  const notice = page.locator('.qa-unsaved');
  const said = async () => clean1(await notice.locator('[role="alert"]').textContent().catch(() => ''));
  await paper(page, pool, 2, () => 'right');
  await notice.waitFor({ timeout: 5000 }).catch(() => undefined);
  check(await said() === 'Cet appareil n\'a plus de place : tes dernières réponses au test en cours ne sont pas enregistrées. Libère de la place, puis réessaie sans fermer l\'app.' && await answered() === 1,
    `sans place, test de module : « ${await said()} »`, `${await answered()} réponses sur l'appareil`);
  const close = page.locator('.qa-lessonbar .qa-icon-btn').first();
  check((await close.getAttribute('aria-label')).includes('tant que l\'app reste ouverte'), 'sans place : le bouton de fermeture ne promet pas plus', await close.getAttribute('aria-label'));
  await shoot(page, 'sans-place-test');
  await checkOverflow(page, 'sans place, test');
  await auditText(page, 'sans place, test');
  const asked = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
  await close.click();
  await page.waitForSelector('.qa-hero');
  await page.evaluate(() => { location.hash = '#/test/PHYS-101'; });
  await page.waitForSelector('article[data-kind="quiz"]');
  check(await page.getAttribute('article[data-kind="quiz"]', 'data-item') === asked, 'sans place : le test quitté reprend à la même question, réponses comprises');
  await lesson(page, 'PHYS-101.C1');
  await fault('coupe');
  const before = (await deviceLog(page)).length;
  await play(page, 1);
  await page.waitForFunction(() => Number(document.querySelector('.qa-unsaved')?.getAttribute('data-unsaved')) > 0, null, { timeout: 5000 }).catch(() => undefined);
  check(/^Cet appareil n'a plus de place : (ta dernière réponse n'est pas enregistrée|tes \d dernières réponses ne sont pas enregistrées|tes derniers changements ne sont pas enregistrés)\. Tes réponses au test en cours non plus\./.test(await said()), `sans place : « ${await said()} »`);
  check((await deviceLog(page)).length === before, 'sans place : rien de plus sur l\'appareil');
  await shoot(page, 'sans-place-lecon');
  await checkOverflow(page, 'sans place');
  // A whole module set aside in one gesture: on screen at once, kept together with the rest.
  await chemin(page);
  const module = page.locator('[data-module="INFO-101"]');
  await module.locator('[data-action="connais-module"]').click();
  await module.locator('[data-action="passer-module"]').click();
  await page.waitForFunction(() => document.querySelectorAll('[data-module="INFO-101"] .qa-row[data-state="passe"]').length === 4, null, { timeout: 5000 }).catch(() => undefined);
  check(await module.locator('.qa-row[data-state="passe"]').count() === 4 && (await deviceLog(page)).length === before && Number(await notice.getAttribute('data-unsaved')) >= 5,
    'sans place : un module entier mis de côté se voit, et attend avec le reste', `${await notice.getAttribute('data-unsaved')} en attente`);
  await page.evaluate(() => scrollTo(0, 0));
  await shoot(page, 'sans-place-accueil');
  await page.evaluate(() => { location.hash = '#/moi'; });
  await account(page).waitFor();
  await page.waitForFunction(() => /ni sur cet appareil, ni en ligne/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 15_000 }).catch(() => undefined);
  check(/ni sur cet appareil, ni en ligne\. Ne ferme pas l'app\.$/.test(await words(page)), `sans place ni réseau : « ${await words(page)} »`);
  await fault('ok');
  await press(page, 'Enregistrer maintenant');
  await page.waitForFunction(() => /sont en ligne, dans ton compte, mais pas ici/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 15_000 }).catch(() => undefined);
  check(/sont en ligne, dans ton compte, mais pas ici/.test(await words(page)), `sans place, réseau revenu : « ${await words(page)} »`);
  check((await cloudLog(world.email)).length > (await deviceLog(page)).length, 'sans place : la réponse est en ligne');
  await shoot(page, 'sans-place-compte');
  await auditText(page, 'sans place');
  await cdp.send('Storage.overrideQuotaForOrigin', { origin });
  await notice.getByRole('button', { name: 'Réessayer' }).click();
  await notice.waitFor({ state: 'detached', timeout: 10_000 }).catch(() => undefined);
  check(await notice.count() === 0, 'place retrouvée : « Réessayer » enregistre et le message disparaît');
  check(await answered() === 3, 'place retrouvée : les 3 réponses du test sont sur l\'appareil', String(await answered()));
  await press(page, 'Enregistrer maintenant');
  await saved(page, 'place retrouvée');
  await together([world.pc, page], world.email, 'place retrouvée');
  await context.close();
}

const clean1 = (text) => (text ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();
/** Answers a paper on screen, question after question. `plan(k)`: 'right', 'wrong' or 'skip'; stops after an error of a
 * section test. */
async function paper(page, pool, total, plan) {
  let before = '';
  for (let k = 0; k < total; k += 1) {
    await page.waitForFunction((seen) => ![null, undefined, seen].includes(document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item')), before, { timeout: 8000 });
    before = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
    if (plan(k) === 'skip') await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je ne sais pas' }).click();
    else {
      await fillParts(page, pool[before], plan(k), 'default');
      await page.locator('[data-primary="true"]').last().click();
    }
    await page.waitForTimeout(80);
  }
}
/** One chapter of the module test on screen, then what the verdict offers. */
async function testChapter(page, id, plan, then) {
  await paper(page, chapter(id, '.quiz').questions, 5, plan);
  await page.waitForSelector(`article[data-kind="verdict-chapitre"][data-chapter="${id}"]`);
  const passed = await page.getAttribute('article[data-kind="verdict-chapitre"]', 'data-passed') === 'true';
  if (then) await page.locator('.qa-actionbar').getByRole('button', { name: then }).click();
  return passed;
}
async function home(page) {
  await page.evaluate(() => { location.hash = '#/'; });
  await page.waitForSelector('.qa-hero');
  await settle(page);
  await wait(300);
}
/** « Mon parcours »: the path, its chapters and the blocks of the day, every step open. */
async function chemin(page) {
  await page.evaluate(() => { location.hash = '#/cours/parcours'; });
  await page.waitForSelector('[data-parcours] [data-module]');
  await page.evaluate(() => { for (const one of document.querySelectorAll('details.qa-etape')) one.open = true; });
}
/** What the home screen and the path say is done and what comes next, word for word. */
async function suite(page) {
  await home(page);
  const today = await page.evaluate(() => {
    const said = (node) => (node?.textContent ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();
    return { hero: document.querySelector('.qa-hero').getAttribute('data-hero'), dit: said(document.querySelector('.qa-hero')), revisions: document.querySelector('.qa-geste[data-due]').getAttribute('data-due') };
  });
  await chemin(page);
  return page.evaluate((home) => {
    const said = (node) => (node?.textContent ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();
    return JSON.stringify({
      ...home,
      parcours: said(document.querySelector('[data-path]')), chapitres: [...document.querySelectorAll('.qa-row[data-chapter]')].map((row) => [row.dataset.chapter, row.dataset.state ?? '', said(row)]),
    });
  }, today);
}
const kv = (page, key) => page.evaluate((k) => new Promise((resolve) => {
  const ask = indexedDB.open('quant-academy-v2');
  ask.onsuccess = () => {
    const read = ask.result.transaction('kv').objectStore('kv')[k === null ? 'getAllKeys' : 'get'](k ?? undefined);
    read.onsuccess = () => { ask.result.close(); resolve(k === null ? read.result : read.result?.value ?? null); };
  };
}), key);
const focusIn = async (page, selector) => {
  await wait(150);
  return page.evaluate((s) => document.activeElement?.matches(s) === true, selector);
};
const kinds = (log) => log.reduce((n, e) => ({ ...n, [e.kind]: (n[e.kind] ?? 0) + 1 }), {});

/** « Je connais déjà » and the path on two devices: a module set aside, a module test and a section test on the
 * computer, found again on the phone with the same next step; the other way without a network; the same test open on
 * both, a section passed here and answered there, a quiz handed in during a test; the path chosen; then the computer
 * erased and filled again. An account of its own. */
async function connaissances() {
  const mine = { email: mail('connaissances'), password: secret() };
  const made = await admin('/auth/v1/admin/users', { method: 'POST', body: JSON.stringify({ email: mine.email, password: mine.password, email_confirm: true }) });
  check(made.ok, 'compte des connaissances créé');
  const pcContext = await device('desktop', { dark: true });
  const pc = await open(pcContext, '#/', 'ordinateur, connaissances');
  await firstOpen(pc);
  const same2 = async (where) => {
    await together([pc, phone], mine.email, where);
    await wait(700);                                            // the places are worked out just after the exchange
    const [a, b] = [await suite(pc), await suite(phone)];
    check(a === b, `${where} : même accueil et même suite sur les deux (« ${clean1(JSON.parse(a).dit).slice(0, 90)} »)`, `\n    ${a}\n    ${b}`);
    return JSON.parse(a);
  };
  const module = (page, id) => page.locator(`[data-module="${id}"]`);

  // 1. The computer: a module set aside without a test. Work of the student: the line about the account appears.
  await chemin(pc);
  await module(pc, 'INFO-101').locator('[data-action="connais-module"]').click();
  await module(pc, 'INFO-101').locator('[data-action="passer-module"]').click();
  await pc.waitForFunction(() => document.querySelectorAll('[data-module="INFO-101"] .qa-row[data-state="passe"]').length === 4);
  await home(pc);
  await pc.locator('[data-account="aucun"]').waitFor({ timeout: 4000 }).catch(() => undefined);
  const order = await pc.evaluate(() => ['.qa-hero [data-action="continuer"]', '.qa-hero [data-action="connais-chapitre"]', '[data-explore]']
    .map((s) => (document.querySelector(s)?.getBoundingClientRect().top ?? -1e6) + scrollY));
  check(order.every((y, k) => k === 0 || y > order[k - 1]) && order[0] > 0, 'accueil : bouton principal, « Je connais déjà », tous les cours, dans cet ordre', JSON.stringify(order));
  await pc.evaluate(() => scrollTo(0, 0));
  await shoot(pc, 'connaissances-accueil-ordinateur');
  await auditText(pc, 'accueil, module passé');
  await signIn(pc, mine.email, mine.password);
  await saved(pc, 'connaissances, ordinateur');

  // 2. A whole module proved by its test, then a section of the first chapter.
  await pc.goto(`${BASE}#/test/FIN-101`);
  await pc.locator('[data-action="commencer-test"]').click();
  const fin = ['FIN-101.C1', 'FIN-101.C2', 'FIN-101.C3', 'FIN-101.C4'];
  const verdicts = [];
  for (const id of fin) verdicts.push(await testChapter(pc, id, () => 'right', /Chapitre suivant du test|Voir le bilan/));
  await pc.waitForSelector('[data-kind="bilan-test"]');
  check(verdicts.every(Boolean), 'ordinateur : les 4 chapitres du module sont compris au test');
  await lesson(pc, 'MATH-101.C1');
  await play(pc, 1);                                            // the mission
  await pc.locator('[data-action="connais-section"]').click();
  const practice = chapter('MATH-101.C1', '.practice').questions;
  await paper(pc, practice, 3, () => 'right');
  await pc.waitForSelector('article[data-kind="resultat-section"][data-passed="true"]');
  const content = chapter('MATH-101.C1');
  // Left on this screen, without « Section suivante »: the place is kept all the same.
  const kept = await kv(pc, 'pos:MATH-101.C1');
  check(kept?.key === content.sections[1].cards[0].id && Date.now() - Date.parse(kept.ts) < 60_000, 'section réussie : la place est gardée aussitôt, avec sa date', JSON.stringify(kept));

  // 3. A new phone finds everything, and the same next step.
  const phoneContext = await device('phone');
  const phone = await open(phoneContext, '#/', 'téléphone, connaissances');
  await signIn(phone, mine.email, mine.password);
  await saved(phone, 'connaissances, téléphone');
  const first = await same2('module passé, module testé et section connue sur l\'ordinateur');
  check(first.hero === 'MATH-101.C1' && first.dit.includes(`Section 2 sur ${content.sections.length}`), 'la suite : section 2 du premier chapitre', first.dit);
  check(first.chapitres.filter(([, s]) => s === 'compris').length === 4 && first.chapitres.filter(([, s]) => s === 'passe').length === 4, 'téléphone : 4 chapitres compris au test, 4 connus non vérifiés', JSON.stringify(first.chapitres.map((c) => c[1])));
  await phone.evaluate(() => scrollTo(0, 0));
  await shoot(phone, 'connaissances-accueil-telephone');
  await auditText(phone, 'accueil du téléphone');
  await checkOverflow(phone, 'accueil du téléphone');
  await module(phone, 'INFO-101').evaluate((node) => node.scrollIntoView({ block: 'center' }));
  await shoot(phone, 'connaissances-modules-telephone');
  const placed = await kv(phone, 'pos:MATH-101.C1');
  let there = await resume(phone);
  check(there.chapter === 'MATH-101.C1' && there.id === content.sections[1].cards[0].id, '« Continuer » du téléphone ouvre la section qui suit', `${there.chapter} ${there.id}`);
  await wait(300);
  const reopened = await kv(phone, 'pos:MATH-101.C1');
  check(reopened.key === placed.key && reopened.ts === placed.ts, 'leçon rouverte où elle en était : la place garde sa date', `${placed.ts} / ${reopened.ts}`);
  await phone.goto(`${BASE}#/test/FIN-101`);
  await phone.getByText('Tous les chapitres de ce module sont compris.').waitFor({ timeout: 5000 }).catch(() => fail('module testé ailleurs : le téléphone propose encore son test'));

  // 4. The other way, both without a network. The files are read before it goes.
  await phone.goto(`${BASE}#/test/PHYS-101`);
  await phone.locator('[data-action="commencer-test"]').click();
  await paper(phone, chapter('PHYS-101.C1', '.quiz').questions, 2, () => 'right');
  await lesson(phone, 'MATH-101.C1');
  await phone.locator('[data-action="connais-section"]').waitFor();
  await lesson(pc, 'MATH-101.C3');
  await pc.locator('.qa-knownbar [data-action="connais-chapitre"]').waitFor();
  await wait(1500);
  await Promise.all([pcContext.setOffline(true), phoneContext.setOffline(true)]);
  await phone.locator('[data-action="connais-section"]').click();
  await paper(phone, practice, 3, () => 'right');
  await phone.locator('.qa-actionbar').getByRole('button', { name: 'Section suivante' }).click();
  await settle(phone);
  await chemin(phone);
  await module(phone, 'INFO-101').locator('[data-action="reprendre-module"]').click();
  await phone.waitForFunction(() => document.querySelectorAll('[data-module="INFO-101"] .qa-row[data-state="passe"]').length === 0);
  await phone.evaluate(() => { location.hash = '#/test/PHYS-101'; });
  await phone.waitForSelector('article[data-kind="quiz"]');
  await paper(phone, chapter('PHYS-101.C1', '.quiz').questions, 3, () => 'right');
  await phone.waitForSelector('article[data-kind="verdict-chapitre"][data-passed="true"]');
  await phone.locator('.qa-actionbar').getByRole('button', { name: 'M\'arrêter là' }).click();
  await phone.waitForSelector('.qa-hero');
  await phone.evaluate(() => { location.hash = '#/moi'; });
  await account(phone).waitFor();
  await phone.waitForFunction(() => /Hors connexion/.test(document.querySelector('.qa-account-state')?.textContent ?? ''), null, { timeout: 5000 }).catch(() => undefined);
  check(await words(phone) === 'Hors connexion : tes 2 réponses partiront au retour du réseau.', `tests rendus hors connexion, comptés comme des réponses : « ${await words(phone)} »`);
  await pc.locator('.qa-knownbar [data-action="connais-chapitre"]').click();
  await pc.locator('.qa-knownbar [data-action="passer-chapitre"]').click();
  await pc.waitForSelector('article[data-kind="mis-de-cote"]');
  await Promise.all([pcContext.setOffline(false), phoneContext.setOffline(false)]);
  const second = await same2('section, test et module repris sur le téléphone, chapitre mis de côté sur l\'ordinateur, hors connexion');
  const stateOf = (view, id) => view.chapitres.find(([c]) => c === id)?.[1];
  check(second.hero === 'MATH-101.C1' && second.dit.includes('Section 3 sur '), 'la suite : section 3, passée sur le téléphone ; le chapitre mis de côté n\'est pas proposé', second.dit);
  check([stateOf(second, 'MATH-101.C3'), stateOf(second, 'PHYS-101.C1'), stateOf(second, 'INFO-101.C1')].join() === 'passe,compris,', 'chapitre mis de côté, chapitre testé et module repris : dits sur les deux');
  there = await resume(pc);
  check(there.id === content.sections[2].cards[0].id, '« Continuer » de l\'ordinateur ouvre la section 3', `${there.chapter} ${there.id}`);

  // The same section test open on both: handed in on the phone, it closes here, and the lesson says what follows.
  await pc.locator('[data-action="connais-section"]').click();
  await pc.waitForSelector('article[data-kind="quiz"]');
  await resume(phone);
  await phone.locator('[data-action="connais-section"]').click();
  await paper(phone, practice, 3, () => 'right');
  await phone.waitForSelector('article[data-kind="resultat-section"][data-passed="true"]');
  await together([pc, phone], mine.email, 'même test de section ouvert sur les deux');
  const offer = pc.locator('[data-section-elsewhere="connue"]').getByRole('button', { name: 'Continuer après cette section' });
  await offer.waitFor({ timeout: 8000 }).catch(() => undefined);
  check(await pc.locator('article[data-kind="quiz"]').count() === 0 && await offer.count() === 1, 'ordinateur : le test de section est refermé, la suite est proposée');
  check(await focusIn(pc, '[data-section-elsewhere]'), 'ordinateur : le foyer est sur l\'avis, pas perdu');
  await shoot(pc, 'connaissances-section-ailleurs-ordinateur');
  await auditText(pc, 'section connue ailleurs');
  await offer.click();
  await settle(pc);
  check((await currentCard(pc)).id === content.sections[3].cards[0].id, 'ordinateur : « Continuer après cette section » ouvre la section 4', (await currentCard(pc)).id);

  // That section passed on the computer while the phone, without a network, answers its first cards.
  await resume(phone);
  await phone.locator('[data-action="connais-section"]').waitFor();
  await phoneContext.setOffline(true);
  await pc.locator('[data-action="connais-section"]').click();
  await paper(pc, practice, 3, () => 'right');
  await pc.waitForSelector('article[data-kind="resultat-section"][data-passed="true"]');
  await wait(1100);
  await play(phone, 2);
  await phoneContext.setOffline(false);
  const late = await same2('section 4 passée sur l\'ordinateur, ses cartes répondues ensuite sur le téléphone, hors connexion');
  check(late.dit.includes('Section 5 sur '), 'la suite : section 5 sur les deux, jamais une carte de la section passée', late.dit);
  for (const [page, where] of [[pc, 'ordinateur'], [phone, 'téléphone']]) {
    there = await resume(page);
    check(there.id === content.sections[4].cards[0].id, `${where} : « Continuer » ouvre la section 5`, `${there.chapter} ${there.id}`);
  }

  // 5. The same module test open on both: one verdict, said on the other device, and the test goes on.
  await pc.goto(`${BASE}#/test/MATH-101`);
  await pc.locator('[data-action="commencer-test"]').click();
  await paper(pc, chapter('MATH-101.C1', '.quiz').questions, 2, () => 'right');
  await phone.goto(`${BASE}#/test/MATH-101`);
  await phone.locator('[data-action="commencer-test"]').click();
  check(!await testChapter(phone, 'MATH-101.C1', () => 'skip', 'M\'arrêter là'), 'téléphone : chapitre manqué au test');
  await together([pc, phone], mine.email, 'même test ouvert sur les deux');
  const note = pc.locator('[data-elsewhere="MATH-101.C1"]');
  await note.waitFor({ timeout: 8000 }).catch(() => undefined);
  check(clean1(await note.textContent().catch(() => '')) === '« Nombres, priorités et fractions » a déjà été testé ailleurs, dans un autre onglet ou sur un autre appareil, et manqué. Nouveau test possible demain.',
    'ordinateur : le chapitre testé ailleurs est dit, sa copie est mise de côté', clean1(await note.textContent().catch(() => '')));
  check(await focusIn(pc, '[data-elsewhere]'), 'ordinateur : le foyer est sur l\'avis');
  check(await pc.locator('.qa-rail a:visible, .qa-tabbar a:visible').count() > 0, 'ordinateur : le menu est revenu, rien n\'est bloqué');
  await shoot(pc, 'connaissances-teste-ailleurs-ordinateur');
  await auditText(pc, 'test rendu ailleurs');
  await pc.locator('[data-action="commencer-test"]').click();
  await testChapter(pc, 'MATH-101.C2', () => 'right', 'M\'arrêter là');
  await phone.goto(`${BASE}#/quiz/MATH-101.C3`);
  const third = await same2('test terminé sur l\'ordinateur');
  const log = await deviceLog(pc);
  const about = log.filter((e) => e.kind === 'chapter_tested' && e.ref_id.startsWith('MATH-101.')).map((e) => [e.ref_id, e.payload.reussi]).sort();
  check(JSON.stringify(about) === JSON.stringify([['MATH-101.C1', false], ['MATH-101.C2', true]]), 'un seul verdict par chapitre dans le journal', JSON.stringify(about));
  check(stateOf(third, 'MATH-101.C2') === 'compris' && third.hero === 'MATH-101.C1', 'chapitre compris sur les deux, leçon manquée toujours proposée');

  // 6. The path: the most recent choice, from either device.
  await toMe(pc);
  await choosePath(pc, 'tout');
  await together([pc, phone], mine.email, 'parcours choisi sur l\'ordinateur');
  await toMe(phone);
  await settle(phone);
  check(await phone.locator('[data-path="tout"]').getAttribute('aria-pressed') === 'true', 'le téléphone suit « Tout le programme »');
  check(await phone.evaluate(() => [...document.querySelectorAll('.qa-page > section, .qa-page > .qa-card, .qa-page > div')][0]?.classList.contains('qa-account')), '« Moi » : la carte du compte est la première');
  await phone.locator('#qa-path').evaluate((node) => node.scrollIntoView({ block: 'center' }));
  await shoot(phone, 'connaissances-parcours-telephone');
  await choosePath(phone, 'quant');
  const fourth = await same2('parcours rechoisi sur le téléphone');
  check(fourth.parcours.startsWith('Parcours Quant'), 'les deux suivent de nouveau le parcours', fourth.parcours);

  // 7. A quiz handed in on the phone while the computer is in the module test: its answers are known, the paper is put
  // away, and the test goes on without this chapter. Missed (its delay counts), then passed.
  await pc.goto(`${BASE}#/test/MATH-101`);
  await pc.locator('[data-action="commencer-test"]').click();
  for (const [id, mode, words] of [
    ['MATH-101.C3', 'skip', /^Le quiz de « .+ » a été rendu depuis, et sa correction montre les réponses : ta copie du test est mise de côté\. Nouveau test possible demain à \d+ h( \d\d)?\.$/],
    ['MATH-101.C4', 'right', /^« .+ » est déjà compris, grâce à ton quiz : tu n'as plus à le tester\.$/],
  ]) {
    await paper(pc, chapter(id, '.quiz').questions, 1, () => 'right');
    await phone.goto(`${BASE}#/quiz/${id}`);
    await phone.locator('.qa-predict-btn').nth(6).click();
    await phone.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
    const quiz = chapter(id, '.quiz');
    await paper(phone, quiz.questions, quiz.n_questions, () => mode);
    await phone.waitForSelector(`article[data-kind="resultat-quiz"][data-passed="${mode === 'right'}"]`);
    await together([pc, phone], mine.email, `quiz ${mode === 'right' ? 'réussi' : 'manqué'} sur le téléphone, test ouvert sur l'ordinateur`);
    const why = pc.locator(`[data-elsewhere="${id}"][data-by="quiz"]`);
    await why.waitFor({ timeout: 8000 }).catch(() => undefined);
    const told = clean1(await why.textContent().catch(() => ''));
    check(words.test(told) && await focusIn(pc, '[data-elsewhere]'), `ordinateur : « ${told} »`);
    if (mode === 'skip') await shoot(pc, 'connaissances-quiz-manque-ordinateur');
    await pc.locator('[data-action="commencer-test"]').click();
    await pc.waitForSelector('article[data-kind="quiz"]');
    await wait(300);
  }
  await paper(pc, chapter('MATH-101.C5', '.quiz').questions, 1, () => 'right');
  await wait(300);
  const running = await kv(pc, 'test:MATH-101');
  check(running?.paper?.chapter === 'MATH-101.C5' && Object.keys(running.paper.answers).length === 1, 'ordinateur : le test continue avec le chapitre 5, le 3 attend demain', running?.paper?.chapter);

  // 8. « Effacer de cet appareil »: the test in progress goes too, and it is said before; signed in again, everything is there.
  await toMe(pc);
  await press(pc, 'Enregistrer maintenant');
  await saved(pc, 'avant d\'effacer, connaissances');
  await press(pc, 'Se déconnecter');
  await press(pc, 'Effacer aussi de cet appareil');
  await pc.locator('[data-tests-lost]').waitFor({ timeout: 5000 }).catch(() => undefined);
  const lost = clean1(await pc.locator('[data-tests-lost]').textContent().catch(() => ''));
  check(lost === 'Ton test en cours sur « Algèbre : calcul, équations et inéquations » (1 réponse) n\'est pas en ligne : il sera perdu. Pour le garder, annule et finis d\'abord son chapitre.', `avant d'effacer : « ${lost} »`);
  await shoot(pc, 'connaissances-effacer-ordinateur');
  await auditText(pc, 'effacer, test en cours');
  await press(pc, 'Effacer et se déconnecter');
  await pc.waitForFunction(() => document.querySelector('.qa-account')?.getAttribute('data-account') === 'aucun', null, { timeout: 20_000 });
  await wait(500);
  const left = await kv(pc, null);
  check((await deviceLog(pc)).length === 0 && left.every((key) => key === 'theme'), 'effacé de l\'appareil : ni journal, ni place, ni test en cours', left.join(' '));
  await signIn(pc, mine.email, mine.password);
  await saved(pc, 'connaissances, retour');
  await same2('ordinateur effacé puis reconnecté');
  ok(`journal : ${Object.entries(kinds(await deviceLog(pc))).map(([k, n]) => `${n} ${k}`).join(', ')}`);
  await pcContext.close();
  await phoneContext.close();
  await admin(`/auth/v1/admin/users/${await userId(mine.email)}`, { method: 'DELETE' });
}

/** Small phone with the keyboard open, keyboard only, no trace in the caches of the service worker. */
async function ecrans() {
  const { pc, phone } = world;
  const small = await open(await device('phone', { small: { width: 360, height: 640 } }), '#/moi', 'petit téléphone');
  await account(small).waitFor();
  await shoot(small, 'compte-aucun-telephone-360');
  await press(small, 'Créer mon compte');
  await small.setViewportSize({ width: 360, height: 360 });                    // the keyboard takes the rest
  for (const name of ['email', 'mot_de_passe', 'code']) {
    const field = account(small).locator(`[name="${name}"]`);
    await field.focus();
    await field.evaluate((node) => node.scrollIntoView({ block: 'nearest' }));
    await settle(small);
    const seen = await field.evaluate((node) => {
      const r = node.getBoundingClientRect();
      const top = document.elementFromPoint(r.left + 20, r.top + r.height / 2);
      const label = document.querySelector(`label[for="${node.id}"]`).getBoundingClientRect();
      return { free: top === node, inside: r.top >= 0 && r.bottom <= innerHeight, label: label.top >= 0, size: parseFloat(getComputedStyle(node).fontSize) };
    });
    check(seen.free && seen.inside && seen.label, `360 × 360 : champ « ${name} » et son étiquette visibles`, JSON.stringify(seen));
    check(seen.size >= 16, `champ « ${name} » : pas d'agrandissement forcé sur iPhone (${seen.size} px)`);
  }
  await shoot(small, 'creation-telephone-360-clavier');
  const auto = await account(small).locator('form input').evaluateAll((nodes) => nodes.map((n) => [n.name, n.type, n.autocomplete, document.querySelector(`label[for="${n.id}"]`)?.textContent]));
  check(JSON.stringify(auto) === JSON.stringify([['email', 'email', 'email', 'Adresse e-mail'], ['mot_de_passe', 'password', 'new-password', 'Mot de passe'], ['code', 'text', 'off', 'Code d\'activation']]), 'champs : étiquettes, types et remplissage automatique', JSON.stringify(auto));
  await fill(small, { password: 'mots visibles' });
  await account(small).getByRole('button', { name: 'Afficher le mot de passe' }).click();
  check(await account(small).locator('[name="mot_de_passe"]').getAttribute('type') === 'text', 'mot de passe affiché à la demande');
  await checkOverflow(small, 'création à 360 px');
  await send(small);
  await refused(small, 'Cette adresse e-mail n\'est pas complète.', 'petit téléphone, adresse vide');
  await small.setViewportSize({ width: 360, height: 640 });
  await press(small, 'J\'ai déjà un compte');
  check(await account(small).locator('[name="mot_de_passe"]').getAttribute('autocomplete') === 'current-password', 'connexion : mot de passe actuel proposé par le téléphone');
  await small.context().close();

  // The line of the home screen closes for good.
  const closed = await open(await device('phone'), '#/', 'ligne refermée');
  await firstOpen(closed);
  await closed.locator('.qa-hero a.qa-btn-primary').click();
  await closed.waitForSelector('.qa-stage article.qa-card');
  await play(closed, 2);
  await closed.goto(`${BASE}#/`);
  await closed.locator('[data-account="aucun"]').waitFor();
  await closed.locator('[data-account="aucun"]').evaluate((node) => node.scrollIntoView({ block: 'center' }));
  await shoot(closed, 'accueil-sans-compte-telephone');
  await closed.getByRole('button', { name: 'Ne plus afficher ce message' }).click();
  await closed.reload();
  await closed.waitForSelector('.qa-hero');
  await settle(closed);
  check(await closed.locator('[data-account]').count() === 0, 'ligne de l\'accueil refermée : elle ne revient pas');
  await closed.context().close();

  for (const [page, where] of [[pc, 'ordinateur'], [phone, 'téléphone']]) {
    const found = await page.evaluate(async (gate) => {
      const out = { worker: navigator.serviceWorker?.controller !== null, caches: 0, bad: [] };
      for (const name of await caches.keys()) for (const request of await (await caches.open(name)).keys()) {
        out.caches += 1;
        if (request.url.startsWith(gate) || /\/(auth|rest|functions)\/v1\//.test(request.url)) out.bad.push(request.url);
      }
      return out;
    }, GATE);
    check(found.worker && found.caches > 0 && found.bad.length === 0, `${where} : ${found.caches} fichiers gardés pour le hors-ligne, aucun échange du compte`, JSON.stringify(found));
  }
  await toMe(phone);
  await saved(phone, 'capture finale');
  await shoot(phone, 'compte-connecte-telephone-final');
}

const STEPS = { deuxAppareils, formulaires, horsLigne, pannes, deuxOnglets, sessions, sansPlace, autreCompte, promesses, ecrans, connaissances };

const TYPES = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', woff2: 'font/woff2', png: 'image/png', webmanifest: 'application/manifest+json' };
/** The built app, as plain files. */
const web = http.createServer((request, response) => {
  const name = decodeURIComponent(new URL(request.url, BASE).pathname).replace(/\/$/, '/index.html');
  const file = path.join(DIST, name);
  if (!file.startsWith(DIST) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { response.writeHead(404); response.end(); return; }
  response.writeHead(200, { 'content-type': TYPES[file.split('.').pop()] ?? 'application/octet-stream', 'cache-control': 'no-cache' });
  fs.createReadStream(file).pipe(response);
});

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  const children = [];
  const start = (command, args, options) => { const child = spawn(command, args, { stdio: 'ignore', ...options }); children.push(child); return child; };
  try {
    if (!process.argv.includes('--no-build')) {
      execFileSync('npx', ['vite', 'build', '--outDir', DIST, '--emptyOutDir'], {
        cwd: APP, stdio: 'ignore', env: { ...process.env, VITE_QA_CLOUD_URL: GATE, VITE_QA_CLOUD_KEY: KEYS.anon },
      });
    }
    start('node', ['passerelle.mjs'], { cwd: PILE, env: { ...process.env, PORT: String(GATE_PORT) } });
    await new Promise((resolve, reject) => { web.once('error', reject).listen(WEB_PORT, resolve); });
    for (const url of [`${GATE}/auth/v1/health`, BASE]) {
      let up = false;
      for (let k = 0; k < 50 && !up; k += 1) { up = await fetch(url).then((r) => r.ok).catch(() => false); if (!up) await wait(200); }
      if (!up) throw new Error(`rien ne répond à ${url}`);
    }
    await clean();
    const { createServer } = await import('vite');
    const vite = await createServer({ root: APP, configFile: false, logLevel: 'error', server: { middlewareMode: true, hmr: false, ws: false }, appType: 'custom', optimizeDeps: { noDiscovery: true } });
    derive = { ...await vite.ssrLoadModule('/src/store/learner.ts'), ...await vite.ssrLoadModule('/src/store/derive.ts') };
    browser = await playwright.chromium.launch();
    for (const [name, step] of Object.entries(STEPS)) {
      // The first one opens the account of the others; « connaissances » has its own.
      if (ONLY.length > 0 && !ONLY.includes(name) && (name !== 'deuxAppareils' || ONLY.every((one) => one === 'connaissances'))) continue;
      console.log(`\n${name}`);
      const began = Date.now();
      try { await step(); } catch (error) { fail(`${name} interrompu : ${error.message.replace(/\u001b\[\d+m/g, '').split('\n').slice(0, 14).join(' ')}`); }
      await fault('ok');
      console.log(`  (${Math.round((Date.now() - began) / 1000)} s)`);
    }
    await vite.close();
  } finally {
    for (const context of contexts) await context.close().catch(() => undefined);
    await browser?.close();
    await clean().catch(() => undefined);
    for (const child of children) child.kill();
    web.close();
    web.closeAllConnections();
  }
  console.log(`\n${failures.length ? `${failures.length} échec(s)` : 'aucun échec'} ; captures dans ${OUT}`);
  process.exitCode = failures.length ? 1 : 0;
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
