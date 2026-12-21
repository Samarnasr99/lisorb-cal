"""LiSorb-Cal R2. Serve the checksum-verified, self-contained browser release."""
from hashlib import sha256
from pathlib import Path

import streamlit as st
from streamlit.components.v1 import html

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title="LiSorb-Cal R2", layout="wide", initial_sidebar_state="collapsed")


@st.cache_data(show_spinner=False)
def load_release(expected: str) -> str:
    payload = BASE / "payload"
    data = b"".join((payload / f"r2-{i:02d}.bin").read_bytes() for i in range(23))
    if sha256(data).hexdigest() != expected:
        raise ValueError("Release integrity check failed.")
    return data.decode("utf-8")


try:
    digest = (BASE / "release.sha256").read_text(encoding="utf-8-sig").split()[0]
    document = load_release(digest)
except (OSError, ValueError, IndexError):
    st.error("R2 failed its file check. Reload once the update is complete.")
    st.stop()

st.markdown(
    '<style>.block-container{padding:1rem 0 0;max-width:100%}'
    'header[data-testid="stHeader"]{display:none}</style>',
    unsafe_allow_html=True,
)
html(document, height=1500, scrolling=True)
