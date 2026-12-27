from __future__ import annotations

# Tests of the lesson line grammar (SPEC §3.3) implemented by academy.engine.content.parse_lesson:
# sections, blocks, attributes, checkpoints, the references block, and the line numbers of errors.

from pathlib import Path

import pytest

from academy.engine import content
from academy.engine.content import ContentError, parse_lesson, read_content_text, split_example, split_python_block

CHAPTER = 'MATH-101.C2'

# The full example of SPEC §3.3, verbatim.
SPEC_EXAMPLE = r"""## Puissances d'exposant entier {#S1}

:::presentation
Une puissance écrit de façon compacte une multiplication répétée. En finance, c'est l'outil
de la capitalisation : un capital qui gagne $t$ par an pendant $n$ ans est multiplié par $(1+t)^n$.
:::

:::objectifs
- Calculer $a^n$ pour $n$ entier positif, nul ou négatif.
- Utiliser $a^m a^n = a^{m+n}$ et $(a^m)^n = a^{mn}$ sans les confondre.
:::

Multiplier plusieurs fois un nombre par lui-même revient à compter des facteurs. Toute la
leçon repose sur cette idée : les règles sur les exposants ne sont que des comptages.

:::definition id=def-puissance titre="Puissance d'exposant entier positif"
Pour un réel $a$ et un entier $n \geq 1$ : $a^n = \underbrace{a \times a \times \dots \times a}_{n \text{ facteurs}}$.
:::

:::propriete id=prop-produit titre="Produit de deux puissances"
Pour $a \neq 0$ et $m$, $n$ entiers positifs : $a^m \times a^n = a^{m+n}$.
:::

:::demonstration de=prop-produit
$a^m \times a^n$ est un produit de $m$ facteurs $a$ suivi de $n$ facteurs $a$.
Au total il y a $m+n$ facteurs égaux à $a$ : c'est $a^{m+n}$ par définition.
:::

:::point id=P1 type=nombre reponse="32"
Sans calculatrice : que vaut $2^2 \times 2^3$ ?
:::

:::exemple titre="Simplifier un quotient de puissances"
Simplifie $\dfrac{3^7 \times 3^2}{3^6}$ et donne le résultat sous forme d'un entier.

--- solution ---

Au numérateur : $3^7 \times 3^2 = 3^{9}$. Puis $\dfrac{3^9}{3^6} = 3^{9-6} = 3^3 = 27$.
:::

:::attention
$(a^3)^2 = a^6$ mais $a^3 \times a^2 = a^5$ : on multiplie les exposants dans le premier cas,
on les additionne dans le second.
:::

## Taux annuel moyen {#S2}

:::finance faits="spy_cagr_2015_2025_pct"
SPY (ETF sur le S&P 500, cours ajusté des dividendes) : 172,32 USD le 2015-12-31 et 680,06 USD
le 2025-12-31. Le taux annuel moyen $t$ vérifie $172{,}32 \times (1+t)^{10} = 680{,}06$, donc
$t = \left(\dfrac{680{,}06}{172{,}32}\right)^{1/10} - 1 \approx 14{,}72\,\%$.
Ce chiffre décrit le passé ; il ne dit rien du rendement futur.
:::

:::python
```python
v0, v1, n = 172.32, 680.06, 10
taux = (v1 / v0) ** (1 / n) - 1
print(round(taux * 100, 2))
```
```sortie
14.72
```
:::

:::references
- [openstax-college-algebra] couvre : les rappels sur les exposants et les radicaux, en anglais ; à lire après ce chapitre, pas à sa place.
:::
"""

MINIMAL = """## Titre {#S1}

Du texte.
"""


def lesson_error(text: str) -> ContentError:
    with pytest.raises(ContentError) as caught:
        parse_lesson(text, CHAPTER)
    return caught.value


def numbered(*lines: str) -> str:
    return '\n'.join(lines) + '\n'


# --- The spec example ---------------------------------------------------------------------------------

def test_spec_example_sections_and_blocks() -> None:
    lesson = parse_lesson(SPEC_EXAMPLE, CHAPTER)
    assert lesson.chapter_id == CHAPTER
    assert [section.id for section in lesson.sections] == ['MATH-101.C2.S1', 'MATH-101.C2.S2']
    assert [section.titre for section in lesson.sections] == ["Puissances d'exposant entier", 'Taux annuel moyen']
    assert [block.type for block in lesson.sections[0].blocks] == [
        'presentation', 'objectifs', 'texte', 'definition', 'propriete', 'demonstration', 'point', 'exemple',
        'attention']
    assert [block.type for block in lesson.sections[1].blocks] == ['finance', 'python', 'references']


def test_spec_example_block_attributes_and_bodies() -> None:
    lesson = parse_lesson(SPEC_EXAMPLE, CHAPTER)
    blocks = {block.type: block for section in lesson.sections for block in section.blocks}
    assert blocks['definition'].attrs == {'id': 'def-puissance', 'titre': "Puissance d'exposant entier positif"}
    assert blocks['propriete'].attrs == {'id': 'prop-produit', 'titre': 'Produit de deux puissances'}
    assert blocks['demonstration'].attrs == {'de': 'prop-produit'}
    assert blocks['finance'].attrs == {'faits': 'spy_cagr_2015_2025_pct'}
    assert blocks['texte'].attrs == {}
    assert blocks['texte'].body.startswith('Multiplier plusieurs fois')
    assert blocks['texte'].body.endswith('que des comptages.')
    assert blocks['texte'].line == 13
    assert blocks['presentation'].line == 3
    assert blocks['presentation'].body.startswith('Une puissance écrit')
    assert '\\underbrace' in blocks['definition'].body
    statement, solution = split_example(blocks['exemple'].body)
    assert statement.startswith('Simplifie') and solution.startswith('Au numérateur')
    assert '--- solution ---' not in statement + solution
    code, sortie = split_python_block(blocks['python'].body)
    assert code.startswith('v0, v1, n = 172.32') and sortie == '14.72'


def test_spec_example_checkpoint_and_citations() -> None:
    lesson = parse_lesson(SPEC_EXAMPLE, CHAPTER)
    (checkpoint,) = lesson.checkpoints
    assert checkpoint.id == 'MATH-101.C2.P1'
    assert checkpoint.chapter_id == CHAPTER
    assert checkpoint.section_id == 'MATH-101.C2.S1'
    assert checkpoint.part.type == 'nombre'
    assert checkpoint.part.reponse == '32'
    assert checkpoint.part.tolerance == '0'
    assert checkpoint.part.enonce == 'Sans calculatrice : que vaut $2^2 \\times 2^3$ ?'
    assert checkpoint.part.points == 1.0
    (citation,) = lesson.citations
    assert citation.ref_id == 'openstax-college-algebra'
    assert citation.couvre.startswith('les rappels sur les exposants')


def test_spec_file_example_still_parses() -> None:
    # The example embedded in the spec itself must stay valid for the parser.
    spec = Path(__file__).resolve().parents[2] / 'docs' / 'quant_academy' / 'SPEC.md'
    if not spec.exists():
        pytest.skip('SPEC.md absent')
    text = spec.read_text(encoding='utf-8')
    start = text.index("````markdown\n## Puissances d'exposant entier {#S1}")
    body = text[start + len('````markdown\n'):]
    body = body[:body.index('\n````')] + '\n'
    assert parse_lesson(body, CHAPTER) == parse_lesson(SPEC_EXAMPLE, CHAPTER)


def test_minimal_lesson_and_trailing_text() -> None:
    lesson = parse_lesson(MINIMAL, 'INFO-101.C1')
    assert lesson.sections[0].id == 'INFO-101.C1.S1'
    assert lesson.sections[0].blocks[0].type == 'texte'
    assert lesson.sections[0].blocks[0].body == 'Du texte.'
    assert lesson.sections[0].blocks[0].line == 3
    assert lesson.checkpoints == () and lesson.citations == ()


def test_blank_lines_before_first_section_are_allowed() -> None:
    assert parse_lesson('\n\n' + MINIMAL, CHAPTER).sections[0].blocks[0].line == 5


def test_text_between_blocks_is_split_into_texte_blocks() -> None:
    text = numbered('## A {#S1}', 'avant', ':::methode titre="Pas à pas"', 'corps', ':::', 'après', '',
                    '## B {#S2}', 'fin')
    lesson = parse_lesson(text, CHAPTER)
    assert [(b.type, b.body, b.line) for b in lesson.sections[0].blocks] == [
        ('texte', 'avant', 2), ('methode', 'corps', 3), ('texte', 'après', 6)]
    assert [(b.type, b.body) for b in lesson.sections[1].blocks] == [('texte', 'fin')]
    assert lesson.sections[0].blocks[1].attrs == {'titre': 'Pas à pas'}


def test_code_fences_protect_headings_and_block_markers() -> None:
    text = numbered('## A {#S1}', '```python', '# commentaire', '### pas un titre', ':::', ':::point', '```',
                    ':::python', '```python', '# titre ? non', 'print(1)', '```', ':::')
    lesson = parse_lesson(text, CHAPTER)
    texte, python = lesson.sections[0].blocks
    assert texte.type == 'texte' and '### pas un titre' in texte.body and ':::point' in texte.body
    assert python.type == 'python'
    assert split_python_block(python.body) == ('# titre ? non\nprint(1)', None)


def test_tilde_fence_and_longer_fence() -> None:
    text = numbered('## A {#S1}', '~~~', '## dedans', '~~~', '````', '```', '# dedans', '````')
    (block,) = parse_lesson(text, CHAPTER).sections[0].blocks
    assert block.type == 'texte' and '## dedans' in block.body and '# dedans' in block.body


def test_checkpoint_variants() -> None:
    text = numbered(
        '## A {#S1}',
        ':::point id=P1 type=texte reponse="capitalisation|capitalisation composée"',
        'Nom du mécanisme ?',
        ':::',
        '## B {#S2}',
        ':::point id=P2 type=expression reponse="2*a*b" variables="a, b" forme=developpee',
        'Développe.',
        ':::',
        ':::point id=P3 type=nombre reponse="1.5" tolerance="0.01" unite="%"',
        'Combien ?',
        ':::',
        ':::point id=P4 type=fraction reponse="2/3" forme=irreductible',
        'Simplifie.',
        ':::',
        ':::point id=P5 type=ensemble reponse="[0 ; +inf["',
        'Résous.',
        ':::',
    )
    p1, p2, p3, p4, p5 = parse_lesson(text, CHAPTER).checkpoints
    assert p1.part.reponse is None
    assert p1.part.acceptees == ('capitalisation', 'capitalisation composée')
    assert p1.section_id == 'MATH-101.C2.S1'
    assert p2.section_id == 'MATH-101.C2.S2'
    assert p2.part.variables == ('a', 'b') and p2.part.forme == 'developpee'
    assert p3.part.tolerance == '0.01' and p3.part.unite == '%'
    assert p3.part.variables == ('x',)
    assert p4.part.forme == 'irreductible'
    assert p5.part.reponse == '[0 ; +inf['
    assert [p.id for p in (p1, p2, p3, p4, p5)] == [f'MATH-101.C2.P{n}' for n in range(1, 6)]



def test_checkpoint_strict_attribute() -> None:
    # W005 asks for strict on a command answer: a texte checkpoint takes strict=true|false (default false)
    text = numbered(
        '## A {#S1}',
        ':::point id=P1 type=texte reponse="python --version|python -V" strict=true',
        'Commande ?',
        ':::',
        ':::point id=P2 type=texte reponse="ls" strict=false',
        'Commande ?',
        ':::',
        ':::point id=P3 type=texte reponse="capitalisation"',
        'Nom ?',
        ':::',
    )
    p1, p2, p3 = parse_lesson(text, CHAPTER).checkpoints
    assert p1.part.strict is True and p1.part.acceptees == ('python --version', 'python -V')
    assert p2.part.strict is False and p3.part.strict is False

def test_propriete_admis_and_finance_sans_donnees() -> None:
    text = numbered('## A {#S1}', ':::propriete id=prop-a admis=openstax-college-algebra', 'Énoncé.', ':::',
                    ':::finance sans_donnees="exemple sans chiffre de marché"', 'Texte.', ':::')
    blocks = parse_lesson(text, CHAPTER).sections[0].blocks
    assert blocks[0].attrs == {'id': 'prop-a', 'admis': 'openstax-college-algebra'}
    assert blocks[1].attrs == {'sans_donnees': 'exemple sans chiffre de marché'}


def test_references_aucune() -> None:
    text = numbered('## A {#S1}', ':::references', '- aucune : chapitre de méthode, sans source externe', ':::')
    (citation,) = parse_lesson(text, CHAPTER).citations
    assert citation.ref_id is None
    assert citation.couvre == 'chapitre de méthode, sans source externe'


def test_references_several_lines() -> None:
    text = numbered('## A {#S1}', ':::references', '- [openstax-college-algebra] couvre : les exposants.', '',
                    '- [strang-linear-algebra] couvre : les matrices.', ':::')
    citations = parse_lesson(text, CHAPTER).citations
    assert [c.ref_id for c in citations] == ['openstax-college-algebra', 'strang-linear-algebra']


# --- Errors and their line numbers --------------------------------------------------------------------

@pytest.mark.parametrize(('text', 'line', 'fragment'), [
    (numbered('Texte orphelin', '## A {#S1}'), 1, 'avant la première section'),
    (numbered('', ':::presentation', 'x', ':::', '## A {#S1}'), 2, 'avant la première section'),
    (numbered('```', 'code', '```', '## A {#S1}'), 1, 'avant la première section'),
    (numbered('# Titre', '## A {#S1}'), 1, 'niveau 1'),
    (numbered('## A {#S1}', 'texte', '### Sous-titre'), 3, 'niveau 3'),
    (numbered('## A {#S1}', '#### x'), 2, 'niveau 4'),
    (numbered('## A sans identifiant'), 1, 'mal formé'),
    (numbered('## A {#S2}'), 1, 'attendu « S1 »'),
    (numbered('## A {#S1}', 'x', '## B {#S3}'), 3, 'attendu « S2 »'),
    (numbered('## A {#S1}', '## B {#S1}'), 2, 'attendu « S2 »'),
    (numbered('##  {#S1}'), 1, 'vide'),
])
def test_heading_errors(text: str, line: int, fragment: str) -> None:
    error = lesson_error(text)
    assert error.line == line
    assert error.code == 'E020'
    assert fragment in error.message


@pytest.mark.parametrize(('text', 'line', 'fragment'), [
    (numbered('## A {#S1}', ':::inconnu', 'x', ':::'), 2, 'type de bloc inconnu « inconnu »'),
    (numbered('## A {#S1}', ':::texte', 'x', ':::'), 2, 'hors bloc'),
    (numbered('## A {#S1}', ':::methode', 'x', ':::attention', 'y', ':::', ':::'), 4, "s'imbriquent pas"),
    (numbered('## A {#S1}', 'x', ':::'), 3, "n'est pas ouvert"),
    (numbered('## A {#S1}', '', ':::methode', 'x'), 3, 'jamais fermé'),
    (numbered('## A {#S1}', ':::methode', 'x', '## B {#S2}', ':::'), 4, 'traverse jamais une section'),
    (numbered('## A {#S1}', ':::methode', '', ':::'), 2, 'vide'),
    (numbered('## A {#S1}', '```python', 'print(1)'), 2, 'jamais fermé'),
    (numbered('## A {#S1}', ':::methode titre=a titre=b', 'x', ':::'), 2, 'répété'),
    (numbered('## A {#S1}', ':::methode titre="sans fin', 'x', ':::'), 2, 'mal formé'),
    (numbered('## A {#S1}', ':::methode Titre=a', 'x', ':::'), 2, 'mal formé'),
    (numbered('## A {#S1}', ':::methode titre=a"b"', 'x', ':::'), 2, 'mal formé'),
    (numbered('## A {#S1}', ':::attention titre=x', 'x', ':::'), 2, 'attribut « titre » inconnu'),
    (numbered('## A {#S1}', ':::propriete titre=x', 'x', ':::'), 2, 'attribut obligatoire « id »'),
    (numbered('## A {#S1}', ':::demonstration', 'x', ':::'), 2, 'attribut obligatoire « de »'),
    (numbered('## A {#S1}', ':::propriete id=Prop_A', 'x', ':::'), 2, 'invalide'),
    (numbered('## A {#S1}', ':::definition id=d-a', 'x', ':::', ':::propriete id=d-a', 'y', ':::'), 5,
     'déjà employé ligne 2'),
    (numbered('## A {#S1}', ':::propriete id=p-a admis="Pas Un Id"', 'x', ':::'), 2, 'référence invalide'),
    (numbered('## A {#S1}', ':::demonstration de=p-absente', 'x', ':::'), 2, 'aucune propriete id=p-absente'),
    (numbered('## A {#S1}', ':::finance faits="spy_cagr_2015_2025_pct" sans_donnees="x"', 'x', ':::'), 2,
     "s'excluent"),
    (numbered('## A {#S1}', ':::finance faits="Pas-Un-Fait"', 'x', ':::'), 2, "n'est pas un identifiant de fait"),
    (numbered('## A {#S1}', 'x', '## B {#S2}', ':::presentation', 'x', ':::'), 4, 'dans la section S1'),
    (numbered('## A {#S1}', ':::objectifs', '- a', ':::', ':::objectifs', '- b', ':::'), 5, 'un seul bloc'),
    (numbered('## A {#S1}', ':::resume', 'x', ':::', '## B {#S2}', 'y'), 2, 'dernière section'),
    (numbered('## A {#S1}', ':::references', '- aucune : x', ':::', '## B {#S2}', 'y'), 2, 'dernière section'),
    (numbered('## A {#S1}', ':::resume', 'x', ':::', ':::resume', 'y', ':::'), 5, 'un seul bloc'),
])
def test_block_errors(text: str, line: int, fragment: str) -> None:
    error = lesson_error(text)
    assert (error.line, error.code) == (line, 'E020')
    assert fragment in error.message


def test_finance_without_facts_or_reason_is_e050() -> None:
    error = lesson_error(numbered('## A {#S1}', 'texte', ':::finance', 'SPY a monté.', ':::'))
    assert (error.code, error.line) == ('E050', 3)
    assert 'sans faits' in error.message


@pytest.mark.parametrize(('body', 'line', 'fragment'), [
    (('Énoncé sans séparateur.',), 2, 'sans « --- solution --- »'),
    (('Énoncé.', '--- solution ---', 'a', '--- solution ---', 'b'), 2, 'avec 2 lignes'),
])
def test_exemple_separator(body: tuple[str, ...], line: int, fragment: str) -> None:
    error = lesson_error(numbered('## A {#S1}', ':::exemple', *body, ':::'))
    assert (error.line, error.code) == (line, 'E020')
    assert fragment in error.message


@pytest.mark.parametrize(('body', 'line', 'fragment'), [
    (('print(1)',), 3, 'attendu un bloc ```python'),
    (('```python', 'print(1)', '```', 'texte libre'), 6, 'attendu un bloc ```sortie'),
    (('```python', 'print(1)', '```', '```text', '1', '```'), 6, 'attendu un bloc ```sortie'),
    (('```sortie', '1', '```'), 3, 'attendu un bloc ```python'),
    (('```python', 'print(1)', '```', '```sortie', '1', '```', '```sortie', '1', '```'), 9, 'texte après'),
])
def test_python_block_structure(body: tuple[str, ...], line: int, fragment: str) -> None:
    error = lesson_error(numbered('## A {#S1}', ':::python', *body, ':::'))
    assert (error.line, error.code) == (line, 'E020')
    assert fragment in error.message


@pytest.mark.parametrize(('opening', 'fragment'), [
    (':::point type=nombre reponse="1"', 'attribut obligatoire « id »'),
    (':::point id=P1 reponse="1"', 'attribut obligatoire « type »'),
    (':::point id=P1 type=nombre', 'attribut obligatoire « reponse »'),
    (':::point id=Q1 type=nombre reponse="1"', 'identifiant attendu P1'),
    (':::point id=P0 type=nombre reponse="1"', 'identifiant attendu P1'),
    (':::point id=P1 type=qcm reponse="1"', 'types admis'),
    (':::point id=P1 type=probleme reponse="1"', 'types admis'),
    (':::point id=P1 type=fraction reponse="1/2" tolerance="0.1"', "« tolerance » ne s'emploie pas"),
    (':::point id=P1 type=nombre reponse="1" forme=libre', 'formes admises probabilite'),
    (':::point id=P1 type=ensemble reponse="{1}" forme=libre', 'formes admises numeros'),
    (':::point id=P1 type=nombre reponse="1" variables="x"', "« variables » ne s'emploie pas"),
    (':::point id=P1 type=expression reponse="x" unite="m"', "« unite » ne s'emploie pas"),
    (':::point id=P1 type=fraction reponse="1/2" forme=developpee', 'formes admises'),
    (':::point id=P1 type=nombre reponse="1" unite="unité-beaucoup-trop-longue"', 'au plus 12'),
    (':::point id=P1 type=expression reponse="x" variables="x,yz"', 'des lettres'),
    (':::point id=P1 type=texte reponse="a||b"', 'réponse vide'),
    (':::point id=P1 type=nombre reponse="1" couleur=rouge', 'attribut « couleur » inconnu'),
    (':::point id=P1 type=nombre reponse="1" strict=true', "« strict » ne s'emploie pas"),
    (':::point id=P1 type=texte reponse="ls" strict=oui', 'valeurs admises true, false'),
    (':::point id=P1 type=texte reponse="ls" strict=True', 'valeurs admises true, false'),
])
def test_checkpoint_errors(opening: str, fragment: str) -> None:
    error = lesson_error(numbered('## A {#S1}', 'texte', opening, 'Question ?', ':::'))
    assert (error.line, error.code) == (3, 'E020')
    assert fragment in error.message


def test_checkpoint_id_repeated() -> None:
    error = lesson_error(numbered('## A {#S1}', ':::point id=P1 type=nombre reponse="1"', 'a', ':::',
                                  ':::point id=P1 type=nombre reponse="2"', 'b', ':::'))
    assert error.line == 5 and 'répété' in error.message


@pytest.mark.parametrize(('lines', 'line', 'fragment'), [
    (('- [openstax-college-algebra] couvre : x', 'du texte libre'), 4, 'ligne invalide'),
    (('- [Pas Un Id] couvre : x',), 3, "n'est pas un identifiant de référence"),
    (('- [openstax-college-algebra] couvre :',), 3, 'sans texte'),
    (('- [openstax-college-algebra] : x',), 3, 'ligne invalide'),
    (('- aucune :',), 3, 'sans raison'),
    (('- aucune : a', '- aucune : b'), 4, 'une seule ligne'),
    (('- [openstax-college-algebra] couvre : x', '- aucune : rien'), 4, 'ne se mélange pas'),
    (('- aucune : rien', '- [openstax-college-algebra] couvre : x'), 3, 'ne se mélange pas'),
])
def test_references_errors_are_e053(lines: tuple[str, ...], line: int, fragment: str) -> None:
    error = lesson_error(numbered('## A {#S1}', ':::references', *lines, ':::'))
    assert (error.code, error.line) == ('E053', line)
    assert fragment in error.message


@pytest.mark.parametrize(('line', 'result'), [
    ('## Titre {#S1}', ('Titre', 'S1')),
    ('##   Titre long  {#S2}   ', ('Titre long', 'S2')),
    ('## A {#x{#S1}', ('A', 'x{#S1')),
    ('## A } {#S1}', ('A }', 'S1')),
    ('## A {#S1} x', None),
    ('## A {S1}', None),
    ('##A {#S1}', None),
    ('## {#S1}', ('', 'S1')),
])
def test_section_heading_reading(line: str, result: tuple[str, str] | None) -> None:
    found = content._match_section(line)
    assert (found if found is None else (found[0].strip(), found[1])) == result


def test_hostile_long_lines_parse_in_linear_time() -> None:
    # Review: the heading pattern `## +(.*?) *\{#…\} *\Z` backtracked cubically: a heading of 2000
    # spaces took about 1 s, 20 000 spaces minutes. Block and citation lines had the same, milder,
    # quadratic shape. Each line below must now fail (or parse) at once.
    import time
    spaces = ' ' * 50_000
    cases = [
        ('## ' + spaces + 'x', 'E020'),
        ('## A {#S1}\n:::exemple' + spaces + 'x' + spaces + 'y', 'E020'),
        ('## A {#S1}\n:::references\n- [Pas Un Id]' + spaces + 'couvre :' + spaces + 'x' + spaces + 'y\n:::', 'E053'),
        ('## A {#S1}\n:::references\n- aucune :' + spaces + 'x' + spaces + 'y\n- aucune : z\n:::', 'E053'),
    ]
    for text, code in cases:
        start = time.perf_counter()
        error = lesson_error(text + '\n')
        assert error.code == code
        assert time.perf_counter() - start < 0.5


def test_error_string_carries_line_and_code() -> None:
    error = lesson_error(numbered('## A {#S1}', '### x'))
    assert str(error).startswith('ligne 2 : [E020] ')
    located = error.at('modules/MATH-101/C2/lecon.md')
    assert str(located).startswith('modules/MATH-101/C2/lecon.md:2: [E020] ')
    assert located.line == 2


# --- Encoding rules of §3.1 for lesson files (E005) ----------------------------------------------------

@pytest.mark.parametrize(('raw', 'line', 'fragment'), [
    (b'\xef\xbb\xbf## A {#S1}\n', 1, 'BOM'),
    (b'## A {#S1}\r\ntexte\r\n', 1, 'CR'),
    (b'## A {#S1}\n\ttexte\n', 2, 'tabulation'),
    (b'## A {#S1}\ncaf\xe9\n', 2, 'UTF-8'),
])
def test_read_content_text_rejects_bad_encoding(tmp_path: Path, raw: bytes, line: int, fragment: str) -> None:
    path = tmp_path / 'lecon.md'
    path.write_bytes(raw)
    with pytest.raises(ContentError) as caught:
        read_content_text(path, 'modules/X/lecon.md')
    assert caught.value.code == 'E005'
    assert caught.value.line == line
    assert caught.value.path == 'modules/X/lecon.md'
    assert fragment in caught.value.message


def test_read_content_text_accepts_clean_utf8(tmp_path: Path) -> None:
    path = tmp_path / 'lecon.md'
    path.write_bytes(MINIMAL.encode('utf-8'))
    assert content.read_content_text(path) == MINIMAL
