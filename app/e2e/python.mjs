#!/usr/bin/env node
// Programs written and run in the app, in a real browser (Playwright, Chromium), docs/quant_academy/V2.md §4.1 and §5.2, on the chapter of
// e2e/fixture_code.py:
//   lecon       a program with a blank: unchanged, a typical mistake (counted), an error of syntax and a loop that never ends (not
//               counted), a call nothing interrupts (the worker is replaced), « Arrêter », then the right one; what the log says; an
//               output asked, lines to order, « prédis la sortie », a file to read, the free try; the solution after two tries
//   garde       the card left in the middle, then the app closed: the program is still there; not once it is over
//   clavier     the keyboard of a phone: the line being typed and the buttons stay above it, the keys of Python, the names
//   entrainement   a program in the exercises, then in the quiz: no verdict before the end, the correction
//   horsligne   one visit with the network, nothing opened; then none: a program never opened is written, checked and run
//   absent      Python has not come: « Plus tard », the lesson goes on, and offers the program again once Python is here; the
//               quiz has no program in the meantime
//   reglage     « Moi »: Python taken away, then back; a slice spoilt on the device is asked again
// Small phone (360 × 740, light), phone (390 × 844, dark) and desktop (1 280 × 800, light).
//
//   node e2e/python.mjs [--only lecon,garde] [--device petit,sombre,bureau] [--port 5470] [--out <dossier des captures>]
//                       [--content <dossier>] [--dist <dossier>] [--no-build] [--axe <axe.min.js>]      (from app/)
//
// The script compiles its content, builds the app with it and serves it: nothing leaves the machine. Exit code 1 when a check fails.

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { VIEWPORTS, failures, fail, readJson, auditText, checkOverflow, settle } from './parcours.mjs';
import { putInOrder } from './gestes.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const PORT = Number(arg('port', '5470'));
const BASE = `http://localhost:${PORT}/`;
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'python')));
const CONTENT = path.resolve(arg('content', path.join(APP, 'test-results', 'python-content')));
const DIST = path.resolve(arg('dist', path.join(APP, 'test-results', 'python-dist')));
const ONLY = arg('only', '').split(',').filter(Boolean);
const DEVICES = arg('device', 'petit,sombre,bureau').split(',');
const AXE = arg('axe', '');
const CH = 'INFO-101.C1';
const DEVICE = {
  petit: { ...VIEWPORTS.phone, viewport: { width: 360, height: 740 }, colorScheme: 'light' },
  sombre: { ...VIEWPORTS.phone, colorScheme: 'dark' },
  bureau: { ...VIEWPORTS.desktop, colorScheme: 'light' },
};

const ok = (text) => console.log(`  ok     ${text}`);
const check = (good, text, seen = '') => { (good ? ok(text) : fail(`${text}${seen === '' ? '' : ` : ${seen}`}`)); return good; };
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const flat = (words) => (words ?? '').replace(/[\s\u00a0\u202f]+/g, ' ').trim();

// ---- the site ----------------------------------------------------------------------------------------------------------

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.txt': 'text/plain; charset=utf-8',
  '.woff2': 'font/woff2', '.png': 'image/png', '.webmanifest': 'application/manifest+json',
};
/** `rule`: what happens to one file ('cut', '404'), whatever happens to the others; `log`: what was asked. */
const site = { cut: false, rule: null, spoilt: false, log: [] };
const web = http.createServer((req, res) => {
  let rel = decodeURIComponent(new URL(req.url, BASE).pathname).slice(1);
  if (rel === '' || rel.endsWith('/')) rel += 'index.html';
  const mode = site.cut ? 'cut' : site.rule?.(rel);
  site.log.push(rel);
  if (mode === 'cut') { req.socket.destroy(); return; }
  const file = path.join(DIST, rel);
  if (mode === '404' || !file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404).end(); return; }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(rel)] ?? 'application/octet-stream', 'Cache-Control': 'no-cache' }).end(fs.readFileSync(file));
});
const isSlice = (rel) => rel.startsWith('content/moteur/') && rel.endsWith('.bin');

async function build() {
  execFileSync('python3', [path.join(APP, 'e2e', 'fixture_code.py'), CONTENT], { cwd: path.resolve(APP, '..'), stdio: ['ignore', 'ignore', 'inherit'] });
  const folder = path.join(APP, 'test-results', 'python-public');
  fs.rmSync(folder, { recursive: true, force: true });
  fs.mkdirSync(folder, { recursive: true });
  for (const name of fs.readdirSync(path.join(APP, 'public'))) if (name !== 'content' && name !== 'v1') fs.cpSync(path.join(APP, 'public', name), path.join(folder, name), { recursive: true });
  fs.cpSync(CONTENT, path.join(folder, 'content'), { recursive: true });
  const vite = await import('vite');
  await vite.build({ root: APP, configFile: path.join(APP, 'vite.config.ts'), publicDir: folder, logLevel: 'error', build: { outDir: DIST, emptyOutDir: true } });
}

// ---- the device ------------------------------------------------------------------------------------------------------

let browser;
let prefix = '';
let shots = 0;
let audited = 0;

async function device(name, step, { init = null } = {}) {
  Object.assign(site, { cut: false, rule: null, spoilt: false, log: [] });
  [prefix, shots] = [`${step}-${name}`, 0];
  const context = await browser.newContext({ ...DEVICE[name], locale: 'fr-FR', timezoneId: 'Europe/Paris' });
  if (init) await context.addInitScript(init);
  return { name, context, page: await tab(context, name), touch: DEVICE[name].hasTouch === true };
}
async function tab(context, name) {
  const page = await context.newPage();
  page.on('console', (m) => {
    if (m.type() !== 'error' && m.type() !== 'warning') return;
    if (/Failed to load resource|ERR_/.test(m.text())) return;                     // the network this script breaks, seen by the browser
    if (site.spoilt && /wasm instantiation failed|fichier incomplet/.test(m.text())) return;
    fail(`${name} : console ${m.type()} « ${m.text().slice(0, 300)} »`);
  });
  page.on('pageerror', (e) => fail(`${name} : erreur JavaScript « ${e.message} »`));
  return page;
}
async function shoot(page, what, fullPage = false) {
  await settle(page);
  shots += 1;
  await page.screenshot({ path: path.join(OUT, `${prefix}-${String(shots).padStart(2, '0')}-${what}.png`), fullPage });
}
async function audit(page, where) {
  await auditText(page, where);
  await checkOverflow(page, where);
  const small = await page.evaluate(() => [...document.querySelectorAll('.qa-stage button, .qa-stage summary, .qa-stage .qa-switch-row')]
    .map((el) => ({ el, r: el.getBoundingClientRect() })).filter(({ el, r }) => r.height > 0 && r.height < (el.closest('.qa-codekeys') ? 37.5 : 43.5) && !el.closest('.qa-icon-btn, .qa-back, .qa-seg-control, .qa-known, .qa-knownbar'))
    .map(({ el, r }) => `« ${(el.textContent || '').trim().slice(0, 30)} » ${Math.round(r.height)} px`));
  for (const s of small) fail(`${where} : cible trop petite, ${s}`);
  // The two layers of the editor say the same thing at the same place.
  const layers = await page.evaluate(() => [...document.querySelectorAll('.qa-editor-page')].map((one) => {
    const [pre, area] = [one.querySelector('pre'), one.querySelector('textarea')];
    const [a, b] = [pre.getBoundingClientRect(), area.getBoundingClientRect()];
    const [p, t] = [getComputedStyle(pre), getComputedStyle(area)];
    const same = ['fontSize', 'lineHeight', 'fontFamily', 'letterSpacing', 'paddingTop', 'paddingLeft', 'tabSize'].filter((key) => p[key] !== t[key]);
    const [drawn, typed] = [[...pre.children].map((line) => line.textContent.replace(/[\n\u200b]/g, '')), area.value.split('\n')];
    return { same, text: drawn.length === typed.length && drawn.every((line, k) => line.trimEnd() === typed[k].trimEnd()), place: Math.abs(a.left - b.left) + Math.abs(a.top - b.top), scroll: area.scrollWidth - area.clientWidth };
  }));
  for (const one of layers) if (one.same.length || !one.text || one.place > 0.5 || one.scroll > 0) fail(`${where} : le texte coloré n'est pas sous le texte tapé (${JSON.stringify(one)})`);
  if (!AXE) return;
  if (!(await page.evaluate(() => typeof window.axe !== 'undefined'))) await page.addScriptTag({ path: path.resolve(AXE) });
  const found = await page.evaluate(async () => (await window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'] }))
    .violations.map((v) => `${v.id} : ${v.nodes.slice(0, 3).map((n) => `${n.target.join(' ')} (${(n.any[0]?.message ?? '').slice(0, 120)})`).join(' | ')}`));
  audited += 1;
  for (const v of found) fail(`${where} : accessibilité, ${v}`);
}

const events = (page) => page.evaluate(async () => {
  const open = indexedDB.open('quant-academy-v2');
  await new Promise((resolve) => { open.onsuccess = resolve; });
  const all = await new Promise((resolve) => { const r = open.result.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
  open.result.close();
  return all.sort((a, b) => (a.ts < b.ts ? -1 : 1));
});
const drafts = (page) => page.evaluate(async () => {
  const open = indexedDB.open('quant-academy-v2');
  await new Promise((resolve) => { open.onsuccess = resolve; });
  const all = await new Promise((resolve) => { const r = open.result.transaction('kv').objectStore('kv').getAllKeys(); r.onsuccess = () => resolve(r.result); });
  open.result.close();
  return all.filter((key) => String(key).startsWith('code:'));
});

// ---- a program ----------------------------------------------------------------------------------------------------------

const area = (page) => page.locator('.qa-program .qa-editor textarea');
const bar = (page, name) => page.locator('.qa-actionbar').getByRole('button', { name, exact: true });
const press = (it, name) => (it.touch ? bar(it.page, name).tap() : bar(it.page, name).click());
const state = (page) => page.locator('.qa-program').first().getAttribute('data-python');
const ready = (page, ms = 60_000) => page.waitForSelector('.qa-program[data-python="ici"]', { timeout: ms });
async function write(page, change) {
  const text = typeof change === 'string' ? change : change(await area(page).inputValue());
  await area(page).fill(text);
  return text;
}
/** What a check says: its state, the sheet, the line marked, the ticks. */
async function verdict(it, expected, ms = 20_000) {
  const { page } = it;
  await press(it, 'Vérifier');
  await page.waitForFunction((want) => document.querySelector('.qa-program')?.getAttribute('data-verdict') === want, expected, { timeout: ms })
    .catch(async () => fail(`verdict « ${expected} » attendu, vu « ${await page.locator('.qa-program').getAttribute('data-verdict')} », ${flat(await page.locator('.qa-stage').innerText()).slice(-300)}`));
  return page.evaluate(() => ({
    sheet: document.querySelector('.qa-sheet')?.innerText ?? '', marked: [...document.querySelectorAll('.qa-editor-numbers [data-marked]')].map((n) => Number(n.textContent)),
    ticks: [...document.querySelectorAll('.qa-tests > li')].map((li) => li.getAttribute('data-ok')), tries: Number(document.querySelector('.qa-program').getAttribute('data-tries')),
    counted: document.querySelector('.qa-sheet')?.innerText.includes('Ça ne compte pas') !== true,
  })).then((said) => ({ ...said, sheet: flat(said.sheet) }));
}
async function next(it) {
  const before = await it.page.locator('article[data-card]').first().getAttribute('data-card').catch(() => null);
  await wait(500);                                                                // a double tap is ignored for that long
  await press(it, 'Continuer');
  await it.page.waitForFunction((was) => (document.querySelector('article[data-card]')?.getAttribute('data-card') ?? null) !== was, before, { timeout: 10_000 });
  await settle(it.page);
}
const TOTAL = (line) => `def total(depenses):\n    somme = 0\n    for d in depenses:\n        ${line}\n    return somme\n`;
const RIGHT = TOTAL('somme = somme + d');

// ---- the steps ----------------------------------------------------------------------------------------------------------

async function lesson(name) {
  const it = await device(name, 'lecon');
  const { page, context } = it;
  await page.goto(`${BASE}#/lecon/${CH}`);
  await ready(page);
  check(await area(page).inputValue() === TOTAL('___'), 'le programme de départ, avec son trou');
  await shoot(page, 'depart');
  await audit(page, 'programme de départ');

  await press(it, 'Vérifier');
  check(flat(await page.locator('.qa-program .qa-notice').innerText()).startsWith('Change d\'abord le programme'), 'le programme du départ n\'est pas vérifié');

  await write(page, TOTAL('somme = d'));
  const trap = await verdict(it, 'faux');
  check(trap.sheet.includes('total([12, 8.5, 30]) donne 30, pas 50.5.') && trap.sheet.includes('Après le tour de 8.5, que contient somme ?'), 'mauvais résultat : ce qu\'il donne, ce qui est demandé, la question du piège', trap.sheet);
  check(trap.ticks[0] === 'false' && trap.tries === 1 && trap.counted, 'mauvais résultat : compté, le test marqué', JSON.stringify(trap));
  await shoot(page, 'mauvais-resultat');
  await audit(page, 'mauvais résultat');
  await press(it, 'Vérifier');
  await page.locator('.qa-sheet', { hasText: 'il ne compte pas deux fois' }).waitFor({ timeout: 10_000 });
  check(await page.locator('.qa-program').getAttribute('data-tries') === '1', 'le même programme ne compte pas deux fois');

  await write(page, TOTAL('somme = somme +'));
  check(await page.locator('.qa-tests > [data-ok]').count() === 0 && await page.locator('.qa-sheet').count() === 0, 'le verdict d\'avant s\'efface dès qu\'on écrit');
  const syntax = await verdict(it, 'erreur');
  check(syntax.sheet.startsWith('Python s\'arrête à la ligne 4') && syntax.sheet.includes('SyntaxError: invalid syntax') && !syntax.counted && syntax.tries === 1 && syntax.marked.join() === '4',
    'erreur de syntaxe : la ligne marquée, une phrase, le message de Python, pas un essai', JSON.stringify(syntax));
  await shoot(page, 'erreur-de-syntaxe');
  await audit(page, 'erreur de syntaxe');

  await write(page, TOTAL('while somme >= 0:\n            somme = somme + 1'));
  const from = Date.now();
  const loop = await verdict(it, 'arret');
  check(loop.sheet.includes('La boucle de la ligne 4 ne s\'arrête pas. Après 200 000 tours, somme vaut') && !loop.counted && loop.marked.join() === '4', `boucle infinie arrêtée en ${Date.now() - from} ms, sa ligne marquée`, loop.sheet);
  await shoot(page, 'boucle-infinie');

  if (name === 'petit') {
    // Nothing of Python is run line by line in there: the page itself replaces the worker, then goes on.
    await write(page, TOTAL('somme = max(range(10**11))'));
    await press(it, 'Vérifier');
    await bar(page, 'Arrêter').waitFor();
    await shoot(page, 'en-cours');
    await press(it, 'Arrêter');
    await bar(page, 'Vérifier').waitFor();
    check(await page.locator('.qa-program').getAttribute('data-verdict') === null, '« Arrêter » arrête, sans verdict');
    const stuck = await verdict(it, 'arret', 40_000);
    check(stuck.sheet.includes('Ce calcul est trop long pour l\'app') && !stuck.counted, 'un calcul que rien n\'interrompt est arrêté', stuck.sheet);
  }

  await write(page, 'print(total([1, 2]))\n');
  await press(it, 'Lancer');
  await page.waitForSelector('.qa-run');
  check(flat(await page.locator('.qa-sheet').innerText()).includes('Python ne connaît pas total'), '« Lancer » dit l\'erreur');
  await write(page, `${RIGHT}print("ici")\n`);
  await press(it, 'Lancer');
  await page.waitForFunction(() => document.querySelector('.qa-run')?.innerText.includes('ici'));
  check(flat(await page.locator('.qa-run').innerText()).includes('total([12, 8.5, 30]) donne 50.5') && await page.locator('.qa-program').getAttribute('data-tries') === '1',
    '« Lancer » montre l\'affichage et ce que donne l\'appel, sans compter', flat(await page.locator('.qa-run').innerText()));
  await shoot(page, 'lancer');
  await audit(page, 'Lancer');

  const right = await verdict(it, 'juste');
  check(right.sheet === 'Juste.' && right.ticks[0] === 'true' && right.tries === 2, 'programme juste', JSON.stringify(right));
  check(await page.locator('.qa-program .qa-code').count() === 1, 'un autre programme juste est montré');
  await shoot(page, 'juste');
  await audit(page, 'programme juste');
  const log = (await events(page)).filter((e) => e.kind === 'card_answered' && e.payload.question_id === `${CH}.K01`).map((e) => [e.payload.statut, e.payload.essai, e.payload.final, e.payload.error_tag]);
  check(JSON.stringify(log) === JSON.stringify([['incorrect', 1, false, 'notion:remplace_au_lieu_d_ajouter'], ['correct', 2, true, null]]), 'le journal : deux essais, et eux seuls', JSON.stringify(log));

  // The free try: nothing is counted.
  await page.locator('[data-action="modifier"]').click();
  await page.locator('.qa-try textarea').fill('for k in range(3):\n    print(k * k)\n');
  await page.locator('.qa-try [data-action="lancer"]').click();
  await page.waitForFunction(() => document.querySelector('.qa-try .qa-run')?.innerText.includes('4'));
  check(/0 1 4/.test(flat(await page.locator('.qa-try .qa-run').innerText())), 'essai libre : ce que Python affiche');
  check((await events(page)).filter((e) => e.kind === 'card_answered').length === 2, 'essai libre : rien au journal');
  await next(it);

  // An output, two wrong tries, the solution.
  await write(page, (text) => text.replace('___', 'vente - achat / achat'));
  const first = await verdict(it, 'faux');
  check(first.sheet.includes('Ton programme affiche 5138.0%, pas 8.0%.') && await page.locator('[data-action="solution"]').count() === 0, 'affichage faux, et pas encore de solution', first.sheet);
  await write(page, (text) => text.replace('vente - achat / achat', '0.08'));
  const hidden = await verdict(it, 'faux');
  check(hidden.sheet.includes('Un test que tu ne voyais pas : avec vente = 60, rendement donne 0.08, pas 0.2371.'), 'un résultat écrit à la main ne passe pas', hidden.sheet);
  await shoot(page, 'test-cache');
  await page.locator('[data-action="solution"]').click();
  await page.waitForSelector('.qa-program .qa-code');
  check(flat(await page.locator('.qa-program .qa-code').innerText()).includes('vente / achat - 1'), 'la solution, après deux essais');
  await shoot(page, 'solution');
  await audit(page, 'solution');
  const left = (await events(page)).filter((e) => e.payload.question_id === `${CH}.K02`).map((e) => [e.kind, e.payload.statut ?? null, e.payload.final ?? null]);
  check(JSON.stringify(left) === JSON.stringify([['card_answered', 'incorrect', false], ['card_answered', 'incorrect', false], ['solution_revealed', null, null], ['card_answered', 'lu', true]]), 'le journal : deux essais, puis la solution lue', JSON.stringify(left));
  await next(it);

  // Lines of a program: another right order is right.
  await shoot(page, 'ordre');
  await audit(page, 'lignes à ranger');
  await putInOrder(page.locator('.qa-stage'), [1, 0, 2, 3], fail);
  await press(it, 'Vérifier');
  await page.waitForSelector('.qa-sheet[data-tone="ok"]');
  ok('lignes dans un autre ordre juste');
  await shoot(page, 'ordre-juste');
  await next(it);

  // What it prints.
  const typed = page.locator('textarea.qa-input-output');
  await typed.fill('10\n12');
  await press(it, 'Vérifier');
  await page.waitForSelector('.qa-sheet[data-tone="retry"]');
  check(flat(await page.locator('.qa-sheet').innerText()).includes('La ligne 1 ne correspond pas'), 'affichage prédit faux : la ligne qui diffère, pas la réponse', flat(await page.locator('.qa-sheet').innerText()));
  await shoot(page, 'sortie-fausse');
  await audit(page, 'prédis la sortie');
  await press(it, 'Réessayer');
  await typed.fill('12\n10');
  await press(it, 'Vérifier');
  await page.waitForSelector('.qa-sheet[data-tone="ok"]');
  check(await page.locator('[data-action="modifier"]').count() === 1, 'affichage prédit juste, puis le programme à modifier');
  await shoot(page, 'sortie-juste');
  await next(it);

  // A file.
  check(flat(await page.locator('.qa-program-file').innerText()).includes('jour,prix lundi,10.5'), 'le fichier est montré');
  await write(page, (text) => text.replace('___', "somme = somme + float(ligne.split(',')[1])"));
  await shoot(page, 'fichier');
  await audit(page, 'fichier à lire');
  check((await verdict(it, 'juste')).sheet === 'Juste.', 'programme qui lit un fichier');
  await context.close();
}

async function kept(name) {
  const it = await device(name, 'garde');
  let { page } = it;
  await page.goto(`${BASE}#/lecon/${CH}`);
  await ready(page);
  const mine = TOTAL('somme = somme + 2 * d');
  await write(page, mine);
  await page.goto(`${BASE}#/`);
  await page.waitForSelector('.qa-program', { state: 'detached' });
  await page.goto(`${BASE}#/lecon/${CH}`);
  await page.waitForFunction((text) => document.querySelector('.qa-program textarea')?.value === text, mine, { timeout: 10_000 }).then(() => ok('retour sur la carte : le programme est gardé'))
    .catch(async () => fail(`programme perdu en revenant : « ${await area(page).inputValue()} »`));
  await write(page, `${mine}# suite\n`);
  await wait(700);
  await page.close();
  page = it.page = await tab(it.context, name);
  await page.goto(`${BASE}#/lecon/${CH}`);
  await page.waitForFunction((text) => document.querySelector('.qa-program textarea')?.value === text, `${mine}# suite\n`, { timeout: 10_000 }).then(() => ok('app fermée, puis rouverte : le programme est gardé'))
    .catch(async () => fail(`programme perdu à la réouverture : « ${await area(page).inputValue()} »`));
  await shoot(page, 'retour');
  await ready(page);
  await page.getByRole('button', { name: 'Repartir du début' }).click();
  check(await area(page).inputValue() === TOTAL('___'), '« Repartir du début »');
  await page.getByRole('button', { name: 'Annuler' }).click();
  check(await area(page).inputValue() === `${mine}# suite\n`, '« Annuler » rend le programme');
  await write(page, RIGHT);
  await verdict(it, 'juste');
  await page.waitForFunction(() => document.querySelector('.qa-program textarea').readOnly === true);
  await wait(700);
  check((await drafts(page)).length === 0, 'rien n\'est gardé d\'une question finie', (await drafts(page)).join());
  await it.context.grantPermissions(['clipboard-read', 'clipboard-write']);
  await page.locator('[data-action="copier"]').click();
  await page.waitForFunction(() => document.querySelector('[data-action="copier"]')?.textContent.trim() === 'Copié');
  check(await page.evaluate(() => navigator.clipboard.readText()) === RIGHT, '« Copier » donne le programme');
  // The card opened again: the program of the start, and his own one touch away.
  await page.goto(`${BASE}#/`);
  await page.waitForSelector('.qa-program', { state: 'detached' });
  await page.goto(`${BASE}#/lecon/${CH}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  if (await page.locator('.qa-stage article.qa-card').getAttribute('data-card') !== `${CH}.S1.c01`) await page.getByRole('button', { name: 'Précédente' }).click();
  await page.waitForSelector(`article[data-card="${CH}.S1.c01"] [data-action="reprendre"]`);
  check(await area(page).inputValue() === TOTAL('___'), 'carte rouverte : le programme de départ');
  await shoot(page, 'reprendre');
  await page.locator('[data-action="reprendre"]').click();
  check(await area(page).inputValue() === RIGHT, '« Reprendre mon programme »', await area(page).inputValue());
  await it.context.close();
}

/** The keyboard of a phone: 300 px of the page behind it. */
async function keyboard(name) {
  if (!DEVICE[name].hasTouch) return;
  const it = await device(name, 'clavier', { init: () => {
    window.essaiClavier = 0;
    Object.defineProperty(visualViewport, 'height', { get: () => window.innerHeight - window.essaiClavier });
    window.clavier = (height) => { window.essaiClavier = height; visualViewport.dispatchEvent(new Event('resize')); };
  } });
  const { page } = it;
  const seen = async (where) => {
    await settle(page);
    const at = await page.evaluate(() => {
      const field = document.querySelector('.qa-program textarea');
      const line = field.getBoundingClientRect().top + 10 + (field.value.slice(0, field.selectionEnd).split('\n').length - 1) * 24;
      const box = document.querySelector('.qa-actionbar').getBoundingClientRect();
      return { line, top: box.top, bottom: box.bottom, floor: window.innerHeight - window.essaiClavier, ceiling: document.querySelector('.qa-lessonbar')?.getBoundingClientRect().bottom ?? 0 };
    });
    check(at.line >= at.ceiling - 1 && at.line + 24 <= at.top + 1 && at.bottom <= at.floor + 1, `${where} : la ligne et les boutons se voient au-dessus du clavier`, JSON.stringify(at));
  };
  await page.goto(`${BASE}#/lecon/${CH}`);
  await ready(page);
  await area(page).tap();
  await page.evaluate(() => window.clavier(300));
  await seen('champ touché');
  check(await page.evaluate(() => { const f = document.querySelector('.qa-program textarea'); return f.value.slice(f.selectionStart, f.selectionEnd); }) === '___', 'le trou est choisi au premier toucher');
  await shoot(page, 'clavier');
  await audit(page, 'clavier ouvert');
  const key = (label) => page.locator('.qa-codekeys').getByRole('button', { name: label, exact: true }).tap();
  await key('somme');
  await key('égal');
  await page.keyboard.type('som');
  await key('somme');
  await key('autres signes');
  await key('plus');
  await page.keyboard.type('d');
  check(await area(page).inputValue() === RIGHT, 'le programme juste, avec les touches et les noms proposés', await area(page).inputValue());
  await shoot(page, 'touches');
  await page.keyboard.press('Enter');
  await key('premiers signes');
  await key('décaler à droite');
  check((await area(page).inputValue()).includes('somme + d\n            \n'), 'Entrée garde le retrait, la touche décale');
  await page.keyboard.type('print(“a”, 2 – 1)');
  check((await area(page).inputValue()).includes('print("a", 2 - 1)'), 'les signes du téléphone redeviennent ceux de Python');
  await seen('ligne ajoutée');
  await key('parenthèses');
  const caret = await page.evaluate(() => { const f = document.querySelector('.qa-program textarea'); return f.value.slice(f.selectionStart - 1, f.selectionStart + 1); });
  check(caret === '()', 'le curseur entre les parenthèses', caret);
  check(await page.evaluate(() => document.activeElement?.tagName) === 'TEXTAREA', 'le clavier reste ouvert');
  await write(page, TOTAL('somme = d'));
  await verdict(it, 'faux');                                                       // one tap is enough, the keyboard goes
  await page.evaluate(() => window.clavier(0));
  check(await page.evaluate(() => document.activeElement?.tagName) !== 'TEXTAREA' && await page.locator('.qa-codekeys').count() === 0, 'Vérifier ferme le clavier, en un seul toucher');
  await shoot(page, 'verdict');
  await it.context.close();
}

const DOUBLE = (text) => text.replace('___', '2 * x');
async function practice(name) {
  const it = await device(name, 'entrainement');
  const { page } = it;
  await page.goto(`${BASE}#/pratique/${CH}`);
  const row = page.locator('.qa-stage a, .qa-stage button, .qa-main a, .qa-main button').filter({ hasText: 'Programme à écrire' }).first();
  await row.waitFor();
  await shoot(page, 'liste');
  await row.click();
  await ready(page);
  await shoot(page, 'exercice');
  await audit(page, 'exercice');
  await write(page, (text) => text.replace('___', 'x * x'));
  await page.locator('.qa-actionbar [data-primary]').click();
  await page.waitForSelector('.qa-program-sure [role="alert"]');
  await settle(page);
  check(await page.evaluate(() => { const box = document.querySelector('.qa-confidence').getBoundingClientRect(); return box.top > 0 && box.bottom < document.querySelector('.qa-actionbar').getBoundingClientRect().top; }),
    'exercice : « Vérifier » sans confiance la demande, et la montre');
  await page.getByRole('button', { name: 'Sûr', exact: true }).click();
  const wrong = await verdict(it, 'faux');
  check(wrong.sheet.includes('double(4) donne 16, pas 8.'), 'exercice : mauvais résultat', wrong.sheet);
  await write(page, (text) => text.replace('x * x', '2 * x'));
  check((await verdict(it, 'juste')).sheet === 'Juste.', 'exercice : juste');
  const log = (await events(page)).filter((e) => e.kind === 'exercise_answered').map((e) => [e.payload.statut, e.payload.essai, e.payload.final]);
  check(JSON.stringify(log) === JSON.stringify([['incorrect', 1, false], ['correct', 2, true]]), 'exercice : le journal', JSON.stringify(log));
  await shoot(page, 'exercice-juste');

  // The quiz: every question is right but one of the programs.
  const quiz = readJson(path.join(CONTENT, 'chapters', `${CH}.quiz.json`));
  await page.goto(`${BASE}#/quiz/${CH}`);
  await page.locator('.qa-predict-btn').nth(5).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  let programs = 0;
  let seen = '';
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await page.waitForFunction((was) => (document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') ?? was) !== was, seen);
    seen = await page.getAttribute('article[data-kind="quiz"]', 'data-item');
    const question = quiz.questions[seen];
    if (question.type === 'code') {
      programs += 1;
      await ready(page);
      check(await page.locator('.qa-actionbar [data-primary]').isDisabled(), 'quiz : le programme du départ ne se valide pas');
      await write(page, programs === 1 ? DOUBLE : (text) => text.replace('___', 'x *'));
      if (programs === 1) {
        await page.locator('.qa-program-acts [data-action="lancer"]').click();
        await page.waitForSelector('.qa-run');
        check(!/pas|juste/i.test(flat(await page.locator('.qa-run').innerText())) && await page.locator('.qa-sheet').count() === 0, 'quiz : « Lancer » ne dit rien du verdict', flat(await page.locator('.qa-run').innerText()));
        await shoot(page, 'quiz-programme');
        await audit(page, 'programme du quiz');
      }
    } else await page.locator('.qa-stage input').first().fill(String(question.parts[0].reponse));
    await page.locator('.qa-actionbar [data-primary]').click();
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]', { timeout: 30_000 });
  check(programs >= 1, `quiz : ${programs} programme(s) dans la copie`);
  const sheet = (await events(page)).find((e) => e.kind === 'quiz_submitted').payload;
  const marks = sheet.questions.filter((q) => /Q0[12]$/.test(q.id)).map((q) => q.statut);
  check(sheet.questions.length === 8 && marks[0] === 'correct' && (marks.length < 2 || marks[1] === 'incorrect'), 'quiz : un programme juste, un qui ne se lance pas compté faux', JSON.stringify(marks));
  await page.locator('.qa-correction').first().waitFor();
  await page.evaluate(() => { for (const one of document.querySelectorAll('.qa-correction')) if ('open' in one) one.open = true; });
  await shoot(page, 'quiz-correction', true);
  await audit(page, 'correction du quiz');
  await it.context.close();
}

async function everything(page) {
  await page.goto(`${BASE}#/moi`);
  await page.waitForSelector('.qa-courses[data-courses="tout"]', { timeout: 90_000 });
}

async function offline(name) {
  const it = await device(name, 'horsligne');
  await everything(it.page);
  ok('une visite avec du réseau : tout est sur l\'appareil, Python aussi');
  await shoot(it.page, 'moi', true);
  await audit(it.page, 'Moi');
  await it.page.close();
  site.cut = true;
  await it.context.setOffline(true);
  const asked = site.log.length;
  const page = it.page = await tab(it.context, name);
  await page.goto(`${BASE}#/lecon/${CH}`);
  const from = Date.now();
  await ready(page);
  ok(`sans réseau : Python prêt ${Date.now() - from} ms après l'ouverture de la leçon`);
  await write(page, TOTAL('somme = d'));
  await verdict(it, 'faux');
  await write(page, RIGHT);
  check((await verdict(it, 'juste')).sheet === 'Juste.', 'sans réseau : programme vérifié, jamais ouvert avant');
  await shoot(page, 'juste');
  await page.reload();
  await page.waitForSelector('article[data-card]');
  ok('sans réseau : l\'app rouverte');
  check(site.log.slice(asked).filter(isSlice).length === 0, 'aucun morceau de Python n\'est redemandé', site.log.slice(asked).join(' '));
  await it.context.close();
}

async function absent(name) {
  const it = await device(name, 'absent');
  const { page } = it;
  site.rule = (rel) => (isSlice(rel) ? 'cut' : undefined);
  await page.goto(`${BASE}#/lecon/${CH}`);
  await page.waitForSelector('.qa-program[data-python="attend"]', { timeout: 60_000 });
  await write(page, TOTAL('somme = somme'));
  await area(page).blur();
  const said = flat(await page.locator('.qa-sheet').innerText());
  await area(page).focus();
  if (it.touch) check(flat(await page.locator('.qa-program-said').innerText()).startsWith('Python n\'est pas encore'), 'Python absent : dit sous le programme pendant qu\'on écrit');
  check(/^Python n'est pas encore/.test(said) && await bar(page, 'Vérifier').isDisabled(), 'Python absent : dit, et rien ne se vérifie', said);
  await shoot(page, 'python-absent');
  await audit(page, 'Python absent');
  for (let k = 0; k < 2; k += 1) {                                                // the two first programs
    const card = await page.locator('article[data-card]').first().getAttribute('data-card');
    await wait(500);
    await press(it, 'Plus tard');
    await page.waitForFunction((was) => document.querySelector('article[data-card]')?.getAttribute('data-card') !== was, card);
  }
  await putInOrder(page.locator('.qa-stage'), [0, 1, 2, 3], fail);
  await press(it, 'Vérifier');
  await page.waitForSelector('.qa-sheet[data-tone="ok"]');
  ok('la leçon continue sans Python');
  await next(it);
  await page.locator('textarea.qa-input-output').fill('12\n10');
  await press(it, 'Vérifier');
  await page.waitForSelector('.qa-sheet[data-tone="ok"]');
  await wait(500);
  await press(it, 'Continuer');
  await page.waitForSelector('.qa-program');
  await wait(500);
  await press(it, 'Plus tard');
  await page.waitForSelector('[data-programs]');
  check(await page.locator('[data-programs]').getAttribute('data-programs') === '3' && await page.locator('[data-program]').count() === 0, 'fin de section : trois programmes laissés pour plus tard, sans bouton', flat(await page.locator('[data-programs]').innerText()));
  await shoot(page, 'fin-de-section', true);

  // The quiz without them.
  await page.goto(`${BASE}#/quiz/${CH}`);
  await page.locator('.qa-predict-btn').nth(5).click();
  await page.locator('.qa-btn-primary', { hasText: 'Commencer le quiz' }).click();
  await page.waitForSelector('article[data-kind="quiz"]');
  const quiz = readJson(path.join(CONTENT, 'chapters', `${CH}.quiz.json`));
  const items = [];
  for (let k = 0; k < quiz.n_questions; k += 1) {
    await page.waitForFunction((was) => (document.querySelector('article[data-kind="quiz"]')?.getAttribute('data-item') ?? was) !== was, items.at(-1) ?? '');
    items.push(await page.getAttribute('article[data-kind="quiz"]', 'data-item'));
    await page.locator('.qa-stage input').first().fill(String(quiz.questions[items.at(-1)].parts[0].reponse));
    await page.locator('.qa-actionbar [data-primary]').click();
  }
  await page.waitForSelector('article[data-kind="resultat-quiz"]');
  check(items.every((id) => quiz.questions[id].type !== 'code'), 'le quiz se fait sans programme');

  // Python comes: the lesson offers them again.
  site.rule = null;
  await everything(page);
  await page.goto(`${BASE}#/lecon/${CH}`);
  await page.waitForSelector('[data-program]', { timeout: 20_000 });
  check(await page.locator('[data-program]').count() === 3, 'Python arrivé : les trois programmes sont proposés de nouveau');
  await shoot(page, 'programmes-proposes', true);
  await audit(page, 'programmes proposés');
  await page.locator('[data-program]').first().click();
  await ready(page);
  check(await area(page).inputValue() === TOTAL('somme = somme'), 'et le programme commencé est encore là');
  await write(page, RIGHT);
  await verdict(it, 'juste');
  await wait(500);
  await press(it, 'Continuer');
  await page.waitForSelector('[data-programs="2"]');
  ok('la fin de section revient, avec les deux qui restent');
  await it.context.close();
}

async function setting(name) {
  const it = await device(name, 'reglage');
  const { page } = it;
  await everything(page);
  const slices = () => page.evaluate(async () => (await (await caches.open('qa-cours')).keys()).filter((r) => r.url.includes('/moteur/')).length);
  const all = await slices();
  await page.locator('[data-action="python"]').click();
  await page.waitForFunction(() => document.querySelector('[data-action="python"]').checked === false);
  await wait(500);
  check(all === 12 && await slices() === 0, 'Python retiré : ses douze morceaux partent', `${all} puis ${await slices()}`);
  check(await page.locator('.qa-courses').getAttribute('data-courses') === 'tout', 'les cours restent, et rien ne manque');
  await shoot(page, 'retire', true);
  await page.goto(`${BASE}#/lecon/${CH}`);
  await page.waitForSelector('.qa-program[data-python="coupe"]', { timeout: 20_000 });
  await shoot(page, 'coupe');
  await audit(page, 'Python retiré');
  await page.locator('.qa-stage').getByRole('button', { name: 'Télécharger Python' }).click();
  await ready(page);
  check(await slices() === 12, 'Python revenu, depuis la carte');

  // A slice spoilt on the device.
  await page.evaluate(async () => {
    const cache = await caches.open('qa-cours');
    const one = (await cache.keys()).find((r) => r.url.includes('pyodide.asm.wasm.03'));
    await cache.put(one, new Response('abîmé'));
  });
  Object.assign(site, { log: [], spoilt: true });
  await page.reload();
  await ready(page, 90_000);
  const asked = site.log.filter(isSlice);
  check(asked.length === 1 && asked[0].includes('wasm.03'), 'un morceau abîmé est redemandé, seul, et Python démarre', asked.join(' '));
  await it.context.close();
}

const STEPS = { lecon: lesson, garde: kept, clavier: keyboard, entrainement: practice, horsligne: offline, absent, reglage: setting };

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  if (!process.argv.includes('--no-build')) await build();
  await new Promise((resolve, reject) => { web.once('error', reject).listen(PORT, resolve); });
  browser = await playwright.chromium.launch();
  try {
    for (const [step, run] of Object.entries(STEPS)) {
      if (ONLY.length > 0 && !ONLY.includes(step)) continue;
      for (const name of DEVICES) {
        if (name !== DEVICES[0] && !['lecon', 'clavier'].includes(step)) continue;   // the others do not depend on the size
        console.log(`\n${step}, ${name}`);
        await run(name).catch((error) => fail(`${step}, ${name} : ${String(error.message ?? error).split('\n').slice(0, 4).join(' ')}`));
      }
    }
  } finally {
    await browser.close();
    web.close();
    web.closeAllConnections();
  }
  console.log(`\n${failures.length === 0 ? 'Tout est juste.' : `${failures.length} échec(s).`}${AXE ? ` ${audited} écrans contrôlés par axe.` : ''} Captures : ${OUT}`);
  for (const one of failures) console.log(`  - ${one}`);
  process.exit(failures.length === 0 ? 0 : 1);
}
await main();
