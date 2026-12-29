#!/usr/bin/env node
// The « manipuler » card in a real browser (Playwright, Chromium), on three test chapters made of such cards
// (e2e/fixture_manipuler.py: the figures of motion, those of functions and chance, those of calculus and linear algebra).
//
//   phone-light    390 × 844, touch: a slider moved with the finger, « Lancer », « Pause », an arrow pulled,
//                  a wrong answer then a right one, a hidden value, the lesson resumed after a reload, the
//                  events written; the next day, the review asks the same question without the figure.
//   desktop-dark   1 280 × 800: the same sliders with the keyboard, wrong twice (the solution), then the end.
//   etroit         360 × 740, light: every card at the opening and with extreme settings: nothing overflows,
//                  text of 12 px at least, targets of 44 px at least, no jump of the page.
//   sobre          reduced motion: « Lancer » shows the end at once; then a chapter rewritten since the
//                  student's answers (edition of the cards): nothing is marked as done, « Chapitre réécrit ».
//   maths-phone    fonction, loi and frequence with a finger: the curve that stops at x, values hidden then
//                  shown, « Lancer » on repetitions, the same draws after « Rejouer ».
//   maths-desktop  the same with the keyboard, dark.
//   maths-etroit   360 × 740: every one of these cards at its opening and with extreme settings.
//   maths-sobre    reduced motion: « Lancer » shows the last repetition at once.
//   analyse-phone    secante, limite, combinaison and matrice with a finger, and their questions typed in every form of
//                    answer: a limit with one tap, a line, a vector, a matrix in its grid, an interval, an expression.
//   analyse-desktop  the same with the keyboard, dark.
//   analyse-etroit   360 × 740: every one of these cards at its opening and with extreme settings.
//
//   cd app && npm run build
//   node e2e/manipuler.mjs [--only phone-light,desktop-dark,etroit,sobre,maths-phone,maths-desktop,…]
//                          [--dist <dossier construit>] [--content <contenu d'essai compilé>] [--port 4640]
//                          [--out <dossier des captures>] [--axe <axe.min.js>]
//
// The two other contents are compiled beside the first one, in <contenu d'essai>-maths and <contenu d'essai>-analyse.
//
// The script serves the build itself, with the test content in place of content/. Exit code 1 when a check fails.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import {
  VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, clickPrimary, settle, answerQuestion, waitForChange,
  currentCard, watchConsole, waitTrue, hasDatabase,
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
const ROOT = path.resolve(APP, '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const PORT = Number(arg('port', '4640'));
const BASE = `http://localhost:${PORT}/`;
const DIST = path.resolve(arg('dist', path.join(APP, 'dist')));
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'manipuler')));
const CONTENT = path.resolve(arg('content', path.join(APP, 'test-results', 'manipuler-contenu')));
let served = CONTENT;                                  // the content of the run
const ONLY = arg('only', '').split(',').filter(Boolean);
const AXE = arg('axe', '');
const CHAPTER = 'PHYS-101.C1';
const MONDAY = new Date('2027-01-04T18:00:00+01:00');
const TUESDAY = new Date('2027-01-05T18:00:00+01:00');

function ok(message) { console.log('  ok     ' + message); }
function check(condition, message, detail = '') { if (condition) ok(message); else fail(`${message}${detail ? ` : ${detail}` : ''}`); }

// ---- server ---------------------------------------------------------------------------------------------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.png': 'image/png',
  '.webmanifest': 'application/manifest+json',
};
function serve() {
  const server = http.createServer((req, res) => {
    let rel = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    if (rel.endsWith('/')) rel += 'index.html';
    const [root, name] = rel.startsWith('/content/') ? [served, rel.slice('/content/'.length)] : [DIST, rel];
    const file = path.join(root, name);
    if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] ?? 'application/octet-stream', 'Cache-Control': 'no-store' });
    res.end(fs.readFileSync(file));
  });
  return new Promise((resolve) => server.listen(PORT, () => resolve(server)));
}

// ---- the app --------------------------------------------------------------------------------------------

function shooter(page, prefix) {
  let n = 0;
  return async (what, full = false) => {
    n += 1;
    await page.screenshot({ path: path.join(OUT, `${prefix}-${String(n).padStart(2, '0')}-${what}.png`), fullPage: full });
  };
}

async function open(browser, options, where, time) {
  const context = await browser.newContext({ locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block', ...options });
  const page = await context.newPage();
  watchConsole(page, where);
  if (time) await page.clock.install({ time });
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');
  await page.locator('.qa-goal', { hasText: '20 h' }).click();
  await page.waitForSelector('.qa-hero');
  await waitTrue(page, hasDatabase);
  return { context, page };
}

async function inDb(page, work, value) {
  return page.evaluate(async ([source, input]) => {
    const request = indexedDB.open('quant-academy-v2');
    const db = await new Promise((resolve, reject) => { request.onsuccess = () => resolve(request.result); request.onerror = reject; });
    try {
      // eslint-disable-next-line no-new-func
      return await new Function('db', 'input', `return (${source})(db, input);`)(db, input);
    } finally { db.close(); }
  }, [work.toString(), value]);
}

const events = (page) => inDb(page, (db) => new Promise((resolve) => {
  const r = db.transaction('events').objectStore('events').getAll();
  r.onsuccess = () => resolve(r.result);
}));

/** Opens the lesson on a card, as if the student had left it there. */
async function goTo(page, card) {
  await inDb(page, (db, [chapter, key]) => new Promise((resolve) => {
    const tx = db.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: `pos:${chapter}`, value: { key, section: 0, index: 0, sections: 1, cards: 1, section_title: '', ts: '', edition: 1 } });
    tx.oncomplete = () => resolve(true);
  }), [CHAPTER, card.id]);
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero');
  await page.goto(BASE + `#/lecon/${CHAPTER}`);
  await page.waitForSelector(`article[data-card="${card.id}"] .qm-svg`);
  await settle(page);
}

const row = (page, name) => page.locator(`.qm-slider[data-grandeur="${name}"]`);
const valueOf = async (page, name) => (await row(page, name).locator('.qm-slider-value').textContent())?.replace(/\s/g, ' ');
/** What is written for a value, in a tile or in the bubble; nothing when the question asks for it and is not answered yet. */
const written = async (page, id) => {
  const at = page.locator(`.qm [data-valeur="${id}"]`).first();
  return await at.count() ? (await at.textContent())?.replace(/\s/g, ' ').trim() : null;
};

/** Centre of the thumb when the slider is at `value`, in the page. */
async function thumbAt(page, name, value) {
  return row(page, name).locator('input').evaluate((input, v) => {
    const r = input.getBoundingClientRect();
    const share = (v - Number(input.min)) / (Number(input.max) - Number(input.min));
    return { x: r.left + 22 + share * (r.width - 44), y: r.top + r.height / 2 };
  }, value);
}

async function drag(page, from, to, touch) {
  if (!touch) {
    await page.mouse.move(from.x, from.y);
    await page.mouse.down();
    await page.mouse.move((from.x + to.x) / 2, (from.y + to.y) / 2, { steps: 6 });
    await page.mouse.move(to.x, to.y, { steps: 6 });
    await page.mouse.up();
    return;
  }
  const cdp = await page.context().newCDPSession(page);
  const point = (k) => [{ x: from.x + ((to.x - from.x) * k) / 10, y: from.y + ((to.y - from.y) * k) / 10 }];
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: point(0) });
  for (let k = 1; k <= 10; k += 1) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: point(k) });
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await cdp.detach();
}

/** Sets a slider as a person does: finger, or keyboard (Tab order, arrows, Home). */
async function setSlider(page, name, value, touch) {
  const input = row(page, name).locator('input');
  await input.scrollIntoViewIfNeeded();
  if (touch) {
    const now = Number(await input.inputValue());
    await row(page, name).evaluate((el) => el.scrollIntoView({ block: 'center' }));
    await drag(page, await thumbAt(page, name, now), await thumbAt(page, name, value), true);
  } else {
    await input.focus();
    await page.keyboard.press('Home');
    const { min, step } = await input.evaluate((el) => ({ min: Number(el.min), step: Number(el.step) }));
    for (let k = Math.round((value - min) / step); k > 0; k -= 1) await page.keyboard.press('ArrowRight');
  }
  await page.waitForTimeout(80);
  const got = Number(await input.inputValue());
  if (Math.abs(got - value) > 1e-9) fail(`curseur ${name} : ${got} au lieu de ${value} (${touch ? 'au doigt' : 'au clavier'})`);
}

/** Sets a slider given as a list of positions (`crans`) on one of them. */
async function setStep(page, card, name, value, touch) {
  const { crans } = card.manip.curseurs.find((s) => s.nom === name);
  await setSlider(page, name, crans.indexOf(value), touch);
}

/** Sizes of what is on the screen: targets, text, position of the button. */
async function measure(page, where) {
  const m = await page.evaluate(() => {
    const small = [];
    for (const el of document.querySelectorAll('.qm button, .qm input, .qm .qm-hit')) {
      const r = el.getBoundingClientRect();
      if (r.width < 43.5 || r.height < 43.5) small.push(`${el.getAttribute('class')} ${Math.round(r.width)}×${Math.round(r.height)}`);
    }
    const tiny = [];
    const outside = [];
    const figure = document.querySelector('.qm-svg').getBoundingClientRect();
    for (const el of document.querySelectorAll('.qm text, .qm dt, .qm dd, .qm th, .qm td, .qm label, .qm button, .qm p')) {
      if (el.classList.contains('sr-only')) continue;
      const size = parseFloat(getComputedStyle(el).fontSize);
      if (size < 12) tiny.push(`${el.textContent} ${size}px`);
      if (el.tagName !== 'text') continue;
      const r = el.getBoundingClientRect();
      if (r.left < figure.left - 1 || r.right > figure.right + 1 || r.top < figure.top - 1 || r.bottom > figure.bottom + 1) outside.push(`« ${el.textContent} »`);
    }
    // Two labels of the figure on top of each other.
    const boxes = [...document.querySelectorAll('.qm-svg text:not([data-sous])')].map((el) => [el.textContent, el.getBoundingClientRect()]);
    const over = [];
    boxes.forEach(([a, p], i) => boxes.slice(i + 1).forEach(([b, q]) => {
      const w = Math.min(p.right, q.right) - Math.max(p.left, q.left);
      const h = Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top);
      if (w > 1.5 && h > 5) over.push(`« ${a} » et « ${b} »`);
    }));
    const cut = [...document.querySelectorAll('.qm-slider-name, .qm-panel dd, .qm-table td, .qm-linear dd, .qm-linear dt')]
      .filter((el) => el.scrollWidth > el.clientWidth + 1).map((el) => el.textContent);
    const card = document.querySelector('.qm').getBoundingClientRect();
    const beyond = [...document.querySelectorAll('.qm dt, .qm dd, .qm th, .qm td, .qm p:not(.sr-only), .qm-formula, .qm-matrix')]
      .filter((el) => el.getBoundingClientRect().right > card.right + 1).map((el) => el.textContent);
    const button = [...document.querySelectorAll('[data-primary="true"], .qa-confiance button')].at(-1).getBoundingClientRect();
    return { small, tiny, outside, over, cut, beyond, visible: button.top >= 0 && button.bottom <= innerHeight + 1,
      block: Math.round(document.querySelector('.qm').getBoundingClientRect().height), window: innerHeight };
  });
  for (const [what, list] of [['cible de moins de 44 px', m.small], ['texte de moins de 12 px', m.tiny], ['texte hors de la figure', m.outside],
    ['textes superposés', m.over], ['texte coupé', m.cut], ['texte hors de la carte', m.beyond]]) if (list.length) fail(`${where} : ${what} (${list.slice(0, 4).join(', ')})`);
  if (!m.visible) fail(`${where} : le bouton principal n'est pas à l'écran`);
  await checkOverflow(page, where);
  return m;
}

async function axe(page, where) {
  if (!AXE) return;
  await page.addScriptTag({ path: AXE });
  const found = await page.evaluate(async () => (await window.axe.run(document, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'],
  })).violations.map((v) => `${v.id} (${v.impact}) ${v.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')}`));
  for (const v of found) fail(`${where} : accessibilité ${v}`);
}

const top = (page) => page.locator('.qa-manip-question').evaluate((el) => Math.round(el.getBoundingClientRect().top + scrollY));

async function next(page, chapter) {
  const before = await currentCard(page);
  await clickPrimary(page, ['Continuer']);
  await waitForChange(page, before);
  await settle(page);
  return chapter;
}

// ---- the lesson ------------------------------------------------------------------------------------------

async function lesson(browser, chapter, name, scheme) {
  const where = `${name}-${scheme}`;
  const touch = name === 'phone';
  console.log(`\n${where} : ${touch ? 'curseurs au doigt' : 'curseurs au clavier'}`);
  const { context, page } = await open(browser, { ...VIEWPORTS[name], colorScheme: scheme }, where, MONDAY);
  const shoot = shooter(page, where);
  const cards = chapter.sections[0].cards;
  const [one, two, arrows, takeoff, fall] = cards.filter((card) => card.kind === 'manipuler');
  const q = (card) => chapter.questions[card.ref];
  await page.goto(BASE + `#/lecon/${CHAPTER}`);
  await page.waitForSelector(`article[data-card="${one.id}"] .qm-svg`);
  await settle(page);

  // 1. position: the speed, then « Lancer »; wrong, then right (phone), wrong twice (desktop).
  await shoot('position');
  check((await page.locator('article .qa-tag, article [class*="tag"]').first().textContent())?.trim() === 'Manipule', 'étiquette « Manipule »');
  check(await page.evaluate(() => !document.activeElement?.matches('input.qa-input')), 'le clavier du téléphone ne s\'ouvre pas à l\'arrivée');
  const place = await top(page);
  const described = await page.locator('.qm-svg').getAttribute('aria-label');
  await setSlider(page, 'v', 3, touch);
  check(await valueOf(page, 'v') === '3,0 m/s', 'la valeur du curseur s\'écrit avec une virgule', await valueOf(page, 'v'));
  check(await row(page, 'v').locator('input').getAttribute('aria-valuetext') === '3,0\u00a0m/s', 'un lecteur d\'écran lit « 3,0 m/s »');
  check(await page.locator('.qm-svg').getAttribute('aria-label') !== described, 'la description de la figure suit le réglage');
  await setSlider(page, 't', 8, touch);
  check(await written(page, 'x') === '14 m', 'position à 8 s : 14 m', await written(page, 'x'));
  check(await top(page) === place, 'aucun saut : la question n\'a pas bougé');
  await page.clock.runFor(900);
  check(/position x : 14/.test((await page.locator('.qm [aria-live]').textContent()) ?? ''), 'les valeurs sont annoncées une fois le curseur posé');
  await measure(page, `${where} position`);
  await shoot('position-reglee');
  await axe(page, `${where} position`);
  if (touch) await scrollFromSlider(page, 'v');
  // « Lancer »: from 8 s to the end, then again from the start, stopped on the way.
  const play = page.locator('.qm-play');
  await play.click();
  await page.clock.runFor(2500);
  check((await play.textContent())?.trim() === 'Rejouer' && await valueOf(page, 't') === '10,0 s', '« Lancer » mène à la fin, puis propose « Rejouer »', await valueOf(page, 't'));
  await play.click();
  await page.clock.runFor(1300);
  check((await play.textContent())?.trim() === 'Pause', '« Pause » pendant le mouvement');
  await shoot('position-en-mouvement');
  await play.click();
  const paused = Number(await row(page, 't').locator('input').inputValue());
  check(paused > 0 && paused < 10 && Number.isInteger(paused * 2), 'la pause s\'arrête sur un cran', String(paused));
  await answerQuestion(page, q(one), touch ? 'wrong-right' : 'wrong-wrong', shoot, 'position');
  await setSlider(page, 'v', 5, touch);
  check(await valueOf(page, 'v') === '5,0 m/s', 'les curseurs restent libres après la réponse');
  // Right: a short explanation is in the green panel, a long one stays on the card.
  if (touch) check(await page.locator('.qa-after', { hasText: 'Ce que montre la figure' }).count() + await page.locator('.qa-sheet[data-tone="ok"] .qa-sheet-body').count() === 1, 'explication après la réponse, dite une fois');
  await auditText(page, `${where} position`);
  await next(page, chapter);

  // 2. two mobiles: only the time.
  await setSlider(page, 't', 4, touch);
  check(await written(page, 'x') === '32 km' && await written(page, 'xb') === '32 km', 'le rover rejoint le cargo : 32 km tous les deux');
  await measure(page, `${where} deux mobiles`);
  await shoot('deux-mobiles');
  await answerQuestion(page, q(two), 'right', shoot, 'deux-mobiles');
  await next(page, chapter);

  // 3. vectors: a reload keeps the place and restarts the figure; then the arrow itself is pulled.
  await setSlider(page, 'ax', 2, touch);
  await page.waitForTimeout(200);
  await page.reload();
  await page.waitForSelector('.qm-svg');
  await settle(page);
  check((await currentCard(page)).id === arrows.id, 'après rechargement, la même carte');
  check(await valueOf(page, 'ax') === '1 m/s', 'après rechargement, la figure repart de ses valeurs de départ', await valueOf(page, 'ax'));
  await page.locator('.qm-figure').evaluate((el) => el.scrollIntoView({ block: 'center' }));
  const pull = await page.evaluate(() => {
    const hit = document.querySelector('.qm-hit').getBoundingClientRect();
    const grid = [...document.querySelectorAll('.qm-tick')].filter((el) => el.getAttribute('text-anchor') === 'middle');
    const x = (el) => { const r = el.getBoundingClientRect(); return (r.left + r.right) / 2; };
    const unit = (x(grid.at(-1)) - x(grid[0])) / (Number(grid.at(-1).textContent.replace('−', '-')) - Number(grid[0].textContent.replace('−', '-')));
    return { from: { x: hit.left + hit.width / 2, y: hit.top + hit.height / 2 }, unit };
  });
  await drag(page, pull.from, { x: pull.from.x + 3 * pull.unit, y: pull.from.y - 2 * pull.unit }, touch);
  await page.waitForTimeout(100);
  check(await valueOf(page, 'ax') === '4 m/s' && await valueOf(page, 'ay') === '2 m/s', 'la flèche tirée règle ses deux composantes',
    `${await valueOf(page, 'ax')}, ${await valueOf(page, 'ay')}`);
  check(/\(3.; 4\)/.test((await page.locator('.qm-table').textContent()) ?? ''), 'la somme affichée est (3 ; 4)');
  await measure(page, `${where} vecteurs`);
  await shoot('vecteurs');
  await answerQuestion(page, q(arrows), touch ? 'right' : 'wrong-right', shoot, 'vecteurs');
  await next(page, chapter);

  // 4. acceleration: the value asked for is hidden until the answer, with the area.
  await setSlider(page, 'a', 3, touch);
  await setSlider(page, 't', 6, touch);
  const said = async () => `${await page.locator('.qm').textContent()} ${await page.locator('.qm-svg').getAttribute('aria-label')}`;
  await page.clock.runFor(900);
  check(!/54/.test(await said()) && /\?|^$/.test((await written(page, 'x')) ?? ''), 'la distance demandée est cachée avant la réponse');
  await measure(page, `${where} accélération`);
  await shoot('acceleration');
  await answerQuestion(page, q(takeoff), touch ? 'sure-wrong-right' : 'right', shoot, 'acceleration');
  check(/54 m/.test((await written(page, 'x')) ?? ''), 'elle s\'affiche une fois la question finie', await written(page, 'x'));
  await next(page, chapter);

  // 5. step by step: half the step, half the gap.
  const gap1 = await written(page, 'ecart');
  await setSlider(page, 'dt', 0.5, touch);
  const gap2 = await written(page, 'ecart');
  check(gap1 === 'écart19,62 m' && gap2 === 'écart9,81 m', 'deux fois plus de pas, deux fois moins d\'écart', `${gap1}, ${gap2}`);
  await measure(page, `${where} pas à pas`);
  await shoot('pas-a-pas');
  await axe(page, `${where} pas à pas`);
  await answerQuestion(page, q(fall), 'wrong-right', shoot, 'pas-a-pas');
  await next(page, chapter);

  // The log: each answer says its kind of card and the edition of the chapter; nothing is mastered.
  const all = await events(page);
  const answers = all.filter((e) => e.kind === 'card_answered');
  check(answers.length > 6 && answers.every((e) => e.payload.carte === 'manipuler' && e.payload.edition === 1),
    `${answers.length} réponses écrites avec la carte et l'édition`, JSON.stringify(answers.map((e) => [e.payload.carte, e.payload.edition])));

  if (touch) {
    // The next day: the review asks a question of the notion, alone.
    await page.clock.setSystemTime(TUESDAY);
    await page.goto(BASE + '#/');
    await page.waitForSelector('.qa-hero');
    await page.goto(BASE + '#/revision');
    await page.waitForSelector('article[data-kind="revision"]');
    await settle(page);
    const item = await page.getAttribute('article[data-kind="revision"]', 'data-item');
    check(/\.K\d\d/.test(item ?? '') && await page.locator('.qm, .qa-manip-room').count() === 0, 'en révision, la question vient sans la figure');
    await shoot('revision-sans-figure');
    await auditText(page, `${where} révision`);
  }
  await context.close();
}

/** The page scrolled by a thumb that lands on the slider: the page moves, the setting does not. */
async function scrollFromSlider(page, name) {
  const range = row(page, name).locator('input');
  await range.evaluate((el) => window.scrollBy(0, el.getBoundingClientRect().top - 560));
  // Room under the thumb: a card that nearly fits the screen has little to scroll, or nothing.
  await page.evaluate(() => { const left = document.documentElement.scrollHeight - innerHeight - scrollY; if (left < 150) window.scrollBy(0, left - 150); });
  await page.waitForTimeout(80);
  const box = await range.boundingBox();
  const before = { value: await range.inputValue(), y: await page.evaluate(() => scrollY) };
  const cdp = await page.context().newCDPSession(page);
  const point = (k) => [{ x: box.x + box.width * 0.15 + k * 0.3, y: box.y + box.height / 2 - 12 * k }];
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: point(0) });
  for (let k = 1; k <= 12; k += 1) {
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: point(k) });
    await page.waitForTimeout(16);
  }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await page.waitForTimeout(150);
  await cdp.detach();
  const after = { value: await range.inputValue(), y: await page.evaluate(() => scrollY) };
  const room = await page.evaluate((y) => document.documentElement.scrollHeight - innerHeight - y, before.y);
  check((after.y - before.y > 20 || room < 40) && after.value === before.value, 'faire défiler la page depuis un curseur ne change pas le réglage',
    `${before.value} puis ${after.value}, page défilée de ${Math.round(after.y - before.y)} px`);
  await page.evaluate((y) => window.scrollTo(0, y), before.y);
}

// ---- a narrow phone ----------------------------------------------------------------------------------------

async function narrow(browser, chapter, prefix = 'etroit') {
  console.log(`\n${prefix} : 360 × 740`);
  const { context, page } = await open(browser, { viewport: { width: 360, height: 740 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: 'light' }, 'étroit');
  const shoot = shooter(page, prefix);
  for (const card of chapter.sections[0].cards.filter((c) => c.kind === 'manipuler')) {
    await goTo(page, card);
    const what = [card.manip.modele, card.manip.famille, card.manip.fonction && String(card.id).split('.').at(-1)].filter(Boolean).join('-');
    const place = await top(page);
    const m = await measure(page, `360 px ${what}`);
    check(m.block <= 600, `${what} : figure et curseurs tiennent ensemble à l'écran (${m.block} px)`);
    await page.locator('.qm').evaluate((el) => window.scrollTo(0, el.getBoundingClientRect().top + scrollY - 92));
    await shoot(what);
    // Every corner of the settings: the labels stay inside and apart.
    for (const end of ['min', 'max']) {
      for (const s of card.manip.curseurs) {
        await row(page, s.nom).locator('input').focus();
        await page.keyboard.press(end === 'min' ? 'Home' : 'End');
      }
      await page.waitForTimeout(60);
      await measure(page, `360 px ${what} au ${end === 'min' ? 'minimum' : 'maximum'}`);
      if (await top(page) !== place) fail(`360 px ${what} : la page saute (${place} puis ${await top(page)})`);
    }
    await shoot(`${what}-maximum`);
  }
  await context.close();
}

// ---- reduced motion, and a chapter rewritten --------------------------------------------------------------

async function sober(browser, chapter) {
  console.log('\nsobre : mouvement réduit, puis chapitre réécrit');
  const { context, page } = await open(browser, { ...VIEWPORTS.phone, colorScheme: 'light', reducedMotion: 'reduce' }, 'sobre');
  const shoot = shooter(page, 'sobre');
  const [first] = chapter.sections[0].cards;
  await goTo(page, first);
  await page.locator('.qm-play').click();
  await page.waitForTimeout(60);
  check(await valueOf(page, 't') === '10,0 s', 'mouvement réduit : « Lancer » montre la fin tout de suite', await valueOf(page, 't'));

  // The chapter was converted when the student answered its first two cards; it is at edition 1 today.
  const old = chapter.sections[0].cards.slice(0, 2).map((card, k) => ({
    event_id: `essai-ancienne-edition-${k}`, ts: `2026-12-0${k + 1}T10:00:00.000000Z`, kind: 'card_answered', ref_id: card.ref, schema_v: 3,
    payload: { card_id: card.id, chapter: CHAPTER, kp: card.kp, statut: 'correct', essai: 1, confiance: null, indices: 0, solution: false, carte: 'question', edition: 0, duree_ms: 1000 },
  }));
  await inDb(page, (db, input) => new Promise((resolve) => {
    const tx = db.transaction(['events', 'kv'], 'readwrite');
    tx.objectStore('kv').delete(`pos:${input.chapter}`);
    for (const event of input.old) tx.objectStore('events').put(event);
    tx.oncomplete = () => resolve(true);
  }), { old, chapter: CHAPTER });
  await page.goto(BASE + '#/');
  await page.reload();
  await page.waitForSelector('.qa-hero');
  await settle(page);
  await shoot('chapitre-reecrit');
  check(/Chapitre réécrit/.test((await page.locator('.qa-hero').textContent()) ?? ''), '« Aujourd\'hui » dit que le chapitre a été réécrit');
  await page.goto(BASE + `#/lecon/${CHAPTER}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  check((await currentCard(page)).id === first.id, 'la leçon reprend à la première carte : aucune n\'est déjà faite');
  check((await events(page)).filter((e) => e.event_id.startsWith('essai-')).length === 2, 'les anciennes réponses restent dans le journal');
  await auditText(page, 'chapitre réécrit');
  await context.close();
}

// ---- functions and chance -----------------------------------------------------------------------------------

/** The end of the main curve, in pixels: it stops at the x shown while the question is open. */
const curveEnd = (page) => page.locator('.qm-line[data-tone="a"]').last().evaluate((el) => {
  const box = el.getBoundingClientRect();
  const dot = document.querySelector('.qm-dot[data-tone="a"]')?.getBoundingClientRect();
  return { right: box.right, dot: dot ? (dot.left + dot.right) / 2 : null };
});
/** Everything the figure says: on the screen, in its description, on its sliders and aloud. */
const all = (page) => page.locator('.qm').evaluate((el) => [el.textContent,
  ...[...el.querySelectorAll('[aria-label], [aria-valuetext], [title]')].flatMap((x) => ['aria-label', 'aria-valuetext', 'title'].map((name) => x.getAttribute(name)))]
  .filter(Boolean).join(' ').replace(/[\s\u202f]/g, ' '));

async function mathsLesson(browser, chapter, name, scheme) {
  const where = `maths-${name}`;
  const touch = name === 'phone';
  console.log(`\n${where} : fonctions et hasard, ${touch ? 'au doigt' : 'au clavier'}`);
  const { context, page } = await open(browser, { ...VIEWPORTS[name], colorScheme: scheme }, where, MONDAY);
  const shoot = shooter(page, where);
  const cards = chapter.sections[0].cards.filter((card) => card.kind === 'manipuler');
  const [line, parabola, double, , , call, put, binomial, bet, die, , , wheel] = cards;
  const q = (card) => chapter.questions[card.ref];
  const open1 = async (card) => { await goTo(page, card); await page.clock.runFor(100); };
  /** A value hidden before the answer and written after it. */
  const reveal = async (card, id, secret, shown, what) => {
    await page.clock.runFor(900);
    const text = await all(page);
    check(!secret.test(text) && /\?|^$/.test((await written(page, id)) ?? ''), `${what} : caché avant la réponse`, text.match(secret)?.[0]);
    await measure(page, `${where} ${what}`);
    await shoot(what.replace(/[^a-zé]+/gi, '-'));
    await answerQuestion(page, q(card), 'right', shoot, what.replace(/[^a-zé]+/gi, '-'));
    await page.clock.runFor(900);
    check(shown.test((await written(page, id)) ?? ''), `${what} : écrit une fois la question finie`, await written(page, id));
    await shoot(`${what.replace(/[^a-zé]+/gi, '-')}-apres`);
  };

  await open1(line);
  check(/f\(x\) = x \+ 50/.test(await all(page)), 'l\'expression suit les réglages', (await page.locator('.qm-formulas').textContent()) ?? '');
  await setSlider(page, 'm', -2, touch);
  check(/f\(x\) = −2x \+ 50/.test(await all(page)), 'f(x) = −2x + 50', (await page.locator('.qm-formulas').textContent()) ?? '');
  await setSlider(page, 'x', 25, touch);
  check(await written(page, 'image') === '0 €', 'image de 25 : 0 €', await written(page, 'image'));
  const cut = await curveEnd(page);
  check(Math.abs(cut.right - cut.dot) < 4, 'la courbe s\'arrête au x montré', JSON.stringify(cut));
  if (touch) await scrollFromSlider(page, 'x');
  await reveal(line, 'racines', /racine ?25/, /25/, 'résultat nul');

  await open1(parabola);
  await setSlider(page, 'b', 6, touch);
  await setSlider(page, 'x', 2, touch);
  check(await written(page, 'racines') === 'racines?(à trouver)' || /\?|^$/.test((await written(page, 'racines')) ?? ''), 'une racine pas encore tracée n\'est pas écrite', await written(page, 'racines'));
  await setSlider(page, 'x', 6, touch);
  check(await written(page, 'racines') === 'racines1 et 5', 'une fois tracées, elles le sont', await written(page, 'racines'));
  await reveal(parabola, 'sommet', /\(3/, /\(3 ; 4\)/, 'sommet');

  await open1(double);
  await setSlider(page, 'x', 15, touch);
  check(/2.?078,93/.test((await written(page, 'image')) ?? ''), '1 000 € à 5 % pendant 15 ans : 2 078,93 €', await written(page, 'image'));
  await axe(page, `${where} exponentielle`);
  await reveal(double, 'antecedent', /14,2/, /14,2/, 'doublement');

  await open1(call);
  await setSlider(page, 'prime', 8, touch);
  await setSlider(page, 'x', 120, touch);
  check(await written(page, 'image') === '12 €', 'call : gain de 12 € à 120 €', await written(page, 'image'));
  await reveal(call, 'seuil', /108/, /108 €/, 'seuil du call');

  await open1(put);
  await setSlider(page, 'x', 80, touch);
  await reveal(put, 'image', /put ?14/, /14 €/, 'gain du put');

  await open1(binomial);
  check(await written(page, 'esperance') === 'espérance5' && /2,179/.test(await written(page, 'ecart_type')), 'binomiale : espérance 5, écart-type 2,179');
  await setSlider(page, 'seuil', 10, touch);
  check(/≈ 0,0282/.test((await written(page, 'cumul')) ?? ''), 'P(X ≥ 10) ≈ 0,0282', await written(page, 'cumul'));
  check(/P\(X ≥ 10\)/.test(await page.locator('.qm-svg').getAttribute('aria-label')), 'la description nomme les bâtons colorés');
  await measure(page, `${where} binomiale`);
  await shoot('binomiale');
  await axe(page, `${where} binomiale`);

  await open1(bet);
  await setSlider(page, 'mise', 2.5, touch);
  check(await written(page, 'esperance') === 'espérance0 €', 'mise de 2,50 € : espérance nulle', await written(page, 'esperance'));
  await measure(page, `${where} pari`);
  await shoot('loi-finie');

  await open1(die);
  const play = page.locator('.qm-play');
  await play.click();
  await page.clock.runFor(1500);
  check((await play.textContent())?.trim() === 'Pause', 'le dé se lance tout seul');
  await shoot('de-en-cours');
  await play.click();
  const paused = Number(await row(page, 'n').locator('input').inputValue());
  check(paused > 0 && paused < 600 && paused % 10 === 0, 'la pause s\'arrête sur un cran', String(paused));
  await play.click();
  await page.clock.runFor(5000);
  const first = await written(page, 'effectif');
  check(await valueOf(page, 'n') === '600' && (await play.textContent())?.trim() === 'Rejouer', '600 lancers à la fin', await valueOf(page, 'n'));
  await play.click();
  await page.clock.runFor(5000);
  check(await written(page, 'effectif') === first, 'rejouer donne les mêmes résultats', `${first} puis ${await written(page, 'effectif')}`);
  await reveal(die, 'probabilite', /probabilité ?≈ ?0,167/, /0,167/, 'fréquence du six');

  await open1(wheel);
  await setSlider(page, 'n', 2000, touch);
  await reveal(wheel, 'esperance', /0,027/, /−0,027 €/, 'roulette');
  await auditText(page, `${where} roulette`);
  await context.close();
}

async function mathsSober(browser, chapter) {
  console.log('\nmaths-sobre : mouvement réduit');
  const { context, page } = await open(browser, { ...VIEWPORTS.phone, colorScheme: 'dark', reducedMotion: 'reduce' }, 'maths-sobre');
  const shoot = shooter(page, 'maths-sobre');
  const coin = chapter.sections[0].cards.find((card) => card.manip?.famille === 'piece');
  await goTo(page, coin);
  await shoot('piece-debut');
  await page.locator('.qm-play').click();
  await page.waitForTimeout(80);
  check(await valueOf(page, 'n') === '200', 'mouvement réduit : les 200 lancers tout de suite', await valueOf(page, 'n'));
  await measure(page, 'maths-sobre pièce');
  await shoot('piece-fin');
  await context.close();
}

// ---- calculus and linear algebra ------------------------------------------------------------------------------

async function analyseLesson(browser, chapter, name, scheme) {
  const where = `analyse-${name}`;
  const touch = name === 'phone';
  console.log(`\n${where} : limites, dérivées, vecteurs et matrices, ${touch ? 'au doigt' : 'au clavier'}`);
  const { context, page } = await open(browser, { ...VIEWPORTS[name], colorScheme: scheme }, where, MONDAY);
  const shoot = shooter(page, where);
  const [tangent, affine, steep, flat, sequence, swing, hole, far, reach, away, columns, crush] = chapter.sections[0].cards.filter((card) => card.kind === 'manipuler');
  const go = async (card) => { await goTo(page, card); await page.clock.runFor(100); };
  const says = async (id, wanted, what) => { const got = await written(page, id); check(wanted.test(got ?? ''), what, got); };
  const read = async (wanted, what) => {
    await page.waitForFunction((source) => new RegExp(source).test(document.querySelector('.qa-lu')?.textContent ?? ''), wanted.source, { timeout: 5000 }).catch(() => {});
    const text = (await page.locator('.qa-lu').first().textContent()) ?? '';
    check(wanted.test(text), what, text);
  };
  /** The card once set: measured, seen, answered in its own form, then seen again. */
  const answer = async (card, what, plan = 'right') => {
    await page.clock.runFor(900);
    await measure(page, `${where} ${what}`);
    await page.locator('.qm').evaluate((el) => window.scrollTo(0, el.getBoundingClientRect().top + scrollY - 92));
    await shoot(what);
    await answerQuestion(page, chapter.questions[card.ref], plan, shoot, what);
    await page.clock.runFor(900);
    await auditText(page, `${where} ${what}`);
  };

  // secante: h gets smaller, the derivative is written nowhere before the answer.
  await go(tangent);
  await setStep(page, tangent, 'h', -0.5, touch);
  await says('taux', /1,5$/, 'taux d\'accroissement pour h = −0,5 : 1,5');
  await setStep(page, tangent, 'h', 0.001, touch);
  check(await valueOf(page, 'h') === '0,001', 'h s\'écrit 0,001', await valueOf(page, 'h'));
  await says('taux', /2,001$/, 'taux d\'accroissement pour h = 0,001 : 2,001');
  await page.clock.runFor(900);
  check(!/tangente/.test(await all(page)) && /\?|^$/.test((await written(page, 'derivee')) ?? ''), 'la tangente et le nombre dérivé sont cachés avant la réponse');
  await axe(page, `${where} sécante`);
  await answer(tangent, 'secante', touch ? 'wrong-right' : 'right');
  await says('derivee', /2$/, 'le nombre dérivé est écrit après la réponse');
  check(/tangente/.test(await all(page)), 'la tangente est tracée après la réponse');

  await go(affine);
  await says('erreur', /commise1$/, 'erreur pour h = 1 : 1');
  await setStep(page, affine, 'h', 0.1, touch);
  await says('erreur', /0,01$/, 'erreur pour h = 0,1 : 0,01');
  await setStep(page, affine, 'h', 0.001, touch);
  await says('erreur', /1 × 10⁻⁶$/, 'erreur pour h = 0,001 : une puissance de dix');
  await setStep(page, affine, 'h', 1, touch);
  await answer(affine, 'approximation-affine', touch ? 'right' : 'invalid-right');

  await go(steep);
  await setStep(page, steep, 'h', 0.0001, touch);
  await says('taux', /100$/, 'racine carrée en 0 : taux 100 pour h = 0,0001');
  if (touch) {
    await page.locator('.qa-limitkeys button', { hasText: '+∞' }).tap();
    check(await page.locator('.qa-input').inputValue() === '+inf', 'un appui écrit +inf');
    await read(/∞/, '« Lu comme » montre le signe de l\'infini');
    await shoot('touches-de-limite');
    await page.locator('.qa-limitkeys button', { hasText: '+∞' }).tap();
    check(await page.locator('.qa-input').inputValue() === '', 'un second appui l\'efface');
  }
  await answer(steep, 'tangente-verticale', 'wrong-right');
  await says('derivee', /n'existe pas$/, 'pas de nombre dérivé en 0');

  await go(flat);
  await setSlider(page, 'a', 2, touch);
  await setStep(page, flat, 'h', 0.01, touch);
  await answer(flat, 'pente-nulle');

  // limite: the band, the rank, the term that leaves.
  await go(sequence);
  await setStep(page, sequence, 'epsilon', 0.1, touch);
  await setSlider(page, 'rang', 9, touch);
  await says('sortie', /n = 9$/, 'à partir de 9, le terme de rang 9 sort encore de la bande');
  await shoot('suite-un-terme-sort');
  if (touch) await row(page, 'rang').locator('.qm-step').last().tap();
  else await page.keyboard.press('ArrowRight');
  await page.waitForTimeout(80);
  await says('sortie', /aucun jusqu'à n = 40$/, 'à partir de 10, plus aucun terme ne sort');
  await axe(page, `${where} suite`);
  await answer(sequence, 'suite', 'wrong-right');

  await go(swing);
  await setSlider(page, 'limite', 0, touch);
  await setSlider(page, 'rang', 20, touch);
  await says('sortie', /n = 20$/, 'autour de 0, un terme sort encore au rang 20');
  await answer(swing, 'sans-limite');

  await go(hole);
  await setStep(page, hole, 'epsilon', 0.2, touch);
  await setSlider(page, 'delta', 0.3, touch);
  await says('sortie', /x = 1,3 \(image 2,3\)$/, 'un x à moins de δ dont l\'image sort de la bande');
  await shoot('fonction-un-point-sort');
  await setSlider(page, 'delta', 0.2, touch);
  await says('sortie', /aucun$/, 'δ = 0,2 : plus rien ne sort');
  await answer(hole, 'limite-en-un-point', touch ? 'wrong-right' : 'right');

  await go(far);
  await setSlider(page, 'rang', 3, touch);
  await says('sortie', /x ≈ /, 'la courbe quitte encore la bande après A = 3');
  await answer(far, 'limite-a-l-infini');

  // combinaison: the target, then two aligned vectors.
  await go(reach);
  await setSlider(page, 'a', 2, touch);
  await setSlider(page, 'b', 3, touch);
  await says('somme', /\(1 ; 8\)$/, '2u + 3v = (1 ; 8)');
  await shoot('combinaison-en-chemin');
  await setSlider(page, 'a', 3, touch);
  await setSlider(page, 'b', 2, touch);
  await says('ecart', /^0, cible atteinte$/, 'la cible est atteinte');
  check(await page.locator('.qm-target[data-reached]').count() === 1, 'la cible le montre');
  await axe(page, `${where} combinaison`);
  await answer(reach, 'combinaison', touch ? 'wrong-right' : 'right');

  await go(away);
  await setSlider(page, 'a', 4, touch);
  check(await page.locator('.qm-reach').count() === 0, 'la droite de tous les résultats n\'est pas tracée avant la réponse');
  await answer(away, 'cible-hors-d-atteinte');
  check(await page.locator('.qm-reach').count() === 1, 'elle l\'est après');

  // matrice: the four numbers, the arrows pulled, the grid of the answer.
  await go(columns);
  await setSlider(page, 'a', 2, touch);
  await setSlider(page, 'c', 1, touch);
  await says('image_1', /\(2 ; 1\)$/, 'image de e₁ : (2 ; 1)');
  check(!/aire/.test(await all(page)), 'sans=aire : la figure ne parle pas d\'aire');
  const pull = await page.evaluate(() => {
    const hit = [...document.querySelectorAll('.qm-hit')].at(-1).getBoundingClientRect();
    const grid = [...document.querySelectorAll('.qm-tick')].filter((el) => el.getAttribute('text-anchor') === 'middle');
    const x = (el) => { const r = el.getBoundingClientRect(); return (r.left + r.right) / 2; };
    const n = (el) => Number(el.textContent.replace('−', '-'));
    return { from: { x: hit.left + hit.width / 2, y: hit.top + hit.height / 2 }, unit: (x(grid.at(-1)) - x(grid[0])) / (n(grid.at(-1)) - n(grid[0])) };
  });
  await drag(page, pull.from, { x: pull.from.x - pull.unit, y: pull.from.y }, touch);
  await page.waitForTimeout(100);
  await says('image_2', /\(−1 ; 1\)$/, 'la flèche tirée règle la seconde colonne');
  await axe(page, `${where} matrice`);
  const cell = page.locator('.qa-matrix input');
  check(await cell.count() === 4, 'la réponse se tape dans une grille de 2 lignes et 2 colonnes');
  await cell.nth(0).fill('1,5');
  await cell.nth(0).press('Enter');
  check(await page.evaluate(() => document.activeElement?.getAttribute('data-cell')) === '0-1', 'Entrée passe à la case vide suivante');
  await page.keyboard.type('-2;7;4');
  await page.waitForTimeout(80);
  check((await cell.evaluateAll((list) => list.map((el) => el.value))).join(' | ') === '1,5 | -2 | 7 | 4', 'un point-virgule passe à la case suivante',
    (await cell.evaluateAll((list) => list.map((el) => el.value))).join(' | '));
  await page.keyboard.press('ArrowUp');
  check(await page.evaluate(() => document.activeElement?.getAttribute('data-cell')) === '0-1', 'les flèches se déplacent dans la grille');
  await read(/Lu comme/, 'la matrice est relue à l\'écran');
  await shoot('grille');
  await answer(columns, 'matrice', 'wrong-right');

  await go(crush);
  await setSlider(page, 'd', 0.5, touch);
  await page.clock.runFor(900);
  check(!/aire signée ?0|écrase/.test(await all(page)), 'aire nulle : ni la valeur ni les mots avant la réponse');
  await shoot('plan-ecrase');
  await setSlider(page, 'd', -1, touch);
  await answer(crush, 'matrice-aire');
  await says('aire', /−3$/, 'aire signée après la réponse : −3');
  check(/retourné/.test(await all(page)), 'et le carré est dit retourné');
  await context.close();
}

// ---- main ---------------------------------------------------------------------------------------------------

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  const wanted = (name) => ONLY.length === 0 || ONLY.includes(name);
  const compiled = (folder, ...options) => {
    // A folder compiled before content/fichiers.json existed is compiled again.
    if (!['manifest.json', 'fichiers.json'].every((name) => fs.existsSync(path.join(folder, name)))) {
      execFileSync('python3', [path.join(HERE, 'fixture_manipuler.py'), folder, ...options], { cwd: ROOT, stdio: 'inherit' });
    }
    return readJson(path.join(folder, 'chapters', `${CHAPTER}.json`));
  };
  const names = ['phone-light', 'desktop-dark', 'etroit', 'sobre', 'maths-phone', 'maths-desktop', 'maths-etroit', 'maths-sobre',
    'analyse-phone', 'analyse-desktop', 'analyse-etroit'];
  const chapter = names.some((name) => !/^(?:maths|analyse)/.test(name) && wanted(name)) ? compiled(CONTENT) : null;
  const maths = names.some((name) => name.startsWith('maths') && wanted(name)) ? compiled(`${CONTENT}-maths`, '--maths') : null;
  const analyse = names.some((name) => name.startsWith('analyse') && wanted(name)) ? compiled(`${CONTENT}-analyse`, '--analyse') : null;
  const runs = {
    'phone-light': (browser) => lesson(browser, chapter, 'phone', 'light'),
    'desktop-dark': (browser) => lesson(browser, chapter, 'desktop', 'dark'),
    etroit: (browser) => narrow(browser, chapter),
    sobre: (browser) => sober(browser, chapter),
    'maths-phone': (browser) => mathsLesson(browser, maths, 'phone', 'light'),
    'maths-desktop': (browser) => mathsLesson(browser, maths, 'desktop', 'dark'),
    'maths-etroit': (browser) => narrow(browser, maths, 'maths-etroit'),
    'maths-sobre': (browser) => mathsSober(browser, maths),
    'analyse-phone': (browser) => analyseLesson(browser, analyse, 'phone', 'light'),
    'analyse-desktop': (browser) => analyseLesson(browser, analyse, 'desktop', 'dark'),
    'analyse-etroit': (browser) => narrow(browser, analyse, 'analyse-etroit'),
  };
  const server = await serve();
  const browser = await chromium.launch();
  try {
    for (const [name, run] of Object.entries(runs)) {
      if (!wanted(name)) continue;
      served = name.startsWith('maths') ? `${CONTENT}-maths` : name.startsWith('analyse') ? `${CONTENT}-analyse` : CONTENT;
      await run(browser);
    }
  } finally {
    await browser.close();
    server.close();
  }
  console.log(`\ncaptures dans ${OUT}`);
  if (failures.length) {
    console.log(`${failures.length} échec(s) :`);
    for (const f of [...new Set(failures)]) console.log('  - ' + f);
    process.exitCode = 1;
  } else console.log('Aucun échec.');
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
