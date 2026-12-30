#!/usr/bin/env node
// « Je connais déjà » and the learning path in a real browser (Playwright, Chromium), docs/quant_academy/V2.md §5 and §6:
//   chapitre   the main card: set aside then taken back; checked and passed; checked and missed (nothing due, the lesson
//              named, the date of the next try); set aside from the lesson
//   section    « Je connais cette section »: passed, left at once and found again further on, then missed; never on the
//              mission nor on the closing section; nothing moves when the practice file comes
//   module     the test of a module: a chapter passed, a chapter missed, a reload in the middle, a stop, the rest, the
//              summary; the notions missed stay named; a second test waits for the next day; a whole module set aside
//              from the list, then from the main card, then taken back
//   onglets    the same module test, then the same quiz, in two tabs: what is said, where the focus goes, no answer lost;
//              a quiz missed during the test, then the next day
//   parcours   the path « Quant », its place on the home screen and in the sky, « Tout le programme »; everything set
//              aside: what is left to do
//   journal    a log written before all this, replayed; a log with the new events moved to another device
//   horsligne  a chapter proved without its lesson: its reviews of the next day work without a network
// Phone (390 × 844, light), small phone (360 × 740, light) and desktop (1 280 × 800, dark).
//
//   cd app && npm run build && (npx vite preview --port 4700 --strictPort &)
//   node e2e/connais.mjs [--url http://localhost:4700/] [--out <dossier>] [--only chapitre,module] [--device phone,small,desktop]
//                        [--axe <chemin de axe.min.js>]   (audit WCAG 2.1 A et AA des écrans vérifiés)
//                        [--content <dossier>]   (le contenu servi, quand ce n'est pas app/dist/content)
//
// Exit code 1 when a check fails.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, fillParts, settle, currentCard, clickPrimary, playCard, waitForChange } from './parcours.mjs';
import { choosePath } from './gestes.mjs';

const require = createRequire(import.meta.url);
let playwright;
try {
  playwright = require('playwright');
} catch {
  playwright = require('/opt/node-tools/node_modules/playwright');
}
const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const BASE = arg('url', 'http://localhost:4700/');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'connais')));
const ONLY = arg('only', '').split(',').filter(Boolean);
const DEVICES = arg('device', 'phone,desktop').split(',');
const CONTENT = path.resolve(arg('content', path.join(APP, 'dist', 'content')));
const AXE = arg('axe', '');
const NOW = new Date('2026-12-28T09:00:00+01:00');      // a Monday
const DEVICE = {
  phone: { ...VIEWPORTS.phone, colorScheme: 'light' },
  small: { ...VIEWPORTS.phone, viewport: { width: 360, height: 740 }, colorScheme: 'light' },
  desktop: { ...VIEWPORTS.desktop, colorScheme: 'dark' },
};

function ok(message) { console.log('  ok     ' + message); }
function check(condition, message, good) { if (!condition) fail(message); else if (good) ok(good); }
const manifest = readJson(path.join(CONTENT, 'manifest.json'));
const files = new Map();
function chapterFile(id, kind = '') {
  const key = id + kind;
  if (!files.has(key)) files.set(key, readJson(path.join(CONTENT, 'chapters', `${key}.json`)));
  return files.get(key);
}
const chapterOf = (id) => manifest.modules.flatMap((m) => m.chapitres).find((c) => c.id === id);
const moduleOf = (id) => manifest.modules.find((m) => m.id === id);
const PATH = manifest.parcours[0];
// A title of the content holds French non-breaking spaces: compared with ordinary ones, as what is read on the screen.
const flat = (words) => words.replace(/[\s\u00a0\u202f]+/g, ' ').trim();
const text = async (locator) => flat((await locator.textContent()) ?? '');

/** Events and rows of the two tables. */
async function events(page) {
  return page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const all = await new Promise((resolve) => { const r = db.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
    db.close();
    return all.sort((a, b) => (a.ts < b.ts ? -1 : 1));
  });
}

async function putKv(page, key, value) {
  await page.evaluate(async ([k, v]) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const tx = db.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: k, value: v });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    db.close();
  }, [key, value]);
}

let serial = 0;
function event(kind, ref, day, payload) {
  serial += 1;
  return {
    event_id: `10000000-0000-4000-8000-${String(serial).padStart(12, '0')}`, user_id: 'default',
    ts: `2026-12-${String(day).padStart(2, '0')}T08:${String(serial % 60).padStart(2, '0')}:00.${String(serial).padStart(6, '0')}Z`,
    kind, module_id: ref ? ref.split('.')[0] : null, ref_id: ref, schema_v: 3, payload,
  };
}
const goal = (h, day = 16) => event('settings_changed', null, day, { objectif_h: h });
/** Every card of a chapter answered, as the app writes it (`edition` left out: a log older than editions). */
function lessonLog(id, day, edition = chapterOf(id).edition) {
  const chapter = chapterFile(id);
  return chapter.sections.flatMap((s) => s.cards).map((card) => event('card_answered', card.id, day, {
    card_id: card.id, ...(edition === null ? {} : { edition }), question_id: null, raw: null, statut: 'lu', essai: 1, confiance: null, error_tag: null, duree_ms: 1, final: true, kp: card.kp,
  }));
}
function quizLog(id, day, reussi, questions = []) {
  return event('quiz_submitted', id, day, { chapitre: id, tentative: 1, questions, awarded: reussi ? 8 : 0, points: 8, pct: reussi ? 1 : 0, seuil: 0.8, reussi, prediction: 5, duree_ms: 1 });
}

/** A new device, with a log brought in by « Importer un fichier » (the real way in). */
async function device(browser, name, log, serviceWorkers = 'block', before = null) {
  const context = await browser.newContext({ ...DEVICE[name], locale: 'fr-FR', timezoneId: 'Europe/Paris', acceptDownloads: true, serviceWorkers });
  if (before) await before(context);
  const page = await context.newPage();
  await page.clock.install({ time: NOW });
  page.on('console', (m) => { if (m.type() === 'error' && !/ERR_INTERNET_DISCONNECTED/.test(m.text())) fail(`${name} : console « ${m.text()} »`); });      // the network cut by « horsligne »
  page.on('pageerror', (e) => fail(`${name} : erreur JavaScript « ${e.message} »`));
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('[data-action="exporter"]', { state: 'attached' });
  await page.locator('.qa-groupe').evaluateAll((all) => all.forEach((one) => { one.open = true; }));
  if (log.length) {
    const file = path.join(OUT, `journal-${name}-${serial}.json`);
    fs.writeFileSync(file, JSON.stringify({ format: 'quant-academy-v2-progression', exporte_le: NOW.toISOString(), events: log }));
    await page.locator('input[type="file"]').setInputFiles(file);
    await page.waitForSelector('.qa-report');
    const report = await text(page.locator('.qa-report'));
    if (report.includes('illisible') || !report.includes(`${log.length} ajouté`)) fail(`${name} : import « ${report} »`);
  }
  return { context, page };
}

let shotDir = '';
let shot = 0;
async function shoot(page, what, full = false) {
  await settle(page);
  shot += 1;
  await page.screenshot({ path: path.join(OUT, `${shotDir}-${String(shot).padStart(2, '0')}-${what}.png`), fullPage: full });
}
let audited = 0;
async function audit(page, where) {
  await auditText(page, where);
  await checkOverflow(page, where);
  const small = await page.evaluate(() => [...document.querySelectorAll('.qa-main button:not(.qa-back), .qa-main a.qa-btn, .qa-main a.qa-row, .qa-main summary')]
    .map((el) => ({ el, r: el.getBoundingClientRect() })).filter(({ el, r }) => r.height > 0 && r.height < 43.5 && !el.closest('.qa-skymap-box, .qa-correction, .qa-sky-words, .qa-starsheet, .qa-seg-control:not(.qa-seg-two)'))
    .map(({ el, r }) => `« ${(el.textContent ?? '').trim().slice(0, 30)} » ${Math.round(r.height)} px`));
  for (const s of small) fail(`${where} : cible trop petite, ${s}`);
  const primaries = await page.locator('.qa-main .qa-btn-primary:visible').count();
  if (primaries > 1) fail(`${where} : ${primaries} boutons principaux`);
  if (!AXE) return;
  await page.waitForFunction(() => document.getAnimations().every((a) => a.playState !== 'running' || a.effect?.getTiming().iterations === Infinity), null, { timeout: 2000 }).catch(() => undefined);
  if (!(await page.evaluate(() => typeof window.axe !== 'undefined'))) await page.addScriptTag({ path: path.resolve(AXE) });
  const violations = await page.evaluate(async () => (await window.axe.run(document, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'],
  })).violations.filter((v) => v.impact === 'serious' || v.impact === 'critical').map((v) => `${v.id} : ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  audited += 1;
  for (const v of violations) fail(`${where} : accessibilité, ${v}`);
}

async function home(page) {
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero');
  await settle(page);
}
/** « Mon parcours »: the path, its chapters and the blocks of the day, every step open. */
async function chemin(page) {
  await page.evaluate(() => { location.hash = '#/cours/parcours'; });
  await page.waitForSelector('[data-parcours] [data-module]');
  await page.evaluate(() => { for (const one of document.querySelectorAll('details.qa-etape')) one.open = true; });
}
const heroTitle = (page) => text(page.locator('.qa-hero-title'));
async function expectHero(page, id, where) {
  await page.waitForFunction((t) => document.querySelector('.qa-hero-title')?.textContent === t, chapterOf(id).titre, { timeout: 4000 }).catch(() => undefined);
  const title = await heroTitle(page);
  check(title === flat(chapterOf(id).titre), `${where} : « Continuer » propose « ${title} » au lieu de « ${chapterOf(id).titre} »`, `${where} : « ${title} »`);
}
const row = (page, id) => page.locator(`.qa-row[data-chapter="${id}"]`);
const focused = (page) => page.evaluate(() => document.activeElement?.getAttribute('data-action') ?? document.activeElement?.tagName ?? '');
/** Entirely on screen, above the tab bar of a phone. */
const inView = (locator) => locator.evaluate((node) => {
  const box = node.getBoundingClientRect();
  const bar = document.querySelector('.qa-tabbar')?.getBoundingClientRect();
  return box.top >= 0 && box.bottom <= (bar && bar.height > 0 && bar.top > 0 ? bar.top : window.innerHeight) + 1;
});
const due = async (page) => Number(await page.getAttribute('.qa-geste[data-due]', 'data-due'));

/** Answers the questions of a paper on screen until it is over. `plan(k)`: 'right', 'wrong' or 'skip'. */
async function answerPaper(page, pool, total, plan, from = 0) {
  const items = [];
  for (let k = from; k < total; k += 1) {
    await page.waitForSelector('article[data-kind="quiz"]');
    await page.waitForFunction((seen) => document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') !== seen, items.at(-1) ?? '', { timeout: 4000 });
    const item = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
    items.push(item);
    const mode = plan(k);
    if (mode === 'skip') await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je ne sais pas' }).click();
    else {
      await fillParts(page, pool[item], mode, 'default');
      if (await page.locator('.qa-sheet').count()) fail('un verdict s\'affiche avant la fin');
      await page.locator('[data-primary="true"]').last().click();
    }
    await page.waitForTimeout(100);
    if (mode === 'wrong') break;
  }
  return items;
}

async function passQuiz(page, id, mode) {
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn').nth(6).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  const quiz = chapterFile(id, '.quiz');
  await answerPaper(page, quiz.questions, quiz.n_questions, () => mode);
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
}

// ---- chapitre ----------------------------------------------------------------------------------------------

async function chapitre(browser, name) {
  const { context, page } = await device(browser, name, [goal(25)]);
  const [A, B, C] = ['MATH-101.C1', 'MATH-101.C2', 'MATH-101.C3'];
  await home(page);
  await expectHero(page, A, 'premier chapitre');
  // The new action comes after the main one: nothing is added above it.
  const order = await page.evaluate(() => {
    const y = (s) => document.querySelector(s)?.getBoundingClientRect().top ?? -1;
    return { main: y('.qa-hero [data-action="continuer"]'), known: y('.qa-hero [data-action="connais-chapitre"]'), path: y('[data-action="parcours"]') };
  });
  check(order.main > 0 && order.known > order.main && (page.viewportSize().width >= 1024 || order.path > order.known), `ordre de l'accueil ${JSON.stringify(order)}`, `bouton principal à ${Math.round(order.main)} px, avant « Je connais déjà »`);
  await shoot(page, 'accueil', true);
  await audit(page, 'accueil');
  const toggle = page.locator('.qa-hero [data-action="connais-chapitre"]');
  await toggle.focus();
  await page.keyboard.press('Enter');
  check(await toggle.getAttribute('aria-expanded') === 'true', 'le choix ne s\'ouvre pas au clavier');
  const seen = await page.evaluate(() => {
    const bar = document.querySelector('.qa-tabbar')?.getBoundingClientRect();
    return document.querySelector('.qa-hero .qa-known-list').getBoundingClientRect().bottom <= (bar && bar.height > 0 && bar.top > 100 ? bar.top : innerHeight) + 1;
  });
  check(seen, 'le choix s\'ouvre hors de l\'écran', 'choix ouvert au clavier, entièrement visible');
  await shoot(page, 'je-connais-deja');
  await audit(page, 'choix ouvert');

  // Set aside, then taken back in one gesture.
  await page.locator('.qa-hero [data-action="passer-chapitre"]').click();
  await expectHero(page, B, 'après « Passer sans test »');
  check(await focused(page) === 'connais-chapitre', `foyer sur ${await focused(page)} après « Passer sans test »`, 'foyer rendu à la même action du chapitre suivant');
  check(await inView(page.locator('.qa-hero-title')) && await inView(page.locator('[data-action="annuler-passer"]')), 'le chapitre suivant ou « Reprendre » est hors de l\'écran après « Passer sans test »');
  check((await text(page.locator('[role="status"]').first())).includes('connu, non vérifié'), 'le chapitre mis de côté n\'est pas annoncé');
  check(await due(page) === 0, 'un chapitre mis de côté a des révisions dues');
  await shoot(page, 'passe-sans-test', true);
  await audit(page, 'chapitre mis de côté');
  await chemin(page);
  check((await text(row(page, A))).includes('Connu, non vérifié'), 'la liste n\'indique pas « Connu, non vérifié »', 'liste : « Connu, non vérifié »');
  await page.goto(BASE + '#/carte');
  await page.waitForSelector('.qa-star');
  check(await page.getAttribute('.qa-star[data-id="MATH-101"]', 'data-level') === 'eteinte', 'un chapitre mis de côté allume son étoile', 'aucune étoile allumée');
  await chemin(page);
  await page.locator('.qa-row-line [data-action="reprendre-chapitre"]').click();
  await page.waitForFunction((id) => document.activeElement?.getAttribute('data-chapter') === id, A, { timeout: 2000 }).catch(() => undefined);
  check(await page.evaluate(() => document.activeElement?.getAttribute('data-chapter')) === A, `foyer sur ${await focused(page)} après « Reprendre »`);
  await home(page);
  await expectHero(page, A, 'après « Reprendre »');

  // Checked and passed: understood, the lesson is not offered any more, and stays open.
  await toggle.click();
  await page.locator('[data-action="verifier-chapitre"]').click();
  await passQuiz(page, A, 'right');
  check(await page.getAttribute('article[data-kind="resultat-quiz"]', 'data-passed') === 'true', 'quiz juste non réussi');
  await shoot(page, 'verifie-reussi');
  await clickPrimary(page, ['Retour à Aujourd\'hui']);
  await expectHero(page, B, 'chapitre vérifié et réussi');
  await chemin(page);
  check((await text(row(page, A))).includes('Compris · quiz réussi'), 'le chapitre réussi n\'est pas « Compris »');
  await row(page, A).click();
  await page.waitForSelector('.qa-stage article.qa-card');
  ok('la leçon d\'un chapitre compris reste ouvrable');

  // Checked and missed: nothing due for notions no lesson showed, the lesson named.
  await home(page);
  await toggle.click();
  await page.locator('[data-action="verifier-chapitre"]').click();
  await passQuiz(page, B, 'skip');
  const missed = page.locator('[data-missed]');
  const named = (await missed.locator('li').allTextContents()).map(flat);
  const titles = new Set(chapterOf(B).notions.map((n) => flat(n.titre)));
  check(named.length > 0 && named.every((t) => titles.has(t)), `notions manquées ${JSON.stringify(named)}`, `quiz manqué : ${named.length} notions nommées, à voir dans la leçon`);
  await shoot(page, 'verifie-manque', true);
  await audit(page, 'quiz manqué sans leçon');
  const log = await events(page);
  check(log.filter((e) => e.kind === 'quiz_submitted').length === 2, 'les deux quiz ne sont pas dans le journal');
  await clickPrimary(page, ['Faire la leçon']);
  await page.waitForSelector('.qa-stage article.qa-card');
  check(page.url().includes(B), `« Faire la leçon » mène à ${page.url()}`);
  await home(page);
  await expectHero(page, B, 'chapitre vérifié et manqué');
  check(await due(page) === 0, `${await due(page)} révisions dues pour des notions jamais vues`, 'aucune révision due pour des notions jamais vues en leçon');
  await chemin(page);
  check((await text(row(page, B).locator('[data-missed]'))).startsWith('À travailler : '), 'les notions manquées ne sont pas nommées sur la ligne du chapitre', `liste : « ${await text(row(page, B).locator('[data-missed]'))} »`);

  await home(page);

  // Its quiz waits: the choice gives the date, and the quiz opened from its link leads to the lesson.
  await toggle.click();
  check(!await page.locator('.qa-hero [data-action="verifier-chapitre"]').count(), '« Le vérifier » mène encore à un quiz fermé');
  check((await text(page.locator('.qa-hero [data-action="verifier-attend"]'))).includes('prochain essai demain à'), 'la date du prochain essai n\'est pas donnée', `« ${await text(page.locator('.qa-hero [data-action="verifier-attend"] .qa-row-meta'))} »`);
  await shoot(page, 'quiz-attend');
  await audit(page, 'choix, quiz en attente');
  await page.goto(BASE + `#/quiz/${B}`);
  await page.waitForSelector('.qa-page [data-action="lecon"]');
  check((await text(page.locator('.qa-card'))).includes('le temps de faire la leçon') && await page.locator('.qa-card [data-missed] li').count() === named.length, 'le quiz fermé ne mène pas à la leçon', 'quiz fermé : notions nommées, « Faire la leçon »');
  await shoot(page, 'quiz-ferme', true);
  await audit(page, 'quiz fermé sans leçon');
  await page.locator('.qa-page [data-action="lecon"]').click();
  await page.waitForSelector('.qa-stage article.qa-card');

  // From the lesson: the same two choices at its first card.
  await page.goto(BASE + `#/lecon/${B}`);
  await page.waitForSelector('.qa-knownbar [data-action="connais-chapitre"]');
  await page.locator('.qa-knownbar [data-action="connais-chapitre"]').click();
  await shoot(page, 'lecon-je-connais-deja');
  await audit(page, 'début de leçon');
  await page.locator('.qa-knownbar [data-action="passer-chapitre"]').click();
  await page.waitForSelector('article[data-kind="mis-de-cote"]');
  check((await text(page.locator('article[data-kind="mis-de-cote"]'))).includes(flat(chapterOf(C).titre)), 'le chapitre suivant n\'est pas annoncé');
  await shoot(page, 'lecon-mise-de-cote');
  await audit(page, 'leçon mise de côté');
  await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Reprendre ce chapitre' }).click();
  await page.waitForSelector('.qa-knownbar [data-action="connais-chapitre"]');
  await page.locator('.qa-knownbar [data-action="connais-chapitre"]').click();
  await page.locator('.qa-knownbar [data-action="passer-chapitre"]').click();
  await clickPrimary(page, ['Chapitre suivant']);
  await page.waitForFunction((id) => location.hash.includes(id), C);
  ok('mis de côté depuis la leçon, repris, puis chapitre suivant');
  const kinds = (await events(page)).map((e) => e.kind);
  check(kinds.filter((k) => k === 'chapter_set_aside').length === 3 && kinds.filter((k) => k === 'chapter_resumed').length === 2, `journal ${kinds.join(' ')}`);
  await context.close();
}

// ---- section -----------------------------------------------------------------------------------------------

async function section(browser, name) {
  const { context, page } = await device(browser, name, [goal(25)]);
  const id = 'MATH-101.C1';
  const chapter = chapterFile(id);
  const practice = chapterFile(id, '.practice');
  await page.goto(BASE + `#/lecon/${id}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  await settle(page);
  check(!await page.locator('[data-action="connais-section"]').count(), 'l\'action de section est proposée sur la mission', 'rien sur la carte de mission');
  const mission = await currentCard(page);
  await playCard(page, chapter, mission, {}, async () => undefined);
  await waitForChange(page, mission);
  const button = page.locator('[data-action="connais-section"]');
  const top = () => page.evaluate(() => Math.round(document.querySelector('.qa-stage article.qa-card').getBoundingClientRect().top + scrollY));
  const before = await top();
  await button.waitFor();
  check(await top() === before, `la carte descend de ${await top() - before} px quand l'action arrive`, 'rien ne bouge quand l\'action de section arrive');
  await shoot(page, 'section-debut');
  await audit(page, 'début de section');
  await button.click();
  await page.waitForSelector('article[data-kind="quiz"]');
  await shoot(page, 'section-question');
  if (await page.locator('.qa-stage', { hasText: 'indice' }).count()) fail('un indice est proposé dans le test de section');
  const items = await answerPaper(page, practice.questions, 3, () => 'right');
  await page.waitForSelector('article[data-kind="resultat-section"]');
  check(new Set(items.map((i) => i.split('/')[0])).size === 3, `questions répétées ${items}`);
  check(await page.getAttribute('article[data-kind="resultat-section"]', 'data-passed') === 'true', 'trois réponses justes : section non passée');
  await shoot(page, 'section-connue');
  await audit(page, 'section connue');
  let log = await events(page);
  const skipped = log.filter((e) => e.kind === 'card_skipped');
  check(skipped.length === chapter.sections[0].cards.length && skipped.every((e) => e.payload.raison === 'section_connue'), `${skipped.length} cartes passées sur ${chapter.sections[0].cards.length}`,
    `section connue : ${skipped.length} cartes passées`);
  // Left on this screen: the lesson is found again at the next section, not at the first card just passed.
  await home(page);
  check((await text(page.locator('.qa-hero'))).includes(`Section 2 sur ${chapter.sections.length}`), `section connue puis quittée : « ${await text(page.locator('.qa-hero .qa-hint').first())} »`, 'section connue puis quittée : l\'accueil est à la section 2');
  await page.locator('.qa-hero [data-action="continuer"]').click();
  const second = chapter.sections[1].cards[0].id;
  await page.waitForFunction((card) => document.querySelector('article.qa-card')?.getAttribute('data-card') === card, second);
  // Even from a place saved before it was passed.
  await putKv(page, `pos:${id}`, { key: chapter.sections[0].cards[0].id, section: 0, index: 0, sections: chapter.sections.length, cards: chapter.sections[0].cards.length, section_title: '', edition: chapter.edition, ts: NOW.toISOString() });
  await page.reload();
  await page.waitForFunction((card) => document.querySelector('article.qa-card')?.getAttribute('data-card') === card, second);
  ok('la section suivante commence, aussi depuis une place gardée avant');

  // Missed at the second question: the section starts, with the notion named.
  await button.waitFor();
  await button.click();
  await answerPaper(page, practice.questions, 3, (k) => (k === 1 ? 'wrong' : 'right'));
  await page.waitForSelector('article[data-kind="resultat-section"]');
  check(await page.getAttribute('article[data-kind="resultat-section"]', 'data-passed') === 'false', 'une réponse fausse passe la section');
  await shoot(page, 'section-a-faire', true);
  await audit(page, 'section à faire');
  log = await events(page);
  const tested = log.filter((e) => e.kind === 'section_tested').at(-1);
  const kp = tested.payload.questions.at(-1).kp;
  const title = flat(chapterOf(id).notions.find((n) => n.id === kp).titre);
  check(tested.payload.questions.length === 2 && !tested.payload.reussi, `test de section ${JSON.stringify(tested.payload)}`);
  await clickPrimary(page, ['Commencer la section']);
  await page.waitForSelector('[data-section-missed]');
  check((await text(page.locator('[data-section-missed]'))).includes(title), `notion manquée non signalée (${title})`, `section à faire : « ${title} » signalée`);
  await shoot(page, 'section-notion-signalee');
  await page.reload();
  await page.waitForSelector('[data-section-missed]');
  check(!await button.count(), 'la section manquée est reproposée au test');
  await home(page);
  check(await due(page) === 0, 'une notion jamais vue, manquée au test de section, est due');
  await context.close();

  // The closing section, and a section whose notions do not have three questions.
  const other = await device(browser, name, [goal(25)]);
  const last = chapter.sections.at(-1);
  const practiceRead = (pg) => pg.waitForResponse((r) => r.url().includes('.practice.json')).then((r) => r.finished()).then(() => pg.waitForTimeout(700));
  const place = (c, s) => ({ key: s.cards[0].id, section: c.sections.indexOf(s), index: 0, sections: c.sections.length, cards: s.cards.length, section_title: s.titre, edition: c.edition, ts: NOW.toISOString() });
  await putKv(other.page, `pos:${id}`, place(chapter, last));
  let read = practiceRead(other.page);
  await other.page.goto(BASE + `#/lecon/${id}`);
  await other.page.waitForSelector(`article[data-card="${last.cards[0].id}"]`);
  await read;
  check(!await other.page.locator('[data-action="connais-section"]').count(), 'l\'action est proposée sur la section de synthèse', 'rien sur la section de synthèse');
  // Every section of the app has three questions by now: this one loses its own on the way to the page.
  const poor = chapterFile(id);
  const first = poor.sections[0];
  const thin = await device(browser, name, [goal(25)], 'block', (context) => context.route(/content\/manifest\.json/, async (route) => {
    const manifest = JSON.parse(await (await route.fetch()).text(), (key, value) => (key === 'pool' && Array.isArray(value)
      && value.some((item) => String(item).startsWith(`${id}.`)) ? value.slice(0, 1) : value));
    await route.fulfill({ json: manifest });
  }));
  await putKv(thin.page, `pos:${id}`, place(poor, first));
  read = practiceRead(thin.page);
  await thin.page.goto(BASE + `#/lecon/${id}`);
  await thin.page.waitForSelector(`article[data-card="${first.cards[0].id}"]`);
  await read;
  check(!await thin.page.locator('[data-action="connais-section"]').count(), 'l\'action est proposée sans assez de questions', 'rien quand la section n\'a pas trois questions');
  await thin.context.close();
  await other.context.close();
}

// ---- module ------------------------------------------------------------------------------------------------

async function moduleTest(browser, name) {
  const { context, page } = await device(browser, name, [goal(25)]);
  const M = moduleOf('MATH-101');
  const ids = M.chapitres.map((c) => c.id);
  const block = page.locator('[data-module="MATH-101"]');
  await home(page);
  await chemin(page);
  await block.locator('[data-action="connais-module"]').click();
  await shoot(page, 'module-choix');
  await audit(page, 'choix du module');
  await block.locator('[data-action="verifier-module"]').click();
  await page.waitForSelector('[data-action="commencer-test"]');
  await shoot(page, 'module-intro', true);
  await audit(page, 'introduction du test');
  await page.locator('[data-action="commencer-test"]').click();
  await page.waitForSelector('article[data-kind="quiz"]');

  // Opened and closed without an answer: not begun, both choices are still there.
  await chemin(page);
  check(!await block.locator('[data-action="continuer-test"]').count(), 'un test ouvert sans réponse compte comme commencé');
  await block.locator('[data-action="connais-module"]').click();
  check(await block.locator('[data-action="verifier-module"]').count() + await block.locator('[data-action="passer-module"]').count() === 2, 'les deux choix ne sont plus offerts', 'test ouvert puis fermé : les deux choix restent');
  await block.locator('[data-action="verifier-module"]').click();
  await page.waitForSelector('article[data-kind="quiz"]');

  // First chapter: every answer right.
  const quiz1 = chapterFile(ids[0], '.quiz');
  const first = await answerPaper(page, quiz1.questions, 4, () => 'right');
  await page.waitForFunction((seen) => document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') !== seen, first.at(-1));
  first.push(await page.getAttribute('article[data-kind="quiz"]', 'data-item'));
  await fillParts(page, quiz1.questions[first[4]], 'right', 'default');
  // A double tap on the last button: the verdict stays on screen.
  const box = await page.locator('[data-primary="true"]').last().boundingBox();
  await page.mouse.dblclick(box.x + box.width / 2, box.y + box.height / 2, { delay: 40 });
  await page.waitForSelector('article[data-kind="verdict-chapitre"]');
  await page.waitForTimeout(600);
  check(await page.locator(`article[data-kind="verdict-chapitre"][data-chapter="${ids[0]}"]`).count() === 1, 'un double appui saute le verdict', 'double appui : le verdict reste à l\'écran');
  check(await page.getAttribute('article[data-kind="verdict-chapitre"]', 'data-passed') === 'true', 'cinq réponses justes : chapitre non compris', 'chapitre 1 compris');
  const kps = first.map((i) => quiz1.questions[i].kp ?? quiz1.questions[i].kp_repli);
  check(new Set(first.map((i) => i.split('/')[0])).size === 5 && new Set(kps).size === 5, `tirage ${first.join(' ')}`, 'cinq questions différentes, cinq notions');
  check(first.every((i) => quiz1.questions[i].niveau >= 2), 'une question de niveau 1 alors que le réservoir a mieux');
  await shoot(page, 'module-chapitre-compris', true);
  await audit(page, 'verdict réussi');
  await clickPrimary(page, ['Chapitre suivant du test']);

  // Second chapter: two answers, a reload, then the rest without an answer.
  const quiz2 = chapterFile(ids[1], '.quiz');
  await page.waitForSelector('article[data-kind="quiz"]');
  const begun = await answerPaper(page, quiz2.questions, 2, () => 'right');
  await page.waitForTimeout(250);
  const third = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
  await shoot(page, 'module-question');
  await audit(page, 'question du test');
  await page.reload();
  await page.waitForSelector('article[data-kind="quiz"]');
  check(await page.getAttribute('article[data-kind="quiz"]', 'data-item') === third && !begun.includes(third), 'le test ne reprend pas à la même question', 'repris à la même question après un rechargement');
  await page.locator('.qa-back').click();
  await page.waitForFunction((i) => document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') === i, begun[1]);
  check(!await page.locator('[data-primary="true"]').last().isDisabled(), 'la réponse donnée avant le rechargement est perdue', 'réponses gardées');
  await page.locator('[data-primary="true"]').last().click();
  await page.waitForFunction((i) => document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') === i, third);
  await answerPaper(page, quiz2.questions, 5, () => 'skip', 2);
  await page.waitForSelector('article[data-kind="verdict-chapitre"]');
  check(await page.getAttribute('article[data-kind="verdict-chapitre"]', 'data-passed') === 'false', 'deux justes sur cinq : chapitre compris');
  const named = (await page.locator('[data-missed] li').allTextContents()).map(flat);
  check(named.length === 3, `notions manquées ${JSON.stringify(named)}`, `chapitre 2 à faire : ${named.length} notions nommées`);
  check(await page.locator('article [data-action="lecon"]').getAttribute('href') === `#/lecon/${ids[1]}`, 'pas de lien vers la leçon');
  await shoot(page, 'module-chapitre-a-faire', true);
  await audit(page, 'verdict manqué');

  // Stop here: the home screen offers to go on, the quiz of the missed chapter is open.
  await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'M\'arrêter là' }).click();
  await expectHero(page, ids[1], 'test interrompu');
  check(await due(page) === 0, 'des révisions sont dues après un test sur des notions jamais vues');
  await chemin(page);
  const go = block.locator('[data-action="continuer-test"]');
  check((await text(go)).includes('chapitre 3 sur 5'), `reprise du test : « ${await text(go)} »`, 'accueil : « Continuer le test : chapitre 3 sur 5 »');
  check((await text(row(page, ids[0]))).includes('Compris · test réussi'), 'chapitre 1 non compris dans la liste');
  await go.scrollIntoViewIfNeeded();
  await shoot(page, 'module-interrompu');
  check((await text(row(page, ids[1]).locator('[data-missed]'))).startsWith('À travailler : '), 'les notions manquées ne sont pas nommées dans la liste', `liste : « ${await text(row(page, ids[1]).locator('[data-missed]'))} »`);
  await block.locator('[data-action="connais-module"]').click();
  check(await block.locator('[data-action="passer-module"]').count() === 1, 'un test commencé retire « Passer tout le module sans test »', 'test commencé : le module peut encore être passé sans test');
  await page.goto(BASE + `#/quiz/${ids[1]}`);
  await page.waitForSelector('.qa-page h1');
  await settle(page);
  check(await page.locator('.qa-predict').count() === 1, 'le quiz est verrouillé après un échec au test', 'le quiz du chapitre manqué reste ouvert');
  await page.goto(BASE + '#/test/MATH-101');
  await page.waitForSelector('[data-action="commencer-test"]');
  check((await text(page.locator('[data-action="commencer-test"]'))) === 'Continuer le test', 'le test ne propose pas de continuer');
  await page.locator('[data-action="commencer-test"]').click();
  for (const id of ids.slice(2)) {
    await answerPaper(page, chapterFile(id, '.quiz').questions, 5, () => 'right');
    await page.waitForSelector(`article[data-kind="verdict-chapitre"][data-chapter="${id}"]`);
    await clickPrimary(page, ['Chapitre suivant du test', 'Voir le bilan']);
  }
  await page.waitForSelector('[data-kind="bilan-test"]');
  check((await text(page.locator('[data-kind="bilan-test"]'))).includes('4 chapitres compris sur 5'), `bilan « ${await text(page.locator('[data-kind="bilan-test"]'))} »`, 'bilan : 4 chapitres compris sur 5');
  const line = page.locator(`[data-test-chapter="${ids[1]}"]`);
  const said = await text(line);
  check(named.every((t) => said.includes(t.replace(/[\s\u00a0\u202f]+/g, ' ').trim())), `bilan : « ${said} »`, 'bilan : notions manquées nommées');
  await shoot(page, 'module-bilan', true);
  await audit(page, 'bilan du test');
  const log = await events(page);
  const verdicts = log.filter((e) => e.kind === 'chapter_tested');
  check(verdicts.length === 5 && new Set(verdicts.map((e) => e.payload.test_id)).size === 1, `${verdicts.length} verdicts dans le journal`);
  check(verdicts.every((e) => e.payload.questions.length === 5 && e.payload.total === 5), 'un verdict sans ses cinq questions');
  await page.locator('[data-action="continuer"]').click();
  await expectHero(page, ids[1], 'après le test');

  // The chapter missed: its notions at the sections that treat them, and no second test before the next day.
  await page.goto(BASE + '#/test/MATH-101');
  await page.waitForSelector('[data-kind="test-attend"]');
  check((await text(page.locator('[data-kind="test-attend"]'))).includes('Nouveau test possible demain.') && !await page.locator('[data-action="commencer-test"]').count(), 'le chapitre manqué se reteste aussitôt', 'nouveau test possible demain');
  check((await text(line)).includes(named[0]), 'les notions manquées disparaissent après le bilan');
  await shoot(page, 'module-attend', true);
  await audit(page, 'nouveau test en attente');
  const lesson = chapterFile(ids[1]);
  const kp = chapterOf(ids[1]).notions.find((x) => flat(x.titre) === named[0]).id;
  const s = lesson.sections.find((x) => x.cards.some((c) => c.kp === kp));
  await putKv(page, `pos:${ids[1]}`, { key: s.cards[0].id, section: lesson.sections.indexOf(s), index: 0, sections: lesson.sections.length, cards: s.cards.length, section_title: s.titre, edition: lesson.edition, ts: NOW.toISOString() });
  await page.goto(BASE + `#/lecon/${ids[1]}`);
  await page.waitForSelector('[data-section-missed]');
  check((await text(page.locator('[data-section-missed]'))).includes(named[0]), 'la leçon ne signale pas la notion manquée au test', `leçon : « ${await text(page.locator('[data-section-missed]'))} »`);
  await shoot(page, 'module-lecon-signalee');
  await chemin(page);

  // A whole module set aside, then taken back.
  const other = page.locator('[data-module="INFO-101"]');
  await other.locator('[data-action="connais-module"]').click();
  await other.locator('[data-action="passer-module"]').press('Enter');
  await other.locator('[data-action="reprendre-module"]').waitFor();
  await page.waitForFunction(() => document.activeElement?.getAttribute('data-action') === 'reprendre-module', null, { timeout: 2000 }).catch(() => undefined);
  check(await focused(page) === 'reprendre-module', `foyer sur ${await focused(page)} après « Passer tout le module »`);
  check((await text(other.locator('[role="status"]'))).includes('de côté'), 'le module mis de côté n\'est pas annoncé', `foyer sur « Tout reprendre », annoncé : « ${await text(other.locator('[role="status"]'))} »`);
  const n = moduleOf('INFO-101').chapitres.length;
  check(await inView(other.locator('[data-action="reprendre-module"]')), '« Tout reprendre » est hors de l\'écran après « Passer tout le module »');
  check(await other.locator('.qa-row[data-state="passe"]').count() === n, 'tous les chapitres du module ne sont pas mis de côté', `module mis de côté : ${n} chapitres`);
  await other.scrollIntoViewIfNeeded();
  await shoot(page, 'module-passe');
  await audit(page, 'module mis de côté');
  await other.locator('[data-action="reprendre-module"]').click();
  await other.locator('[data-action="connais-module"]').waitFor();
  check(await other.locator('.qa-row[data-state="passe"]').count() === 0, 'le module n\'est pas repris entièrement', 'module repris d\'un geste');

  // The same from the main card, without going down to the list.
  const fresh = await device(browser, name, [goal(25)]);
  await home(fresh.page);
  await fresh.page.locator('.qa-hero [data-action="connais-chapitre"]').click();
  await fresh.page.locator('.qa-hero [data-action="connais-module-entier"]').click();
  await shoot(fresh.page, 'module-depuis-la-carte-principale');
  await audit(fresh.page, 'tout le module, carte principale');
  await fresh.page.locator('.qa-hero [data-action="passer-module"]').click();
  await expectHero(fresh.page, moduleOf('INFO-101').chapitres[0].id, 'module entier passé depuis la carte principale');
  check(await focused(fresh.page) === 'connais-chapitre', `foyer sur ${await focused(fresh.page)}`);
  check(await inView(fresh.page.locator('.qa-hero-title')) && await inView(fresh.page.locator('.qa-hero .qa-btn-primary')) && await inView(fresh.page.locator('[data-action="annuler-passer"]')),
    'le chapitre suivant ou « Reprendre » est hors de l\'écran', 'le chapitre suivant et « Reprendre » sont à l\'écran');
  await shoot(fresh.page, 'module-passe-carte-principale');
  await fresh.page.locator('[data-action="annuler-passer"]').click();
  await expectHero(fresh.page, ids[0], 'module entier repris');
  await chemin(fresh.page);
  check(await fresh.page.locator('.qa-row[data-state="passe"]').count() === 0, 'le module passé depuis la carte principale n\'est pas repris entièrement');
  await fresh.context.close();
  await context.close();
}

// ---- parcours ----------------------------------------------------------------------------------------------

async function parcours(browser, name) {
  const maths = moduleOf('MATH-101').chapitres.map((c) => c.id);
  const { context, page } = await device(browser, name, [goal(25), ...maths.map((id) => quizLog(id, 17, true))]);
  await home(page);
  const info = moduleOf('INFO-101').chapitres[0].id;
  await expectHero(page, info, 'Quant, après le premier module');
  await chemin(page);
  const head = page.locator('[data-path="quant"]');
  const total = PATH.modules.length;
  check((await text(head)).includes(`Module 2 sur ${total}`), `parcours « ${await text(head)} »`, `« Module 2 sur ${total} »`);
  const heures = PATH.modules.map(moduleOf).reduce((s, m) => s + m.heures, 0) - moduleOf('MATH-101').heures;
  check(Number(await head.getAttribute('data-hours')) === heures, `heures restantes ${await head.getAttribute('data-hours')} au lieu de ${heures}`, `${heures} h restantes : « ${await text(head.locator('.qa-hint'))} »`);
  const written = PATH.modules.map(moduleOf).filter((m) => m.chapitres.some((c) => c.n_cards > 0)).map((m) => m.id);
  const shown = await page.locator('.qa-etapes:not(.qa-fold-body) > [data-module]').evaluateAll((els) => els.map((e) => e.getAttribute('data-module')));
  check(JSON.stringify(shown) === JSON.stringify(written), `modules du parcours affichés ${shown}`, `modules rédigés dans l'ordre : ${shown.join(', ')}`);
  const coming = (await page.locator('[data-coming] li').allTextContents()).map(flat);
  const next = PATH.modules.map(moduleOf).filter((m) => !m.chapitres.some((c) => c.n_cards > 0)).slice(0, 3);
  check(coming.length === next.length && next.every((m, k) => coming[k].includes(flat(m.titre)) && coming[k].includes('Pas encore rédigé')), `à venir ${JSON.stringify(coming)}`, `à venir : ${next.map((m) => m.titre).join(' ; ')}`);
  // Every domain with a written module outside the path, folded, in the order of the domains.
  const outside = manifest.modules.filter((m) => !PATH.modules.includes(m.id) && m.chapitres.some((c) => c.n_cards > 0));
  const domains = manifest.domains.map((d) => d.id).filter((id) => outside.some((m) => m.domain === id));
  const folds = await page.locator('details.qa-fold').evaluateAll((els) => els.map((d) => ({ domain: d.dataset.domain, open: d.open, modules: d.querySelectorAll('[data-module]').length })));
  check(JSON.stringify(folds) === JSON.stringify(domains.map((domain) => ({ domain, open: false, modules: outside.filter((m) => m.domain === domain).length }))),
    `autres domaines ${JSON.stringify(folds)}, attendus ${domains}, repliés`, `autres domaines repliés : ${domains.join(', ')}`);
  const folded = page.locator(`details.qa-fold[data-domain="${moduleOf('PHYS-101').domain}"]`);
  await shoot(page, 'parcours-accueil', true);
  await audit(page, 'accueil du parcours');
  await folded.locator('> summary').click();
  await folded.scrollIntoViewIfNeeded();
  await shoot(page, 'parcours-autres-domaines');
  await audit(page, 'autres domaines');
  const phys = moduleOf('PHYS-101').chapitres[0].id;
  await page.evaluate(() => { for (const one of document.querySelectorAll('details.qa-etape')) one.open = true; });
  await row(page, phys).click();
  await page.waitForSelector('.qa-stage article.qa-card');
  await home(page);
  await expectHero(page, info, 'physique seulement regardée');
  // A physics chapter begun stays first, with the way back to the path.
  await page.goto(BASE + `#/lecon/${phys}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  const here = await currentCard(page);
  await playCard(page, chapterFile(phys), here, {}, async () => undefined);
  await waitForChange(page, here);
  await home(page);
  await expectHero(page, phys, 'physique commencée');
  check((await text(page.locator('[data-action="reprendre-parcours"]'))) === flat(chapterOf(info).titre), 'le retour au parcours n\'est pas proposé', 'retour au parcours proposé');
  await shoot(page, 'parcours-hors');

  // The end of a converted chapter offers the next one of the path.
  const fin = moduleOf('INFO-101').chapitres;
  await putKv(page, `pos:${fin[0].id}`, { key: `${fin[0].id}#fin`, section: 0, index: -1, sections: 1, cards: 1, section_title: '', edition: fin[0].edition, ts: NOW.toISOString() });
  await page.goto(BASE + `#/lecon/${fin[0].id}`);
  await page.waitForSelector('article[data-kind="fin-chapitre"]');
  check((await text(page.locator('article[data-kind="fin-chapitre"]'))).includes(flat(fin[1].titre)), 'la fin de leçon ne suit pas le parcours', `fin de leçon : « ${fin[1].titre} » ensuite`);

  // The sky.
  await page.goto(BASE + '#/carte');
  await page.waitForSelector('.qa-star');
  await settle(page);
  const stars = await page.evaluate(() => ({ in: document.querySelectorAll('.qa-star[data-path="in"]').length, out: document.querySelectorAll('.qa-star[data-path="out"]').length }));
  check(stars.in === total && stars.in + stars.out === manifest.modules.length, `étoiles ${JSON.stringify(stars)}`, `carte : ${stars.in} étoiles du parcours, ${stars.out} en retrait`);
  const legend = await text(page.locator('.qa-sky-legend'));
  check(legend.includes('Parcours Quant') && legend.includes('Hors parcours'), `légende « ${legend} »`);
  await shoot(page, 'parcours-carte');
  await auditText(page, 'carte du parcours');

  // « Tout le programme », then back.
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('#qa-path');
  await page.locator('#qa-path').evaluate((el) => el.scrollIntoView({ block: 'center' }));
  await shoot(page, 'parcours-moi');
  await audit(page, 'réglage du parcours');
  check(await page.getAttribute('button[data-path="quant"]', 'aria-pressed') === 'true', 'Quant n\'est pas le parcours par défaut', 'Quant par défaut');
  check(await page.getAttribute('[data-path-now]', 'data-path-now') === 'quant', 'le parcours suivi n\'est pas nommé sans ouvrir la liste');
  await choosePath(page, 'tout');
  check(await page.getAttribute('button[data-path="tout"]', 'aria-pressed') === 'true', '« Tout le programme » n\'est pas coché');
  await chemin(page);
  check(!await page.locator('header[data-path]').count() && await page.locator('.qa-domain-title').count() >= 4, 'la liste par domaine ne revient pas', '« Tout le programme » : liste par domaine');
  await shoot(page, 'tout-le-programme', true);
  await audit(page, 'tout le programme');
  await page.goto(BASE + '#/carte');
  await page.waitForSelector('.qa-star');
  check(!await page.locator('.qa-star[data-path]').count(), 'la carte distingue encore un parcours');
  await page.goto(BASE + '#/moi');
  await choosePath(page, 'quant');
  check(await page.getAttribute('button[data-path="quant"]', 'aria-pressed') === 'true', 'Quant n\'est pas coché');
  const paths = (await events(page)).filter((e) => e.kind === 'settings_changed' && 'parcours' in e.payload).map((e) => e.payload.parcours);
  check(paths.join() === 'tout,quant', `réglages ${paths.join()}`);
  await context.close();

  // « Tout le programme » with the first module understood: the next chapter written by hand, in the catalogue order.
  const chapters = manifest.modules.flatMap((m) => m.chapitres);
  const after = chapters.slice(chapters.findIndex((c) => c.id === maths.at(-1)) + 1).find((c) => c.hand_written && c.n_cards > 0).id;
  const all = await device(browser, name, [goal(25), event('settings_changed', null, 17, { parcours: 'tout' }), ...maths.map((id) => quizLog(id, 17, true))]);
  await home(all.page);
  await expectHero(all.page, after, 'Tout le programme, après le premier module');
  await all.context.close();
  // Everything written in the path is done: said, without a lesson outside the path.
  const every = PATH.modules.map(moduleOf).flatMap((m) => m.chapitres).filter((c) => c.n_cards > 0);
  const end = await device(browser, name, [goal(25), ...every.map((c) => event('chapter_set_aside', c.id, 18, { chapitre: c.id, portee: 'module' }))]);
  await home(end.page);
  check(await end.page.getAttribute('.qa-hero', 'data-done') === 'true', `parcours fini : « ${await heroTitle(end.page)} »`, `parcours fini : « ${await heroTitle(end.page)} »`);
  const main = end.page.locator('.qa-hero [data-action="continuer"]');
  check(await main.getAttribute('data-target') === 'verifier' && await main.getAttribute('href') === `#/test/${written[0]}`, `parcours fini : bouton « ${await main.count() ? await text(main) : 'absent'} »`, `bouton principal : « ${await text(main)} »`);
  await chemin(end.page);
  check(await end.page.locator('.qa-block[data-block="pratique"]').getAttribute('href') === `#/test/${written[0]}`, 'le bloc Pratique ne mène nulle part');
  await shoot(end.page, 'parcours-fini', true);
  await audit(end.page, 'parcours fini');
  await home(end.page);
  await end.page.locator('.qa-hero [data-action="ensuite"]').click();
  await end.page.waitForFunction(() => document.activeElement?.id === 'qa-others', null, { timeout: 4000 }).catch(() => undefined);
  check(await end.page.evaluate(() => document.activeElement?.id === 'qa-others' && document.activeElement.getBoundingClientRect().bottom < innerHeight - 90 && document.activeElement.getBoundingClientRect().top >= 0), 'les autres domaines ne sont pas montrés', '« Voir les autres domaines » y mène');
  await shoot(end.page, 'parcours-fini-autres-domaines');
  await end.page.goto(BASE + '#/carte');
  await end.page.waitForSelector('.qa-star');
  const ahead = PATH.modules.map(moduleOf).find((m) => !m.chapitres.some((c) => c.n_cards > 0));
  const star = await text(end.page.locator('.qa-sky-words-row', { hasText: 'tu es ici' }));
  check(star.includes(flat(ahead.titre)), `carte : « Tu es ici » sur « ${star} », l'accueil dit « ${ahead.titre} »`, `carte et accueil au même module : « ${ahead.titre} »`);
  await end.page.goto(BASE + '#/test/' + written[0]);
  await end.page.waitForSelector('[data-action="commencer-test"]');
  await end.context.close();
  // Everything proved by its quizzes, though no question belongs to a notion: the sky says so.
  const fin2 = await device(browser, name, [goal(25), ...moduleOf('FIN-101').chapitres.map((c) => quizLog(c.id, 18, true))]);
  await fin2.page.goto(BASE + '#/carte');
  await fin2.page.waitForSelector('.qa-star');
  const words = await fin2.page.evaluate(() => document.body.textContent);
  check(words.includes(`${moduleOf('FIN-101').chapitres.length} chapitres compris sur ${moduleOf('FIN-101').chapitres.length}`), 'la carte dit « Pas commencé » d\'un module compris', 'carte : module compris annoncé comme tel');
  await fin2.context.close();
}

// ---- journal -----------------------------------------------------------------------------------------------

async function journal(browser, name) {
  // Written before « Je connais déjà »: a lesson done and its quiz passed, a chapter begun, a quiz missed.
  const miss = chapterFile('MATH-101.C3', '.quiz');
  const wrong = miss.pool.slice(0, 3).map((i) => ({ id: i, statut: 'incorrect', awarded: 0, points: 1, raw: {}, kp: miss.questions[i].kp }));
  const begun = lessonLog('MATH-101.C2', 23).slice(0, 3);
  const taught = chapterFile('MATH-101.C1').sections[0].cards[0].kp;
  const old = [goal(20), ...lessonLog('MATH-101.C1', 17), quizLog('MATH-101.C1', 18, true, [{ id: 'MATH-101.C1.Q01/1', statut: 'incorrect', awarded: 0, points: 1, raw: {}, kp: taught }]), ...begun, quizLog('MATH-101.C3', 24, false, wrong)];
  const { context, page } = await device(browser, name, old);
  await home(page);
  await expectHero(page, 'MATH-101.C2', 'ancien journal');
  await chemin(page);
  check((await text(row(page, 'MATH-101.C1'))).includes('Compris · quiz réussi'), 'ancien journal : chapitre 1 non compris');
  check((await text(row(page, 'MATH-101.C2'))).includes('3 sur'), 'ancien journal : cartes perdues', 'ancien journal : chapitre compris, chapitre commencé');
  await home(page);
  check(await due(page) > 0, 'ancien journal : aucune révision', `ancien journal : ${await due(page)} révisions dues`);
  await shoot(page, 'ancien-journal');

  // The new events, exported and brought to another device: the same state there.
  await home(page);
  await page.locator('.qa-hero [data-action="connais-chapitre"]').click();
  await page.locator('.qa-hero [data-action="passer-chapitre"]').click();
  await expectHero(page, 'MATH-101.C3', 'chapitre commencé puis mis de côté');
  const before = { hero: await heroTitle(page), due: await due(page), rows: await chemin(page) ?? await page.locator('.qa-row[data-chapter]').allTextContents() };
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('[data-action="exporter"]', { state: 'attached' });
  await page.locator('.qa-groupe').evaluateAll((all) => all.forEach((one) => { one.open = true; }));
  const [download] = await Promise.all([page.waitForEvent('download'), page.locator('[data-action="exporter"]').click()]);
  const file = path.join(OUT, `export-${name}.json`);
  await download.saveAs(file);
  const exported = readJson(file).events;
  check(exported.length === old.length + 1 && old.every((e) => exported.some((x) => JSON.stringify(x) === JSON.stringify(e))), 'l\'export change les anciens événements', `export : ${old.length} anciens événements inchangés, 1 nouveau`);
  await context.close();
  const second = await device(browser, name, exported);
  await home(second.page);
  await expectHero(second.page, 'MATH-101.C3', 'autre appareil');
  const after = { hero: await heroTitle(second.page), due: await due(second.page), rows: await chemin(second.page) ?? await second.page.locator('.qa-row[data-chapter]').allTextContents() };
  check(JSON.stringify(after) === JSON.stringify(before), 'l\'autre appareil n\'a pas le même état', 'même état sur l\'autre appareil');
  await second.context.close();
}

// ---- hors ligne --------------------------------------------------------------------------------------------

async function horsligne(browser, name) {
  // The first chapter understood by its quiz, no card done: its notions come back the next day.
  const id = 'MATH-101.C1';
  const pool = chapterFile(id, '.quiz');
  const right = pool.pool.filter((i) => pool.questions[i].kp).slice(0, 6).map((i) => ({ id: i, statut: 'correct', awarded: 1, points: 1, raw: {}, kp: pool.questions[i].kp }));
  const { context, page } = await device(browser, name, [goal(25), quizLog(id, 27, true, right)], 'allow');
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  await page.waitForFunction(() => navigator.serviceWorker.controller !== null);
  await home(page);
  check(await due(page) > 0, 'aucune révision le lendemain d\'un chapitre prouvé');
  await page.clock.runFor(6000);          // the files are fetched a few seconds after the home screen
  const kept = () => page.evaluate(async (file) => (await (await caches.open('qa-cours')).keys()).some((r) => r.url.includes(file)), `${id}.practice.json`);
  for (let k = 0; k < 80 && !(await kept()); k += 1) await page.waitForTimeout(250);        // waitForFunction does not wait for a promise here
  check(await kept(), 'la pratique d\'un chapitre prouvé n\'est pas gardée sur l\'appareil');
  await context.setOffline(true);
  await page.reload();
  await page.goto(BASE + '#/revision');
  await page.waitForSelector('article.qa-card', { timeout: 15000 });
  const card = await text(page.locator('.qa-main'));
  check(!/pas encore|ne répond pas/.test(card), 'les révisions d\'un chapitre prouvé ne marchent pas hors ligne', 'révisions d\'un chapitre prouvé sans leçon : disponibles hors ligne');
  await shoot(page, 'revision');
  await context.close();
}

// ---- deux onglets --------------------------------------------------------------------------------------------

/** The same paper in two tabs, without an account: what one tab does is never lost nor contradicted by the other. */
async function onglets(browser, name) {
  const { context, page: a } = await device(browser, name, [goal(25)]);
  const b = await context.newPage();
  await b.clock.install({ time: NOW });
  b.on('pageerror', (e) => fail(`${name} : erreur JavaScript « ${e.message} »`));
  const [C1, C2, C3] = ['MATH-101.C1', 'MATH-101.C2', 'MATH-101.C3'];
  const pool = (id) => chapterFile(id, '.quiz').questions;
  const note = (page, id) => page.locator(`[data-elsewhere="${id}"]`);
  const told = async (page, id, by, words, what) => {
    await note(page, id).waitFor({ timeout: 6000 }).catch(() => undefined);
    const said = await note(page, id).count() ? await text(note(page, id)) : '';
    check(said === words && (by === null || await note(page, id).getAttribute('data-by') === by), `${what} : « ${said} »`, `${what} : « ${said} »`);
  };
  const onNote = async (page, what) => {
    await page.waitForFunction(() => document.activeElement?.hasAttribute('data-elsewhere'), null, { timeout: 2000 }).catch(() => undefined);
    check(await page.evaluate(() => document.activeElement?.hasAttribute('data-elsewhere')), `${what} : foyer sur ${await focused(page)}`, `${what} : le foyer est sur l'avis`);
  };
  const answers = (page) => page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const read = open.result.transaction('kv').objectStore('kv').get('test:MATH-101');
    await new Promise((resolve) => { read.onsuccess = resolve; });
    open.result.close();
    return [read.result?.value?.paper?.chapter ?? null, Object.keys(read.result?.value?.paper?.answers ?? {}).length];
  });

  // The chapter finished in the other tab: said here, true for a tab as for a device.
  await a.goto(BASE + '#/test/MATH-101');
  await a.locator('[data-action="commencer-test"]').click();
  await answerPaper(a, pool(C1), 2, () => 'right');
  await a.waitForTimeout(300);
  await b.goto(BASE + '#/test/MATH-101');
  await answerPaper(b, pool(C1), 5, () => 'right', 2);
  await b.waitForSelector('article[data-kind="verdict-chapitre"]');
  const titre = (id) => `« ${flat(chapterOf(id).titre)} »`;
  await told(a, C1, 'test', `${titre(C1)} a déjà été testé ailleurs, dans un autre onglet ou sur un autre appareil. Il est compris : tu n'as pas à y répondre ici.`, 'testé dans un autre onglet');
  await onNote(a, 'test refermé');
  await shoot(a, 'test-ailleurs');
  await audit(a, 'test fait dans un autre onglet');

  // The other tab goes on; the first one takes the test again at the same question.
  await clickPrimary(b, ['Chapitre suivant du test']);
  await answerPaper(b, pool(C2), 3, () => 'right');
  await b.waitForTimeout(300);
  const asked = await b.getAttribute('article[data-kind="quiz"]', 'data-item');
  await a.locator('[data-action="commencer-test"]').click();
  await a.waitForSelector('article[data-kind="quiz"]');
  await a.waitForTimeout(300);
  check(JSON.stringify(await answers(a)) === JSON.stringify([C2, 3]) && await a.getAttribute('article[data-kind="quiz"]', 'data-item') === asked,
    `reprise dans le premier onglet : ${JSON.stringify(await answers(a))}`, 'reprise dans le premier onglet : même question, 3 réponses gardées');

  // Its quiz missed meanwhile, on this very device: the test does not go round the delay of the quiz.
  await b.goto(BASE + `#/quiz/${C2}`);
  await passQuiz(b, C2, 'skip');
  const wait24 = `Le quiz de ${titre(C2)} a été rendu depuis, et sa correction montre les réponses : ta copie du test est mise de côté.`;
  await told(a, C2, 'quiz', `${wait24} Nouveau test possible demain à 9 h 00.`, 'quiz manqué pendant le test');
  await onNote(a, 'copie mise de côté');
  await shoot(a, 'test-quiz-manque');
  await a.locator('[data-action="commencer-test"]').click();
  await a.waitForSelector('article[data-kind="quiz"]');
  await a.waitForTimeout(300);
  check((await answers(a))[0] === C3, `le test continue avec ${(await answers(a))[0]}`, 'le test continue sans ce chapitre');

  // The next day, a paper put away says that the chapter can be tested again.
  await answerPaper(a, pool(C3), 1, () => 'right');
  await a.waitForTimeout(300);
  await b.goto(BASE + '#/');
  await b.goto(BASE + `#/quiz/${C3}`);
  await passQuiz(b, C3, 'skip');
  await note(a, C3).waitFor({ timeout: 6000 }).catch(() => undefined);
  await a.clock.fastForward('25:00:00');
  const again = `${wait24.replace(titre(C2), titre(C3))} Tu peux le retester maintenant, depuis la première question.`;
  await a.waitForFunction(() => document.querySelector('[data-elsewhere]')?.textContent.includes('maintenant'), null, { timeout: 4000 }).catch(() => undefined);
  await told(a, C3, 'quiz', again, 'le lendemain');
  await a.locator('[data-action="commencer-test"]').click();
  await a.waitForSelector('article[data-kind="quiz"]');
  await a.waitForTimeout(300);
  check(JSON.stringify(await answers(a)) === JSON.stringify([C2, 0]), `le lendemain : ${JSON.stringify(await answers(a))}`, 'le lendemain : le premier chapitre manqué est redemandé, copie neuve');

  // The same quiz in both tabs.
  const id = 'FIN-101.C1';
  for (const page of [a, b]) {
    await page.goto(BASE + `#/quiz/${id}`);
    await page.locator('.qa-predict-btn').nth(6).click();
    await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
    await page.waitForSelector('article[data-kind="quiz"]');
  }
  await answerPaper(b, pool(id), chapterFile(id, '.quiz').n_questions, () => 'skip');
  await b.waitForSelector('article[data-kind="resultat-quiz"]');
  await told(a, id, null, 'Ce quiz a déjà été rendu ailleurs, dans un autre onglet ou sur un autre appareil. Ce résultat compte : la copie ouverte ici est mise de côté.', 'quiz rendu dans un autre onglet');
  await onNote(a, 'quiz refermé');
  await shoot(a, 'quiz-ailleurs');
  await audit(a, 'quiz rendu dans un autre onglet');
  check((await events(a)).filter((e) => e.kind === 'quiz_submitted' && e.ref_id === id).length === 1, 'le même quiz compte deux fois', 'un seul quiz au journal');
  await context.close();
}

// ---- run --------------------------------------------------------------------------------------------------

const SCENARIOS = { chapitre, section, module: moduleTest, onglets, parcours, journal, horsligne };
fs.mkdirSync(OUT, { recursive: true });
const browser = await playwright.chromium.launch();
for (const name of DEVICES) {
  for (const [key, run] of Object.entries(SCENARIOS)) {
    if (ONLY.length && !ONLY.includes(key)) continue;
    console.log(`\n${key}, ${name} (${DEVICE[name].viewport.width} × ${DEVICE[name].viewport.height}, ${DEVICE[name].colorScheme})`);
    shotDir = `${key}-${name}`;
    shot = 0;
    try {
      await run(browser, name);
    } catch (error) {
      fail(`${key}, ${name} : ${error.message.split('\n').slice(0, 3).join(' ')}`);
    }
  }
}
await browser.close();
if (AXE) console.log(`\naxe-core : ${audited} écrans analysés`);
console.log(failures.length ? `\n${failures.length} échec(s)` : '\nTout est vert.');
process.exit(failures.length ? 1 : 0);
