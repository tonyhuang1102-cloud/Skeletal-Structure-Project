from rdkit import Chem

def smiles_to_molecule(smiles: str):
    return Chem.MolFromSmiles(smiles)