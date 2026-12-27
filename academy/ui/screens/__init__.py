from __future__ import annotations

# Registry of the Quant Academy screens (SPEC §9.2): route value `qa` -> render function.
#
# Contract of a screen module (academy/ui/screens/<file>.py):
#   def render(ctx: Ctx) -> None
#     - ctx comes from academy.ui.state.get_ctx (curriculum, store, state, now, route, status, events);
#     - read the route from ctx.route ('m', 'c', 's', 'e', 'x', 'p', 'a', 'mode', 'cible', 'l');
#     - a route never grants access: ask the engine (state.gates, assessment.* raise GateError);
#     - actions: state.build_events(...) then state.commit(...), then state.go(...) or st.rerun(),
#       never inside a try block; widget keys from state.widget_key;
#     - text from academy.ui.texts (French, "tu", no praise word);
#     - shared widgets in academy.ui.widgets (md, gate_box, status_pill, nav_button, back_button, ...).
#
# Every screen is installed; _placeholder stays available for a screen under construction
# (render.placeholder = True marks it in the registry tests).
# Imports are explicit (no dynamic import in the UI package, SPEC §0).

from collections.abc import Callable
from typing import Any

import streamlit as st

from academy.ui import texts, widgets
from academy.ui.screens import (
    assessment,
    backup,
    chapter,
    courses,
    cursus,
    dashboard,
    exercises,
    lab,
    module,
    professor,
    projects,
    today,
)


def _placeholder(screen: str) -> Callable[..., Any]:
    """A safe stand-in for a screen that is not written yet: a French notice and a way back."""

    def render(ctx: Any) -> None:
        st.subheader(texts.SCREEN_LABELS.get(screen, screen))
        st.info(texts.PLACEHOLDER_SCREEN.format(label=texts.SCREEN_LABELS.get(screen, screen)))
        widgets.back_button('cours', key=f'qa_w_{screen}_back_placeholder_0')

    render.__name__ = f'placeholder_{screen}'
    render.placeholder = True   # type: ignore[attr-defined]
    return render


# qa route value -> render function of the screen
SCREENS: dict[str, Callable[..., Any]] = {
    'cours': courses.render,
    'aujourdhui': today.render,
    'cursus': cursus.render,
    'module': module.render,
    'chapitre': chapter.render,
    'exercices': exercises.render,
    'evaluation': assessment.render,
    'lab': lab.render,
    'projets': projects.render,
    'tableau': dashboard.render,
    'professeur': professor.render,
    'sauvegarde': backup.render,
}
