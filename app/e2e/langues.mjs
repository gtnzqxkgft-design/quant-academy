#!/usr/bin/env node
// The languages in a real browser (Playwright, Chromium): the first days of Chinese (docs/quant_academy/LANGUES.md), on a phone
// (360 × 740, touch, light) and a desktop (1 280 × 800, dark).
//
//   sons          every sound of the week is decoded by the browser, to the end, with its length and something to hear
//   jour          first opening, the share of the day, the questions, day 1 card by card (the text never before the sound), left in
//                 the middle and opened again at the same place, the end written once, the minutes in the week; nothing in the
//                 log is a card, a notion or a review
//   lendemain     the words come back, both ways; a short day; the ear; the pairs missed; an animation less, a keyboard only
//   coupure       the site never answers, then the network is cut: the next day opens with its sounds
//   parties       the evening taken before the morning: the day is not over before all of it is done; a day finished after midnight
//   misajour      the week corrected on the site, its new sounds cut: the former week goes on with its own, then the new one comes
//   abime         a bundle spoilt on the device is asked again; one spoilt on the site is refused, and the lesson goes on without it
//   compte        a second device with the same account finds the days, the date and the reason; not the first name nor the food
//   deux          two weeks published: the last day of the first, then day 8, « Mes mots » and « Oreille » with both, then the network cut
//   prix          prices typed in figures: right, wrong then right, wrong twice, the sum, « Oreille », then the network cut
//   autres        the first day of the other languages (a sample each), from the button of its page to its end; its words stay out of
//                 « Réviser » (needs --contenu non: the content of the build)
//   semaine       every day of the week, one a day, card by card (only when named: a few minutes a day; --jours 3,4 for some of them)
//   ancienne      the app before this one, with the new list of files: its courses are kept and open as before (needs --ancien)
//
//   node e2e/langues.mjs [--only jour,coupure] [--device phone|desktop] [--port 5410] [--port-compte 5411] [--out <captures>]
//                        [--dist <dossier>] [--no-build] [--contenu <dossier> | --contenu non] [--ancien <build of the former app>]
//                        [--axe <axe.min.js>] [--jours 1,2,3]
//
// By default the week is the example of the tests (tests/langues/contenu: whistles, two days). `--contenu non`: the one of the build.
// The step `deux` takes its own (tests/langues/contenu2: the same week and a second one, of one day), the step `prix` too
// (tests/langues/contenu_prix: one day of prices).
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
import { VIEWPORTS, failures, fail, auditText, checkOverflow, settle } from './parcours.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const PORT = Number(arg('port', '5410'));
const CLOUD_PORT = Number(arg('port-compte', '5411'));
const BASE = `http://localhost:${PORT}/`;
const CLOUD = `http://localhost:${CLOUD_PORT}`;
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'langues')));
const DIST = path.resolve(arg('dist', path.join(APP, 'test-results', 'langues-dist')));
const OLD = arg('ancien', '');
const CONTENT = arg('contenu', path.join(APP, 'tests', 'langues', 'contenu'));
const ONLY = arg('only', '').split(',').filter(Boolean);
const DEVICE = arg('device', '');
const AXE = arg('axe', '');
const LANGUES = arg('langues', '').split(',').filter(Boolean);
const JOURS = arg('jours', '').split(',').filter(Boolean).map(Number);

const ok = (text) => console.log(`  ok     ${text}`);
const check = (good, text, seen = '') => { (good ? ok(text) : fail(`${text}${seen === '' ? '' : ` : ${seen}`}`)); return good; };
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function until(what, ms) {
  for (const end = Date.now() + ms; Date.now() < end; await wait(200)) if (await what()) return true;
  return false;
}
const print = (bytes) => createHash('sha256').update(bytes).digest('hex').slice(0, 16);
const clean = (text) => (text ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();
const HAN = /[\u3400-\u9fff]/;
// The language on the screen: what its own writing looks like (nothing to look for in a Latin alphabet), and what it declares.
const WRITING = { zh: HAN, ja: /[\u3040-\u30ff\u3400-\u9fff]/, ru: /[\u0400-\u04ff]/, ar: /[\u0600-\u06ff]/ };
const told = { code: 'zh', lang: 'zh-Hans' };

// ---- the site and the account -------------------------------------------------------------------------------------------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2',
  '.png': 'image/png', '.webmanifest': 'application/manifest+json', '.csv': 'text/csv; charset=utf-8',
  '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
};
const isLangue = (rel) => /^content\/(?:langues|sons)\//.test(rel);
/** `mode`: ok, hang (never answers), cut (closes the connection). `overlay`: files of the site that are not those of the build. */
const site = { mode: 'ok', dist: DIST, overlay: new Map(), log: [] };
const hung = new Set();

function read(rel) {
  if (site.overlay.has(rel)) return site.overlay.get(rel);
  const file = path.join(site.dist, rel);
  return file.startsWith(site.dist) && fs.existsSync(file) && !fs.statSync(file).isDirectory() ? fs.readFileSync(file) : null;
}
const web = http.createServer((req, res) => {
  let rel = decodeURIComponent(new URL(req.url, BASE).pathname).slice(1);
  if (rel === '' || rel.endsWith('/')) rel += 'index.html';
  site.log.push(rel);
  if (site.mode === 'hang') { hung.add(req.socket); return; }
  if (site.mode === 'cut') { req.socket.destroy(); return; }
  const data = read(rel);
  if (data === null) { res.writeHead(404).end(); return; }
  const headers = { 'Content-Type': TYPES[path.extname(rel)] ?? 'application/octet-stream', ETag: `"${print(data)}"`, 'Cache-Control': 'public, max-age=0, must-revalidate' };
  if (req.headers['if-none-match'] === headers.ETag) { res.writeHead(304, headers).end(); return; }
  res.writeHead(200, headers).end(data);
});
function network(mode) {
  site.mode = mode;
  cloud.mode = mode;
  for (const socket of hung) socket.destroy();
  hung.clear();
}

/** The files of the weeks, laid over the build: the list names them, as the export does. */
function lay(content = CONTENT) {
  site.overlay.clear();
  if (content === 'non') return;
  const list = JSON.parse(read('content/fichiers.json').toString());
  const more = JSON.parse(fs.readFileSync(path.join(content, 'fichiers.json'), 'utf8'));
  for (const rel of [...Object.keys(more.langues), ...Object.keys(more.sons)]) site.overlay.set(`content/${rel}`, fs.readFileSync(path.join(content, rel)));
  site.overlay.set('content/fichiers.json', Buffer.from(JSON.stringify({ ...list, langues: more.langues, sons: more.sons, version: print(list.version + more.version) })));
  let worker = read('sw.js').toString();                                          // the service worker checks what it keeps
  const bytes = read('content/fichiers.json');
  const entry = /\{url:"content\/fichiers\.json",revision:"[0-9a-f]+"(?:,integrity:"[^"]+")?\}/;
  if (!entry.test(worker)) throw new Error('fichiers.json absent du service worker');
  worker = worker.replace(entry, `{url:"content/fichiers.json",revision:"${createHash('md5').update(bytes).digest('hex')}",integrity:"sha256-${createHash('sha256').update(bytes).digest('base64')}"}`);
  site.overlay.set('sw.js', Buffer.from(worker));
}
const index = () => JSON.parse(read('content/langues/index.json').toString()).langues.find((one) => one.code === 'zh');
const week = (k = 0) => JSON.parse(read(`content/${index().semaines[k].chemin}`).toString());

const cloud = { mode: 'ok', rows: [], seq: 0, password: `mots ${print(String(process.pid))}` };
const accountServer = http.createServer(async (req, res) => {
  const url = new URL(req.url, CLOUD);
  const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*, authorization, apikey, content-type, prefer, x-client-info, x-supabase-api-version', 'Access-Control-Allow-Methods': '*', 'Access-Control-Expose-Headers': '*' };
  const json = (status, body, more = {}) => res.writeHead(status, { ...cors, 'Content-Type': 'application/json', ...more }).end(req.method === 'HEAD' ? undefined : JSON.stringify(body));
  if (cloud.mode === 'hang') { hung.add(req.socket); return; }
  if (cloud.mode === 'cut') { req.socket.destroy(); return; }
  if (req.method === 'OPTIONS') { res.writeHead(204, cors).end(); return; }
  let body = '';
  for await (const piece of req) body += piece;
  body = body === '' ? null : JSON.parse(body);
  if (url.pathname === '/auth/v1/token') {
    json(200, { access_token: 'jeton', refresh_token: 'suite', token_type: 'bearer', expires_in: 3600, expires_at: Math.floor(Date.now() / 1000) + 3600,
      user: { id: 'essai', email: 'essai@example.com', aud: 'authenticated', app_metadata: {}, user_metadata: {}, created_at: '' } });
    return;
  }
  if (url.pathname !== '/rest/v1/qa_events') { json(404, {}); return; }
  if (req.method === 'POST') {
    for (const event of body) {                                                   // the rules of the table, in app/supabase/schema.sql
      if (!/^[a-z_]{3,40}$/.test(event.kind) || Buffer.byteLength(JSON.stringify(event.payload)) > 65_536 || (event.ref_id ?? '').length > 160) { json(400, { code: '23514', message: event.kind }); return; }
    }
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
  phone: { ...VIEWPORTS.phone, viewport: { width: 360, height: 740 }, deviceScaleFactor: 2, colorScheme: 'light' },
  desktop: { ...VIEWPORTS.desktop, colorScheme: 'dark' },
};
const START = new Date('2026-12-28T09:00:00+01:00');                               // a Monday
const DAY = 86_400_000;
let browser;
let shots = 0;
let audited = 0;

async function device(name, options = {}, content = CONTENT) {
  Object.assign(site, { mode: 'ok', dist: DIST, log: [] });
  lay(content);
  Object.assign(cloud, { mode: 'ok', rows: [] });
  return newDevice(name, options);
}
async function newDevice(name, options = {}) {
  const context = await browser.newContext({ ...DEVICES[name], locale: 'fr-FR', timezoneId: 'Europe/Paris', ...options });
  await context.addInitScript(() => {                                             // what the app really plays, seen from its own element
    const heard = [];
    window.essaiSons = heard;
    const play = HTMLMediaElement.prototype.play;
    HTMLMediaElement.prototype.play = function essai() {
      const one = { rate: this.playbackRate, pitch: this.preservesPitch, ended: false, error: null, duration: null };
      heard.push(one);
      this.addEventListener('ended', () => { one.ended = true; one.duration = this.duration; one.rate = this.playbackRate; }, { once: true });
      return play.call(this).catch((error) => { one.error = error.name; throw error; });
    };
  });
  return { name, context, page: await tab(name, context, START) };
}
async function tab(name, context, now) {
  const page = await context.newPage();
  await page.clock.install({ time: now });
  page.on('console', (m) => {
    if (m.type() !== 'error' && m.type() !== 'warning') return;
    if (/Failed to load resource|ERR_|integrity|Failed to find a valid digest|fetching the script|A bad HTTP response|CORS policy/.test(m.text())) return;     // the network this script breaks
    fail(`${name} : console ${m.type()} « ${m.text()} »`);
  });
  page.on('pageerror', (e) => fail(`${name} : erreur JavaScript « ${e.message} »`));
  return page;
}
async function reopen(it, now) {
  const before = it.page;
  it.page = await tab(it.name, it.context, now);
  await before.close();
}
async function shoot(page, name, full = false) {
  shots += 1;
  await settle(page);
  await page.screenshot({ path: path.join(OUT, `${String(shots).padStart(2, '0')}-${name}.png`), fullPage: full });
}
async function audit(page, where) {
  await auditText(page, where);
  await checkOverflow(page, where);
  const seen = await page.evaluate(({ han, lang }) => {
    const bad = { untold: [], small: [], cut: [] };
    const walk = document.createTreeWalker(document.querySelector('.qa-main'), NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      const node = walk.currentNode;
      if (new RegExp(han).test(node.data) && !node.parentElement.closest(`[lang="${lang}"], [data-signe], script, style`)) bad.untold.push(node.data.trim().slice(0, 30));
    }
    for (const one of document.querySelectorAll('.lg button, .lg a, .lg input, .lg select')) {
      const box = one.getBoundingClientRect();
      if (box.width === 0 || one.matches('.qa-back, .qa-link, .lg-retour, .qa-icon-btn, input[type="checkbox"]')) continue;
      if (box.height < 43.5) bad.small.push(`${one.textContent.trim().slice(0, 24)} ${Math.round(box.height)} px`);
      if (one.scrollWidth > one.clientWidth + 1) bad.cut.push(one.textContent.trim().slice(0, 30));
    }
    return bad;
  }, { han: (WRITING[told.code] ?? /(?!)/).source, lang: told.lang });
  if (seen.untold.length) fail(`${where} : chinois sans langue déclarée « ${seen.untold.join(' | ')} »`);
  if (seen.small.length) fail(`${where} : cible trop petite, ${seen.small.join(', ')}`);
  if (seen.cut.length) fail(`${where} : texte coupé, ${seen.cut.join(', ')}`);
  if (await page.locator('.qa-main .qa-btn-primary:visible').count() > 1) fail(`${where} : plus d'un bouton principal`);
  if (!AXE) return;
  await settle(page);                                                             // colours are read once the card is there, not while it rises
  if (!(await page.evaluate(() => typeof window.axe !== 'undefined'))) await page.addScriptTag({ path: path.resolve(AXE) });
  const found = await page.evaluate(async () => (await window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'] }))
    .violations.map((v) => `${v.id} : ${v.nodes.slice(0, 3).map((n) => `${n.target.join(' ')} ${n.any[0]?.message ?? ''}`).join(' | ')}`));
  audited += 1;
  for (const v of found) fail(`${where} : accessibilité, ${v}`);
}
const deviceLog = (page) => page.evaluate(() => new Promise((resolve, reject) => {
  const open = indexedDB.open('quant-academy-v2');
  open.onerror = () => reject(open.error);
  open.onsuccess = () => {
    const ask = open.result.transaction('events').objectStore('events').getAll();
    ask.onsuccess = () => { open.result.close(); resolve(ask.result); };
  };
}));
const heard = (page) => page.evaluate(() => window.essaiSons);

// ---- the cards -----------------------------------------------------------------------------------------------------------

const slot = async (page) => page.locator('.qa-lesson').evaluate((one) => ({ kind: one.dataset.slot, key: one.dataset.cle, court: one.dataset.court === 'true' }));
const primary = (page) => page.locator('.qa-main [data-primary="true"]');
/** The main button, once it takes a touch. */
async function go(page, name) {
  const button = name ? primary(page).filter({ hasText: name }) : primary(page);
  await button.waitFor({ timeout: 8000 });
  await page.waitForFunction(() => { const b = document.querySelector('.qa-main [data-primary="true"]'); return b && !b.disabled && b.getAttribute('aria-disabled') !== 'true'; }, null, { timeout: 8000 });
  await button.click();
}
const moved = (page, key) => page.waitForFunction((was) => document.querySelector('.qa-lesson')?.dataset.cle !== was, key, { timeout: 10_000 });
/** Nothing of the language can be read yet on this card. */
async function mute(page, where) {
  const text = await page.locator('article.qa-card').evaluate((one) => {
    const copy = one.cloneNode(true);
    copy.querySelectorAll('.sr-only').forEach((n) => n.remove());
    return copy.textContent;
  });
  if (HAN.test(text) || await page.locator('article.qa-card .lg-pinyin, article.qa-card .lg-han').count() > 0) fail(`${where} : du texte chinois avant l'écoute « ${clean(text).slice(0, 80)} »`);
}

/** A question: the sound, then the right answer (or a wrong one first). */
async function question(page, data, id, { wrong = false, where, shots: take }) {
  const part = data.questions[id].parts[0];
  const texte = Object.values(data.jours.flatMap((j) => j.etapes.flatMap((e) => e.cartes))).find((c) => c.ref === id || c.refs?.includes(id))?.body_md ?? '';
  if (!HAN.test(texte)) await mute(page, where);
  if (data.questions[id].sons.length > 0) {
    await page.locator('[data-action="ecouter"]').first().click();
    await page.waitForFunction(() => document.querySelector('.qa-choice:not(:disabled)') !== null, null, { timeout: 8000 });
  }
  if (take) await shoot(page, `${take}-avant`);
  await audit(page, `${where}, avant`);
  const good = part.choix.findIndex((c) => c.correct);
  const bad = part.choix.findIndex((c) => !c.correct);
  const give = async (k) => {
    await page.locator(`.qa-choice[data-choix="${k}"]`).click();
    if (part.choix[k].son !== undefined) await go(page, 'Choisir ce son');
  };
  if (wrong) {
    await give(bad);
    if (take) await shoot(page, `${take}-erreur`);
  }
  if (await page.locator(`.qa-choice[data-choix="${good}"]:not(:disabled)`).count() > 0 && await page.locator('.qa-choice[data-state="correct"]').count() === 0) await give(good);
  await page.locator('.qa-choice[data-state="correct"]').waitFor();
  if (take) await shoot(page, `${take}-apres`);
  await audit(page, `${where}, après`);
  await go(page);
}

async function serie(page, { errors = 1, where, take, max = 200 }) {
  let missed = 0;
  for (let k = 0; k < max && await page.locator('.lg-reponses').count() > 0; k += 1) {
    if (k === 0) {
      await page.locator('[data-action="ecouter"]').click();
      await page.waitForFunction(() => document.querySelector('.lg-reponse:not(:disabled)') !== null);
      if (take) await shoot(page, `${take}-serie`);
      await audit(page, `${where}, série`);
    }
    const before = await page.locator('.lg-serie-tete .qa-hint').textContent();
    await page.waitForFunction(() => document.querySelector('.lg-reponse:not(:disabled)') !== null || document.querySelector('.lg-bilan') !== null, null, { timeout: 8000 });
    if (await page.locator('.lg-bilan').count() > 0) break;
    await wait(250);
    await page.locator('.lg-reponse').first().click();
    // Touched before the sound has started, the app plays it and waits: touch again, as a student would.
    for (let tries = 0; ; tries += 1) {
      const seen = page.waitForFunction(() => document.querySelector('.lg-reponse[data-state]') !== null, null, { timeout: tries < 3 ? 3000 : 8000 });
      if (await seen.then(() => true, (error) => { if (tries >= 3) throw error; return false; })) break;
      await page.locator('.lg-reponse').first().click();
    }
    if (await page.locator('.lg-reponse[data-state="wrong"]').count() > 0) {
      missed += 1;
      if (missed === 1) {
        if (take) await shoot(page, `${take}-serie-erreur`);
        await audit(page, `${where}, série, erreur`);
      }
      await go(page, 'Suivant');
    }
    await page.waitForFunction((was) => document.querySelector('.lg-bilan') !== null || document.querySelector('.lg-serie-tete .qa-hint')?.textContent !== was || document.querySelector('.lg-reponse[data-state]') === null, before, { timeout: 8000 });
  }
  if (errors > 0 && missed === 0) console.log(`  note   ${where} : aucune erreur dans la série`);
  return missed;
}

/** A series of prices where nothing is understood: two wrong tries, then the price is given. */
async function seriePrix(page, one, { where, take }) {
  const rank = () => page.locator('.lg-serie-tete .qa-hint').textContent();
  await page.locator('[data-action="ecouter"]:not(:disabled)').click();
  for (let k = 0; await page.locator('.lg-bilan').count() === 0; k += 1) {
    const was = await rank();
    const field = page.locator('[data-champ="prix"]');
    await page.waitForFunction(() => window.essaiSons.at(-1)?.ended === true, null, { timeout: 8000 });
    if (k === 0 && take) await shoot(page, `${take}-serie`);
    if (HAN.test(await page.locator('.lg-prix').textContent())) fail(`${where} : la réponse se voit avant l'essai`);
    for (const nth of [1, 2]) {
      await field.fill('1');
      await field.press('Enter');
      // Answered before the sound has started, the app plays it and waits: answer again, as a student would.
      for (let tries = 0; nth === 1; tries += 1) {
        const told = page.waitForFunction(() => /Essaie encore/.test(document.querySelector('.lg-dit-serie')?.textContent ?? ''), null, { timeout: tries < 3 ? 4000 : 30_000 });
        if (await told.then(() => true, (error) => { if (tries >= 3) throw error; return false; })) break;
        await field.press('Enter');
      }
    }
    await page.locator('[data-reponse-donnee]').waitFor();
    if (k === 0 && take) await shoot(page, `${take}-serie-erreur`);
    if (k === 0) await audit(page, `${where}, prix donné`);
    const given = Number(await page.locator('.lg-prix-nombre').textContent());
    if (!one.serie.prix.includes(given)) fail(`${where} : prix hors de la carte, ${given}`);
    await wait(400);
    await field.press('Enter');
    await page.waitForFunction((before) => document.querySelector('.lg-bilan') !== null || document.querySelector('.lg-serie-tete .qa-hint')?.textContent !== before, was);
  }
}

/** One card, as a student who does all of it. `quick`: only what lets him go on. */
async function card(page, data, { quick = false, name = '', wrong = false } = {}) {
  const { key } = await slot(page);
  const one = data.jours.flatMap((jour) => jour.etapes.flatMap((etape) => etape.cartes)).find((c) => c.id === key);
  const where = `carte ${one.kind} ${key.split('.').at(-1)}`;
  const take = name === '' ? '' : `${name}-${key.split('.').at(-1)}-${one.kind}`;
  if (one.kind === 'ecouter' && one.serie) {
    if (one.serie.prix) await seriePrix(page, one, { where, take }); else await serie(page, { where, take });
    if (take) await shoot(page, `${take}-bilan`);
    await go(page);
  } else if (one.kind === 'ecouter' || one.kind === 'predire') await question(page, data, one.ref, { wrong: wrong && one.kind === 'ecouter', where, shots: take });
  else if (one.kind === 'recap') {
    for (const [k, ref] of one.refs.entries()) await question(page, data, ref, { where, shots: k === 0 ? take : '' });
    if (one.refs.length > 1) await go(page);
  } else if (one.kind === 'carte') {
    if ((one.elements ?? []).length > 0 && !HAN.test(one.body_md)) await mute(page, where);
    if (take) await shoot(page, `${take}-avant`);
    for (const button of quick ? [] : await page.locator('.lg-elements [data-action="petit-son"]').all()) {
      await button.click();
      await page.waitForFunction(() => document.querySelector('.lg-petit[data-etat="son"]') === null, null, { timeout: 15_000 });
    }
    if (!quick && await page.locator('.lg-elements .lg-texte[data-ouvert="false"]').count() > 0) fail(`${where} : un mot écouté reste caché`);
    if (take) await shoot(page, `${take}-apres`, true);
    await audit(page, where);
    await go(page);
  } else if (one.kind === 'repeter') {
    for (let k = 0; k < one.elements.length; k += 1) {
      if (k === 0 && !quick) {
        if (await page.locator('.lg-texte[data-ouvert="true"]').count() > 0) fail(`${where} : le texte est là avant l'écoute`);
        if (take) await shoot(page, `${take}-avant`);
        await page.locator('[data-action="repeter"]').click();
        await page.locator('.lg-rond[data-etat="voix"]').waitFor({ timeout: 15_000 });
        if (take) await shoot(page, `${take}-a-toi`);
        await audit(page, where);
        await page.waitForFunction((n) => document.querySelectorAll('.lg-points > i[data-fait]').length === n && document.querySelector('.lg-rond[data-etat="repos"]') !== null, one.fois, { timeout: 60_000 });
      }
      await go(page);
    }
  } else if (one.kind === 'dialogue') {
    if (!quick && take) await shoot(page, `${take}-avant`);
    if (await page.locator('.lg-replique-py').count() > 0) fail(`${where} : le texte est là avant l'écoute`);
    for (let k = 0; k < one.passes.length; k += 1) {
      if (k === 0 || !quick) {
        await page.locator('[data-action="dialogue"]').click();
        if (one.passes[k].mode !== 'ecoute' && take) {
          await page.locator(`.lg-rond[data-etat="${one.passes[k].mode === 'ensemble' ? 'son' : 'voix'}"]`).waitFor({ timeout: 20_000 });
          if (k < 3) await shoot(page, `${take}-passe-${one.passes[k].mode}`);
          await audit(page, `${where}, ${one.passes[k].mode}`);
        }
        await page.locator('.lg-rond[data-etat="repos"]').waitFor({ timeout: 90_000 });
      }
      await go(page);
    }
  } else if (one.kind === 'dire') {
    if (take) await shoot(page, `${take}-avant`, true);
    if (!quick) {
      for (const button of await page.locator('.lg-prise').all()) await button.click();
      if (await page.locator('[data-action="modele"]').count() > 0) await page.locator('[data-action="modele"]').click();
      for (const row of await page.locator('.qa-check-row').all()) await row.click();
      if (take) await shoot(page, `${take}-apres`, true);
    }
    await audit(page, where);
    await go(page);
  }
  await moved(page, key);
}

/** The words of « Réviser », right each time but the first one. */
async function words(page, data, take) {
  await page.locator('[data-rang] article, [data-kind="mots-fin"]').first().waitFor({ timeout: 30_000 });      // the words come after their sounds
  let n = 0;
  for (; await page.locator('[data-rang] article').count() > 0; n += 1) {
    const kind = await page.locator('article.qa-card').getAttribute('data-kind');
    const key = await page.locator('article.qa-card').getAttribute('data-card');
    const rank = await page.locator('[data-rang]').getAttribute('data-rang');
    await mute(page, `mot ${n + 1}`);
    if (kind === 'mot-1') {
      await page.locator('[data-action="ecouter"]').click();
      if (take && n === 0) await shoot(page, `${take}-mot-entendu`);
      if (n === 0) for (const button of await page.locator('.qa-choice').all()) { if (await button.getAttribute('data-mot') !== key) await button.click(); }
      else await page.locator(`.qa-choice[data-mot="${key}"]`).click();
      if (take && n === 0) await shoot(page, `${take}-mot-entendu-apres`);
      if (n < 2) await audit(page, 'mot entendu');
      await go(page);
    } else {
      if (take && !words.said) await shoot(page, `${take}-mot-a-dire`);
      await go(page);
      if (take && !words.said) await shoot(page, `${take}-mot-dit`);
      if (!words.said) await audit(page, 'mot dit');
      words.said = true;
      await page.locator('[data-note="good"]').click();
    }
    await page.waitForFunction((was) => document.querySelector('[data-rang]')?.getAttribute('data-rang') !== was, rank, { timeout: 8000 });
    if (n > 60) { fail('la file de mots ne finit pas'); break; }
  }
  return n;
}

/** From where the page is to the end of the day. */
async function day(page, data, { quick = false, name = '', until: stop = null, wrong = true } = {}) {
  for (let guard = 0; guard < 80; guard += 1) {
    const now = await slot(page);
    if (now.kind === 'fin' || now.key === stop) return now;
    if (now.kind === 'carte') await card(page, data, { quick, name, wrong });
    else if (now.kind === 'mots') {
      await words(page, data, name);
      if (name) await shoot(page, `${name}-mots-fin`);
      await go(page);
      await moved(page, now.key);
    } else {
      if (name) await shoot(page, `${name}-pause`);
      await audit(page, 'pause');
      await page.locator('[data-action="continuer"]').click();
      await moved(page, now.key);
    }
  }
  throw new Error('la journée ne finit pas');
}

async function first(page) {
  await page.goto(`${BASE}#/`);
  await page.locator('.qa-goal', { hasText: '25 h' }).click();
  await page.waitForSelector('.qa-hero');
}
/** The first questions, left as they are. */
async function skip(page) {
  await page.goto(`${BASE}#/langues/zh`);
  await begin(page);
}
/** « Commencer » opens day 1 at once; back to the page of the language. */
async function begin(page) {
  await page.locator('[data-ecran="questions"] [data-action="enregistrer"]').click();
  await page.waitForURL(/#\/langues\/zh\/.+/);
  await page.goto(`${BASE}#/langues/zh`);
  await page.locator('.qa-hero[data-hero]').waitFor();
}
const open = async (page) => {
  await page.locator('.qa-hero [data-action="continuer"]').click();
  await page.locator('.qa-lesson[data-slot]').waitFor();
};

// ---- the steps -----------------------------------------------------------------------------------------------------------

async function autres(name) {
  const list = JSON.parse(read('content/langues/index.json').toString()).langues.filter((one) => one.fiche && one.semaines.length > 0);
  if (list.length === 0) { console.log('  note   aucune autre langue écrite dans ce contenu'); return; }
  for (const one of list.filter((l) => LANGUES.length === 0 || LANGUES.includes(l.code))) {
    Object.assign(told, { code: one.code, lang: one.lang });
    const it = await device(name);
    await it.context.addInitScript(() => {                                        // three times faster: every sound is still played to its end
      const rate = Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype, 'playbackRate');
      Object.defineProperty(HTMLMediaElement.prototype, 'playbackRate', { ...rate, set(value) { rate.set.call(this, value * 3); } });
    });
    const { page } = it;
    const data = JSON.parse(read(`content/${one.semaines[0].chemin}`).toString());
    await page.goto(`${BASE}#/langues/${one.code}`);
    await page.locator('.qa-main .qa-btn-primary').first().waitFor();
    await shoot(page, `${name}-${one.code}-page`, true);
    await audit(page, `${one.titre}, sa page`);
    await page.locator('.qa-main .qa-btn-primary').first().click();
    await page.locator('.qa-lesson[data-slot]').waitFor();
    await day(page, data, { name: `${name}-${one.code}` });
    await shoot(page, `${name}-${one.code}-fin`, true);
    const heard = await page.evaluate(() => window.essaiSons.map((x) => ({ ...x })));
    check(heard.length > 30 && heard.every((x) => x.error === null || x.error === 'AbortError'), `${one.titre} : jour 1 joué jusqu'au bout, ${heard.length} sons`, JSON.stringify(heard.filter((x) => x.error).slice(0, 2)));
    await page.goto(`${BASE}#/langues`);
    await page.locator('.lg-carte').first().waitFor();
    check(!/mots? à revoir/.test(await page.locator('.qa-main').innerText()), `${one.titre} : ses mots n'entrent pas dans les révisions`);
    await it.context.close();
  }
  Object.assign(told, { code: 'zh', lang: 'zh-Hans' });
}

async function sons(name) {
  const it = await device(name);
  await it.page.goto(`${BASE}#/`);
  const data = week();
  const bytes = read(`content/${data.sons.chemin}`);
  check(bytes.length === data.sons.octets && print(bytes) === data.sons.empreinte, `paquet de ${Object.keys(data.sons.table).length} sons, entier`);
  const heardAll = await it.page.evaluate(async ({ url, table }) => {
    const all = await (await fetch(url)).arrayBuffer();
    const audio = new OfflineAudioContext(1, 44_100, 44_100);
    const out = [];
    for (const [key, one] of Object.entries(table)) {
      try {
        const sound = await audio.decodeAudioData(all.slice(one.debut, one.debut + one.octets));
        const wave = sound.getChannelData(0);
        let peak = 0;
        for (const value of wave) peak = Math.max(peak, Math.abs(value));
        out.push({ key, ms: Math.round(sound.duration * 1000), said: one.duree_ms, peak });
      } catch (error) { out.push({ key, error: error.message }); }
    }
    return out;
  }, { url: `content/${data.sons.chemin}`, table: data.sons.table });
  const broken = heardAll.filter((one) => one.error);
  check(broken.length === 0, `${heardAll.length - broken.length} sons décodés par le navigateur`, broken.map((one) => one.key).join(', '));
  const silent = heardAll.filter((one) => !one.error && one.peak < 0.02);
  check(silent.length === 0, 'aucun son muet', silent.map((one) => one.key).join(', '));
  const long = heardAll.filter((one) => !one.error && Math.abs(one.ms - one.said) > 120);
  check(long.length === 0, 'durées annoncées justes', long.map((one) => `${one.key} ${one.ms}/${one.said}`).join(', '));
  await it.context.close();
}

async function jour(name) {
  const it = await device(name);
  const { page } = it;
  const data = week();
  const days = index().semaines.flatMap((one) => one.jours);
  await first(page);
  await page.locator('a.qa-geste[data-langue]').waitFor();
  await shoot(page, `${name}-accueil`, true);
  await page.goto(`${BASE}#/cours/parcours`);
  await page.locator('[data-block="langue"]').waitFor();
  check(await page.locator('.qa-tabbar a').count() === 5 && await page.locator('.qa-rail .qa-tab').count() === 7, 'cinq onglets en bas sur téléphone, sept dans la barre sur ordinateur (le Carnet et le Studio en plus)');
  const minutes = Number(await page.locator('[data-block="langue"]').getAttribute('data-minutes'));
  const total = clean(await page.locator('#qa-blocks + .qa-hint').textContent());
  const each = await page.locator('[data-block] .qa-num.qa-hint').allTextContents();
  const mins = (text) => { const m = /(?:(\d+) h)? ?(?:(\d+)(?: min)?)?$/.exec(clean(text).split(' / ').at(-1)); return Number(m[1] ?? 0) * 60 + Number(m[2] ?? 0); };
  const said = mins(/^(.*?) aujourd'hui/.exec(total)[1]);
  const sum = each.reduce((n, text) => n + mins(text), 0);
  check(minutes === days[0].duree_min && said === sum, `le chinois (${minutes} min) est dans le total : ${said} min pour ${each.length} blocs`, `somme ${sum}`);
  await shoot(page, `${name}-aujourdhui`, true);
  await audit(page, 'Aujourd\'hui');

  await page.goto(`${BASE}#/`);
  await page.locator('a.qa-geste[data-langue]').click();
  await page.locator('[data-ecran="questions"]').waitFor();
  await page.locator('[data-plier="questions"] > summary').click();
  await page.locator('[autocomplete="given-name"]').fill('Alix');
  await page.locator('[data-motif="stage"]').click().catch(() => undefined);
  await page.locator('[data-champ="depart"]').fill('2027-05-10');
  await page.locator('[data-champ="aliment"]').fill('arachide');
  await page.locator('[data-action="objectif"]').click();
  await shoot(page, `${name}-questions`, true);
  await audit(page, 'premières questions');
  await begin(page);
  check(await until(async () => /Départ dans 133 jours/.test(clean(await page.locator('.qa-main').textContent())), 3000), 'jours avant le départ, donnés par l\'étudiant');
  const settings = (await deviceLog(page)).filter((event) => event.kind === 'settings_changed').map((event) => event.payload);
  check(settings.some((one) => one.langue_depart === '2027-05-10' && one.langue_motif === 'stage' && one.objectif_h === 27), 'départ, motif et objectif dans le journal');
  check(!/Alix|arachide/.test(JSON.stringify(await deviceLog(page))), 'ni prénom ni aliment dans le journal');
  await shoot(page, `${name}-accueil`, true);
  await audit(page, 'accueil du chinois');

  await open(page);
  check(await page.locator('.qa-tabbar').isHidden(), 'la séance est seule à l\'écran');
  await shoot(page, `${name}-j1-debut`);
  const middle = data.jours[0].etapes[1].cartes[1].id;
  await day(page, data, { name: `${name}-j1`, until: middle });
  const spot = (await slot(page)).key;
  await reopen(it, new Date(START.getTime() + 20 * 60_000));
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('.qa-hero .lg-partie').first().waitFor();
  check(clean(await it.page.locator('.qa-hero [data-action="continuer"]').textContent()) === 'Reprendre', 'app rouverte : « Reprendre »');
  await shoot(it.page, `${name}-accueil-reprise`);
  await open(it.page);
  check((await slot(it.page)).key === spot, 'reprise à la carte quittée', `${(await slot(it.page)).key} au lieu de ${spot}`);
  await day(it.page, data, { name: `${name}-j1`, wrong: true });
  await it.page.locator('#lg-fin').waitFor();
  await shoot(it.page, `${name}-j1-fin`, true);
  await audit(it.page, 'fin du jour');
  check(await it.page.locator('[data-action="jai-parle"]').count() === 0, 'minutes parlées : rien de choisi d\'avance');
  await it.page.locator('.lg-declarer [data-minutes="5"]').click();
  await it.page.locator('[data-action="jai-parle"]').click();
  await wait(400);
  const log = await deviceLog(it.page);
  const kinds = new Map();
  for (const event of log) kinds.set(event.kind, (kinds.get(event.kind) ?? 0) + 1);
  check(kinds.get('dose_done') === 1 && kinds.get('time_declared') === 1 && (kinds.get('scene_checked') ?? 0) > 0 && (kinds.get('listen_answered') ?? 0) > 0,
    `journal : ${[...kinds].map(([kind, n]) => `${n} ${kind}`).join(', ')}`);
  const forbidden = ['card_answered', 'card_started', 'review_answered', 'quiz_submitted', 'exercise_answered'].filter((kind) => kinds.has(kind));
  check(forbidden.length === 0, 'aucun événement de cours', forbidden.join(', '));
  const played = await heard(it.page);
  const wrongly = played.filter((one) => one.error !== null && one.error !== 'AbortError');          // AbortError: another sound was asked for
  check(played.filter((one) => one.ended).length > 10 && wrongly.length === 0, `${played.filter((one) => one.ended).length} sons joués jusqu'au bout par la balise audio`, wrongly.map((one) => one.error).join(', '));

  await it.page.goto(`${BASE}#/`);
  const dit = clean(await it.page.locator('a.qa-geste[data-langue]').textContent());
  await it.page.goto(`${BASE}#/cours/parcours`);
  await it.page.locator('[data-block="langue"]').waitFor();
  const row = clean(await it.page.locator('[data-block="langue"]').textContent());
  check(/Jour 1 fait/.test(dit) && !/ 0 min \//.test(row), `« ${row} »`);
  await shoot(it.page, `${name}-aujourdhui-apres`, true);
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('[data-etat="fait"]').first().waitFor();
  await shoot(it.page, `${name}-accueil-fait`, true);
  await audit(it.page, 'accueil, jour fait');
  await it.page.goto(`${BASE}#/moi`);
  const kept = await it.page.waitForFunction(() => document.querySelector('[data-langues]')?.getAttribute('data-langues') === 'tout', null, { timeout: 40_000 }).then(() => true).catch(() => false);
  check(kept, 'le chinois est gardé tout seul', clean(await it.page.locator('[data-langues]').textContent()));
  check(/Rien encore/.test(clean(await it.page.locator('[aria-labelledby="qa-retention"]').textContent())), '« Ce que tu retiens » ne bouge pas');
  await it.page.locator('[data-langues] summary').click();
  await it.page.locator('[data-langues]').scrollIntoViewIfNeeded();
  await shoot(it.page, `${name}-moi`);
  await audit(it.page, 'Moi');
  await it.context.close();
}

async function lendemain(name) {
  const it = await device(name, { reducedMotion: 'reduce' });
  const data = week();
  await first(it.page);
  await skip(it.page);
  await open(it.page);
  await day(it.page, data, { quick: true });
  await it.page.locator('#lg-fin').waitFor();
  await reopen(it, new Date(START.getTime() + DAY));
  await it.page.goto(`${BASE}#/langues/zh/mots`);
  await it.page.locator('[data-ecran="mots"]').waitFor();
  await shoot(it.page, `${name}-mots`, true);
  await audit(it.page, 'Mes mots');
  await it.page.goto(`${BASE}#/langues/zh`);
  const two = data.jours[1];
  await it.page.locator(`.qa-hero[data-hero="${two.id}"]`).waitFor();
  check(await it.page.locator('.lg-partie').count() === new Set(two.etapes.map((one) => one.moment)).size, 'le jour 2 en ses moments');
  await shoot(it.page, `${name}-accueil-j2`, true);
  await it.page.locator('.qa-hero [data-action="jour-court"]').click();
  await it.page.locator('.qa-hero[data-court="true"]').waitFor();
  await it.page.locator('.lg-partie[data-partie="matin"], .lg-partie').first().waitFor();
  await shoot(it.page, `${name}-accueil-court`);
  await audit(it.page, 'jour court');
  await it.page.locator('.qa-hero [data-action="jour-court"]').click();
  await it.page.locator('.qa-hero:not([data-court])').waitFor();
  await open(it.page);
  words.said = false;
  await day(it.page, data, { name: `${name}-j2` });
  const log = await deviceLog(it.page);
  const reviewed = log.filter((event) => event.kind === 'word_reviewed').map((event) => event.payload);
  check(reviewed.length > 0 && reviewed.some((one) => one.sens === 1 && one.note === 'again') && new Set(reviewed.map((one) => `${one.item} ${one.sens}`)).size === reviewed.length,
    `${reviewed.length} mots revus, une note chacun : ${JSON.stringify(reviewed[0])}`);
  check(log.filter((event) => event.kind === 'dose_done').length === 2, 'deux jours faits');

  await it.page.goto(`${BASE}#/langues/zh/oreille`);
  await it.page.locator('[data-ecran="oreille"]').waitFor();
  await shoot(it.page, `${name}-oreille`);
  await audit(it.page, 'Oreille');
  await it.page.locator('button', { hasText: '3 min' }).click();
  await it.page.locator('[data-action="serie"]').click();
  await serie(it.page, { where: 'Oreille', take: `${name}-oreille`, max: 12 });
  await it.page.locator('[data-action="arreter-serie"]').click();
  await it.page.locator('[data-bilan]').waitFor();
  await shoot(it.page, `${name}-oreille-bilan`, true);
  const listens = (await deviceLog(it.page)).filter((event) => event.kind === 'listen_answered' && event.payload.serie === 'zh.oreille');
  check(listens.length === 1 && listens[0].payload.ecoutes >= 10, `une série, un événement : ${JSON.stringify(listens[0]?.payload)}`);
  check(await it.page.locator('.lg-paires > li').count() > 0 || listens[0].payload.paires_ratees.length === 0, 'paires ratées à l\'écran');

  // With the keys alone: space plays, a digit answers, Enter goes on.
  await reopen(it, new Date(START.getTime() + 2 * DAY));
  await it.page.goto(`${BASE}#/langues/zh/oreille`);
  await it.page.locator('[data-action="serie"]:not(:disabled)').focus();
  await it.page.keyboard.press('Enter');
  await it.page.locator('.lg-reponses').waitFor();
  await it.page.keyboard.press(' ');
  await it.page.waitForFunction(() => document.querySelector('.lg-reponse:not(:disabled)') !== null);
  await wait(300);
  await it.page.keyboard.press('1');
  check(await it.page.waitForFunction(() => document.querySelector('.lg-reponse[data-state]') !== null, null, { timeout: 5000 }).then(() => true).catch(() => false), 'au clavier : espace, puis 1');
  const still = await it.page.evaluate(() => [...document.getAnimations()].filter((one) => one.effect.getTiming().iterations === Infinity).length);
  check(still === 0, 'mouvement réduit : rien ne bouge sans fin', String(still));
  await it.context.close();
}

async function coupure(name) {
  const it = await device(name);
  const data = week();
  await first(it.page);
  await skip(it.page);
  await it.page.goto(`${BASE}#/moi`);
  await it.page.waitForFunction(() => document.querySelector('[data-langues]')?.getAttribute('data-langues') === 'tout' && document.querySelector('.qa-courses')?.getAttribute('data-courses') === 'tout', null, { timeout: 90_000 });
  for (const mode of ['hang', 'cut']) {
    network(mode);
    site.log = [];
    await reopen(it, new Date(START.getTime() + (mode === 'cut' ? 3600_000 : 60_000)));
    await it.page.goto(`${BASE}#/langues/zh`);
    await it.page.locator('.qa-hero[data-hero]').waitFor({ timeout: 10_000 });
    await open(it.page);
    await it.page.waitForFunction(() => document.querySelector('.qa-lesson[data-sons="pret"]') !== null, null, { timeout: 10_000 });
    if (mode === 'hang') await day(it.page, data, { until: data.jours[0].etapes[2].cartes[1].id });
    else {
      await day(it.page, data);                                                     // from the card left when the site was mute
      await it.page.locator('#lg-fin').waitFor();
    }
    const played = await heard(it.page);
    check(played.some((one) => one.ended && one.duration > 0), `réseau ${mode === 'cut' ? 'coupé : la séance va au bout' : 'muet : la séance avance'}, ${played.filter((one) => one.ended).length} sons joués`);
    check(await it.page.locator('[role="alert"]').count() === 0, 'aucun message de panne');
  }
  await shoot(it.page, `${name}-hors-connexion`);
  network('ok');
  await it.context.close();
}

async function parties(name) {
  const it = await device(name, { reducedMotion: 'reduce' });
  const data = week();
  await first(it.page);
  await skip(it.page);
  await open(it.page);
  await day(it.page, data, { quick: true });
  await reopen(it, new Date(START.getTime() + DAY + 11 * 3600_000));                 // the next day, 20:00: the evening first
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('.lg-partie[data-partie="soir"]').click();
  await it.page.locator('.qa-lesson[data-slot]').waitFor();
  words.said = false;
  for (let guard = 0; guard < 40 && !/\.fin$/.test((await slot(it.page)).key); guard += 1) await card(it.page, data, { quick: true });
  const doses = async () => (await deviceLog(it.page)).filter((event) => event.kind === 'dose_done').length;
  const said = clean(await it.page.locator('.lg-pause').textContent());
  check(/Il reste le matin/.test(said) && await doses() === 1, `le soir d'abord : le jour n'est pas fini, « ${said.slice(0, 70)} »`);
  await shoot(it.page, `${name}-soir-dabord`);
  await audit(it.page, 'soir fait avant le matin');
  await it.page.locator('[data-action="arreter"]').click();
  await it.page.locator('.lg-partie[data-partie="soir"][data-etat="fait"]').waitFor();
  check(await it.page.locator('.lg-partie[data-partie="matin"][data-etat="fait"]').count() === 0, 'le matin sauté n\'est pas coché');
  await shoot(it.page, `${name}-accueil-soir-fait`);
  await reopen(it, new Date(START.getTime() + DAY + 15.5 * 3600_000));               // 00:30
  await it.page.goto(`${BASE}#/langues/zh`);
  await open(it.page);
  await day(it.page, data, { quick: true });
  await it.page.locator('#lg-fin').waitFor();
  check(await doses() === 2, 'le reste fait, le jour est fini');
  await it.page.locator('[data-action="retour"]').click();
  await it.page.locator('.qa-hero[data-hero="zh.J2"]').waitFor();
  check(/C'est fait pour aujourd'hui/.test(clean(await it.page.locator('.qa-hero').textContent())), 'fini à minuit et demi : il compte pour la veille');
  check(await it.page.locator('[data-mots]').getAttribute('data-mots') === '0', 'ses mots ne reviennent pas la même nuit');
  await it.context.close();
}

async function misajour(name) {
  const it = await device(name, { reducedMotion: 'reduce' });
  const data = week();
  const { chemin } = data.sons;
  await first(it.page);
  await skip(it.page);
  await it.page.goto(`${BASE}#/moi`);
  await it.page.waitForFunction(() => document.querySelector('[data-langues]')?.getAttribute('data-langues') === 'tout', null, { timeout: 60_000 });
  // The site is published again: other sounds, at another address. The device knows the new list, and the bundle never comes.
  const sounds = Buffer.concat([read(`content/${chemin}`), Buffer.from([0])]);
  const next = `sons/zh/S1.${print(sounds).slice(0, 8)}.bin`;
  const changed = Buffer.from(JSON.stringify({ ...data, titre: 'Semaine corrigée', sons: { ...data.sons, chemin: next, octets: sounds.length, empreinte: print(sounds) } }));
  const info = index().semaines[0];
  const list = JSON.parse(read('content/fichiers.json').toString());
  list.langues[info.chemin] = [print(changed), changed.length, changed.length];
  delete list.sons[chemin];
  list.sons[next] = [print(sounds), sounds.length, sounds.length];
  await it.context.route('**/content/fichiers.json', (route) => route.fulfill({ contentType: 'application/json', body: JSON.stringify(list) }));
  site.overlay.set(`content/${info.chemin}`, changed).set(`content/${chemin}`, null);
  await it.page.evaluate(async (body) => {                                            // the list this app now carries
    for (const name of await caches.keys()) for (const request of await (await caches.open(name)).keys()) {
      if (request.url.includes('content/fichiers.json')) await (await caches.open(name)).put(request, new Response(body, { headers: { 'content-type': 'application/json' } }));
    }
  }, JSON.stringify(list));
  await reopen(it, new Date(START.getTime() + 3600_000));
  await it.page.goto(`${BASE}#/langues/zh`);
  await open(it.page);
  const ready = await it.page.waitForFunction(() => document.querySelector('.qa-lesson[data-sons="pret"]') !== null, null, { timeout: 25_000 }).then(() => true).catch(() => false);
  check(ready && site.log.includes(`content/${next}`), 'semaine corrigée, sons neufs absents : la semaine d\'avant s\'ouvre avec ses sons');
  check(await it.page.locator('[role="alert"]').count() === 0, 'aucun message de panne');
  await day(it.page, data, { quick: true, until: data.jours[0].etapes[2].cartes[0].id });
  site.overlay.set(`content/${next}`, sounds);
  await reopen(it, new Date(START.getTime() + 2 * 3600_000));
  await it.page.goto(`${BASE}#/moi`);
  const kept = await it.page.waitForFunction(() => document.querySelector('[data-langues]')?.getAttribute('data-langues') === 'tout', null, { timeout: 40_000 }).then(() => true).catch(() => false);
  const cached = () => it.page.evaluate(async () => (await (await caches.open('qa-langues')).keys()).map((one) => one.url));
  let names = await cached();
  for (let n = 0; n < 25 && names.some((url) => url.includes(chemin)); n += 1) {   // the former files leave just after the last one is in
    await it.page.waitForTimeout(200);
    names = await cached();
  }
  check(kept && names.some((url) => url.includes(next)) && !names.some((url) => url.includes(chemin)), 'puis la semaine corrigée arrive, et l\'ancienne s\'en va', names.join(', '));
  await it.context.close();
}

async function abime(name) {
  const it = await device(name);
  const data = week();
  await first(it.page);
  await skip(it.page);
  await it.page.waitForFunction(() => document.querySelector('[data-sons]')?.getAttribute('data-sons') === 'pret', null, { timeout: 20_000 });
  const spoil = () => it.page.evaluate(async (rel) => {
    const cache = await caches.open('qa-langues');
    const request = (await cache.keys()).find((one) => one.url.includes(rel));
    const bytes = new Uint8Array(await (await cache.match(request)).arrayBuffer());
    bytes[200] ^= 0xff;
    await cache.put(request, new Response(bytes));
  }, data.sons.chemin);
  await until(() => it.page.evaluate(async (rel) => (await (await caches.open('qa-langues')).keys()).some((one) => one.url.includes(rel)), data.sons.chemin), 10_000);
  await spoil();
  site.log = [];
  await reopen(it, new Date(START.getTime() + 60_000));
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('[data-sons="pret"]').waitFor({ timeout: 10_000 });
  check(site.log.filter((rel) => rel === `content/${data.sons.chemin}`).length === 1, 'paquet abîmé sur l\'appareil : jeté, puis redemandé une fois');

  const bad = Buffer.from(read(`content/${data.sons.chemin}`));
  bad[300] ^= 0xff;
  await spoil();
  site.overlay.set(`content/${data.sons.chemin}`, bad);
  await reopen(it, new Date(START.getTime() + 120_000));
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('[data-sons="absent"]').waitFor({ timeout: 10_000 });
  await shoot(it.page, `${name}-sons-absents`);
  await audit(it.page, 'sons absents');
  await open(it.page);
  check(await it.page.locator('[role="alert"]').count() === 1, `la séance le dit : « ${clean(await it.page.locator('[role="alert"]').textContent())} »`);
  await shoot(it.page, `${name}-seance-sans-sons`);
  const { key } = await slot(it.page);
  const { ref } = data.jours[0].etapes[0].cartes[0];
  if (ref) await it.page.locator(`.qa-choice[data-choix="${data.questions[ref].parts[0].choix.findIndex((one) => one.correct)}"]`).isDisabled();
  site.overlay.set(`content/${data.sons.chemin}`, CONTENT === 'non' ? fs.readFileSync(path.join(DIST, 'content', data.sons.chemin)) : fs.readFileSync(path.join(CONTENT, data.sons.chemin)));
  await it.page.locator('[role="alert"] button').click();
  await it.page.locator('.qa-lesson[data-sons="pret"]').waitFor({ timeout: 10_000 });
  check((await slot(it.page)).key === key, 'site réparé : « Réessayer » rend les sons, à la même carte');
  await it.context.close();
}

async function compte(name) {
  const it = await device(name);
  const data = week();
  const signIn = async (page) => {
    await page.goto(`${BASE}#/moi`);
    const account = page.locator('.qa-account');
    await account.getByRole('button', { name: /J'ai déjà un compte|Se connecter|Me connecter/ }).first().click().catch(() => undefined);
    await account.locator('[name="email"]').fill('essai@example.com');
    await account.locator('[name="mot_de_passe"]').fill(cloud.password);
    await account.locator('form button[type="submit"]').click();
  };
  await first(it.page);
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('[data-plier="questions"] > summary').click();
  await it.page.locator('[autocomplete="given-name"]').fill('Alix');
  await it.page.locator('[data-champ="aliment"]').fill('arachide');
  await it.page.locator('[data-champ="depart"]').fill('2027-05-10');
  await begin(it.page);
  await signIn(it.page);
  await until(() => cloud.rows.some((row) => row.payload.langue_depart === '2027-05-10'), 20_000);
  await it.page.goto(`${BASE}#/langues/zh`);
  await open(it.page);
  await day(it.page, data, { quick: true });
  await it.page.locator('#lg-fin').waitFor();
  check(await until(() => cloud.rows.some((row) => row.kind === 'dose_done'), 60_000), 'le jour fait est dans le compte');
  check(!/Alix|arachide/.test(JSON.stringify(cloud.rows)), 'ni prénom ni aliment dans le compte');
  const other = await newDevice(name);
  await signIn(other.page);
  await other.page.goto(`${BASE}#/langues/zh`);
  const there = await other.page.waitForFunction(() => /Départ dans 133 jours/.test(document.querySelector('.qa-main')?.textContent.replace(/\s/g, ' ') ?? '') && document.querySelector('[data-etat="fait"]') !== null, null, { timeout: 30_000 })
    .then(() => true).catch(() => false);
  check(there, 'deuxième appareil : même jour, même date de départ', clean(await other.page.locator('.qa-main').textContent()).slice(0, 200));
  await other.context.close();
  await it.context.close();
}

async function semaine(name) {
  const it = await device(name, { reducedMotion: 'reduce' });
  const days = index().semaines.flatMap((_, k) => { const data = week(k); return data.jours.map((one) => ({ data, one })); })
    .filter(({ one }) => JOURS.length === 0 || JOURS.includes(one.n));
  check(days.length > 0, `${days.length} jours à jouer`, JOURS.join(', '));
  await first(it.page);
  await skip(it.page);
  for (const [k, { data, one }] of days.entries()) {
    if (k > 0) await reopen(it, new Date(START.getTime() + k * DAY));
    await it.page.goto(`${BASE}#/langues/zh/J${one.n}`);
    await it.page.waitForFunction(() => document.querySelector('.qa-lesson[data-sons="pret"]') !== null, null, { timeout: 30_000 });
    words.said = false;
    const began = Date.now();
    await day(it.page, data, { name: `${name}-j${one.n}`, wrong: k % 2 === 0 });
    await it.page.locator('#lg-fin').waitFor();
    await shoot(it.page, `${name}-j${one.n}-fin`, true);
    ok(`jour ${one.n} au bout, ${one.etapes.flatMap((etape) => etape.cartes).length} cartes (${Math.round((Date.now() - began) / 1000)} s)`);
  }
  const log = await deviceLog(it.page);
  check(log.filter((event) => event.kind === 'dose_done').length === days.length, `${days.length} jours faits, un événement chacun`);
  const played = await heard(it.page);
  // A sound cut by the next one while it loads is an AbortError, which the app expects (audio/sons.ts): the others are faults.
  const faults = played.filter((one) => one.error && one.error !== 'AbortError');
  check(played.length > 0 && faults.length === 0, `${played.length} sons joués ce dernier jour, sans erreur`, JSON.stringify(faults).slice(0, 400));
}

async function deux(name) {
  const it = await device(name, { reducedMotion: 'reduce' }, path.join(APP, 'tests', 'langues', 'contenu2'));
  const { page } = it;
  const [one, two] = [week(0), week(1)];
  const first1 = one.mots.map((mot) => mot.cle);
  const neufs = two.mots.filter((mot) => mot.jour >= two.jours[0].n);             // the others are quoted from the first week
  const second = neufs.map((mot) => mot.cle);
  const listed = async () => (await it.page.locator('.lg-mots > li').allTextContents()).map(clean).join(' | ');
  /** A series where some sounds are missed: the pairs it played are those of its event, and of the list of the screen. */
  const ear = async (where) => {
    await it.page.goto(`${BASE}#/langues/zh/oreille`);
    await it.page.locator('[data-ecran="oreille"]').waitFor();
    await it.page.locator('button', { hasText: '3 min' }).click();
    await it.page.locator('[data-action="serie"]:not(:disabled)').click();
    await serie(it.page, { where, max: 18 });
    await it.page.locator('[data-action="arreter-serie"]').click();
    await it.page.locator('[data-bilan]').waitFor();
    return (await deviceLog(it.page)).filter((event) => event.kind === 'listen_answered' && event.payload.serie === 'zh.oreille').at(-1).payload;
  };
  await first(page);
  await skip(page);
  await page.goto(`${BASE}#/moi`);
  await page.waitForFunction(() => document.querySelector('[data-langues]')?.getAttribute('data-langues') === 'tout' && document.querySelector('.qa-courses')?.getAttribute('data-courses') === 'tout', null, { timeout: 90_000 });
  const kept = await page.evaluate(async () => (await (await caches.open('qa-langues')).keys()).map((request) => request.url));
  check([one, two].every((data) => kept.some((url) => url.includes(data.sons.chemin))), 'les deux semaines et leurs sons sont sur l\'appareil', kept.join(', '));
  for (const [k, lesson] of one.jours.entries()) {
    if (k > 0) await reopen(it, new Date(START.getTime() + k * DAY));
    await it.page.goto(`${BASE}#/langues/zh/J${lesson.n}`);
    await it.page.waitForFunction(() => document.querySelector('.qa-lesson[data-sons="pret"]') !== null);
    words.said = true;
    await day(it.page, one);
  }
  await reopen(it, new Date(START.getTime() + 2 * DAY));
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator(`.qa-hero[data-hero="${two.jours[0].id}"]`).waitFor();
  ok(`sans rien faire, le jour ${two.jours[0].n} suit le jour ${one.jours.at(-1).n}`);
  await shoot(it.page, `${name}-deux-accueil`);
  await open(it.page);
  const asked = new Set();
  for (let guard = 0; guard < 20 && (await slot(it.page)).kind === 'mots'; guard += 1) {
    await it.page.locator('[data-rang] article, [data-kind="mots-fin"]').first().waitFor();
    if (await it.page.locator('[data-rang] article').count() === 0) break;
    const [kind, key] = await it.page.locator('[data-rang] article').evaluate((article) => [article.dataset.kind, article.dataset.card]);
    const rank = await it.page.locator('[data-rang]').getAttribute('data-rang');
    asked.add(key);
    if (kind === 'mot-1') {
      await it.page.locator('[data-action="ecouter"]').click();
      await it.page.locator(`.qa-choice[data-mot="${key}"]`).click();
      await go(it.page);
    } else {
      await go(it.page);
      await it.page.locator('[data-note="good"]').click();
    }
    await it.page.waitForFunction((was) => document.querySelector('[data-rang]')?.getAttribute('data-rang') !== was, rank, { timeout: 8000 });
  }
  check([...asked].some((key) => first1.includes(key)), `« réviser » au jour 8 : des mots de la semaine 1 (${asked.size} mots)`);
  const rappel = two.jours[0].etapes.flatMap((etape) => etape.cartes).find((one) => one.kind === 'dialogue');
  await day(it.page, two, { until: rappel.id });
  check((await slot(it.page)).key === rappel.id, 'au jour 8, la carte de rappel : la scène du jour 2');
  const avant = (await heard(it.page)).length;
  await card(it.page, two);
  const rejoues = (await heard(it.page)).slice(avant);
  check(rejoues.length > 0 && rejoues.every((sound) => sound.ended && sound.duration > 0), `la scène rejouée s'entend, ${rejoues.length} sons`);
  await day(it.page, two);
  await it.page.locator('#lg-fin').waitFor();
  await it.page.locator('[data-action="retour"]').click();
  await it.page.locator('.qa-hero[data-hero]').waitFor();
  await reopen(it, new Date(START.getTime() + 3 * DAY));
  await it.page.goto(`${BASE}#/langues/zh`);
  await it.page.locator('.qa-hero[data-hero="fini"]').waitFor();
  const said = clean(await it.page.locator('.qa-hero').textContent());
  check(/La suite n'est pas encore écrite/.test(said) && !/bientôt|semaine prochaine|\d{4}/.test(said), 'après le dernier jour : un message sans date');

  for (const mode of ['ok', 'cut']) {
    network(mode);
    if (mode === 'cut') await reopen(it, new Date(START.getTime() + 3 * DAY + 3600_000));
    const label = mode === 'ok' ? 'deux semaines' : 'réseau coupé';
    await it.page.goto(`${BASE}#/langues/zh/mots`);
    await it.page.locator('.lg-mots > li').first().waitFor({ timeout: 10_000 });
    const all = await listed();
    check(await it.page.locator('.lg-mots > li').count() === one.mots.length + neufs.length, `${label} : aucun mot en double`);
    check([...one.mots, ...two.mots].every((mot) => all.includes(mot.chinois)), `${label} : « Mes mots » a les mots des deux semaines`, all.slice(0, 120));
    if (mode === 'ok') {
      await shoot(it.page, `${name}-deux-mots`, true);
      await audit(it.page, 'Mes mots, deux semaines');
    }
    const before = (await heard(it.page)).length;
    for (const word of [first1[0], second[0]]) {
      const chinois = [...one.mots, ...two.mots].find((mot) => mot.cle === word).chinois;
      await it.page.locator('.lg-mots > li', { hasText: chinois }).locator('button').click();
      await wait(900);
    }
    const played = (await heard(it.page)).slice(before);
    check(played.length === 2 && played.every((sound) => sound.ended && sound.duration > 0), `${label} : un mot de chaque semaine s'entend`, JSON.stringify(played));
    const ids = (await ear(label)).paires_ratees;
    check(ids.includes('shu1-shu4') && ids.some((id) => id !== 'shu1-shu4'), `${label} : « Oreille » mêle les paires des deux semaines`, ids.join(', '));
    check(await it.page.locator('[role="alert"]').count() === 0, `${label} : aucun message de panne`);
  }
  // The second week leaves the device, and there is still no network: the first one works, the screen says what waits.
  await it.page.evaluate(async (rel) => {
    const cache = await caches.open('qa-langues');
    for (const request of await cache.keys()) if (request.url.includes(rel)) await cache.delete(request);
  }, two.sons.chemin);
  await reopen(it, new Date(START.getTime() + 3 * DAY + 7200_000));
  await it.page.goto(`${BASE}#/langues/zh/mots`);
  await it.page.locator('[data-manquantes="zh.S2"]').waitFor({ timeout: 30_000 });
  const left = await listed();
  check(one.mots.every((mot) => left.includes(mot.chinois)) && neufs.every((mot) => !left.includes(mot.chinois)), 'semaine 2 absente : les mots de la semaine 1 restent', left.slice(0, 120));
  await shoot(it.page, `${name}-deux-manque`);
  await audit(it.page, 'Mes mots, une semaine absente');
  await it.page.goto(`${BASE}#/langues/zh/oreille`);
  await it.page.locator('[data-manquantes="zh.S2"]').waitFor();
  check(await it.page.locator('[data-action="serie"]:not(:disabled)').count() === 1, 'semaine 2 absente : « Oreille » garde les paires de la semaine 1');
  network('ok');
}

async function ancienne(name) {
  if (OLD === '') { console.log('  note   pas joué : donner --ancien <dossier>, l\'app construite avant les langues'); return; }
  Object.assign(site, { mode: 'ok', dist: path.resolve(OLD), log: [] });
  lay();                                                                          // the former app, the new list
  Object.assign(cloud, { mode: 'ok', rows: [] });
  const it = await newDevice(name);
  await first(it.page);
  await it.page.goto(`${BASE}#/moi`);
  const all = await it.page.waitForFunction(() => document.querySelector('.qa-courses')?.getAttribute('data-courses') === 'tout', null, { timeout: 120_000 }).then(() => true).catch(() => false);
  check(all, 'l\'ancienne app garde tous ses cours', clean(await it.page.locator('.qa-courses').textContent()));
  check(site.log.every((rel) => !isLangue(rel)), 'elle ne demande aucun fichier de langue');
  await shoot(it.page, `${name}-ancienne-app`);
  // The log of a newer device, imported here: nothing breaks, nothing is counted.
  const backup = { format: 'quant-academy-v2-progression', exporte_le: START.toISOString(), events: [
    { event_id: '00000000-0000-4000-8000-000000000001', user_id: 'default', ts: START.toISOString().replace(/\.\d+Z/, '.000001Z'), kind: 'dose_done', module_id: null, ref_id: 'zh.J1', schema_v: 3, payload: { langue: 'zh', jour: 'zh.J1', court: 'non', duree_ms: 1000 } },
  ] };
  await it.page.locator('input[type="file"]').setInputFiles({ name: 'export.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(backup)) });
  await wait(800);
  console.log(`  note   import d'un fichier récent dans l'ancienne app : « ${clean(await it.page.locator('[aria-labelledby="qa-backup"] [role="status"], [aria-labelledby="qa-backup"] [role="alert"]').first().textContent().catch(() => ''))} »`);
  network('cut');
  await reopen(it, new Date(START.getTime() + DAY));
  await it.page.goto(`${BASE}#/lecon/MATH-101.C1`);
  check(await it.page.locator('.qa-stage article.qa-card').first().waitFor({ timeout: 10_000 }).then(() => true).catch(() => false), 'hors connexion, une leçon s\'ouvre');
  network('ok');
  // Then the new app takes its place on the same device: the courses stay, the language arrives.
  site.dist = DIST;
  lay();
  site.log = [];
  await reopen(it, new Date(START.getTime() + DAY + 60_000));
  await it.page.goto(`${BASE}#/`);
  await it.page.waitForSelector('.qa-hero');
  await until(() => it.page.evaluate(async () => {                                  // the new version is installed, and waits
    const found = await navigator.serviceWorker.getRegistration();
    if (found?.waiting == null) await found?.update().catch(() => undefined);
    return found?.waiting != null;
  }), 40_000);
  const reloaded = it.page.waitForEvent('load', { timeout: 15_000 }).catch(() => null);
  await it.page.evaluate(() => {                                                    // the phone is put down: it takes the place of the former one
    Object.defineProperty(document, 'visibilityState', { value: 'hidden', configurable: true });
    document.dispatchEvent(new Event('visibilitychange'));
  });
  await reloaded;
  const updated = await it.page.locator('a.qa-geste[data-langue]').waitFor({ timeout: 15_000 }).then(() => true).catch(() => false);
  check(updated, 'mise à jour sur le même appareil : le chinois arrive');
  check(site.log.every((rel) => !/^content\/(?:chapters|figures)\//.test(rel)), 'aucun cours n\'est téléchargé une deuxième fois', site.log.filter((rel) => /^content\/(?:chapters|figures)\//.test(rel)).slice(0, 5).join(', '));
  await it.context.close();
}

// ---- all of it -----------------------------------------------------------------------------------------------------------

/** Prices: which one is played is read from the bytes of the sound, as an ear would, and nothing on screen says it. */
async function prix(name) {
  const content = path.join(APP, 'tests', 'langues', 'contenu_prix');
  const it = await device(name, { reducedMotion: 'reduce' }, content);
  let { page } = it;
  await it.context.addInitScript(() => {
    const blobs = new Map();
    const make = URL.createObjectURL.bind(URL);
    URL.createObjectURL = (blob) => { const url = make(blob); blobs.set(url, blob); return url; };
    const play = HTMLMediaElement.prototype.play;
    window.essaiPrix = [];
    HTMLMediaElement.prototype.play = function essai() {
      const blob = blobs.get(this.src);
      if (blob) window.essaiPrix.push(blob.arrayBuffer().then((raw) => crypto.subtle.digest('SHA-256', raw)).then((sum) => [...new Uint8Array(sum)].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16)));
      return play.call(this);
    };
  });
  const data = week();
  const bytes = read(`content/${data.sons.chemin}`);
  const byPrint = new Map(data.prix.flatMap((one) => one.sons.map((key) => {
    const son = data.sons.table[key];
    return [print(bytes.subarray(son.debut, son.debut + son.octets)), one];
  })));
  let field = page.locator('[data-champ="prix"]');
  const button = page.locator('[data-action="verifier"]');
  const rank = () => page.locator('.lg-serie-tete .qa-hint').textContent();
  /** The price now played, once its sound went to the end. */
  const listen = async () => {
    const before = await page.evaluate(() => window.essaiPrix.length);
    await page.locator('[data-action="ecouter"]:not(:disabled)').click();
    await page.waitForFunction((n) => window.essaiPrix.length > n, before);
    const found = byPrint.get(await page.evaluate(() => window.essaiPrix.at(-1)));
    await page.waitForFunction(() => window.essaiSons.at(-1)?.ended === true);
    return found;
  };
  const type = async (text, enter) => {
    await field.fill(text);
    if (enter) await field.press('Enter'); else await button.click();
  };
  const next = async () => {
    const was = await rank();
    await wait(450);
    await field.press('Enter');
    await page.waitForFunction((before) => document.querySelector('.lg-bilan') !== null || document.querySelector('.lg-serie-tete .qa-hint')?.textContent !== before, was);
  };
  const said = async () => clean(await page.locator('.lg-dit-serie').textContent());
  const silent = async (where) => check(!HAN.test(await page.locator('.lg-prix').textContent()) && await page.locator('[data-reponse-donnee]').count() === 0, `${where} : rien ne montre la réponse`);
  const oreille = async () => {
    await page.goto(`${BASE}#/langues/zh/oreille`);
    await page.locator('[data-ecran="oreille"]').waitFor();
  };
  await first(page);
  await skip(page);
  await page.goto(`${BASE}#/moi`);
  await page.waitForFunction(() => document.querySelector('[data-langues]')?.getAttribute('data-langues') === 'tout' && document.querySelector('.qa-courses')?.getAttribute('data-courses') === 'tout', null, { timeout: 90_000 });
  await oreille();
  check(await page.locator('[data-action="serie-prix"]').count() === 0, 'avant le jour fait : « Oreille » ne propose pas les prix');

  await page.goto(`${BASE}#/langues/zh/J1`);
  await page.waitForFunction(() => document.querySelector('.qa-lesson[data-sons="pret"]') !== null);
  await field.waitFor();
  check(await field.getAttribute('inputmode') === 'numeric', 'le champ demande le clavier de chiffres');
  let one = await listen();
  await silent('avant la réponse');
  await type('¥', false);
  check(/en chiffres|des chiffres/.test(await said()) && !/juste/.test(await rank()), 'sans chiffre : pas compté', await said());
  await page.setViewportSize(name === 'phone' ? { width: 360, height: 400 } : page.viewportSize());
  await field.focus();
  await field.scrollIntoViewIfNeeded();
  const boxes = await Promise.all([field, button].map((part) => part.boundingBox()));
  check(boxes.every((box) => box && box.y >= 0 && box.y + box.height <= page.viewportSize().height), 'clavier ouvert : le champ et le bouton sont visibles');
  await shoot(page, `${name}-prix-clavier`);
  if (name === 'phone') await page.setViewportSize({ width: 360, height: 740 });
  await type(` ${one.valeur} 元`, false);
  check(/Juste/.test(await said()) && (await said()).includes(one.chinois) && (await said()).includes(one.pinyin), `juste : ${one.valeur}, le pinyin et les caractères`);
  await audit(page, 'prix, juste');
  await next();

  one = await listen();
  const sons = (await heard(page)).length;
  await type(String(one.valeur + 1), true);
  await page.waitForFunction((n) => window.essaiSons.length > n, sons);
  check(/va pas|vont pas|inversé|oublié/.test(await said()) && !new RegExp(`(^|\\D)${one.valeur}(\\D|$)`).test(await said()), 'faux : la partie fausse, sans la réponse, et le son revient', await said());
  await silent('après une erreur');
  await type(String(one.valeur), true);
  check(/Juste/.test(await said()), 'puis juste au second essai');
  await next();

  one = await listen();
  await type('1', true);
  await type('2', true);
  check(/Cela se dit \d+(-\d+)*\./.test(await said()) && (await said()).includes(one.chinois), 'faux deux fois : la réponse, découpée', await said());
  await audit(page, 'prix, réponse donnée');
  await shoot(page, `${name}-prix-donne`);
  await next();
  for (let k = 3; k < 6; k += 1) {
    one = await listen();
    await type(String(one.valeur), true);
    await next();
  }
  await page.locator('[data-bilan]').waitFor();
  check(await page.locator('[data-bilan]').getAttribute('data-bilan') === '4/6' && await page.locator('[data-prix-rate]').count() === 2, 'bilan : 4 sur 6, deux prix à réécouter', clean(await page.locator('.lg-bilan').textContent()));
  await audit(page, 'prix, bilan');
  const event = (await deviceLog(page)).filter((e) => e.kind === 'listen_answered').at(-1).payload;
  check(event.serie === 'zh.prix' && event.ecoutes === 6 && event.reussites === 4 && event.paires_ratees.length === 0 && event.prix_rates.length === 2, 'journal : une série zh.prix, les prix ratés à part', JSON.stringify(event));
  await go(page);
  await page.locator('#lg-fin').waitFor();

  for (const mode of ['ok', 'cut']) {
    if (mode === 'cut') {
      network(mode);
      await reopen(it, new Date(START.getTime() + 3600_000));
      page = it.page;                                                             // a new tab: its own locators
      field = page.locator('[data-champ="prix"]');
    }
    const label = mode === 'ok' ? 'Oreille' : 'réseau coupé';
    await oreille();
    await page.locator('[data-action="serie-prix"]:not(:disabled)').click();
    one = await listen();
    check(event.prix_rates.includes(`prix:${one?.valeur}`), `${label} : la série de prix commence par un prix raté`);
    check(clean(await rank()).startsWith(`1 sur ${data.prix.length}`), `${label} : tous les prix du jour fait`, await rank());
    await type(String(one.valeur), true);
    check(/Juste/.test(await said()), `${label} : un prix s'entend et se corrige`);
    if (mode === 'ok') await audit(page, 'Oreille, prix');
    await page.locator('[data-action="arreter-serie"]').click();
    await page.locator('[data-bilan="1/1"]').waitFor();
  }
  network('ok');
}

const STEPS = { prix, sons, jour, lendemain, coupure, parties, misajour, abime, compte, deux, ancienne, autres, semaine };

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  if (!process.argv.includes('--no-build')) {
    execFileSync('npx', ['vite', 'build', '--outDir', DIST, '--emptyOutDir'], { cwd: APP, stdio: 'ignore', env: { ...process.env, VITE_QA_CLOUD_URL: CLOUD, VITE_QA_CLOUD_KEY: 'essai' } });
  }
  // An app built for another server never meets the account of these steps: say so, instead of failing much later.
  const built = fs.readdirSync(path.join(DIST, 'assets')).filter((file) => file.endsWith('.js')).some((file) => fs.readFileSync(path.join(DIST, 'assets', file), 'utf8').includes(CLOUD));
  if (!built) throw new Error(`l'app de ${DIST} n'est pas construite pour ${CLOUD} : relancer sans --no-build`);
  try {
    for (const [server, port] of [[web, PORT], [accountServer, CLOUD_PORT]]) await new Promise((resolve, reject) => { server.once('error', (error) => (port === CLOUD_PORT && error.code === 'EADDRINUSE' && ONLY.length > 0 && !ONLY.includes('compte') ? resolve() : reject(error)))      /* the steps in parallel share one account server */.listen(port, resolve); });
    browser = await playwright.chromium.launch();
    for (const name of Object.keys(DEVICES)) {
      if (DEVICE !== '' && DEVICE !== name) continue;
      for (const [step, run] of Object.entries(STEPS)) {
        if (ONLY.length > 0 ? !ONLY.includes(step) : ['semaine', 'autres'].includes(step)) continue;
        console.log(`\n${step}, ${name === 'phone' ? 'téléphone' : 'ordinateur'}`);
        const began = Date.now();
        try { await run(name); } catch (error) {
          fail(`${step} interrompu : ${error.message.replace(/\u001b\[\d+m/g, '').split('\n').slice(0, 12).join(' ')}`);
          for (const context of browser.contexts()) for (const page of context.pages()) console.log('  son :', JSON.stringify(await heard(page).then((all) => all?.slice(-4)).catch(() => null)));
          for (const context of browser.contexts()) for (const page of context.pages()) await shoot(page, `${name}-${step}-interrompu`, true).catch(() => undefined);
        }
        network('ok');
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
