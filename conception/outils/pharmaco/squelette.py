#!/usr/bin/env python3
"""Squelette de l'espace Pharmacologie de la Pentade (0 token).

Progression demandée par Vial (29.11.2026) : verticale descendante, topographique puis systémique,
centrée sur les pathologies des organes : RÉGION → STRUCTURE TOPOGRAPHIQUE → SYSTÈME → ORGANE → VIT DIT CAFé → PATHOLOGIE
→ classes médicamenteuses (bascule classification fonctionnelle / classification biochimique) → molécules.

Sources : les 631 pathologies déjà rédigées de la Tétrade (prototypes/moteur/tetrade.json), leur traitement existant,
la topographie de Paraclinique (catalogue_paraclinique.TOPO) et la liste des organes (systemes.py).
Sortie : conception/donnees/pharmaco/squelette.json + une file de production par système (pipeline_pharmaco_gemini/FILE.json).
"""
import json, os, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(R, "conception/outils"))
import catalogue_paraclinique as cp  # noqa: E402
import systemes as sy  # noqa: E402

VITDITCAFE = ["Vasculaire", "Infectieux", "Traumatique", "Dégénératif", "Inflammatoire", "Tumoral", "Congénital", "Auto-immun", "Fonctionnel", "Endocrinien"]


def region_de(topos):
    for t in topos or []:
        for reg, structures in cp.TOPO.items():
            if t in structures:
                return reg.split(" (")[0], t
    return "9. Systèmes transversaux", (topos or ["—"])[0]


def main():
    d = json.load(open(os.path.join(R, "conception/prototypes/moteur/tetrade.json")))
    N = d["noeuds"]; B = {n["id"]: n for n in N}
    topo_org = {nom: topo for systeme, orgs in sy.SYSTEMES.items() for (nom, _a, topo) in orgs}
    sq = {}
    for n in N:
        if n.get("nature") != "Pathologie":
            continue
        pal = B.get(n["de"][0]); org = B.get(pal["de"][0]) if pal else None; sy_ = B.get(org["de"][0]) if org else None
        if not org or not sy_:
            continue
        reg, struct = region_de(topo_org.get(org["texte"]))
        o = sq.setdefault(sy_["texte"], {}).setdefault(org["id"], {"organe": org["texte"], "systeme": sy_["texte"], "region": reg,
                                                                    "structure_topographique": struct, "pathologies": []})
        o["pathologies"].append({"id": n["id"], "nom": n["texte"], "palier": pal["texte"],
                                 "traitement_tetrade": [t[0] for t in (n.get("bulle") or {}).get("traitement", [])]})
    out = os.path.join(R, "conception/donnees/pharmaco"); os.makedirs(out, exist_ok=True)
    json.dump({"_meta": {"role": "Squelette de l'espace Pharmacologie (Pentade)", "vitditcafe": VITDITCAFE,
                         "producteur": "conception/outils/pharmaco/squelette.py (0 token)"}, "systemes": sq},
              open(os.path.join(out, "squelette.json"), "w"), ensure_ascii=False, indent=1)
    file = [{"systeme": s, "organe_id": k, **{x: v[x] for x in ("organe", "region", "structure_topographique")},
             "pathologies": [{"id": p["id"], "nom": p["nom"], "palier": p["palier"], "traitement_tetrade": p["traitement_tetrade"]} for p in v["pathologies"]]}
            for s, orgs in sq.items() for k, v in orgs.items()]
    os.makedirs(os.path.join(R, "pipeline_pharmaco_gemini"), exist_ok=True)
    json.dump({"systemes": sorted(sq), "organes": file}, open(os.path.join(R, "pipeline_pharmaco_gemini/FILE.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{len(sq)} systèmes · {len(file)} organes · {sum(len(o['pathologies']) for o in file)} pathologies")


if __name__ == "__main__":
    main()
