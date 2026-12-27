"""Build the in-browser version of Quant Academy (stlite: Streamlit on Pyodide) into web/dist/.

    python3 web/build.py

web/dist/ then holds a static site: index.html, which loads stlite from a CDN and runs
quant_academy.py in the browser, and academy.zip, the Python package and its content unpacked
into the browser's file system. The progress log lives in the browser's IndexedDB (see index.html).
Standard library only, so it also runs in Vercel's build image.
"""
from __future__ import annotations

import hashlib
import shutil
import sys
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / 'web'
DIST = WEB / 'dist'

# What the app reads at run time (academy/paths.py): the package with its content, prompts and
# SQL schema, the entry script, and the host stylesheet.
INCLUDE_FILES = ['quant_academy.py', 'assets/style.css']
INCLUDE_TREES = ['academy']
EXCLUDE_DIRS = {'__pycache__'}
EXCLUDE_TOP = {'data'}                          # academy/data/ is the local progress log
EXCLUDE_CONTENT = ('content', 'langues')        # the languages and their sounds: only the installed app has them
EXCLUDE_SUFFIXES = {'.pyc', '.pyo'}
UNPUBLISHED = ROOT / 'academy' / 'content' / 'data' / 'non_publiees.toml'       # data the project may not redistribute
FIXED_TIME = (2026, 1, 1, 0, 0, 0)              # same bytes for the same sources


def collect() -> list[Path]:
    found = [ROOT / name for name in INCLUDE_FILES]
    unpublished = {UNPUBLISHED.with_name(entry['nom'])
                   for entry in tomllib.loads(UNPUBLISHED.read_text(encoding='utf-8'))['donnee']}
    for tree in INCLUDE_TREES:
        base = ROOT / tree
        for path in sorted(base.rglob('*')):
            relative = path.relative_to(base)
            if not path.is_file():
                continue
            if any(part in EXCLUDE_DIRS for part in relative.parts[:-1]):
                continue
            if len(relative.parts) > 1 and relative.parts[0] in EXCLUDE_TOP:
                continue
            if relative.parts[:2] == EXCLUDE_CONTENT:
                continue
            if path.suffix in EXCLUDE_SUFFIXES or path.name.startswith('.') or path in unpublished:
                continue
            found.append(path)
    missing = [str(path) for path in found if not path.is_file()]
    if missing:
        raise SystemExit(f'fichiers manquants : {missing}')
    return found


def write_zip(files: list[Path], target: Path) -> str:
    digest = hashlib.sha256()
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            name = path.relative_to(ROOT).as_posix()
            data = path.read_bytes()
            digest.update(name.encode('utf-8') + b'\0' + data + b'\0')
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return digest.hexdigest()[:16]


def main() -> int:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    files = collect()
    version = write_zip(files, DIST / 'academy.zip')
    page = (WEB / 'index.html').read_text(encoding='utf-8')
    if '__BUILD__' not in page:
        raise SystemExit('web/index.html : marqueur __BUILD__ absent')
    (DIST / 'index.html').write_text(page.replace('__BUILD__', version), encoding='utf-8')
    size = (DIST / 'academy.zip').stat().st_size
    print(f'web/dist : {len(files)} fichiers, academy.zip {size / 1024:.0f} Kio, version {version}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
