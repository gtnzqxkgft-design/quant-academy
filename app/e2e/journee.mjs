#!/usr/bin/env node
// A whole simulated day of lot B in a real browser (Playwright, Chromium), clock under control
// (page.clock): first opening and weekly goal, the first section of MATH-101.C1 with the previous-card
// button, a pause after 45 minutes of work, the reviews announced for the next day, the practice (hint,
// solution after two errors, twin question), a passed quiz and a failed one, the reviews due the next
// day (queue rules checked), export then import (merge on event_id), the theme forced dark with a
// figure. Phone 390 × 844 (touch) and desktop 1 280 × 800, light and dark. Screenshots of every step.
//
//   cd app && npm run build && (npx vite preview --port 4391 --strictPort &)
//   node e2e/journee.mjs [--url http://localhost:4391/] [--out <dossier des captures>]
//
// Exit code 1 when a check fails.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import {
  VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, clickPrimary, settle, fillParts, answerQuestion,
  playSection, currentCard, waitForChange, playCard,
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
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'journee')));
const CONTENT = path.join(APP, 'dist', 'content');
const DAY1 = new Date('2026-12-16T09:00:00+01:00');      // a Wednesday
const DAY2 = new Date('2026-12-17T08:30:00+01:00');

function ok(message) { console.log('  ok     ' + message); }

const chapterCache = new Map();
function chapterFile(id, kind = '') {
  const key = `${id}${kind}`;
  if (!chapterCache.has(key)) chapterCache.set(key, readJson(path.join(CONTENT, 'chapters', `${id}${kind}.json`)));
  return chapterCache.get(key);
}

function shooter(page, prefix, { advance = 0 } = {}) {
  let n = 0;
  return async (what, options = {}) => {
    n += 1;
    const file = path.join(OUT, `${prefix}-${String(n).padStart(2, '0')}-${what}.png`);
    await page.screenshot({ path: file, fullPage: !!options.full });
    // Time passes while the student reads and answers: the active minutes grow as in real use.
    if (advance > 0) await page.clock.fastForward(advance);
  };
}

function watch(page, where) {
  page.on('console', (m) => { if (m.type() === 'error') fail(`${where} : console « ${m.text()} »`); });
  page.on('pageerror', (e) => fail(`${where} : erreur JavaScript « ${e.message} »`));
  page.on('response', (r) => { if (r.status() >= 400 && !r.url().includes('/v1/')) fail(`${where} : ${r.status()} sur ${r.url()}`); });
}

async function events(page) {
  return page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const all = await new Promise((resolve) => { const r = db.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
    db.close();
    return all;
  });
}

async function ping(page, times, stepMs) {
  for (let k = 0; k < times; k += 1) {
    await page.clock.fastForward(stepMs);
    await page.evaluate(() => window.dispatchEvent(new Event('pointerdown')));
  }
}

async function newPage(browser, device, scheme, time) {
  const context = await browser.newContext({ ...VIEWPORTS[device], colorScheme: scheme, locale: 'fr-FR', timezoneId: 'Europe/Paris', acceptDownloads: true });
  const page = await context.newPage();
  await page.clock.install({ time });
  watch(page, `${device}-${scheme}`);
  return { context, page };
}

// ---- phone: the day ------------------------------------------------------------------------------------

async function phoneDay(browser) {
  const { context, page } = await newPage(browser, 'phone', 'light', DAY1);
  const shoot = shooter(page, 'tel');
  const where = 'téléphone';

  // 1. First opening: one question.
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');
  await shoot('premiere-ouverture');
  await auditText(page, `${where} première ouverture`);
  const block = page.locator('.qa-first-nuit');
  await block.locator('.qa-range').fill('80');
  await block.locator('[data-action="essayer"]').click();
  await block.locator('h2').waitFor();
  const told = await block.innerText();
  if (!told.includes('Tu as dit 80') || !told.includes('environ 9')) fail(`${where} : la première question ne donne pas sa réponse (${told.slice(0, 200)})`);
  await auditText(page, `${where} première question, réponse`);
  await shoot('premiere-reponse');
  await block.locator('[data-action="rythme"]').click();
  const asked = await page.locator('.qa-first #qa-first-q').textContent();
  if (!asked?.includes('Combien d\'heures veux-tu travailler par semaine')) fail(`${where} : question d'ouverture « ${asked} »`);
  const choices = await page.locator('.qa-goal .qa-goal-n').allTextContents();
  if (choices.join(',') !== '15 h,20 h,25 h,30 h') fail(`${where} : choix d'objectif ${choices.join(', ')}`);
  await page.locator('.qa-goal', { hasText: '20 h' }).click();
  await page.waitForSelector('.qa-hero');
  await settle(page);
  await shoot('aujourdhui', { full: true });
  await auditText(page, `${where} aujourd'hui`);
  await checkOverflow(page, `${where} aujourd'hui`);
  await page.goto(BASE + '#/cours/parcours');
  await page.waitForSelector('.qa-block');
  const ready = Number(await page.getAttribute('[data-ready-min]', 'data-ready-min'));
  const manifest = readJson(path.join(CONTENT, 'manifest.json'));
  // The lessons written in the path followed by default (« Quant »).
  const onPath = new Set(manifest.parcours[0].modules);
  const expected = manifest.modules.filter((m) => onPath.has(m.id)).flatMap((m) => m.chapitres).filter((c) => c.n_cards > 0).reduce((s, c) => s + c.duree_min, 0);
  if (ready !== expected) fail(`${where} : contenu prêt ${ready} min, attendu ${expected}`);
  else ok(`contenu prêt : ${ready} min (somme des durées des chapitres rédigés du parcours)`);
  // The language of the day comes first, then the five blocks of the courses.
  const blocks = await page.locator('.qa-block').evaluateAll((all) => all.map((one) => one.getAttribute('data-block')));
  if (blocks[0] !== 'langue' || blocks.length !== 6) fail(`${where} : blocs suggérés ${blocks.join(', ')}, attendu la langue puis 5 blocs`);
  const today = await page.locator('.qa-blocks, #qa-blocks').count();
  if (!today) fail(`${where} : blocs suggérés absents`);
  await shoot('mon-parcours', { full: true });
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero');

  // 2. Lesson: first section of MATH-101.C1, with the previous card once; time passes as he works.
  await page.locator('.qa-hero a.qa-btn-primary').click();
  await page.waitForSelector('.qa-stage article.qa-card');
  const chapter = chapterFile('MATH-101.C1');
  const lessonShoot = shooter(page, 'tel-lecon', { advance: 30_000 });
  // Two cards, then back once (button), then forward again.
  for (let k = 0; k < 2; k += 1) {
    const here = await currentCard(page);
    await playCard(page, chapter, here, {}, lessonShoot);
    await waitForChange(page, here);
  }
  const before = await currentCard(page);
  await page.locator('.qa-back').click();
  const back = await waitForChange(page, before);
  await settle(page);
  await lessonShoot('carte-precedente');
  const ids = chapter.sections[0].cards.map((c) => c.id);
  if (ids.indexOf(back.id) !== ids.indexOf(before.id) - 1) fail(`${where} : « Précédente » mène à ${back.id} depuis ${before.id}`);
  else ok('« Précédente » revient à la carte d\'avant');
  const plans = {};
  const sureCard = chapter.sections[0].cards.find((c) => c.confiance && c.ref && ['nombre', 'fraction'].includes(chapter.questions[c.ref]?.parts[0]?.type));
  if (sureCard) plans[sureCard.id] = 'sure-wrong-right';
  const end = await playSection(page, chapter, plans, lessonShoot);
  if (end.slot !== 'section_end') fail(`${where} : pas de fin de section`);
  await settle(page);
  await shoot('fin-de-section');
  const entering = await page.locator('.qa-stage', { hasText: 'entrent dans tes révisions' }).count();
  if (!entering) fail(`${where} : la fin de section n'annonce pas les notions qui entrent dans les révisions`);
  else ok('fin de section : notions annoncées pour la révision du lendemain');

  // 2b. The first section of a lesson in another domain, so that tomorrow's queue mixes domains.
  const plain = (id) => chapterFile(id).sections[0].cards.every((card) => !['estompe', 'python', 'travail'].includes(card.kind) && !(card.ref && chapterFile(id).questions[card.ref].parts.some((part) => (part.type === 'code' || part.forme === 'sortie'))));
  const other = manifest.modules.filter((m) => m.domain !== 'maths').flatMap((m) => m.chapitres).find((c) => c.n_cards > 0 && plain(c.id)).id;
  await page.goto(BASE + `#/lecon/${other}`);
  await page.waitForSelector(`.qa-stage article.qa-card[data-card^="${other}"]`);
  await settle(page);
  const otherEnd = await playSection(page, chapterFile(other), {}, shooter(page, 'tel-lecon-autre', { advance: 30_000 }));
  if (otherEnd.slot !== 'section_end') fail(`${where} : pas de fin de section (${other})`);
  await page.goto(BASE + '#/lecon/MATH-101.C1');
  await page.waitForSelector('.qa-stage article.qa-card');

  // 3. A pause after 45 minutes of work (pings every 90 s: counted; the offer refreshes every 30 s).
  await ping(page, 24, 90_000);
  await page.waitForSelector('.qa-pause-offer', { timeout: 5000 }).catch(() => fail(`${where} : pas de pause proposée après 45 min`));
  await page.locator('.qa-pause-offer').scrollIntoViewIfNeeded().catch(() => undefined);
  await shoot('pause-proposee');
  await page.locator('.qa-pause-offer button', { hasText: 'Pause de 5 min' }).click();
  await page.waitForSelector('.qa-break');
  await shoot('pause-minuteur');
  await page.clock.fastForward(5 * 60_000 + 1000);
  await page.waitForSelector('.qa-break .qa-section-label:has-text("Pause terminée")');
  await shoot('pause-terminee');
  await page.locator('.qa-break button', { hasText: 'Reprendre' }).click();
  await page.waitForSelector('.qa-break', { state: 'detached' });
  ok('pause : minuteur de 5 min, une phrase, « Reprendre »');

  // 4. Today after the lesson: active time, nothing to review before tomorrow.
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('aujourdhui-apres-lecon', { full: true });
  const hours = await page.locator('.qa-week-hours').textContent();
  if (!hours || hours.startsWith('0 min')) fail(`${where} : aucune minute active comptée (« ${hours} »)`);
  else ok(`minutes actives comptées : ${hours}`);
  const dueToday = await page.getAttribute('.qa-geste[data-due]', 'data-due');
  if (dueToday !== '0') fail(`${where} : ${dueToday} révisions dues le jour même de la leçon`);
  await page.locator('.qa-tabbar a', { hasText: 'Réviser' }).click();
  await page.waitForSelector('.qa-page h1');
  await settle(page);
  await shoot('reviser-vide');
  const empty = await page.locator('.qa-page').textContent();
  if (!empty?.includes('Prochaine révision') || !empty.includes('demain')) fail(`${where} : l'écran Réviser n'annonce pas la révision de demain`);

  // 5. Practice: a hint, two errors (solution), then the twin question with new values.
  await page.goto(BASE + '#/pratique/MATH-101.C1');
  await page.waitForSelector('.qa-list');
  await settle(page);
  await shoot('pratique-liste');
  await auditText(page, `${where} pratique`);
  const practice = chapterFile('MATH-101.C1', '.practice');
  await page.locator('.qa-btn-primary', { hasText: 'Commencer' }).click();
  await page.waitForSelector('article[data-kind="exercice"]');
  const firstItem = await page.getAttribute('article[data-kind="exercice"]', 'data-item');
  const q1 = practice.questions[firstItem];
  await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Un indice' }).click();
  await settle(page);
  await shoot('pratique-indice');
  if (!(await page.locator('.qa-hint-box').count())) fail(`${where} : l'indice n'apparaît pas`);
  await answerQuestion(page, q1, 'wrong-wrong', shoot, 'pratique');
  await settle(page);
  await shoot('pratique-solution');
  const twinLabel = (await page.locator('[data-primary="true"]').last().textContent())?.trim();
  if (twinLabel !== 'Même question, autres valeurs') fail(`${where} : après la solution, bouton « ${twinLabel} »`);
  await clickPrimary(page);
  await page.waitForSelector('article[data-kind="exercice"]');
  const twinItem = await page.getAttribute('article[data-kind="exercice"]', 'data-item');
  if (!twinItem || twinItem === firstItem || twinItem.split('/')[0] !== firstItem.split('/')[0]) fail(`${where} : question jumelle ${twinItem} après ${firstItem}`);
  else ok(`question jumelle : ${twinItem.split('/')[1]}e jeu de valeurs après le ${firstItem.split('/')[1]}er`);
  await settle(page);
  await shoot('pratique-jumelle');
  await answerQuestion(page, practice.questions[twinItem], 'right', shoot, 'pratique-jumelle');
  await shoot('pratique-jumelle-juste');

  // 6. Quiz passed (MATH-101.C1): prediction, no verdict before the end, every answer right.
  await page.goto(BASE + '#/quiz/MATH-101.C1');
  await page.waitForSelector('.qa-predict');
  await settle(page);
  await shoot('quiz-intro');
  await auditText(page, `${where} quiz`);
  await page.locator('.qa-predict-btn', { hasText: /^7$/ }).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  await takeQuiz(page, 'MATH-101.C1', 'right', shoot, 'quiz-reussi');
  const passed = await page.getAttribute('article[data-kind="resultat-quiz"]', 'data-passed');
  if (passed !== 'true') fail(`${where} : quiz tout juste non réussi`);
  else ok('quiz réussi : chapitre compris');
  await shoot('quiz-reussi-resultat', { full: true });
  await auditText(page, `${where} résultat du quiz`);

  // 7. Quiz failed (MATH-101.C2, no card of the lesson done): every question « Je ne sais pas »; the missed notions are
  // named with their lesson, and none of them is due: no lesson has shown them yet.
  await page.goto(BASE + '#/quiz/MATH-101.C2');
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn', { hasText: /^5$/ }).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  await takeQuiz(page, 'MATH-101.C2', 'skip', shoot, 'quiz-rate');
  const failed = await page.getAttribute('article[data-kind="resultat-quiz"]', 'data-passed');
  if (failed !== 'false') fail(`${where} : quiz sans réponse compté réussi`);
  await shoot('quiz-rate-resultat', { full: true });
  const text = await page.locator('article[data-kind="resultat-quiz"]').textContent();
  if (!text?.includes('Prochain essai possible')) fail(`${where} : délai v1 non annoncé après un quiz manqué`);
  if (!(await page.locator('[data-missed] li').count())) fail(`${where} : les notions manquées ne sont pas nommées`);
  await page.reload();
  await page.waitForSelector('.qa-page h1');
  await settle(page);
  await shoot('quiz-rate-delai');
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await settle(page);
  const dueAfterQuiz = Number(await page.getAttribute('.qa-geste[data-due]', 'data-due'));
  if (dueAfterQuiz !== 0) fail(`${where} : ${dueAfterQuiz} révisions dues pour des notions jamais vues en leçon`);
  else ok('erreurs du quiz sur des notions jamais vues : aucune révision due, la leçon est nommée');
  await shoot('aujourdhui-apres-quiz', { full: true });
  await page.goto(BASE + '#/cours/parcours');
  await page.waitForSelector('[data-parcours] [data-module]');
  await page.evaluate(() => { for (const one of document.querySelectorAll('details.qa-etape')) one.open = true; });
  const compris = await page.locator('[data-parcours]', { hasText: 'Compris' }).count();
  if (!compris) fail(`${where} : le chapitre réussi n'apparaît pas « Compris »`);

  // 7b. The quiz of MATH-101.C1 taken again and failed (only its first section is done): the missed notions seen
  // in the lesson or the practice are due today, the others are not.
  await page.goto(BASE + '#/quiz/MATH-101.C1');
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn', { hasText: /^5$/ }).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  await takeQuiz(page, 'MATH-101.C1', 'skip', shoot, 'quiz-rate-vu');
  await shoot('quiz-rate-vu-resultat', { full: true });
  const log = await events(page);
  const taught = new Set(log.filter((e) => ['card_answered', 'exercise_answered', 'review_answered'].includes(e.kind)).map((e) => e.payload.kp));   // lesson, practice, reviews
  const last = log.filter((e) => e.kind === 'quiz_submitted' && e.ref_id === 'MATH-101.C1').sort((x, y) => (x.ts < y.ts ? -1 : 1)).at(-1);
  const missed = new Set(last.payload.questions.map((q) => q.kp));
  const wanted = [...missed].filter((kp) => taught.has(kp)).length;
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await settle(page);
  const dueTaught = Number(await page.getAttribute('.qa-geste[data-due]', 'data-due'));
  if (!(wanted > 0) || wanted >= missed.size || dueTaught !== wanted) fail(`${where} : ${dueTaught} révisions dues après un quiz manqué, ${wanted} notion(s) déjà vue(s) sur ${missed.size}`);
  else ok(`erreurs du quiz : ${dueTaught} révision(s) due(s) aujourd'hui, celles des notions déjà vues (${missed.size} manquées)`);

  // 8. Next day: the reviews of the lesson (and of the quiz) are due.
  await page.clock.setSystemTime(DAY2);
  await page.goto(BASE + '#/');
  await page.reload();
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('lendemain-aujourdhui', { full: true });
  const due = Number(await page.getAttribute('.qa-geste[data-due]', 'data-due'));
  const badge = await page.locator('.qa-tabbar .qa-badge').textContent().catch(() => null);
  if (!(due > 0)) fail(`${where} : aucune révision due le lendemain`);
  if (String(due) !== badge?.trim()) fail(`${where} : onglet Réviser « ${badge} », écran ${due}`);
  else ok(`lendemain : ${due} révisions dues, nombre sur l'onglet`);
  await page.locator('.qa-geste[data-due]').click();
  await reviewQueue(page, shoot, manifest, where);

  // 9. Export, then import twice (a new device, then the same device).
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('[data-action="exporter"]', { state: 'attached' });
  await page.locator('.qa-groupe').evaluateAll((all) => all.forEach((one) => { one.open = true; }));
  await settle(page);
  await shoot('moi', { full: true });
  await auditText(page, `${where} moi`);
  const [download] = await Promise.all([page.waitForEvent('download'), page.locator('[data-action="exporter"]').click()]);
  const file = path.join(OUT, 'progression.json');
  await download.saveAs(file);
  const exported = readJson(file);
  const stored = await events(page);
  if (exported.events.length !== stored.length) fail(`${where} : export de ${exported.events.length} événements sur ${stored.length}`);
  else ok(`export : ${stored.length} événements dans ${download.suggestedFilename()}`);
  await page.locator('input[type="file"]').setInputFiles(file);
  await page.waitForSelector('.qa-report');
  const again = await page.locator('.qa-report').textContent();
  if (!again?.includes('0 ajouté') || !again.includes(`${stored.length} déjà présents`)) fail(`${where} : réimport sur le même appareil « ${again} »`);
  else ok(`réimport sur le même appareil : « ${again.trim()} »`);
  await page.locator('.qa-report').scrollIntoViewIfNeeded();
  await shoot('moi-reimport');

  // 10. Theme forced dark (system light): figures follow the app's theme.
  await page.locator('.qa-seg-control button', { hasText: 'Sombre' }).click();
  await figureCheck(page, shoot, 'sombre', where);
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('aujourdhui-sombre', { full: true });
  await context.close();
  return file;
}

async function takeQuiz(page, chapterId, mode, shoot, tag) {
  const quiz = chapterFile(chapterId, '.quiz');
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await page.waitForSelector('article[data-kind="quiz"]');
    const item = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
    const question = quiz.questions[item];
    if (k === 0) { await settle(page); await shoot(`${tag}-question`); }
    if (mode === 'skip') {
      await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je ne sais pas' }).click();
    } else {
      await fillParts(page, question, 'right', 'default');
      if (await page.locator('.qa-sheet').count()) fail(`quiz : un retour s'affiche avant la fin`);
      await page.locator('[data-primary="true"]').last().click();
    }
    await page.waitForTimeout(120);
    if (k === 1) {
      // Back to the previous question: the answer given is kept.
      await page.locator('.qa-back').click();
      await page.waitForTimeout(120);
      const back = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
      if (back !== item) fail(`quiz : « Précédente » mène à ${back} au lieu de ${item}`);
      if (mode === 'skip') {
        await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je ne sais pas' }).click();
      } else {
        if (await page.locator('[data-primary="true"]').last().isDisabled()) fail('quiz : la réponse donnée est perdue après « Précédente »');
        else ok('quiz : « Précédente » garde la réponse donnée');
        await page.locator('[data-primary="true"]').last().click();
      }
      await page.waitForTimeout(120);
    }
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
  await settle(page);
}

async function reviewQueue(page, shoot, manifest, where) {
  const domainOf = new Map();
  for (const module of manifest.modules) for (const c of module.chapitres) for (const n of c.notions ?? []) domainOf.set(n.id, module.domain);
  const seen = [];
  for (let k = 0; k < 40; k += 1) {
    const card = page.locator('article[data-kind="revision"]');
    const summary = page.locator('article[data-kind="bilan-revision"]');
    await Promise.race([card.waitFor().catch(() => undefined), summary.waitFor().catch(() => undefined)]);
    if (await summary.count()) break;
    const kp = await card.getAttribute('data-notion');
    const item = await card.getAttribute('data-item');
    const question = chapterFile(kp.split(':')[0], '.practice').questions[item];
    seen.push(kp);
    const plan = k === 0 ? 'sure-wrong-right' : k === 1 ? 'wrong-wrong' : 'right';
    if (k === 2 && question.indices_html?.length) {
      await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Un indice' }).click();
    }
    if (await page.locator('.qa-confiance button', { hasText: 'Hésitant' }).count() === 0) fail(`${where} : la confiance n'est pas demandée en révision`);
    await answerQuestion(page, question, plan, shoot, `revision-${k + 1}`);
    if (k < 3) await shoot(`revision-${k + 1}-fermee`);
    const next = await page.locator('.qa-stage', { hasText: 'Prochaine révision de cette notion' }).count();
    if (!next) fail(`${where} : la date de la prochaine révision n'est pas donnée`);
    if (k === 0) {
      // An error made with « Sûr », right at the second try: the notion comes back the next day, as said.
      const when = (await page.locator('.qa-stage p', { hasText: 'Prochaine révision de cette notion' }).textContent())?.replace(/\s+/g, ' ').trim();
      if (!when?.includes('demain')) fail(`${where} : erreur « Sûr » en révision, « ${when} » au lieu de demain`);
      else ok(`erreur « Sûr » en révision : « ${when} »`);
    }
    await clickPrimary(page, ['Continuer']);
  }
  await settle(page);
  await shoot('revision-bilan', { full: true });
  await auditText(page, `${where} bilan des révisions`);
  for (let k = 1; k < seen.length; k += 1) if (seen[k] === seen[k - 1]) fail(`${where} : même notion deux fois d'affilée (${k})`);
  const domains = seen.map((kp) => domainOf.get(kp));
  let sameDomain = 0;
  for (let k = 1; k < domains.length; k += 1) if (domains[k] === domains[k - 1]) sameDomain += 1;
  ok(`file : ${seen.length} notions, jamais deux fois la même d'affilée, ${new Set(domains).size} domaine(s), ${sameDomain} voisinage(s) de même domaine`);
  if (seen.length > 30) fail(`${where} : file de ${seen.length} éléments (plafond 30)`);
  const log = await events(page);
  const reviews = log.filter((e) => e.kind === 'review_answered').sort((a, b) => (a.ts < b.ts ? -1 : 1)).map((e) => e.payload);
  const notes = reviews.map((r) => r.note);
  if (reviews[0]?.note !== 'hard') fail(`${where} : juste au 2e essai noté « ${reviews[0]?.note} » au lieu de hard`);
  if (reviews[1]?.note !== 'again') fail(`${where} : faux deux fois noté « ${reviews[1]?.note} » au lieu de again`);
  if (notes.includes('easy')) fail(`${where} : une note Easy a été donnée`);
  ok(`notes FSRS : ${notes.join(', ')}`);
}

async function figureCheck(page, shoot, mode, where) {
  const chapter = chapterFile('MATH-101.C1');
  const card = chapter.sections.flatMap((s) => s.cards).find((c) => c.figure);
  await page.evaluate(async ([chapterId, cardId]) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const tx = db.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: `pos:${chapterId}`, value: { key: cardId, section: 0, index: 2, sections: 6, cards: 18, section_title: '', ts: '' } });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    db.close();
  }, [chapter.id, card.id]);
  await page.goto(BASE + `#/lecon/${chapter.id}`);
  await page.waitForSelector(`article[data-card="${card.id}"] img`);
  await page.waitForFunction(() => [...document.querySelectorAll('.qa-card-figure img')].every((img) => img.complete && img.naturalWidth > 0));
  await settle(page);
  await shoot(`figure-${mode}`);
  const src = await page.getAttribute(`article[data-card="${card.id}"] img`, 'src');
  const alt = await page.getAttribute(`article[data-card="${card.id}"] img`, 'alt');
  const wanted = mode === 'sombre' ? '.sombre.svg' : '.svg';
  const [file, print] = (src ?? '').split('?e=');                              // the version of the figure, from content/fichiers.json
  const real = await page.evaluate(async (url) => {
    const digest = await crypto.subtle.digest('SHA-256', await (await fetch(url, { cache: 'no-store' })).arrayBuffer());
    return [...new Uint8Array(digest)].map((byte) => byte.toString(16).padStart(2, '0')).join('').slice(0, 16);
  }, file);
  if (!file.endsWith(wanted) || (mode !== 'sombre' && file.endsWith('.sombre.svg'))) fail(`${where} : figure ${src} avec le thème ${mode}`);
  else if (print !== undefined && print !== real) fail(`${where} : figure ${src}, empreinte réelle ${real}`);
  else ok(`figure en thème ${mode} : ${path.basename(file)} ; texte de remplacement de ${alt?.length ?? 0} caractères`);
}

// ---- desktop: the state of the phone, imported -----------------------------------------------------------

async function desktop(browser, file, scheme) {
  const { context, page } = await newPage(browser, 'desktop', scheme, new Date(DAY2.getTime() + 3 * 3_600_000));
  const shoot = shooter(page, `ordi-${scheme}`);
  const where = `ordinateur ${scheme}`;
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('input[type="file"]', { state: 'attached' });
  await page.locator('.qa-groupe').evaluateAll((all) => all.forEach((one) => { one.open = true; }));
  await page.locator('input[type="file"]').setInputFiles(file);
  await page.waitForSelector('.qa-report');
  const report = await page.locator('.qa-report').textContent();
  const count = readJson(file).events.length;
  if (!report?.includes(`${count} ajoutés`)) fail(`${where} : import sur un nouvel appareil « ${report} »`);
  else ok(`import sur un nouvel appareil : « ${report.trim()} »`);
  await settle(page);
  await shoot('moi-import', { full: true });
  await auditText(page, `${where} moi`);
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('aujourdhui', { full: true });
  await auditText(page, `${where} aujourd'hui`);
  await checkOverflow(page, `${where} aujourd'hui`);
  await page.goto(BASE + '#/revision');
  await page.waitForSelector('article[data-kind="revision"], .qa-page h1');
  await settle(page);
  await shoot('revision');
  await auditText(page, `${where} révision`);
  if (await page.locator('article[data-kind="revision"]').count()) {
    const kp = await page.getAttribute('article[data-kind="revision"]', 'data-notion');
    const item = await page.getAttribute('article[data-kind="revision"]', 'data-item');
    const question = chapterFile(kp.split(':')[0], '.practice').questions[item];
    await answerQuestion(page, question, 'wrong-right', shoot, 'revision');
  }
  await page.goto(BASE + '#/quiz/MATH-101.C1');
  await page.waitForSelector('.qa-page h1');
  await settle(page);
  await shoot('quiz-intro');
  await page.goto(BASE + '#/pratique/MATH-101.C1');
  await page.waitForSelector('.qa-list');
  await settle(page);
  await shoot('pratique');
  if (scheme === 'dark') await figureCheck(page, shoot, 'sombre', where);
  else await figureCheck(page, shoot, 'clair', where);
  await context.close();
}

async function phoneDark(browser, file) {
  const { context, page } = await newPage(browser, 'phone', 'dark', new Date(DAY2.getTime() + 2 * 3_600_000));
  const shoot = shooter(page, 'tel-sombre');
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('input[type="file"]', { state: 'attached' });
  await page.locator('.qa-groupe').evaluateAll((all) => all.forEach((one) => { one.open = true; }));
  await page.locator('input[type="file"]').setInputFiles(file);
  await page.waitForSelector('.qa-report');
  await settle(page);
  await shoot('moi', { full: true });
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('aujourdhui', { full: true });
  await page.goto(BASE + '#/quiz/MATH-101.C2');
  await page.waitForSelector('.qa-page h1');
  await settle(page);
  await shoot('quiz-delai');
  await page.goto(BASE + '#/pratique/MATH-101.C1');
  await page.waitForSelector('.qa-list');
  await page.locator('.qa-row').nth(1).click();
  await page.waitForSelector('article[data-kind="exercice"]');
  await settle(page);
  await shoot('exercice');
  // Late in the evening: the neutral message.
  await page.clock.setSystemTime(new Date('2026-12-17T23:20:00+01:00'));
  await page.goto(BASE + '#/');
  await page.reload();
  await page.waitForSelector('.qa-week');
  await settle(page);
  await shoot('aujourdhui-tard');
  if (!(await page.locator('.qa-notice-neutral', { hasText: 'après ta fin de journée' }).count())) fail('téléphone sombre : pas de message après la fin de journée');
  else ok('message neutre après l\'heure de fin de journée');
  await context.close();
}

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  for (const f of fs.readdirSync(OUT)) if (f.endsWith('.png')) fs.rmSync(path.join(OUT, f));
  const browser = await chromium.launch();
  try {
    console.log('téléphone, clair : la journée');
    const file = await phoneDay(browser);
    console.log('ordinateur, clair et sombre : la même progression importée');
    await desktop(browser, file, 'light');
    await desktop(browser, file, 'dark');
    console.log('téléphone, sombre');
    await phoneDark(browser, file);
  } finally {
    await browser.close();
  }
  const shots = fs.readdirSync(OUT).filter((f) => f.endsWith('.png')).length;
  console.log(`\n${shots} captures dans ${OUT}`);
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
