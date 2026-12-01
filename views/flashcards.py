import streamlit as st
import random
from pathlib import Path

decks = {
    "Functional Groups": {
    "meth-": "1 carbon",
    "eth-": "2 carbon chain",
    "prop-": "3 carbon chain",
    "but-": "4 carbon chain",
    "pent-": "5 carbon chain",
    "hex-": "6 carbon chain",
    "hept-": "7 carbon chain",
    "oct-": "8 carbon chain",
    "non-": "9 carbon chain",
    "dec-": "10 carbon chain",
    "-ol": "Alcohol",
    "-al": "Aldehyde",
    "-one": "Ketone",
    "chloro-": "Chlorine substituent",
    "fluoro-": "Fluorine substituent",
    "bromo-": "Bromine substituent",
    "iodo-": "Iodine substituent",
    "-oic acid": "Carboxylic acid",
    "-ene / -en": "Alkene (double bond)",
    "-ane / -an": "Alkane (single bonds)",
    "-yne / -yn": "Alkyne (triple bond)"
}, 
"Stereochemistry":{
    "Stereochemistry": "a branch of chemistry that involves the study of the different spatial arrangements of atoms in molecules",
    "Constitutional Isomers": "Molecules with the same molecular formula but different connectivity",
    "Stereoisomers": "Molecules with the same molecular formula and connectivity, but different arrangement of atoms in space",
    "Enantiomers": "Stereoisomers that are non-superimposable mirror images [chiral]",
    "Diastereomers": "Stereoisomers but are not mirror images",
    "Chiral Center": "A tetrahedral [sp3] carbon atom that is bonded to 4 unique substances",
    "Meso Compound": "A molecule that contains 2 or more chiral centers but is not chiral as it is superimposable on its mirror image [achiral]",
    "Chiral": "adjective denoting that an object is non-superimposable on its mirror image",
    "Achiral": "adjective denoting that an object is superimposable on its mirror image [ie has a plane of symmetry]",
    "Superimposable": "Identical"},
"New deck":{
    "blah":"blah"

}
}

def restart():
    st.session_state.deck = list(decks[st.session_state.deck_selector].keys())
    st.session_state.loaded_category = st.session_state.deck_selector
    random.shuffle(st.session_state.deck)
    st.session_state.index = 0
    st.session_state.revealed = False
    st.session_state.known = []
    st.session_state.unknown = []

def review_unknown():
    st.session_state.deck = st.session_state.unknown.copy()
    random.shuffle(st.session_state.deck)
    st.session_state.index = 0
    st.session_state.revealed = False
    st.session_state.known = []
    st.session_state.unknown = []

def next_card(know):
    if st.session_state.index >= len(st.session_state.deck):
        return
    card = st.session_state.deck[st.session_state.index]
    if know:
        st.session_state.known.append(card)
    else:
        st.session_state.unknown.append(card)
    st.session_state.index += 1
    st.session_state.revealed = False

def reveal():
    st.session_state.revealed = not st.session_state.revealed

def show():
    st.html(Path("styles/flashcards.css"))
    st.header("Flashcards")
    st.selectbox("Select a Deck", options=list(decks.keys()), key="deck_selector", on_change=restart)


    if "loaded_category" not in st.session_state or st.session_state.loaded_category != st.session_state.deck_selector:
        restart()

    deck = st.session_state.deck
    index = st.session_state.index

    st.progress(index / len(deck))

    if index >= len(deck):
        st.success("Finished!")
        st.write(f"Known: {len(st.session_state.known)}")
        st.write(f"Unknown: {len(st.session_state.unknown)}")

        col1, col2 = st.columns(2)
        with col1:
            st.button("Restart All", on_click=restart)
        with col2:
            st.button("Review Unknown", on_click=review_unknown,disabled=not st.session_state.unknown)
    else:
        card = deck[index]
        st.write(f"Card {index + 1} of {len(deck)}")

        with st.container(border=True):
            st.subheader(card)
            if st.session_state.revealed:
                st.write(decks[st.session_state.deck_selector][card])
            st.button("Reveal / Hide Answer", on_click=reveal)

        col1, col2 = st.columns(2)
        with col1:
            st.button("![RightButton](app/static/RightButton.png)", on_click=next_card, args=(True,), key="right_button")
        with col2:
            st.button("![UnsureButton](app/static/UnsureButton.png)", on_click=next_card, args=(False,), key="unsure_button")
