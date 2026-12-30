"""Fabrique les deux PDF d'exemple à partir des cours de l'app :

    python3 -m moteur.exemples.fabriquer

`hedge-funds.pdf` sert à régler le moteur. `droit-ia.pdf` sert à le mesurer : aucun réglage n'a été choisi en le regardant.
Seul ce script a besoin de reportlab ; le moteur, lui, ne s'en sert jamais.
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate

ICI = Path(__file__).resolve().parent
MODULES = ICI.parents[1] / 'academy' / 'content' / 'modules'
DOCUMENTS = {
    'hedge-funds.pdf': ('HF-301', 'Panorama des hedge funds'),
    'droit-ia.pdf': ('IA-302', "Droit et risques de l'IA"),
}
GARDES = {'definition', 'propriete', 'methode', 'attention', 'resume', 'exemple'}      # les autres blocs sont des exercices
TEXTE = ParagraphStyle('texte', fontName='Times-Roman', fontSize=10.5, leading=14, spaceAfter=7, alignment=TA_JUSTIFY)
TITRE = ParagraphStyle('titre', fontName='Helvetica-Bold', fontSize=16, leading=20, spaceAfter=12)
SECTION = ParagraphStyle('section', fontName='Helvetica-Bold', fontSize=12, leading=15, spaceBefore=8, spaceAfter=6)


def sans_formule(texte: str) -> str:
    """Le Markdown et les formules simples, en texte ordinaire."""
    texte = re.sub(r'\\text\{([^{}]*)\}', r'\1', texte)
    texte = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1) / (\2)', texte)
    for signe, clair in (('\\qquad', ' ; '), ('\\left', ''), ('\\right', ''), ('\\sqrt', 'racine de '), ('\\div', '÷'), ('\\Delta', 'variation de '), ('\\times', '×'), ('\\%', '%'), ('\\,', ' '), ('\\approx', '≈'), ('\\geq', '>='), ('\\leq', '<='), ('\\', '')):
        texte = texte.replace(signe, clair)
    texte = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', texte).replace('$', '').replace('{', '').replace('}', '')
    return re.sub(r'(\*\*|\*|`)', '', texte).replace('\u202f', ' ').replace('≈', 'environ').strip()


def blocs(lecon: str) -> list[tuple[str, str]]:
    """(style, texte) de chaque morceau de la leçon, sans les exercices ni les programmes."""
    sortie: list[tuple[str, str]] = []
    saute, code = False, False
    for ligne in re.sub(r'^---\n.*?\n---\n', '', lecon, flags=re.S).splitlines():
        if ligne.startswith('```'):
            code = not code
        elif code or ligne.startswith(('|', '<', '--- ')):
            continue
        elif ligne.startswith(':::'):
            nom = ligne[3:].split(' ')[0]
            saute = bool(nom) and nom not in GARDES
            titre = re.search(r'titre="([^"]*)"', ligne)
            if titre and not saute:
                sortie.append(('section', sans_formule(titre[1])))
        elif saute or not ligne.strip() or re.search(r'\w_\w|_\{', ligne):      # une formule avec des indices devient illisible
            continue
        elif ligne.startswith('#'):
            style = 'titre' if ligne.startswith('# ') else 'section'
            sortie.append((style, sans_formule(re.sub(r'\{#.*?\}', '', ligne.lstrip('#')))))
        else:
            sortie.append(('texte', sans_formule(ligne)))
    return sortie


def fabriquer(nom: str) -> Path:
    module, titre = DOCUMENTS[nom]

    def cadre(page, document) -> None:                              # l'en-tête et le numéro, comme dans un vrai polycopié
        page.setFont('Helvetica', 8)
        page.drawString(48, A5[1] - 30, titre)
        page.drawRightString(A5[0] - 48, 28, f'Page {document.page}')

    corps = [Paragraph(escape(titre), TITRE)]
    chapitres = sorted((MODULES / module).glob('C*/lecon.md'), key=lambda p: int(p.parent.name[1:]))
    for k, chemin in enumerate(chapitres):
        if k:
            corps.append(PageBreak())
        for style, texte in blocs(chemin.read_text(encoding='utf-8')):
            corps.append(Paragraph(escape(texte), {'titre': TITRE, 'section': SECTION, 'texte': TEXTE}[style]))
    sortie = ICI / nom
    SimpleDocTemplate(str(sortie), pagesize=A5, leftMargin=48, rightMargin=48, topMargin=48, bottomMargin=48,
                      title=titre, author='Quant Academy', invariant=1).build(corps, onFirstPage=cadre, onLaterPages=cadre)
    return sortie


if __name__ == '__main__':
    for un in DOCUMENTS:
        print(fabriquer(un).name)
