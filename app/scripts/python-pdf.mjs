#!/usr/bin/env node
// Prepares pypdf, which reads the PDF files of the student (moteur/lire.py), once, on the machine of the author:
//
//   node scripts/python-pdf.mjs <the wheel>      (from app/)
//
// pypdf is written in Python alone, so the official wheel of PyPI is enough: its SHA-256 is written here. It is compiled by the very
// Python that will read it, like the tools of python-outils.mjs, and goes to app/python/pypdf.zip with its licence.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

const SHA256 = '50c057d2928b337757944aff50d9da4f72666381f9f94f3684f490f1380bd3f7';
const COMPILE = `
import importlib._bootstrap_external as loader, re, zipfile
source = zipfile.ZipFile('/pypdf.whl')
with zipfile.ZipFile('/sortie.zip', 'w') as out:
    for name in sorted(source.namelist()):
        if name.endswith('/') or ('dist-info' in name and not re.search(r'METADATA|LICEN', name)):
            continue
        data = source.read(name)
        if name.endswith('.py'):
            code = compile(data, '/outils/' + name, 'exec', dont_inherit=True, optimize=2)
            name, data = name + 'c', bytes(loader._code_to_timestamp_pyc(code, 0, len(data)))
        out.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
`;

const data = fs.readFileSync(path.resolve(process.argv[2] ?? ''));
if (createHash('sha256').update(data).digest('hex') !== SHA256) throw new Error('ce n\'est pas le fichier officiel');
const { loadPyodide } = await import('pyodide');
const python = await loadPyodide({ indexURL: path.dirname(fileURLToPath(import.meta.resolve('pyodide/package.json'))) });
python.FS.writeFile('/pypdf.whl', data);
python.runPython(COMPILE);
const done = python.FS.readFile('/sortie.zip');
fs.writeFileSync(fileURLToPath(new URL('../python/pypdf.zip', import.meta.url)), done);
process.stdout.write(`pypdf.zip : ${(done.length / 1e6).toFixed(2)} Mo\n`);
