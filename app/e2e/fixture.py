"""Builds a compiled content folder where MATH-101.C1 has hand-written cards, for the e2e check of
every card type (mission, prediction, question card, trap with confidence, worked example with a
« pourquoi » question, series with its `sinon` card, « Prédis la sortie », recap).

The cards are the fixture of tests/academy/test_export_web.py (CARTES_TOML, CARTES_MD, SVG): this
script reuses them, it does not copy them. Nothing is written in academy/content.

    python3 app/e2e/fixture.py <dossier de sortie>      (from the repository root)
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from academy import paths  # noqa: E402
from academy.engine.content import PARCOURS_FILE  # noqa: E402
from academy.tools import export_web  # noqa: E402
from tests.academy.test_export_web import CARTES_MD, CARTES_TOML, SVG  # noqa: E402


def build(out: Path, module: str, chapter: str, toml: str, md: str, figures: dict[str, str] | None = None,
          only: tuple[str, ...] = (), files: dict[str, bytes] | None = None, others: dict[str, str] | None = None,
          python: bool = False) -> int:
    """Compile the content into `out` with cartes.toml, cartes.md, figures, spreadsheet files (`fichiers/`) and `others`
    (quiz.toml, exercices.toml…) of one chapter replaced. `only`: the modules kept (every module when empty), for a
    fixture that needs one chapter; the learning paths name the others, so they are left out too. `python`: with the
    engine that runs the programs (scripts/python-engine.mjs), which nothing else needs."""
    def left_out(folder: str, names: list[str]) -> list[str]:
        if only and Path(folder) == paths.CONTENT_DIR / 'modules':
            return [name for name in names if name not in only]
        if only and Path(folder) == paths.CONTENT_DIR:
            return [name for name in names if name in ('__pycache__', PARCOURS_FILE)]
        return [name for name in names if name == '__pycache__']

    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / 'content'
        shutil.copytree(paths.CONTENT_DIR, tree, ignore=left_out)
        folder = tree / 'modules' / module / chapter
        (folder / 'cartes.toml').write_text(toml, encoding='utf-8')
        (folder / 'cartes.md').write_text(md, encoding='utf-8')
        for name, text in (others or {}).items():
            (folder / name).write_text(text, encoding='utf-8')
        (folder / 'figures').mkdir(exist_ok=True)
        for name, svg in (figures or {}).items():
            (folder / 'figures' / name).write_text(svg, encoding='utf-8')
        shutil.rmtree(folder / 'fichiers', ignore_errors=True)
        for name, raw in (files or {}).items():
            (folder / 'fichiers').mkdir(exist_ok=True)
            (folder / 'fichiers' / name).write_bytes(raw)
        if export_web.main(['--racine', str(tree), '--out', str(out)]) != 0:
            return 1
    if python and subprocess.run(['node', str(ROOT / 'app' / 'scripts' / 'python-engine.mjs'), str(out)], cwd=ROOT / 'app').returncode != 0:
        return 1
    render = subprocess.run(['node', str(ROOT / 'app' / 'scripts' / 'render-content.mjs'), str(out)], cwd=ROOT / 'app')
    return render.returncode


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    return build(Path(argv[0]).resolve(), 'MATH-101', 'C1', CARTES_TOML, CARTES_MD, {'echelle-priorites.svg': SVG})


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
