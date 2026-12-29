#!/usr/bin/env node
// Prepares NumPy and pandas for the browser (docs/quant_academy/V2.md §5.2), once, on the machine of the author:
//
//   node scripts/python-outils.mjs <folder with the wheels>      (from app/)
//
// The wheels are the official ones of this version of Pyodide; their SHA-256 must be the one of pyodide-lock.json, in the npm
// package. What a program of the course never reads is left out (tests, headers, documentation), the rest is compiled like the
// standard library (python-engine.mjs), and the licences stay. The two files go to app/python/: they are kept in the
// repository, so that the site is built without asking anything of anybody.

import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

const TOOLS = { 'numpy.zip': ['numpy'], 'pandas.zip': ['pandas', 'python-dateutil', 'six'] };
const COMPILE = `
import importlib._bootstrap_external as loader, json, re, zipfile
LEFT = re.compile(r'(^|/)(tests?|testing/tests|conftest\\.py|f2py|include|doc|docs|distutils|plotting/_matplotlib|__pycache__)(/|$)|\\.(pyi|h|c|a|lib|pxd|pyx|f90|txt~)$|_test[^/]*\\.so$|_tests[^/]*\\.so$')
with zipfile.ZipFile('/sortie.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as out:
    for wheel in json.loads(wheels):
        source = zipfile.ZipFile(wheel)
        for name in sorted(source.namelist()):
            if name.endswith('/') or ('dist-info' not in name and LEFT.search(name)):
                continue
            if 'dist-info' in name and not re.search(r'METADATA|LICEN|COPYING|NOTICE', name):
                continue
            data = source.read(name)
            if name.endswith('.py'):
                code = compile(data, '/outils/' + name, 'exec', dont_inherit=True, optimize=2)
                name, data = name + 'c', bytes(loader._code_to_timestamp_pyc(code, 0, len(data)))
            out.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
`;

const wheels = path.resolve(process.argv[2] ?? '');
const here = path.dirname(fileURLToPath(import.meta.url));
const source = path.dirname(fileURLToPath(import.meta.resolve('pyodide/package.json')));
const lock = JSON.parse(fs.readFileSync(path.join(source, 'pyodide-lock.json'), 'utf8'));
const { loadPyodide } = await import('pyodide');
const python = await loadPyodide({ indexURL: source });
const versions = {};
for (const [name, packages] of Object.entries(TOOLS)) {
  const names = [];
  for (const one of packages) {
    const { file_name: file, sha256, version } = lock.packages[one];
    const data = fs.readFileSync(path.join(wheels, file));
    if (createHash('sha256').update(data).digest('hex') !== sha256) throw new Error(`${file} : ce n'est pas le fichier officiel`);
    python.FS.writeFile(`/${file}`, data);
    names.push(`/${file}`);
    versions[one] = version;
  }
  python.globals.set('wheels', JSON.stringify(names));
  python.runPython(COMPILE);
  const done = python.FS.readFile('/sortie.zip');
  fs.writeFileSync(path.join(here, '..', 'python', name), done);
  process.stdout.write(`${name} : ${(done.length / 1e6).toFixed(2)} Mo\n`);
}
fs.writeFileSync(path.join(here, '..', 'python', 'versions.json'), JSON.stringify(versions, null, 1) + '\n');
