#!/usr/bin/env node
// PNG icons of the installable app (lot C), drawn by Chromium from the SVG sources of public/icons/:
//   icone.svg            rounded tile, transparent corners   -> icone-192.png, icone-512.png (purpose any)
//   icone-maskable.svg   full bleed, drawing in the safe zone -> icone-maskable-192.png, icone-maskable-512.png
//                                                               apple-touch-icon.png (180, iOS rounds it)
// The PNG files are committed; run this again only when a source changes:
//
//   node e2e/icones.mjs

import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
let playwright;
try {
  playwright = require('playwright');
} catch {
  playwright = require('/opt/node-tools/node_modules/playwright');
}

const DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'public', 'icons');
const JOBS = [
  ['icone.svg', 'icone-192.png', 192],
  ['icone.svg', 'icone-512.png', 512],
  ['icone-maskable.svg', 'icone-maskable-192.png', 192],
  ['icone-maskable.svg', 'icone-maskable-512.png', 512],
  ['icone-maskable.svg', 'apple-touch-icon.png', 180],
];

const browser = await playwright.chromium.launch();
const page = await browser.newPage({ deviceScaleFactor: 1 });
for (const [source, target, size] of JOBS) {
  const svg = fs.readFileSync(path.join(DIR, source), 'utf8').replace('<svg ', `<svg width="${size}" height="${size}" `);
  await page.setViewportSize({ width: size, height: size });
  await page.setContent(`<!doctype html><html><body style="margin:0;background:transparent">${svg}</body></html>`);
  await page.screenshot({ path: path.join(DIR, target), omitBackground: true, clip: { x: 0, y: 0, width: size, height: size } });
  console.log(`${target}  ${size} × ${size}  ${fs.statSync(path.join(DIR, target)).size} octets`);
}
await browser.close();
