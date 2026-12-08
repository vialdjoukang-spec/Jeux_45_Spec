#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère tout le dossier conception/prototypes/pharmacologie/donnees/ (squelette).

Usage : python construire_squelette.py [--sans-medicaments]
Entrées : squelette_donnees.py (curation), cache/dx_index.json (titres et CIM-10 des fiches DX,
produit par indexer_dx.py en lecture seule sur le Master), pharmaco-reseau/molecules.json et squelette.json.
"""
import argparse, ast, json, pathlib, re, shutil, sys, unicodedata

sys.stdout.reconfigure(encoding="utf-8")
ICI = pathlib.Path(__file__).resolve().parent
CONC = ICI.parent.parent
sys.path.insert(0, str(ICI))
import squelette_donnees as D  # noqa: E402

SORTIE = CONC / "prototypes" / "pharmacologie" / "donnees"
MOL = CONC / "prototypes" / "pharmaco-reseau" / "molecules.json"
SQ = CONC / "prototypes" / "pharmaco-reseau" / "squelette.json"
RESEAU = CONC / "outils" / "pharmaco" / "reseau_squelette.py"
DXI = ICI / "cache" / "dx_index.json"

LETTRES = [
    ("V", "V", "Vasculaire", "#b03a48"), ("I1", "I", "Infectieux", "#6c3483"),
    ("T1", "T", "Traumatique", "#a04000"), ("D", "D", "Dégénératif", "#5d6d7e"),
    ("I2", "I", "Inflammatoire", "#c0392b"), ("T2", "T", "Tumoral", "#1f4e78"),
    ("C", "C", "Congénital", "#117a65"), ("A", "A", "Auto-immun", "#8e44ad"),
    ("F", "F", "Fonctionnel", "#1f6f8b"), ("E", "É", "Endocrinien et métabolique", "#9a7d0a"),
]
ATTRIB = {
    "auteur-a": {"cardiovasculaire", "respiratoire", "hematologique_oncologique"},
    "auteur-b": {"neurologique", "psyche", "ophtalmologique_orl", "dermatologique"},
    "auteur-c": {"digestif_hepatobiliaire", "renal_uro_genital", "endocrinien_metabolique", "gyneco_obstetrical"},
    "auteur-d": {"infectieux_immunitaire", "locomoteur_rhumatologique", "oncologie"},
}


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD", str(s).lower()) if not unicodedata.combining(c))


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s.replace("œ", "oe").replace("Œ", "Oe").replace("æ", "ae")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:n]


def charger_systemes():
    arbre = ast.parse(RESEAU.read_text(encoding="utf-8"))
    for n in arbre.body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SYSTEMES_14":
            return ast.literal_eval(n.value)
    raise SystemExit("SYSTEMES_14 introuvable")


def ecrire(chemin, obj):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def mots(t):
    return {w for w in re.findall(r"[a-z]{5,}", norm(t))}


def code_cim(c):
    m = re.search(r"[A-Z]\d\d(?:\.\d+)?", c or "")
    return m.group(0) if m else None


class IndexSSP:
    def __init__(self):
        self.par_cat = {}
        for x in json.loads(DXI.read_text(encoding="utf-8")):
            c = code_cim(x.get("cim"))
            if c and x.get("ssp") and x.get("titre"):
                self.par_cat.setdefault(c[:3], []).append((c, x))

    def chercher(self, nom, cim):
        c = code_cim(cim)
        if not c:
            return []
        mn = mots(nom)
        cand = []
        for cx, x in self.par_cat.get(c[:3], []):
            sc = len(mn & mots(x["titre"])) + (2 if cx == c else 0)
            if sc >= 2:
                cand.append((-sc, x["ssp"], x["fiche"]))
        cand.sort()
        vu, res = set(), []
        for _, s, f in cand:
            if s not in vu:
                vu.add(s)
                res.append({"code": s, "fiche": f})
            if len(res) == 3:
                break
        return res


def decouper(spec):
    out = []
    for p in (spec or "").split(" ; "):
        p = p.strip()
        if p:
            nom, _, cim = p.partition("|")
            out.append((nom.strip(), cim.strip()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sans-medicaments", action="store_true")
    a = ap.parse_args()
    if SORTIE.exists():
        for sous in ("organes", "pathologies", "medicaments"):
            shutil.rmtree(SORTIE / sous, ignore_errors=True)
    systemes = charger_systemes()
    ordre_sys = [s["id"] for s in systemes]
    organes = {o[0]: o for o in D.ORGANES}
    assert len(organes) == len(D.ORGANES)
    # carte
    carte_regions = []
    for rid, rnom, coul, phrase, orgs in D.REGIONS:
        par_sys = {}
        for oid in orgs:
            par_sys.setdefault(organes[oid][2], []).append(oid)
        carte_regions.append({
            "id": rid, "nom": rnom, "couleur": coul, "phrase": phrase,
            "systemes": [{"systeme": s, "organes": par_sys[s]} for s in ordre_sys if s in par_sys],
        })
    utilises = {o for r in D.REGIONS for o in r[4]}
    assert utilises == set(organes), set(organes) ^ utilises
    carte = {
        "lettres": [{"code": c, "lettre": l, "nom": n, "couleur": k} for c, l, n, k in LETTRES],
        "lettres_psychisme": [{"code": c, "nom": n, "couleur": k} for c, n, k in D.PSY_CHAPITRES],
        "regions": carte_regions,
        "systemes": {s["id"]: {"nom": s["nom"], "court": s["court"], "couleur": s["couleur"],
                               "phrase": SYS_PHRASE[s["id"]]} for s in systemes},
        "organes": {oid: {"nom": o[1], "systeme": o[2], "phrase": o[3]} for oid, o in organes.items()},
    }
    ecrire(SORTIE / "carte.json", carte)
    # organes et pathologies
    idx = IndexSSP()
    patho_ids = {}      # (organe, nom) -> id
    ids_pris = {}       # id -> organe
    nb_patho = nb_aucune = nb_groupes = 0
    for oid, o in organes.items():
        if oid == "psychisme":
            lots = [(c, D.PSY.get(c, "")) for c, _, _ in D.PSY_CHAPITRES]
        else:
            spec = D.PATHO.get(oid, {})
            inconnu = set(spec) - {c for c, *_ in LETTRES}
            assert not inconnu, (oid, inconnu)
            lots = [(c, spec.get(c, "")) for c, *_ in LETTRES]
        groupes = []
        for code, texte in lots:
            nb_groupes += 1
            if texte.startswith("AUCUNE|"):
                groupes.append({"code": code, "pathologies": [], "aucune": True, "raison": texte.split("|", 1)[1]})
                nb_aucune += 1
                continue
            pats = []
            vus = set()
            for nom, cim in decouper(texte):
                if nom in vus:
                    continue
                vus.add(nom)
                cle = (oid, nom)
                if cle not in patho_ids:
                    pid = slug(nom)
                    if pid in ids_pris and ids_pris[pid] != oid:
                        pid = slug(nom, 40) + "__" + oid
                    ids_pris[pid] = oid
                    patho_ids[cle] = pid
                    ecrire(SORTIE / "pathologies" / f"{pid}.json", {
                        "id": pid, "nom": nom, "organe": oid, "code": cim, "statut": "squelette",
                        "onglets": {"strategie": [], "medicaments": [], "a_savoir": [], "a_eviter": [],
                                    "associations_utiles": [], "terrains": {}, "sources": []},
                    })
                    nb_patho += 1
                pats.append({"id": patho_ids[cle], "nom": nom, "cim": cim,
                             "ssp": idx.chercher(nom, cim), "statut": "squelette"})
            if pats:
                groupes.append({"code": code, "pathologies": pats, "aucune": False, "raison": ""})
            else:
                if oid == "psychisme":
                    raise SystemExit(f"groupe psychisme vide {code}")
                groupes.append({"code": code, "pathologies": [], "aucune": True,
                                "raison": D.RAISONS[code].format(o=o[1])})
                nb_aucune += 1
        ecrire(SORTIE / "organes" / f"{oid}.json", {"organe": oid, "systeme": o[2], "groupes": groupes})
    # médicaments
    nb_med = 0
    if not a.sans_medicaments:
        mols = json.loads(MOL.read_text(encoding="utf-8"))["elements"]
        classes = classes_par_molecule(mols)
        attrib, noms = {}, set()
        for m in mols:
            fid = slug(m.get("id") or m["dci"], 80)
            assert fid not in noms, fid
            noms.add(fid)
            auteur = next(k for k, v in ATTRIB.items() if m["systeme"] in v)
            attrib[fid] = auteur
            ecrire(SORTIE / "medicaments" / f"{fid}.json", {
                "dci": m["dci"], "marque_ch": m.get("marque", ""),
                "classe": classes.get(m["id"], "Classe à préciser lors de la rédaction"),
                "mecanisme": verbaliser_mecanisme(m.get("mecanisme", "")),
                "a_savoir": [], "a_eviter": [], "associations_utiles": [], "terrains": {},
                "posologies": [{"situation": p.get("situation", ""), "dose": verbaliser_dose(p.get("dose", "")),
                                "preuveAIPS": p.get("preuveAIPS", "")} for p in m.get("posologie", [])],
                "sources": [], "statut": "squelette",
            })
            nb_med += 1
        ecrire(SORTIE / "attribution.json", dict(sorted(attrib.items())))
    print(f"regions={len(carte_regions)} systemes={len(carte['systemes'])} organes={len(organes)} "
          f"groupes={nb_groupes} pathologies={nb_patho} aucune={nb_aucune} medicaments={nb_med}")


_NLP = None


def _faute(txt):
    global _NLP
    import verifier_phrases as vp
    if _NLP is None:
        _NLP = vp.charger_nlp()
    return bool(vp.verifier_texte(_NLP, txt))


def _minuscule(t):
    return t if t[:2].isupper() or not t[0].isalpha() else t[0].lower() + t[1:]


def verbaliser_dose(d):
    """Rend la dose verbale sans changer ses chiffres, grâce à une phrase d'introduction."""
    d = (d or "").strip()
    if not d or not _faute(d):
        return d
    d = d.rstrip(".!? ")
    d = re.sub(r"(?<=[.!?…])\s+(?=[«\"A-ZÀ-ÖØ-Ý0-9(])", " ; ", d)
    return "La posologie retenue est la suivante : " + _minuscule(d) + "."


def verbaliser_mecanisme(t):
    t = (t or "").strip()
    if not t or not _faute(t):
        return t
    t = t if t.endswith((".", "!", "?")) else t + "."
    return "Ce médicament agit ainsi : " + _minuscule(t)


def classes_par_molecule(mols):
    d = json.loads(SQ.read_text(encoding="utf-8"))
    par_id = {x["id"]: x for x in d["nodes"]}
    cle = {}
    for m in mols:
        for k in {norm(m["dci"]), norm(m["id"]), norm(m["id"]).replace("_", " ")}:
            cle[k] = m["id"]
    res = {}
    for n in d["nodes"]:
        if n.get("niveau") != "molecule":
            continue
        t = norm(n.get("text", ""))
        mid = cle.get(t)
        if not mid or mid in res:
            continue
        p = par_id.get(n.get("parent"))
        if p and p.get("niveau") == "classe":
            res[mid] = p["text"]
    return res


SYS_PHRASE = {
    "cardiovasculaire": "Le système cardiovasculaire regroupe le cœur, les artères et les veines, et il concentre antihypertenseurs, antiagrégants, anticoagulants et hypolipémiants.",
    "respiratoire": "Le système respiratoire assure les échanges gazeux, et il se traite par bronchodilatateurs, corticoïdes inhalés et anti-infectieux.",
    "neurologique": "Le système neurologique réunit le cerveau, la moelle, les nerfs, la douleur et les intoxications, et il appelle antiépileptiques, antalgiques et antidotes.",
    "psyche": "Le système psychique regroupe les troubles mentaux de la CIM-10, et il se traite par psychothérapie associée aux psychotropes.",
    "digestif_hepatobiliaire": "Le système digestif et hépatobiliaire assure la digestion et le métabolisme des médicaments, et il se traite par antiacides, laxatifs et antiémétiques.",
    "renal_uro_genital": "Le système rénal et urogénital filtre le sang et élimine l'urine, et il règle l'élimination de nombreux médicaments.",
    "endocrinien_metabolique": "Le système endocrinien et métabolique règle la glycémie, les hormones et les lipides, et il se traite par substitution ou par inhibition hormonale.",
    "hematologique_oncologique": "Le système hématologique règle la production des cellules sanguines et l'hémostase, et il se traite par anticoagulants, fer et facteurs de croissance.",
    "infectieux_immunitaire": "Le système infectieux et immunitaire défend l'organisme contre les agents pathogènes, et il se traite par anti-infectieux et immunomodulateurs.",
    "locomoteur_rhumatologique": "Le système locomoteur et rhumatologique soutient et mobilise le corps, et il se traite par antalgiques, anti-inflammatoires et traitements de fond.",
    "oncologie": "Le système oncologique regroupe les cancers solides, et il se traite par chimiothérapies, thérapies ciblées et immunothérapies.",
    "dermatologique": "Le système dermatologique protège le corps par la peau et ses annexes, et il se traite par topiques et traitements systémiques.",
    "gyneco_obstetrical": "Le système gynéco-obstétrical regroupe l'appareil génital féminin, la grossesse et le sein, et il se traite par hormones et tocolytiques.",
    "ophtalmologique_orl": "Le système ORL et ophtalmologique regroupe l'œil, l'oreille, le nez et la gorge, et il se traite par collyres, gouttes et antibiotiques.",
}

if __name__ == "__main__":
    main()
