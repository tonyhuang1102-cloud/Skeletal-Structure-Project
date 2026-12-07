"""Introductory SN1/SN2/E1/E2 rules based on the supplied textbook table."""
SUBSTRATES = ("Methyl", "Primary — unhindered", "Primary — branched", "Secondary", "Tertiary")
REAGENT_TYPES = ("Poor nucleophile", "Weakly basic, good nucleophile", "Strongly basic, unhindered nucleophile", "Strongly basic, hindered nucleophile")
POOR, GOOD, SMALL, BULKY = REAGENT_TYPES
RULES = {
    substrate: dict(zip(REAGENT_TYPES, row))
    for substrate, row in zip(SUBSTRATES, (
        ("No reaction", "SN2", "SN2", "SN2"),
        ("No reaction", "SN2", "SN2", "E2"),
        ("No reaction", "SN2", "E2", "E2"),
        ("Slow SN1/E1", "SN2", "E2", "E2"),
        ("SN1/E1", "SN1/E1", "E2", "E2")
    ))
}
# Dummy atom (*) denotes the position attached to the substrate in a substitution product.
REAGENTS = {
    POOR: {"Water (H2O)": "*O", "Ethanol (EtOH)": "*OCC"},
    GOOD: {"Iodide (I−)": "*I", "Bromide (Br−)": "*Br", "Chloride (Cl−)": "*Cl", "Cyanide (CN−, C attack)": "*C#N", "Azide (N3−)": "*N=[N+]=[N-]", "Acetate (CH3COO−)": "*OC(=O)C", "Methanethiolate (CH3S−)": "*SC"},
    SMALL: {"Hydroxide (OH−)": "*O", "Methoxide (CH3O−)": "*OC", "Ethoxide (CH3CH2O−)": "*OCC"},
    BULKY: {"tert-Butoxide (t-BuO−)": "*OC(C)(C)C"}
}


def predict(substrate, reagent_type, solvent="Unknown", heated=False,
            beta_h=None, anti=None, leaving_group="Good", no_rearrangement=False):
    table = RULES[substrate][reagent_type]
    result = {"table": table, "mechanism": table, "alternatives": [], "notes": [], "product": "Not determined", "rank": None}
    notes = result["notes"]
    mech = table
    if substrate == "Methyl":
        beta_h = False
    if leaving_group == "Poor":
        mech = "Uncertain"
        notes.append("A poor leaving group makes the textbook prediction unreliable.")
    elif table == "No reaction":
        notes.append("The textbook table predicts no appreciable reaction under ordinary conditions.")
    elif table == "E2":
        if beta_h is False:
            mech = "Uncertain"
            notes.append("E2 is impossible without a beta hydrogen. A hindered primary substrate may react slowly by SN2; do not assume a major product.")
        elif anti is False:
            mech = "Uncertain"
            notes.append("Ordinary E2 requires an accessible anti-periplanar beta C–H bond and leaving group.")
        else:
            notes.append("A strong base favors concerted beta elimination for this substrate.")
            if beta_h is None or anti is None:
                notes.append("E2 is conditional on an available beta hydrogen and suitable geometry.")
            if substrate != "Tertiary" and reagent_type == SMALL:
                result["alternatives"].append("SN2")
    elif table == "SN2":
        notes.append("The table favors concerted backside substitution for this substrate and reagent.")
        if substrate == "Primary — branched":
            notes.append("Beta branching can strongly slow SN2, especially for neopentyl substrates.")
        if solvent == "Polar protic":
            notes.append("Protic solvation can slow anionic nucleophiles; the rate and competition depend on the actual reagent.")
        if reagent_type in (SMALL, BULKY) and beta_h is not False and substrate != "Methyl":
            result["alternatives"].append("E2")
            if heated:
                mech = "SN2/E2 competition"
                notes.append("Heat and a strong base can increase elimination competition; no unique major pathway is assigned.")
    else:  # SN1/E1 competition in the textbook table
        if table.startswith("Slow"):
            notes.append("The textbook labels this secondary-substrate ionization as slow.")
        notes.append("Ionization may lead to competing substitution and elimination through a carbocation.")
        if solvent in ("Polar aprotic", "Other"):
            mech = "Uncertain (SN1/E1)"
            notes.append("The ionization prediction needs a suitable ionizing medium; this solvent category alone is insufficient.")
        elif beta_h is False and no_rearrangement:
            mech = "SN1"
            notes.append("Without a beta hydrogen and assuming no rearrangement, direct E1 is excluded.")
        elif solvent == "Polar protic" and beta_h is True and heated:
            mech = "E1"
            result["alternatives"].append("SN1")
            notes.append("Heat often favors elimination, but the product ratio is not determined by this heuristic.")
        elif solvent == "Polar protic" and not heated:
            mech = "SN1"
            if beta_h is not False or not no_rearrangement:
                result["alternatives"].append("E1")
            notes.append("At lower temperature in an ionizing solvent, substitution is a tentative textbook preference, not a guaranteed major pathway.")
        else:
            mech = "SN1/E1 competition"
            notes.append("More conditions are needed to favor one pathway.")
    result["mechanism"] = mech
    if mech == "No reaction":
        result["product"] = "No appreciable conversion predicted"
    elif mech in ("SN1", "SN2"):
        result["product"] = "Substitution product"
        if mech == "SN2":
            notes.append("Expect inversion at a specified stereogenic reaction center.")
        else:
            notes.append("Carbocation rearrangement and stereochemical mixtures are possible.")
    elif mech in ("E1", "E2"):
        result["rank"] = "Hofmann" if mech == "E2" and reagent_type == BULKY else "Zaitsev"
        result["product"] = f"Alkene — {result['rank']} tendency"
        notes.append("Regioselectivity is a tendency, not a guarantee; alkene stereochemistry and exact product ratios are not predicted.")
    return result
