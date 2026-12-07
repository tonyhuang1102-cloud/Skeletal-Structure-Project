import streamlit as st
from pathlib import Path
from views import home, generator, flashcards, about, studyguide, reaction_predictor

BANNER_PATH = Path(__file__).parent / "assets" / "WebsiteBanner.png"

st.set_page_config(page_title="CarboCat", layout="wide")

pages = [
    st.Page(home.show, title="Home", default=True),
    st.Page(generator.show, title="Structure Generator", url_path="generator"),
    st.Page(flashcards.show, title="Flashcards", url_path="flashcards"),
    st.Page(studyguide.show, title="Study Guide", url_path="studyguide"),
    st.Page(reaction_predictor.show, title="Reaction Predictor", url_path="reaction_predictor"),
    st.Page(about.show, title="About", url_path="about")
]

pg = st.navigation(pages, position="hidden")

with st.popover("☰ Menu"):
    for page in pages:
        st.page_link(page, label=page.title, use_container_width=True)

st.image(BANNER_PATH, use_container_width=True)
pg.run()