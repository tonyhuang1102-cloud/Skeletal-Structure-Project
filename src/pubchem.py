import requests

def lookup(name):
    url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{name}/property/MolecularFormula,MolecularWeight,SMILES/JSON"
    response = requests.get(url, timeout=15)
    if response.status_code != 200:
        return None
    data = response.json()
    return data["PropertyTable"]["Properties"][0]["SMILES"]