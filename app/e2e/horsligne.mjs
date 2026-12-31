#!/usr/bin/env node
// A long time without the site, in a real browser (Playwright, Chromium): the courses kept on the device
// (docs/quant_academy/V2.md §5.2), on a phone (360 × 740, touch, light) and a desktop (1 280 × 800, dark).
//
//   depart        one visit online, with an account; every file on the device with the right fingerprint, no lesson
//                 opened. Then the site and the account never answer: the app opens fast, a lesson, a practice and a
//                 quiz never opened, every figure in both themes; every spreadsheet file, never opened either, is saved
//                 with the very bytes of the site. A week of work on a clock moved forward, under a
//                 network that hangs, is cut, answers with pages, or is not there. Back online: not one answer is lost,
//                 and no file is downloaded twice
//   coupure       the network is cut in the middle of the download, the app closed and opened again: only the rest comes
//   ouverture     a lesson is opened in the middle of the first download: its spreadsheet files do not wait for the other
//                 courses, and are saved once the network is cut
//   mise-a-jour   a chapter is published again, and a spreadsheet file corrected: only what changed is downloaded; the app
//                 goes on with its version, then opens the new one without the network once it is updated; the former
//                 files are removed
//   place         the device is nearly full: said, nothing broken, answers still written; then the button
//   blocage       a page (200), a sign-in page elsewhere (redirect), a server down, a request that never ends, for a
//                 course that is here, for one that is not (a spreadsheet file too, its button touched before the network
//                 has answered: nothing false is saved), and for a new version of the app, also cut in the middle of it
//   economie      data saver: nothing without the button; from the Wi-Fi to the mobile network in the middle: it stops there
//   perte         one answer in ten is lost, and one file is wrong on the site: everything else comes in one go
//   installation  one file of the app does not come at first: the courses come all the same, the app is tried again by itself
//   nouveau       a chapter is added: « Vérifier maintenant » brings it with the version of the app that shows it, or says
//                 that this version is missing
//   fenetres      two windows: one updates the app, the other one was in a quiz; nothing goes blank
//   ancienne      the app before this one had kept some courses: they open without the network, before anything else
//   muet          every course published again, and nobody answers any more: the former versions open, without waiting each time
//
//   cd app && npm run build is not needed: the script builds the app against its own account service.
//   node e2e/horsligne.mjs [--only depart,place] [--device phone|desktop] [--port 5400] [--port-compte 5401]
//                          [--out <dossier des captures>] [--dist <dossier>] [--no-build] [--axe <axe.min.js>]
//
// The site and the account are served by this script: nothing leaves the machine. Exit code 1 when a check fails.

import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import zlib from 'node:zlib';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import {
  VIEWPORTS, failures, fail, auditText, checkOverflow, clickPrimary, settle, fillParts, answerQuestion, currentCard, playCard, waitForChange,
} from './parcours.mjs';
import { checkFile } from './gestes.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const PORT = Number(arg('port', '5400'));
const CLOUD_PORT = Number(arg('port-compte', '5401'));
const BASE = `http://localhost:${PORT}/`;
const CLOUD = `http://localhost:${CLOUD_PORT}`;
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'horsligne')));
const DIST = path.resolve(arg('dist', path.join(APP, 'test-results', 'horsligne-dist')));
const ONLY = arg('only', '').split(',').filter(Boolean);
const DEVICE = arg('device', '');
const AXE = arg('axe', '');

const ok = (text) => console.log(`  ok     ${text}`);
const check = (good, text, seen = '') => { (good ? ok(text) : fail(`${text}${seen === '' ? '' : ` : ${seen}`}`)); return good; };
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function until(what, ms) {
  for (const end = Date.now() + ms; Date.now() < end; await wait(300)) if (await what()) return true;
  return false;
}
const print = (bytes) => createHash('sha256').update(bytes).digest('hex').slice(0, 16);
const clean = (text) => (text ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();

// ---- the site: app/dist, and all the ways it fails ------------------------------------------------------------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2', '.png': 'image/png', '.webmanifest': 'application/manifest+json', '.csv': 'text/csv; charset=utf-8',
  '.bin': 'application/octet-stream',
  '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
};
const BLOCKED = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Accès bloqué</title></head><body>Ce site est bloqué.</body></html>';
const isContent = (rel) => /^content\/(?:(?:chapters|figures|classeurs)\/|moteur\/.+\.bin$)/.test(rel);

/** `mode`: ok, hang (never answers), cut (closes the connection), half (closes it in the middle of the file), page (a page
 * with 200), redirect (a sign-in page on another address), down (502), 404. `left`: content files given before `then` becomes
 * the mode. `rule`: the mode of one file, whatever happens to the others. `overlay`: the files published since (null: removed). `delay`: ms
 * before the answer for a course, whatever it is. */
const site = { mode: 'ok', left: Infinity, then: 'cut', rule: null, overlay: new Map(), log: [], delay: 0 };
const zipped = new Map();
const hung = new Set();

function read(rel) {
  if (site.overlay.has(rel)) return site.overlay.get(rel);
  const file = path.join(DIST, rel);
  return file.startsWith(DIST) && fs.existsSync(file) && !fs.statSync(file).isDirectory() ? fs.readFileSync(file) : null;
}

const web = http.createServer(async (req, res) => {
  let rel = decodeURIComponent(new URL(req.url, BASE).pathname).slice(1);
  if (rel === '' || rel.endsWith('/')) rel += 'index.html';
  if (isContent(rel) && site.mode === 'ok') {
    if (site.left <= 0) site.mode = site.then;
    site.left -= 1;
  }
  const mode = site.rule?.(rel) ?? site.mode;
  site.log.push({ rel, mode, search: new URL(req.url, BASE).search });
  if (mode === 'hang') { hung.add(req.socket); return; }                        // the socket stays open, without a word
  if (mode === 'cut') { req.socket.destroy(); return; }
  if (site.delay > 0 && isContent(rel)) await wait(site.delay);
  if (mode === 'down') { res.writeHead(502, { 'Content-Type': 'text/html' }).end('Bad gateway'); return; }
  if (mode === 'page') { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }).end(BLOCKED); return; }
  if (mode === 'redirect') { res.writeHead(307, { Location: `${CLOUD}/connexion`, 'Cache-Control': 'no-store' }).end(); return; }
  const data = mode === '404' ? null : read(rel);
  if (data === null) { res.writeHead(404).end(); return; }
  if (mode === 'half') {
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(rel)], 'Content-Length': data.length });
    res.write(data.subarray(0, data.length >> 1), () => req.socket.destroy());
    return;
  }
  const type = TYPES[path.extname(rel)] ?? 'application/octet-stream';
  const tag = `"${print(data)}"`;
  // For every file, as the host answers when it is told nothing: a longer life for assets/ would hide what the app itself keeps.
  const headers = { 'Content-Type': type, ETag: tag, 'Cache-Control': 'public, max-age=0, must-revalidate' };
  if (req.headers['if-none-match'] === tag) { res.writeHead(304, headers).end(); return; }
  if (!/json|javascript|css|html|svg|csv/.test(type)) { res.writeHead(200, headers).end(data); return; }
  if (!zipped.has(tag)) zipped.set(tag, zlib.gzipSync(data, { level: 6 }));
  res.writeHead(200, { ...headers, 'Content-Encoding': 'gzip' }).end(zipped.get(tag));
});
const files = () => site.log.filter(({ rel }) => isContent(rel)).map(({ rel }) => rel.slice('content/'.length));
const list = () => JSON.parse(read('content/fichiers.json').toString());
/** Every file a list names: the app keeps them all. */
const named = (listed = list()) => ({ ...listed.fichiers, ...listed.classeurs, ...listed.moteur?.fichiers, ...listed.moteur?.outils?.fichiers });
function network(mode, account = mode) {
  Object.assign(site, { mode, left: Infinity });
  cloud.mode = account;
  for (const socket of hung) socket.destroy();                                   // a real network ends by saying they are dead
  hung.clear();
}

/** Publishes the site again with these files changed (or the manifest; null: removed): the list, and a service worker that knows
 * both, as a build does. */
function publish(changes) {
  const listed = list();
  for (const [rel, text] of Object.entries(changes)) {
    const bytes = text === null ? null : Buffer.from(text);
    const files = rel.startsWith('classeurs/') ? listed.classeurs : listed.fichiers;
    site.overlay.set(`content/${rel}`, bytes);
    if (bytes === null) delete files[rel];
    else if (isContent(`content/${rel}`)) files[rel] = [print(bytes), bytes.length, zlib.gzipSync(bytes, { level: 6 }).length];
  }
  listed.version = print(JSON.stringify(named(listed)));
  site.overlay.set('content/fichiers.json', Buffer.from(JSON.stringify(listed)));
  let worker = read('sw.js').toString();
  for (const rel of ['content/fichiers.json', 'content/manifest.json']) {
    const entry = new RegExp(`\\{url:"${rel}",revision:"[0-9a-f]+",integrity:"[^"]+"\\}`);
    if (!entry.test(worker)) throw new Error(`${rel} absent du service worker`);
    worker = worker.replace(entry, `{url:"${rel}",revision:"${createHash('md5').update(read(rel)).digest('hex')}",integrity:"${integrity(read(rel))}"}`);
  }
  site.overlay.set('sw.js', Buffer.from(worker));
}
const integrity = (bytes) => `sha256-${createHash('sha256').update(bytes).digest('base64')}`;

/** Publishes the app again as after a change in its code: every script and style has another name, the former ones are gone. */
function publishApp() {
  const names = fs.readdirSync(path.join(DIST, 'assets')).filter((name) => /\.(?:js|css)$/.test(name));
  const other = (text) => text.replace(/[\w.-]+-[\w-]{8}\.(?:js|css)/g, (name) => (names.includes(name) ? name.replace(/\.(\w+)$/, 'v2.$1') : name));
  for (const name of names) {
    site.overlay.set(`assets/${other(name)}`, Buffer.from(other(read(`assets/${name}`).toString())));
    site.overlay.set(`assets/${name}`, null);
  }
  const page = Buffer.from(other(read('index.html').toString()).replace('<html ', '<html data-essai="v2" '));
  site.overlay.set('index.html', page);
  site.overlay.set('sw.js', Buffer.from(other(read('sw.js').toString())
    .replace(/\{url:"index\.html",revision:"[^"]+"/, `{url:"index.html",revision:"${print(page)}"`)
    .replace(/\{url:"(assets\/[^"]+v2\.(?:js|css))",revision:null,integrity:"[^"]+"\}/g, (_, rel) => `{url:"${rel}",revision:null,integrity:"${integrity(read(rel))}"}`)));
}

// ---- the account service, in memory (the rules of app/supabase/schema.sql that matter here) ----------------------------

const cloud = { mode: 'ok', rows: [], seq: 0, password: `mots ${print(String(process.pid))}` };
const accountServer = http.createServer(async (req, res) => {
  const url = new URL(req.url, CLOUD);
  const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*, authorization, apikey, content-type, prefer, x-client-info, x-supabase-api-version', 'Access-Control-Allow-Methods': '*', 'Access-Control-Expose-Headers': '*' };
  const json = (status, body, more = {}) => res.writeHead(status, { ...cors, 'Content-Type': 'application/json', ...more }).end(req.method === 'HEAD' ? undefined : JSON.stringify(body));
  if (url.pathname === '/connexion') { res.writeHead(200, { ...cors, 'Content-Type': 'text/html' }).end('<!doctype html><title>Connexion</title>'); return; }
  if (cloud.mode === 'hang') { hung.add(req.socket); return; }
  if (cloud.mode === 'cut') { req.socket.destroy(); return; }
  if (cloud.mode === 'down') { json(503, { message: 'panne' }); return; }
  if (cloud.mode === 'page' || cloud.mode === 'redirect') { res.writeHead(200, { ...cors, 'Content-Type': 'text/html; charset=utf-8' }).end(BLOCKED); return; }     // the worst one: any site may read it
  if (req.method === 'OPTIONS') { res.writeHead(204, cors).end(); return; }
  let body = '';
  for await (const piece of req) body += piece;
  body = body === '' ? null : JSON.parse(body);
  if (url.pathname === '/auth/v1/token') {
    if (url.searchParams.get('grant_type') === 'password' && body.password !== cloud.password) { json(400, { error_code: 'invalid_credentials', msg: 'non' }); return; }
    json(200, { access_token: 'jeton', refresh_token: 'suite', token_type: 'bearer', expires_in: 3600, expires_at: Math.floor(Date.now() / 1000) + 3600,
      user: { id: 'essai', email: 'essai@example.com', aud: 'authenticated', app_metadata: {}, user_metadata: {}, created_at: '' } });
    return;
  }
  if (url.pathname !== '/rest/v1/qa_events') { json(404, {}); return; }
  if (req.headers.authorization !== 'Bearer jeton') { json(401, { code: 'PGRST301' }); return; }
  if (req.method === 'POST') {
    const before = cloud.rows.length;
    for (const event of body) if (!cloud.rows.some((row) => row.event_id === event.event_id)) cloud.rows.push({ ...event, seq: cloud.seq += 1 });
    json(201, cloud.rows.slice(before).map(({ seq }) => ({ seq })));
    return;
  }
  const filter = url.searchParams.get('seq') ?? '';
  const wanted = filter.startsWith('in.') ? new Set(filter.slice(4, -1).split(',').map(Number)) : null;
  const rows = cloud.rows.filter((row) => (wanted ? wanted.has(row.seq) : row.seq > Number(filter.replace('gt.', '') || 0)));
  const page = rows.slice(0, Math.min(1000, Number(url.searchParams.get('limit') ?? 1000)));
  json(200, page, { 'Content-Range': `${page.length > 0 ? `0-${page.length - 1}` : '*'}/${rows.length}` });
});

// ---- the device ------------------------------------------------------------------------------------------------------

const DEVICES = {
  phone: { ...VIEWPORTS.phone, viewport: { width: 360, height: 740 }, colorScheme: 'light' },
  desktop: { ...VIEWPORTS.desktop, colorScheme: 'dark' },
};
const START = new Date('2026-12-28T09:00:00+01:00');
let expected = false;                                                             // the step breaks the app on purpose
let browser;
let shots = 0;
let audited = 0;

async function device(name, { quota = null, saver = false, link = null, boast = false } = {}) {
  Object.assign(site, { mode: 'ok', left: Infinity, then: 'cut', rule: null, log: [], delay: 0 });
  site.overlay.clear();
  Object.assign(cloud, { mode: 'ok', rows: [] });
  const context = await browser.newContext({ ...DEVICES[name], locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  if (saver) await context.addInitScript(() => { Object.defineProperty(navigator, 'connection', { value: { saveData: true, effectiveType: '4g' } }); });
  if (link !== null) {
    await context.addInitScript((given) => {
      window.essaiLink = Object.assign(new EventTarget(), given);
      Object.defineProperty(navigator, 'connection', { value: window.essaiLink });
    }, link);
  }
  if (boast) {                                                                    // a browser that announces room there is not, as they all do
    await context.addInitScript(() => {
      const real = navigator.storage.estimate.bind(navigator.storage);
      navigator.storage.estimate = async () => ({ usage: (await real()).usage, quota: 1e10 });
    });
  }
  return { name, context, page: await tab(name, context, START, quota) };
}

async function tab(name, context, now, quota = null) {
  const page = await context.newPage();
  await page.clock.install({ time: now });
  if (quota !== null) await setQuota(page, quota);
  page.on('console', (m) => {
    if (m.type() !== 'error' && m.type() !== 'warning') return;
    if (/Failed to load resource|ERR_|integrity|Failed to find a valid digest/.test(m.text())) return;          // the network this script breaks, seen by the browser
    if (/fetching the script|A bad HTTP response|unsupported MIME type|redirect/.test(m.text())) return;           // the same for sw.js
    if (/CORS policy/.test(m.text()) || expected) return;
    fail(`${name} : console ${m.type()} « ${m.text()} »`);
  });
  page.on('pageerror', (e) => { if (!expected) fail(`${name} : erreur JavaScript « ${e.message} »`); });
  return page;
}
async function setQuota(page, quotaSize) {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Storage.overrideQuotaForOrigin', { origin: BASE.slice(0, -1), ...(quotaSize === null ? {} : { quotaSize }) });
  return cdp;                                                                   // the limit goes with this session
}

async function shoot(page, name) {
  shots += 1;
  await settle(page);
  await page.screenshot({ path: path.join(OUT, `${String(shots).padStart(2, '0')}-${name}.png`) });
}
async function audit(page, where) {
  await auditText(page, where);
  await checkOverflow(page, where);
  if (await page.locator('.qa-main .qa-btn-primary:visible').count() > 1) fail(`${where} : plus d'un bouton principal`);
  const small = await page.evaluate(() => [...document.querySelectorAll('.qa-courses button')].map((b) => b.getBoundingClientRect().height).filter((h) => h < 43.5));
  if (small.length) fail(`${where} : cible trop petite (${small.join(', ')} px)`);
  if (!AXE) return;
  if (!(await page.evaluate(() => typeof window.axe !== 'undefined'))) await page.addScriptTag({ path: path.resolve(AXE) });
  const found = await page.evaluate(async () => (await window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'] }))
    .violations.map((v) => `${v.id} : ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  audited += 1;
  for (const v of found) fail(`${where} : accessibilité, ${v}`);
}

const card = (page) => page.locator('.qa-courses');
const said = async (page) => clean(await card(page).textContent()).replace(/^Cours sur cet appareil/, '');
async function me(page) {
  await page.goto(`${BASE}#/moi`);
  await card(page).locator('.qa-courses-state').waitFor();
}
async function reach(page, state, where, ms = 60_000) {
  // `ms` without anything moving, not `ms` in all: a hundred chapters take a while to arrive on a busy machine.
  let good = false, before = null;
  for (let turn = 0; turn < 6 && !good; turn += 1) {
    good = await page.waitForFunction((s) => document.querySelector('.qa-courses')?.getAttribute('data-courses') === s, state, { timeout: ms }).then(() => true).catch(() => false);
    const now = good ? null : await said(page);
    if (now === before) break;
    before = now;
  }
  if (!good) fail(`${where} : l'état « ${state} » n'arrive pas (« ${await said(page)} »)`);
  return good;
}
async function trouble(page, kind, where, ms = 60_000) {
  const good = await page.waitForFunction((k) => {
    const one = document.querySelector('.qa-courses');
    return one?.getAttribute('data-trouble') === k && one.getAttribute('data-courses') !== 'arrive' && one.querySelector('button[aria-disabled="true"]') === null;
  }, kind, { timeout: ms }).then(() => true).catch(() => false);
  if (!good) fail(`${where} : la raison « ${kind} » n'arrive pas (« ${await said(page)} »)`);
  return good;
}
/** Time goes by, nobody touches anything: the clock goes forward until `done` (a state of « Moi »), for `ms` at most. Not while
 * the app waits for an answer of the site: it comes in real time, and twenty seconds of a clock moved forward would give it up. */
async function goesBy(page, ms, done) {
  for (let gone = 0; gone < ms;) {
    const [state, busy] = await page.evaluate(() => {
      const one = document.querySelector('.qa-courses');
      return [one?.getAttribute('data-courses'), one?.querySelector('button[aria-disabled="true"]') != null];
    });
    if (state === done) return;
    if (!busy) {
      await page.clock.runFor(10_000);
      gone += 10_000;
    }
    await wait(250);
  }
}
const press = (page, name) => card(page).getByRole('button', { name, exact: true }).click();
async function firstOpening(page) {
  await page.goto(`${BASE}#/`);
  await page.locator('.qa-goal', { hasText: '25 h' }).click();
  await page.waitForSelector('.qa-hero');
}

/** What the device keeps: the fingerprint of the real bytes of each entry, next to the one in its address. */
const kept = (page) => page.evaluate(async () => {
  if (!await caches.has('qa-cours')) return [];
  const cache = await caches.open('qa-cours');
  const out = [];
  for (const request of await cache.keys()) {
    const [address, listed] = request.url.split('?e=');
    if (listed === undefined) continue;
    const response = await cache.match(request);
    if (response === undefined) continue;                                         // the app has just removed it: no longer kept
    const body = await response.blob();
    const zipped = response.headers.get('x-qa-gzip') !== null || address.includes('/content/moteur/');   // a slice of Python is kept as it came
    const bytes = await (!zipped ? new Response(body) : new Response(body.stream().pipeThrough(new DecompressionStream('gzip')))).arrayBuffer();
    const digest = [...new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
    out.push({ path: address.slice(address.indexOf('/content/') + 9), listed, digest, size: body.size });
  }
  return out;
});
const right = (entries) => entries.every((e) => e.listed === e.digest);
const complete = (entries, listed = list()) => Object.entries(named(listed)).every(([rel, [e]]) => entries.some((k) => k.path === rel && k.digest === e));

const deviceLog = (page) => page.evaluate(() => new Promise((resolve, reject) => {
  const open = indexedDB.open('quant-academy-v2');
  open.onerror = () => reject(open.error);
  open.onsuccess = () => {
    const ask = open.result.transaction('events').objectStore('events').getAll();
    ask.onsuccess = () => { open.result.close(); resolve(ask.result); };
  };
}));
const sorted = (value) => (Array.isArray(value) ? value.map(sorted) : value !== null && typeof value === 'object'
  ? Object.fromEntries(Object.entries(value).sort(([a], [b]) => (a < b ? -1 : 1)).map(([k, v]) => [k, sorted(v)])) : value);
const canonical = (events) => events.map(({ user_id: _u, seq: _s, ...event }) => JSON.stringify(sorted(event))).sort();
const accountWords = async (page) => clean(await page.locator('.qa-account .qa-account-state').first().textContent().catch(() => ''));

const chapterFile = (id, kind = '') => JSON.parse(read(`content/chapters/${id}${kind}.json`).toString());

/** Opens an address of the app and says how long the screen took. */
async function timed(page, hash, selector, limit, where) {
  const began = Date.now();
  await page.goto(BASE + hash);
  const good = await page.waitForSelector(selector, { timeout: 15_000 }).then(() => true).catch(() => false);
  const ms = Date.now() - began;
  check(good && ms < limit, `${where} : ouvert en ${ms} ms`, good ? `plus de ${limit} ms` : clean(await page.locator('body').textContent()).slice(0, 200));
}
/** The same, when the app gives the network some time first: its clock is moved forward, `limit` ms of it at most. */
async function timedClock(page, hash, selector, limit, where) {
  await page.goto(BASE + hash);
  let ms = 0;
  for (; ms < 25_000 && await page.locator(selector).count() === 0; ms += 250) {
    await page.clock.runFor(250);
    await wait(40);
  }
  check(ms > 0 && ms <= limit, `${where} : ouvert après ${ms} ms`, clean(await page.locator('body').textContent()).slice(0, 200));
}
/** A new opening of the app: a page of its own, as after closing it. */
async function reopen(it, now, quota = null) {
  const before = it.page;
  it.page = quota === null ? null : await tab(it.name, it.context, now, quota);   // the limit goes with the last page that asked for it
  await before.close();
  it.page ??= await tab(it.name, it.context, now);
}
const hide = (page) => page.evaluate(() => {                                       // the phone is put down
  Object.defineProperty(document, 'visibilityState', { value: 'hidden', configurable: true });
  document.dispatchEvent(new Event('visibilitychange'));
});
const waiting = (page) => until(() => page.evaluate(async () => (await navigator.serviceWorker.getRegistration())?.waiting != null), 40_000);
/** The version now waiting takes the place of the one on screen, while nobody looks at « Aujourd'hui ». */
async function applyUpdate(page) {
  const reloaded = page.waitForEvent('load', { timeout: 15_000 }).then(() => true).catch(() => false);
  await hide(page);
  return reloaded;
}

/** Answers cards of the open lesson. */
async function play(page, n) {
  const content = chapterFile(await page.evaluate(() => location.hash.split('/')[2]));
  let here = await currentCard(page);
  for (let k = 0; k < n; k += 1) {
    const before = here;
    if (here.slot === 'section_end') await clickPrimary(page);
    else await playCard(page, content, here, {}, async () => undefined);
    here = await waitForChange(page, before);
  }
}
async function quiz(page, id) {
  const { questions, n_questions } = chapterFile(id, '.quiz');
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn').nth(6).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  let last = '';
  for (let k = 0; k < n_questions; k += 1) {
    await page.waitForFunction((seen) => (document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') ?? seen) !== seen, last, { timeout: 6000 });
    last = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
    await fillParts(page, questions[last], 'right', 'default');
    await page.locator('[data-primary="true"]').last().click();
    await page.waitForTimeout(80);
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
}
async function putKv(page, key, value) {
  await page.evaluate(([k, v]) => new Promise((resolve) => {
    const open = indexedDB.open('quant-academy-v2');
    open.onsuccess = () => {
      const tx = open.result.transaction('kv', 'readwrite');
      tx.objectStore('kv').put({ key: k, value: v });
      tx.oncomplete = () => { open.result.close(); resolve(); };
    };
  }), [key, value]);
}
/** The cards that offer a spreadsheet file: { id, chapter, ref, fichier, corrige }. */
const sheetCards = () => Object.keys(list().fichiers).filter((rel) => /^chapters\/[^.]+\.[^.]+\.json$/.test(rel))
  .flatMap((rel) => { const content = JSON.parse(read(`content/${rel}`)); return content.sections.flatMap(({ cards }) => cards.filter((one) => one.fichier).map((one) => ({ ...one, chapter: content }))); });
/** One of these files, really saved by the browser: its name and its bytes, or what the screen says instead. */
async function save(page, file, bytes = read(`content/${file.chemin}`)) {
  const link = page.locator(`[data-file="${file.nom}"] [data-action="telecharger"]`);
  let ready = '';
  await checkFile(page, file, (why) => { ready = why; });
  if (ready !== '') return `${ready} (« ${clean(await page.locator(`[data-file="${file.nom}"] [role="alert"]`).textContent({ timeout: 500 }).catch(() => ''))} »)`;
  const [saved] = await Promise.all([page.waitForEvent('download', { timeout: 8000 }), link.click()]);
  const got = fs.readFileSync(await saved.path());
  return saved.suggestedFilename() === file.nom && got.equals(bytes) ? '' : `${saved.suggestedFilename()}, ${got.length} octets au lieu de ${bytes.length}`;
}
/** Touches the button before the network has answered for the file: nothing is saved, nothing is promised, the app stays. */
async function touchEarly(page, file, where) {
  const downloads = [];
  const hear = (download) => downloads.push(download);
  page.on('download', hear);
  const link = page.locator(`[data-file="${file.nom}"] [data-action="telecharger"]`);
  await link.waitFor();
  await wait(400);
  const label = clean(await link.textContent());
  const box = await link.boundingBox();
  await page.mouse.click(box.x + box.width / 2, box.y + box.height / 2);
  await wait(1500);
  const promised = clean(await page.locator(`[data-file="${file.nom}"] .qa-file-said`).textContent({ timeout: 1000 }).catch(() => 'l\'app n\'est plus à l\'écran'));
  const got = [];
  for (const download of downloads) got.push(`« ${download.suggestedFilename()} » commence par « ${fs.readFileSync(await download.path().catch(() => '/dev/null')).toString().slice(0, 15)} »`);
  page.off('download', hear);
  check(label === 'Un instant…' && downloads.length === 0 && promised === '' && page.url().startsWith(BASE),
    `${where}, bouton « ${label} » touché avant la réponse : rien d'enregistré, rien de promis`, `${got.join(', ')} ; ${promised} ; ${page.url()}`);
}
/** Every spreadsheet file of the courses, the finished ones included (offered once the question is closed). */
async function saveSheets(page, where) {
  const [seen, wrong] = [new Set(), []];
  const take = async (file) => {
    seen.add(file.chemin);
    const problem = await save(page, file);
    if (problem !== '') wrong.push(`${file.nom} : ${problem}`);
  };
  for (const one of sheetCards()) {
    if (wrong.length > 3) break;                                                  // the first ones say it all
    await page.goto(`${BASE}#/travaux/${one.id}`);
    await take(one.fichier);
    if (!one.corrige) continue;
    await answerQuestion(page, one.chapter.questions[one.ref], 'right', async () => undefined, one.ref);
    await take(one.corrige);
  }
  const total = Object.keys(named()).filter((rel) => rel.startsWith('classeurs/')).length;
  check(total > 0 && wrong.length === 0 && seen.size === total, `${where} : ${seen.size} fichiers de tableur enregistrés, au bon nom, octets identiques à ceux du site`, wrong.join(' ; ') || `${seen.size} sur ${total}`);
}
/** Every figure of the lesson is drawn, card by card, in this theme. The address of each one. */
async function figures(page, id, where) {
  const cards = chapterFile(id).sections.flatMap((section) => section.cards).filter((one) => one.figure);
  const drawn = [];
  for (const one of cards) {
    await page.goto(`${BASE}#/`);
    await page.waitForSelector('.qa-hero');
    await putKv(page, `pos:${id}`, { key: one.id, section: 0, index: 0, sections: 1, cards: 1, section_title: '', edition: chapterFile(id).edition, ts: '' });
    await page.goto(`${BASE}#/lecon/${id}`);
    const image = page.locator('.qa-figure-open img').first();
    await image.waitFor({ timeout: 6000 }).catch(() => undefined);
    await image.scrollIntoViewIfNeeded({ timeout: 1000 }).catch(() => undefined);
    await page.waitForFunction(() => { const img = document.querySelector('.qa-figure-open img'); return img !== null && img.complete; }, null, { timeout: 6000 }).catch(() => undefined);
    drawn.push(await image.evaluate((img) => ({ src: img.getAttribute('src'), good: img.complete && img.naturalWidth > 0 }), null, { timeout: 1000 }).catch(() => ({ src: '', good: false })));
  }
  if (!drawn.every(({ good }) => good)) await shoot(page, 'figure-absente');
  check(drawn.length > 0 && drawn.every(({ good }) => good), `${where} : ${drawn.length} dessinées`, JSON.stringify(drawn));
  return drawn.map(({ src }) => src);
}
/** What the account says once the exchange in progress is over, or given up. */
async function accountSettled(page) {
  let words = await accountWords(page);
  for (let k = 0; k < 12 && /en cours/.test(words); k += 1) {
    await page.clock.runFor(5000);
    await wait(250);
    words = await accountWords(page);
  }
  return words;
}

// ---- steps ---------------------------------------------------------------------------------------------------------------

const DAY = 24 * 3600_000;
const LAST = 'PHYS-102.C3';                                                       // the most figures, never opened

async function depart(name) {
  const it = await device(name);
  const { context } = it;
  await firstOpening(it.page);
  await it.page.goto(`${BASE}#/moi`);
  const account = it.page.locator('.qa-account');
  await account.getByRole('button', { name: 'J\'ai déjà un compte', exact: true }).click();
  await account.locator('[name="email"]').fill('essai@example.com');
  await account.locator('[name="mot_de_passe"]').fill(cloud.password);
  await account.locator('form button[type="submit"]').click();
  const began = Date.now();
  await me(it.page);
  await reach(it.page, 'arrive', 'premier passage', 30_000);
  await shoot(it.page, `${name}-arrive`);
  await reach(it.page, 'tout', 'premier passage', 90_000);
  const total = Object.keys(list().fichiers).filter((rel) => /^chapters\/[^.]+\.[^.]+\.json$/.test(rel)).length;
  const words = await said(it.page);
  check(words.includes('Tous les cours sont sur cet appareil. Tu peux les ouvrir sans réseau.') && words.includes(`${total} chapitres`), `premier passage : « ${words.slice(0, 190)} » (${Math.round((Date.now() - began) / 1000)} s)`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-tout`);
  await audit(it.page, 'Moi, tous les cours');
  const all = await kept(it.page);
  check(all.length === Object.keys(named()).length && right(all) && complete(all), `${all.length} fichiers gardés, chacun avec la bonne empreinte, ${(all.reduce((sum, e) => sum + e.size, 0) / 1e6).toFixed(1).replace('.', ',')} Mo sur l'appareil`);
  const twice = [...read('sw.js').toString().matchAll(/url:"(content\/[^"]+)"/g)].map(([, rel]) => rel).sort();
  check(twice.join() === 'content/fichiers.json,content/manifest.json', 'le service worker ne garde aucun cours ni fichier de tableur une deuxième fois', twice.join(', '));
  const promise = await it.page.evaluate(() => navigator.storage.persisted());
  check(words.includes(promise ? 's\'engage à ne pas les effacer' : 'peut les effacer si la place manque'), `garde par le navigateur : dit la vérité (${promise ? 'promise' : 'non promise'})`, words);
  await it.page.waitForFunction(() => document.querySelector('[data-account-state="ok"]') !== null, null, { timeout: 20_000 }).catch(() => fail('compte : jamais enregistré avant le départ'));

  // Day 1: the site and the account never answer. The browser still believes it is online.
  network('hang');
  site.log = [];
  const at = (day, hour = 9) => new Date(START.getTime() + day * DAY + (hour - 9) * 3600_000);
  await reopen(it, at(1));
  await timed(it.page, '#/', '.qa-hero', 3000, 'domaine qui ne répond pas, accueil');
  await shoot(it.page, `${name}-jour1-accueil`);
  for (const address of ['?_vercel_share=abc', '?x=1#/lecon/MATH-101.C1']) {
    await reopen(it, at(1));
    await timed(it.page, address, '.qa-hero, .qa-stage article.qa-card', 3000, `adresse avec un paramètre (/${address})`);
  }
  check(await until(() => site.log.some(({ rel, search }) => rel === 'index.html' && search === '?_vercel_share=abc'), 5000), 'le site est prévenu de ce paramètre, sans que personne ne l\'attende');
  site.log = [];
  await reopen(it, at(1));
  await timed(it.page, `#/lecon/${LAST}`, '.qa-stage article.qa-card', 3000, `leçon jamais ouverte (${LAST})`);
  await play(it.page, 3);
  const light = await figures(it.page, LAST, `figures, thème ${name === 'phone' ? 'clair' : 'sombre'}`);
  await shoot(it.page, `${name}-jour1-figures`);
  await it.page.emulateMedia({ colorScheme: name === 'phone' ? 'dark' : 'light' });
  const dark = await figures(it.page, LAST, `figures, thème ${name === 'phone' ? 'sombre' : 'clair'}`);
  check(light.every((src, k) => src !== dark[k]), 'figures claires et sombres : deux fichiers différents');
  await it.page.emulateMedia({ colorScheme: DEVICES[name].colorScheme });
  await timed(it.page, '#/pratique/PHYS-102.C1', '.qa-main .qa-list, .qa-main .qa-row', 3000, 'pratique jamais ouverte');
  await it.page.locator('.qa-main button.qa-row, .qa-main a.qa-row, .qa-main .qa-list button').first().click();
  check(await it.page.waitForSelector('article[data-kind="exercice"]', { timeout: 6000 }).then(() => true).catch(() => false), 'exercice affiché');
  await timed(it.page, '#/quiz/PHYS-101.C2', '.qa-predict', 3000, 'quiz jamais ouvert');
  await quiz(it.page, 'PHYS-101.C2');
  ok('quiz passé jusqu\'au résultat');
  await saveSheets(it.page, 'jamais ouverts, site muet');
  await shoot(it.page, `${name}-jour1-fichier`);
  await me(it.page);
  const waiting = await accountSettled(it.page);
  check(/ne marche pas pour le moment/.test(waiting), `compte qui ne répond pas : « ${waiting} »`);

  // The days after: cut, then a page in the place of both, then no network at all.
  const ways = [[2, 'cut'], [3, 'page'], [5, 'redirect'], [6, 'none'], [9, 'hang']];
  let before = (await deviceLog(it.page)).length;
  for (const [day, mode] of ways) {
    if (mode === 'none') await context.setOffline(true);
    else network(mode);
    await reopen(it, at(day));
    await it.page.goto(`${BASE}#/`);
    await it.page.waitForSelector('.qa-hero');
    const due = Number(await it.page.getAttribute('.qa-geste[data-due]', 'data-due') ?? 0);
    if (due > 0) {
      await it.page.goto(`${BASE}#/revision`);
      check(await it.page.waitForSelector('article[data-kind="revision"]', { timeout: 6000 }).then(() => true).catch(() => false), `jour ${day} : ${due} révisions, la première s'affiche`);
    }
    await it.page.goto(`${BASE}#/lecon/MATH-101.C${1 + ways.findIndex(([d]) => d === day)}`);
    await it.page.waitForSelector('.qa-stage article.qa-card');
    await play(it.page, 4);
    await it.page.goto(`${BASE}#/moi`);
    await card(it.page).locator('.qa-courses-state').waitFor();
    await it.page.clock.runFor(20_000);
    await wait(400);
    const status = await accountSettled(it.page);
    const count = (await deviceLog(it.page)).length;
    check(count > before && /réponses (?:restent|partiront)/.test(status) && await card(it.page).getAttribute('data-courses') === 'tout',
      `jour ${day} (${{ cut: 'coupé', page: 'page de blocage', redirect: 'page de connexion', none: 'sans réseau', hang: 'muet' }[mode]}) : ${count - before} événements de plus ; « ${status} »`);
    before = count;
    if (mode === 'none') await context.setOffline(false);
  }
  await shoot(it.page, `${name}-jour9-moi`);
  await audit(it.page, 'Moi, réseau muet');
  check(files().length === 0, 'aucun cours demandé au réseau pendant ces jours', files().join(', '));
  check(right(await kept(it.page)) && complete(await kept(it.page)), 'les cours gardés sont intacts');
  check(cloud.rows.length < before, `${before - cloud.rows.length} événements attendent sur l'appareil`);

  // Back.
  network('ok');
  site.log = [];
  await reopen(it, at(10));
  await me(it.page);
  await it.page.waitForFunction(() => document.querySelector('[data-account-state="ok"]') !== null, null, { timeout: 40_000 })
    .catch(async () => fail(`retour : « ${await accountWords(it.page)} »`));
  const log = canonical(await deviceLog(it.page));
  const online = canonical(cloud.rows);
  check(log.length >= before && log.length === online.length && log.every((line, k) => line === online[k]), `retour en ligne : les ${log.length} événements sont dans le compte, aucun perdu`, `${log.length} ici, ${online.length} en ligne`);
  await it.page.waitForFunction(() => /Vérifiés (?:à|il y a [0-5]) ?/.test(document.querySelector('.qa-courses')?.textContent.replace(/[\u00a0\u202f]/g, ' ') ?? ''), null, { timeout: 20_000 })
    .catch(async () => fail(`retour : cours pas revérifiés (« ${await said(it.page)} »)`));
  check(files().length === 0, 'retour en ligne : aucun cours téléchargé une deuxième fois', files().join(', '));
  await shoot(it.page, `${name}-retour`);
  await context.close();
}

async function coupure(name) {
  const it = await device(name);
  Object.assign(site, { left: 30, then: 'cut' });
  await firstOpening(it.page);
  await me(it.page);
  await trouble(it.page, 'sans_reponse', 'coupure');
  const words = await said(it.page);
  const first = await kept(it.page);
  check(first.length >= 24 && first.length <= 30 && right(first), `coupé après 30 fichiers : ${first.length} gardés, tous bons`);
  check(/\d+ chapitres sur \d+ sont sur cet appareil\.Il reste .* Mo à télécharger\. Le site des cours ne répond pas\./.test(words), `« ${words.slice(0, 177)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-coupure`);
  await audit(it.page, 'Moi, coupure');
  site.log = [];
  await press(it.page, 'Réessayer');                                               // still cut
  await wait(1500);
  check(await card(it.page).getAttribute('data-trouble') === 'sans_reponse' && right(await kept(it.page)), 'réessayer pendant la coupure : même état, rien de perdu');

  // The app is closed in the middle of the rest, then opened again.
  network('ok');
  Object.assign(site, { log: [], delay: 120 });
  await reopen(it, new Date(START.getTime() + DAY));
  await it.page.goto(`${BASE}#/`);
  for (let k = 0; k < 100 && files().length < 12; k += 1) await wait(150);
  await reopen(it, new Date(START.getTime() + 2 * DAY));
  await it.page.goto(`${BASE}#/moi`);
  site.delay = 0;
  await reach(it.page, 'tout', 'reprise');
  const all = await kept(it.page);
  const asked = files();
  check(right(all) && complete(all), `reprise : ${all.length} fichiers, tous bons`);
  check(asked.every((rel) => !first.some((e) => e.path === rel)), 'reprise : aucun fichier déjà gardé n\'est redemandé', asked.filter((rel) => first.some((e) => e.path === rel)).join(', '));
  check(asked.length - new Set(asked).size <= 6, `fermeture au milieu : ${asked.length - new Set(asked).size} fichiers en route redemandés (6 au plus)`);
  await it.context.close();
}

async function ouverture(name) {
  const it = await device(name);
  const id = 'PRO-104.C1';                                                        // far from the first ones to come
  site.delay = 250;
  await firstOpening(it.page);
  await until(() => files().length >= 8, 30_000);
  const sheets = sheetCards().filter((one) => one.chapter.id === id);
  const wanted = Object.keys(named()).filter((rel) => rel.startsWith(`classeurs/${id}/`));
  check(wanted.length > 1 && !files().some((rel) => rel.includes(id)), `premier téléchargement commencé, rien de ${id} encore`);
  await it.page.goto(`${BASE}#/lecon/${id}`);
  await it.page.waitForSelector('.qa-stage article.qa-card', { timeout: 15_000 });
  const before = files().length;
  const all = await until(async () => { const now = await kept(it.page); return wanted.every((rel) => now.some((one) => one.path === rel)); }, 60_000);
  const between = files().length - before;
  network('cut');
  site.delay = 0;
  check(all && between <= 30, `leçon ouverte pendant le premier téléchargement : ses ${wanted.length} fichiers de tableur arrivent tout de suite (${between} fichiers demandés depuis)`, `${between} fichiers demandés avant, sur ${Object.keys(named()).length}`);
  await it.page.goto(`${BASE}#/travaux/${sheets[0].id}`);
  const saved = await save(it.page, sheets[0].fichier).catch((error) => String(error));
  check(saved === '', `réseau coupé juste après : ${sheets[0].fichier.nom} s'enregistre`, saved);
  await it.context.close();
}

async function miseAJour(name) {
  const it = await device(name);
  await firstOpening(it.page);
  await me(it.page);
  await reach(it.page, 'tout', 'avant la mise à jour');
  const id = 'PHYS-101.C3';
  const old = chapterFile(id);
  const [before, former] = [await kept(it.page), list()];
  const figure = Object.keys(former.fichiers).find((rel) => rel.startsWith(`figures/${id}/`) && !rel.endsWith('.sombre.svg'));
  const { fichier: sheet, chapter: lesson, id: sheetCard } = sheetCards().find((one) => one.fichier.type === 'csv');
  const oldBytes = read(`content/${sheet.chemin}`);
  const newBytes = Buffer.from(oldBytes.toString().replace(/\r?\n/, (end) => `${end}2025-01-02;corrigé;1,00${end}`));
  const fixed = { ...sheet, octets: newBytes.length, chemin: sheet.chemin.replace(/\.[0-9a-f]{8}\./, `.${print(newBytes).slice(0, 8)}.`) };
  const lessonFile = `chapters/${lesson.id}.json`;
  publish({
    [lessonFile]: read(`content/${lessonFile}`).toString().replaceAll(JSON.stringify(sheet), JSON.stringify(fixed)),
    [fixed.chemin]: newBytes,
    [sheet.chemin]: null,
    [`chapters/${id}.json`]: JSON.stringify({ ...old, titre: 'Titre corrigé', objectifs_md: old.objectifs_md, edition: old.edition }),
    [figure]: read(`content/${figure}`).toString().replace('</svg>', '<!-- nouvelle --></svg>'),
  });
  site.log = [];
  await press(it.page, 'Vérifier maintenant');
  for (let k = 0; k < 60 && files().length < 4; k += 1) await wait(200);
  await reach(it.page, 'tout', 'mise à jour');
  await wait(500);
  check(JSON.stringify(files().sort()) === JSON.stringify([`chapters/${id}.json`, figure, lessonFile, fixed.chemin].sort()), 'mise à jour : seuls les quatre fichiers changés sont téléchargés', files().join(', '));
  const both = await kept(it.page);
  check(both.length === before.length + 4 && right(both) && complete(both) && complete(both, former), 'les deux versions sont là jusqu\'à la mise à jour de l\'app');

  await it.page.goto(`${BASE}#/travaux/${sheetCard}`);
  const former1 = await save(it.page, sheet, oldBytes);
  check(former1 === '', `${sheet.nom} : l'app en place donne encore le fichier de sa version`, former1);

  // The new version of the app takes over, then the network is cut.
  check(await waiting(it.page), 'nouvelle version de l\'app prête, sans rien interrompre');
  network('cut');
  const reloaded = it.page.waitForEvent('load', { timeout: 15_000 }).then(() => true).catch(() => false);
  await it.page.evaluate(() => { location.hash = '#/'; });
  check(await reloaded, 'nouvelle version appliquée au changement d\'écran');
  await it.page.goto(`${BASE}#/lecon/${id}/texte`);
  const read1 = await it.page.waitForSelector('.qa-reading .qa-prose', { timeout: 10_000 }).then(() => true).catch(() => false);
  const title = clean(await it.page.locator('body').textContent());
  if (!read1) await shoot(it.page, `${name}-mise-a-jour-absente`);
  const listed = await it.page.evaluate(async () => (await (await fetch('content/fichiers.json')).json()).version);
  check(listed === list().version, 'l\'app est à jour, réseau coupé');
  check(read1 && title.includes('Titre corrigé'), 'le chapitre corrigé s\'ouvre sans réseau', title.slice(0, 160));
  await it.page.goto(`${BASE}#/travaux/${sheetCard}`);
  const newer = await save(it.page, fixed, newBytes);
  check(newer === '', `${fixed.nom} : le fichier corrigé s'enregistre sans réseau`, newer);
  network('ok');
  await me(it.page);
  await until(async () => (await kept(it.page)).length <= before.length, 30_000);
  const after = await kept(it.page);
  check(after.length === before.length && right(after) && complete(after), `anciens fichiers retirés : ${after.length} gardés`, `${after.length} au lieu de ${before.length}`);
  await it.context.close();
}

async function place(name) {
  const it = await device(name, { quota: 4_600_000 });
  await firstOpening(it.page);
  await me(it.page);
  await trouble(it.page, 'place', 'place insuffisante');
  const words = await said(it.page);
  check(/Cet appareil n'a plus assez de place : libère (?:environ \d+ Mo|de la place), puis réessaie\. Ce qui est déjà là reste, tes réponses aussi\./.test(words), `« ${words.slice(0, 267)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-place`);
  await audit(it.page, 'Moi, place insuffisante');
  const some = await kept(it.page);
  check(some.length > 0 && !complete(some) && right(some), `${some.length} fichiers gardés, tous bons`);
  const before = (await deviceLog(it.page)).length;
  await it.page.goto(`${BASE}#/lecon/MATH-101.C1`);
  await it.page.waitForSelector('.qa-stage article.qa-card');
  await play(it.page, 3);
  check((await deviceLog(it.page)).length > before && await it.page.locator('[role="alert"]').count() === 0, 'les réponses s\'écrivent toujours');
  await it.page.waitForFunction(() => navigator.serviceWorker.controller !== null).catch(() => undefined);
  await setQuota(it.page, 2_000_000_000);
  await me(it.page);
  await press(it.page, 'Réessayer');
  await reach(it.page, 'tout', 'place retrouvée');
  const all = await kept(it.page);
  check(right(all) && complete(all), `place retrouvée : ${all.length} fichiers`);
  await it.context.close();

  // A browser that says there is room when there is none: the next openings do not download for nothing.
  const full = 4_600_000;
  const other = await device(name, { quota: full, boast: true });
  await firstOpening(other.page);
  await me(other.page);
  await trouble(other.page, 'place', 'appareil plein sans le dire');
  const there = await kept(other.page);
  for (let k = 1; k <= 2; k += 1) {
    site.log = [];
    await reopen(other, new Date(START.getTime() + k * DAY), full);
    await me(other.page);
    await trouble(other.page, 'place', `ouverture ${k + 1}, toujours plein`);
    check(files().length === 0 && (await kept(other.page)).length === there.length, `ouverture ${k + 1}, toujours plein : rien de téléchargé pour rien, ${there.length} fichiers gardés`, files().join(', '));
  }
  await reopen(other, new Date(START.getTime() + 3 * DAY), 2_000_000_000);
  await me(other.page);
  await reach(other.page, 'tout', 'de la place à nouveau, sans le bouton');
  check(complete(await kept(other.page)), 'de la place à nouveau : le reste arrive tout seul');
  await other.context.close();
}

async function blocage(name) {
  const it = await device(name);
  await firstOpening(it.page);
  await me(it.page);
  await reach(it.page, 'tout', 'avant le blocage');
  const [id, gone] = ['MATH-101.C4', 'MATH-101.C5'];
  const { fichier: sheet, id: sheetCard } = sheetCards().find((one) => one.fichier.type === 'xlsx');
  await it.page.evaluate(async (missing) => {
    const cache = await caches.open('qa-cours');
    for (const request of await cache.keys()) if (missing.some((part) => request.url.includes(part))) await cache.delete(request);
  }, [gone, sheet.chemin]);
  const before = await kept(it.page);
  let day = 1;
  for (const [mode, reason, message] of [
    ['page', 'page', 'Le réseau a répondu autre chose que ce cours'], ['redirect', 'page', 'Le réseau a répondu autre chose que ce cours'],
    ['down', 'sans_reponse', 'Le contenu ne répond pas.'], ['hang', 'sans_reponse', 'Le contenu ne répond pas.'],
  ]) {
    network(mode);
    publish({ [`chapters/${id}.json`]: JSON.stringify({ ...chapterFile(id), titre: `Version ${mode}` }) });       // something new, out of reach
    await reopen(it, new Date(START.getTime() + (day += 1) * DAY));
    await timed(it.page, '#/', '.qa-hero', 3000, `${mode}, accueil`);
    await timed(it.page, `#/lecon/${id}`, '.qa-stage article.qa-card', 3000, `${mode}, cours gardé`);
    await figures(it.page, id, `${mode}, figures`);
    await it.page.goto(`${BASE}#/lecon/${gone}`);                                    // not here: said, and it can be tried again
    await it.page.waitForSelector('.qa-page, .qa-main');
    await it.page.waitForTimeout(400);
    if (mode === 'hang') await it.page.clock.runFor(21_000);
    const told = await it.page.waitForSelector('.qa-card p.font-semibold', { timeout: 15_000 }).then((h) => h.textContent()).catch(() => '');
    check(clean(told).startsWith(message), `${mode}, cours absent : « ${clean(told)} »`);
    if (mode === 'page') { await shoot(it.page, `${name}-cours-absent`); await audit(it.page, 'cours absent'); }
    if (mode !== 'hang') site.delay = 1500;
    await it.page.goto(`${BASE}#/travaux/${sheetCard}`);
    await it.page.waitForSelector('.qa-file');
    await touchEarly(it.page, sheet, mode);
    site.delay = 0;
    for (let k = 0; k < 4 && mode === 'hang'; k += 1) { await wait(300); await it.page.clock.runFor(21_000); }
    const why = clean(await it.page.locator('.qa-file [role="alert"]').textContent({ timeout: 8000 }).catch(() => ''));
    check(why.startsWith(reason === 'page' ? 'Le réseau a répondu autre chose que ce fichier' : 'Ce fichier n\'est pas encore sur cet appareil'), `${mode}, fichier de tableur absent : « ${why} »`);
    if (mode === 'page') { await shoot(it.page, `${name}-fichier-absent`); await audit(it.page, 'fichier de tableur absent'); }
    await me(it.page);
    if (await card(it.page).getAttribute('data-trouble') === '') {
      await card(it.page).getByRole('button').click();
      for (let k = 0; k < 8 && mode === 'hang' && await card(it.page).locator('button[aria-disabled="true"]').count() > 0; k += 1) { await wait(300); await it.page.clock.runFor(21_000); }
    }
    await trouble(it.page, reason, mode, 20_000);
    ok(`${mode}, Moi : « ${(await said(it.page)).slice(0, 237)} »`);
    if (mode === 'page') { await card(it.page).scrollIntoViewIfNeeded(); await shoot(it.page, `${name}-page-de-blocage`); await audit(it.page, 'Moi, page de blocage'); }
    const now = await kept(it.page);
    check(now.length === before.length && right(now), `${mode} : rien d'autre que les cours sur l'appareil, rien de perdu`, `${before.length} avant, ${now.length} après`);
  }

  // A new version of the app of which a file is replaced by a page: refused, the version in place goes on.
  const entry = Object.keys(list().fichiers)[0] && read('sw.js').toString();
  for (const [what, spoil] of [['un fichier', 'content/fichiers.json'], ['la page de l\'app', 'index.html']]) {
    network('ok');
    publish({ [`chapters/${id}.json`]: JSON.stringify({ ...chapterFile(id), titre: `Version ${spoil}` }) });
    site.overlay.set('sw.js', Buffer.from(read('sw.js').toString().replace(/\{url:"index\.html",revision:"[^"]+"/, `{url:"index.html",revision:"${print(spoil + day)}"`)));
    const goodBytes = site.overlay.get(spoil) ?? null;
    site.overlay.set(spoil, Buffer.from(BLOCKED));
    site.log = [];
    const state = await it.page.evaluate(async () => {
      const registration = await navigator.serviceWorker.getRegistration();
      await registration.update();
      const worker = registration.installing ?? registration.waiting;
      if (worker === null) return 'aucune';
      while (!['installed', 'activated', 'redundant'].includes(worker.state)) await new Promise((resolve) => { worker.addEventListener('statechange', resolve, { once: true }); });
      return worker.state;
    });
    check(state === 'redundant' && site.log.some(({ rel }) => rel === spoil), `nouvelle version de l'app avec une page de blocage à la place d'${what === 'un fichier' ? 'un fichier' : 'elle-même'} : refusée`, state);
    if (goodBytes) site.overlay.set(spoil, goodBytes);
    else site.overlay.delete(spoil);
  }
  void entry;
  // Cut right after sw.js, before the scripts it asks for: what would then be installed answers nothing, and must be refused.
  network('ok');
  publish({ [`chapters/${id}.json`]: JSON.stringify({ ...chapterFile(id), titre: 'Version coupée' }) });
  site.rule = (rel) => (/^(?:workbox|sw)-[^/]*\.js$/.test(rel) ? 'cut' : undefined);
  site.log = [];
  const waits = await it.page.evaluate(async () => {
    const registration = await navigator.serviceWorker.getRegistration();
    await registration.update().catch(() => undefined);
    for (let k = 0; k < 20 && registration.installing !== null; k += 1) await new Promise((resolve) => { registration.installing?.addEventListener('statechange', resolve, { once: true }); });
    return registration.waiting !== null;
  });
  check(!waits && site.log.some(({ mode }) => mode === 'cut'), 'nouvelle version de l\'app coupée juste après son premier fichier : refusée');
  site.rule = null;
  network('cut');
  await reopen(it, new Date(START.getTime() + 8 * DAY));
  await timed(it.page, '#/', '.qa-hero', 3000, 'l\'app s\'ouvre toujours');

  // The network is itself again.
  network('ok');
  await it.page.goto(`${BASE}#/lecon/${gone}`);
  await it.page.waitForSelector('.qa-stage article.qa-card', { timeout: 15_000 }).then(() => ok('retour du réseau : le cours absent s\'ouvre')).catch(() => fail('retour du réseau : le cours absent ne s\'ouvre pas'));
  await me(it.page);
  await reach(it.page, 'tout', 'retour du réseau');
  check(right(await kept(it.page)) && complete(await kept(it.page)), 'retour du réseau : tous les cours, dans leur dernière version');
  await it.context.close();
}

async function economie(name) {
  const it = await device(name, { saver: true });
  await firstOpening(it.page);
  await me(it.page);
  await it.page.waitForFunction(() => document.querySelector('.qa-courses')?.getAttribute('data-wait') === 'economie', null, { timeout: 30_000 }).catch(() => fail(`économie : « ${''} »`));
  await wait(1000);
  const other = files().filter((rel) => !rel.includes('MATH-101.C1'));
  check(other.length === 0, 'économie de données : rien de téléchargé tout seul', other.join(', '));
  ok(`« ${(await said(it.page)).slice(0, 207)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-economie`);
  await audit(it.page, 'Moi, économie de données');
  await press(it.page, 'Garder tous les cours');
  await reach(it.page, 'tout', 'économie, après le bouton');
  check(complete(await kept(it.page)), 'après le bouton : tous les cours');
  await it.context.close();

  // From the Wi-Fi to the mobile network in the middle, with ten times more to download than today.
  const moving = await device(name, { link: { type: 'wifi', effectiveType: '4g', saveData: false } });
  const heavy = list();
  for (const file of Object.values(named(heavy))) file[2] *= 10;
  site.overlay.set('content/fichiers.json', Buffer.from(JSON.stringify(heavy)));
  publish({});
  site.delay = 150;
  await firstOpening(moving.page);
  await me(moving.page);
  await until(() => files().length >= 15, 60_000);
  const change = (type) => moving.page.evaluate((given) => { window.essaiLink.type = given; window.essaiLink.dispatchEvent(new Event('change')); }, type);
  await change('cellular');
  const before = files().length;
  await moving.page.waitForFunction(() => document.querySelector('.qa-courses')?.getAttribute('data-wait') === 'mobile', null, { timeout: 15_000 }).catch(() => fail('du Wi-Fi au réseau mobile : l\'app ne s\'arrête pas'));
  await wait(1500);
  check(files().length <= before + 3, `du Wi-Fi au réseau mobile : arrêt après ${files().length} fichiers sur ${Object.keys(named(heavy)).length}`, `${before} avant, ${files().length} après`);
  check((await said(moving.page)).includes('Tu es sur le réseau mobile : l\'app attend un autre réseau'), `« ${(await said(moving.page)).slice(0, 207)} »`);
  site.delay = 0;
  await change('wifi');
  await reach(moving.page, 'tout', 'retour au Wi-Fi');
  check(files().filter((rel, k, all) => all.indexOf(rel) !== k).length <= 1, 'retour au Wi-Fi : le reste arrive, rien n\'est redemandé');
  await moving.context.close();
}

async function perte(name) {
  const it = await device(name);
  const bad = 'chapters/MATH-101.C1.practice.json';
  let seed = 12345;
  const lost = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648 < 0.1;
  site.rule = (rel) => (rel === `content/${bad}` ? '404' : isContent(rel) && lost() ? 'half' : undefined);
  await firstOpening(it.page);
  await me(it.page);
  await trouble(it.page, 'partie', 'réseau qui perd une réponse sur dix');
  const some = await kept(it.page);
  const total = Object.keys(named()).length;
  check(some.length === total - 1 && right(some), `une réponse sur dix perdue et un fichier absent du site : ${some.length} fichiers sur ${total} du premier coup, tous bons`);
  const words = await said(it.page);
  check(words.includes('Une partie des cours n\'est pas arrivée comme prévu. L\'app réessaie toute seule'), `« ${words.slice(0, 227)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-perte`);
  await audit(it.page, 'Moi, une partie manque');
  Object.assign(site, { rule: null, log: [] });
  await goesBy(it.page, 16 * 60_000, 'tout');
  await reach(it.page, 'tout', 'fichier réparé, sans le bouton');
  check(files().length > 0 && files().every((rel) => rel === bad), 'fichier réparé : lui seul est redemandé', files().join(', '));
  await it.context.close();
}

async function installation(name) {
  const it = await device(name);
  site.rule = (rel) => (/KaTeX_Fraktur-Bold/.test(rel) ? 'down' : undefined);
  await firstOpening(it.page);
  await me(it.page);
  const total = Object.keys(named()).length;
  check(await until(async () => (await kept(it.page)).length === total, 60_000), 'un fichier de l\'app n\'arrive pas : les cours arrivent quand même');
  await reach(it.page, 'app', 'app pas encore installée');
  const words = await said(it.page);
  check(words.includes('Les cours sont sur cet appareil, mais pas encore l\'app elle-même. Laisse l\'app ouverte avec du réseau'), `« ${words.slice(0, 177)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-installation`);
  await audit(it.page, 'Moi, app pas encore installée');
  site.rule = null;
  await goesBy(it.page, 16 * 60_000, 'tout');
  await reach(it.page, 'tout', 'installation reprise toute seule');
  network('hang');
  await reopen(it, new Date(START.getTime() + DAY));
  await timed(it.page, '#/', '.qa-hero', 3000, 'puis plus de réseau, accueil');
  await it.context.close();
}

async function nouveau(name) {
  const it = await device(name);
  await firstOpening(it.page);
  await me(it.page);
  await reach(it.page, 'tout', 'avant le nouveau chapitre');
  const manifest = JSON.parse(read('content/manifest.json').toString());
  const module = manifest.modules.find((one) => one.chapitres.some((chapter) => chapter.n_cards > 0));
  const model = module.chapitres.filter((chapter) => chapter.n_cards > 0).at(-1);
  const id = `${module.id}.C99`;
  const copy = (text) => text.replaceAll(model.id, id);
  module.chapitres.push({ ...JSON.parse(copy(JSON.stringify(model))), titre: 'Chapitre tout neuf' });
  publish({ 'manifest.json': JSON.stringify(manifest), ...Object.fromEntries(['', '.practice', '.quiz'].map((kind) => [`chapters/${id}${kind}.json`, copy(read(`content/chapters/${model.id}${kind}.json`).toString())])) });
  site.rule = (rel) => (rel === 'sw.js' ? 'cut' : undefined);                       // the courses come, not the app
  await press(it.page, 'Vérifier maintenant');
  await reach(it.page, 'app', 'nouvelle version de l\'app hors d\'atteinte');
  const words = await said(it.page);
  check(words.includes('Les cours sont sur cet appareil, mais pas encore la dernière version de l\'app.') && words.includes('peut ne pas s\'afficher'), `« ${words.slice(0, 277)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-app-en-retard`);
  await audit(it.page, 'Moi, app en retard');
  site.rule = null;
  await press(it.page, 'Vérifier maintenant');
  await reach(it.page, 'tout', 'nouveau chapitre et son app');
  check((await said(it.page)).includes('Ferme l\'app et ouvre-la de nouveau pour voir ce qui a changé.'), `« ${(await said(it.page)).slice(0, 207)} »`);
  network('cut');
  await reopen(it, new Date(START.getTime() + DAY));
  await it.page.goto(`${BASE}#/`);
  await it.page.waitForSelector('.qa-hero');
  await it.page.goto(`${BASE}#/cours/${module.id}`);                                  // the list of chapters left the home for the library
  await it.page.getByText('Chapitre tout neuf').first().waitFor({ timeout: 8000 }).catch(() => undefined);
  check((await it.page.locator('body').textContent()).includes('Chapitre tout neuf'), 'réseau coupé, app rouverte : le nouveau chapitre est affiché');
  await timed(it.page, `#/lecon/${id}`, '.qa-stage article.qa-card', 3000, 'le nouveau chapitre');
  await me(it.page);
  await reach(it.page, 'tout', 'après la mise à jour');
  await it.context.close();
}

async function fenetres(name) {
  const it = await device(name);
  await firstOpening(it.page);
  await me(it.page);
  await reach(it.page, 'tout', 'avant');
  for (const mode of ['cut', 'ok']) {
    const page = it.page;
    await page.goto(`${BASE}#/quiz/PHYS-101.C2`);
    await page.waitForSelector('.qa-predict');
    const other = await tab(name, it.context, START);
    await other.goto(`${BASE}#/`);
    await other.waitForSelector('.qa-hero');
    if (mode === 'cut') publishApp();
    else publish({ 'chapters/PHYS-101.C4.json': JSON.stringify({ ...chapterFile('PHYS-101.C4'), titre: 'Titre corrigé' }) });
    await other.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
    check(await waiting(other) && await applyUpdate(other), `${mode === 'cut' ? 'nouvelle version de l\'app' : 'version suivante'} appliquée dans une fenêtre`);
    network(mode);
    await wait(1000);
    check(await page.locator('.qa-predict').count() === 1, 'l\'autre fenêtre reste sur son quiz');
    for (const [hash, selector] of [['#/lecon/PHYS-101.C3', '.qa-stage article.qa-card'], ['#/moi', '.qa-courses-state'], ['#/revision', '.qa-main h1, article.qa-card'], ['#/', '.qa-hero']]) {
      await page.evaluate((to) => { location.hash = to; }, hash);
      check(await page.waitForSelector(selector, { timeout: 8000 }).then(() => true).catch(() => false), `réseau ${mode === 'cut' ? 'coupé' : 'bon'}, l'autre fenêtre ouvre ${hash}`, clean(await page.locator('body').textContent().catch(() => '')).slice(0, 160) || 'écran vide');
    }
    check(await page.evaluate(() => document.documentElement.getAttribute('data-essai')) === 'v2', 'elle est passée à la nouvelle version');
    await other.close();
    network('ok');
  }

  // Whatever the reason, a part of the app that is not there says so, with a way out.
  await it.page.goto(`${BASE}#/`);
  await it.page.waitForSelector('.qa-hero');
  await it.page.evaluate(async () => { for (const key of await caches.keys()) if (key.includes('precache')) await caches.delete(key); });
  await it.page.reload();
  await it.page.waitForSelector('.qa-hero');
  expected = true;
  site.rule = (rel) => (/assets\/Sky/.test(rel) ? '404' : undefined);
  await it.page.evaluate(() => { location.hash = '#/carte'; });
  const broken = await it.page.waitForSelector('[data-screen="casse"]', { timeout: 8000 }).then((h) => h.textContent()).catch(() => '');
  check(clean(broken).startsWith('Cet écran ne s\'est pas ouvert.'), `morceau de l'app introuvable : « ${clean(broken)} »`);
  await shoot(it.page, `${name}-ecran-absent`);
  await audit(it.page, 'écran absent');
  site.rule = null;
  await it.page.getByRole('button', { name: 'Recharger l\'app' }).click();
  check(await it.page.waitForSelector('.qa-sky-page, .qa-main h1', { timeout: 8000 }).then(() => true).catch(() => false), '« Recharger l\'app » ouvre l\'écran');
  expected = false;
  await it.context.close();
}

async function ancienne(name) {
  const it = await device(name);
  await firstOpening(it.page);
  await me(it.page);
  await reach(it.page, 'tout', 'avant');
  const id = 'PHYS-101.C1';
  for (const mode of ['cut', 'hang']) {
    network('ok');
    await it.page.goto('about:blank');
    await it.page.goto(`${BASE}favicon.svg`);
    const count = await it.page.evaluate(async (chapter) => {                        // as the former app left them
      const cache = await caches.open('qa-cours');
      let n = 0;
      for (const request of await cache.keys()) {
        const [address, listed] = request.url.split('?e=');
        if (listed === undefined || !address.includes(chapter)) continue;
        const response = await cache.match(request);
        const figure = address.endsWith('.svg');
        const body = figure ? await response.blob() : await new Response((await response.blob()).stream().pipeThrough(new DecompressionStream('gzip'))).blob();
        await (await caches.open(figure ? 'qa-figures' : 'qa-contenu')).put(address, new Response(body, { headers: { 'content-type': figure ? 'image/svg+xml' : 'application/json' } }));
        n += 1;
      }
      await caches.delete('qa-cours');
      return n;
    }, id);
    network(mode);
    site.log = [];
    await reopen(it, new Date(START.getTime() + DAY));
    await timed(it.page, `#/lecon/${id}`, '.qa-stage article.qa-card', 3000, `${mode === 'cut' ? 'réseau coupé' : 'réseau muet'}, cours gardé par l'ancienne app`);
    if (mode === 'hang') await figures(it.page, id, 'ses figures');
    await until(() => it.page.evaluate(async () => !(await caches.has('qa-contenu')) && !(await caches.has('qa-figures'))), 20_000);
    const now = await kept(it.page);
    check(now.length === count && right(now), `${count} fichiers repris, tous bons, les anciens rangements ont disparu`, `${now.length} sur ${count}`);
    network('ok');
    await me(it.page);
    await reach(it.page, 'tout', 'retour du réseau');
    check(files().every((rel) => !rel.includes(id)), 'retour du réseau : ils ne sont pas redemandés', files().filter((rel) => rel.includes(id)).join(', '));
  }

  // A lesson compiled before the editions (22 December 2026) has no `edition`: it opens too. One never opened, for its first card.
  const old = 'MATH-102.C2';
  await it.page.goto('about:blank');
  await it.page.goto(`${BASE}favicon.svg`);
  const bare = await it.page.evaluate(async (chapter) => {
    const cache = await caches.open('qa-cours');
    const request = (await cache.keys()).find((one) => one.url.includes(`/chapters/${chapter}.json?e=`));
    const lesson = await new Response((await (await cache.match(request)).blob()).stream().pipeThrough(new DecompressionStream('gzip'))).json();
    const had = 'edition' in lesson;
    delete lesson.edition;
    await (await caches.open('qa-contenu')).put(request.url.split('?e=')[0], new Response(JSON.stringify(lesson), { headers: { 'content-type': 'application/json' } }));
    await caches.delete('qa-cours');
    return had;
  }, old);
  check(bare, 'la leçon avait une édition, elle est retirée de la copie gardée');
  network('cut');
  await reopen(it, new Date(START.getTime() + 2 * DAY));
  await timed(it.page, `#/lecon/${old}`, '.qa-stage article.qa-card', 3000, 'réseau coupé, leçon gardée avant les éditions');
  const played = await play(it.page, 2).then(() => '', (error) => String(error).slice(0, 200));      // the mission, then the first card
  check(played === '', 'réseau coupé, leçon gardée avant les éditions : ses premières cartes se jouent', played);
  network('ok');
  await it.context.close();
}

async function muet(name) {
  const it = await device(name);
  const id = 'MATH-101.C1';
  await firstOpening(it.page);
  await me(it.page);
  await reach(it.page, 'tout', 'avant');
  await it.page.goto(`${BASE}#/lecon/${id}`);
  await it.page.waitForSelector('.qa-stage article.qa-card');
  await play(it.page, 6);

  // Everything is published again, with questions the former files do not have; the app updates, the courses do not come.
  const manifest = JSON.parse(read('content/manifest.json').toString());
  const notions = manifest.modules.flatMap((module) => module.chapitres.flatMap((chapter) => chapter.notions ?? []));
  for (const notion of notions) notion.pool = [...notion.pool.flatMap((item) => Array.from({ length: 30 }, (_, k) => `${item.split('/')[0]}/${100 + k}`)), ...notion.pool];
  publish({
    'manifest.json': JSON.stringify(manifest),
    ...Object.fromEntries(Object.keys(list().fichiers).map((rel) => [rel, `${read(`content/${rel}`).toString().trimEnd()} \n`])),
  });
  site.rule = (rel) => (isContent(rel) ? 'hang' : undefined);
  await it.page.goto(`${BASE}#/`);
  await it.page.waitForSelector('.qa-hero');
  await it.page.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
  check(await waiting(it.page), 'nouvelle version de l\'app prête');
  network('hang');
  await reopen(it, new Date(START.getTime() + DAY));
  await timed(it.page, '#/', '.qa-hero', 3000, 'réseau muet, accueil');
  check(await it.page.evaluate(async () => (await (await fetch('content/fichiers.json')).json()).version) === list().version, 'l\'app est à jour, aucun cours ne l\'est');
  await timedClock(it.page, `#/lecon/${id}`, '.qa-stage article.qa-card', 4500, 'première ouverture, l\'ancienne version après quelques secondes');
  await timed(it.page, '#/pratique/PHYS-101.C1', '.qa-main .qa-list, .qa-main .qa-row', 1500, 'ensuite, sans attendre : une pratique');
  await timed(it.page, '#/quiz/PHYS-101.C2', '.qa-predict', 1500, 'un quiz');
  await reopen(it, new Date(START.getTime() + DAY + 3600_000));
  await timed(it.page, '#/lecon/PHYS-101.C3', '.qa-stage article.qa-card', 1500, 'app rouverte, une autre leçon');
  await it.page.goto(`${BASE}#/revision`);
  check(await it.page.waitForSelector('article[data-kind="revision"]', { timeout: 6000 }).then(() => true).catch(() => false), 'révision posée avec les questions que l\'appareil a');
  await me(it.page);
  await it.page.clock.runFor(4000);
  const words = await said(it.page);
  check(/^Tous les cours sont sur cet appareil(?:\.|, mais)/.test(words) && !/arrivent|\b0 chapitre/.test(words), `« ${words.slice(0, 177)} »`);
  await card(it.page).scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-muet`);
  await audit(it.page, 'Moi, anciennes versions');
  network('ok');
  site.rule = null;
  await goesBy(it.page, 16 * 60_000, 'tout');
  await reach(it.page, 'tout', 'retour du réseau, sans le bouton', 90_000);
  await it.context.close();
}

// ---- all of it -----------------------------------------------------------------------------------------------------------

const STEPS = { depart, coupure, ouverture, 'mise-a-jour': miseAJour, place, blocage, economie, perte, installation, nouveau, fenetres, ancienne, muet };

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  if (!process.argv.includes('--no-build')) {
    execFileSync('npx', ['vite', 'build', '--outDir', DIST, '--emptyOutDir'], { cwd: APP, stdio: 'ignore', env: { ...process.env, VITE_QA_CLOUD_URL: CLOUD, VITE_QA_CLOUD_KEY: 'essai' } });
  }
  try {
    for (const [server, port] of [[web, PORT], [accountServer, CLOUD_PORT]]) await new Promise((resolve, reject) => { server.once('error', reject).listen(port, resolve); });
    browser = await playwright.chromium.launch();
    for (const name of Object.keys(DEVICES)) {
      if (DEVICE !== '' && DEVICE !== name) continue;
      for (const [step, run] of Object.entries(STEPS)) {
        if (ONLY.length > 0 && !ONLY.includes(step)) continue;
        console.log(`\n${step}, ${name === 'phone' ? 'téléphone' : 'ordinateur'}`);
        const began = Date.now();
        try { await run(name); } catch (error) { fail(`${step} interrompu : ${error.message.replace(/\u001b\[\d+m/g, '').split('\n').slice(0, 12).join(' ')}`); }
        for (const context of browser.contexts()) await context.close().catch(() => undefined);
        console.log(`  (${Math.round((Date.now() - began) / 1000)} s)`);
      }
    }
  } finally {
    await browser?.close();
    for (const server of [web, accountServer]) { server.close(); server.closeAllConnections(); }
  }
  if (AXE) console.log(`\naxe-core : ${audited} écrans analysés`);
  console.log(`\n${failures.length ? `${failures.length} échec(s) :\n- ${failures.join('\n- ')}` : 'aucun échec'} ; captures dans ${OUT}`);
  process.exitCode = failures.length ? 1 : 0;
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
