import streamlit as st
import random
from pathlib import Path

def show():
    st.header("Study Guide")

    folder = Path(__file__).resolve().parent.parent / "studyguide" / "carbocation"

    st.markdown((folder / "carbocationStability.md").read_text(encoding="utf-8"))
    st.image(folder / "carbocation_ex.png", width=500)

    st.divider()

    st.markdown((folder / "hyperconjugation.md").read_text(encoding="utf-8"))
    st.image(folder / "hyperconjugation_ex.png", width=500)

    st.divider()

    st.markdown((folder / "inductive.md").read_text(encoding="utf-8"))
    st.image(folder / "inductive.png", width=500)

    st.divider()

    st.markdown((folder / "resonance.md").read_text(encoding="utf-8"))
    st.image(folder / "resonance_ex.png", width=500)

