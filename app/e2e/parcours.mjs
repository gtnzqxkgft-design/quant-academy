#!/usr/bin/env node
// Walkthrough of the v2 app in a real browser (Playwright, Chromium), docs/quant_academy/V2.md §6 and
// synthèse §4.11: the first section of the first MATH-101 chapter at 390 × 844 (phone, touch) and
// 1 280 × 800, light and dark, answering right and wrong; then every hand-written card type on the
// fixture of tests/academy/test_export_web.py (app/e2e/fixture.py). Screenshots of every step,
// checks on the visible text (no internal identifier, no flattery, no English UI word), no console
// error, resume after a reload, reduced motion; size of the initial JS and time to the first card.
//
//   cd app && npm run build && (npx vite preview --port 4173 --strictPort &)
//   node e2e/parcours.mjs [--url http://localhost:4173/] [--out test-results/e2e]
//                         [--fixture <dossier de contenu>] [--only phone-light,desktop-dark] [--no-perf]
//                         [--axe <chemin de axe.min.js>]   (sinon axe-core s'il est installé ; sinon pas d'audit)
//                         [--content <dossier de contenu compilé>]   (à la place de app/dist/content)
//
// Exit code 1 when a check fails; the report is printed at the end.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import zlib from 'node:zlib';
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
const ROOT = path.resolve(APP, '..');

function arg(name, fallback) {
  const k = process.argv.indexOf(`--${name}`);
  return k >= 0 && process.argv[k + 1] && !process.argv[k + 1].startsWith('--') ? process.argv[k + 1] : fallback;
}
const BASE = arg('url', 'http://localhost:4173/');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'e2e')));
const FIXTURE = arg('fixture', path.join(APP, 'test-results', 'fixture-content'));
const ONLY = arg('only', '');
const PERF = !process.argv.includes('--no-perf');
// Content of the first scenario: the served one (app/dist/content), or another compiled folder given
// with --content (served in place of it through Playwright, e.g. to try new cards before a build).
const CONTENT_ARG = arg('content', '');
const CONTENT = CONTENT_ARG ? path.resolve(CONTENT_ARG) : path.join(APP, 'dist', 'content');
const AXE = (() => {
  const given = arg('axe', '');
  if (given) return path.resolve(given);
  try { return require.resolve('axe-core/axe.min.js'); } catch { return ''; }
})();

const VIEWPORTS = {
  phone: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 },
  desktop: { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 },
};

const failures = [];
const notes = [];
const shots = [];
function fail(message) { failures.push(message); console.log('  ÉCHEC  ' + message); }
function note(message) { notes.push(message); console.log('  note   ' + message); }

// ---- content ----------------------------------------------------------------------------------------

function readJson(file) { return JSON.parse(fs.readFileSync(file, 'utf8')); }

function firstMathChapter(manifest) {
  const module = manifest.modules.find((m) => m.id.startsWith('MATH-101'));
  return module.chapitres.find((c) => c.n_cards > 0).id;
}

function findCard(chapter, id) {
  if (chapter.mission && chapter.mission.id === id) return chapter.mission;
  for (const section of chapter.sections) for (const card of section.cards) if (card.id === id) return card;
  return null;
}

// ---- checks on the visible text --------------------------------------------------------------------

const ID_PATTERNS = [
  [/\b[A-Z]{2,5}-\d{3}\.C\d+\b/, 'identifiant de chapitre'],
  [/\.C\d+\.[EQDKP]\d{2}\b/, 'identifiant de question'],
  [/\bS\d+\.c\d{2}\b/, 'identifiant de carte'],
  [/\b[a-z]+_[a-z_]+:[a-z0-9_]+\b|\b(?:priorite|signe|calcul|methode|notion|fraction|unite|forme|calcul):[a-z0-9_]+\b/, 'code d\'erreur'],
];
const MODULE_CODE = /\b[A-Z]{2,5}-\d{3}\b/g;
const FLATTERY = /\b(bravo|félicitations|excellent|parfait|génial|super|impressionnant|brillant)\b/i;
const ENGLISH_UI = /\b(Continue|Check|Next|Submit|Loading|Error|Home|Review|Settings|Back|Close|Skip|Retry|Lesson|Today|Done|Try again|Start|Cancel)\b/;

async function auditText(page, where) {
  const { ui, all, sheets } = await page.evaluate(() => {
    const strip = (root) => {
      const clone = root.cloneNode(true);
      clone.querySelectorAll('pre, code, .katex-mathml, script, style, .qa-prose').forEach((n) => n.remove());
      return clone.textContent ?? '';
    };
    const full = document.body.cloneNode(true);
    full.querySelectorAll('pre, code, .katex-mathml, script, style').forEach((n) => n.remove());
    return {
      ui: strip(document.body),
      all: full.textContent ?? '',
      sheets: [...document.querySelectorAll('.qa-sheet')].map((n) => n.textContent ?? '').join(' '),
    };
  });
  for (const [re, what] of ID_PATTERNS) {
    const found = re.exec(all);
    if (found) fail(`${where} : ${what} visible « ${found[0]} »`);
  }
  for (const found of all.matchAll(MODULE_CODE)) note(`${where} : code de module « ${found[0]} » dans le texte du contenu`);
  const flattery = FLATTERY.exec(sheets);
  if (flattery) fail(`${where} : mot de flatterie dans un retour « ${flattery[0]} »`);
  const english = ENGLISH_UI.exec(ui);
  if (english) fail(`${where} : mot anglais dans l'interface « ${english[0]} »`);
  if (/!/.test(sheets)) fail(`${where} : point d'exclamation dans un retour`);
}

async function checkOverflow(page, where) {
  const wide = await page.evaluate(() => {
    const out = [];
    const width = document.documentElement.clientWidth;
    if (document.documentElement.scrollWidth > width + 1) out.push(`page ${document.documentElement.scrollWidth}px > ${width}px`);
    for (const el of document.querySelectorAll('.qa-card, .qa-sheet, .qa-btn, .qa-hero, .qa-list')) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && (r.right > width + 1 || r.left < -1)) out.push(`${el.className.split(' ')[0]} déborde (${Math.round(r.left)}→${Math.round(r.right)})`);
    }
    // A choice never runs under its « Juste ».
    for (const verdict of document.querySelectorAll('.qa-choice-verdict')) {
      const range = document.createRange();
      range.selectNodeContents(verdict.parentElement.querySelector('.qa-choice-text'));
      const v = verdict.getBoundingClientRect();
      if ([...range.getClientRects()].some((r) => r.right > v.left + 1 && r.left < v.right && r.bottom > v.top && r.top < v.bottom)) {
        out.push(`le choix passe sous « ${verdict.textContent} » : ${verdict.parentElement.textContent.trim().slice(0, 40)}`);
      }
    }
    // A line icon next to a long sentence keeps its size.
    for (const icon of document.querySelectorAll('svg[width][aria-hidden="true"]')) {
      const { width: drawn } = icon.getBoundingClientRect();
      if (drawn > 0 && drawn < 0.8 * Number(icon.getAttribute('width'))) out.push(`icône écrasée (${Math.round(drawn)} px) : « ${icon.parentElement.textContent.trim().slice(0, 40)} »`);
    }
    return out;
  });
  for (const w of wide) fail(`${where} : ${w}`);
}

// WCAG 2.1 A and AA rules of axe-core on every screenshot; serious and critical violations fail.
const axeSeen = new Set();
let axeRuns = 0;
async function axeCheck(page, where) {
  if (!AXE) return;
  // Colours are measured once the transitions are over (a button turning on is not a contrast fault).
  await page.waitForFunction(() => document.getAnimations()
    .every((a) => a.playState !== 'running' || a.effect?.getTiming().iterations === Infinity), null, { timeout: 2000 })
    .catch(() => undefined);
  if (!(await page.evaluate(() => typeof window.axe !== 'undefined'))) await page.addScriptTag({ path: AXE });
  const violations = await page.evaluate(async () => {
    const result = await window.axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'],
    });
    return result.violations.filter((v) => v.impact === 'serious' || v.impact === 'critical')
      .map((v) => ({ id: v.id, impact: v.impact, help: v.help, targets: v.nodes.slice(0, 3).map((n) => n.target.join(' ')) }));
  });
  axeRuns += 1;
  for (const v of violations) {
    const key = `${v.id} ${v.targets.join(' ')}`;
    if (axeSeen.has(key)) continue;
    axeSeen.add(key);
    fail(`${where} : accessibilité (${v.impact}) ${v.id}, ${v.help} : ${v.targets.join(' | ')}`);
  }
}

// ---- driving the lesson ----------------------------------------------------------------------------

const PRIMARY = '[data-primary="true"]';

// « Valide avec ta confiance » stands in the place of the button: the touch that says how sure one is checks the answer.
let sureness = 'Hésitant';
const confiance = (page) => page.locator('.qa-confiance button', { hasText: sureness });
async function primaryLabel(page) {
  if (await confiance(page).count()) return 'Vérifier';
  return (await page.locator(PRIMARY).last().textContent())?.trim() ?? '';
}

async function clickPrimary(page, expected) {
  if (await confiance(page).count()) {
    if (expected && !expected.some((one) => ['Vérifier', 'Enregistrer ma réponse'].includes(one))) throw new Error(`la confiance est demandée, attendu ${expected.join(' / ')}`);
    await confiance(page).first().click();
    await page.waitForTimeout(80);
    return;
  }
  const button = page.locator(PRIMARY).last();
  if (expected) {
    const label = (await button.textContent())?.trim();
    if (!expected.includes(label)) throw new Error(`bouton principal « ${label} », attendu ${expected.join(' / ')}`);
  }
  await button.click();
  await page.waitForTimeout(80);
}

async function settle(page) {
  await page.waitForTimeout(320);
}

/** Waits for an answer that comes with a promise. page.waitForFunction takes the promise itself for a yes, and never waits. */
async function waitTrue(page, what, arg = undefined, timeout = 15_000) {
  for (const end = Date.now() + timeout; !(await page.evaluate(what, arg)); await page.waitForTimeout(100)) {
    if (Date.now() > end) throw new Error(`attente de ${timeout} ms dépassée : ${what}`);
  }
}
/** In the page: the app has created its database. */
const hasDatabase = async () => (await indexedDB.databases()).some((d) => d.name === 'quant-academy-v2' && d.version >= 10);

function wrongValue(part) {
  if (part.pieges && part.pieges.length) return part.pieges[0].reponse;
  if (part.type === 'texte') return 'zzz';
  if (part.type === 'fraction') return '999/1000';
  if (part.type === 'ensemble') return '{999}';
  if (part.type === 'expression') return part.forme === 'limite' ? '999' : '999*x + 1';
  if (part.type === 'vecteur') return '(999 ; 998)';
  if (part.type === 'matrice') return part.reponse.split('|').map((row) => row.split(';').map(() => '999').join(' ; ')).join(' | ');
  if (part.type === 'droite') return 'y = 999x + 1';
  return '999';
}

function rightValue(part) {
  if (part.type === 'texte') return part.acceptees[0];
  return part.reponse;
}

function partContainers(page, question, layout) {
  const stage = page.locator('.qa-stage');
  if (question.parts.length === 1) return [stage];
  if (layout === 'sort') return question.parts.map((_, k) => stage.locator('.qa-sort-row').nth(k));
  return question.parts.map((_, k) => stage.locator('.qa-part').nth(k));
}

async function fillParts(page, question, mode, layout) {
  // mode: 'right' | 'wrong' (first part wrong, the others right) | 'invalid'
  const containers = partContainers(page, question, layout);
  for (const [k, part] of question.parts.entries()) {
    const scope = containers[k];
    const wrong = mode === 'wrong' && k === 0;
    if (part.type === 'qcm' || part.type === 'qcm_multi') {
      const sel = layout === 'sort' ? '.qa-pill' : '.qa-choice';
      const indexes = wrong
        ? [part.choix.findIndex((c) => !c.correct && c.retour_md) >= 0 ? part.choix.findIndex((c) => !c.correct && c.retour_md) : part.choix.findIndex((c) => !c.correct)]
        : part.choix.map((c, i) => (c.correct ? i : -1)).filter((i) => i >= 0);
      for (const index of indexes) {
        const button = scope.locator(`${sel}[data-index="${index}"]`).first();
        if (await button.isDisabled()) continue;
        const checked = await button.getAttribute('aria-checked');
        if (checked !== 'true') await button.click();
      }
      continue;
    }
    if (part.type === 'ordre') {
      await fillOrder(scope, part, wrong, fail);
      continue;
    }
    const input = scope.locator('input.qa-input').first();
    if (!(await input.isEditable())) continue;
    const value = mode === 'invalid' && k === 0 ? '3 +* (' : wrong ? wrongValue(part) : rightValue(part);
    const cells = scope.locator('.qa-matrix input');
    if (await cells.count()) {                               // a matrix: one field for each number
      const texts = value.split(/[;|]/).map((text) => text.trim());
      for (let n = 0; n < await cells.count(); n += 1) await cells.nth(n).fill(mode === 'invalid' && k === 0 ? value : texts[n]);
      continue;
    }
    await input.fill(value);
  }
}

async function answerQuestion(page, question, plan, shoot, tag, layout = 'default') {
  const steps = { right: ['right'], 'wrong-right': ['wrong', 'right'], 'wrong-wrong': ['wrong', 'wrong'],
    'invalid-right': ['invalid', 'right'], 'sure-wrong-right': ['wrong', 'right'] }[plan] ?? ['right'];
  sureness = plan.startsWith('sure') ? 'Sûr' : 'Hésitant';
  const confidence = page.locator('.qa-stage .qa-seg-control button', { hasText: plan.startsWith('sure') ? 'Sûr' : 'Hésitant' });
  if (await confidence.count() && await confidence.first().isEnabled()) await confidence.first().click();
  for (const [k, step] of steps.entries()) {
    await fillParts(page, question, step, layout);
    if (k === 0) await shoot(`${tag}-saisie`);
    await clickPrimary(page, ['Vérifier']);
    await settle(page);
    if (step === 'invalid') {
      const notice = page.locator('.qa-notice');
      if (!(await notice.count())) fail(`${tag} : une saisie illisible devrait afficher le message du correcteur`);
      await shoot(`${tag}-illisible`);
      continue;
    }
    await shoot(`${tag}-${step === 'right' ? 'juste' : 'erreur'}-${k + 1}`);
    const verdict = (await page.locator('.qa-sheet-verdict').last().textContent())?.trim();
    if (step === 'right' && verdict !== 'Juste') fail(`${tag} : verdict « ${verdict} » au lieu de « Juste »`);
    if (step === 'wrong' && verdict !== 'Pas encore') fail(`${tag} : verdict « ${verdict} » au lieu de « Pas encore »`);
    if (step === 'wrong' && k === 0 && steps.length > 1) {
      if (plan.startsWith('sure')) {
        const note = await page.locator('.qa-sheet-note').count();
        if (!note) fail(`${tag} : la phrase d'hypercorrection manque après une erreur « Sûr »`);
      }
      if (steps[k + 1] === 'wrong' || steps[k + 1] === 'right') await clickPrimary(page, ['Réessayer']);
    }
  }
  if (plan === 'wrong-wrong') {
    const solution = await page.locator('.qa-after .qa-section-label', { hasText: 'Solution' }).count();
    if (!solution) fail(`${tag} : la solution devrait s'afficher après deux erreurs`);
  }
}

async function currentCard(page) {
  const slot = await page.getAttribute('.qa-lesson', 'data-slot');
  const article = page.locator('.qa-stage article.qa-card').first();
  return { slot, id: await article.getAttribute('data-card'), kind: await article.getAttribute('data-kind') };
}

async function waitForChange(page, before) {
  for (let k = 0; k < 50; k += 1) {
    const now = await currentCard(page).catch(() => null);
    if (now && (now.id !== before.id || now.slot !== before.slot)) return now;
    await page.waitForTimeout(60);
  }
  throw new Error(`la carte ${before.id} ne change pas`);
}

const TWIN_LABEL = 'Même question, autres valeurs';
const twinPlayed = new WeakMap();      // page -> chapters whose twin was played

/** The twin question offered after a solution in a lesson: another value set, answered right. */
async function playTwin(page, chapter, shoot) {
  await clickPrimary(page, [TWIN_LABEL]);
  await page.waitForSelector('.qa-stage article[data-kind="jumelle"]');
  await settle(page);
  await shoot('jumelle');
  const item = await page.getAttribute('.qa-stage article[data-kind="jumelle"]', 'data-item');
  const practice = await page.evaluate(async (cid) => (await fetch(`content/chapters/${cid}.practice.json`)).json(), chapter.id);
  const question = practice.questions[item];
  if (!question) throw new Error(`question jumelle ${item} absente du fichier de pratique`);
  if (Object.keys(chapter.questions).includes(item)) fail(`${item} : la question jumelle reprend un jeu de valeurs de la leçon`);
  await answerQuestion(page, question, 'right', shoot, 'jumelle');
  await settle(page);
  await shoot('jumelle-juste');
  console.log(`  ok     question jumelle après la solution (${item})`);
}

async function playCard(page, chapter, here, plans, shoot) {
  const card = findCard(chapter, here.id);
  if (!card) throw new Error(`carte inconnue ${here.id}`);
  const plan = plans[here.id] ?? plans[card.kind] ?? 'right';
  const tag = `${card.kind}`;
  const q = card.ref ? chapter.questions[card.ref] : null;
  await settle(page);
  await shoot(`${tag}`);

  if (here.slot === 'mission') {
    await fillParts(page, q, 'wrong');
    sureness = 'Sûr';
    await clickPrimary(page, ['Enregistrer ma réponse']);
    await settle(page);
    await shoot('mission-enregistree');
  } else if (here.slot === 'mission_return') {
    await answerQuestion(page, q, plan, shoot, 'mission-retour');
    const told = await page.locator('article[data-kind="mission-retour"] .qa-section-label', { hasText: /^(Méthode|Solution)$/ }).count();
    if (told > 1) fail(`${card.id} : la solution est écrite ${told} fois au retour de la mission`);
  } else if (card.kind === 'recap') {
    for (const [k, ref] of (card.refs ?? []).entries()) {
      await answerQuestion(page, chapter.questions[ref], k === 0 ? plan : 'right', shoot, `recap-${k + 1}`);
      if (k < card.refs.length - 1) await clickPrimary(page, ['Question suivante']);
      await settle(page);
    }
  } else if (card.kind === 'python' && card.sortie && /\b(random|default_rng)\b/.test(card.code ?? '')) {
    await clickPrimary(page, ['Voir le résultat']);   // drawn at random: shown, never typed
  } else if (card.kind === 'python' && card.sortie) {
    const area = page.locator('.qa-stage textarea');
    if (plan.includes('wrong')) {
      await area.fill('16');
      await clickPrimary(page, ['Vérifier']);
      await settle(page);
      await shoot('python-erreur-1');
      await clickPrimary(page, ['Réessayer']);
    }
    await area.fill(card.sortie);
    await clickPrimary(page, ['Vérifier']);
    await settle(page);
    await shoot('python-juste');
  } else if (['exemple', 'estompe', 'demonstration'].includes(card.kind)) {
    for (let k = 0; k < 20; k += 1) {
      const label = await primaryLabel(page);
      const disabled = await page.locator(PRIMARY).last().isDisabled();
      if (['Voir la première étape', 'Étape suivante', 'Voir la fin de la solution'].includes(label)) {
        await clickPrimary(page);
        await settle(page);
        if (k === 1) await shoot(`${tag}-etapes`);
      } else if (label === 'Vérifier' && q) {
        await answerQuestion(page, q, plan, shoot, `${tag}-pourquoi`);
      } else if (label === 'Continuer' && disabled) {
        await page.locator('.qa-stage button', { hasText: plan === 'pas-trouve' ? 'Je n\'avais pas trouvé' : 'J\'avais trouvé' }).click();
        await settle(page);
        await shoot(`${tag}-auto-evaluation`);
      } else break;
    }
  } else if (card.kind === 'travail') {
    if (card.fichier) await checkFile(page, card.fichier, fail);
    await playWork(page, card, shoot, fail);
  } else if (q) {
    if (card.fichier) await checkFile(page, card.fichier, fail);
    await answerQuestion(page, q, plan, shoot, tag, card.kind === 'classer' ? 'sort' : 'default');
  }
  await auditText(page, `${here.id ?? here.slot}`);
  let label = await primaryLabel(page);
  if (label === TWIN_LABEL) {
    // After the solution, the same question with other values (V2.md §6): played once per run, else « Continuer ».
    const played = twinPlayed.get(page) ?? new Set();
    twinPlayed.set(page, played);
    if (!played.has(chapter.id)) {
      played.add(chapter.id);
      await playTwin(page, chapter, shoot);
    } else {
      await page.locator('.qa-actionbar button.qa-btn-secondary', { hasText: 'Continuer' }).click();
      return;
    }
    label = await primaryLabel(page);
  }
  if (!['Continuer', 'Commencer'].includes(label)) throw new Error(`${here.id} : bouton « ${label} » au lieu de Continuer`);
  if (await page.locator(PRIMARY).last().isDisabled()) throw new Error(`${here.id} : Continuer reste désactivé`);
  await clickPrimary(page);
}

async function playSection(page, chapter, plans, shoot, options = {}) {
  let here = await currentCard(page);
  for (let guard = 0; guard < 80; guard += 1) {
    if (here.slot === 'section_end' || here.slot === 'chapter_end') return here;
    if (options.reloadAt && here.id === options.reloadAt) {
      await page.waitForTimeout(300);
      await page.reload();
      await page.waitForSelector('.qa-stage article.qa-card');
      const after = await currentCard(page);
      if (after.id !== here.id) fail(`reprise : après rechargement, carte ${after.id} au lieu de ${here.id}`);
      else console.log(`  ok     reprise exacte après rechargement (${here.id})`);
      options.reloadAt = null;
    }
    const before = here;
    await playCard(page, chapter, here, plans, shoot);
    here = await waitForChange(page, before);
  }
  throw new Error('section sans fin');
}

// ---- scenarios ---------------------------------------------------------------------------------------

const CONTENT_TYPES = { '.svg': 'image/svg+xml', '.csv': 'text/csv', '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' };

/** Serves content/ of the pages of a context from a folder on disk. */
async function serveContent(context, folder) {
  await context.route('**/content/**', (route) => {
    const rel = decodeURIComponent(new URL(route.request().url()).pathname.split('/content/')[1] ?? '');
    const file = path.join(folder, rel);
    if (!file.startsWith(folder) || !fs.existsSync(file)) return route.fulfill({ status: 404, body: '' });
    return route.fulfill({ path: file, contentType: CONTENT_TYPES[path.extname(file)] ?? 'application/json' });
  });
}

function shooter(page, prefix) {
  let n = 0;
  return async (what) => {
    n += 1;
    const file = path.join(OUT, `${prefix}-${String(n).padStart(2, '0')}-${what}.png`);
    await page.screenshot({ path: file });
    shots.push(file);
    await axeCheck(page, `${prefix} ${what}`);
  };
}

function watchConsole(page, where) {
  page.on('console', (m) => {
    // serviceWorkers: 'block' (the contexts here) makes Chromium warn when the app registers its worker.
    if (m.type() === 'warning' && /Service Worker registration blocked by Playwright/.test(m.text())) return;
    if (m.type() === 'error' || m.type() === 'warning') fail(`${where} : console ${m.type()} « ${m.text()} »`);
  });
  page.on('pageerror', (e) => fail(`${where} : erreur JavaScript « ${e.message} »`));
  page.on('response', (r) => { if (r.status() >= 400) fail(`${where} : ${r.status()} sur ${r.url()}`); });
}

async function scenarioReal(browser, name, scheme, manifest) {
  const chapterId = firstMathChapter(manifest);
  const chapter = readJson(path.join(CONTENT, 'chapters', `${chapterId}.json`));
  // No service worker here: the content may be served through Playwright (--content), which does not see
  // the requests a service worker answers. The service worker has its own checks (e2e/carte.mjs).
  const context = await browser.newContext({ ...VIEWPORTS[name], colorScheme: scheme, locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block' });
  if (CONTENT_ARG) await serveContent(context, CONTENT);
  const page = await context.newPage();
  const where = `${name}-${scheme}`;
  watchConsole(page, where);
  const shoot = shooter(page, `${name}-${scheme}`);

  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');
  await shoot('premiere-ouverture');
  await page.locator('.qa-goal', { hasText: '20 h' }).click();
  await page.waitForSelector('.qa-hero .qa-constellation');
  await settle(page);
  await shoot('accueil');
  await auditText(page, `${where} accueil`);
  await checkOverflow(page, `${where} accueil`);

  await page.locator('.qa-hero a.qa-btn-primary').click();
  await page.waitForSelector('.qa-stage article.qa-card');
  const section = chapter.sections[0];
  // The first card asking a question on its own (not inside worked steps) gets wrong answers. Phone:
  // wrong then right, then an unreadable input on a fresh device; desktop: wrong twice (solution).
  const ASKING = ['question', 'predire', 'piege', 'serie', 'explication', 'memo', 'pont'];
  const MATH = ['nombre', 'fraction', 'expression', 'ensemble'];
  const asks = (c) => ASKING.includes(c.kind) && c.ref && chapter.questions[c.ref];
  const question = section.cards.find((c) => asks(c) && MATH.includes(chapter.questions[c.ref].parts[0].type))
    ?? section.cards.find(asks);
  const plans = {};
  if (question) plans[question.id] = name === 'phone' ? 'wrong-right' : 'wrong-wrong';
  const reloadAt = section.cards[3]?.id ?? null;
  const shootChecked = async (what) => { await shoot(what); await checkOverflow(page, `${where} ${what}`); };
  const end = await playSection(page, chapter, plans, shootChecked, { reloadAt });
  await settle(page);
  await shoot('fin-de-section');
  await auditText(page, `${where} fin de section`);
  if (end.slot !== 'section_end') fail(`${where} : la fin de section n'apparaît pas`);

  if (name === 'phone' && scheme === 'light' && question && MATH.includes(chapter.questions[question.ref].parts[0].type)) {
    // An unreadable answer is never counted: replay the question card alone on a fresh device.
    const fresh = await browser.newContext({ ...VIEWPORTS[name], colorScheme: scheme, locale: 'fr-FR', serviceWorkers: 'block' });
    if (CONTENT_ARG) await serveContent(fresh, CONTENT);
    const p2 = await fresh.newPage();
    watchConsole(p2, `${where} illisible`);
    await p2.goto(BASE + '#/');
    await p2.waitForSelector('.qa-goal');
    await p2.locator('.qa-goal', { hasText: '20 h' }).click();
    await p2.waitForSelector('.qa-hero');
    // The app creates its database (Dexie, version 10); opening it here first would create an empty one.
    await waitTrue(p2, hasDatabase);
    await p2.evaluate(async ([chapterKey, cardId]) => {
      const open = indexedDB.open('quant-academy-v2');
      await new Promise((resolve) => { open.onsuccess = resolve; open.onerror = resolve; });
      const db = open.result;
      if (!db.objectStoreNames.contains('kv')) return;
      const tx = db.transaction('kv', 'readwrite');
      tx.objectStore('kv').put({ key: `pos:${chapterKey}`, value: { key: cardId, section: 0, index: 0, sections: 1, cards: 1, section_title: '', ts: '' } });
      await new Promise((resolve) => { tx.oncomplete = resolve; });
      db.close();
    }, [chapter.id, question.id]);
    await p2.goto(BASE + `#/lecon/${chapter.id}`);
    await p2.waitForSelector(`article[data-card="${question.id}"]`);
    // Quick keys of the phone: shown under the input being typed in, they insert at the caret.
    const input = p2.locator('input.qa-input').first();
    await input.tap();
    await p2.locator('.qa-quickkeys button[aria-label]').first().waitFor();
    await p2.locator('.qa-quickkeys button', { hasText: '(' }).tap();
    await p2.locator('.qa-quickkeys button', { hasText: '−' }).tap();
    const typed = await input.inputValue();
    if (typed !== '(-' && typed !== '(−') fail(`${where} : barre d'insertion rapide, valeur « ${typed} »`);
    else console.log('  ok     barre d\'insertion rapide (téléphone)');
    await input.fill('');
    await answerQuestion(p2, chapter.questions[question.ref], 'invalid-right', shooter(p2, `${name}-${scheme}-illisible`), 'question');
    const events = await p2.evaluate(async (cardId) => {
      const open = indexedDB.open('quant-academy-v2');
      await new Promise((resolve) => { open.onsuccess = resolve; });
      const db = open.result;
      const all = await new Promise((resolve) => { const r = db.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
      db.close();
      return all.filter((e) => e.kind === 'card_answered' && e.payload.card_id === cardId).map((e) => e.payload);
    }, question.id);
    if (events.length !== 1 || events[0].statut !== 'correct' || events[0].essai !== 1) {
      fail(`${where} : une saisie illisible ne doit pas compter (événements : ${JSON.stringify(events.map((e) => [e.statut, e.essai]))})`);
    } else console.log('  ok     saisie illisible non comptée (1 événement, juste au 1er essai)');
    await fresh.close();
  }

  // Reading mode with L, then back.
  await page.locator('.qa-stage [data-primary="true"]').last().click();
  await page.waitForSelector('.qa-stage article.qa-card');
  await page.keyboard.press('l');
  await page.waitForSelector('.qa-reading-section');
  await settle(page);
  await shoot('lecture');
  await auditText(page, `${where} lecture`);
  await checkOverflow(page, `${where} lecture`);
  const measure = await page.evaluate(() => {
    const p = document.querySelector('.qa-reading .qa-prose p');
    if (!p) return 0;
    const style = getComputedStyle(p);
    const ctx = document.createElement('canvas').getContext('2d');
    ctx.font = `${style.fontSize} ${style.fontFamily}`;
    const avg = ctx.measureText('abcdefghijklmnopqrstuvwxyz '.repeat(4)).width / 108;
    return Math.round(p.getBoundingClientRect().width / avg);
  });
  if (measure > 80) fail(`${where} lecture : environ ${measure} caractères par ligne (80 au plus)`);
  else console.log(`  ok     lecture : environ ${measure} caractères par ligne`);
  await page.keyboard.press('l');
  await page.waitForSelector('.qa-stage article.qa-card');

  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-hero .qa-constellation');
  await settle(page);
  await shoot('accueil-reprise');
  const resume = (await page.locator('.qa-hero [data-action="continuer"]').textContent())?.trim();
  if (!resume?.startsWith('Continuer')) fail(`${where} : l'accueil devrait proposer de continuer le chapitre (« ${resume} »)`);

  for (const tab of [['Carte', 'carte'], ['Réviser', 'reviser'], ['Moi', 'moi']]) {
    await page.locator(name === 'phone' ? '.qa-tabbar a' : '.qa-rail a', { hasText: tab[0] }).click();
    await page.waitForSelector('.qa-page h1');
    await settle(page);
    await shoot(`onglet-${tab[1]}`);
    await auditText(page, `${where} ${tab[1]}`);
  }
  await context.close();
}

async function scenarioFixture(browser, name, scheme) {
  // A folder compiled before content/fichiers.json existed is compiled again.
  if (!['manifest.json', 'fichiers.json'].every((name) => fs.existsSync(path.join(FIXTURE, name)))) {
    console.log(`  …      contenu de test absent ou ancien : python3 app/e2e/fixture.py ${FIXTURE}`);
    execFileSync('python3', [path.join(HERE, 'fixture.py'), FIXTURE], { cwd: ROOT, stdio: 'inherit' });
  }
  const chapter = readJson(path.join(FIXTURE, 'chapters', 'MATH-101.C1.json'));
  const context = await browser.newContext({ ...VIEWPORTS[name], colorScheme: scheme, locale: 'fr-FR', serviceWorkers: 'block' });
  await serveContent(context, path.resolve(FIXTURE));
  const page = await context.newPage();
  const where = `${name}-${scheme}-cartes`;
  watchConsole(page, where);
  const shoot = shooter(page, `${name}-${scheme}-cartes`);
  const shootChecked = async (what) => { await shoot(what); await checkOverflow(page, `${where} ${what}`); };
  await page.goto(BASE + `#/lecon/${chapter.id}`);
  await page.waitForSelector('.qa-stage article.qa-card');
  const s1 = chapter.sections[0].cards;
  const byKind = (kind) => s1.find((c) => c.kind === kind)?.id;
  const plans = {
    [byKind('predire')]: 'sure-wrong-right',
    [s1.find((c) => c.kind === 'explication' && c.ref)?.id]: 'wrong-wrong',
    [byKind('piege')]: 'right',
    [byKind('serie')]: 'wrong-right',
    [byKind('python')]: 'wrong-right',
    [byKind('exemple')]: 'wrong-right',
  };
  const end = await playSection(page, chapter, plans, shootChecked);
  await shoot('fin-de-section');
  if (end.slot !== 'section_end') fail(`${where} : la fin de section n'apparaît pas`);
  // The `sinon` card must have been shown (the series had an error).
  const events = await page.evaluate(async () => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const db = open.result;
    const all = await new Promise((resolve) => { const r = db.transaction('events').objectStore('events').getAll(); r.onsuccess = () => resolve(r.result); });
    db.close();
    return all;
  });
  const kinds = events.reduce((acc, e) => ({ ...acc, [e.kind]: (acc[e.kind] ?? 0) + 1 }), {});
  console.log(`  ok     événements écrits : ${JSON.stringify(kinds)}`);
  const sinon = s1.find((c) => c.only_if_error);
  if (sinon && !events.some((e) => e.payload.card_id === sinon.id && e.kind === 'card_answered')) {
    fail(`${where} : la carte « sinon » aurait dû s'afficher après l'erreur de la série`);
  }
  for (const e of events) {
    if (e.schema_v !== 3 || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{6}Z$/.test(e.ts) || !e.event_id) fail(`${where} : enveloppe d'événement invalide ${JSON.stringify(e).slice(0, 120)}`);
  }
  // Jump to the mission's return (after its section): the earlier estimate is shown, then graded.
  await page.evaluate(async (chapterId) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const tx = open.result.transaction('kv', 'readwrite');
    tx.objectStore('kv').put({ key: `pos:${chapterId}`, value: { key: `${chapterId}#retour`, section: 4, index: -1, sections: 6, cards: 0, section_title: '', ts: '' } });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    open.result.close();
  }, chapter.id);
  await page.reload();
  await page.waitForSelector('article[data-kind="mission-retour"]');
  await settle(page);
  await shoot('mission-retour');
  await answerQuestion(page, chapter.questions[chapter.mission.ref], 'right', shoot, 'mission-retour');
  await auditText(page, `${where} mission`);
  await context.close();
}

// ---- performance ---------------------------------------------------------------------------------------

function initialAssets() {
  const html = fs.readFileSync(path.join(APP, 'dist', 'index.html'), 'utf8');
  const js = [...html.matchAll(/<script[^>]+src="\.?\/?([^"]+\.js)"/g), ...html.matchAll(/<link[^>]+rel="modulepreload"[^>]+href="\.?\/?([^"]+\.js)"/g)].map((m) => m[1]);
  const css = [...html.matchAll(/<link[^>]+rel="stylesheet"[^>]+href="\.?\/?([^"]+\.css)"/g)].map((m) => m[1]);
  const size = (files) => files.reduce((acc, f) => {
    const data = fs.readFileSync(path.join(APP, 'dist', f));
    return { raw: acc.raw + data.length, gzip: acc.gzip + zlib.gzipSync(data, { level: 9 }).length };
  }, { raw: 0, gzip: 0 });
  return { js: size([...new Set(js)]), css: size([...new Set(css)]), files: [...new Set(js)] };
}

/** A small static server of app/dist with gzip, as a host would serve it (vite preview does not compress). */
function gzipServer(port) {
  const dist = path.join(APP, 'dist');
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
    '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
  const cache = new Map();
  const server = http.createServer((req, res) => {
    let rel = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    if (rel.endsWith('/')) rel += 'index.html';
    const file = path.join(dist, rel);
    if (!file.startsWith(dist) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    const type = types[path.extname(file)] ?? 'application/octet-stream';
    const compress = /json|javascript|css|html|svg/.test(type) && /gzip/.test(req.headers['accept-encoding'] ?? '');
    if (!cache.has(file)) cache.set(file, zlib.gzipSync(fs.readFileSync(file), { level: 6 }));
    const body = compress ? cache.get(file) : fs.readFileSync(file);
    res.writeHead(200, { 'Content-Type': type, ...(compress ? { 'Content-Encoding': 'gzip' } : {}), 'Content-Length': body.length });
    res.end(body);
  });
  return new Promise((resolve) => server.listen(port, () => resolve(server)));
}

// Simulated networks: « 4G » of WebPageTest (9 Mbit/s down, 170 ms RTT) and « Slow 4G » of Lighthouse
// (1.6 Mbit/s down, 150 ms RTT), the harder of the two.
const NETWORKS = {
  '4g': { latency: 170, downloadThroughput: 9e6 / 8, uploadThroughput: 9e6 / 8 },
  'slow-4g': { latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 },
};

async function firstCardTime(browser, url, chapterId, throttle) {
  const context = await browser.newContext({ ...VIEWPORTS.phone, locale: 'fr-FR' });
  const page = await context.newPage();
  if (throttle) {
    const cdp = await context.newCDPSession(page);
    await cdp.send('Network.enable');
    await cdp.send('Network.emulateNetworkConditions', { offline: false, ...NETWORKS[throttle] });
  }
  // The moment the first card enters the page, noted in the page itself (not after Playwright's polling).
  await page.addInitScript(() => {
    new MutationObserver((_, observer) => {
      if (document.querySelector('.qa-stage article.qa-card')) {
        window.__qaFirstCard = Math.round(performance.now());
        observer.disconnect();
      }
    }).observe(document, { subtree: true, childList: true });
  });
  await page.goto(url + `#/lecon/${chapterId}`);
  await page.waitForSelector('.qa-stage article.qa-card', { timeout: 60000 });
  const ms = await page.evaluate(() => window.__qaFirstCard ?? Math.round(performance.now()));
  const bytes = await page.evaluate(() => performance.getEntriesByType('resource').reduce((n, e) => n + (e.transferSize || 0), 0)
    + (performance.getEntriesByType('navigation')[0]?.transferSize ?? 0));
  await context.close();
  return { ms, bytes };
}

async function reducedMotion(browser) {
  const context = await browser.newContext({ ...VIEWPORTS.phone, reducedMotion: 'reduce', locale: 'fr-FR' });
  const page = await context.newPage();
  await page.goto(BASE + '#/');
  await page.waitForSelector('.qa-goal');
  const shift = await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--qa-shift').trim());
  if (shift !== '0px') fail(`mouvement réduit : --qa-shift vaut « ${shift} » (attendu 0px)`);
  else console.log('  ok     mouvement réduit : aucun déplacement, fondus seulement');
  await context.close();
}

// ---- main ------------------------------------------------------------------------------------------------

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  for (const file of fs.readdirSync(OUT)) if (file.endsWith('.png')) fs.rmSync(path.join(OUT, file));
  const manifest = readJson(path.join(CONTENT, 'manifest.json'));
  const browser = await chromium.launch();
  const runs = [['phone', 'light'], ['phone', 'dark'], ['desktop', 'light'], ['desktop', 'dark']]
    .filter(([n, s]) => !ONLY || ONLY.split(',').includes(`${n}-${s}`));
  try {
    for (const [name, scheme] of runs) {
      console.log(`\n${name} ${scheme} : première section de ${firstMathChapter(manifest)}`);
      await scenarioReal(browser, name, scheme, manifest);
      console.log(`${name} ${scheme} : cartes écrites à la main (contenu de test)`);
      await scenarioFixture(browser, name, scheme);
    }
    await reducedMotion(browser);
    if (PERF) {
      const assets = initialAssets();
      console.log(`\nJS initial : ${(assets.js.raw / 1024).toFixed(1)} Ko, ${(assets.js.gzip / 1024).toFixed(1)} Ko gzip (${assets.files.join(', ')})`);
      console.log(`CSS initial : ${(assets.css.raw / 1024).toFixed(1)} Ko, ${(assets.css.gzip / 1024).toFixed(1)} Ko gzip`);
      if (assets.js.gzip > 200 * 1024) fail('JS initial au-dessus de 200 Ko gzip');
      const chapterId = firstMathChapter(manifest);
      const local = await firstCardTime(browser, BASE, chapterId, false);
      console.log(`Première carte (aperçu Vite, sans limite de réseau) : ${local.ms} ms, ${(local.bytes / 1024).toFixed(0)} Ko transférés`);
      const server = await gzipServer(4174);
      try {
        const g = await firstCardTime(browser, 'http://localhost:4174/', chapterId, false);
        console.log(`Première carte (serveur gzip, sans limite) : ${g.ms} ms, ${(g.bytes / 1024).toFixed(0)} Ko transférés`);
        const g4 = await firstCardTime(browser, 'http://localhost:4174/', chapterId, '4g');
        console.log(`Première carte (serveur gzip, 4G simulée, 9 Mbit/s, 170 ms) : ${g4.ms} ms, ${(g4.bytes / 1024).toFixed(0)} Ko transférés`);
        if (g4.ms > 2000) fail(`première carte en 4G simulée : ${g4.ms} ms (cible 2 000 ms)`);
        const slow = await firstCardTime(browser, 'http://localhost:4174/', chapterId, 'slow-4g');
        console.log(`Première carte (serveur gzip, 4G lente simulée, 1,6 Mbit/s, 150 ms) : ${slow.ms} ms, ${(slow.bytes / 1024).toFixed(0)} Ko transférés`);
        if (slow.ms > 2000) note(`première carte en 4G lente simulée : ${slow.ms} ms (cible 2 000 ms en 4G)`);
      } finally {
        server.close();
      }
    }
  } finally {
    await browser.close();
  }
  console.log(`\n${shots.length} captures dans ${OUT}`);
  console.log(AXE ? `axe-core : ${axeRuns} écrans analysés (WCAG 2.1 A et AA)` : 'axe-core absent : audit d\'accessibilité non fait (--axe <axe.min.js>)');
  const distinctNotes = [...new Set(notes)];
  if (distinctNotes.length) console.log(`${distinctNotes.length} remarque(s) sur le contenu (codes de module dans le texte des leçons)`);
  if (failures.length) {
    console.log(`\n${failures.length} échec(s) :`);
    for (const f of [...new Set(failures)]) console.log('  - ' + f);
    process.exitCode = 1;
  } else {
    console.log('Aucun échec.');
  }
}

// Run as a script; imported (e2e/journee.mjs), it only lends its helpers.
if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
  });
}

export {
  VIEWPORTS, PRIMARY, failures, notes, fail, note, readJson, findCard, auditText, checkOverflow, primaryLabel, clickPrimary,
  settle, wrongValue, rightValue, fillParts, answerQuestion, currentCard, waitForChange, playCard, playSection,
  watchConsole, serveContent, initialAssets, gzipServer, NETWORKS, firstCardTime, waitTrue, hasDatabase,
};
