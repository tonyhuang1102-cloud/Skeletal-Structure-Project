"""Turn RDKit molecules into SVG drawings that can be placed straight into a web page."""
from pathlib import Path

from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D

FONT_PATH = Path(__file__).resolve().parent.parent / "static" / "fonts" / "CARBOCAT.ttf"

# Highlight colours for functional groups (RGB, 0 to 1).
GROUP_COLORS = [
    (1.0, 0.5, 0.5),
    (0.5, 0.8, 1.0),
    (0.6, 1.0, 0.6),
    (1.0, 0.8, 0.4),
    (0.8, 0.6, 1.0),
    (1.0, 0.6, 0.8),
]


def css_color(rgb):
    """(1.0, 0.5, 0.5) -> 'rgb(255, 128, 128)' so the page can show the same colour."""
    return "rgb({}, {}, {})".format(*(round(c * 255) for c in rgb))


def mol_to_svg(molecule, width=600, height=300, highlight_atoms=None, highlight_bonds=None,
               atom_colors=None, bond_colors=None):
    drawer = rdMolDraw2D.MolDraw2DSVG(width, height)
    options = drawer.drawOptions()
    options.fontFile = str(FONT_PATH)
    options.clearBackground = False
    drawer.DrawMolecule(
        molecule,
        highlightAtoms=highlight_atoms or [],
        highlightBonds=highlight_bonds or [],
        highlightAtomColors=atom_colors or {},
        highlightBondColors=bond_colors or {},
    )
    drawer.FinishDrawing()
    svg = drawer.GetDrawingText()
    # Drop the "<?xml ...?>" line so the SVG can sit inside HTML.
    return svg[svg.find("<svg"):]


def smiles_to_svg(smiles, width=520, height=280):
    return mol_to_svg(Chem.MolFromSmiles(smiles), width, height)


def highlighted_structure(molecule, selected_groups, show_hybridization=False):
    """Draw a molecule with the chosen functional groups coloured in.

    selected_groups is a list of {"group": {...from find_functional_groups...}, "color": (r, g, b)}.
    """
    from src.molecule_info import add_hybridization_labels

    molecule_to_draw = Chem.Mol(molecule)
    if show_hybridization:
        add_hybridization_labels(molecule_to_draw)

    highlight_atoms, highlight_bonds = [], []
    atom_colors, bond_colors = {}, {}
    for selected in selected_groups:
        color = selected["color"]
        for match in selected["group"]["matches"]:
            group_atoms = set(match)
            for atom_index in group_atoms:
                if atom_index not in highlight_atoms:
                    highlight_atoms.append(atom_index)
                atom_colors[atom_index] = color
            for bond in molecule.GetBonds():
                if bond.GetBeginAtomIdx() in group_atoms and bond.GetEndAtomIdx() in group_atoms:
                    bond_index = bond.GetIdx()
                    if bond_index not in highlight_bonds:
                        highlight_bonds.append(bond_index)
                    bond_colors[bond_index] = color

    return mol_to_svg(molecule_to_draw, 600, 300, highlight_atoms, highlight_bonds,
                      atom_colors, bond_colors)
