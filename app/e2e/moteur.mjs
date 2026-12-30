// The engine that questions a PDF (#/studio/document), in a real browser: the example, an answer, a silence, a PDF of the student,
// a file that is not one, the document found again after a reload, and the same thing without a network.
//
//   node e2e/moteur.mjs --url http://localhost:4700/ [--out <captures>]      (from app/)

import fs from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import process from 'node:process';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
let playwright;
try {
  playwright = require('playwright');
} catch {
  playwright = require('/opt/node-tools/node_modules/playwright');
}
const { chromium } = playwright;

const arg = (name, other) => { const k = process.argv.indexOf(`--${name}`); return k < 0 ? other : process.argv[k + 1]; };
const URL_APP = arg('url', 'http://localhost:4700/');
const OUT = arg('out', '');
const PDF = fileURLToPath(new URL('../../moteur/exemples/droit-ia.pdf', import.meta.url));
let failed = 0;
const check = (ok, text) => { console.log(`  ${ok ? 'ok    ' : 'ÉCHEC '} ${text}`); if (!ok) failed += 1; };

const browser = await chromium.launch();
for (const [name, options] of Object.entries({
  telephone: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }, bureau: { viewport: { width: 1440, height: 900 } } })) {
  console.log(name);
  const context = await browser.newContext(options);
  const page = await context.newPage();
  const asked = [];
  page.on('pageerror', (error) => check(false, `erreur de page : ${error.message.slice(0, 200)}`));
  page.on('request', (request) => { if (new URL(request.url()).origin !== new URL(URL_APP).origin && !/^(data|blob):/.test(request.url())) asked.push(request.url()); });
  const shoot = async (what) => {
    if (!OUT) return;
    fs.mkdirSync(OUT, { recursive: true });
    await page.waitForTimeout(500);
    const wide = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    check(!wide, `${what} : rien ne dépasse`);
    await page.screenshot({ path: path.join(OUT, `${what}-${name}.png`), fullPage: name === 'telephone' });
  };
  const ask = async (question) => {
    await page.locator('.qa-moteur-question input').fill(question);
    await page.locator('[data-action="chercher"]').click();
    await page.locator('[data-action="chercher"]:not([aria-busy])').waitFor();
    return page.locator('.qa-moteur-reponse').innerText();
  };
  const ready = () => page.locator('.qa-interroger[data-etat="pret"]').waitFor({ timeout: 120_000 });

  await page.goto(`${URL_APP}#/studio/document`);
  await page.locator('.qa-interroger[data-etat="vide"]').waitFor({ timeout: 120_000 });
  await shoot('1-choix');
  await page.locator('[data-action="exemple"]').click();
  await ready();
  await shoot('2-pret');
  await page.locator('.qa-moteur-essais button').first().click();
  const cite = page.locator('[data-reponse="citation"]').first();
  await cite.waitFor();
  check(/les vendeurs rachètent tous ensemble/.test(await cite.locator('mark').first().innerText()), 'le short squeeze est cité mot pour mot');
  check(/^Page 4$/m.test(await cite.innerText()), 'avec sa page');
  await shoot('3-reponse');
  check(/Je ne trouve pas/.test(await ask('Qui a créé le premier hedge fund ?')), 'il se tait quand la réponse n\'y est pas');
  await shoot('4-silence');
  check(/Ajoute un mot précis/.test(await ask('Pourquoi ?')), 'une question sans mot précis');

  await page.locator('[data-action="changer"]').click();
  await page.locator('input[type="file"]').setInputFiles({ name: 'faux.pdf', mimeType: 'application/pdf', buffer: Buffer.from('ceci n\'est pas un pdf') });
  await page.locator('.qa-moteur-choix [role="alert"]').waitFor({ timeout: 60_000 });
  check(/pas un PDF lisible/.test(await page.locator('.qa-moteur-choix').innerText()), 'un faux PDF est refusé clairement');
  await page.locator('input[type="file"]').setInputFiles(PDF);
  await ready();
  check(await page.locator('.qa-moteur-essais').count() === 0, 'pas de questions toutes faites sur le PDF de l\'étudiant');
  check(/Page 1\b/.test(await ask('Qui est le déployeur ?')), 'une question à son propre PDF');
  await page.reload();
  await ready();
  check(/droit-ia/.test(await page.locator('.qa-moteur-document').innerText()), 'le document est retrouvé après une fermeture');
  if (URL_APP.includes('4700')) {                                     // the built app alone works without a network
    await context.setOffline(true);
    check(/six mois/.test(await ask('Combien de temps faut-il garder les journaux ?')), 'sans réseau, il répond encore');
    await context.setOffline(false);
  }
  check(asked.length === 0, `aucune demande à un autre site ${asked.slice(0, 2).join(' ')}`);
  await context.close();
}
await browser.close();
console.log(failed ? `${failed} échec(s)` : 'aucun échec');
process.exit(failed ? 1 : 0);
