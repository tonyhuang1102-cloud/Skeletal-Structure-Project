import streamlit as st
import random

facts=[
"Italian researchers have found a new use for DNA: as a flame retardant. Coating cotton cloth with DNA extracted from herring sperm, the scientists found that the genetic material reduced the fabric’s flammability.\n(https://doi.org/10.1039/c3ta00107e)",
"The tear-producing—or lachrymatory—effect of onions is a type of chemical warfare used by the plants to ward off would-be predators and knife-wielding chefs alike. Onion cells contain pockets of fluid filled with an enzyme called allinase. When an onion is sliced, these sacs rupture, releasing the allinase which then reacts with the onion's amino acids to create sulfenic acid. That sulfenic acid then enters into another reaction, helped along by an enzyme known as lachrymatory factor synthase (LFS), which creates a volatile compound known as lachrymatory factor (LF) that wafts into the air and reacts with the nerves of your cornea, causing  uncontrollable tears. \n (https://www.smithsonianmag.com/smart-news/researchers-finally-figure-out-onion-enzyme-makes-you-cry-180964325/)",
"On August 18, 1868 French astronomer Pierre Jules César Janssen was in Guntur, India, observing an eclipse. Using a spectroscope, he detected a bright yellow spectral line near, but distinct from sodium lines. Two days later, English astronomer Joseph Norman Lockyer independently observed the same line in the Sun’s chromosphere. He concluded it indicated the presence of an unknown element. Lockyer named the element Helium after the Greek god of the Sun. \n(https://www.smithsonianmag.com/history/how-scientists-discovered-helium-first-alien-element-1868-180970057/)"
]


def show():
    st.header("Welcome to CarboCat")
    st.write("Designed by Mack and Tony")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image("assets/Chimes.png")

    with col2:
        st.subheader("Chemistry Fun Fact")
        st.write(random.choice(facts))
