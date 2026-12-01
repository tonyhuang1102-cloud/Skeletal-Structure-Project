from rdkit import Chem

def add_hybridization_labels(molecule):
    for atom in molecule.GetAtoms():
        atom.SetProp(
            "atomNote",
            str(atom.GetHybridization())
        )
    
