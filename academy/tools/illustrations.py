from __future__ import annotations

# The illustrations of the courses: one per module, one per chapter, one per word of a language that a picture can say.
#
#     python3 -m academy.tools.illustrations          checks every file, and says what is still missing
#
# academy/content/illustrations/<MOD>/couverture.svg, C1.svg…      480 × 300, shown on the page of the module and of the chapter
# academy/content/illustrations/mots/<mot>.svg                     200 × 160, named after the first French sense: every language shares it
# academy/content/langues/<code>/images/<mot>.svg                  the same, for a word of one language alone: a place, a dish
#
# Drawn by a model (atelier/dessiner_api.py, style guide atelier/dessins/CHARTE.md), looked at, then copied here. They carry no fact and no
# text: decoration that says the subject. A closed list of elements, attributes and colours keeps them safe to show and of one hand.

import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'content' / 'illustrations'
WORDS = 'mots'
COVER = 'couverture'
SVG = '{http://www.w3.org/2000/svg}'
ELEMENTS = frozenset({'svg', 'g', 'path', 'rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon'})
ATTRIBUTES = frozenset('viewBox d x y x1 y1 x2 y2 width height rx ry r cx cy points fill stroke stroke-width stroke-linecap '
                       'stroke-linejoin stroke-dasharray opacity fill-opacity stroke-opacity fill-rule transform'.split())
PALETTE = frozenset((
    '#182235 #1F2F45 #22433A #2B4C6C #6B4562 #8C4A2F #8A5D27 #3F6B52 #426789 #2F7C80 #C9744A #C18A43 #8FA678 #747D88 '
    '#7FA6CC #8CC5C2 #E5B871 #EBA98A #BD97B3 #CBD8B8 #E3CFA8 #D6D9DC #C9DAE8 #EBD3DD #F4EBDC #FFFEFC').split())
FRAMES = {False: ('0 0 480 300', '480', 18, 5, 9000), True: ('0 0 200 160', '200', 7, 3, 4000)}  # box, width, shapes, colours, bytes


def problems(svg: str, word: bool = False) -> list[str]:
    """What keeps a drawing out of the app, in French: read by whoever draws it again."""
    box, width, shapes, colours, heavy = FRAMES[word]
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as error:
        return [f'SVG mal formé : {error}']
    every, out = list(root.iter()), []
    if root.tag != SVG + 'svg' or root.get('viewBox') != box:
        out.append(f'la racine doit être <svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">')
    out += [f'élément interdit : {tag}' for tag in sorted({str(e.tag).replace(SVG, '') for e in every} - ELEMENTS)]
    out += [f'attribut interdit : {name}' for name in sorted({name for e in every for name in e.attrib} - ATTRIBUTES)]
    used = {value.upper() for e in every for name, value in e.attrib.items() if name in ('fill', 'stroke') and value != 'none'}
    out += [f'couleur hors palette : {colour}' for colour in sorted(used - PALETTE)[:6]]
    if any((e.text or '').strip() or (e.tail or '').strip() for e in every):
        out.append('aucun texte dans le SVG')
    count = sum(e.tag not in (SVG + 'svg', SVG + 'g') for e in every)
    if count < shapes:
        out.append(f'{count} formes seulement : dessin trop pauvre')
    if len(used) < colours:
        out.append(f'{len(used)} couleurs seulement')
    if len(svg.encode('utf-8')) > heavy:
        out.append(f'{len(svg.encode("utf-8"))} octets : trop lourd')
    first = root[0] if len(root) else None
    if first is None or first.tag != SVG + 'rect' or first.get('width') != width or first.get('fill') in (None, 'none'):
        out.append('le premier élément doit être un rectangle plein cadre, de couleur unie')
    return out


def word_name(french: str) -> str:
    """« eau; jus » gives « eau »: the first French sense names the picture, for every language."""
    first = re.sub(r'\(.*?\)', '', re.split(r'[;,/]', french)[0]).strip().lower().replace('œ', 'oe').replace('’', "'")
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', first).encode('ascii', 'ignore').decode()).strip('-')


def drawing(folder: str, name: str, root: Path | None = None) -> bytes | None:
    """The bytes of one drawing, or nothing when it is not drawn yet. `root`: the content folder."""
    path = (root / FOLDER.name if root else FOLDER) / folder / f'{name}.svg'
    return path.read_text(encoding='utf-8').encode('utf-8') if path.is_file() else None


def main() -> int:
    bad = 0
    files = sorted([*FOLDER.glob('*/*.svg'), *FOLDER.parent.glob('langues/*/images/*.svg')])
    for path in files:
        found = problems(path.read_text(encoding='utf-8'), path.parent.name in (WORDS, 'images'))
        bad += bool(found)
        if found:
            print(f'{path.parent.name}/{path.name} : {" ; ".join(found)}')
    print(f'{len(files)} dessins, {bad} à revoir')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
