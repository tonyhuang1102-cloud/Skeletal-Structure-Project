"""CarboCat website (Flask).
Run locally with:  flask --app app run --debug
Each function below with @app.route(...) is one page of the site.
"""
import random
from pathlib import Path

import markdown
from flask import Flask, abort, render_template, request
from markupsafe import Markup
from rdkit import Chem, RDLogger

from src.content import DECKS, FACTS
from src.drawing import GROUP_COLORS, css_color, highlighted_structure, smiles_to_svg
from src.functional_groups import find_functional_groups
from src.product_generator import analyze_substrate, generate_products
from src.reaction_rules import REAGENT_TYPES, REAGENTS, SUBSTRATES, predict
from acids import ACIDS
from src.pubchem import lookup


BASE_DIR = Path(__file__).resolve().parent
STUDY_GUIDE_DIR = BASE_DIR / "studyguide" 

app = Flask(__name__)
RDLogger.DisableLog("rdApp.*")  # keep invalid-SMILES warnings out of the server log

# The pages listed in the navigation bar: (page function name, label).
NAV_PAGES = [
    ("home", "Home"),
    ("generator", "Structure Generator"),
    ("flashcards", "Flashcards"),
    ("studyguide", "Study Guide"),
    ("reaction_predictor", "Reaction Predictor"),
    ("poweracid", "Power Acid"),
    ("about", "About")
]


@app.context_processor
def inject_nav():
    return {"nav_pages": NAV_PAGES}


@app.route("/")
def home():
    return render_template("home.html", fact=random.choice(FACTS))


@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/poweracid")
def poweracid():
    acid1, acid2 = random.sample(ACIDS, 2)
    return render_template("power_acid.html", acid1=acid1, acid2=acid2)

@app.route("/poweracid/result")
def poweracid_result():
    choice = request.args["choice"]
    by_name = {acid["name"]: acid for acid in ACIDS}
    first = by_name[request.args["first"]]
    second = by_name[request.args["second"]]
    if first["pka"] < second["pka"]:
        stronger = first
    else:
        stronger = second

    if first["pka"] == second["pka"]:
        result = "It's a tie! They have the same pKa."
    elif choice == stronger["name"]:
        result = "Correct!"
    else:
        result = "Oops!"
    return render_template("power_acid_result.html", result=result, first=first, second=second)

# ---------------------------------------------------------------- Study guide


STUDY_GUIDE_TOPICS = {
    "Carbocation Stability": [
        ("carbocation/carbocationStability.md", ["Carbocation/carbocation_ex.png"]),
        ("carbocation/resonance.md", ["Carbocation/resonance_ex.png"]),
        ("carbocation/hyperconjugation.md", ["Carbocation/hyperconjugation_ex.png"]),
        ("carbocation/inductive.md", ["Carbocation/inductive.png"])
    ],
    "Acidity Trends":[
        ("acidtrend/charge.md", ["Acid/acid_charge.png"]),
        ("acidtrend/size.md", ["Acid/acid_size.png"]),
        ("acidtrend/electronegativity.md", ["Acid/acid_electronegativity.png"]),
        ("acidtrend/hybridization.md", ["Acid/acid_hybridization.png"]),
        ("acidtrend/resonance.md", ["Acid/acid_resonance.png", "Acid/acid_visRes.png"]),
        ("acidtrend/inductive.md", ["Acid/acid_inductive.png", "Acid/acid_visInd.png"])
    ]
}


@app.route("/studyguide")
def studyguide():
    chosen = request.args.get("topic", "Carbocation Stability")
    if chosen not in STUDY_GUIDE_TOPICS:
        abort(404)
    sections = []
    for md_file, images in STUDY_GUIDE_TOPICS[chosen]:
        lines = (STUDY_GUIDE_DIR / md_file).read_text(encoding="utf-8").strip().splitlines()
        # The first line of each file is used as the section heading.
        title = lines[0].strip().rstrip(":")
        body = Markup(markdown.markdown("\n".join(lines[1:])))
        sections.append({"title": title, "body": body, "images": images})
    return render_template("studyguide.html", sections=sections, topics=STUDY_GUIDE_TOPICS, chosen=chosen)


# ---------------------------------------------------------------- Flashcards

@app.route("/flashcards")
def flashcards():
    # The decks are handed to the browser, and static/js/flashcards.js runs the quiz there.
    return render_template("flashcards.html", decks=DECKS)


# ---------------------------------------------------------------- Structure generator

@app.route("/generator")
def generator():
    
    smiles = request.args.get("smiles", "CCO").strip()

    name = request.args.get("name", "").strip()
    lookup_error = None
    if name:
        found = lookup(name)
        if found:
            smiles = found
        else:
            smiles=""
            lookup_error = f"Could not find {name}"


    show_hybridization = request.args.get("hybridization") == "on"
    chosen = set(request.args.getlist("group"))

    context = {"smiles": smiles, "show_hybridization": show_hybridization,"lookup_error": lookup_error,
               "error": None, "groups": [], "svg": None}

    if smiles:
        molecule = Chem.MolFromSmiles(smiles) if len(smiles) <= 500 else None
        if molecule is None:
            context["error"] = "Invalid SMILES string"
        else:
            selected = []
            for i, group in enumerate(find_functional_groups(molecule)):
                color = GROUP_COLORS[i % len(GROUP_COLORS)]
                is_on = group["name"] in chosen
                context["groups"].append({"name": group["name"], "on": is_on,
                                          "color": css_color(color)})
                if is_on:
                    selected.append({"group": group, "color": color})
            context["svg"] = Markup(highlighted_structure(molecule, selected, show_hybridization))

    return render_template("generator.html", **context)


# ---------------------------------------------------------------- Reaction predictor

EXPLANATIONS = {
    "SN1": "A carbocation can form, and substitution is usually favored without heating.",
    "SN2": "The nucleophile replaces the leaving group in one step. A chiral reaction center undergoes inversion.",
    "E1": "A carbocation can form, and heating favors elimination to produce an alkene.",
    "E2": "A strong base removes a neighboring hydrogen as the leaving group departs, forming an alkene.",
    "No reaction": "The substrate and nucleophile combination is not favorable under typical textbook conditions.",
    "SN2/E2 competition": "A strong base and heat can favor elimination, but substitution can also occur.",
    "Uncertain (SN1/E1)": "SN1 and E1 require a suitable ionizing medium. A polar aprotic solvent alone does not establish that either pathway is favored.",
    "SN1/E1 competition": "Substitution and elimination can compete; the major pathway cannot be assigned confidently.",
}
SOLVENTS = ["Polar protic", "Polar aprotic"]


def simple_prediction(substrate, reagent_type, solvent, heated, info=None):
    # Default textbook assumptions when no molecular structure is supplied.
    beta_h = bool(info["beta"]) if info is not None else substrate != "Methyl"
    leaving_group = info["leaving_group"] if info is not None else "Good"
    return predict(substrate, reagent_type, solvent=solvent, heated=heated,
                   beta_h=beta_h, leaving_group=leaving_group)


def pick(value, options):
    """Use the submitted value only if it is one of the allowed options."""
    return value if value in options else options[0]


@app.route("/reaction-predictor")
def reaction_predictor():
    args = request.args
    form = {
        "substrate": pick(args.get("substrate"), SUBSTRATES),
        "reagent_type": pick(args.get("reagent_type"), REAGENT_TYPES),
        "solvent": pick(args.get("solvent"), SOLVENTS),
        "heated": args.get("heated") == "Yes",
        "smiles": args.get("smiles", "").strip(),
        "reagent": args.get("reagent", ""),
    }
    page = {"form": form, "substrates": SUBSTRATES, "reagent_types": REAGENT_TYPES,
            "reagents": {t: list(REAGENTS[t]) for t in REAGENT_TYPES}, "solvents": SOLVENTS,
            "submitted": "predict" in args}
    if not page["submitted"]:
        return render_template("reaction_predictor.html", **page)

    substrate = form["substrate"]
    choices = REAGENTS[form["reagent_type"]]
    info = None
    if form["smiles"]:
        try:
            info = analyze_substrate(form["smiles"])
        except ValueError as error:
            page["error"] = str(error)
            return render_template("reaction_predictor.html", **page)
        if substrate != info["category"]:
            substrate = info["category"]
            page["detected"] = substrate
        page["substrate_svg"] = Markup(smiles_to_svg(form["smiles"]))

    result = simple_prediction(substrate, form["reagent_type"], form["solvent"], form["heated"], info)
    mechanism = result["mechanism"]

    notes = []
    explanation = EXPLANATIONS.get(mechanism)
    if explanation is None:
        explanation = result["notes"][0] if result["notes"] else "The available information does not support a unique prediction."
    notes.append(explanation)
    if mechanism == "SN2":
        if form["solvent"] == "Polar aprotic":
            notes.append("Polar aprotic solvents generally favor SN2 with anionic nucleophiles.")
        else:
            notes.append("Polar protic solvents can slow SN2 by solvating anionic nucleophiles.")
    if result["rank"] == "Hofmann":
        notes.append("A bulky base often favors the less substituted alkene (Hofmann product).")
    elif result["rank"] == "Zaitsev":
        notes.append("The more substituted alkene is often favored (Zaitsev product).")

    captions = []
    if result["table"].startswith("Slow"):
        captions.append("This reaction is generally slow for secondary substrates.")
    if result["alternatives"]:
        captions.append("Possible competing mechanism: " + ", ".join(result["alternatives"]))

    page["result"] = {"mechanism": mechanism, "product": result["product"],
                      "notes": notes, "captions": captions}

    if info is not None:
        products_view = {"items": [], "captions": [], "message": None, "warning": None}
        try:
            products, note = generate_products(info, result, choices.get(form["reagent"]),
                                               no_rearrangement=True)
            if not products:
                products_view["message"] = note
            else:
                if mechanism in ("SN1", "E1"):
                    products_view["captions"].append("Unrearranged candidates only; actual products may differ if the carbocation rearranges.")
                if sum(p["favored"] for p in products) > 1:
                    products_view["captions"].append("Several candidates tie; no unique major product is assigned.")
                for product in products:
                    products_view["items"].append({
                        "label": "Favored candidate" if product["favored"] else "Alternative candidate",
                        "smiles": product["smiles"],
                        "svg": Markup(smiles_to_svg(product["smiles"])),
                    })
        except (ValueError, RuntimeError) as error:
            products_view["warning"] = f"Unable to draw a product: {error}"
        page["products"] = products_view

    return render_template("reaction_predictor.html", **page)


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
