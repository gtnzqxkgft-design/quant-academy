#!/usr/bin/env node
// The fixes of the v2 review, checked in a real browser (Playwright, Chromium), clock under control:
//   - the first week begun on Saturday: a goal in proportion of the days left, nothing to catch up on Monday;
//   - review offline after a lesson: the practice file was kept on the device, and when
//     it is missing, a card with « Réessayer » instead of a queue skipped in silence;
//   - « Aujourd'hui »: the Practice block aims at the chapter begun, Clôture is a link, and so is the light block when the
//     app was built with the former version (VITE_QA_V1=oui, to give to this script too);
//   - the closing block (#/cloture): questions on the notions of the day, then « Demain »;
//   - the end of a failed quiz at 390 px: no button cut, the missed notions are those of the questions;
//   - « Moi »: « Ce que tu retiens »; a figure opened full screen.
// Phone 390 × 844 (touch) light and dark, desktop 1 280 × 800 dark. Screenshots of every step.
//
//   cd app && npm run build && (npx vite preview --port 4391 --strictPort &)
//   node e2e/correctifs.mjs [--url http://localhost:4391/] [--out <dossier des captures>]
//
// Exit code 1 when a check fails.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import {
  VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, clickPrimary, settle, answerQuestion, playSection,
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
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const BASE = arg('url', 'http://localhost:4391/');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'correctifs')));
const CONTENT = path.join(APP, 'dist', 'content');
const WEDNESDAY = new Date('2026-12-16T09:00:00+01:00');
const THURSDAY = new Date('2026-12-17T08:30:00+01:00');
const SATURDAY = new Date('2026-12-19T10:00:00+01:00');
const MONDAY = new Date('2026-12-21T10:00:00+01:00');

function ok(message) { console.log('  ok     ' + message); }
const files = new Map();
function chapterFile(id, kind = '') {
  const key = `${id}${kind}`;
  if (!files.has(key)) files.set(key, readJson(path.join(CONTENT, 'chapters', `${id}${kind}.json`)));
  return files.get(key);
}

function shooter(page, prefix) {
  let n = 0;
  return async (what, options = {}) => {
    n += 1;
    await page.screenshot({ path: path.join(OUT, `${prefix}-${String(n).padStart(2, '0')}-${what}.png`), fullPage: !!options.full });
  };
}

function watch(page, where, offline) {
  page.on('console', (m) => {
    if (m.type() !== 'error') return;
    if (offline() && /Failed to load resource|ERR_INTERNET_DISCONNECTED|Failed to fetch|no-response/.test(m.text())) return;
    fail(`${where} : console « ${m.text()} »`);
  });
  page.on('pageerror', (e) => fail(`${where} : erreur JavaScript « ${e.message} »`));
  page.on('response', (r) => { if (r.status() >= 400 && !r.url().includes('/v1/')) fail(`${where} : ${r.status()} sur ${r.url()}`); });
}

async function chooseGoal(page, hours) {
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');
  await page.locator('.qa-goal', { hasText: `${hours} h` }).click();
  await page.waitForSelector('.qa-week');
  await settle(page);
}

async function weekText(page) {
  return (await page.locator('.qa-week').textContent())?.replace(/\s+/g, ' ').trim() ?? '';
}

async function cached(page, fragment) {
  return page.evaluate(async (f) => {
    const cache = await caches.open('qa-cours');
    return (await cache.keys()).some((r) => r.url.includes(f));
  }, fragment);
}

// ---- 1. the first week begun on Saturday -------------------------------------------------------------

async function firstWeek(browser) {
  const where = 'première semaine';
  console.log(`\n${where}`);
  const context = await browser.newContext({ ...VIEWPORTS.phone, colorScheme: 'dark', locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block' });
  const page = await context.newPage();
  await page.clock.install({ time: SATURDAY });
  watch(page, where, () => false);
  const shoot = shooter(page, 'tel-sombre-semaine');
  await chooseGoal(page, 25);
  await shoot('samedi', { full: true });
  await auditText(page, `${where} samedi`);
  const saturday = await weekText(page);
  // 25 h over 6 work days (Sunday off): 1 day left on Saturday, so 25 × 60 / 6 = 250 min.
  if (!saturday.includes('sur 4 h 10')) fail(`${where} : samedi « ${saturday} »`);
  else ok(`samedi, objectif de 25 h : « ${saturday.slice(0, 150)}… »`);
  await page.clock.setSystemTime(MONDAY);
  await page.reload();
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('lundi', { full: true });
  const monday = await weekText(page);
  if (!monday.includes('sur 25 h') || /rattrape/.test(monday) || /Première semaine/.test(monday)) fail(`${where} : lundi « ${monday} »`);
  else ok(`lundi : « ${monday.slice(0, 120)}… », rien à rattraper`);
  await context.close();
}

// ---- 2. a day on the phone: lesson, offline review, closing, quiz, Moi -----------------------------------

async function phone(browser) {
  const where = 'téléphone';
  console.log(`\n${where}`);
  let offline = false;
  const context = await browser.newContext({ ...VIEWPORTS.phone, colorScheme: 'light', locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  const page = await context.newPage();
  await page.clock.install({ time: WEDNESDAY });
  watch(page, where, () => offline);
  const shoot = shooter(page, 'tel');
  await chooseGoal(page, 25);
  const week = await weekText(page);
  // Wednesday to Saturday: 4 work days of 6, so 25 h × 4 / 6 = 16 h 40.
  if (!week.includes('sur 16 h 40')) fail(`${where} : mercredi, première semaine « ${week} »`);
  else ok('mercredi, première semaine : objectif de 16 h 40 sur 25 h (4 jours de travail sur 6)');
  await page.clock.fastForward(5000);
  await page.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 30_000 })
    .then(() => ok('service worker en place'))
    .catch(() => fail(`${where} : le service worker ne prend pas la main`));

  // The first section of the hand-written chapter, from « Commencer ».
  await page.locator('.qa-hero a.qa-btn-primary').click();
  await page.waitForSelector('.qa-stage article.qa-card');
  const id = await page.evaluate(() => location.hash.split('/').pop());
  if (id !== 'MATH-101.C1') fail(`${where} : « Commencer » ouvre ${id}`);
  const chapter = chapterFile(id);
  const end = await playSection(page, chapter, {}, async () => undefined);
  if (end.slot !== 'section_end') fail(`${where} : pas de fin de section`);
  await page.clock.fastForward(4000);
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await page.clock.fastForward(6000);
  let kept = false;
  for (let k = 0; k < 80 && !kept; k += 1) {                                   // waitForFunction does not wait for a promise here
    await page.waitForTimeout(250);
    kept = await cached(page, 'MATH-101.C1.practice.json') && await cached(page, 'MATH-101.C1.quiz.json');
  }
  if (!kept) fail(`${where} : pratique et quiz du chapitre commencé pas gardés pour le hors-ligne`);
  else ok('pratique et quiz du chapitre commencé gardés sur l\'appareil');

  // Today: the Practice block aims at the chapter begun; Clôture is a link; the light block too, when ./v1/ is there.
  const former = process.env.VITE_QA_V1 === 'oui' ? './v1/' : null;
  await settle(page);
  await shoot('aujourdhui', { full: true });
  await page.evaluate(() => { location.hash = '#/cours/parcours'; });
  await page.waitForSelector('.qa-block');
  const blocks = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.qa-block')]
    .map((b) => [b.getAttribute('data-block'), b.getAttribute('href')])));
  if (blocks.pratique !== '#/pratique/MATH-101.C1') fail(`${where} : bloc Pratique vers ${blocks.pratique}`);
  if (blocks.cloture !== '#/cloture') fail(`${where} : bloc Clôture vers ${blocks.cloture}`);
  if (blocks.leger !== former) fail(`${where} : bloc léger vers ${blocks.leger}`);
  if (blocks.pratique === '#/pratique/MATH-101.C1' && blocks.cloture === '#/cloture' && blocks.leger === former) {
    ok('blocs : Pratique vers le chapitre commencé, Clôture vers #/cloture, bloc léger ' + (former === null ? 'sans lien' : `vers ${former}`));
  }

  // The next day, offline: the reviews are there.
  await page.clock.setSystemTime(THURSDAY);
  await page.goto(BASE + '#/');
  await page.reload();
  await page.waitForSelector('.qa-week');
  const due = Number(await page.getAttribute('.qa-geste[data-due]', 'data-due'));
  if (!(due > 0)) fail(`${where} : aucune révision due le lendemain`);
  offline = true;
  await context.setOffline(true);
  await page.goto(BASE + '#/revision');
  const card = page.locator('article[data-kind="revision"]');
  const shown = await card.waitFor({ timeout: 15_000 }).then(() => true).catch(() => false);
  await settle(page);
  await shoot('revision-hors-ligne');
  if (!shown) fail(`${where} : hors ligne, aucune question de révision (« ${(await page.locator('.qa-page').textContent())?.slice(0, 120)} »)`);
  else ok(`hors ligne : ${due} révisions dues, la première question s'affiche`);
  if (shown) {
    const item = await card.getAttribute('data-item');
    const kp = await card.getAttribute('data-notion');
    await answerQuestion(page, chapterFile(kp.split(':')[0], '.practice').questions[item], 'right', shoot, 'revision-hors-ligne');
  }

  // The practice file gone from the cache: « Réessayer », then the question once online.
  await page.evaluate(async () => {
    const cache = await caches.open('qa-cours');
    for (const r of await cache.keys()) if (r.url.includes('.practice.json')) await cache.delete(r);
  });
  await page.reload();
  const missing = page.locator('[data-kind="revision-indisponible"]');
  const told = await missing.waitFor({ timeout: 15_000 }).then(() => true).catch(() => false);
  await settle(page);
  await shoot('revision-hors-ligne-fichier-absent');
  const text = told ? (await missing.textContent())?.replace(/\s+/g, ' ').trim() : '';
  if (!told) fail(`${where} : fichier de pratique absent hors ligne, pas de message (« ${(await page.locator('.qa-page').textContent())?.slice(0, 120)} »)`);
  else ok(`fichier absent hors ligne : « ${text} »`);
  await auditText(page, `${where} révision hors ligne`);
  if (await page.locator('[data-kind="bilan-revision"]').count()) fail(`${where} : bilan affiché alors que des révisions sont dues`);
  offline = false;
  await context.setOffline(false);
  if (told) {
    await missing.locator('button', { hasText: 'Réessayer' }).click();
    const back = await card.waitFor({ timeout: 15_000 }).then(() => true).catch(() => false);
    if (!back) fail(`${where} : « Réessayer » en ligne ne montre pas la question`);
    else ok('« Réessayer » en ligne : la question s\'affiche');
    await settle(page);
    await shoot('revision-reessayer');
  }

  // Closing block: the notions of the day, then « Demain ».
  await page.goto(BASE + '#/cloture');
  const closing = page.locator('article[data-kind="cloture"]');
  const asked = await closing.waitFor({ timeout: 15_000 }).then(() => true).catch(() => false);
  if (!asked) fail(`${where} : la clôture ne pose aucune question après une révision du jour`);
  let n = 0;
  while (asked && n < 3 && await closing.count()) {
    const item = await closing.getAttribute('data-item');
    const kp = await closing.getAttribute('data-notion');
    await settle(page);
    if (n === 0) await shoot('cloture-question');
    await answerQuestion(page, chapterFile(kp.split(':')[0], '.practice').questions[item], n === 0 ? 'wrong-right' : 'right', shoot, `cloture-${n + 1}`);
    n += 1;
    await clickPrimary(page, ['Question suivante', 'Terminer']);
    await page.waitForTimeout(150);
  }
  if (asked) {
    const tomorrow = await page.locator('article[data-kind="cloture-demain"]').waitFor({ timeout: 5000 }).then(() => true).catch(() => false);
    await settle(page);
    await shoot('cloture-demain');
    if (!tomorrow) fail(`${where} : pas de carte « Demain » à la fin de la clôture`);
    else ok(`clôture : ${n} question(s) sur les notions du jour, puis « Demain »`);
    await auditText(page, `${where} clôture`);
    await checkOverflow(page, `${where} clôture`);
  }

  // A failed quiz: the end at 390 px, the notions to review.
  await page.goto(BASE + '#/quiz/MATH-101.C1');
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn', { hasText: /^5$/ }).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  const quiz = chapterFile('MATH-101.C1', '.quiz');
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await page.waitForSelector('article[data-kind="quiz"]');
    await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je ne sais pas' }).click();
    await page.waitForTimeout(100);
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
  await settle(page);
  await shoot('quiz-rate-resultat');
  await shoot('quiz-rate-resultat-page', { full: true });
  await checkOverflow(page, `${where} résultat du quiz`);
  const cut = await page.evaluate(() => [...document.querySelectorAll('.qa-actionbar .qa-btn')]
    .filter((b) => b.scrollWidth > b.clientWidth + 1 || b.getBoundingClientRect().right > document.documentElement.clientWidth + 1)
    .map((b) => b.textContent?.trim()));
  if (cut.length) fail(`${where} : bouton coupé à la fin du quiz : ${cut.join(', ')}`);
  else ok('fin du quiz à 390 px : aucun bouton coupé ni débordant');
  const finished = await page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const all = await new Promise((resolve) => { const r = db.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
    db.close();
    return all.filter((e) => e.kind === 'quiz_submitted').pop()?.payload ?? null;
  });
  const results = finished?.questions ?? [];
  if (!results.length) fail(`${where} : aucun événement de quiz enregistré`);
  const own = results.filter((r) => r.kp && !r.repli).length;
  const kps = new Set(results.map((r) => r.kp).filter(Boolean));
  ok(`quiz : ${results.length} questions, ${own} rattachées à leur propre notion, ${kps.size} notion(s) différentes`);
  if (results.length && kps.size < 2) fail(`${where} : les erreurs du quiz ne visent qu'une notion`);

  // Moi: « Ce que tu retiens ».
  await page.goto(BASE + '#/moi');
  const retention = page.locator('section[aria-labelledby="qa-retention"]');
  await retention.waitFor({ timeout: 10_000 }).catch(() => fail(`${where} : pas de bloc « Ce que tu retiens »`));
  await retention.scrollIntoViewIfNeeded();
  await settle(page);
  await shoot('moi-retiens');
  ok(`Moi : « ${(await retention.textContent())?.replace(/\s+/g, ' ').trim().slice(0, 160)}… »`);
  await auditText(page, `${where} moi`);

  // A figure, full screen.
  const withFigure = chapter.sections.flatMap((s) => s.cards).find((c) => c.figure);
  await page.evaluate(async ([chapterId, cardId]) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const tx = db.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: `pos:${chapterId}`, value: { key: cardId, section: 0, index: 2, sections: 6, cards: 18, section_title: '', ts: '' } });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    db.close();
  }, [chapter.id, withFigure.id]);
  await page.goto(BASE + `#/lecon/${chapter.id}`);
  await page.waitForSelector(`article[data-card="${withFigure.id}"] .qa-figure-open`);
  await settle(page);
  await shoot('figure');
  await page.locator(`article[data-card="${withFigure.id}"] .qa-figure-open`).click();
  const opened = await page.waitForSelector('dialog.qa-figure-dialog[open]', { timeout: 5000 }).then(() => true).catch(() => false);
  await page.waitForTimeout(300);
  await shoot('figure-agrandie');
  if (!opened) fail(`${where} : la figure ne s'agrandit pas`);
  else {
    const size = await page.evaluate(() => {
      const img = document.querySelector('dialog.qa-figure-dialog[open] img');
      return img ? Math.round(img.getBoundingClientRect().width) : 0;
    });
    await page.keyboard.press('Escape');
    const closed = await page.waitForSelector('dialog.qa-figure-dialog[open]', { state: 'detached', timeout: 3000 }).then(() => true).catch(() => false);
    if (!closed) fail(`${where} : Échap ne ferme pas la figure agrandie`);
    else ok(`figure agrandie : ${size} px de large, fermée par Échap`);
  }
  await context.close();
}

// ---- 3. desktop, dark: an empty closing block, a failed quiz -----------------------------------------------

async function desktop(browser) {
  const where = 'ordinateur sombre';
  console.log(`\n${where}`);
  const context = await browser.newContext({ ...VIEWPORTS.desktop, colorScheme: 'dark', locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block' });
  const page = await context.newPage();
  await page.clock.install({ time: WEDNESDAY });
  watch(page, where, () => false);
  const shoot = shooter(page, 'ordi-sombre');
  await chooseGoal(page, 30);
  await shoot('aujourdhui', { full: true });
  await page.goto(BASE + '#/cloture');
  await page.waitForSelector('.qa-page h1');
  await settle(page);
  await shoot('cloture-vide');
  const empty = await page.locator('.qa-page').textContent();
  if (!empty?.includes('Aucune notion travaillée aujourd\'hui')) fail(`${where} : clôture vide « ${empty?.slice(0, 100)} »`);
  else ok('clôture sans travail du jour : message clair');
  await auditText(page, `${where} clôture vide`);
  await page.goto(BASE + '#/quiz/PHYS-101.C1');
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn', { hasText: /^5$/ }).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  const quiz = chapterFile('PHYS-101.C1', '.quiz');
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await page.waitForSelector('article[data-kind="quiz"]');
    await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je ne sais pas' }).click();
    await page.waitForTimeout(100);
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
  await settle(page);
  await shoot('quiz-phys-rate', { full: true });
  await checkOverflow(page, `${where} résultat du quiz`);
  await auditText(page, `${where} résultat du quiz`);
  const listed = await page.locator('article[data-kind="resultat-quiz"] li').count();
  ok(`quiz PHYS-101.C1 manqué : ${listed} ligne(s) de résultat`);
  await context.close();
}

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  try {
    await firstWeek(browser);
    await phone(browser);
    await desktop(browser);
  } finally {
    await browser.close();
  }
  console.log(`\n${failures.length ? `${failures.length} échec(s)` : 'aucun échec'} ; captures dans ${OUT}`);
  if (failures.length) process.exitCode = 1;
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
