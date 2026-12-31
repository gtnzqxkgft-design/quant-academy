#!/usr/bin/env node
// The library (#/cours) in a real browser: the tab, the subjects, the shelves, the search, one module, the way back to the
// place left. Phone 390 × 844 light and dark, small phone 320 × 640, desktop 1 280 × 800.
//
//   cd app && npm run build && (npx vite preview --port 4395 --strictPort &)
//   node e2e/cours.mjs [--url http://localhost:4395/] [--out <dossier des captures>]
//
// Exit code 1 when a check fails.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { failures, fail, readJson, auditText, checkOverflow } from './parcours.mjs';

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
const BASE = arg('url', 'http://localhost:4395/');
const OUT = path.resolve(arg('out', path.join(APP, 'test-results', 'cours')));
const MANIFEST = readJson(path.join(APP, 'dist', 'content', 'manifest.json'));
const LANGUES = readJson(path.join(APP, 'dist', 'content', 'langues', 'index.json'));
const READY = MANIFEST.modules.filter((module) => module.chapitres.some((chapter) => chapter.n_cards > 0));
const DEVICES = {
  phone: { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, colorScheme: 'light' },
  sombre: { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, colorScheme: 'dark' },
  petit: { viewport: { width: 320, height: 640 }, hasTouch: true, isMobile: true, colorScheme: 'light' },
  bureau: { viewport: { width: 1280, height: 800 }, colorScheme: 'light' },
};
const check = (good, what, why = '') => (good ? console.log('  ok     ' + what) : fail(`${what}${why ? ` : ${why}` : ''}`));

/** Every link and button of the screen is wide and high enough for a thumb. */
async function thumbs(page, where) {
  const small = await page.locator('.qa-main a:visible, .qa-main button:visible, .qa-main summary:visible').evaluateAll((els) => els
    .map((el) => ({ text: (el.getAttribute('aria-label') ?? el.textContent).trim().slice(0, 40), r: el.getBoundingClientRect() }))
    .filter(({ r }) => r.height < 43.5 || r.width < 43.5).map(({ text, r }) => `${text} ${Math.round(r.width)}×${Math.round(r.height)}`));
  check(small.length === 0, `${where} : tout se touche au pouce`, small.join(', '));
}

/** No title of a cover or of a tile is cut. */
async function covers(page, where) {
  const cut = await page.locator('.qa-cover:visible, .qa-tile:visible').evaluateAll((els) => els.filter((el) => {
    const box = el.getBoundingClientRect();
    return [...el.querySelectorAll('.qa-cover-title, .qa-tile-name, .qa-tile-meta')].some((t) => { const r = t.getBoundingClientRect(); return t.scrollWidth > t.clientWidth + 1 || r.top < box.top || r.bottom > box.bottom || r.right > box.right; });
  }).map((el) => el.textContent.trim().slice(0, 60)));
  check(cut.length === 0, `${where} : aucun titre coupé`, cut.join(' | '));
  // The drawing fills its tile: what counts is what it paints, looked for under the letters every few pixels.
  const over = await page.locator('.qa-tile:visible, .qa-cover:visible').evaluateAll((els) => {
    const ART = '.qa-tile-art, .qa-cover-art, .qa-cover-sign, .qa-scene';
    const paint = document.createElement('style');
    paint.textContent = `:is(${ART}), :is(${ART}) * { pointer-events: visiblePainted !important; }`;
    document.head.append(paint);
    const from = [scrollX, scrollY];
    const found = els.filter((el) => {
      el.scrollIntoView({ block: 'center', behavior: 'instant' });
      return [...el.querySelectorAll('.qa-cover-title, .qa-tile-name, .qa-tile-meta')].some((t) => {
        const range = document.createRange(); range.selectNodeContents(t);
        return [...range.getClientRects()].some((r) => {
          for (let y = r.top + 4; y < r.bottom - 3; y += 5) for (let x = r.left + 1; x < r.right; x += 6) {
            if (document.elementsFromPoint(x, y).some((one) => one instanceof SVGGeometryElement && one.closest(ART) && el.contains(one))) return true;
          }
          return false;
        });
      });
    }).map((el) => el.textContent.trim().slice(0, 60));
    paint.remove(); scrollTo(from[0], from[1]);
    return found;
  });
  check(over.length === 0, `${where} : aucun dessin sous un titre`, over.join(' | '));
}

async function audit(page, where) {
  await auditText(page, where);
  await checkOverflow(page, where);
  const codes = await page.locator('.qa-main').evaluate((el) => el.innerText.match(/\b[A-Z]{2,5}-\d{3}\b/g));
  check(!codes, `${where} : aucun code de module à l'écran`, String(codes));
}

async function run(browser, name) {
  console.log(`\n== ${name}`);
  const context = await browser.newContext({ ...DEVICES[name], locale: 'fr-FR', timezoneId: 'Europe/Paris', reducedMotion: 'reduce' });
  const page = await context.newPage();
  page.setDefaultTimeout(8000);
  page.on('console', (m) => { if (m.type() === 'error') fail(`${name} : console « ${m.text()} »`); });
  page.on('pageerror', (e) => fail(`${name} : erreur JavaScript « ${e.message} »`));
  let n = 0;
  const shoot = async (what, full = false) => { n += 1; await page.screenshot({ path: path.join(OUT, `${name}-${String(n).padStart(2, '0')}-${what}.png`), fullPage: full }); };
  const nav = name === 'bureau' ? '.qa-rail' : '.qa-tabbar';

  await page.goto(BASE);
  await page.locator('.qa-goal').first().click();
  await page.locator('[data-explore] .qa-tile').first().waitFor();
  const seen = await page.locator('[data-action="bibliotheque"]').boundingBox();
  check(seen !== null && (page.viewportSize().width < 360 || seen.y + seen.height < page.viewportSize().height), 'le bouton « Tous les cours » est au premier écran de l\'accueil', JSON.stringify(seen));
  await audit(page, 'accueil');
  await covers(page, 'accueil');
  await shoot('accueil', true);

  await page.locator(`${nav} a`, { hasText: /^Cours$/ }).click();
  await page.locator('.qa-lib[data-modules]').waitFor();
  check(await page.locator(`${nav} a[aria-current="page"]`).textContent() === 'Cours', 'l\'onglet Cours est allumé');
  // A shelf shows its first covers, and « Tout voir » opens the whole subject: every written module is on one of these pages.
  const shelves = await page.locator('.qa-shelf:not([data-shelf])').evaluateAll((all) => all.map((one) => one.querySelectorAll('[data-module], [data-semaine]').length));
  check(shelves.length > 0 && shelves.every((n) => n > 0 && n <= 8), 'chaque rayon montre ses premiers cours, huit au plus', shelves.join(' '));
  const weeks = LANGUES.langues.find((one) => one.code === 'zh').semaines.length;
  check(await page.locator('[data-semaine]').count() === Math.min(8, weeks) && await page.locator('.qa-lib a[href$="/langues/zh"]', { hasText: `Tout voir (${weeks})` }).count() === 1, `les ${weeks} semaines de chinois aussi`);
  const subjects = await page.locator('.qa-lib a[href*="/cours/matiere/"]').evaluateAll((all) => [...new Set(all.map((one) => one.getAttribute('href')))]);
  const shown = [];
  for (const href of subjects) {
    await page.goto(BASE + href);
    await page.locator(`.qa-lib[data-domain="${href.split('/').pop()}"] :is([data-module], [data-rayon])`).first().waitFor();
    // A subject with rooms (salles.toml): its courses are on the shelves, one page each.
    const rayons = await page.locator('.qa-rayons a').evaluateAll((all) => all.map((one) => one.getAttribute('href')));
    if (rayons.length > 0) {
      await audit(page, `salles de ${href.split('/').pop()}`);
      for (const rayon of rayons) {
        await page.goto(BASE + rayon);
        await page.locator(`.qa-lib[data-rayon="${rayon.split('/').pop()}"]`).waitFor();
        shown.push(...await page.locator('.qa-lib [data-module]').evaluateAll((els) => els.map((el) => el.dataset.module)));
      }
      await audit(page, 'un rayon');
      const last = rayons.at(-1).split('/').pop();
      check(await page.locator('.qa-voisins a').count() === 1 && await page.locator('.qa-modhead img').evaluate((img) => img.complete && img.naturalWidth > 0), `le dernier rayon (${last}) a son image, et un seul voisin`);
      continue;
    }
    shown.push(...await page.locator('.qa-lib [data-module]').evaluateAll((els) => els.map((el) => el.dataset.module)));
  }
  const missing = READY.filter((module) => !shown.includes(module.id)).map((module) => module.id);
  check(missing.length === 0, `les ${READY.length} modules rédigés sont dans les ${subjects.length} matières`, missing.join(' '));
  await page.goto(BASE + '#/cours');
  await page.locator('.qa-lib[data-modules]').waitFor();
  await audit(page, 'bibliothèque');
  await covers(page, 'bibliothèque');
  await thumbs(page, 'bibliothèque');
  await shoot('bibliotheque', true);

  // The search: a notion, a word that is nowhere, then back to the shelves.
  const field = page.locator('.qa-search input');
  await field.fill('derivee');
  await page.locator('[data-found]').first().waitFor();
  check((await page.locator('[data-found]').first().innerText()).toLocaleLowerCase('fr').includes('dérivée'), '« derivee » trouve les dérivées, sans accent');
  await audit(page, 'recherche');
  await shoot('recherche');
  // What is not written yet waits behind one tap; a course opened from here offers the way back to its results.
  await field.fill('gestion');
  await page.locator('[data-found]').first().waitFor();
  const choice = page.getByRole('group', { name: 'Résultats à montrer' }).getByRole('button');
  if (await choice.count() === 2) {
    const few = await page.locator('[data-found]').count();
    check(!(await page.locator('.qa-lib').innerText()).includes('pas encore rédigé'), 'la recherche montre d\'abord ce qui est disponible');
    await choice.nth(1).click();
    check(await page.locator('[data-found]').count() > few, '« Tout » ajoute ce qui n\'est pas encore rédigé');
    await choice.nth(0).click();
  } else check(false, 'le filtre « Disponibles maintenant » est proposé');
  await field.fill('derivee');
  await page.locator('[data-found]:not([data-found*="."])').first().click();
  await page.locator('.qa-lib-module').waitFor();
  await page.locator('.qa-back', { hasText: 'Résultats pour « derivee »' }).click();
  await page.locator('[data-found]').first().waitFor();
  check(await field.inputValue() === 'derivee', 'le retour rend les résultats de la recherche');
  await field.fill('zzzz');
  check(await page.locator('.qa-lib .qa-notice-neutral').innerText().then((text) => text.includes('zzzz')), 'un mot introuvable est dit');
  await page.locator('.qa-search button').click();
  check(await page.locator('.qa-shelf').count() > 0 && await field.evaluate((el) => document.activeElement === el), 'effacer rend les rayons et garde le champ');

  // One module, begun, then the way back to the same place.
  const book = page.locator('.qa-shelf [data-module="PHYS-102"]').first();
  await book.scrollIntoViewIfNeeded();
  await page.waitForTimeout(150);
  const y = await page.evaluate(() => scrollY);
  await book.click();
  await page.locator('.qa-lib-module[data-module="PHYS-102"]').waitFor();
  check(await page.evaluate(() => scrollY) === 0, 'la page du module s\'ouvre en haut');
  const chapters = MANIFEST.modules.find((module) => module.id === 'PHYS-102').chapitres;
  check(await page.locator('[data-chapter]').count() === chapters.filter((one) => one.n_cards > 0).length, `ses ${chapters.length} chapitres sont là`);
  check(await page.locator('.qa-ways').first().locator('a').allTextContents().then((all) => all.join()) === 'Exercices,Quiz,Cours écrit', 'exercices, quiz et cours écrit s\'ouvrent directement');
  await audit(page, 'module');
  await thumbs(page, 'module');
  await shoot('module', true);
  await page.goBack();
  await page.locator('.qa-lib[data-modules]').waitFor();
  await page.waitForTimeout(200);
  const back = await page.evaluate(() => scrollY);
  check(Math.abs(back - y) < 4, 'le retour rend la bibliothèque où elle était', `${y} puis ${back}`);
  await page.goForward();
  await page.locator('[data-action="ouvrir"]').click();
  await page.locator('.qa-lesson').waitFor();
  check(page.url().endsWith('#/lecon/PHYS-102.C1'), 'le bouton ouvre le premier chapitre', page.url());

  // One subject: what is ready, what is not written yet, and a module without a lesson.
  await page.goto(`${BASE}#/cours/matiere/finance`);
  await page.locator('.qa-lib[data-domain="finance"]').waitFor();
  await page.locator('.qa-lib details summary').first().click();
  await audit(page, 'matière');
  await covers(page, 'matière');
  await thumbs(page, 'matière');
  await shoot('matiere', true);
  await page.locator('.qa-coming-list a').first().click();
  await page.locator('.qa-lib-module[data-state="fiche"]').waitFor();
  check(await page.locator('[data-action="ouvrir"]').count() === 0 && await page.locator('.qa-goals li').count() > 0, 'un module pas encore rédigé le dit, et dit ce qu\'il apprendra');
  await audit(page, 'module à venir');
  await shoot('module-a-venir', true);
  // Every language has its place: the written one opens its course, the others say that theirs is not written.
  await page.goto(`${BASE}#/langues`);
  await page.locator('.lg-carte').first().waitFor();
  const tried = LANGUES.langues.filter((one) => one.fiche).map((one) => one.fiche);     // one first day to try, the rest to come
  const planned = [...(LANGUES.a_venir ?? []), ...tried];
  check(planned.length > 0 && await page.locator('.lg-carte').count() === planned.length && await page.locator('a[data-action="ouvrir"][href$="/langues/zh"]').count() === 1, `${planned.length} langues prévues, et le chinois à ouvrir`);
  await shoot('langues', true);
  for (const langue of planned) {
    await page.locator(`.lg-carte[data-langue="${langue.code}"]`).click();
    await page.locator(`[data-fiche="${langue.code}"]`).waitFor();
    const sample = tried.includes(langue);
    check(await page.locator(`[data-etat="${sample ? 'exemple' : 'a-venir'}"]`).count() === 1 && await page.locator('[data-action="essayer"]').count() === (sample ? 1 : 0) && await page.locator('.lg-chemin > li').count() === langue.etapes.length
      && await page.locator(`header bdi[lang="${langue.lang}"][dir="${langue.sens}"]`).count() === 1, `la fiche ${langue.titre} dit ce qui est écrit`);
    if (langue.sens === 'rtl') await audit(page, `fiche ${langue.code}`);
    await page.locator('.lg-retour').click();
    await page.locator('.lg-carte').first().waitFor();
  }
  await page.goto(`${BASE}#/cours/RIEN-999`);
  check(await page.getByText('Cette page n\'existe pas.').waitFor().then(() => true), 'une adresse inconnue le dit');
  await context.close();
}

fs.mkdirSync(OUT, { recursive: true });
const browser = await playwright.chromium.launch();
const ONLY = arg('only', '').split(',').filter(Boolean);
await Promise.all(Object.keys(DEVICES).filter((name) => !ONLY.length || ONLY.includes(name)).map((name) => run(browser, name).catch((e) => fail(`${name} : ${e.message.split('\n')[0]}`))));
await browser.close();
console.log(failures.length ? `\n${failures.length} échec(s)\n- ${failures.join('\n- ')}` : '\naucun échec');
process.exit(failures.length ? 1 : 0);
