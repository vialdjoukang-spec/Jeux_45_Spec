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


def modalites_du_constructeur():
    """Reprend la table MODALITES du constructeur, pour classer un examen exactement comme le jeu le fait."""
    src = open(os.path.join(R, "conception/outils/paraclinique/construire_jeu_paraclinique.py"), encoding="utf-8").read()
    debut = src.index("MODALITES = ["); fin = src.index("]\n", debut) + 1
    ns = {}; exec(src[debut:fin], ns)
    return ns["MODALITES"]


def main():
    mods = modalites_du_constructeur()

    def modalite_de(nom):
        for m, rx in mods:
            if re.search(rx, nom or "", flags=re.I):
                return m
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
                     "region": c.get("Région"), "organe": c.get("Organe"), "modalite": modalite_de(c.get("Examen")) or c.get("Modalité"),
                     "examen": c.get("Examen"), "pathologie": n.get("texte"), "signe": n.get("signe"),
                     "organe_stem": (n.get("exRef") or "").split("__")[0], "atlas": atlas, "cliche_patho": cliche_patho})
    file.sort(key=lambda x: (x["besoin"] != "patho_et_normal", x["region"] or "", x["organe"] or "", x["pathologie"] or ""))
    resume = {"total": len(file), "patho_et_normal": sum(x["besoin"] == "patho_et_normal" for x in file),
              "normal": sum(x["besoin"] == "normal" for x in file)}
    json.dump({"_meta": {"role": "File des clichés manquants de l'Imagerie (0 token)", "source": "reseau_imagerie.json",
                         "producteur": "pipeline_imagerie_gemini/outils/lister_cliches.py"}, "resume": resume, "elements": file},
              open(OUT, "w"), ensure_ascii=False, indent=1)
    print("File des clichés :", resume)
    ecrire_md(file, resume)


def ecrire_md(file, resume):
    """Écrit LISTE_CLICHES_MANQUANTS.md (région → organe → modalité → examen → pathologie)."""
    import collections, datetime
    g = collections.OrderedDict()
    for e in sorted(file, key=lambda x: (x["region"] or "", x["organe"] or "", x["modalite"] or "", x["examen"] or "", x["pathologie"] or "")):
        g.setdefault(e["region"], collections.OrderedDict()).setdefault(e["organe"], []).append(e)
    c = lambda t: (t or "").replace("|", "/")
    L = ["# Clichés manquants — Imagerie (Paraclinique)", "",
         f"Liste régénérée le {datetime.date.today().strftime('%d.%m.%Y')} par `pipeline_imagerie_gemini/outils/lister_cliches.py` (0 token). "
         f"Elle compte **{resume['total']}** clichés à trouver : **{resume['patho_et_normal']}** pathologies n'ont aucun cliché, et **{resume['normal']}** n'ont pas de cliché normal apparié.", "",
         "Légende : 🟥 il manque le cliché pathologique et le normal · 🟧 il manque seulement le normal apparié (le dossier d'atlas est indiqué).", "",
         "## Sommaire", "", "| # | Région | 🟥 | 🟧 | Total |", "|---|---|---|---|---|"]
    for i, (reg, orgs) in enumerate(g.items(), 1):
        a = sum(e["besoin"] == "patho_et_normal" for o in orgs.values() for e in o); b = sum(e["besoin"] == "normal" for o in orgs.values() for e in o)
        L.append(f"| {i} | [{reg}](#{i}) | {a} | {b} | {a + b} |")
    for i, (reg, orgs) in enumerate(g.items(), 1):
        L += ["", f'<a id="{i}"></a>', f"## {i}. {reg}"]
        for j, (org, el) in enumerate(orgs.items(), 1):
            L += ["", f"### {i}.{j} {org} ({len(el)})", "", "| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |", "|---|---|---|---|---|---|---|"]
            L += [f"| {'🟥' if e['besoin'] == 'patho_et_normal' else '🟧'} | {c(e['modalite'])} | {c(e['examen'])} | {c(e['pathologie'])} | {c(e['signe'])} | {e['atlas'] or ''} | `{e['id']}` |" for e in el]
    open(os.path.join(R, "pipeline_imagerie_gemini/LISTE_CLICHES_MANQUANTS.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
