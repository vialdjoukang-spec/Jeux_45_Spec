#!/usr/bin/env python3
"""File des clichés manquants de l'Imagerie (0 token).

Lit la sortie du constructeur (conception/prototypes/paraclinique/donnees/reseau_imagerie.json, régénérée
juste avant par construire_jeu_paraclinique.py) et écrit pipeline_imagerie_gemini/FILE_CLICHES.json :
- besoin « patho_et_normal » : pathologie sans aucun cliché (clichesAProduire) ;
- besoin « normal » : pathologie qui a son cliché d'atlas mais pas de cliché normal apparié.
L'identifiant d'un élément est stable : 10 caractères du sha1 de l'identifiant du nœud.
"""
import hashlib, json, os, re

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(R, "conception/prototypes/paraclinique/donnees/reseau_imagerie.json")
OUT = os.path.join(R, "pipeline_imagerie_gemini/FILE_CLICHES.json")


def main():
    N = json.load(open(SRC))["noeuds"]
    par_id = {n["id"]: n for n in N}

    def chaine(n):
        c = {}
        while n.get("de"):
            n = par_id.get(n["de"][0])
            if not n:
                break
            c.setdefault(n["nature"], n.get("texte"))
        return c

    file = []
    for n in N:
        if n.get("nature") != "Pathologie":
            continue
        cl = n.get("cliches")
        if n.get("clichesAProduire"):
            besoin, atlas, cliche_patho = "patho_et_normal", None, None
        elif cl and not cl.get("normal") and "atlas/patho/" in (cl.get("img") or ""):
            besoin = "normal"
            atlas = re.search(r"(IMG-\d+)", cl["img"]).group(1)
            cliche_patho = {"titre": cl.get("titre"), "diagnostic": cl.get("diagnostic"), "source": cl.get("source")}
        else:
            continue
        c = chaine(n)
        file.append({"id": hashlib.sha1(n["id"].encode()).hexdigest()[:10], "noeud": n["id"], "besoin": besoin,
                     "region": c.get("Région"), "organe": c.get("Organe"), "modalite": c.get("Modalité"),
                     "examen": c.get("Examen"), "pathologie": n.get("texte"), "signe": n.get("signe"),
                     "organe_stem": (n.get("exRef") or "").split("__")[0], "atlas": atlas, "cliche_patho": cliche_patho})
    file.sort(key=lambda x: (x["besoin"] != "patho_et_normal", x["region"] or "", x["organe"] or "", x["pathologie"] or ""))
    resume = {"total": len(file), "patho_et_normal": sum(x["besoin"] == "patho_et_normal" for x in file),
              "normal": sum(x["besoin"] == "normal" for x in file)}
    json.dump({"_meta": {"role": "File des clichés manquants de l'Imagerie (0 token)", "source": "reseau_imagerie.json",
                         "producteur": "pipeline_imagerie_gemini/outils/lister_cliches.py"}, "resume": resume, "elements": file},
              open(OUT, "w"), ensure_ascii=False, indent=1)
    print("File des clichés :", resume)


if __name__ == "__main__":
    main()
