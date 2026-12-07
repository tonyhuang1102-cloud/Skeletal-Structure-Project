"""Constitutional product candidates for simple, acyclic, saturated monohaloalkanes."""
from rdkit import Chem
from rdkit.Chem import Draw


def analyze_substrate(smiles):
    if len(smiles) > 300:
        raise ValueError("Please use a shorter SMILES for a simple haloalkane.")
    mol = Chem.MolFromSmiles(smiles)
    if mol is None or not mol.GetNumAtoms():
        raise ValueError("Invalid SMILES.")
    if len(Chem.GetMolFrags(mol)) != 1 or mol.GetRingInfo().NumRings():
        raise ValueError("Product generation supports one acyclic molecule, not rings or mixtures.")
    if any(a.GetAtomicNum() not in (6, 9, 17, 35, 53) or a.GetFormalCharge() or a.GetNumRadicalElectrons() or a.GetIsotope() or a.GetAtomMapNum() for a in mol.GetAtoms()):
        raise ValueError("Use a neutral, unlabeled hydrocarbon with one halogen.")
    if any(b.GetBondType() != Chem.BondType.SINGLE for b in mol.GetBonds()):
        raise ValueError("Unsaturated or aromatic substrates are outside this model.")
    halogens = [a for a in mol.GetAtoms() if a.GetAtomicNum() in (9, 17, 35, 53)]
    if len(halogens) != 1 or halogens[0].GetDegree() != 1:
        raise ValueError("Enter a molecule with exactly one halogen attached to carbon.")
    leaving = halogens[0]
    alpha = leaving.GetNeighbors()[0]
    if alpha.GetAtomicNum() != 6:
        raise ValueError("The halogen must be attached to carbon.")
    neighbors = [a for a in alpha.GetNeighbors() if a.GetAtomicNum() == 6]
    n = len(neighbors)
    if n == 0:
        category = "Methyl"
    elif n == 1:
        # Beta branching: the adjacent carbon has at least two other carbon neighbors.
        branched = sum(a.GetAtomicNum() == 6 for a in neighbors[0].GetNeighbors()) >= 3
        category = "Primary — branched" if branched else "Primary — unhindered"
    else:
        category = {2: "Secondary", 3: "Tertiary"}[n]
    beta = [a.GetIdx() for a in neighbors if a.GetTotalNumHs() > 0]
    return {"mol": mol, "alpha": alpha.GetIdx(), "leaving": leaving.GetIdx(),
            "beta": beta, "category": category,
            "leaving_group": "Poor" if leaving.GetAtomicNum() == 9 else "Good"}


def _finish(mol):
    Chem.SanitizeMol(mol)
    Chem.AssignStereochemistry(mol, cleanIt=True, force=True)
    return Chem.MolToSmiles(mol, isomericSmiles=True)


def substitution(info, fragment, mechanism):
    """Replace halogen in place to retain the alpha atom's neighbor order."""
    mol = Chem.RWMol(info["mol"])
    frag = Chem.MolFromSmiles(fragment)
    dummy = next(a for a in frag.GetAtoms() if a.GetAtomicNum() == 0)
    root = dummy.GetNeighbors()[0].GetIdx()
    mapping = {root: info["leaving"]}
    mol.ReplaceAtom(info["leaving"], Chem.Atom(frag.GetAtomWithIdx(root)))
    for atom in frag.GetAtoms():
        i = atom.GetIdx()
        if i not in (root, dummy.GetIdx()):
            mapping[i] = mol.AddAtom(Chem.Atom(atom))
    for bond in frag.GetBonds():
        i, j = bond.GetBeginAtomIdx(), bond.GetEndAtomIdx()
        if dummy.GetIdx() not in (i, j):
            mol.AddBond(mapping[i], mapping[j], bond.GetBondType())
    center = mol.GetAtomWithIdx(info["alpha"])
    if mechanism == "SN2":
        center.InvertChirality()
    else:
        center.SetChiralTag(Chem.ChiralType.CHI_UNSPECIFIED)
    return _finish(mol)


def elimination(info):
    candidates = {}
    alpha, leaving = info["alpha"], info["leaving"]
    for beta in info["beta"]:
        mol = Chem.RWMol(info["mol"])
        bond = mol.GetBondBetweenAtoms(alpha, beta)
        bond.SetBondType(Chem.BondType.DOUBLE)
        bond.SetStereo(Chem.BondStereo.STEREONONE)
        # Remove one H from beta if it was encoded explicitly in bracket SMILES.
        atom = mol.GetAtomWithIdx(beta)
        if atom.GetNumExplicitHs():
            atom.SetNumExplicitHs(atom.GetNumExplicitHs() - 1)
        for i in (alpha, beta):
            atom = mol.GetAtomWithIdx(i)
            atom.SetChiralTag(Chem.ChiralType.CHI_UNSPECIFIED)
            for b in atom.GetBonds():
                b.SetBondDir(Chem.BondDir.NONE)
        mol.RemoveAtom(leaving)
        # Alkene substitution count: carbon substituents excluding each other.
        orig = info["mol"]
        score = sum(a.GetAtomicNum() == 6 and a.GetIdx() != other
                    for i, other in ((alpha, beta), (beta, alpha))
                    for a in orig.GetAtomWithIdx(i).GetNeighbors())
        smiles = _finish(mol)
        candidates[smiles] = score
    return [{"smiles": s, "substitution": n} for s, n in candidates.items()]


def generate_products(info, prediction, fragment=None, no_rearrangement=False, anti=None):
    mech = prediction["mechanism"]
    if mech in ("SN1", "E1") and not no_rearrangement:
        return [], "Carbocation rearrangements are not implemented. Enable the no-rearrangement assumption only when justified."
    if mech in ("SN1", "SN2"):
        if fragment is None:
            return [], "Choose a specific nucleophile to generate a substitution structure."
        product = substitution(info, fragment, mech)
        original = Chem.MolToSmiles(info["mol"], isomericSmiles=True)
        if Chem.MolToSmiles(Chem.MolFromSmiles(product), isomericSmiles=False) == Chem.MolToSmiles(Chem.MolFromSmiles(original), isomericSmiles=False):
            return [], "The selected nucleophile gives no net constitutional change; exchange or stereochemical change may still occur."
        return [{"smiles": product, "favored": True}], "Substitution candidate; SN1 stereochemical mixtures are not enumerated. Unspecified input stereochemistry stays unspecified."
    if mech in ("E1", "E2"):
        if mech == "E2" and anti is False:
            return [], "No suitable E2 geometry was indicated."
        products = elimination(info)
        if not products:
            return [], "No directly eliminable beta hydrogen."
        scores = [p["substitution"] for p in products]
        target = min(scores) if prediction["rank"] == "Hofmann" else max(scores)
        for p in products:
            p["favored"] = p["substitution"] == target
        products.sort(key=lambda p: (not p["favored"], p["smiles"]))
        return products, "Constitutional alkene candidates only. E/Z, conformational preferences and exact product ratios are not computed. Ties are left unresolved."
    return [], "No unique mechanism is assigned, so no major structure is selected."


def molecule_image(smiles):
    return Draw.MolToImage(Chem.MolFromSmiles(smiles), size=(520, 280))
