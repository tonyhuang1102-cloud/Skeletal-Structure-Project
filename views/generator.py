import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D
from src.functional_groups import find_functional_groups
from src.molecule_info import add_hybridization_labels

FONT_PATH = Path(__file__).parent.parent / "assets" / "CARBOCAT.ttf"

GROUP_COLORS = [
    (1.0,0.5,0.5),
    (0.5,0.8,1.0),
    (0.6,1.0,0.6),
    (1.0,0.8,0.4),
    (0.8,0.6,1.0),
    (1.0,0.6,0.8)
]

def show():
    st.header("Skeletal Structure Generator")
    smiles = st.text_input(
        "Enter a SMILES string",
        "CCO"
    )
    show_hybridization = st.toggle(
        "Show hybridization",
        value=False
    )

    if smiles:
        molecule = Chem.MolFromSmiles(smiles)

        if molecule is None:
            st.error("Invalid SMILES string")

        else:
            functional_groups = find_functional_groups(molecule)

            st.subheader("Functional Groups")

            selected_groups = []

            if functional_groups:
                for i, group in enumerate(functional_groups):
                    selected = st.toggle(group["name"],key=f"group_{group['name']}")
                    if selected:
                        selected_groups.append({"group": group,"color": GROUP_COLORS[i % len(GROUP_COLORS)]})
            else:
                st.write("No recognized functional groups.")

            molecule_to_draw = Chem.Mol(molecule)

            if show_hybridization:
                add_hybridization_labels(molecule_to_draw)

            highlight_atoms = []
            highlight_bonds = []
            atom_colors = {}
            bond_colors = {}

            for selected in selected_groups:
                group = selected["group"]
                color = selected["color"]

                for match in group["matches"]:

                    group_atoms = set(match)

                    for atom_index in group_atoms:

                        if atom_index not in highlight_atoms:
                            highlight_atoms.append(atom_index)

                        atom_colors[atom_index] = color

                    for bond in molecule.GetBonds():
                        begin = bond.GetBeginAtomIdx()
                        end = bond.GetEndAtomIdx()

                        if begin in group_atoms and end in group_atoms:
                            bond_index = bond.GetIdx()
                            if bond_index not in highlight_bonds:
                                highlight_bonds.append(bond_index)
                            bond_colors[bond_index] = color

            drawer = rdMolDraw2D.MolDraw2DSVG(600, 300)
            options = drawer.drawOptions()
            options.fontFile = str(FONT_PATH)

            drawer.DrawMolecule(
                molecule_to_draw,
                highlightAtoms=highlight_atoms,
                highlightBonds=highlight_bonds,
                highlightAtomColors=atom_colors,
                highlightBondColors=bond_colors
            )

            drawer.FinishDrawing()
            svg = drawer.GetDrawingText()
            components.html(svg,height=320)
