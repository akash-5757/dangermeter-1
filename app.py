import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Danger Meter AI",
    page_icon="⚡",
    layout="wide",
)

st.title("Danger Meter AI (Streamlit wrapper)")
st.caption("Full HTML dashboard embedded below. Scroll inside the frame if needed.")

html_path = Path("danger_meter.html")
html = html_path.read_text(encoding="utf-8")

components.html(html, height=950, scrolling=True)
