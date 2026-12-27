from __future__ import annotations

# The only place that knows where things are (SPEC §1). Nothing here reads the current working
# directory: every path is anchored on this file.

from pathlib import Path

ACADEMY_DIR = Path(__file__).resolve().parent
ROOT = ACADEMY_DIR.parent
CONTENT_DIR = ACADEMY_DIR / 'content'
CONTENT_DATA_DIR = CONTENT_DIR / 'data'
DATA_DIR = ACADEMY_DIR / 'data'            # gitignored, created on demand
WORK_DIR = ROOT / 'travail'                # gitignored, created by `lab start`
PROMPT_PATH = ACADEMY_DIR / 'prompts' / 'master_prompt.md'
SQL_PATH = ACADEMY_DIR / 'store' / 'schema.sql'
STYLE_PATH = ROOT / 'assets' / 'style.css'
