/// <reference types="vitest/config" />
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { defineConfig, loadEnv, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';
import { VitePWA } from 'vite-plugin-pwa';

// The card player is a lazy chunk; when the page opens on a lesson (#/lecon/...), index.html preloads it
// together with the chapter, instead of waiting for the main script to ask for it.
function lessonPreload(): Plugin {
  return {
    name: 'qa-lesson-preload',
    apply: 'build',
    transformIndexHtml: {
      order: 'post',
      handler(html, ctx) {
        const chunks = Object.values(ctx.bundle ?? {});
        const lesson = chunks.find((c) => c.type === 'chunk' && c.isDynamicEntry && c.facadeModuleId?.endsWith('/src/screens/Lesson.tsx'));
        if (lesson === undefined || lesson.type !== 'chunk') return html;
        const entry = chunks.find((c) => c.type === 'chunk' && c.isEntry);
        const files = [lesson.fileName, ...lesson.imports].filter((file) => file !== entry?.fileName);
        return html.replace('/*qa-lesson-chunks*/[]', JSON.stringify(files));
      },
    },
  };
}

// Python runs in a worker (src/python/worker.ts), from the slices kept on the device (scripts/python-engine.mjs). Its JavaScript
// also names the whole .wasm, 9,6 Mo that nobody would ever ask for: it stays out of the build.
const withoutWasm = (): Plugin => ({
  name: 'qa-python-without-wasm',
  enforce: 'post',
  generateBundle(_, bundle) {
    for (const file of Object.keys(bundle)) if (/pyodide\.asm-[^/]*\.wasm$/.test(file)) delete bundle[file];
  },
});

let outDir = 'dist';                       // as resolved: the tests build elsewhere (--outDir)
const readOutDir: Plugin = {
  name: 'qa-out-dir',
  apply: 'build',
  configResolved: (config) => { outDir = resolve(config.root, config.build.outDir); },
};

// The icon for iOS home screens (the web manifest covers the others).
function appleTouchIcon(): Plugin {
  return {
    name: 'qa-apple-touch-icon',
    apply: 'build',
    transformIndexHtml: () => [{ tag: 'link', attrs: { rel: 'apple-touch-icon', href: './icons/apple-touch-icon.png' }, injectTo: 'head' }],
  };
}

/** Of a file of the build (the worker is generated last, once every file is written). */
function integrityOf(url: string): string {
  return `sha256-${createHash('sha256').update(readFileSync(resolve(outDir, url))).digest('base64')}`;
}

// Installable app that works offline after a first visit (lot C). The service worker (Workbox, generateSW)
// precaches the app: HTML, every script and style, the fonts in woff2, the icons, the content manifest and the list
// of content files. The app then opens from the device alone, whatever the network does. Chapters (lesson, practice,
// quiz), figures and spreadsheet files are kept by the app itself (src/offline/, docs/quant_academy/V2.md §5.2), one entry
// by version: precached here, they would be on the device twice. Workbox has no route for them, so no limit on their number
// either; public/sw-cours.js shows the figures kept.
// No navigation fallback: the app has one page (hash routing), and ./v1/ (the old version, copied into dist after
// this build) must never be answered by this worker: public/sw-hors-v1.js stops its requests before Workbox sees them.
// Updates are silent: src/ui/pwa.ts.
//
// A new version is installed whole or not at all, and only from its own files: each one has its fingerprint in the
// worker (`integrity`), so a page of the network answering in its place stops the installation and the version in place
// goes on. index.html alone has none, because the host can add a script to it (the toolbar of a preview): sw-cours.js
// reads it instead. A file lost on the way is asked again there, so that it does not cost the whole installation.
// The scripts of the worker itself are asked while it starts, and one that is lost must stop everything: hence
// `inlineWorkboxRuntime`. By default, Workbox asks them from a promise; a network cut right after sw.js then gave a worker
// that « installed » without doing anything, took the place of the good one, and the app no longer opened without the network.
const pwa = VitePWA({
  strategies: 'generateSW',
  registerType: 'prompt',
  injectRegister: false,
  filename: 'sw.js',
  manifestFilename: 'manifest.webmanifest',
  includeAssets: ['favicon.svg', 'icons/apple-touch-icon.png'],
  manifest: {
    id: './',
    name: 'Quant Academy',
    short_name: 'Quant Academy',
    description: 'Maths, physique et espace, informatique et IA, finance : un cours en cartes, une idée et une action à la fois.',
    lang: 'fr',
    dir: 'ltr',
    start_url: './',
    scope: './',
    display: 'standalone',
    orientation: 'any',
    background_color: '#F4F2ED',
    theme_color: '#F4F2ED',
    categories: ['education'],
    icons: [
      { src: 'icons/icone-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' },
      { src: 'icons/icone-512.png', sizes: '512x512', type: 'image/png', purpose: 'any' },
      { src: 'icons/icone-maskable-192.png', sizes: '192x192', type: 'image/png', purpose: 'maskable' },
      { src: 'icons/icone-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
    ],
  },
  workbox: {
    globPatterns: [
      'index.html',
      'assets/*.{js,css,svg}',
      'assets/inter-latin-*.woff2',
      'assets/inter-greek-wght-*.woff2',              // Δ, π, θ in the sentences of the lessons
      'assets/instrument-sans-latin-wght-*.woff2',  // the titles, one variable file
      'assets/KaTeX_*.woff2',
      'content/manifest.json',
      'content/fichiers.json',
    ],
    globIgnores: ['v1/**', 'content/chapters/**', 'content/figures/**', 'content/classeurs/**', 'content/langues/**', 'content/sons/**',
      'content/moteur/**'],
    maximumFileSizeToCacheInBytes: 3 * 1024 * 1024,
    navigateFallback: null,
    ignoreURLParametersMatching: [/^(?![ae]$)/],      // `?…` changes nothing, but for `a` and `e`, which the courses use (src/offline/)
    cleanupOutdatedCaches: true,
    clientsClaim: true,
    skipWaiting: false,
    importScripts: ['sw-hors-v1.js', 'sw-cours.js', 'sw-ouverture.js'],
    inlineWorkboxRuntime: true,                       // see above: without a file of its own, a cut cannot leave an empty worker
    manifestTransforms: [(entries) => ({
      manifest: entries.map((entry) => (entry.url === 'index.html' ? entry : { ...entry, integrity: integrityOf(entry.url) })),
      warnings: [],
    })],
  },
});

// The online service of the accounts, given to the app (src/account/config.ts):
//   1. the one of VITE_QA_CLOUD_URL and VITE_QA_CLOUD_KEY (environment or .env file), both or nothing;
//   2. else the owner's, only when Vercel builds the app from the owner's own repository: nothing to set there;
//   3. else none, and the app has no account at all.
// So a copy of the repository, built by anyone else, never sends an address or a password to the owner's service. Both
// values of the owner are public by design: the key only says which project is called.
const OWNER = 'gtnzqxkgft-design';
const OWNER_CLOUD = { url: 'https://litfxyyhgfxgjmkxickf.supabase.co', key: 'sb_publishable_YuLxjdQ35AAGAzssnex_TQ_k4JptmZC' };

function cloudOf(mode: string): Record<string, string> {
  const env = loadEnv(mode, import.meta.dirname, 'VITE_QA_CLOUD_');
  const url = env['VITE_QA_CLOUD_URL']?.trim().replace(/\/+$/, '');
  const key = env['VITE_QA_CLOUD_KEY']?.trim();
  const owners = url === undefined && key === undefined && process.env['VERCEL'] === '1' && process.env['VERCEL_GIT_REPO_OWNER'] === OWNER;
  const cloud = url && key ? { url, key } : owners ? OWNER_CLOUD : { url: '', key: '' };
  return { 'import.meta.env.VITE_QA_CLOUD_URL': JSON.stringify(cloud.url), 'import.meta.env.VITE_QA_CLOUD_KEY': JSON.stringify(cloud.key) };
}

// Static single-page app: hash routing (/#/...), so no server rewrite is needed on Vercel.
export default defineConfig(({ mode }) => ({
  base: './',
  define: { ...cloudOf(mode), 'import.meta.env.VITE_QA_DATE': JSON.stringify(new Date().toISOString().slice(0, 16) + 'Z') },
  plugins: [react(), tailwindcss(), lessonPreload(), appleTouchIcon(), readOutDir, withoutWasm(), pwa],
  worker: { format: 'es', plugins: () => [withoutWasm()] },
  server: { fs: { allow: ['..'] } },       // the worker reads academy/lab/epreuve.py, the only one to correct a program
  // `license`: the notice of every library in the app, next to public/licences-polices-et-donnees.txt (fonts, data, Workbox)
  build: { outDir: 'dist', emptyOutDir: true, sourcemap: false, target: 'es2022', license: { fileName: 'licences-logiciels.txt' } },
  test: { include: ['tests/**/*.test.ts', 'src/**/*.test.ts'], environment: 'node', testTimeout: 180_000 },  // parity: ~30 s alone, and it grows with the content
}));
