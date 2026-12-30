#!/usr/bin/env node
// Lot C in a real browser (Playwright, Chromium): the sky map, the installable app that works offline,
// and the budgets.
//
//   1. Sky (#/carte), phone 390 × 844 (touch) and desktop 1 280 × 800, light and dark: one star per module
//      of the manifest, the dark sky panel in both themes, nothing lit at the start, the state in words,
//      near goals, the sheet of a star (written module: « Commencer » leads to the lesson; module not
//      written: « pas encore rédigé »), pinch, one-finger pan, tap, wheel, drag, buttons, keyboard.
//   2. Lights: notions made « acquises » through the log (events written in IndexedDB as the app writes
//      them) light their stars, and only those.
//   3. Installable app: web manifest in French and its PNG icons, Chromium's installability check, the
//      service worker in control, offline after a first visit (context.setOffline): « Aujourd'hui », the
//      map, an opened lesson, another one; a chapter that is not on the device says so plainly. ./v1/ is never answered by the service
//      worker (a stand-in page served here, app/dist/v1 being copied only on Vercel). Silent update: never
//      during a lesson; on « Aujourd'hui », once the page is hidden.
//   4. Budgets: initial JavaScript (≤ 200 Ko gzip), first card and first stars on a simulated 4G
//      (< 2 s), served with gzip as a host would.
//
//   cd app && npm run build
//   node e2e/carte.mjs [--port 4480] [--out <dossier des captures>]
//
// The script serves app/dist itself (gzip, plus the ./v1/ stand-in). Exit code 1 when a check fails.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import zlib from 'node:zlib';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import {
  VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, initialAssets, NETWORKS, firstCardTime, waitTrue, hasDatabase,
} from './parcours.mjs';

const require = createRequire(import.meta.url);
let playwright;
try {
  playwright = require('playwright');
} catch {
  playwright = require('/opt/node-tools/node_modules/playwright');
}
const { chromium } = playwright;

const HERE = path.dirname(fileURLToPath(import.meta.url));
const APP = path.resolve(HERE, '..');
const DIST = path.join(APP, 'dist');

function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const PORT = Number(arg('port', '4480'));
const BASE = `http://localhost:${PORT}/`;
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'carte')));

function ok(message) { console.log('  ok     ' + message); }

// ---- server: app/dist with gzip, a stand-in for ./v1/, and a switch for a new service worker -----------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.png': 'image/png',
  '.webmanifest': 'application/manifest+json', '.txt': 'text/plain; charset=utf-8',
};
const V1_PAGE = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Version 1</title></head>
<body><h1>Ancienne version</h1><script>fetch('./donnees.txt').then(function (r) { return r.text(); })
.then(function (t) { document.body.dataset.donnees = t; });</script></body></html>`;

function serve(port) {
  const state = { swSuffix: '', v1: 0 };
  const zipped = new Map();
  const server = http.createServer((req, res) => {
    let rel = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    if (rel.startsWith('/v1/')) {
      state.v1 += 1;
      const body = rel === '/v1/' || rel === '/v1/index.html' ? V1_PAGE : rel === '/v1/donnees.txt' ? 'v1' : null;
      if (body === null) { res.writeHead(404); res.end(); return; }
      res.writeHead(200, { 'Content-Type': rel.endsWith('.txt') ? TYPES['.txt'] : TYPES['.html'], 'Cache-Control': 'no-cache' });
      res.end(body);
      return;
    }
    if (rel.endsWith('/')) rel += 'index.html';
    const file = path.join(DIST, rel);
    if (!file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    const type = TYPES[path.extname(file)] ?? 'application/octet-stream';
    let data = fs.readFileSync(file);
    if (rel === '/sw.js' && state.swSuffix) data = Buffer.concat([data, Buffer.from(state.swSuffix)]);
    const compress = /json|javascript|css|html|svg/.test(type) && /gzip/.test(req.headers['accept-encoding'] ?? '');
    let body = data;
    if (compress) {
      const key = `${file}|${rel === '/sw.js' ? state.swSuffix : ''}`;
      if (!zipped.has(key)) zipped.set(key, zlib.gzipSync(data, { level: 6 }));
      body = zipped.get(key);
    }
    const cache = /\/assets\//.test(rel) ? 'public, max-age=31536000, immutable' : 'public, max-age=0, must-revalidate';
    res.writeHead(200, { 'Content-Type': type, 'Cache-Control': cache, ...(compress ? { 'Content-Encoding': 'gzip' } : {}), 'Content-Length': body.length });
    res.end(body);
  });
  return new Promise((resolve) => server.listen(port, () => resolve({ server, state })));
}

// ---- helpers -------------------------------------------------------------------------------------------

let shotCount = 0;
const shots = [];
async function shoot(page, name) {
  shotCount += 1;
  const file = path.join(OUT, `${String(shotCount).padStart(2, '0')}-${name}.png`);
  await page.screenshot({ path: file });
  shots.push(file);
}

function watch(page, where, { offline = () => false } = {}) {
  page.on('console', (m) => {
    if (m.type() !== 'error') return;
    if (offline() && /Failed to load resource|ERR_INTERNET_DISCONNECTED|Failed to fetch/.test(m.text())) return;
    fail(`${where} : console « ${m.text()} »`);
  });
  page.on('pageerror', (e) => fail(`${where} : erreur JavaScript « ${e.message} »`));
  page.on('response', (r) => { if (r.status() >= 400) fail(`${where} : ${r.status()} sur ${r.url()}`); });
}

async function firstOpening(page) {
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');
  await page.locator('.qa-goal', { hasText: '25 h' }).click();
  await page.waitForSelector('.qa-hero');
}

async function openSky(page) {
  await page.evaluate(() => { location.hash = '#/carte'; });
  await page.waitForSelector('.qa-skymap svg .qa-star');
  await page.waitForTimeout(450);
}

/** Zoom and pan of the map, read from the transform of the world. */
async function view(page) {
  return page.evaluate(() => {
    const t = document.querySelector('.qa-sky-world')?.getAttribute('transform') ?? '';
    const m = /translate\(([-\d.]+) ([-\d.]+)\) scale\(([-\d.]+)\)/.exec(t);
    return m ? { x: Number(m[1]), y: Number(m[2]), k: Number(m[3]) } : null;
  });
}

async function starCenter(page, id) {
  return page.evaluate((star) => {
    const el = document.querySelector(`.qa-star[data-id="${star}"] .qa-star-s`) ?? document.querySelector(`.qa-star[data-id="${star}"]`);
    if (!el) return null;
    const r = el.getBoundingClientRect();
    return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
  }, id);
}

/** Two fingers moving apart (Chrome DevTools Protocol touch events). */
async function pinch(page, cx, cy, from, to) {
  const cdp = await page.context().newCDPSession(page);
  const points = (d) => [{ x: cx - d / 2, y: cy, id: 1 }, { x: cx + d / 2, y: cy, id: 2 }];
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: points(from) });
  for (let s = 1; s <= 8; s += 1) {
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: points(from + ((to - from) * s) / 8) });
    await page.waitForTimeout(16);
  }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await cdp.detach();
}

async function swipe(page, x0, y0, x1, y1) {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: x0, y: y0, id: 1 }] });
  for (let s = 1; s <= 8; s += 1) {
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x0 + ((x1 - x0) * s) / 8, y: y0 + ((y1 - y0) * s) / 8, id: 1 }] });
    await page.waitForTimeout(16);
  }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await cdp.detach();
}

/** Every notion of the given chapters made « acquise »: two clean right answers on new variants, as the lesson writes them. */
function acquiredEvents(manifest, chapters, start = Date.parse('2026-12-01T09:00:00Z')) {
  const out = [];
  let t = start;
  let n = 0;
  for (const [chapterId, share] of chapters) {
    const info = manifest.modules.flatMap((m) => m.chapitres).find((c) => c.id === chapterId);
    const notions = info.notions.slice(0, Math.max(1, Math.round(info.notions.length * share)));
    for (const notion of notions) {
      for (let k = 0; k < 2; k += 1) {
        n += 1;
        t += 60_000;
        const ts = new Date(t).toISOString().slice(0, 19) + '.000000Z';
        out.push({
          event_id: `carte-${n}`, user_id: 'default', ts, kind: 'card_answered', module_id: chapterId.split('.')[0],
          ref_id: `${chapterId}.S1.c${String(90 + k).padStart(2, '0')}`, schema_v: 3,
          payload: { kp: notion.id, question_id: `${chapterId}.K9${n}`, statut: 'correct', essai: 1, indices: 0,
            confiance: 'sur', carte: 'question', raw: '1' },
        });
      }
    }
  }
  return out;
}

/** The quiz of each given chapter passed (« compris »): a module shines only once its chapter quizzes are passed. */
function quizPassedEvents(chapters, start = Date.parse('2026-12-10T09:00:00Z')) {
  return chapters.map((chapterId, k) => ({
    event_id: `carte-quiz-${k}`, user_id: 'default', ts: new Date(start + k * 600_000).toISOString().slice(0, 19) + '.000000Z',
    kind: 'quiz_submitted', module_id: chapterId.split('.')[0], ref_id: chapterId, schema_v: 3,
    payload: { chapitre: chapterId, tentative: 1, questions: [], awarded: 8, points: 8, pct: 100, seuil: 80, reussi: true,
      prediction: null, duree_ms: 600_000 },
  }));
}

async function writeEvents(page, events) {
  await waitTrue(page, hasDatabase);
  await page.evaluate(async (list) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    await new Promise((resolve, reject) => {
      const tx = db.transaction('events', 'readwrite');
      for (const e of list) tx.objectStore('events').put(e);
      tx.oncomplete = resolve;
      tx.onerror = reject;
    });
    db.close();
  }, events);
}

// ---- 1. the sky ------------------------------------------------------------------------------------------

async function sky(browser, device, scheme, manifest) {
  const where = `carte ${device} ${scheme === 'light' ? 'clair' : 'sombre'}`;
  console.log(`\n${where}`);
  const context = await browser.newContext({ ...VIEWPORTS[device], colorScheme: scheme, locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block' });
  const page = await context.newPage();
  watch(page, where);
  await firstOpening(page);
  await openSky(page);
  const tag = `${device === 'phone' ? 'tel' : 'ordi'}-${scheme === 'light' ? 'clair' : 'sombre'}`;

  const facts = await page.evaluate(() => {
    const stars = [...document.querySelectorAll('.qa-star')];
    const panel = document.querySelector('.qa-skymap');
    return {
      stars: stars.length,
      ids: new Set(stars.map((s) => s.getAttribute('data-id'))).size,
      lit: stars.filter((s) => ['partielle', 'allumee', 'brillante'].includes(s.getAttribute('data-level'))).length,
      written: stars.filter((s) => s.getAttribute('data-level') !== 'redaction').length,
      background: panel ? getComputedStyle(panel.closest('.qa-sky-panel')).backgroundColor : '',
      words: document.querySelectorAll('.qa-sky-words-row').length,
      goals: [...document.querySelectorAll('.qa-sky-goals .qa-row-title')].map((n) => n.textContent),
      edges: document.querySelectorAll('.qa-sky-world path').length,
      label: panel?.getAttribute('aria-label') ?? '',
    };
  });
  const written = manifest.modules.filter((m) => m.chapitres.some((c) => c.n_cards > 0)).length;
  if (facts.stars !== manifest.modules.length || facts.ids !== manifest.modules.length) fail(`${where} : ${facts.stars} étoiles pour ${manifest.modules.length} modules`);
  else ok(`${facts.stars} étoiles, une par module du manifeste`);
  if (facts.lit !== 0) fail(`${where} : ${facts.lit} étoile(s) allumée(s) au départ`);
  else ok('aucune étoile allumée au départ');
  if (facts.written !== written) fail(`${where} : ${facts.written} étoiles « leçons prêtes » pour ${written} modules rédigés`);
  if (facts.background !== 'rgb(19, 32, 47)') fail(`${where} : fond du ciel ${facts.background} (attendu #13202F)`);
  else ok('panneau du ciel #13202F');
  if (facts.words !== manifest.modules.length) fail(`${where} : ${facts.words} étoiles dans la liste en mots`);
  if (!facts.goals.some((g) => /^\d+ cartes? avant de finir « .+ »$/.test(g.replace(/ /g, ' ')))) fail(`${where} : pas de but proche en cartes (${facts.goals.join(' | ')})`);
  else ok(`buts proches : ${facts.goals.map((g) => g.replace(/ /g, ' ')).join(' ; ')}`);
  await auditText(page, `${where} vue d'ensemble`);
  await checkOverflow(page, `${where} vue d'ensemble`);
  await shoot(page, `${tag}-carte`);

  // The sheet of a written module: « Commencer » leads to its first lesson.
  // The first view: around the star he stands on, close enough to read its name; then the whole sky on request.
  const here = await page.evaluate(() => {
    const panel = document.querySelector('.qa-skymap').getBoundingClientRect();
    const star = document.querySelector('.qa-star[data-current] .qa-star-core')?.getBoundingClientRect();
    return star ? { x: (star.x + star.width / 2 - panel.x) / panel.width, y: (star.y + star.height / 2 - panel.y) / panel.height } : null;
  });
  if (!here || here.x < 0.2 || here.x > 0.8 || here.y < 0.15 || here.y > 0.8) fail(`${where} : la carte ne s'ouvre pas sur l'étoile « tu es ici » (${JSON.stringify(here)})`);
  else ok(`la carte s'ouvre sur l'étoile « tu es ici » (${Math.round(100 * here.x)} %, ${Math.round(100 * here.y)} %)`);
  await page.getByRole('button', { name: 'Voir tout le ciel' }).click();
  await page.waitForTimeout(500);
  const home = await view(page);
  const first = manifest.modules.find((m) => m.chapitres.some((c) => c.n_cards > 0));
  const notWritten = manifest.modules.find((m) => m.domain === 'physique' && !m.chapitres.some((c) => c.n_cards > 0) && m.phase === 1);
  if (device === 'phone') {
    const before = home;
    const box = await page.locator('.qa-skymap').boundingBox();
    await pinch(page, box.x + box.width / 2, box.y + box.height / 2, 80, 240);
    await page.waitForTimeout(250);
    const after = await view(page);
    if (!(after && before && after.k > before.k * 1.6)) fail(`${where} : le pincement ne zoome pas (${before?.k} → ${after?.k})`);
    else ok(`pincement : zoom ×${(after.k / before.k).toFixed(2)}`);
    await shoot(page, `${tag}-pincement`);
    await swipe(page, box.x + box.width * 0.7, box.y + box.height * 0.6, box.x + box.width * 0.3, box.y + box.height * 0.4);
    await page.waitForTimeout(700);
    const moved = await view(page);
    if (!(moved && Math.hypot(moved.x - after.x, moved.y - after.y) > 60)) fail(`${where} : le glissé à un doigt ne déplace pas le ciel`);
    else ok(`glissé à un doigt : ${Math.round(Math.hypot(moved.x - after.x, moved.y - after.y))} px`);
    await page.getByRole('button', { name: 'Voir tout le ciel' }).click();
    await page.waitForTimeout(500);
    const back = await view(page);
    if (!back || Math.abs(back.k - home.k) > 0.01) fail(`${where} : « Voir tout le ciel » ne revient pas à la vue d'ensemble`);
    const c = await starCenter(page, notWritten.id);
    await page.touchscreen.tap(c.x, c.y);
  } else {
    const box = await page.locator('.qa-skymap').boundingBox();
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.keyboard.down('Control');
    await page.mouse.wheel(0, -400);
    await page.keyboard.up('Control');
    await page.waitForTimeout(400);
    const zoomed = await view(page);
    if (!(zoomed && zoomed.k > home.k * 1.3)) fail(`${where} : Ctrl + molette ne zoome pas (${home.k} → ${zoomed?.k})`);
    else ok(`Ctrl + molette : zoom ×${(zoomed.k / home.k).toFixed(2)}`);
    await page.mouse.move(box.x + box.width * 0.6, box.y + box.height * 0.6);
    await page.mouse.down();
    await page.mouse.move(box.x + box.width * 0.4, box.y + box.height * 0.45, { steps: 8 });
    await page.mouse.up();
    await page.waitForTimeout(600);
    const dragged = await view(page);
    if (!(dragged && Math.hypot(dragged.x - zoomed.x, dragged.y - zoomed.y) > 60)) fail(`${where} : le glisser à la souris ne déplace pas le ciel`);
    else ok(`glisser à la souris : ${Math.round(Math.hypot(dragged.x - zoomed.x, dragged.y - zoomed.y))} px`);
    await page.locator('.qa-skymap').focus();
    await page.keyboard.press('0');
    await page.waitForTimeout(500);
    const reset = await view(page);
    if (!reset || Math.abs(reset.k - home.k) > 0.01) fail(`${where} : la touche 0 ne revient pas à tout le ciel`);
    await page.keyboard.press('+');
    await page.waitForTimeout(500);
    const plus = await view(page);
    if (!(plus && plus.k > home.k * 1.2)) fail(`${where} : la touche + ne zoome pas`);
    await page.getByRole('button', { name: 'Dézoomer' }).click();
    await page.waitForTimeout(500);
    const minus = await view(page);
    if (!(minus && minus.k < plus.k)) fail(`${where} : le bouton « Dézoomer » ne dézoome pas`);
    else ok('clavier (0, +) et boutons de zoom');
    // Hover: the title and the state in a bubble.
    const c = await starCenter(page, notWritten.id);
    await page.mouse.move(c.x, c.y);
    await page.waitForTimeout(150);
    const tip = await page.locator('.qa-skymap-tip').textContent().catch(() => '');
    if (!tip.includes(notWritten.titre)) fail(`${where} : le survol ne montre pas le titre (« ${tip} »)`);
    else ok('survol : titre et état');
    await page.mouse.click(c.x, c.y);
  }

  // Sheet of a module not written yet.
  await page.waitForSelector('.qa-starsheet');
  await page.waitForTimeout(500);
  const sheet = await page.locator('.qa-starsheet').innerText();
  for (const expected of [notWritten.titre, 'Pas encore rédigé', `environ ${notWritten.heures.toLocaleString('fr-FR')} h estimées`, 'Phase 1']) {
    if (!sheet.replace(/ | /g, ' ').includes(expected.replace(/ | /g, ' '))) fail(`${where} : la fiche ne dit pas « ${expected} »`);
  }
  if (await page.locator('.qa-starsheet [data-action="etoile"]').count()) fail(`${where} : bouton « Commencer » sur un module non rédigé`);
  await auditText(page, `${where} fiche non rédigée`);
  await checkOverflow(page, `${where} fiche non rédigée`);
  ok(`fiche « ${notWritten.titre} » : pas encore rédigé, ${notWritten.heures} h, prérequis`);
  await shoot(page, `${tag}-fiche-non-redigee`);
  const sel = await starCenter(page, notWritten.id);
  const panelBox = await page.locator('.qa-skymap').boundingBox();
  const sheetBox = await page.locator('.qa-starsheet').boundingBox();
  const visibleBottom = device === 'phone' ? sheetBox.y : panelBox.y + panelBox.height;
  if (!(sel && sel.y > Math.max(0, panelBox.y) && sel.y < visibleBottom && sel.x > panelBox.x && sel.x < panelBox.x + panelBox.width)) {
    fail(`${where} : l'étoile choisie est cachée (${sel?.x}, ${sel?.y})`);
  } else ok('l\'étoile choisie reste visible à côté de la fiche');

  // From the list in words: a written module, « Commencer » opens its first lesson.
  await page.getByRole('button', { name: 'Fermer la fiche' }).click();
  await page.locator('.qa-sky-domain summary', { hasText: manifest.domains.find((d) => d.id === first.domain).label }).click();
  await page.locator('.qa-sky-words-row', { hasText: first.titre }).first().click();
  await page.waitForSelector('.qa-starsheet [data-action="etoile"]');
  await page.waitForTimeout(500);
  const action = page.locator('.qa-starsheet [data-action="etoile"]');
  const label = (await action.innerText()).trim();
  if (label !== 'Commencer') fail(`${where} : le bouton de la fiche dit « ${label} » (attendu « Commencer »)`);
  const focused = await page.evaluate(() => document.activeElement?.id ?? '');
  if (focused !== 'qa-starsheet-title') fail(`${where} : le focus ne va pas sur le titre de la fiche (« ${focused} »)`);
  await auditText(page, `${where} fiche rédigée`);
  await shoot(page, `${tag}-fiche-redigee`);
  await action.click();
  await page.waitForSelector('.qa-stage article.qa-card');
  const hash = await page.evaluate(() => location.hash);
  const lesson = first.chapitres.find((c) => c.n_cards > 0).id;
  if (hash !== `#/lecon/${lesson}`) fail(`${where} : « Commencer » mène à ${hash}`);
  else ok(`« Commencer » ouvre ${hash.replace('#/lecon/', 'la leçon ')}`);
  await context.close();
}

// ---- 2. lights from the log --------------------------------------------------------------------------------

async function lights(browser, device, scheme, manifest) {
  const where = `étoiles allumées ${device} ${scheme === 'light' ? 'clair' : 'sombre'}`;
  console.log(`\n${where}`);
  const context = await browser.newContext({ ...VIEWPORTS[device], colorScheme: scheme, locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block' });
  const page = await context.newPage();
  watch(page, where);
  await firstOpening(page);
  const written = manifest.modules.filter((m) => m.chapitres.some((c) => c.n_cards > 0));
  const full = written[0];
  const part = written[1];
  const plan = [...full.chapitres.filter((c) => c.n_cards > 0).map((c) => [c.id, 1]), [part.chapitres[0].id, 0.5]];
  const quizzes = full.chapitres.filter((c) => c.n_cards > 0).map((c) => c.id);
  await writeEvents(page, [...acquiredEvents(manifest, plan), ...quizPassedEvents(quizzes)]);
  await page.reload();
  await page.waitForSelector('.qa-hero');
  await openSky(page);
  const levels = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.qa-star')]
    .map((s) => [s.getAttribute('data-id'), s.getAttribute('data-level')])));
  const lit = Object.entries(levels).filter(([, l]) => ['partielle', 'allumee', 'brillante'].includes(l)).map(([id]) => id).sort();
  if (levels[full.id] !== 'allumee') fail(`${where} : ${full.id} est « ${levels[full.id]} » (attendu allumée)`);
  if (levels[part.id] !== 'partielle') fail(`${where} : ${part.id} est « ${levels[part.id]} » (attendu allumée en partie)`);
  if (lit.length !== 2) fail(`${where} : ${lit.length} étoiles allumées (${lit.join(', ')})`);
  else ok('seules les étoiles aux notions acquises s\'allument : une allumée, une en partie');
  const fresh = await page.locator('.qa-star[data-fresh="true"]').count();
  if (fresh !== 2) fail(`${where} : ${fresh} étoile(s) marquée(s) comme nouvellement allumée(s)`);
  await shoot(page, `${device === 'phone' ? 'tel' : 'ordi'}-${scheme === 'light' ? 'clair' : 'sombre'}-etoiles-allumees`);
  // The state in words, in the list.
  await page.locator('.qa-sky-domain summary', { hasText: manifest.domains.find((d) => d.id === full.domain).label }).click();
  const row = await page.locator('.qa-sky-words-row', { hasText: full.titre }).first().innerText();
  if (!/Allumée : toutes ses notions sont acquises/.test(row)) fail(`${where} : l'état en mots manque (« ${row} »)`);
  else ok('état écrit en mots dans la liste');
  await page.locator('.qa-sky-words-row', { hasText: part.titre }).first().click().catch(async () => {
    await page.locator('.qa-sky-domain summary', { hasText: manifest.domains.find((d) => d.id === part.domain).label }).click();
    await page.locator('.qa-sky-words-row', { hasText: part.titre }).first().click();
  });
  await page.waitForSelector('.qa-starsheet');
  await page.waitForTimeout(600);
  const sheet = await page.locator('.qa-starsheet').innerText();
  if (!/Allumée en partie : \d+ notions? acquises? sur \d+/.test(sheet)) fail(`${where} : la fiche ne dit pas l'état allumé en partie`);
  if (!/Continuer/.test(sheet)) fail(`${where} : la fiche d'un module commencé ne propose pas « Continuer »`);
  await auditText(page, `${where} fiche`);
  await checkOverflow(page, `${where} fiche`);
  await shoot(page, `${device === 'phone' ? 'tel' : 'ordi'}-${scheme === 'light' ? 'clair' : 'sombre'}-fiche-en-partie`);
  // A second visit: the light-up is not replayed.
  await page.reload();
  await page.waitForSelector('.qa-skymap svg .qa-star');
  await page.waitForTimeout(300);
  if (await page.locator('.qa-star[data-fresh="true"]').count()) fail(`${where} : l'allumage est rejoué à la visite suivante`);
  await context.close();
}

// ---- 3. installable app, offline, ./v1/, silent update -----------------------------------------------------

async function installable(browser, served, manifest) {
  const where = 'application installable';
  console.log(`\n${where}`);
  let offline = false;
  const context = await browser.newContext({ ...VIEWPORTS.phone, colorScheme: 'light', locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  const page = await context.newPage();
  watch(page, where, { offline: () => offline });
  await firstOpening(page);

  // Web manifest and icons.
  const head = await page.evaluate(() => ({
    manifest: document.querySelector('link[rel="manifest"]')?.getAttribute('href'),
    apple: document.querySelector('link[rel="apple-touch-icon"]')?.getAttribute('href'),
    theme: [...document.querySelectorAll('meta[name="theme-color"]')].map((m) => m.getAttribute('content')),
  }));
  if (!head.manifest || !head.apple || head.theme.length < 1) fail(`${where} : en-tête incomplet ${JSON.stringify(head)}`);
  const web = await page.evaluate(async (href) => (await fetch(href)).json(), head.manifest);
  if (web.lang !== 'fr' || web.display !== 'standalone' || web.start_url !== './' || web.scope !== './' || !web.theme_color) {
    fail(`${where} : manifeste web ${JSON.stringify({ lang: web.lang, display: web.display, start: web.start_url, scope: web.scope })}`);
  }
  if (!/[éèà]/.test(web.description ?? '')) fail(`${where} : description du manifeste pas en français`);
  for (const icon of [...web.icons, { src: head.apple.replace(/^\.\//, ''), sizes: '180x180', purpose: 'any' }]) {
    const info = await page.evaluate(async (src) => {
      const r = await fetch(src);
      const b = new Uint8Array(await r.arrayBuffer());
      const v = new DataView(b.buffer);
      return { status: r.status, type: r.headers.get('content-type'), png: b[1] === 0x50 && b[2] === 0x4e, w: v.getUint32(16), h: v.getUint32(20) };
    }, icon.src);
    const [w, h] = icon.sizes.split('x').map(Number);
    if (info.status !== 200 || !info.png || info.w !== w || info.h !== h) fail(`${where} : icône ${icon.src} ${JSON.stringify(info)}`);
  }
  const purposes = web.icons.map((i) => `${i.sizes} ${i.purpose}`).join(', ');
  if (!/192x192 any/.test(purposes) || !/512x512 any/.test(purposes) || !/512x512 maskable/.test(purposes)) fail(`${where} : icônes ${purposes}`);
  else ok(`manifeste web en français, icônes PNG : ${purposes}, plus 180 px pour iOS`);

  // The service worker takes control (registered a few seconds after the load).
  await page.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 30_000 });
  const cdp = await context.newCDPSession(page);
  const { installabilityErrors } = await cdp.send('Page.getInstallabilityErrors');
  if (installabilityErrors.length) fail(`${where} : Chromium la juge non installable : ${installabilityErrors.map((e) => e.errorId).join(', ')}`);
  else ok('service worker en place ; Chromium la juge installable (aucune erreur d\'installabilité)');

  // Every course is kept on the device, the one opened before the service worker took control included (horsligne.mjs).
  const lesson = manifest.modules.flatMap((m) => m.chapitres).find((c) => c.n_cards > 0).id;
  const { fichiers, classeurs, moteur } = readJson(path.join(DIST, 'content', 'fichiers.json'));   // Python's slices are kept in the same store
  const listed = Object.keys({ ...fichiers, ...classeurs, ...moteur?.fichiers, ...moteur?.outils?.fichiers }).length;
  let kept = 0;
  for (let k = 0; k < 200 && kept < listed; k += 1) {
    await page.waitForTimeout(300);
    kept = await page.evaluate(async () => (await (await caches.open('qa-cours')).keys()).filter((r) => r.url.includes('?e=')).length);
  }
  if (kept !== listed) {
    const known = Object.keys({ ...fichiers, ...classeurs, ...moteur?.fichiers, ...moteur?.outils?.fichiers });
    const urls = await page.evaluate(async () => (await (await caches.open('qa-cours')).keys()).filter((r) => r.url.includes('?e=')).map((r) => r.url));
    const more = urls.filter((url) => !known.some((one) => decodeURI(url).includes(`/${one}?e=`)));
    fail(`${where} : ${kept} fichiers de cours gardés sur ${listed} ; en trop : ${more.slice(0, 5).join(' ')} ; doubles : ${urls.length - new Set(urls.map((url) => url.split('?')[0])).size}`);
  }
  else ok(`les ${listed} fichiers des cours gardés pour le hors-ligne, sans les ouvrir`);

  await page.evaluate((id) => { location.hash = `#/lecon/${id}`; }, lesson);
  await page.waitForSelector('.qa-stage article.qa-card');
  await openSky(page);
  const precached = await page.evaluate(async () => {
    const names = await caches.keys();
    const counts = {};
    for (const n of names) counts[n] = (await (await caches.open(n)).keys()).length;
    return counts;
  });
  ok(`caches : ${Object.entries(precached).map(([n, c]) => `${n.replace(/-v\d+-https?:.*$/, '')} ${c}`).join(', ')}`);

  // Offline.
  offline = true;
  await context.setOffline(true);
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero', { timeout: 10_000 }).then(() => ok('hors ligne : « Aujourd\'hui » s\'ouvre'))
    .catch(() => fail(`${where} : hors ligne, « Aujourd'hui » ne s'ouvre pas`));
  await shoot(page, 'tel-hors-ligne-aujourdhui');
  await page.goto(BASE + '#/carte');
  const stars = await page.waitForSelector('.qa-skymap svg .qa-star', { timeout: 10_000 }).then(() => page.locator('.qa-star').count()).catch(() => 0);
  if (stars !== manifest.modules.length) fail(`${where} : hors ligne, la carte montre ${stars} étoiles`);
  else ok(`hors ligne : la carte du ciel s'ouvre (${stars} étoiles)`);
  await page.waitForTimeout(400);
  await shoot(page, 'tel-hors-ligne-carte');
  await page.goto(BASE + `#/lecon/${lesson}`);
  await page.waitForSelector('.qa-stage article.qa-card', { timeout: 10_000 }).then(() => ok('hors ligne : la leçon déjà ouverte s\'ouvre'))
    .catch(() => fail(`${where} : hors ligne, la leçon déjà ouverte ne s'ouvre pas`));
  await shoot(page, 'tel-hors-ligne-lecon');
  const unopened = manifest.modules.flatMap((m) => m.chapitres).find((c) => c.n_cards > 0 && !c.id.startsWith(lesson.split('.')[0]));
  await page.goto(BASE + `#/lecon/${unopened.id}`);
  await page.waitForSelector('.qa-stage article.qa-card', { timeout: 10_000 }).then(() => ok('hors ligne : une leçon jamais ouverte s\'ouvre'))
    .catch(() => fail(`${where} : hors ligne, une leçon jamais ouverte ne s'ouvre pas`));
  await page.evaluate(async (id) => {
    const cache = await caches.open('qa-cours');
    for (const r of await cache.keys()) if (r.url.includes(id)) await cache.delete(r);
  }, unopened.id);
  await page.reload();
  const message = await page.waitForSelector('.qa-card p.font-semibold', { timeout: 15_000 }).then((h) => h.textContent()).catch(() => '');
  if (!/hors ligne|connexion/.test(message ?? '')) fail(`${where} : hors ligne, un chapitre absent de l'appareil ne le dit pas (« ${message} »)`);
  else ok(`hors ligne, chapitre absent de l'appareil : « ${message} »`);
  await auditText(page, `${where} hors ligne`);
  await shoot(page, 'tel-hors-ligne-chapitre-absent');
  await context.setOffline(false);
  offline = false;

  // ./v1/ is never answered by the service worker.
  const v1Responses = [];
  page.on('response', (r) => { if (r.url().includes('/v1/')) v1Responses.push(r); });
  const before = served.state.v1;
  const response = await page.goto(BASE + 'v1/');
  await page.waitForFunction(() => document.body.dataset.donnees === 'v1');
  const fromWorker = v1Responses.filter((r) => r.fromServiceWorker()).map((r) => r.url());
  if (response.fromServiceWorker() || fromWorker.length) fail(`${where} : le service worker répond pour ./v1/ (${fromWorker.join(', ')})`);
  else if (served.state.v1 - before < 2) fail(`${where} : ./v1/ n'est pas allé jusqu'au serveur`);
  else ok(`./v1/ : ${served.state.v1 - before} requêtes, toutes servies par le réseau, aucune par le service worker`);
  offline = true;
  await context.setOffline(true);
  const offlineV1 = await page.goto(BASE + 'v1/').then(() => 'ouverte').catch(() => 'refusée');
  if (offlineV1 !== 'refusée') fail(`${where} : hors ligne, ./v1/ s'ouvre depuis un cache`);
  else ok('hors ligne, ./v1/ n\'est pas servie depuis le cache de la v2');
  await context.setOffline(false);
  offline = false;

  // Silent update: never during a lesson; as soon as he is back on « Aujourd'hui ».
  await page.goto(BASE + `#/lecon/${lesson}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  await page.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 15_000 });
  served.state.swSuffix = `\n// nouvelle version ${Date.now()}\n`;
  await page.evaluate(async () => { await (await navigator.serviceWorker.getRegistration()).update(); });
  await waitTrue(page, async () => (await navigator.serviceWorker.getRegistration())?.waiting != null, null, 30_000);
  const hide = (state) => page.evaluate((s) => {
    Object.defineProperty(document, 'visibilityState', { value: s, configurable: true });
    document.dispatchEvent(new Event('visibilitychange'));
  }, state);
  await page.evaluate(() => { window.__qaSameDocument = true; });
  await hide('hidden');
  await page.waitForTimeout(1500);
  const stayed = await page.evaluate(async () => window.__qaSameDocument === true && (await navigator.serviceWorker.getRegistration())?.waiting != null);
  if (!stayed) fail(`${where} : la mise à jour s'applique au milieu d'une leçon`);
  else ok('mise à jour prête : rien ne change pendant la leçon, même page cachée');
  await hide('visible');
  const reloaded = page.waitForEvent('load', { timeout: 15_000 }).then(() => true).catch(() => false);
  await page.evaluate(() => { location.hash = '#/'; });
  let applied = await reloaded;
  if (!applied) {                             // the browser lets the former worker finish what it was doing: at the next opening then
    await page.goto('about:blank');
    await page.goto(BASE + '#/');
    applied = await waitTrue(page, async () => (await navigator.serviceWorker.getRegistration())?.waiting == null, null, 15_000).then(() => true).catch(() => false);
  }
  if (!applied) fail(`${where} : la mise à jour ne s'applique ni au retour sur « Aujourd'hui » ni à l'ouverture suivante`);
  else {
    await page.waitForSelector('.qa-hero');
    const after = await page.evaluate(async () => {
      const r = await navigator.serviceWorker.getRegistration();
      return { waiting: r?.waiting != null, controlled: navigator.serviceWorker.controller !== null, same: window.__qaSameDocument === true };
    });
    if (after.waiting || !after.controlled || after.same) fail(`${where} : après la mise à jour ${JSON.stringify(after)}`);
    else ok('mise à jour silencieuse : appliquée page cachée sur « Aujourd\'hui », sans message');
  }
  await cdp.detach();
  await context.close();
}

// ---- 4. budgets -------------------------------------------------------------------------------------------

async function firstStars(browser, throttle) {
  const context = await browser.newContext({ ...VIEWPORTS.phone, locale: 'fr-FR' });
  const page = await context.newPage();
  const cdp = await context.newCDPSession(page);
  await cdp.send('Network.enable');
  await cdp.send('Network.emulateNetworkConditions', { offline: false, ...NETWORKS[throttle] });
  await page.addInitScript(() => {
    new MutationObserver((_, observer) => {
      if (document.querySelector('.qa-skymap svg .qa-star')) {
        window.__qaFirstStars = Math.round(performance.now());
        observer.disconnect();
      }
    }).observe(document, { subtree: true, childList: true });
  });
  await page.goto(BASE + '#/carte');
  await page.waitForSelector('.qa-skymap svg .qa-star', { timeout: 60_000 });
  const ms = await page.evaluate(() => window.__qaFirstStars);
  await context.close();
  return ms;
}

async function budgets(browser, manifest) {
  console.log('\nbudgets');
  const assets = initialAssets();
  const js = assets.js.gzip / 1024;
  console.log(`  JS initial : ${(assets.js.raw / 1024).toFixed(1)} Ko, ${js.toFixed(1)} Ko gzip ; CSS initial ${(assets.css.gzip / 1024).toFixed(1)} Ko gzip`);
  if (js > 200) fail(`JS initial ${js.toFixed(1)} Ko gzip (budget 200 Ko)`);
  else ok(`JS initial ${js.toFixed(1)} Ko gzip ≤ 200 Ko`);
  const sky = fs.readdirSync(path.join(DIST, 'assets')).filter((f) => /^Sky-.*\.(js|css)$/.test(f))
    .map((f) => zlib.gzipSync(fs.readFileSync(path.join(DIST, 'assets', f)), { level: 9 }).length).reduce((a, b) => a + b, 0);
  ok(`carte du ciel chargée à la demande : ${(sky / 1024).toFixed(1)} Ko gzip (JS et CSS)`);
  const lesson = manifest.modules.flatMap((m) => m.chapitres).find((c) => c.n_cards > 0).id;
  for (const throttle of ['4g', 'slow-4g']) {
    const runs = [];
    for (let k = 0; k < 3; k += 1) runs.push(await firstCardTime(browser, BASE, lesson, throttle));
    const ms = runs.map((r) => r.ms).sort((a, b) => a - b)[1];
    const label = throttle === '4g' ? '4G simulée (9 Mbit/s, 170 ms)' : '4G lente simulée (1,6 Mbit/s, 150 ms)';
    console.log(`  première carte, ${label} : ${ms} ms (médiane de 3 : ${runs.map((r) => r.ms).join(', ')}), ${(runs[1].bytes / 1024).toFixed(0)} Ko transférés`);
    if (throttle === '4g' && ms >= 2000) fail(`première carte en 4G simulée : ${ms} ms (cible < 2 000 ms)`);
    const stars = [];
    for (let k = 0; k < 3; k += 1) stars.push(await firstStars(browser, throttle));
    const s = stars.sort((a, b) => a - b)[1];
    console.log(`  premières étoiles, ${label} : ${s} ms (médiane de 3 : ${stars.join(', ')})`);
    if (throttle === '4g' && s >= 2000) fail(`premières étoiles en 4G simulée : ${s} ms (cible < 2 000 ms)`);
  }
}

// ---- main ------------------------------------------------------------------------------------------------

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  for (const file of fs.readdirSync(OUT)) if (file.endsWith('.png')) fs.rmSync(path.join(OUT, file));
  const manifest = readJson(path.join(DIST, 'content', 'manifest.json'));
  const served = await serve(PORT);
  const browser = await chromium.launch();
  try {
    for (const [device, scheme] of [['phone', 'light'], ['phone', 'dark'], ['desktop', 'light'], ['desktop', 'dark']]) {
      await sky(browser, device, scheme, manifest);
    }
    await lights(browser, 'phone', 'dark', manifest);
    await lights(browser, 'desktop', 'light', manifest);
    await installable(browser, served, manifest);
    await budgets(browser, manifest);
  } finally {
    await browser.close();
    served.server.close();
  }
  console.log(`\n${shots.length} captures dans ${OUT}`);
  if (failures.length) {
    console.log(`\n${failures.length} échec(s) :`);
    for (const f of [...new Set(failures)]) console.log('  - ' + f);
    process.exitCode = 1;
  } else {
    console.log('Aucun échec.');
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
