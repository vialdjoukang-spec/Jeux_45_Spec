#!/usr/bin/env python3
"""Construit l'application HTML des QCM à partir des seuls items validés par l'audit de Claude (0 token).

Entrées : dossiers de sorties (lot_*.json), AUDIT_QCM.json ({id: {"verdict": "validé"|…}}), CARACTERISTIQUES_75.md,
pool_diagnostics.json (liste longue du menu long, pour qu'il n'y ait aucun effet d'indice).
Sortie : DOSSIER/QCM_EFMH.html + DOSSIER/donnees/qcm.js
Usage : python construire_qcm_html.py SORTIES_DIR [SORTIES_DIR…] --out DOSSIER
"""
import argparse, glob, json, os, re, shutil

ICI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(ICI)
AXES = {"presumptionRedFlags": "présomption et drapeaux rouges", "anamnesis": "anamnèse", "clinicalExam": "examen clinique",
        "workupGoldStandard": "examens de 1re intention et gold standard", "workupAlternatives": "examens alternatifs", "positiveDiagnosis": "diagnostic positif",
        "acuteManagement": "prise en charge aiguë", "chronicManagement": "prise en charge chronique", "hospitalizationComplications": "complications",
        "basicSciences": "sciences fondamentales", "epidemiology": "épidémiologie", "surveillance": "surveillance", "prognosisDischarge": "pronostic et sortie",
        "followUpNetwork": "suivi et réseau", "definition": "définition"}


def sans_ssp(x):
    """Le produit final ne nomme jamais la nomenclature SSP (consigne de Vial)."""
    x = re.sub(r"\s*\((?:SSP|SSPs)\)", "", x)
    return re.sub(r"\bSSPs?\b", "situation de départ", x)


def caracteristiques():
    out = {}
    for l in open(os.path.join(D, "CARACTERISTIQUES_75.md"), encoding="utf-8"):
        m = re.match(r"^(\d+)\.\s+\*\*(.+?)\*\*\s*:?\s*(.*)$", l.strip())
        if m: out[int(m.group(1))] = {"t": sans_ssp(m.group(2).rstrip(" :").replace("*", "")), "d": sans_ssp(m.group(3).replace("*", ""))}
    assert len(out) == 75
    return out


def main():
    a = argparse.ArgumentParser(); a.add_argument("sorties", nargs="+"); a.add_argument("--out", required=True)
    a.add_argument("--lien-catalogue", default="../01_Cours_SSP_Raisonnement/SSPs_001_à_248/Catalogue_didactique_SSPs_v2.html")
    o = a.parse_args()
    audit = json.load(open(os.path.join(D, "AUDIT_QCM.json"), encoding="utf-8"))
    items, pool = [], set(json.load(open(os.path.join(D, "pool_diagnostics.json"), encoding="utf-8")))
    for s in o.sorties:
        for f in sorted(glob.glob(os.path.join(s, "lot_*.json"))):
            for it in json.load(open(f, encoding="utf-8")).get("items", []):
                if audit.get(it.get("id"), {}).get("verdict") != "validé": continue
                p = it.get("_plan", {}); c = p.get("cible", {}); m = (it.get("media") or [None])[0]
                if p.get("support") in ("image", "courbe", "video") and not m: continue
                R = os.path.dirname(D)
                if m and m.get("fichier_atlas") and os.path.exists(os.path.join(R, m["fichier_atlas"])):
                    os.makedirs(os.path.join(o.out, "medias"), exist_ok=True); ext = os.path.splitext(m["fichier_atlas"])[1]
                    shutil.copy(os.path.join(R, m["fichier_atlas"]), os.path.join(o.out, "medias", it["id"] + ext)); m = dict(m, fichier="medias/" + it["id"] + ext)
                elif m and m.get("fichier") and os.path.exists(os.path.join(s, m["fichier"])):
                    os.makedirs(os.path.join(o.out, "medias"), exist_ok=True); shutil.copy(os.path.join(s, m["fichier"]), os.path.join(o.out, "medias"))
                lm = it.get("longmenu") or {}
                pool |= {x for x in [lm.get("reponse")] + (lm.get("synonymes") or []) + (lm.get("pieges") or []) if x}
                items.append({"id": it["id"], "branche": it["id"][0], "format": it.get("format"), "axe": c.get("axe", ""),
                              "sequence": p.get("sequence"), "vignette": it.get("vignette", ""), "question": it.get("question", ""),
                              "options": it.get("options") or [], "reponse": it.get("reponse", ""), "kprime": it.get("kprime") or [],
                              "longmenu": lm, "media": ({"titre": m["titre"], "url": ("medias/" + os.path.basename(m["fichier"])) if m.get("fichier") else m.get("vignette"), "page": m.get("page"), "licence": m.get("licence"),
                                                         "auteur": re.sub(r"<[^>]+>", "", m.get("auteur") or "")[:80], "mime": m.get("mime")} if m else None),
                              "caracteristiques": sorted(set(it.get("caracteristiques_mobilisees") or []) | set(p.get("caracteristiques_focus") or [])),
                              "explication": it.get("explication", ""), "distracteurs": it.get("distracteurs") or {}, "piege": it.get("piege", ""),
                              "a_retenir": it.get("a_retenir", ""), "sources": it.get("sources") or []})
    ordre = {"G": 0, "S": 1, "F": 2, "O": 3}
    items.sort(key=lambda q: (ordre.get(q["branche"], 9), q["id"]))
    os.makedirs(os.path.join(o.out, "donnees"), exist_ok=True)
    data = {"items": items, "caracteristiques": caracteristiques(), "pool_longmenu": sorted(pool, key=str.lower), "axes": AXES}
    # dédoublonnage : un id présent dans un dossier plus tardif remplace la version antérieure
    vus = {}
    for x in items: vus[x["id"]] = x
    items[:] = list(vus.values())
    js = "window.QCM=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
    assert not re.search(r"\bSSPs?\b", js), "fuite de la nomenclature SSP dans qcm.js"
    open(os.path.join(o.out, "donnees", "qcm.js"), "w", encoding="utf-8").write(js)
    shutil.copy(os.path.join(D, "app", "QCM_EFMH.html"), o.out)
    from collections import Counter
    print(f"{len(items)} QCM publiés · {Counter(q['branche'] for q in items)} · {Counter(q['format'] for q in items)} · menu long : {len(pool)} termes → {o.out}")


if __name__ == "__main__":
    main()
