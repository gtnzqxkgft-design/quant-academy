#!/usr/bin/env node
// End-to-end check of the v2 build as Vercel serves it (vercel.json): app/dist with the v1 under
// /v1/, gzip, `trailingSlash: true`. In Chromium (Playwright), at 390 × 844 (phone, touch, light)
// and 1 280 × 800 (desktop, dark, keyboard):
//   - the whole of the hand-written chapter MATH-101.C1, card by card: mission, predictions, traps
//     with confidence, worked and faded examples, series and their `sinon` card, sorting, Python,
//     bridges, memos, recaps, the mission's return; right, wrong (twice: solution) and unreadable
//     answers; the reading mode and back; a reload in the middle (resume on the same card);
//   - a few cards of three chapters converted automatically (FIN-101.C3, INFO-101.C2, FIN-101.C1);
//   - the v1 page under /v1/ (its relative archive URL; the stlite CDN is stubbed);
//   - after every step: no console error, no internal identifier in document.body.innerText, no
//     KaTeX error, no horizontal overflow; a screenshot (deviceScaleFactor 1);
//   - weights (initial JS, largest chapter JSON, gzip) and time to the first card (4G simulated).
//
//   npm --prefix app run content && npm --prefix app run build && (copy the v1 to app/dist/v1)
//   node app/e2e/integration.mjs [--out <dossier des captures>] [--only phone|desktop] [--port 4180]
//
// Exit code 1 when a check fails; the report is printed at the end.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import zlib from 'node:zlib';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { checkFile, fillOrder, playWork } from './gestes.mjs';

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
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'integration')));
const ONLY = arg('only', '');
const PORT = Number(arg('port', '4180'));
const BASE = `http://localhost:${PORT}/`;

const DEVICES = {
  phone: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1, colorScheme: 'light' },
  desktop: { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1, colorScheme: 'dark' },
};

const failures = [];
const notes = [];
const shots = [];
const stats = { cards: 0, checks: 0, twins: 0 };
function fail(message) { failures.push(message); console.log('  ÉCHEC  ' + message); }
function note(message) { notes.push(message); }
function ok(message) { console.log('  ok     ' + message); }

const readJson = (file) => JSON.parse(fs.readFileSync(file, 'utf8'));
const CONTENT = path.join(DIST, 'content');

// ---- a static server like Vercel's output (gzip, directory index, trailing slash) -----------------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.zip': 'application/zip',
};

function serve(port) {
  const cache = new Map();
  const server = http.createServer((req, res) => {
    const url = new URL(req.url, 'http://x');
    let rel = decodeURIComponent(url.pathname);
    // trailingSlash: true — a path without a file extension and without a final slash is redirected.
    if (!rel.endsWith('/') && path.extname(rel) === '') {
      res.writeHead(308, { Location: rel + '/' + url.search });
      res.end();
      return;
    }
    if (rel.endsWith('/')) rel += 'index.html';
    const file = path.join(DIST, rel);
    if (!file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    const type = TYPES[path.extname(file)] ?? 'application/octet-stream';
    const compress = /json|javascript|css|html|svg/.test(type) && /gzip/.test(req.headers['accept-encoding'] ?? '');
    if (compress && !cache.has(file)) cache.set(file, zlib.gzipSync(fs.readFileSync(file), { level: 6 }));
    const body = compress ? cache.get(file) : fs.readFileSync(file);
    res.writeHead(200, { 'Content-Type': type, ...(compress ? { 'Content-Encoding': 'gzip' } : {}), 'Content-Length': body.length });
    res.end(body);
  });
  return new Promise((resolve) => server.listen(port, () => resolve(server)));
}

// ---- checks after every step -----------------------------------------------------------------------

const ID_RE = /\.C\d+\.[EQDKP]\d/g;
const CODE_RE = /[a-z_]+:[a-z0-9_]+/g;
const MODULE_RE = /\b[A-Z]{2,5}-\d{3}\b/g;

async function settle(page, ms = 280) {
  await page.waitForTimeout(ms);
  await page.waitForFunction(() => document.getAnimations()
    .every((a) => a.playState !== 'running' || a.effect?.getTiming().iterations === Infinity), null, { timeout: 2500 })
    .catch(() => undefined);
}

async function inspect(page, where) {
  stats.checks += 1;
  const r = await page.evaluate(([idSrc, codeSrc, moduleSrc]) => {
    const text = document.body.innerText;
    const around = (m) => text.slice(Math.max(0, m.index - 30), m.index + m[0].length + 30).replace(/\s+/g, ' ');
    const ids = [...text.matchAll(new RegExp(idSrc, 'g'))].map((m) => around(m));
    const codes = [...text.matchAll(new RegExp(codeSrc, 'g'))].map((m) => ({ match: m[0], around: around(m) }));
    const modules = [...text.matchAll(new RegExp(moduleSrc, 'g'))].map((m) => around(m));
    const katex = [...document.querySelectorAll('.katex-error')].map((n) => n.getAttribute('title') ?? n.textContent);
    const width = document.documentElement.clientWidth;
    const over = [];
    if (document.documentElement.scrollWidth > width + 1) over.push(`page ${document.documentElement.scrollWidth}px > ${width}px`);
    // An element past the right edge of the page, or past the edge of an ancestor that cuts it off
    // (overflow hidden or clip; a scrolling block, overflow auto, is fine: its content scrolls).
    const describe = (el, rect, what) => `${what} ${el.tagName.toLowerCase()}.${String(el.className).split(' ')[0]} `
      + `${Math.round(rect.left)}→${Math.round(rect.right)} « ${(el.textContent ?? '').trim().slice(0, 40)} »`;
    for (const el of document.body.querySelectorAll('*')) {
      const inMath = el.parentElement?.closest('.katex');
      if (inMath || el.closest('.qa-nuit-dessin, .qa-couverture, .qa-nappe')) continue;   // a drawing runs past its band on purpose
      const rect = el.getBoundingClientRect();
      if (rect.width < 2 || rect.height < 2) continue;
      let clipper = null;
      for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
        const ox = getComputedStyle(p).overflowX;
        if (ox !== 'visible') { clipper = { p, ox }; break; }
      }
      if (clipper === null) {
        if (rect.right > width + 1 || rect.left < -1) over.push(describe(el, rect, 'hors de la page'));
      } else if (clipper.ox === 'hidden' || clipper.ox === 'clip') {
        const box = clipper.p.getBoundingClientRect();
        if (rect.right > box.right + 1 || rect.left < box.left - 1) over.push(describe(el, rect, 'coupé'));
      }
      if (over.length > 4) break;
    }
    // « = 17 » at the end of a line and « km. » at the start of the next one (ui/mathBreaks.ts)
    const cut = [];
    for (const formula of document.querySelectorAll('.qa-nobr > .katex')) {
      const last = [...formula.querySelectorAll('.katex-base')].pop();
      const unit = formula.nextSibling;
      if (!last || unit?.nodeType !== Node.TEXT_NODE || !/\S/.test(unit.nodeValue)) continue;
      const range = document.createRange();
      const at = unit.nodeValue.search(/\S/);
      range.setStart(unit, at);
      range.setEnd(unit, at + 1);
      const box = range.getBoundingClientRect();
      if (box.height > 0 && box.top >= last.getBoundingClientRect().bottom - 2) cut.push(`${last.textContent}${unit.nodeValue}`);
    }
    const primary = [...document.querySelectorAll('[data-primary="true"]')].pop();
    let hidden = null;
    if (primary) {
      const b = primary.getBoundingClientRect();
      if (b.bottom > window.innerHeight + 1 || b.top < 0) hidden = `${Math.round(b.top)}→${Math.round(b.bottom)}`;
    }
    return { ids, codes, modules, katex, over, cut, hidden };
  }, [ID_RE.source, CODE_RE.source, MODULE_RE.source]);
  for (const id of r.ids) fail(`${where} : identifiant interne visible « ${id} »`);
  for (const c of r.codes) fail(`${where} : motif famille:détail visible « ${c.match} » (… ${c.around} …)`);
  for (const m of r.modules) note(`code de module dans le texte : « ${m} » (${where.split(' ')[0]})`);
  for (const k of r.katex) fail(`${where} : formule KaTeX en erreur « ${k} »`);
  for (const o of r.over) fail(`${where} : débordement horizontal ${o}`);
  for (const c of r.cut) fail(`${where} : unité ou ponctuation à la ligne après une formule « ${c} »`);
  if (r.hidden) fail(`${where} : bouton principal hors de l'écran (${r.hidden})`);
}

function watch(page, where) {
  page.on('console', (m) => {
    if (m.type() === 'error' || m.type() === 'warning') fail(`${where} : console ${m.type()} « ${m.text()} »`);
  });
  page.on('pageerror', (e) => fail(`${where} : erreur JavaScript « ${e.message} »`));
  page.on('response', (r) => { if (r.status() >= 400) fail(`${where} : ${r.status()} sur ${r.url()}`); });
}

function shooter(page, prefix) {
  let n = 0;
  return async (what) => {
    n += 1;
    const file = path.join(OUT, `${prefix}-${String(n).padStart(3, '0')}-${what}.png`);
    await page.screenshot({ path: file });
    shots.push(file);
  };
}

// ---- driving the cards -----------------------------------------------------------------------------

const PRIMARY = '[data-primary="true"]';

// « Valide avec ta confiance » stands in the place of the button: the touch that says how sure one is checks the answer.
let sureness = 'Hésitant';
const confiance = (page) => page.locator('.qa-confiance button', { hasText: sureness });
async function primaryLabel(page) {
  if (await confiance(page).count()) return 'Vérifier';
  return (await page.locator(PRIMARY).last().textContent())?.trim() ?? '';
}

async function clickPrimary(page, expected, keyboard = false) {
  if (await confiance(page).count()) {
    if (expected && !expected.some((one) => ['Vérifier', 'Enregistrer ma réponse'].includes(one))) throw new Error(`la confiance est demandée, attendu ${expected.join(' / ')}`);
    if (keyboard) await confiance(page).first().press('Enter'); else await confiance(page).first().click();
    await page.waitForTimeout(80);
    return;
  }
  const button = page.locator(PRIMARY).last();
  const label = (await button.textContent())?.trim();
  if (expected && !expected.includes(label)) throw new Error(`bouton principal « ${label} », attendu ${expected.join(' / ')}`);
  if (keyboard) {
    const tag = await page.evaluate(() => document.activeElement?.tagName ?? '');
    if (tag === 'BUTTON' || tag === 'A' || tag === 'TEXTAREA') await page.evaluate(() => document.activeElement.blur());
    await page.keyboard.press('Enter');
  } else {
    await button.click();
  }
  await page.waitForTimeout(60);
}

function wrongValue(part) {
  if (part.pieges && part.pieges.length) return part.pieges[0].reponse;
  if (part.type === 'texte') return 'zzz';
  if (part.type === 'fraction') return '999/1000';
  if (part.type === 'ensemble') return '{999}';
  if (part.type === 'expression') return '999*x + 1';
  return '999';
}

function rightValue(part) {
  if (part.type === 'texte') return part.acceptees[0] ?? part.reponse;
  return part.reponse;
}

function unreadable(part) {
  return part.type === 'texte' ? '' : '3 +* (';
}

function containers(page, question, layout) {
  const stage = page.locator('.qa-stage');
  if (question.parts.length === 1) return [stage];
  if (layout === 'sort') return question.parts.map((_, k) => stage.locator('.qa-sort-row').nth(k));
  return question.parts.map((_, k) => stage.locator('.qa-part').nth(k));
}

const CHOICE = ['qcm', 'qcm_multi'];

async function fill(page, question, mode, layout, keyboard) {
  const scopes = containers(page, question, layout);
  for (const [k, part] of question.parts.entries()) {
    const scope = scopes[k];
    const wrong = mode === 'wrong' && k === 0;
    if (CHOICE.includes(part.type)) {
      const sel = layout === 'sort' ? '.qa-pill' : '.qa-choice';
      // A wrong option still on offer (a struck one is disabled), one with a feedback first.
      const free = [];
      for (const [i, c] of part.choix.entries()) {
        if (c.correct) continue;
        const b = scope.locator(`${sel}[data-index="${i}"]`).first();
        if (!(await b.isDisabled())) free.push([i, c]);
      }
      const wrongIndex = (free.find(([, c]) => c.retour_md) ?? free[0])?.[0];
      const indexes = wrong && wrongIndex !== undefined ? [wrongIndex] : part.choix.map((c, i) => (c.correct ? i : -1)).filter((i) => i >= 0);
      for (const index of indexes) {
        const button = scope.locator(`${sel}[data-index="${index}"]`).first();
        if (await button.isDisabled()) continue;
        if ((await button.getAttribute('aria-checked')) === 'true') continue;
        if (keyboard && question.parts.length === 1 && layout !== 'sort') {
          const order = await scope.locator(sel).evaluateAll((els) => els.map((e) => Number(e.getAttribute('data-index'))));
          await page.keyboard.press(String(order.indexOf(index) + 1));
        } else {
          await button.click();
        }
      }
      continue;
    }
    if (part.type === 'ordre') {
      await fillOrder(scope, part, wrong, fail);
      continue;
    }
    const input = scope.locator('input.qa-input').first();
    if (!(await input.isEditable())) continue;
    const value = mode === 'invalid' && k === 0 ? unreadable(part) : wrong ? wrongValue(part) : rightValue(part);
    if (keyboard && question.parts.length === 1) {
      await input.focus();
      await page.keyboard.press('Control+A');
      await page.keyboard.type(value);
    } else {
      await input.fill(value);
    }
  }
}

const CONF = { sure: 'Sûr', hesitant: 'Hésitant', random: 'Au hasard' };

/** plan: '[sure|hesitant|random:]right|wrong-right|wrong-wrong|invalid-right' */
async function answer(page, question, plan, shoot, tag, { layout = 'default', keyboard = false } = {}) {
  const [conf, flow] = plan.includes(':') ? plan.split(':') : ['hesitant', plan];
  const steps = { right: ['right'], 'wrong-right': ['wrong', 'right'], 'wrong-wrong': ['wrong', 'wrong'],
    'invalid-right': ['invalid', 'right'] }[flow];
  if (!steps) throw new Error(`plan inconnu ${plan}`);
  sureness = CONF[conf];
  const confidence = page.locator('.qa-stage .qa-seg-control button', { hasText: CONF[conf] });      // a program asks it on its card
  if (await confidence.count() && await confidence.first().isEnabled()) await confidence.first().click();
  for (const [k, step] of steps.entries()) {
    await fill(page, question, step, layout, keyboard);
    await clickPrimary(page, ['Vérifier'], keyboard);
    await settle(page);
    if (step === 'invalid') {
      if (!(await page.locator('.qa-stage .qa-notice').count())) fail(`${tag} : une saisie illisible devrait afficher le message du correcteur`);
      if (await page.locator('.qa-sheet').count()) fail(`${tag} : une saisie illisible ne doit pas donner de verdict`);
      await shoot(`${tag}-illisible`);
      await inspect(page, `${tag} illisible`);
      continue;
    }
    const verdict = (await page.locator('.qa-sheet-verdict').last().textContent())?.trim();
    if (step === 'right' && verdict !== 'Juste') fail(`${tag} : verdict « ${verdict} » au lieu de « Juste »`);
    if (step === 'wrong' && verdict !== 'Pas encore') fail(`${tag} : verdict « ${verdict} » au lieu de « Pas encore »`);
    if (step === 'wrong') {
      await shoot(`${tag}-erreur-${k + 1}`);
      await inspect(page, `${tag} erreur ${k + 1}`);
      if (conf === 'sure' && !(await page.locator('.qa-sheet-note').count())) fail(`${tag} : phrase d'hypercorrection absente après une erreur « Sûr »`);
      if (k === 0 && steps[k + 1]) await clickPrimary(page, ['Réessayer'], keyboard);
      if (k === 1) {
        const label = await page.locator('.qa-stage .qa-after .qa-section-label', { hasText: /Solution/ }).count();
        const key = await page.locator('.qa-stage .qa-key-line').count();
        if (!label || !key) fail(`${tag} : la solution et la réponse attendue devraient s'afficher après deux erreurs`);
      }
    }
  }
}

async function current(page) {
  const slot = await page.getAttribute('.qa-lesson', 'data-slot');
  const article = page.locator('.qa-stage article.qa-card').first();
  return { slot, id: await article.getAttribute('data-card'), kind: await article.getAttribute('data-kind') };
}

async function waitForChange(page, before) {
  for (let k = 0; k < 60; k += 1) {
    const now = await current(page).catch(() => null);
    if (now && (now.id !== before.id || now.slot !== before.slot)) return now;
    await page.waitForTimeout(60);
  }
  throw new Error(`la carte ${before.id} ne change pas`);
}

function findCard(chapter, id) {
  if (chapter.mission && chapter.mission.id === id) return chapter.mission;
  for (const section of chapter.sections) for (const card of section.cards) if (card.id === id) return card;
  return null;
}

const short = (id) => (id ?? '').split('.').slice(-2).join('.');

const TWIN_LABEL = 'Même question, autres valeurs';
const twinsPlayed = new WeakMap();      // page -> chapters whose twin question was played

/** The twin question offered after a solution in a lesson (V2.md §6): another value set, answered right. */
async function playTwin(page, chapter, shoot, tag, keyboard) {
  await clickPrimary(page, [TWIN_LABEL], keyboard);
  await page.waitForSelector('.qa-stage article[data-kind="jumelle"]');
  await settle(page);
  await shoot(`${tag}-jumelle`);
  const item = await page.getAttribute('.qa-stage article[data-kind="jumelle"]', 'data-item');
  const practice = await page.evaluate(async (cid) => (await fetch(`content/chapters/${cid}.practice.json`)).json(), chapter.id);
  const question = practice.questions[item];
  if (!question) throw new Error(`question jumelle ${item} absente du fichier de pratique`);
  if (Object.keys(chapter.questions).includes(item)) fail(`${item} : la question jumelle reprend un jeu de valeurs de la leçon`);
  await answer(page, question, 'right', shoot, `${tag}-jumelle`, { keyboard });
  await settle(page);
  await shoot(`${tag}-jumelle-juste`);
  stats.twins += 1;
}

/** Plays the card on screen; returns when « Continuer » has been pressed. */
async function playCard(page, chapter, here, plans, shoot, keyboard) {
  const card = findCard(chapter, here.id);
  if (!card) throw new Error(`carte inconnue ${here.id}`);
  stats.cards += 1;
  const key = here.slot === 'mission_return' ? 'retour' : here.slot === 'mission' ? 'mission' : short(card.id);
  const plan = plans[key] ?? 'right';
  const tag = `${key}-${here.slot === 'mission_return' ? 'mission-retour' : card.kind}`;
  const q = card.ref ? chapter.questions[card.ref] : null;
  await settle(page);
  await shoot(tag);
  await inspect(page, tag);

  if (here.slot === 'mission') {
    await fill(page, q, 'wrong', 'default', false);
    sureness = 'Sûr';
    await clickPrimary(page, ['Enregistrer ma réponse']);
    await settle(page);
    await shoot(`${tag}-enregistree`);
  } else if (here.slot === 'mission_return') {
    const earlier = await page.locator('.qa-stage .qa-notice').count();
    if (!earlier) fail('retour de mission : la réponse du début devrait être rappelée');
    await answer(page, q, plan, shoot, tag, { keyboard });
    // What the mission taught is only readable here: it was once written in every course and never shown.
    if (card.apres_html && !(await page.locator('.qa-stage').innerText()).toLowerCase().includes('à retenir')) {
      fail('retour de mission : la conclusion (« À retenir ») manque');
    }
  } else if (card.kind === 'recap') {
    for (const [k, ref] of (card.refs ?? []).entries()) {
      await answer(page, chapter.questions[ref], k === 0 ? plan : 'right', shoot, `${tag}-${k + 1}`, { keyboard });
      if (k < card.refs.length - 1) {
        await clickPrimary(page, ['Question suivante'], keyboard);
        await settle(page);
      }
    }
  } else if (card.kind === 'python' && card.sortie && /\b(random|default_rng)\b/.test(card.code ?? '')) {
    await clickPrimary(page, ['Voir le résultat']);   // drawn at random: shown, never typed
  } else if (card.kind === 'python' && card.sortie) {
    const area = page.locator('.qa-stage textarea');
    if (plan.includes('wrong')) {
      await area.fill('16');
      await clickPrimary(page, ['Vérifier']);
      await settle(page);
      await shoot(`${tag}-erreur-1`);
      await inspect(page, `${tag} erreur`);
      await clickPrimary(page, ['Réessayer']);
    }
    await area.fill(card.sortie);
    await clickPrimary(page, ['Vérifier']);
  } else if (['exemple', 'estompe', 'demonstration'].includes(card.kind)) {
    for (let k = 0; k < 24; k += 1) {
      const label = await primaryLabel(page);
      const disabled = await page.locator(PRIMARY).last().isDisabled();
      if (['Voir la première étape', 'Étape suivante', 'Voir la fin de la solution'].includes(label)) {
        await clickPrimary(page, null, keyboard);
        await settle(page, 120);
      } else if (label === 'Vérifier' && q) {
        await shoot(`${tag}-a-toi`);
        await answer(page, q, plan, shoot, `${tag}-question`, { keyboard });
      } else if (label === 'Continuer' && disabled) {
        await shoot(`${tag}-etapes`);
        await page.locator('.qa-stage button', { hasText: plan === 'pas-trouve' ? 'Je n\'avais pas trouvé' : 'J\'avais trouvé' }).click();
      } else break;
    }
  } else if (card.kind === 'travail') {
    if (card.fichier) await checkFile(page, card.fichier, fail);
    await playWork(page, card, shoot, fail);
  } else if (q) {
    if (card.fichier) await checkFile(page, card.fichier, fail);
    await answer(page, q, plan, shoot, tag, { layout: card.kind === 'classer' ? 'sort' : 'default', keyboard });
  }
  await settle(page);
  await shoot(`${tag}-fin`);
  await inspect(page, `${tag} fin`);
  let label = await primaryLabel(page);
  if (label === TWIN_LABEL) {
    // After the solution, the same question with other values: played once per chapter and page, else « Continuer ».
    const played = twinsPlayed.get(page) ?? new Set();
    twinsPlayed.set(page, played);
    if (played.has(chapter.id)) {
      await page.locator('.qa-actionbar button.qa-btn-secondary', { hasText: 'Continuer' }).click();
      return;
    }
    played.add(chapter.id);
    await playTwin(page, chapter, shoot, tag, keyboard);
    label = await primaryLabel(page);
  }
  if (!['Continuer', 'Commencer'].includes(label)) throw new Error(`${here.id} : bouton « ${label} » au lieu de Continuer`);
  if (await page.locator(PRIMARY).last().isDisabled()) throw new Error(`${here.id} : Continuer reste désactivé`);
  if (keyboard && card.kind !== 'python') {
    await page.evaluate(() => document.activeElement?.blur?.());
    await page.keyboard.press('ArrowRight');
  } else {
    await clickPrimary(page);
  }
}

async function eventsOf(page) {
  return page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const all = await new Promise((resolve) => { const r = db.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
    db.close();
    return all;
  });
}

// ---- the whole hand-written chapter ---------------------------------------------------------------

const PLANS = {
  phone: {
    mission: 'wrong',
    'S1.c02': 'sure:wrong-right', 'S1.c04': 'wrong-wrong', 'S1.c05': 'invalid-right', 'S1.c06': 'sure:wrong-right',
    'S1.c08': 'wrong-right', 'S1.c10': 'random:right', 'S1.c12': 'wrong-right', 'S1.c13': 'wrong-right',
    'S1.c16': 'wrong-right', 'S1.c19': 'wrong-right',
    'S2.c02': 'sure:right', 'S2.c05': 'wrong-wrong', 'S2.c10': 'sure:wrong-right', 'S2.c12': 'invalid-right',
    'S3.c01': 'hesitant:wrong-right', 'S3.c12': 'wrong-wrong', 'S3.c14': 'wrong-right', 'S3.c17': 'wrong-right',
    'S4.c01': 'sure:wrong-wrong', 'S4.c07': 'wrong-right', 'S4.c09': 'sure:wrong-wrong',
    'S5.c05': 'wrong-right', 'S5.c07': 'right', 'S5.c08': 'random:wrong-right', retour: 'right',
    'S6.c01': 'right', 'S6.c02': 'wrong-right',
  },
  desktop: {
    mission: 'wrong',
    'S1.c02': 'random:right', 'S1.c04': 'wrong-right', 'S1.c06': 'sure:wrong-wrong', 'S1.c08': 'right',
    'S1.c13': 'wrong-wrong', 'S1.c16': 'right', 'S1.c11': 'wrong-right',
    'S2.c09': 'invalid-right', 'S2.c08': 'wrong-right',
    'S3.c05': 'sure:wrong-right', 'S3.c14': 'right',
    'S4.c05': 'wrong-right', 'S4.c12': 'wrong-wrong',
    'S5.c01': 'sure:right', 'S5.c07': 'wrong-right', retour: 'wrong-right',
    'S6.c01': 'wrong-right',
  },
};

// Where to reload (resume check) and where to open the reading mode, by device.
const MOMENTS = {
  phone: { reload: 'S2.c05', reading: 'S3.c05' },
  desktop: { reload: 'S3.c01', reading: 'S4.c02' },
};

async function wholeChapter(browser, name) {
  const manifest = readJson(path.join(CONTENT, 'manifest.json'));
  const context = await browser.newContext({ ...DEVICES[name], locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  const page = await context.newPage();
  watch(page, name);
  const shoot = shooter(page, name);
  const keyboard = name === 'desktop';

  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');             // first opening: the weekly goal, asked once
  await page.locator('.qa-goal', { hasText: '20 h' }).click();
  await page.waitForSelector('.qa-hero .qa-troncons');
  await settle(page);
  await shoot('accueil');
  await inspect(page, `${name} accueil`);

  await page.locator('.qa-hero a.qa-btn-primary').click();
  await page.waitForSelector('.qa-stage article.qa-card');
  const chapterId = decodeURIComponent(new URL(page.url()).hash.replace('#/lecon/', ''));
  if (chapterId !== 'MATH-101.C1') fail(`${name} : le premier chapitre ouvert est ${chapterId}`);
  const chapter = readJson(path.join(CONTENT, 'chapters', `${chapterId}.json`));
  const plans = PLANS[name];
  const moments = MOMENTS[name];
  const seen = new Set();
  let sectionEnds = 0;

  let here = await current(page);
  for (let guard = 0; guard < 200; guard += 1) {
    if (here.slot === 'chapter_end') break;
    if (here.slot === 'section_end') {
      await settle(page);
      sectionEnds += 1;
      await shoot(`fin-de-section-${sectionEnds}`);
      await inspect(page, `${name} fin de section ${sectionEnds}`);
      const before = here;
      await clickPrimary(page, [await primaryLabel(page)].filter((one) => one.startsWith('Section suivante')), keyboard);
      here = await waitForChange(page, before);
      continue;
    }
    const key = short(here.id);
    if (here.slot === 'card' && key === moments.reload && !seen.has('reload')) {
      seen.add('reload');
      await page.waitForTimeout(400);
      await page.reload();
      await page.waitForSelector('.qa-stage article.qa-card');
      const after = await current(page);
      if (after.id !== here.id) fail(`${name} reprise : après rechargement, carte ${after.id} au lieu de ${here.id}`);
      else ok(`${name} : reprise exacte après rechargement (${key})`);
      await settle(page);
      await shoot(`${key}-apres-rechargement`);
    }
    if (here.slot === 'card' && key === moments.reading && !seen.has('reading')) {
      seen.add('reading');
      if (keyboard) {
        await page.keyboard.press('Escape');          // leave the answer field (autofocus), then L
        await page.keyboard.press('l');
      } else await page.locator('a[aria-label^="Lire le cours"]').click();
      await page.waitForSelector('.qa-reading-section');
      await settle(page);
      await shoot('lecture');
      await inspect(page, `${name} lecture`);
      await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight * 0.45));
      await settle(page);
      await shoot('lecture-milieu');
      await inspect(page, `${name} lecture milieu`);
      if (keyboard) await page.keyboard.press('l');
      else await page.locator('.qa-lessonbar a', { hasText: 'Retour aux cartes' }).click();
      await page.waitForSelector('.qa-stage article.qa-card');
      const after = await current(page);
      if (after.id !== here.id) fail(`${name} lecture : retour sur la carte ${after.id} au lieu de ${here.id}`);
      else ok(`${name} : lecture continue puis retour sur la même carte (${key})`);
    }
    const before = here;
    await playCard(page, chapter, here, plans, shoot, keyboard);
    here = await waitForChange(page, before);
  }
  await settle(page);
  await shoot('fin-du-chapitre');
  await inspect(page, `${name} fin du chapitre`);
  if (here.slot !== 'chapter_end') fail(`${name} : la fin du chapitre n'apparaît pas`);

  // What the log says: every card of the chapter answered (or skipped), the sinon card as planned.
  const events = await eventsOf(page);
  const counts = events.reduce((acc, e) => ({ ...acc, [e.kind]: (acc[e.kind] ?? 0) + 1 }), {});
  ok(`${name} : événements ${JSON.stringify(counts)}`);
  const answered = new Set(events.filter((e) => e.kind === 'card_answered' && e.payload.final).map((e) => e.payload.card_id));
  const skipped = new Set(events.filter((e) => e.kind === 'card_skipped').map((e) => e.payload.card_id));
  const all = chapter.sections.flatMap((s) => s.cards.map((c) => c.id));
  const missing = all.filter((id) => !answered.has(id) && !skipped.has(id));
  if (missing.length) fail(`${name} : cartes sans réponse finale ni saut : ${missing.map(short).join(', ')}`);
  else ok(`${name} : ${all.length} cartes, toutes répondues (${skipped.size} sautée(s) après une série réussie)`);
  const sinon = chapter.sections[0].cards.find((c) => c.only_if_error);
  if (sinon) {
    const shown = answered.has(sinon.id);
    const expectShown = (plans['S1.c08'] ?? 'right') !== 'right';
    if (shown !== expectShown) fail(`${name} : carte « sinon » ${shown ? 'montrée' : 'sautée'} à tort`);
    else ok(`${name} : carte « sinon » ${shown ? 'montrée après l\'erreur de la série' : 'sautée après une série réussie'}`);
  }
  const unreadableCounted = events.filter((e) => e.kind === 'card_answered' && e.payload.raw && JSON.stringify(e.payload.raw).includes('3 +* ('));
  if (unreadableCounted.length) fail(`${name} : une saisie illisible a été enregistrée comme essai`);
  else ok(`${name} : aucune saisie illisible comptée`);
  const mission = events.find((e) => e.kind === 'mission_answered');
  const retour = events.find((e) => e.kind === 'card_answered' && e.payload.retour_mission);
  if (!mission || !retour) fail(`${name} : mission ou retour de mission absent du journal`);

  // The home screen now offers the next chapter.
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero .qa-troncons');
  await settle(page);
  await shoot('accueil-apres-chapitre');
  await inspect(page, `${name} accueil après le chapitre`);
  const mode = await page.getAttribute('.qa-hero', 'data-mode');
  if (mode !== 'suivant') fail(`${name} : l'accueil devrait proposer le chapitre suivant (« ${mode} »)`);
  await context.close();
  return manifest;
}

// ---- a few cards of the first Python chapters --------------------------------------------------------

const AUTO = [
  ['INFO-101.C2', 12, { 'S1.c08': 'wrong-right' }],
  ['INFO-101.C3', 12, {}],
];

async function autoChapters(browser, name) {
  const context = await browser.newContext({ ...DEVICES[name], locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  const page = await context.newPage();
  watch(page, `${name} auto`);
  const keyboard = name === 'desktop';
  // Only a chapter still converted: a rewritten one asks for programs, played by the tests of the lessons (e2e/journee.mjs, e2e/connais.mjs).
  const rewritten = new Set(readJson(path.join(CONTENT, 'manifest.json')).modules.flatMap((m) => m.chapitres).filter((c) => c.hand_written).map((c) => c.id));
  for (const [id, count, plans] of AUTO) {
    if (rewritten.has(id)) { note(`${name} : ${id} est réécrit à la main, plus rien à essayer ici`); continue; }
    const chapter = readJson(path.join(CONTENT, 'chapters', `${id}.json`));
    const shoot = shooter(page, `${name}-auto-${id.replace('.', '-')}`);
    await page.goto(BASE + `#/lecon/${id}`);
    // A card of this chapter: the last screen of the previous one stays for an instant (same page, hash route).
    await page.waitForSelector(`.qa-stage article[data-card^="${id}."]`);
    let here = await current(page);
    if (here.slot === 'mission') {
      await playCard(page, chapter, here, plans, shoot, keyboard);
      here = await waitForChange(page, here);
    }
    let played = 0;
    for (; played < count && here.slot === 'card'; played += 1) {
      const before = here;
      await playCard(page, chapter, here, { ...plans, 'S1.c18': 'pas-trouve' }, shoot, keyboard);
      here = await waitForChange(page, before);
    }
    // The loop stops at the end of the first section when it is shorter than `count`.
    const expected = Math.min(count, chapter.sections[0].cards.length);
    if (played < expected) fail(`${name} : ${id}, ${played} carte(s) jouée(s) au lieu de ${expected}`);
    // Then the first Python card and the first trap further on, wherever they are.
    for (const kind of ['python', 'piege', 'demonstration']) {
      const target = chapter.sections.flatMap((s) => s.cards).find((c) => c.kind === kind && (kind !== 'python' || c.sortie));
      if (!target) continue;
      await page.evaluate(async ([chapterId, cardId]) => {
        const open = indexedDB.open('quant-academy-v2');
        await new Promise((resolve) => { open.onsuccess = resolve; });
        const tx = open.result.transaction('kv', 'readwrite');
        tx.objectStore('kv').put({ key: `pos:${chapterId}`, value: { key: cardId, section: 0, index: 0, sections: 1, cards: 1, section_title: '', ts: new Date().toISOString() } });
        await new Promise((resolve) => { tx.oncomplete = resolve; });
        open.result.close();
      }, [id, target.id]);
      await page.reload();
      await page.waitForSelector(`article[data-card="${target.id}"]`);
      const there = await current(page);
      await playCard(page, chapter, there, { [short(target.id)]: kind === 'python' ? 'wrong-right' : 'right' }, shoot, keyboard);
      await waitForChange(page, there);
    }
    ok(`${name} : ${id}, ${played} cartes puis une carte Python, un piège, une démonstration`);
  }
  await context.close();
}

// ---- v1 under /v1/ -------------------------------------------------------------------------------------

async function v1(browser) {
  const context = await browser.newContext({ ...DEVICES.desktop, colorScheme: 'dark' });
  // The stlite CDN is out of reach here: its module is replaced by a stub whose mount() fetches the
  // archives exactly as given (relative URLs resolved against the page), and records the answers.
  await context.route('https://cdn.jsdelivr.net/**', (route) => {
    const url = route.request().url();
    if (url.endsWith('.css')) return route.fulfill({ status: 200, contentType: 'text/css', body: '' });
    return route.fulfill({
      status: 200, contentType: 'text/javascript', body: `
        export async function mount(options, root) {
          const out = [];
          for (const archive of options.archives) {
            const url = new URL(archive.url, document.baseURI).href;
            const r = await fetch(url);
            const bytes = new Uint8Array(await r.arrayBuffer());
            out.push({ url, status: r.status, size: bytes.length, magic: String.fromCharCode(bytes[0], bytes[1]) });
          }
          window.__v1 = { entrypoint: options.entrypoint, archives: out };
          root.textContent = 'stub';
        }`,
    });
  });
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  const response = await page.goto(BASE + 'v1');
  const finalUrl = page.url();
  if (!finalUrl.endsWith('/v1/')) fail(`v1 : /v1 devrait mener à /v1/ (arrivé sur ${finalUrl})`);
  else ok('v1 : /v1 redirigé vers /v1/ (trailingSlash)');
  if (response.status() !== 200) fail(`v1 : statut ${response.status()}`);
  await page.waitForFunction(() => window.__v1 !== undefined, null, { timeout: 10000 }).catch(() => undefined);
  const v1info = await page.evaluate(() => window.__v1 ?? null);
  const title = await page.title();
  if (!v1info) fail(`v1 : mount() n'a pas été appelé (${errors.join(' ; ')})`);
  else {
    const a = v1info.archives[0];
    if (!a.url.endsWith('/v1/academy.zip?v=' + a.url.split('?v=')[1]) || a.status !== 200 || a.magic !== 'PK') {
      fail(`v1 : archive ${a.url} → ${a.status}, ${a.size} octets, début « ${a.magic} »`);
    } else ok(`v1 : ${a.url.replace(BASE, '/')} → 200, ${(a.size / 1024).toFixed(0)} Kio, zip valide ; titre « ${title} »`);
  }
  const loading = await page.locator('#qa-loading h1').textContent().catch(() => null);
  if (loading?.trim() !== 'Quant Academy') fail('v1 : écran de chargement absent');
  await context.close();
}

// ---- weights and time to the first card ------------------------------------------------------------------

function gz(file) {
  const data = fs.readFileSync(file);
  return { raw: data.length, gzip: zlib.gzipSync(data, { level: 9 }).length };
}

function weights() {
  const html = fs.readFileSync(path.join(DIST, 'index.html'), 'utf8');
  const js = [...new Set([...html.matchAll(/<script[^>]+src="\.?\/?([^"]+\.js)"/g), ...html.matchAll(/<link[^>]+rel="modulepreload"[^>]+href="\.?\/?([^"]+\.js)"/g)].map((m) => m[1]))];
  const css = [...new Set([...html.matchAll(/<link[^>]+rel="stylesheet"[^>]+href="\.?\/?([^"]+\.css)"/g)].map((m) => m[1]))];
  const sum = (files) => files.map((f) => gz(path.join(DIST, f))).reduce((a, b) => ({ raw: a.raw + b.raw, gzip: a.gzip + b.gzip }), { raw: 0, gzip: 0 });
  const chapters = fs.readdirSync(path.join(CONTENT, 'chapters')).map((f) => ({ f, ...gz(path.join(CONTENT, 'chapters', f)) }))
    .sort((a, b) => b.gzip - a.gzip);
  return { js: sum(js), css: sum(css), jsFiles: js, chapters, manifest: gz(path.join(CONTENT, 'manifest.json')) };
}

const NETWORKS = {
  '4g': { latency: 170, downloadThroughput: 9e6 / 8, uploadThroughput: 9e6 / 8 },
  'slow-4g': { latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 },
};

async function firstCard(browser, chapterId, throttle) {
  const context = await browser.newContext({ ...DEVICES.phone, locale: 'fr-FR' });
  const page = await context.newPage();
  if (throttle) {
    const cdp = await context.newCDPSession(page);
    await cdp.send('Network.enable');
    await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
    await cdp.send('Network.emulateNetworkConditions', { offline: false, ...NETWORKS[throttle] });
  }
  await page.addInitScript(() => {
    new MutationObserver((_, observer) => {
      if (document.querySelector('.qa-stage article.qa-card')) {
        window.__qaFirstCard = Math.round(performance.now());
        observer.disconnect();
      }
    }).observe(document, { subtree: true, childList: true });
  });
  await page.goto(BASE + `#/lecon/${chapterId}`);
  await page.waitForSelector('.qa-stage article.qa-card', { timeout: 60000 });
  const ms = await page.evaluate(() => window.__qaFirstCard ?? Math.round(performance.now()));
  await context.close();
  return ms;
}

// ---- main ------------------------------------------------------------------------------------------

async function main() {
  if (!fs.existsSync(path.join(CONTENT, 'manifest.json'))) throw new Error('app/dist/content absent : lancer npm run content puis npm run build');
  fs.mkdirSync(OUT, { recursive: true });
  const devices = ['phone', 'desktop'].filter((d) => !ONLY || ONLY.split(',').includes(d));
  // Only the screenshots of the devices about to run are replaced.
  for (const file of fs.readdirSync(OUT)) {
    if (file.endsWith('.png') && devices.some((d) => file.startsWith(`${d}-`))) fs.rmSync(path.join(OUT, file));
  }
  const server = await serve(PORT);
  const browser = await chromium.launch();
  try {
    if (fs.existsSync(path.join(DIST, 'v1', 'index.html'))) await v1(browser);
    else note('app/dist/v1 absent : la v1 n\'est pas vérifiée');
    for (const name of devices) {
      console.log(`\n${name} : le chapitre MATH-101.C1 en entier`);
      await wholeChapter(browser, name);
      console.log(`${name} : chapitres convertis automatiquement`);
      await autoChapters(browser, name);
    }
    const w = weights();
    console.log(`\nJS initial : ${(w.js.gzip / 1024).toFixed(1)} Ko gzip (${(w.js.raw / 1024).toFixed(1)} Ko), ${w.jsFiles.join(', ')}`);
    console.log(`CSS initial : ${(w.css.gzip / 1024).toFixed(1)} Ko gzip ; manifeste : ${(w.manifest.gzip / 1024).toFixed(1)} Ko gzip`);
    for (const c of w.chapters.slice(0, 4)) console.log(`  ${c.f} : ${(c.gzip / 1024).toFixed(1)} Ko gzip (${(c.raw / 1024 / 1024).toFixed(2)} Mo brut)`);
    if (w.js.gzip > 200 * 1024) fail('JS initial au-dessus de 200 Ko gzip');
    for (const c of w.chapters) if (c.gzip > 150 * 1024) note(`chapitre au-dessus de 150 Ko gzip : ${c.f} (${(c.gzip / 1024).toFixed(1)} Ko)`);
    const local = await firstCard(browser, 'MATH-101.C1', null);
    const g4 = await firstCard(browser, 'MATH-101.C1', '4g');
    const slow = await firstCard(browser, 'MATH-101.C1', 'slow-4g');
    console.log(`Première carte de MATH-101.C1 : ${local} ms sans limite, ${g4} ms en 4G simulée (9 Mbit/s, 170 ms), ${slow} ms en 4G lente (1,6 Mbit/s, 150 ms)`);
    if (g4 > 2000) fail(`première carte en 4G simulée : ${g4} ms (cible 2 000 ms)`);
  } finally {
    await browser.close();
    server.close();
  }
  console.log(`\n${stats.cards} cartes jouées, ${stats.twins} question(s) jumelle(s), ${stats.checks} contrôles d'écran, ${shots.length} captures dans ${OUT}`);
  const distinct = [...new Set(notes)];
  if (distinct.length) {
    console.log(`${distinct.length} remarque(s) :`);
    for (const n of distinct) console.log('  - ' + n);
  }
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
