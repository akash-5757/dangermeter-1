import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Danger Meter AI",
    page_icon="⚡",
    layout="wide",
)

# Hide Streamlit header, footer, and extra padding
HIDE_ST_STYLE = """
<style>
header {visibility: hidden;}
footer {visibility: hidden;}
.main .block-container {
    padding-top: 0;
    padding-left: 0;
    padding-right: 0;
    padding-bottom: 0;
    max-width: 100%;
}
</style>
"""
st.markdown(HIDE_ST_STYLE, unsafe_allow_html=True)

# Load full HTML
html_path = Path("danger_meter.html")
html = html_path.read_text(encoding="utf-8")

# Embed full-screen feeling iframe (no extra title/caption)
components.html(html, height=900, scrolling=False)
