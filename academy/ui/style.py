from __future__ import annotations

# Page styling of Quant Academy (SPEC §9.1).
#
#   inject_base()       standalone only: st.set_page_config(page_title='Quant Academy', layout='wide'),
#                       the fonts and assets/style.css (paths.STYLE_PATH, anchored on
#                       academy/paths.py, never on the working directory).
#   inject_overrides()  always: ONE <style> block emitted from the page body. It comes after style.css,
#                       so it wins; inside a host app it disappears as soon as another page is selected.
#
# The overrides only restyle generic Streamlit elements; lesson and question text is never wrapped in
# raw HTML (KaTeX does not render inside HTML blocks).

import streamlit as st

from academy import paths

_FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&'
          'family=Space+Grotesk:wght@500;700&family=JetBrains+Mono&display=swap" rel="stylesheet">')

_OVERRIDES = """
<style>
/* Quant Academy overrides (SPEC 9.1): reading width, no host zoom */
[data-testid="stMainBlockContainer"], [class*="block-container"], section.main > div {
  zoom: 1 !important;
  max-width: 980px !important;
  padding-top: 2rem !important;
}
[data-testid="stMainBlockContainer"] p, [data-testid="stMainBlockContainer"] li {
  font-size: 18px !important;
  line-height: 1.6 !important;
}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
  font-size: 15px !important;
  color: #9898A0 !important;
}
[data-testid="stTextArea"] textarea {
  font-family: 'JetBrains Mono', 'DejaVu Sans Mono', monospace !important;
  font-size: 16px !important;
}
[data-testid="stFormSubmitButton"] > button, [data-testid="stButton"] > button {
  font-family: 'DM Sans', sans-serif !important;
  font-weight: 500 !important;
  font-size: 17px !important;
  border-radius: var(--radius-sm, 8px) !important;
  border: 1px solid var(--s3, #27272B) !important;
  background: var(--s1, #17171A) !important;
  color: var(--t1, #FFFFFF) !important;
  padding: 10px 22px !important;
}
[data-testid="stFormSubmitButton"] > button:hover {
  border-color: var(--mint, #00C896) !important;
  background: var(--mint-dim, rgba(0,200,150,.1)) !important;
  color: var(--mint, #00C896) !important;
}
[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"],
[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"],
[data-testid="stButton"] > button[kind="primary"] {
  background: var(--mint, #00C896) !important;
  border: none !important;
  color: #0F0F11 !important;
  font-weight: 600 !important;
}
[data-testid="stFormSubmitButton"] > button:disabled,
[data-testid="stButton"] > button:disabled {
  opacity: 0.45 !important;
}
[data-testid="stAlert"] {
  border: none !important;
}
[data-testid="stAlertContainer"] {
  border: none !important;
}
.st-card:hover {
  transform: none !important;
}
[data-testid="stForm"] {
  border: 1px solid var(--s3, #2A2A31) !important;
  border-radius: 10px !important;
}
[data-testid="stExpander"] details summary p {
  font-size: 17px !important;
}
[data-testid="stMetricLabel"] p {
  font-size: 15px !important;
}
</style>
"""


def inject_base() -> None:
    """Standalone page: page config, fonts and the host stylesheet (call once, first)."""
    st.set_page_config(page_title='Quant Academy', layout='wide')
    css = ''
    try:
        css = paths.STYLE_PATH.read_text(encoding='utf-8')
    except Exception:
        css = ''
    st.markdown(_FONTS, unsafe_allow_html=True)
    if css:
        st.markdown(f'<style>{css}</style>', unsafe_allow_html=True)


def inject_overrides() -> None:
    """One <style> block that wins over style.css (reading width, sizes, forms, alerts)."""
    st.markdown(_OVERRIDES, unsafe_allow_html=True)
