#!/usr/bin/env node
// The finance tools in a real browser (Playwright, Chromium), docs/quant_academy/V2.md §3.3, §3.4 and §6, on the chapter of
// e2e/fixture_outils.py:
//   lecon      « ordre » with the buttons, the keyboard and the finger; « fichier »: the bytes saved are those of the
//              content, under the readable name, then a wrong number and the right one; « travail »: put off, then done;
//              the end of the chapter; what the log says, on this device and on another one
//   entrainement   « ordre » in the exercises (alone, and as a part), in a quiz and in the reviews of the next day; the
//              question of a file is never asked there
//   horsligne  the lesson once open, then no network: both files are still saved
//   choix      the learning paths in Moi: grouped, the current one in sight, what a change does, back; a path not
//              published, a path that no longer exists; the first lesson of a finance path on the home screen
// Phone (390 × 844, light), small phone (360 × 740, light) and desktop (1 280 × 800, dark).
//
//   python3 app/e2e/fixture_outils.py <dossier>        (from the repository root; <dossier> is served as content/)
//   node e2e/outils.mjs --url http://localhost:4720/ --content <dossier> [--out <dossier>] [--only lecon,choix]
//                       [--device phone,small,desktop] [--axe <chemin de axe.min.js>]
//
// Exit code 1 when a check fails.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, answerQuestion, settle, currentCard, clickPrimary, waitForChange, playSection, waitTrue } from './parcours.mjs';
import { checkFile, orderOf, playWork, putInOrder } from './gestes.mjs';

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
const BASE = arg('url', 'http://localhost:4720/');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'outils')));
const CONTENT = path.resolve(arg('content', path.join(APP, 'dist', 'content')));
const ONLY = arg('only', '').split(',').filter(Boolean);
const DEVICES = arg('device', 'phone,small,desktop').split(',');
const AXE = arg('axe', '');
const NOW = new Date('2026-12-28T09:00:00+01:00');
const TOMORROW = new Date('2026-12-29T09:30:00+01:00');
const DEVICE = {
  phone: { ...VIEWPORTS.phone, colorScheme: 'light' },
  small: { ...VIEWPORTS.phone, viewport: { width: 360, height: 740 }, colorScheme: 'light' },
  desktop: { ...VIEWPORTS.desktop, colorScheme: 'dark' },
};
const CH = 'MATH-101.C1';
const manifest = readJson(path.join(CONTENT, 'manifest.json'));
const chapter = readJson(path.join(CONTENT, 'chapters', `${CH}.json`));
const CARDS = chapter.sections[0].cards;
const FILE = CARDS.find((c) => c.kind === 'fichier');
const [TALK, TABLE] = CARDS.filter((c) => c.kind === 'travail');

function ok(message) { console.log('  ok     ' + message); }
function check(condition, message, good) { if (!condition) fail(message); else if (good) ok(good); }
// A title of the content holds French non-breaking spaces: compared with ordinary ones, as what is read on the screen.
const flat = (words) => words.replace(/[\s\u00a0\u202f]+/g, ' ').trim();
const text = async (locator) => flat((await locator.textContent()) ?? '');
const focusIn = (page, selector) => page.evaluate((s) => document.activeElement?.closest(s) !== null, selector);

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

let serial = 0;
function settings(payload) {
  serial += 1;
  return {
    event_id: `20000000-0000-4000-8000-${String(serial).padStart(12, '0')}`, user_id: 'default',
    ts: `2026-12-20T08:00:00.${String(serial).padStart(6, '0')}Z`, kind: 'settings_changed', module_id: null, ref_id: null, schema_v: 3, payload,
  };
}

/** A new device, with a log brought in by « Importer un fichier ». `alter` changes the manifest served. */
async function device(browser, name, log, { serviceWorkers = 'block', alter = null, cut = false } = {}) {
  const context = await browser.newContext({ ...DEVICE[name], locale: 'fr-FR', timezoneId: 'Europe/Paris', acceptDownloads: true, serviceWorkers });
  if (alter) {
    await context.route('**/content/manifest.json*', (route) => {
      const copy = structuredClone(manifest);
      alter(copy);
      return route.fulfill({ body: JSON.stringify(copy), contentType: 'application/json' });
    });
  }
  const page = await context.newPage();
  await page.clock.install({ time: NOW });
  // Without a network, the browser says each request that fails: only that is expected.
  page.on('console', (m) => { if (m.type() === 'error' && !(cut && /net::ERR_(FAILED|INTERNET_DISCONNECTED)/.test(m.text()))) fail(`${name} : console « ${m.text()} »`); });
  page.on('pageerror', (e) => fail(`${name} : erreur JavaScript « ${e.message} »`));
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('[data-action="exporter"]', { state: 'attached' });
  await page.locator('.qa-groupe').evaluateAll((all) => all.forEach((one) => { one.open = true; }));
  const file = path.join(OUT, `journal-${name}-${serial}.json`);
  fs.writeFileSync(file, JSON.stringify({ format: 'quant-academy-v2-progression', exporte_le: NOW.toISOString(), events: log }));
  await page.locator('input[type="file"]').setInputFiles(file);
  await page.waitForSelector('.qa-report');
  const report = await text(page.locator('.qa-report'));
  if (report.includes('illisible') || !report.includes(`${log.length} ajouté`)) fail(`${name} : import « ${report} »`);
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
  const small = await page.evaluate(() => [...document.querySelectorAll('.qa-stage button:not(.qa-back), .qa-stage a.qa-btn, .qa-stage summary, .qa-stage .qa-check-row, .qa-main button:not(.qa-back), .qa-main a.qa-btn, .qa-main a.qa-row, .qa-main summary')]
    .map((el) => ({ el, r: el.getBoundingClientRect() })).filter(({ el, r }) => r.height > 0 && r.height < 43.5 && !el.closest('.qa-icon-btn, .qa-correction, .qa-seg-control:not(.qa-seg-two)'))
    .map(({ el, r }) => `« ${(el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30)} » ${Math.round(r.height)} px`));
  for (const s of small) fail(`${where} : cible trop petite, ${s}`);
  if (!AXE) return;
  await page.waitForFunction(() => document.getAnimations().every((a) => a.playState !== 'running' || a.effect?.getTiming().iterations === Infinity), null, { timeout: 2000 }).catch(() => undefined);
  if (!(await page.evaluate(() => typeof window.axe !== 'undefined'))) await page.addScriptTag({ path: path.resolve(AXE) });
  const violations = await page.evaluate(async () => (await window.axe.run(document, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'],
  })).violations.filter((v) => v.impact === 'serious' || v.impact === 'critical').map((v) => `${v.id} : ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  audited += 1;
  for (const v of violations) fail(`${where} : accessibilité, ${v}`);
}

/** The file really saved by the browser: its name and its bytes. */
async function download(page, file, where) {
  const link = page.locator(`[data-file="${file.nom}"] [data-action="telecharger"]`);
  const [saved] = await Promise.all([page.waitForEvent('download', { timeout: 8000 }), link.click()]);
  const to = path.join(OUT, 'telecharges', `${shotDir}-${file.nom}`);
  await saved.saveAs(to);
  const same = Buffer.compare(fs.readFileSync(to), fs.readFileSync(path.join(CONTENT, file.chemin))) === 0;
  check(saved.suggestedFilename() === file.nom && same, `${where} : ${saved.suggestedFilename()} enregistré, octets ${same ? 'justes' : 'différents'}`, `${where} : ${file.nom}, ${file.octets} octets enregistrés`);
  return to;
}

const orderNow = (page) => page.locator('.qa-stage [data-order]').first().getAttribute('data-order');

/** An element dragged by its handle onto another one, with the finger (or the mouse on a desktop). */
async function drag(page, name, element, onto) {
  const grip = await page.locator(`.qa-stage [data-element="${element}"] .qa-order-grip`).first().boundingBox();
  const goal = await page.locator(`.qa-stage [data-element="${onto}"]`).first().boundingBox();
  const from = { x: grip.x + grip.width / 2, y: grip.y + grip.height / 2 };
  const down = goal.y > from.y;
  const to = down ? goal.y + goal.height - 4 : goal.y + 4;
  const steps = 14;
  if (name === 'desktop') {
    await page.mouse.move(from.x, from.y);
    await page.mouse.down();
    for (let k = 1; k <= steps; k += 1) await page.mouse.move(from.x, from.y + ((to - from.y) * k) / steps);
    await page.mouse.up();
    return;
  }
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: from.x, y: from.y }] });
  for (let k = 1; k <= steps; k += 1) {
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: from.x, y: from.y + ((to - from.y) * k) / steps }] });
    await page.waitForTimeout(16);
  }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await cdp.detach();
}

/** « Continuer », then the next card. */
async function next(page) {
  const here = await currentCard(page);
  await clickPrimary(page, ['Continuer', 'Commencer']);
  return waitForChange(page, here);
}

// ---- lecon --------------------------------------------------------------------------------------------------

async function lecon(browser, name) {
  const { context, page } = await device(browser, name, [settings({ objectif_h: 20 })]);
  await page.goto(BASE + `#/lecon/${CH}`);
  await page.waitForSelector('.qa-stage article.qa-card');

  // 1. « ordre »: mixed, never right at the start, the same after a reload.
  const first = chapter.questions[CARDS[0].ref].parts[0];
  const start = await orderNow(page);
  check(start !== orderOf(first, false).join(','), `l'ordre de départ est déjà juste (${start})`);
  await page.reload();
  await page.waitForSelector('.qa-stage [data-order]');
  check(await orderNow(page) === start, 'l\'ordre de départ change au rechargement', `ordre de départ ${start}, le même après rechargement`);
  await shoot(page, 'ordre', true);
  await audit(page, 'mise en ordre');
  // By the handle, down then up: the finger of a phone does not scroll the page away.
  const top = Number(start.split(',')[0]);
  const last = Number(start.split(',').at(-1));
  await page.locator('.qa-stage [data-order]').scrollIntoViewIfNeeded();
  await drag(page, name, top, last);
  check((await orderNow(page)).split(',').at(-1) === String(top), `glisser vers le bas : ${start} devient ${await orderNow(page)}`, `glissé ${name === 'desktop' ? 'à la souris' : 'au doigt'} : ${start} → ${await orderNow(page)}`);
  await drag(page, name, top, Number((await orderNow(page)).split(',')[0]));
  check((await orderNow(page)).split(',')[0] === String(top), `glisser vers le haut : ${await orderNow(page)}`);
  check(!await page.locator('.qa-stage [data-dragged]').count(), 'un élément reste soulevé après le geste');
  // With the keyboard alone: the button pressed stays under the focus, its move is said, Entrée does not check.
  const down = page.locator(`.qa-stage [data-element="${top}"] .qa-order-move`).nth(1);
  await down.focus();
  await page.keyboard.press('Enter');
  check((await orderNow(page)).split(',')[1] === String(top) && await focusIn(page, `[data-element="${top}"]`), `clavier : ordre ${await orderNow(page)}, foyer perdu`, 'clavier : descendu d\'une place, foyer gardé');
  const said = await text(page.locator('.qa-stage [role="status"]').last());
  check(said.endsWith('place 2 sur 4.'), `annonce du déplacement « ${said} »`, `annoncé : « ${said} »`);
  for (let k = 0; k < 3; k += 1) await page.keyboard.press('Space');
  check((await orderNow(page)).split(',').at(-1) === String(top) && await focusIn(page, '.qa-order-move'), 'clavier : l\'élément n\'arrive pas en bas, ou le foyer est perdu');
  check(await page.locator('.qa-sheet').count() === 0, 'Entrée sur une flèche a vérifié la réponse');
  // The first trap, then the right order.
  await putInOrder(page.locator('.qa-stage'), orderOf(first, true), fail);
  await clickPrimary(page, ['Vérifier']);
  await settle(page);
  check((await text(page.locator('.qa-sheet').last())).includes('Le client peut-il payer'), `retour du piège « ${await text(page.locator('.qa-sheet').last())} »`, 'piège reconnu, retour affiché');
  await shoot(page, 'ordre-piege');
  await audit(page, 'mise en ordre, erreur');
  await clickPrimary(page, ['Réessayer']);
  await putInOrder(page.locator('.qa-stage'), orderOf(first, false), fail);
  await clickPrimary(page, ['Vérifier']);
  await settle(page);
  check((await text(page.locator('.qa-sheet-verdict').last())) === 'Juste', 'ordre juste refusé');
  await shoot(page, 'ordre-juste', true);
  await audit(page, 'mise en ordre, juste');

  // 2. « fichier »: saved for real, a wrong number, then the right one, then the corrected workbook.
  let here = await next(page);
  check(here.id === FILE.id && here.kind === 'fichier', `carte ${here.id} au lieu du fichier`);
  await checkFile(page, FILE.fichier, fail);
  await shoot(page, 'fichier', true);
  await audit(page, 'fichier');
  await download(page, FILE.fichier, 'fichier');
  check((await text(page.locator('.qa-file-said').first())).includes('tes téléchargements'), 'rien ne dit où est le fichier');
  await page.locator('.qa-file-how summary').first().click();
  await shoot(page, 'fichier-comment-ouvrir', true);
  await audit(page, 'comment ouvrir le fichier');
  await page.locator('.qa-file-how summary').first().click();
  check(await page.locator(`[data-file="${FILE.corrige.nom}"]`).count() === 0, 'le corrigé est proposé avant la réponse');
  await answerQuestion(page, chapter.questions[FILE.ref], 'wrong-right', async () => undefined, 'fichier');
  await checkFile(page, FILE.corrige, fail);
  await shoot(page, 'fichier-juste', true);
  await audit(page, 'fichier, juste');
  await download(page, FILE.corrige, 'corrigé');

  // 3. « travail »: put off in the lesson.
  here = await next(page);
  check(here.id === TALK.id, `carte ${here.id} au lieu du travail`);
  check(await page.locator('[data-primary="true"]').last().isDisabled(), '« C\'est fait » actif sans rien cocher');
  check((await text(page.locator('.qa-stage'))).includes('ne rend aucune notion acquise'), 'le travail ne dit pas qu\'il ne prouve rien');
  await shoot(page, 'travail', true);
  await audit(page, 'travail personnel');
  await page.locator('.qa-actionbar .qa-btn-secondary', { hasText: 'Je le ferai plus tard' }).click();
  here = await waitForChange(page, here);
  ok('travail reporté, la leçon continue');

  // 4. The second « ordre », five long lines.
  await shoot(page, 'ordre-long', true);
  await audit(page, 'mise en ordre, lignes longues');
  await answerQuestion(page, chapter.questions[CARDS.find((c) => c.id === here.id).ref], 'wrong-wrong', async () => undefined, 'ordre long');
  await shoot(page, 'ordre-solution', true);
  await audit(page, 'mise en ordre, solution');

  // 5. The second « travail »: ticked with the keyboard, then done, with a model to download.
  here = await next(page);
  check(here.id === TABLE.id, `carte ${here.id} au lieu du second travail`);
  await checkFile(page, TABLE.fichier, fail);
  await download(page, TABLE.fichier, 'modèle');
  const box = page.locator('.qa-stage .qa-check-row input').first();
  await box.focus();
  await page.keyboard.press('Enter');
  check(await box.isChecked() && await page.locator('.qa-sheet').count() === 0, 'Entrée sur un critère ne le coche pas, ou valide le travail', 'critère coché avec Entrée, rien de validé');
  await page.keyboard.press('Space');
  await playWork(page, TABLE, (what) => shoot(page, what, true), fail);
  await shoot(page, 'travail-fait', true);
  await audit(page, 'travail fait');
  here = await next(page);

  // 6. The recap, then the end of the section; what waits is said at the end of the chapter.
  await answerQuestion(page, chapter.questions[CARDS.at(-1).refs[0]], 'right', async () => undefined, 'recap');
  await page.evaluate(async ([id, edition]) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const tx = open.result.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: `pos:${id}`, value: { key: `${id}#fin`, section: 0, index: -1, sections: 1, cards: 1, section_title: '', edition, ts: '' } });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    open.result.close();
  }, [CH, chapter.edition]);
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero');
  await page.goto(BASE + `#/lecon/${CH}`);
  await page.waitForSelector('article[data-kind="fin-chapitre"]');
  check(await page.getAttribute('[data-put-off]', 'data-put-off') === '1', 'la fin du chapitre ne rappelle pas le travail reporté', 'fin du chapitre : travail reporté rappelé');
  await shoot(page, 'fin-chapitre', true);
  await audit(page, 'fin de chapitre');

  // 7. The home screen: one quiet row; the list; the work alone, done from there; the list again.
  await page.goto(BASE + '#/');
  await page.waitForSelector('[data-works]');
  check((await text(page.locator('[data-works]'))).includes('1 travail reporté'), `accueil « ${await text(page.locator('[data-works]'))} »`);
  await shoot(page, 'accueil-reporte', true);
  await audit(page, 'accueil, un travail reporté');
  await page.locator('[data-works]').click();
  await page.waitForSelector('[data-screen="travaux"]');
  const rows = await page.locator('[data-work]').evaluateAll((els) => els.map((e) => [e.getAttribute('data-work'), e.getAttribute('data-etat')]));
  check(JSON.stringify(rows) === JSON.stringify([[TALK.id, 'reporte'], [TABLE.id, 'fait'], [FILE.id, 'fait']]), `liste des travaux ${JSON.stringify(rows)}`, 'liste : un travail reporté, puis ceux qui sont faits, le dernier d\'abord');
  await shoot(page, 'travaux');
  await audit(page, 'liste des travaux');
  await page.locator(`[data-work="${TALK.id}"]`).click();
  await page.waitForSelector('[data-screen="travail"]');
  await shoot(page, 'travail-seul', true);
  await audit(page, 'travail ouvert depuis la liste');
  for (const k of [0, 1, 2, 3]) await page.locator('.qa-check-row').nth(k).click();
  await clickPrimary(page, ['C\'est fait']);
  await settle(page);
  check((await text(page.locator('.qa-sheet-verdict'))) === '4 critères sur 4', 'résumé du travail complet');
  await clickPrimary(page, ['Continuer']);
  await page.waitForSelector('[data-screen="travaux"]');
  check(await page.locator('[data-etat="reporte"]').count() === 0, 'le travail fait reste dans les reportés');
  await shoot(page, 'travaux-faits');
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero');
  await settle(page);
  check(await page.locator('[data-works]').count() === 0, 'l\'accueil garde la ligne alors que rien n\'attend', 'accueil : plus rien quand tout est fait');
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('[data-works="0"]');
  await shoot(page, 'moi', true);

  // 8. The log: an existing kind of event, no notion for a personal work; the same state on another device.
  const log = await events(page);
  const works = log.filter((e) => e.payload.travail);
  check(works.length === 3 && works.every((e) => e.kind === 'card_answered' && e.schema_v === 3 && e.payload.statut === 'lu' && e.payload.kp === null),
    `événements des travaux ${JSON.stringify(works.map((e) => [e.kind, e.payload.statut, e.payload.kp]))}`, 'journal : trois « card_answered », sans notion ni juste ni faux');
  check(JSON.stringify(works.map((e) => e.payload.travail)) === JSON.stringify([{ etat: 'reporte', coches: [] }, { etat: 'fait', coches: [0, 1] }, { etat: 'fait', coches: [0, 1, 2, 3] }]), `travaux ${JSON.stringify(works.map((e) => e.payload.travail))}`);
  await context.close();
  const other = await device(browser, name, log);
  await other.page.goto(BASE + `#/travaux/${TABLE.id}`);
  await other.page.waitForSelector('.qa-check-row');
  const ticks = await other.page.locator('.qa-check-row input').evaluateAll((els) => els.map((e) => e.checked));
  check(ticks.join() === 'true,true,false', `autre appareil : cases ${ticks}`, 'autre appareil : les mêmes cases cochées');
  await other.context.close();
}

// ---- entrainement -------------------------------------------------------------------------------------------

async function entrainement(browser, name) {
  const { context, page } = await device(browser, name, [settings({ objectif_h: 20 })]);
  const practice = readJson(path.join(CONTENT, 'chapters', `${CH}.practice.json`));
  const quiz = readJson(path.join(CONTENT, 'chapters', `${CH}.quiz.json`));
  const none = async () => undefined;

  await page.goto(BASE + `#/pratique/${CH}`);
  await page.waitForSelector('.qa-list');
  await page.locator('.qa-btn-primary', { hasText: 'Commencer' }).click();
  await page.waitForSelector('article[data-kind="exercice"]');
  for (const [k, plan] of ['wrong-right', 'wrong-wrong'].entries()) {
    const item = await page.getAttribute('article[data-kind="exercice"]', 'data-item');
    await shoot(page, `exercice-${k + 1}`, true);
    await audit(page, `exercice ${k + 1}`);
    await answerQuestion(page, practice.questions[item], plan, none, `exercice ${k + 1}`);
    await shoot(page, `exercice-${k + 1}-fin`, true);
    await audit(page, `exercice ${k + 1}, fin`);
    if (k === 0) {
      await clickPrimary(page);
      await page.waitForFunction((seen) => document.querySelector('article[data-kind="exercice"]')?.getAttribute('data-item') !== seen, item);
    }
  }
  ok('exercices : mise en ordre seule, puis en partie d\'un problème');

  // The quiz: no verdict before the end, one wrong, the correction shows both orders.
  await page.goto(BASE + `#/quiz/${CH}`);
  await page.waitForSelector('.qa-predict');
  await page.locator('.qa-predict-btn').nth(6).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  let seen = '';
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await page.waitForFunction((s) => (document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') ?? s) !== s, seen);
    seen = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
    if (k === 0) { await shoot(page, 'quiz', true); await audit(page, 'quiz'); }
    await putInOrder(page.locator('.qa-stage'), orderOf(quiz.questions[seen].parts[0], k === 0), fail);
    if (await page.locator('.qa-sheet').count()) fail('un verdict s\'affiche avant la fin du quiz');
    await page.locator('[data-primary="true"]').last().click();
    await page.waitForTimeout(80);
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
  check(await page.getAttribute('article[data-kind="resultat-quiz"]', 'data-passed') === 'true', 'quiz de mises en ordre non réussi', 'quiz : 7 justes sur 8');
  await shoot(page, 'quiz-resultat', true);
  await audit(page, 'résultat du quiz');

  // The next day: the orders come back in the reviews, never the question of the file.
  const pools = manifest.modules.flatMap((m) => m.chapitres).find((c) => c.id === CH).notions;
  check(pools.every((n) => n.pool.every((item) => !item.startsWith(FILE.ref))) && pools.some((n) => n.pool.some((item) => item.startsWith(CARDS[0].ref))), 'réservoirs de révision');
  await page.goto(BASE + `#/lecon/${CH}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  const end = await playSection(page, chapter, {}, none);          // as the walkthroughs of the other chapters play it
  check(end.slot === 'section_end', `la section se termine sur ${end.slot}`, 'section jouée en entier, les travaux ne bloquent pas la suite');
  await page.clock.setSystemTime(TOMORROW);
  await page.goto(BASE + '#/revision');
  await page.reload();
  await page.waitForSelector('article[data-kind="revision"]');
  let orders = 0;
  for (let guard = 0; guard < 12 && await page.locator('article[data-kind="revision"]').count(); guard += 1) {
    const [kp, item] = await page.locator('article[data-kind="revision"]').evaluate((el) => [el.getAttribute('data-notion'), el.getAttribute('data-item')]);
    if (item.startsWith(FILE.ref)) fail('une révision demande la réponse d\'un fichier');
    const question = readJson(path.join(CONTENT, 'chapters', `${kp.split(':')[0]}.practice.json`)).questions[item];
    if (question.parts[0].type === 'ordre' && orders === 0) { await shoot(page, 'revision', true); await audit(page, 'révision'); }
    orders += question.parts[0].type === 'ordre' ? 1 : 0;
    await answerQuestion(page, question, 'right', none, 'révision');
    await clickPrimary(page);
    await page.waitForFunction((s) => document.querySelector('article[data-kind="revision"]')?.getAttribute('data-item') !== s, item, { timeout: 5000 });
    await settle(page);
  }
  check(orders > 0, 'aucune mise en ordre en révision', `révisions du lendemain : ${orders} mise(s) en ordre`);
  await context.close();
}

// ---- hors ligne ----------------------------------------------------------------------------------------------

async function horsligne(browser, name) {
  const { context, page } = await device(browser, name, [settings({ objectif_h: 20 })], { serviceWorkers: 'allow', cut: true });
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  await page.waitForFunction(() => navigator.serviceWorker.controller !== null);
  await page.goto(BASE + `#/lecon/${CH}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  const wanted = [FILE.fichier, FILE.corrige, TABLE.fichier].map((f) => f.chemin);
  await waitTrue(page, async (list) => (await Promise.all(list.map((file) => caches.match(`content/${file}`, { ignoreSearch: true })))).every(Boolean), wanted)
    .catch(() => fail('les fichiers du chapitre ne sont pas gardés à l\'ouverture'));
  await context.setOffline(true);
  await page.reload();
  await page.waitForSelector('.qa-stage article.qa-card');
  await answerQuestion(page, chapter.questions[CARDS[0].ref], 'right', async () => undefined, 'ordre');
  await next(page);
  await checkFile(page, FILE.fichier, fail);
  await download(page, FILE.fichier, 'sans réseau');
  await answerQuestion(page, chapter.questions[FILE.ref], 'right', async () => undefined, 'fichier');
  await download(page, FILE.corrige, 'sans réseau, corrigé');
  await shoot(page, 'fichier-hors-ligne', true);
  await context.close();

  // A device that never opened the chapter: a clear sentence, then the file once the network is back.
  const cold = await device(browser, name, [settings({ objectif_h: 20 })], { cut: true });
  await cold.context.route('**/content/classeurs/**', (route) => route.abort('internetdisconnected'));
  await cold.page.goto(BASE + `#/travaux/${TABLE.id}`);
  await cold.page.waitForSelector('.qa-file [role="alert"]');
  check((await text(cold.page.locator('.qa-file [role="alert"]'))).includes('Reconnecte-toi'), 'fichier absent : message', 'fichier jamais reçu : message clair');
  await shoot(cold.page, 'fichier-absent', true);
  await audit(cold.page, 'fichier absent');
  await cold.context.unroute('**/content/classeurs/**');
  await cold.page.locator('.qa-file [data-action="reessayer"]').click();
  await checkFile(cold.page, TABLE.fichier, fail);
  await cold.context.close();
}

// ---- choix du parcours ---------------------------------------------------------------------------------------

async function choix(browser, name) {
  const chapters = (m) => m.chapitres.filter((c) => c.n_cards > 0);
  const module = (id) => manifest.modules.find((m) => m.id === id);
  const shown = manifest.parcours.filter((p) => p.publie !== false);
  const hidden = manifest.parcours.filter((p) => p.publie === false);
  const finance = shown.find((p) => p.id !== 'quant');
  const { context, page } = await device(browser, name, [settings({ objectif_h: 20 })]);
  await page.goto(BASE + '#/moi');
  await page.waitForSelector('[data-path-now]');
  check(await page.getAttribute('[data-path-now]', 'data-path-now') === 'quant', 'le parcours par défaut n\'est plus Quant', 'par défaut : Quant');
  await page.locator('#qa-path').evaluate((el) => el.scrollIntoView({ block: 'start' }));
  await shoot(page, 'parcours-moi');
  await audit(page, 'parcours, liste fermée');
  await page.locator('[data-action="changer-parcours"]').focus();
  await page.keyboard.press('Enter');
  const listed = await page.locator('#qa-path-list [data-path]:visible').evaluateAll((els) => els.map((e) => e.getAttribute('data-path')));
  check(JSON.stringify(listed) === JSON.stringify([...shown.map((p) => p.id), 'tout']), `parcours proposés ${listed}`, `proposés : ${listed.join(', ')} ; en attente : ${hidden.length}`);
  await shoot(page, 'parcours-liste', true);
  await audit(page, 'parcours, liste ouverte');

  // A finance path: said, kept, taken back; its first lesson written on the home screen.
  await page.locator(`button[data-path="${finance.id}"]`).click();
  await page.waitForSelector(`[data-path-changed="${finance.id}"]`);
  const told = await text(page.locator('[data-path-changed]'));
  const first = finance.modules.map(module).flatMap(chapters)[0];
  check(told.includes('restent les mêmes') && told.includes(flat(first.titre)) && !told.includes('Tu finis'), `confirmation « ${told} »`, `« ${told} »`);
  check(!await page.locator('#qa-path-list').isVisible() && await focusIn(page, '[data-action="changer-parcours"]'), 'la liste reste ouverte, ou le foyer est perdu');
  const seen = await page.locator('[data-path-now]').boundingBox();
  check(seen.y >= 0 && seen.y + seen.height < DEVICE[name].viewport.height - 60, `le parcours choisi est hors de l'écran (${Math.round(seen.y)} px)`, 'le parcours choisi revient à l\'écran');
  await shoot(page, 'parcours-change');
  await audit(page, 'parcours changé');
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero');
  await settle(page);
  check(await text(page.locator('.qa-hero-title')) === flat(first.titre), `accueil : « ${await text(page.locator('.qa-hero-title'))} » au lieu de « ${first.titre} »`, `accueil : première leçon écrite, « ${first.titre} »`);
  check(!(await text(page.locator('.qa-main'))).toLowerCase().includes('optionnel'), 'accueil : « optionnel » dans le parcours suivi');
  await shoot(page, 'parcours-accueil', true);
  await audit(page, 'accueil, parcours de finance');
  await page.locator('.qa-hero [data-action="continuer"]').click();
  await page.waitForSelector('.qa-stage article.qa-card');
  check(page.url().endsWith(`#/lecon/${first.id}`), `« Commencer » ouvre ${page.url()}`, 'le bouton principal ouvre cette leçon');
  // The sky: no « optionnel » on a module of the path.
  await page.goto(BASE + '#/carte');
  await page.waitForSelector('.qa-star');
  const optional = finance.modules.map(module).find((m) => m.optionnel);
  if (!optional) fail(`${finance.id} : aucun module optionnel, l'absence du mot ne se vérifie plus`);
  else {
    const row = page.locator('.qa-sky-words-row', { hasText: optional.titre }).first();
    const words = await text(row);
    check(!words.toLowerCase().includes('optionnel'), `carte, liste : « ${words} »`);
    await row.evaluate((el) => { const fold = el.closest('details'); if (fold) fold.open = true; });
    await row.click();
    await page.waitForSelector('.qa-starsheet');
    const sheet = await text(page.locator('.qa-starsheet'));
    check(!sheet.toLowerCase().includes('optionnel'), `carte, fiche : « ${sheet} »`, `carte : ${optional.titre}, sans « optionnel »`);
  }
  await shoot(page, 'parcours-carte');
  // Taken back with one button.
  await page.goto(BASE + '#/moi');
  await page.locator('[data-action="changer-parcours"]').click();
  await page.locator('button[data-path="tout"]').click();
  await page.locator('[data-action="parcours-retour"]').click();
  await page.waitForSelector(`[data-path-now="${finance.id}"]`);
  const chosen = (await events(page)).filter((e) => 'parcours' in e.payload).map((e) => e.payload.parcours);
  check(chosen.join() === [finance.id, 'tout', finance.id].join(), `réglages ${chosen}`, 'changé, puis repris d\'un bouton');
  await context.close();

  // Every path published: the longest list, still readable, the current one in sight without scrolling.
  const all = await device(browser, name, [settings({ objectif_h: 20 })], { alter: (m) => { for (const p of m.parcours) p.publie = true; } });
  await all.page.goto(BASE + '#/moi');
  await all.page.waitForSelector('[data-path-now]');
  await all.page.locator('#qa-path').evaluate((el) => el.scrollIntoView({ block: 'start' }));
  await all.page.locator('[data-action="changer-parcours"]').click();
  const box = await all.page.locator('[data-path-now]').boundingBox();
  check(box.y >= 0 && box.y + box.height < DEVICE[name].viewport.height - 60, 'le choix actuel sort de l\'écran');
  const cut = await all.page.locator('.qa-path-row').evaluateAll((els) => els.filter((e) => [...e.querySelectorAll('span')].some((s) => s.scrollWidth > s.clientWidth + 1 && getComputedStyle(s).display !== 'inline')).map((e) => e.textContent));
  check(cut.length === 0, `lignes coupées : ${cut.join(' | ')}`, `${await all.page.locator('.qa-path-row').count()} lignes, aucune coupée`);
  await shoot(all.page, 'parcours-tous');
  await shoot(all.page, 'parcours-tous-page', true);
  await audit(all.page, 'tous les parcours');
  await all.context.close();

  // A path no longer in the content: said, nothing lost, a way out.
  const lost = await device(browser, name, [settings({ objectif_h: 20, parcours: 'ancien-parcours' })]);
  await lost.page.goto(BASE + '#/');
  await lost.page.waitForSelector('[data-path-lost]');
  await shoot(lost.page, 'parcours-perdu-accueil', true);
  await audit(lost.page, 'accueil, parcours retiré');
  await lost.page.goto(BASE + '#/moi');
  await lost.page.waitForSelector('[data-path-now][data-lost="true"]');
  await lost.page.locator('#qa-path').evaluate((el) => el.scrollIntoView({ block: 'start' }));
  await shoot(lost.page, 'parcours-perdu-moi');
  await audit(lost.page, 'Moi, parcours retiré');
  await lost.page.locator('[data-action="changer-parcours"]').click();
  await lost.page.locator('button[data-path="quant"]').click();
  await lost.page.waitForSelector('[data-path-now="quant"]:not([data-lost])');
  ok('parcours retiré : dit à l\'accueil et dans Moi, un autre se choisit');
  await lost.context.close();

  // The first modules of the path are not written: the place is that of the first lesson, and what waits is said.
  const [m1, m2] = finance.modules;
  const early = await device(browser, name, [settings({ objectif_h: 20, parcours: finance.id })], {
    alter: (m) => { for (const mod of m.modules) if (mod.id === m1) for (const c of mod.chapitres) Object.assign(c, { n_cards: 0 }); },
  });
  await early.page.goto(BASE + '#/');
  await early.page.waitForSelector('.qa-hero');
  await settle(early.page);
  await early.page.goto(BASE + '#/cours/parcours');
  const place = await text(early.page.locator('header[data-path]'));
  const wanted = finance.modules.findIndex((id) => id !== m1 && chapters(module(id)).length > 0) + 1;
  check(place.includes(`Module ${wanted} sur ${finance.modules.length}`), `premier module non rédigé : « ${place} »`, `premier module non rédigé (${m1}) : « Module ${wanted} sur ${finance.modules.length} » (${m2})`);
  await shoot(early.page, 'parcours-debut-non-redige', true);
  await audit(early.page, 'premier module non rédigé');
  await early.context.close();
}

// ---- main ----------------------------------------------------------------------------------------------------

const SCENARIOS = { lecon, entrainement, horsligne, choix };
fs.mkdirSync(path.join(OUT, 'telecharges'), { recursive: true });
const browser = await playwright.chromium.launch();
try {
  for (const [scenario, run] of Object.entries(SCENARIOS)) {
    if (ONLY.length && !ONLY.includes(scenario)) continue;
    for (const name of DEVICES) {
      console.log(`\n${scenario} · ${name}`);
      shotDir = `${scenario}-${name}`;
      shot = 0;
      const from = Date.now();
      try {
        await run(browser, name);
      } catch (error) {
        fail(`${scenario} · ${name} : ${error.message.split('\n').slice(0, 3).join(' ')}`);
      }
      console.log(`  ${Math.round((Date.now() - from) / 1000)} s`);
    }
  }
} finally {
  await browser.close();
}
console.log(`\n${audited} écran(s) vérifiés par axe-core ; captures dans ${OUT}`);
if (failures.length) {
  console.log(`${failures.length} échec(s) :`);
  for (const f of [...new Set(failures)]) console.log('  - ' + f);
  process.exitCode = 1;
} else console.log('Aucun échec.');
