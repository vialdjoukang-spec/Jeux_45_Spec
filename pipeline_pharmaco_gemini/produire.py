#!/usr/bin/env python3
"""Ouvrier Gemini de la pharmacologie (un ouvrier par système, lancés en parallèle par le workflow).

Pour chaque organe du système (FILE.json, produit à 0 token par conception/outils/pharmaco/squelette.py) qui n'a pas
encore de sortie, l'ouvrier envoie l'organe et ses pathologies à Gemini avec PROMPT_PHARMACO.md, puis écrit
sorties/<système>/<organe_id>.json. Rien n'entre dans le jeu avant l'audit de Claude.
Cache par empreinte : un même prompt n'est jamais repayé. Plafond de dépense par ouvrier.
"""
import argparse, datetime, hashlib, json, os, re, sys, time

D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
sys.path.insert(0, os.path.join(R, "pipeline_imagerie_gemini/outils"))
from proposer_gemini import appeler, extraire, PRIX_ENTREE, PRIX_SORTIE  # noqa: E402


def slug(t):
    return re.sub(r"[^a-z0-9]+", "_", t.lower().encode("ascii", "ignore").decode()).strip("_")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--systeme", required=True); a.add_argument("--max-organes", type=int, default=99)
    a.add_argument("--max-usd", type=float, default=3.0); a.add_argument("--modele", default="gemini-4-neon"); a.add_argument("--effort", default="medium")
    o = a.parse_args()
    cle = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY absente.")
    file = [x for x in json.load(open(os.path.join(D, "FILE.json")))["organes"] if x["systeme"] == o.systeme]
    dos = os.path.join(D, "sorties", slug(o.systeme)); os.makedirs(dos, exist_ok=True)
    a_faire = [x for x in file if not os.path.exists(os.path.join(dos, x["organe_id"] + ".json"))][:o.max_organes]
    print(f"Ouvrier {o.systeme} : {len(a_faire)} organe(s) sur {len(file)} ; plafond {o.max_usd} $", flush=True)
    systeme = open(os.path.join(D, "PROMPT_PHARMACO.md")).read(); total = 0.0
    for org in a_faire:
        if total >= o.max_usd:
            print("Plafond atteint : arrêt de l'ouvrier."); break
        t0 = time.time(); texte = "Organe à traiter :\n" + json.dumps(org, ensure_ascii=False, indent=1)
        emp = hashlib.sha256("\x00".join([o.modele, o.effort, systeme, texte]).encode()).hexdigest()
        cg = os.path.join(D, ".cache_gemini", emp + ".json")
        if os.path.exists(cg):
            rep = json.load(open(cg)); rep["usageMetadata"] = {}
        else:
            try:
                rep = appeler(o.modele, cle, systeme, texte, o.effort)
            except SystemExit as ex:
                print(f"Organe {org['organe_id']} sauté : {ex}", flush=True); continue
            if (rep.get("candidates") or [{}])[0].get("content"):
                os.makedirs(os.path.dirname(cg), exist_ok=True); json.dump(rep, open(cg, "w"))
        u = rep.get("usageMetadata", {}); tin = u.get("promptTokenCount", 0); tout = u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
        cout = tin / 1e6 * PRIX_ENTREE + tout / 1e6 * PRIX_SORTIE; total += cout
        try:
            r, nrech, web = extraire(rep); statut = "ok"
        except Exception as ex:
            r, nrech, web, statut = None, 0, [], f"réponse rejetée : {ex}"
        if r:
            json.dump({"_meta": {"organe": org["organe"], "systeme": o.systeme, "region": org["region"], "structure_topographique": org["structure_topographique"],
                                 "modele": f"{o.modele} ({o.effort})", "date": datetime.date.today().isoformat(), "recherches_web": nrech, "sources_web": web,
                                 "statut_audit": "à auditer par Claude"}, **r},
                      open(os.path.join(dos, org["organe_id"] + ".json"), "w"), ensure_ascii=False, indent=1)
        ligne = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "systeme": o.systeme, "organe": org["organe_id"], "pathologies": len(org["pathologies"]),
                 "recherches_web": nrech, "cout_usd": round(cout, 4), "duree_s": round(time.time() - t0), "statut": statut}
        open(os.path.join(dos, "_couts.jsonl"), "a").write(json.dumps(ligne, ensure_ascii=False) + "\n"); print(json.dumps(ligne, ensure_ascii=False), flush=True)
    print(f"Total de l'ouvrier {o.systeme} : {round(total, 3)} $")


if __name__ == "__main__":
    main()
