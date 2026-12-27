from __future__ import annotations

# Spreadsheet files of a chapter (docs/quant_academy/V2.md §3.3, « Le fichier à télécharger »): C<n>/fichiers/*.csv
# and *.xlsx, offered by a :::fichier card and opened in the student's own spreadsheet program.
#
# What is checked here, with French messages (rule E056):
# - the name (lower case, digits, hyphens), the extension and the size (MAX_BYTES);
# - a .csv opens in a French Excel or LibreOffice by a double click: UTF-8 with BOM (without it Excel shows « Ã© »),
#   « ; » between the columns, a decimal comma, no space inside a number, as many columns on every line. With
#   `brut=oui` on the card, the numbers and the number of columns are left as they are: the file is dirty on purpose;
# - a .xlsx is a real workbook, without macro, link to another workbook or author name.
#
# `published` names the compiled copy: classeurs/<chapter>/<stem>.<hash>.<ext>, where the hash of the bytes is in the
# name, so that a corrected file is never served from an old copy kept on the device.

import csv
import hashlib
import io
import re
import zipfile

FILES_DIR = 'fichiers'                       # source folder, C<n>/fichiers/
PUBLISHED_DIR = 'classeurs'                  # folder of the compiled content
EXTENSIONS = ('csv', 'xlsx')
MAX_BYTES = 200 * 1024
MAX_KB = MAX_BYTES // 1024
HASH_CHARS = 8
NAME_RE = re.compile(r'[a-z0-9][a-z0-9_-]{0,48}\.(?:csv|xlsx)\Z')
NAME_RULE = 'minuscules sans accent, chiffres, - et _, 49 caractères au plus, puis .csv ou .xlsx'

_BOM = b'\xef\xbb\xbf'
_DECIMAL_POINT_RE = re.compile(r'[-+]?[0-9][0-9 \u00a0\u202f]*\.[0-9]+(?:\s*[%€$])?\Z')
_SPACED_NUMBER_RE = re.compile(r'[-+]?[0-9]{1,3}(?:[ \u00a0\u202f][0-9]{3})+(?:,[0-9]+)?(?:\s*[%€$])?\Z')
_MAX_UNZIPPED = 20 * 1024 * 1024
_ANONYMOUS = frozenset({'', 'openpyxl', 'quant academy'})


def extension(name: str) -> str:
    return name.rsplit('.', 1)[1] if '.' in name else ''


def name_problem(name: str) -> str | None:
    """Why this file name is refused, or None."""
    if NAME_RE.match(name):
        return None
    if extension(name).lower() not in EXTENSIONS:
        return (f'« {name} » : extension non admise dans {FILES_DIR}/ (.csv pour des données, .xlsx pour un classeur '
                'avec des formules)')
    return f'« {name} » : nom de fichier à simplifier ({NAME_RULE}), par exemple ventes-2025.csv'


def _csv_problems(name: str, raw: bytes, dirty: bool) -> list[str]:
    out: list[str] = []
    if not raw.startswith(_BOM):
        out.append(f'« {name} » : enregistre-le en UTF-8 avec BOM (« CSV UTF-8 » dans Excel) : sans ce marqueur, Excel '
                   'affiche mal les accents')
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError:
        return [f'« {name} » : le fichier n\'est pas en UTF-8']
    lines = text.splitlines()
    if len([line for line in lines if line.strip()]) < 2:
        return [*out, f'« {name} » : une ligne de titres, puis au moins une ligne de données']
    if ';' not in lines[0]:
        seen = 'virgule' if ',' in lines[0] else 'tabulation' if '\t' in lines[0] else ''
        out.append(f'« {name} » : les colonnes sont séparées par un point-virgule'
                   + (f', pas par une {seen}' if seen else '') + ' (un tableur français lit la virgule comme décimale)')
        return out
    if dirty:
        return out
    try:
        rows = list(csv.reader(io.StringIO(text, newline=''), delimiter=';', strict=True))
    except csv.Error as error:
        return [*out, f'« {name} » : guillemets mal fermés ({error})']
    width = len(rows[0])
    for number, row in enumerate(rows, 1):
        if len(row) != width:
            out.append(f'« {name} », ligne {number} : {len(row)} colonne(s) au lieu de {width}')
            break
    if any(not title.strip() for title in rows[0]):
        out.append(f'« {name} » : une colonne sans titre sur la première ligne')
    for number, row in enumerate(rows[1:], 2):
        point = next((cell for cell in row if _DECIMAL_POINT_RE.match(cell.strip())), None)
        if point is not None:
            out.append(f'« {name} », ligne {number} : « {point.strip()} » s\'écrit avec une virgule décimale (un tableur '
                       'français prend le point pour du texte, ou pour une date)')
            break
    for number, row in enumerate(rows[1:], 2):
        spaced = next((cell for cell in row if _SPACED_NUMBER_RE.match(cell.strip())), None)
        if spaced is not None:
            out.append(f'« {name} », ligne {number} : « {spaced.strip()} » s\'écrit sans espace (avec une espace, le '
                       'tableur y lit du texte)')
            break
    if out and any(', ligne ' in line for line in out):
        out[-1] += ' ; si le fichier est sale exprès, ajoute brut=oui à la carte'
    return out


def _xlsx_problems(name: str, raw: bytes) -> list[str]:
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as book:
            names = set(book.namelist())
            if sum(entry.file_size for entry in book.infolist()) > _MAX_UNZIPPED:
                return [f'« {name} » : classeur trop lourd une fois ouvert']
            if '[Content_Types].xml' not in names or 'xl/workbook.xml' not in names:
                return [f'« {name} » : ce n\'est pas un classeur .xlsx']
            core = book.read('docProps/core.xml').decode('utf-8', 'replace') if 'docProps/core.xml' in names else ''
    except (zipfile.BadZipFile, OSError, RuntimeError):
        return [f'« {name} » : ce n\'est pas un classeur .xlsx (le fichier ne s\'ouvre pas)']
    out: list[str] = []
    if any(entry.lower().endswith('vbaproject.bin') for entry in names):
        out.append(f'« {name} » : classeur avec une macro ; un tableur la bloque, et elle n\'a pas sa place ici')
    if any(entry.startswith('xl/externalLinks/') for entry in names):
        out.append(f'« {name} » : le classeur est relié à un autre classeur, que l\'étudiant n\'a pas')
    people = re.findall(r'<(?:dc:creator|cp:lastModifiedBy)[^>]*>([^<]*)<', core)
    if any(person.strip().lower() not in _ANONYMOUS for person in people):
        out.append(f'« {name} » : le classeur porte un nom d\'auteur ; retire-le de ses propriétés')
    return out


def file_problems(name: str, raw: bytes, *, dirty: bool = False) -> list[str]:
    """Every reason to refuse this file (French sentences), [] when it can be published."""
    named = name_problem(name)
    if named is not None:
        return [named]
    if not raw:
        return [f'« {name} » : fichier vide']
    if len(raw) > MAX_BYTES:
        return [f'« {name} » : {kilobytes(len(raw))} Ko, le maximum est {MAX_KB} Ko']
    return _csv_problems(name, raw, dirty) if name.endswith('.csv') else _xlsx_problems(name, raw)


def kilobytes(size: int) -> int:
    """Size in Ko (1024 bytes), rounded up."""
    return -(-size // 1024)


def published(chapter_id: str, name: str, raw: bytes) -> dict[str, object]:
    """types.ts CardFile: the readable name, the path in the compiled content, the size and the kind."""
    stem, suffix = name.rsplit('.', 1)
    digest = hashlib.sha256(raw).hexdigest()[:HASH_CHARS]
    return {'nom': name, 'chemin': f'{PUBLISHED_DIR}/{chapter_id}/{stem}.{digest}.{suffix}', 'octets': len(raw),
            'type': suffix}
