"""PsyMa — application Streamlit autonome, interface locale dans le navigateur."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "web" / "index.html"
st.set_page_config(page_title="PsyMa · Laboratorio narrativo", page_icon="🧭", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown(
    """<style>
    [data-testid="stMainBlockContainer"]{max-width:100%;padding:0 10px 12px;}
    [data-testid="stHeader"]{background:transparent;}
    iframe{border:0;border-radius:12px;}
    </style>""", unsafe_allow_html=True
)
with st.sidebar:
    st.header("PsyMa")
    st.caption("Simulatore indipendente, per personaggi di finzione.")
    st.link_button("Numerologia", "https://numerology-d67m6xsvakai48nqurxcre.streamlit.app/")
    st.link_button("MaYi", "https://zrtkmfnwbmsn8czcy8ys7m.streamlit.app/")
    st.download_button("Scarica la versione HTML offline", HTML.read_bytes(), "PsyMa.html", "text/html")
    st.info("Incolla gli output dei programmi. I dati del personaggio rimangono nel browser: usa Esporta progetto JSON per conservarli.")
    st.caption("Nessuna diagnosi o valutazione di rischio reale.")
components.html(HTML.read_text(encoding="utf-8"), height=2600, scrolling=True)
