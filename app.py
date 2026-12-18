import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="InAmigos Foundation | Uniting Minds for Change",
    page_icon="🌟",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove default Streamlit padding so the website fills the screen cleanly
st.markdown(
    """
    <style>
      .block-container {
        padding: 0 !important;
        max-width: 100% !important;
      }
      header[data-testid="stHeader"] {
        display: none;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = Path("index.html").read_text(encoding="utf-8")

# Generous height with scrolling so all 8 sections and buttons work smoothly
components.html(html_code, height=4200, scrolling=True)
