import streamlit as st
from src.reaction_rules import SUBSTRATES, REAGENT_TYPES, REAGENTS, predict
from src.product_generator import analyze_substrate, generate_products, molecule_image


def simple_prediction(substrate, reagent_type, solvent, heated, info=None):
    # Default textbook assumptions when no molecular structure is supplied.
    beta_h = bool(info["beta"]) if info is not None else substrate != "Methyl"
    leaving_group = info["leaving_group"] if info is not None else "Good"
    return predict(substrate, reagent_type, solvent=solvent, heated=heated,
                   beta_h=beta_h, leaving_group=leaving_group)


def show():
    st.header("Reaction Predictor")
    st.write("Answer four questions to predict the reaction mechanism and major product type.")

    substrate = st.radio("1. Type of alkyl-halide", SUBSTRATES, key="simple_rxn_substrate")
    reagent_type = st.radio("2. Type of nucleophile / base", REAGENT_TYPES,
                            key="simple_rxn_reagent_type")
    solvent = st.radio("3. Type of solvent", ["Polar protic", "Polar aprotic"],
                       horizontal=True, key="simple_rxn_solvent")
    heated = st.radio("4. Is heat applied?", ["No", "Yes"],
                      horizontal=True, key="simple_rxn_heat") == "Yes"

    with st.expander("Optional: Draw the product structure"):
        smiles = st.text_input("Substrate SMILES", placeholder="CC(Br)CC",
                               help="Enter a simple, noncyclic alkyl halide.", key="simple_rxn_smiles")
        choices = REAGENTS[reagent_type]
        reagent = st.selectbox("Specific reagent (needed for substitution drawings)",
                               ["Not specified", *choices],
                               key=f"simple_rxn_reagent_{REAGENT_TYPES.index(reagent_type)}")
        st.caption("The molecule will automatically determine the substrate type when provided.")

    if not st.button("Predict Reaction", key="simple_rxn_predict"):
        return

    info = None
    if smiles.strip():
        try:
            info = analyze_substrate(smiles.strip())
        except ValueError as error:
            st.error(str(error))
            return
        if substrate != info["category"]:
            substrate = info["category"]
            st.info(f"Detected substrate type: {substrate}. Using this instead of your manual selection.")
        st.image(molecule_image(smiles.strip()), caption="Substrate", width=350)

    result = simple_prediction(substrate, reagent_type, solvent, heated, info)
    mechanism = result["mechanism"]
    st.divider()
    st.subheader("Prediction")
    st.markdown(f"**Mechanism:** {mechanism}")
    st.markdown(f"**Major product type:** {result['product']}")

    explanations = {
        "SN1": "A carbocation can form, and substitution is usually favored without heating.",
        "SN2": "The nucleophile replaces the leaving group in one step. A chiral reaction center undergoes inversion.",
        "E1": "A carbocation can form, and heating favors elimination to produce an alkene.",
        "E2": "A strong base removes a neighboring hydrogen as the leaving group departs, forming an alkene.",
        "No reaction": "The substrate and nucleophile combination is not favorable under typical textbook conditions.",
        "SN2/E2 competition": "A strong base and heat can favor elimination, but substitution can also occur.",
        "Uncertain (SN1/E1)": "SN1 and E1 require a suitable ionizing medium. A polar aprotic solvent alone does not establish that either pathway is favored.",
        "SN1/E1 competition": "Substitution and elimination can compete; the major pathway cannot be assigned confidently."
    }
    explanation = explanations.get(mechanism)
    if explanation is None:
        explanation = result["notes"][0] if result["notes"] else "The available information does not support a unique prediction."
    st.write(explanation)
    if mechanism == "SN2":
        if solvent == "Polar aprotic":
            st.write("Polar aprotic solvents generally favor SN2 with anionic nucleophiles.")
        else:
            st.write("Polar protic solvents can slow SN2 by solvating anionic nucleophiles.")
    if result["rank"] == "Hofmann":
        st.write("A bulky base often favors the less substituted alkene (Hofmann product).")
    elif result["rank"] == "Zaitsev":
        st.write("The more substituted alkene is often favored (Zaitsev product).")
    if result["table"].startswith("Slow"):
        st.caption("This reaction is generally slow for secondary substrates.")
    if result["alternatives"]:
        st.caption("Possible competing mechanism: " + ", ".join(result["alternatives"]))
    st.caption("Predictions are based on general organic chemistry rules. Actual products may vary depending on reaction conditions.")

    if info is None:
        st.info("Enter a SMILES string in the optional section to see molecular product drawings.")
        return

    # SN1/E1 drawings are explicitly unrearranged candidates, not guaranteed major products.
    try:
        products, note = generate_products(info, result, choices.get(reagent),
                                           no_rearrangement=True)
        if not products:
            st.info(note)
            return
        st.subheader("Product structures")
        if mechanism in ("SN1", "E1"):
            st.caption("Unrearranged candidates only; actual products may differ if the carbocation rearranges.")
        if sum(p["favored"] for p in products) > 1:
            st.caption("Several candidates tie; no unique major product is assigned.")
        for product in products:
            label = "Favored candidate" if product["favored"] else "Alternative candidate"
            st.markdown(f"**{label}**")
            st.image(molecule_image(product["smiles"]), width=350)
            st.code(product["smiles"], language=None)
        st.caption("Drawings show product candidates; exact stereoisomer ratios are not predicted.")
    except (ValueError, RuntimeError) as error:
        st.warning(f"Unable to draw a product: {error}")
