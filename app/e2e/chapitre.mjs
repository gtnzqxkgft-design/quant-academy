#!/usr/bin/env node
// One chapter played from its first card to its last on a phone, for the one who writes it: what the student sees, card by card.
//
//   npm run content && npm run build                          (once; then `npm run content` alone after a change of the chapter)
//   node e2e/chapitre.mjs INFO-101/C1 [--fautes] [--section S2,S3 | --banques] [--device petit|telephone|bureau] [--sombre]
//                         [--content <dossier>] [--source <dossier du chapitre>] [--dist <dossier>] [--out <dossier des captures>] [--port 5490]      (from app/)
//
// --banques plays its exercises and one quiz in place of its cards. Without --fautes, every answer is right (always, in the quiz). With it, every program that is a trap is tried before the right one (each has to be
// « faux », with its own question), and every other question gets one of its wrong answers first. A screenshot of each moment, the
// usual checks of the text and of the width, and at the end the time the chapter takes: words read (150 a minute), signs typed on a
// phone (2 a second), and 12 s of thought for a question, 30 s for a program. It is an order of size, not a measure.
// The content is served from --content (app/public/content by default): no need to build again after a change of a chapter.
// Exit code 1 when a check fails.

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { VIEWPORTS, auditText, checkOverflow, fail, failures, readJson } from './parcours.mjs';
import { fillOrder, orderOf, playWork, putInOrder } from './gestes.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ROOT = path.resolve(APP, '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const [MODULE, CHAPTER] = (process.argv[2] ?? '').split(/[/.]/);
if (!/^[A-Z]+-\d{3}$/.test(MODULE ?? '') || !/^C\d+$/.test(CHAPTER ?? '')) {
  console.error('usage : node e2e/chapitre.mjs INFO-101/C1 [--fautes] [--section S2 | --banques] [--device petit|telephone|bureau] [--sombre]');
  process.exit(2);
}
const CH = `${MODULE}.${CHAPTER}`;
const PORT = Number(arg('port', '5490'));
const BASE = `http://localhost:${PORT}/`;
const CONTENT = path.resolve(arg('content', path.join(APP, 'public', 'content')));
const DIST = path.resolve(arg('dist', path.join(APP, 'dist')));
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'chapitre')));
const WRONG = process.argv.includes('--fautes');
const SECTIONS = arg('section', '').split(',').filter(Boolean);
const NAME = arg('device', 'telephone');
const DEVICE = { petit: { ...VIEWPORTS.phone, viewport: { width: 360, height: 640 } }, telephone: VIEWPORTS.phone, bureau: VIEWPORTS.desktop }[NAME];
const PRIMARY = '[data-primary="true"]';
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const flat = (words) => (words ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();

// ---- the site and the chapter -----------------------------------------------------------------------------------------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2', '.png': 'image/png', '.webmanifest': 'application/manifest+json',
};
const web = http.createServer((req, res) => {
  let rel = decodeURIComponent(new URL(req.url, BASE).pathname).slice(1);
  if (rel === '' || rel.endsWith('/')) rel += 'index.html';
  const [root, name] = rel.startsWith('content/') ? [CONTENT, rel.slice(8)] : [DIST, rel];
  const file = path.join(root, name);
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404).end(); return; }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(rel)] ?? 'application/octet-stream', 'Cache-Control': 'no-cache' }).end(fs.readFileSync(file));
});
const chapter = readJson(path.join(CONTENT, 'chapters', `${CH}.json`));
/** The programs of the traps, which the app never receives: read where the author wrote them. */
const TRAPS = (() => {
  const read = 'import json, sys, tomllib\nfrom pathlib import Path\n'
    + 'print(json.dumps({q["id"]: [t["programme"] for t in q.get("piege", []) if "programme" in t] for n in sys.argv[1:] if Path(n).exists() for q in tomllib.loads(Path(n).read_text("utf-8")).get("question", [])}))';
  const folder = path.resolve(arg('source', path.join(ROOT, 'academy', 'content', 'modules', MODULE, CHAPTER)));
  return JSON.parse(execFileSync('python3', ['-c', read, path.join(folder, 'cartes.toml'), path.join(folder, 'exercices.toml')], { encoding: 'utf8' }));
})();
const clean = (code) => code.replace(/^\n/, '');

// ---- the time it takes ---------------------------------------------------------------------------------------------------

const spent = {};                                  // section -> { cards, words, signs, seconds }
let now = null;
const count = (what, n) => { if (now) spent[now][what] += n; };
/** What has to be typed to go from one program to the other: the signs outside what both begin and end with, line by line. */
function typed(from, to) {
  const before = from.split('\n');
  return to.split('\n').filter((line) => !before.includes(line)).map((line) => {
    const near = before.reduce((best, one) => {
      let a = 0; while (a < one.length && a < line.length && one[a] === line[a]) a += 1;
      let b = 0; while (b < one.length - a && b < line.length - a && one[one.length - 1 - b] === line[line.length - 1 - b]) b += 1;
      return Math.max(best, a + b);
    }, 0);
    return Math.max(1, line.length - near);
  }).reduce((a, b) => a + b, 0);
}
const wordsIn = (page) => page.evaluate(() => (document.querySelector('.qa-stage')?.innerText ?? '').split(/\s+/).filter((w) => /\p{L}|\d/u.test(w)).length);

// ---- the gestures ----------------------------------------------------------------------------------------------------------

let page;
let shots = 0;
async function settle(ms = 300) { await wait(ms); }
async function shoot(what, full = false) {
  await settle();
  shots += 1;
  await page.screenshot({ path: path.join(OUT, `${String(shots).padStart(3, '0')}-${what}.png`), fullPage: full });
}
const label = async () => (await page.locator('.qa-confiance').count() ? 'Vérifier' : flat(await page.locator(PRIMARY).last().textContent()));
/** What he types. The simulated phone enlarges the page a little while he does, and Playwright then aims beside the buttons: back to its size. */
async function type(area, source) {
  await area.fill(source);
  const chrome = await page.context().newCDPSession(page);
  await chrome.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 });
  await chrome.detach();
  await page.waitForFunction(() => Math.abs((visualViewport?.scale ?? 1) - 1) < 0.001);
}

async function press(expected) {
  // « Valide avec ta confiance » stands in the place of the button: the touch that says how sure one is checks the answer.
  const sure = page.locator('.qa-confiance button:enabled', { hasText: 'Hésitant' });
  if (await sure.count() && expected.some((one) => ['Vérifier', 'Enregistrer ma réponse'].includes(one))) { await wait(420); await sure.click(); await wait(80); return; }
  for (let k = 0; k < 40; k += 1) {
    if (expected.includes(await label()) && await page.locator(PRIMARY).last().isEnabled()) break;
    await wait(100);
  }
  const seen = await label();
  if (!expected.includes(seen)) throw new Error(`bouton « ${seen} », attendu ${expected.join(' / ')}`);
  await wait(420);                                 // a double tap is ignored for that long
  await page.locator(PRIMARY).last().click();
}
const here = () => page.evaluate(() => {
  const article = document.querySelector('.qa-stage article.qa-card');
  return { slot: document.querySelector('.qa-lesson')?.getAttribute('data-slot'), id: article?.getAttribute('data-card'), kind: article?.getAttribute('data-kind') };
});

async function program(question, tag) {
  const programme = question.parts[0].programme;
  const area = page.locator('.qa-program .qa-editor textarea');
  await page.waitForSelector('.qa-program[data-python="ici"]', { timeout: 60_000 });
  count('seconds', 30);
  count('signs', typed(programme.depart, programme.corrige));
  const check = async (source, expected, name) => {
    await type(area, source);
    await press(['Vérifier']);
    await page.waitForSelector('.qa-program[data-verdict]', { timeout: 30_000 });
    const got = await page.locator('.qa-program').getAttribute('data-verdict');
    if (got !== expected) fail(`${tag}, ${name} : verdict « ${got} » au lieu de « ${expected} »`);
    await shoot(`${tag}-${name}`);
    return flat(await page.locator('.qa-sheet').innerText().catch(() => ''));
  };
  if (WRONG) {
    const starts = programme.depart.trim();
    if (!starts.includes('___')) {                                    // a program to repair: what he sees when he runs it first
      await page.locator('.qa-actionbar .qa-btn-secondary').first().click();
      await page.waitForSelector('.qa-run', { timeout: 30_000 });
      await shoot(`${tag}-lancer-le-depart`);
    }
    for (const [k, source] of (TRAPS[question.question_id] ?? []).entries()) {
      if (clean(source).trim() === starts) continue;                  // the program of the start is a trap: it cannot be checked
      const said = await check(clean(source), 'faux', `piege-${k + 1}`);
      if (!said.includes('?')) fail(`${tag} : le piège ${k + 1} ne pose aucune question (« ${said} »)`);
    }
  } else {
    await type(area, programme.corrige);
    await page.locator('[data-action="lancer"], .qa-actionbar .qa-btn-secondary').first().click();
    await page.waitForSelector('.qa-run', { timeout: 30_000 });
    await shoot(`${tag}-lancer`);
  }
  await check(programme.corrige, 'juste', 'juste');
}

async function fill(question, wrong, layout) {
  const stage = page.locator('.qa-stage');
  const scopes = question.parts.length === 1 ? [stage] : question.parts.map((_, k) => stage.locator(layout === 'sort' ? '.qa-sort-row' : '.qa-part').nth(k));
  let done = false;                                // one wrong part at a time
  for (const [k, part] of question.parts.entries()) {
    const scope = scopes[k];
    const bad = wrong && !done;
    if (part.type === 'qcm' || part.type === 'qcm_multi') {
      const picked = bad ? [part.choix.findIndex((c) => !c.correct)] : part.choix.map((c, i) => (c.correct ? i : -1)).filter((i) => i >= 0);
      for (const index of picked) {
        const button = scope.locator(`${layout === 'sort' ? '.qa-pill' : '.qa-choice'}[data-index="${index}"]`).first();
        if (!(await button.isDisabled()) && await button.getAttribute('aria-checked') !== 'true') await button.click();
      }
    } else if (part.type === 'ordre') {
      if (bad) await putInOrder(scope, orderOf(part, true), fail); else await fillOrder(scope, part, false, fail);
    } else {
      const field = scope.locator('input.qa-input, textarea').first();
      if (!(await field.isEditable())) continue;
      const right = part.type === 'texte' ? part.acceptees[0] : part.reponse;
      if (!wrong) count('signs', right.length);
      await field.fill(bad ? part.pieges[0]?.reponse ?? '999' : right);
    }
    done = done || bad;
  }
}

async function answer(question, tag, layout = 'default') {
  const sure = page.locator('.qa-seg-control button', { hasText: 'Hésitant' });
  if (await sure.count() && await sure.first().isEnabled()) await sure.first().click();
  if (question.parts[0].programme) { await program(question, tag); return; }
  count('seconds', 12 * question.parts.length);
  if (WRONG) {
    await fill(question, true, layout);
    await press(['Vérifier']);
    await page.waitForSelector('.qa-sheet');
    await shoot(`${tag}-faute`);
    if (flat(await page.locator('.qa-sheet-verdict').last().textContent()) !== 'Pas encore') fail(`${tag} : la mauvaise réponse n'est pas refusée`);
    await press(['Réessayer']);
  }
  await fill(question, false, layout);
  await press(['Vérifier']);
  await page.waitForSelector('.qa-sheet');
  if (flat(await page.locator('.qa-sheet-verdict').last().textContent()) !== 'Juste') fail(`${tag} : la bonne réponse n'est pas acceptée`);
  await shoot(`${tag}-juste`);
}

async function play(at) {
  const card = [chapter.mission, ...chapter.sections.flatMap((s) => s.cards)].find((c) => c?.id === at.id);
  if (!card) throw new Error(`carte inconnue ${at.id}`);
  const tag = `${at.id.replace(`${CH}.`, '')}-${at.slot === 'mission_return' ? 'retour' : card.kind}`;
  const question = card.ref ? chapter.questions[card.ref] : null;
  if (question?.parts[0].programme) await page.waitForSelector('.qa-program[data-python="ici"]', { timeout: 60_000 });
  await shoot(tag);
  if (await page.evaluate(() => document.documentElement.scrollHeight > innerHeight + 4)) await shoot(`${tag}-entiere`, true);
  if (at.slot === 'mission') {
    await fill(question, true, 'default');
    count('seconds', 20);
    await press(['Enregistrer ma réponse']);
  } else if (at.slot === 'mission_return') await answer(question, tag);
  else if (card.kind === 'recap') {
    for (const [k, ref] of card.refs.entries()) {
      await answer(chapter.questions[ref], `${tag}-${k + 1}`);
      if (k < card.refs.length - 1) await press(['Question suivante']);
      await settle();
    }
  } else if (['exemple', 'estompe', 'demonstration'].includes(card.kind)) {
    for (let k = 0; k < 20; k += 1) {
      const said = await label();
      if (said === 'Continuer') break;
      if (said === 'Vérifier') { await shoot(`${tag}-question`); await answer(question, tag); } else { await press([said]); count('seconds', 4); }
      await settle();
    }
  } else if (card.kind === 'travail') await playWork(page, card, (what) => shoot(`${tag}-${what}`), fail);
  else if (question) await answer(question, tag, card.kind === 'classer' ? 'sort' : 'default');
  await settle();
  count('words', await wordsIn(page));
  count('cards', 1);
  await auditText(page, tag);
  await checkOverflow(page, tag);
  await press(['Continuer', 'Commencer']);
}

const item = (kind) => page.getAttribute(`article[data-kind="${kind}"]`, 'data-item').catch(() => null);
async function changes(kind, was) {
  await page.waitForFunction(([k, id]) => (document.querySelector(`article[data-kind="${k}"]`)?.getAttribute('data-item') ?? id) !== id, [kind, was], { timeout: 30_000 });
}

/** The exercises, one after the other, then a quiz whose answers are all right. */
async function banks() {
  const bank = readJson(path.join(CONTENT, 'chapters', `${CH}.practice.json`)).questions;
  await page.goto(`${BASE}#/pratique/${CH}`);
  await page.locator('.qa-row[data-status]').first().click();
  const done = new Set();
  for (let guard = 0; guard < 80; guard += 1) {
    await page.waitForSelector('article[data-kind="exercice"][data-item]');
    const id = await item('exercice');
    const tag = id.replace(`${CH}.`, '').replace('/', '-');
    done.add(id.split('/')[0]);
    await shoot(tag);
    await answer(bank[id], tag);
    await auditText(page, tag);
    await checkOverflow(page, tag);
    const next = await label();
    await press([next]);
    if (next === 'Retour à la liste') break;
    await changes('exercice', id);
  }
  console.log(`${done.size} exercices joués`);
  const quiz = readJson(path.join(CONTENT, 'chapters', `${CH}.quiz.json`));
  await page.goto(`${BASE}#/quiz/${CH}`);
  await page.locator('.qa-predict-btn').nth(5).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  let was = null;
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await changes('quiz', was);
    was = await item('quiz');
    const question = quiz.questions[was];
    const tag = `quiz-${was.replace(`${CH}.`, '').replace('/', '-')}`;
    const programme = question.parts[0].programme;
    if (programme) {
      await page.waitForSelector('.qa-program[data-python="ici"]', { timeout: 60_000 });
      await page.locator('.qa-program .qa-editor textarea').fill(programme.corrige);
    } else await fill(question, false, 'default');
    await shoot(tag);
    await auditText(page, tag);
    await checkOverflow(page, tag);
    await press([await label()]);
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]', { timeout: 60_000 });
  await shoot('quiz-resultat', true);
  if (await page.getAttribute('article[data-kind="resultat-quiz"]', 'data-passed') !== 'true') fail('le quiz, tout juste, n\'est pas réussi');
  const missed = await page.locator('.qa-correction:not([data-tone="ok"])').count();
  console.log(`quiz : ${quiz.n_questions} questions, ${missed} correction(s) signalée(s)`);
}

/** The lesson opened at the first card of a section: the place the app keeps, written as it writes it. */
async function openAt(section) {
  const card = chapter.sections.find((s) => [section, `${CH}.${section}`].includes(s.id))?.cards[0];
  if (!card) throw new Error(`section inconnue ${section}`);
  await page.evaluate(async ([id, key]) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const tx = open.result.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: `pos:${id}`, value: { key, section: 0, index: 0, sections: 1, cards: 1, section_title: '', ts: '' } });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    open.result.close();
  }, [CH, card.id]);
  await page.reload();
  await page.waitForSelector(`.qa-stage article[data-card="${card.id}"]`);
}

async function main() {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(OUT, { recursive: true });
  await new Promise((resolve) => { web.listen(PORT, resolve); });
  const browser = await playwright.chromium.launch();
  const context = await browser.newContext({ ...DEVICE, colorScheme: process.argv.includes('--sombre') ? 'dark' : 'light', locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  await context.route((url) => url.hostname !== 'localhost', (route) => route.abort());      // no account, no other site
  page = await context.newPage();
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') fail(`console ${m.type()} « ${m.text().slice(0, 300)} »`); });
  page.on('pageerror', (e) => fail(`erreur JavaScript « ${e.message} »`));
  try {
    if (process.argv.includes('--banques')) await banks();
    else for (const section of SECTIONS.length ? SECTIONS : ['']) {
      await page.goto(`${BASE}#/lecon/${CH}`);
      await page.waitForSelector('.qa-stage article.qa-card');
      if (section) await openAt(section);
      for (let guard = 0; guard < 150; guard += 1) {
        const at = await here();
        if (at.slot === 'chapter_end') { await shoot('fin-du-chapitre', true); break; }
        if (at.slot === 'section_end') {
          await shoot(`fin-${now ?? ''}`, true);
          if (section) break;
          await press([await label()]);
        } else {
          now = /\.(S\d+)\./.exec(at.id)?.[1] ?? now;
          spent[now] ??= { cards: 0, words: 0, signs: 0, seconds: 0 };
          await play(at);
        }
        for (let k = 0; k < 100; k += 1) {
          const next = await here().catch(() => at);
          if (next.id !== at.id || next.slot !== at.slot) break;
          if (k === 99) throw new Error(`la carte ${at.id} ne change pas`);
          await wait(60);
        }
      }
    }
  } catch (error) {
    fail(`arrêt : ${error.message.split('\n').filter((line) => line.trim()).slice(0, 12).join(' / ')}`);
    await shoot('arret', true).catch(() => undefined);
  }
  await browser.close();
  web.close();
  let total = 0;
  for (const [id, { cards, words, signs, seconds }] of Object.entries(spent)) {
    const minutes = words / 150 + signs / 120 + seconds / 60;
    total += minutes;
    console.log(`${id} : ${cards} cartes, ${words} mots, ${signs} signes à taper, environ ${Math.round(minutes)} min`);
  }
  console.log(`${total > 0 ? `En tout, environ ${Math.round(total)} min sans aucune erreur. ` : ''}${shots} captures dans ${OUT}`);
  console.log(failures.length ? `${failures.length} échec(s)` : 'aucun échec');
  process.exit(failures.length ? 1 : 0);
}
await main();
