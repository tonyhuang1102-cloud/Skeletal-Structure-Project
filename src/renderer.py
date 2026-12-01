from rdkit.Chem.Draw import rdMolDraw2D

def molecule_to_svg(molecule, width=500, height=300):
    drawer = rdMolDraw2D.MolDraw2DSVG(width, height)
    drawer.DrawMolecule(molecule)
    drawer.FinishDrawing()
    return drawer.GetDrawingText()