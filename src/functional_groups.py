from rdkit import Chem

FUNCTIONAL_GROUPS = {
    "Arene (benzene ring)": "c1ccccc1",
    "Alkene": "[CX3;!$(C=O)]=[CX3;!$(C=O)]",
    "Alkyne": "[CX2]#[CX2]",
    "Alcohol": "[OX2H][CX4]",
    "Phenol": "[OX2H][c]",
    "Ketone": "[#6][CX3](=O)[#6]",
    "Carboxylic acid": "[CX3](=O)[OX2H1]",
    "Ester": "[CX3](=O)[OX2][#6]",
    "Amide": "[CX3](=O)[NX3]",
    "Nitrile": "[CX2]#[NX1]",
    "Amine": "[NX3+0;!$(NC=O)][#6]",
    "Aldehyde": "[CX3H1](=O)[#6]",
    "Alkyl halide": "[CX4][F,Cl,Br,I]",
    "Thiol": "[CX4]1[OX2][CX4]1",
    "Ether": "[CX4,c][OX2][CX4,c]"
}

def find_functional_groups(molecule):
    groups = []

    for name, smarts in FUNCTIONAL_GROUPS.items():
        pattern = Chem.MolFromSmarts(smarts)

        if pattern is None:
            continue

        matches = molecule.GetSubstructMatches(pattern)

        if matches:
            groups.append({
                "name": name,
                "matches": matches
            })

    return groups