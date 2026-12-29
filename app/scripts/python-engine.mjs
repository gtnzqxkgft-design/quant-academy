#!/usr/bin/env node
// Prepares Python for the browser (docs/quant_academy/V2.md §5.2), from the npm package `pyodide`:
//
//   node scripts/python-engine.mjs public/content         (from app/, before render-content.mjs; `npm run content` does it)
//
// - the standard library is compiled once and for all (.pyc, without docstrings), so that a phone does not do it at each
//   opening, and what an exercise can never use is left out (UNUSED, ENCODINGS). It is compiled by the very Python that will
//   read it, run here by Node;
// - the library and the .wasm are cut into slices of 1,5 Mo, compressed one by one: a cut on the way costs one slice;
// - they go to <folder>/moteur/<id>/<file>.<nn>.bin, and <folder>/moteur/moteur.json says what they are (type PythonEngine).
//   render-content.mjs copies it into fichiers.json, under its own key: an app already installed passes over it.
//
// NumPy and pandas (app/python/, prepared once by python-outils.mjs) are cut the same way and listed apart, under `outils`: Python
// works without them, and an app that does not know them passes over them.
//
// Nothing is done when the folder already holds what this script would write. RECIPE changes when the slices would.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import zlib from 'node:zlib';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

const RECIPE = 1;
const TOOLS_RECIPE = 1;                     // apart: when it changes, nobody downloads Python again
const SLICE = 1_536 * 1_024;
export const ENGINE_DIR = 'moteur';
export const ENGINE_FILE = 'moteur.json';
const TOOLS = fileURLToPath(new URL('../python/', import.meta.url));

const UNUSED = `multiprocessing xmlrpc wsgiref _pyrepl pydoc_data pydoc idlelib tkinter turtledemo turtle lib2to3 ensurepip venv curses
  dbm test mailbox smtplib ftplib imaplib poplib nntplib telnetlib antigravity this pdb bdb cProfile profile pstats sysconfigdata
  _ios_support _apple_support _android_support _osx_support _aix_support`.split(/\s+/);
const ENCODINGS = `__init__ aliases utf_8 utf_8_sig latin_1 ascii cp1252 cp437 idna punycode unicode_escape raw_unicode_escape utf_16
  utf_16_le utf_16_be utf_32 charmap iso8859_1 iso8859_15 mac_roman base64_codec hex_codec`.split(/\s+/);

const COMPILE = `
import importlib._bootstrap_external as loader, json, zipfile
unused, encodings = map(set, json.loads(lists))
def kept(name):
    top, *rest = name.split('/')
    if name.endswith('/') or top.removesuffix('.py') in unused:
        return False
    return top != 'encodings' or rest[0].removesuffix('.py') in encodings
source = zipfile.ZipFile('/source.zip')
with zipfile.ZipFile('/library.zip', 'w', zipfile.ZIP_STORED) as out:
    for name in sorted(filter(kept, source.namelist())):
        data = source.read(name)
        if name.endswith('.py'):
            code = compile(data, '/lib/python314.zip/' + name, 'exec', dont_inherit=True, optimize=2)
            name, data = name + 'c', bytes(loader._code_to_timestamp_pyc(code, 0, len(data)))
        out.writestr(zipfile.ZipInfo(name), data)
`;

/** The standard library, compiled and without what is of no use here. */
async function library(folder) {
  const { loadPyodide } = await import('pyodide');
  const python = await loadPyodide({ indexURL: folder });
  python.FS.writeFile('/source.zip', fs.readFileSync(path.join(folder, 'python_stdlib.zip')));
  python.globals.set('lists', JSON.stringify([UNUSED, ENCODINGS]));
  python.runPython(COMPILE);
  return Buffer.from(python.FS.readFile('/library.zip'));
}

const fingerprint = (data) => createHash('sha256').update(data).digest('hex').slice(0, 16);

/** The slices of `engine` are all in the folder, with the size the list gives. */
function complete(folder, engine) {
  return Object.entries({ ...engine.fichiers, ...engine.outils?.fichiers }).every(([file, [, , size]]) => {
    const found = fs.statSync(path.join(folder, file), { throwIfNoEntry: false });
    return found?.isFile() && found.size === size;
  });
}

export async function writeEngine(folder) {
  const source = path.dirname(fileURLToPath(import.meta.resolve('pyodide/package.json')));
  const version = JSON.parse(fs.readFileSync(path.join(source, 'package.json'), 'utf8')).version;
  const id = `${version}-${RECIPE}`;
  const toolsId = `${version}-outils-${TOOLS_RECIPE}`;
  const root = path.join(folder, ENGINE_DIR);
  const index = path.join(root, ENGINE_FILE);
  if (fs.existsSync(index)) {
    const before = JSON.parse(fs.readFileSync(index, 'utf8'));
    if (before.id === id && before.outils?.id === toolsId && complete(folder, before)) return { engine: before, done: false };
  }
  const lock = JSON.parse(fs.readFileSync(path.join(source, 'pyodide-lock.json'), 'utf8'));
  const engine = { id, python: lock.info.python, verrou: { info: lock.info, packages: {} }, octets: {}, fichiers: {}, outils: { id: toolsId, octets: {}, fichiers: {} } };
  fs.rmSync(root, { recursive: true, force: true });
  for (const one of [id, toolsId]) fs.mkdirSync(path.join(root, one), { recursive: true });
  for (const [name, data, list] of [
    ['pyodide.asm.wasm', fs.readFileSync(path.join(source, 'pyodide.asm.wasm')), engine], ['python_stdlib.zip', await library(source), engine],
    ['numpy.zip', fs.readFileSync(path.join(TOOLS, 'numpy.zip')), engine.outils], ['pandas.zip', fs.readFileSync(path.join(TOOLS, 'pandas.zip')), engine.outils],
  ]) {
    list.octets[name] = data.length;
    for (let k = 0; k * SLICE < data.length; k += 1) {
      const raw = data.subarray(k * SLICE, (k + 1) * SLICE);
      const small = zlib.gzipSync(raw, { level: 9 });
      const file = `${ENGINE_DIR}/${list.id}/${name}.${String(k).padStart(2, '0')}.bin`;
      fs.writeFileSync(path.join(folder, file), small);
      list.fichiers[file] = [fingerprint(raw), raw.length, small.length];
    }
  }
  fs.writeFileSync(index, JSON.stringify(engine) + '\n');               // last: a run stopped in the middle starts again
  return { engine, done: true };
}

const invoked = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (invoked) {
  const folder = process.argv[2];
  if (!folder || process.argv.length > 3) {
    process.stderr.write('usage : node scripts/python-engine.mjs <dossier du contenu compilé>\n');
    process.exit(2);
  }
  const { engine, done } = await writeEngine(path.resolve(folder));
  const sizes = Object.values({ ...engine.fichiers, ...engine.outils.fichiers }).map(([, , size]) => size);
  const total = (sizes.reduce((sum, size) => sum + size, 0) / 1e6).toFixed(2).replace('.', ',');
  process.stdout.write(`Python ${engine.python} ${done ? 'préparé' : 'déjà prêt'} : ${sizes.length} fichiers, ${total} Mo.\n`);
}
