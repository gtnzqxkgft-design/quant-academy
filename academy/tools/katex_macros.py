from __future__ import annotations

# KaTeX allow-list of Quant Academy (SPEC §3.1, rule E021 of tools/validate.py).
#
# Every command of ALLOWED_COMMANDS was rendered without error by KaTeX 0.16.47 (standalone) with
# strict='error' on 2026-12-15, as were the symbol commands and the environments below. Adding a
# command means rendering it first, then adding it here and to the table of §3.1. The version of
# KaTeX bundled inside Streamlit 1.68 was not determined: a command that fails in the browser is
# removed from this file (SPEC §12, risk 9).
#
# Names are stored without the backslash. Standard library only; nothing here is imported by the app.

KATEX_VERSION = '0.16.47'

# The allow-list of §3.1: the 147 commands whose name is made of letters (one frozenset).
ALLOWED_COMMANDS: frozenset[str] = frozenset({
    # Greek
    'alpha', 'beta', 'gamma', 'delta', 'epsilon', 'varepsilon', 'theta', 'lambda', 'mu', 'nu', 'pi',
    'rho', 'sigma', 'tau', 'phi', 'varphi', 'omega', 'Gamma', 'Delta', 'Lambda', 'Pi', 'Sigma', 'Phi',
    'Omega',
    # Relations and operators
    'times', 'cdot', 'div', 'pm', 'mp', 'leq', 'geq', 'neq', 'le', 'ge', 'ne', 'leqslant', 'geqslant',
    'approx', 'equiv', 'sim', 'propto', 'in', 'notin', 'subset', 'subseteq', 'cup', 'cap', 'setminus',
    'emptyset', 'varnothing', 'infty', 'to', 'mapsto', 'rightarrow', 'leftarrow', 'Rightarrow',
    'Leftrightarrow', 'iff', 'implies', 'forall', 'exists', 'neg', 'land', 'lor', 'mid', 'top', 'prime',
    'circ', 'ast', 'star', 'perp', 'parallel', 'ell',
    # Dots, spacing, delimiters
    'dots', 'ldots', 'cdots', 'vdots', 'ddots', 'quad', 'qquad', 'left', 'right', 'big', 'Big', 'bigg',
    'Bigg', 'lvert', 'rvert', 'lVert', 'rVert', 'langle', 'rangle', 'lfloor', 'rfloor', 'lceil', 'rceil',
    'llbracket', 'rrbracket',
    # Big operators and functions
    'sum', 'prod', 'int', 'lim', 'max', 'min', 'sup', 'inf', 'ln', 'log', 'exp', 'sin', 'cos', 'tan',
    'det', 'partial', 'nabla', 'displaystyle',
    # One argument
    'sqrt', 'overline', 'underline', 'bar', 'hat', 'tilde', 'vec', 'dot', 'text', 'textbf', 'textit',
    'texttt', 'mathrm', 'mathbf', 'mathbb', 'mathcal', 'operatorname', 'boxed', 'cancel', 'underbrace',
    'overbrace', 'substack',
    # Two arguments
    'frac', 'dfrac', 'tfrac', 'binom', 'overset', 'underset', 'stackrel',
    # Environments
    'begin', 'end',
})

# Commands made of one non-letter character: spacing '\,' '\;' '\:' '\!' '\ ' (backslash space),
# the line break '\\' (inside environments) and the escapes '\%' '\$' '\_' '\{' '\}' '\&' '\#'.
ALLOWED_SYMBOL_COMMANDS: frozenset[str] = frozenset({',', ';', ':', '!', ' ', '\\', '%', '$', '_', '{', '}',
                                                     '&', '#'})

# The only environments allowed after \begin / \end (`align` fails inline).
ALLOWED_ENVIRONMENTS: frozenset[str] = frozenset({'aligned', 'cases', 'matrix', 'pmatrix', 'bmatrix',
                                                  'vmatrix', 'array'})

# Commands whose argument is set in text mode: an underscore inside is written '\_' (E021) and
# French letters are fine there.
TEXT_MODE_COMMANDS: frozenset[str] = frozenset({'text', 'textbf', 'textit', 'texttt'})

# Known failures, kept so that nobody retries them (§3.1).
KNOWN_FAILURES: tuple[str, ...] = ('\\euro', '\\og', '\\fg', '\\mathbbm', '\\SI', '\\numprint', '\\nombre',
                                   '\\up', '\\ensuremath', '\\label', 'tabular', 'align')


def is_allowed_command(name: str) -> bool:
    """True for a command of the allow-list, given without its backslash ('frac', ',', '%')."""
    return name in ALLOWED_COMMANDS or name in ALLOWED_SYMBOL_COMMANDS
