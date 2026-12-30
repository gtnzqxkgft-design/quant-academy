#!/usr/bin/env node
// The notebook (screens/notebook) in a real browser, clock under control: a mistake recognised by the grader is kept with the
// answer and the words of the teacher, three questions are asked again, one day right is not enough, the line closes on the
// next one. Phone 390 × 844 and desktop 1 440 × 900.
//
//   cd app && npm run build && (npx vite preview --port 4700 --strictPort &)
//   node e2e/carnet.mjs [--url http://localhost:4700/] [--out <dossier des captures>]
//
// Exit code 1 when a check fails.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { failures, fail, checkOverflow, answerQuestion, clickPrimary, settle, readJson } from './parcours.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node-tools/node_modules/playwright'); }
const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const arg = (name, fallback) => { const k = process.argv.indexOf(`--${name}`); return k >= 0 ? process.argv[k + 1] : fallback; };
const BASE = arg('url', 'http://localhost:4700/');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'carnet')));
const ok = (message) => console.log(`  ok     ${message}`);
const check = (value, message) => (value ? ok(message) : fail(message));

const CHAPTER = 'MATH-101.C1';
const practice = readJson(path.join(APP, 'public/content/chapters', `${CHAPTER}.practice.json`));
const notions = readJson(path.join(APP, 'public/content/manifest.json')).modules.flatMap((m) => m.chapitres).find((c) => c.id === CHAPTER).notions;

/** A question of the reviews with one part and a recognised wrong answer: what the student « answered ». */
function mistake() {
  for (const notion of notions) {
    for (const item of notion.pool) {
      const q = practice.questions[item];
      if (!q || q.parts.length !== 1) continue;
      const trap = (q.parts[0].pieges ?? []).find((t) => t.retour_html && typeof t.reponse === 'string' && /^-?\d+$/.test(t.reponse));
      if (trap) return { notion, item, part: q.parts[0].id, trap };
    }
  }
  throw new Error('aucune question avec un piège simple');
}

async function write(page, list) {
  await page.evaluate(async (events) => {
    const open = indexedDB.open('quant-academy-v2');
    await new Promise((resolve) => { open.onsuccess = resolve; });
    const tx = open.result.transaction('events', 'readwrite');
    for (const e of events) tx.objectStore('events').put({ event_id: crypto.randomUUID(), user_id: 'default', module_id: null, ref_id: null, schema_v: 3, ...e });
    await new Promise((resolve) => { tx.oncomplete = resolve; });
    open.result.close();
  }, list);
}

/** The three questions, right at the first try. */
async function session(page) {
  let asked = 0;
  while (await page.locator('[data-kind="carnet"]').count()) {
    const item = await page.locator('[data-kind="carnet"]').getAttribute('data-item');
    await answerQuestion(page, practice.questions[item], 'right', async () => {}, `carnet ${item}`);
    asked += 1;
    await clickPrimary(page);
    await page.waitForFunction((id) => document.querySelector('[data-kind="carnet"]')?.dataset.item !== id, item);
  }
  await page.waitForSelector('[data-kind="carnet-bilan"]');
  return asked;
}

async function run(browser, name, viewport, touch) {
  console.log(`\ncarnet ${name}`);
  const context = await browser.newContext({ viewport, hasTouch: touch, isMobile: touch, locale: 'fr-FR', timezoneId: 'Europe/Paris', serviceWorkers: 'block' });
  const page = await context.newPage();
  page.on('pageerror', (e) => fail(`${name} : erreur de page ${e.message}`));
  const shoot = async (n) => { await settle(page); await page.screenshot({ path: path.join(OUT, `${name}-${n}.png`) }); await checkOverflow(page, `${name} ${n}`); };
  await page.clock.install({ time: new Date('2026-12-28T10:00:00+01:00') });
  await page.goto(`${BASE}#/carnet`);
  await page.getByText('Pas encore d\'erreur notée.').waitFor();
  ok('vide au départ, sans ligne ni conseil');
  const m = mistake();
  await write(page, [{ ts: '2026-12-27T10:00:00.000000Z', kind: 'exercise_answered', payload: { question_id: m.item, raw: { [m.part]: m.trap.reponse }, statut: 'incorrect', essai: 1,
    confiance: 'sur', error_tag: m.trap.erreur, indices: 0, duree_ms: 9000, final: false, kp: m.notion.id, jumelle: false } }]);
  await page.reload();
  const line = page.locator('.qa-carnet-ligne');
  await line.locator('.qa-carnet-dit').first().waitFor();
  const text = (await line.innerText()).replace(/\s+/g, ' ');
  check(await line.count() === 1 && text.includes(m.notion.titre), `une ligne : « ${m.notion.titre} »`);
  check(text.includes(`Ta réponse ${m.trap.reponse}`), `la réponse donnée est montrée (${m.trap.reponse})`);
  check(text.includes('Le prof') && text.includes('en étant sûr'), 'les mots du prof et la certitude aussi');
  await line.locator('summary').click();
  check(await line.locator('.qa-carnet-solution .qa-prose').last().isVisible(), 'la solution se déplie');
  await shoot('ligne');
  await line.getByRole('link', { name: 'Trois questions' }).click();
  await page.waitForSelector('[data-kind="carnet"]');
  const first = await page.locator('[data-kind="carnet"]').getAttribute('data-item');
  check(first !== m.item, `une autre question que celle ratée (${m.item} puis ${first})`);
  await shoot('question');
  const asked = await session(page);
  check(asked === 3, `${asked} questions posées`);
  check((await page.locator('[data-kind="carnet-bilan"]').innerText()).includes('3 sur 3'), 'bilan : 3 sur 3 du premier coup');
  await shoot('bilan');
  // The error is of the day before: three right answers today close the line.
  await clickPrimary(page);
  await page.getByText('Tout est corrigé.').waitFor();
  check(await page.locator('.qa-carnet-fermees').count() === 1, 'juste un autre jour que l\'erreur : la ligne se ferme');
  // A new error today, right again at once: open until another day.
  await write(page, [
    { ts: '2026-12-28T10:00:00.000000Z', kind: 'exercise_answered', payload: { question_id: m.item, raw: { [m.part]: m.trap.reponse }, statut: 'incorrect', essai: 1, confiance: 'hesitant', error_tag: m.trap.erreur, indices: 0, duree_ms: 1, final: false, kp: m.notion.id, jumelle: false } },
    ...['01', '02'].map((s) => ({ ts: `2026-12-28T10:00:${s}.000000Z`, kind: 'exercise_answered', payload: { question_id: first, raw: {}, statut: 'correct', essai: 1, confiance: 'sur', error_tag: null, indices: 0, duree_ms: 1, final: true, kp: m.notion.id, jumelle: false } }))]);
  await page.reload();
  await line.waitFor();
  check((await line.innerText()).includes('Encore une fois un autre jour'), 'juste le jour même : la ligne reste ouverte');
  await page.goto(`${BASE}#/`);
  await page.locator('.qa-goal, [data-action="carnet"]').first().waitFor();
  if (await page.locator('.qa-goal').count()) await page.locator('.qa-goal').first().click();
  await page.waitForSelector('[data-action="carnet"]');
  check((await page.locator('[data-genre="erreur"]').innerText()).includes('Ratée 2 fois'), 'l\'accueil montre l\'erreur à corriger');
  await context.close();
}

fs.mkdirSync(OUT, { recursive: true });
const browser = await playwright.chromium.launch();
await Promise.all([run(browser, 'phone', { width: 390, height: 844 }, true), run(browser, 'desktop', { width: 1440, height: 900 }, false)]);
await browser.close();
console.log(failures.length ? `\n${failures.length} échec(s)` : '\nAucun échec.');
process.exit(failures.length ? 1 : 0);
