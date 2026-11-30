#!/usr/bin/env python3
"""Fusionne dans les manifestes de l'atlas les descriptions de lésions validées par l'audit de Claude (0 token).

Entrées :
  - descriptions/*.json (sorties Gemini, champ « dossiers ») ;
  - AUDIT_LESIONS.json : {"IMG-xxx": {"verdict": "validé"|"à revoir"|"rejeté", "raison": "...", "date": "..."}}.
Règles :
  - seul un dossier « validé » est fusionné ;
  - une flèche déjà décrite n'est jamais écrasée (non-perte) ;
  - chaque champ fusionné garde ses sources, et la flèche reçoit « fiche_audit ».
Usage : python fusionner_descriptions.py [--descriptions DIR] [--essai]
"""
import argparse, glob, json, os

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
D = os.path.join(R, "pipeline_imagerie_gemini")
MAN = os.path.join(R, "conception/donnees/paraclinique/atlas/manifest")
CHAMPS = ("lesion_elementaire", "aspect", "identifier", "syndrome", "diagnostics", "sources")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--descriptions", default=os.path.join(D, "descriptions"))
    a.add_argument("--essai", action="store_true", help="compte sans écrire")
    o = a.parse_args()
    audit = json.load(open(os.path.join(D, "AUDIT_LESIONS.json"), encoding="utf-8"))
    fusion = deja = ignores = 0
    for f in sorted(glob.glob(os.path.join(o.descriptions, "*.json"))):
        for dos in json.load(open(f, encoding="utf-8")).get("dossiers", []):
            v = audit.get(dos["id"], {})
            if v.get("verdict") != "validé":
                ignores += 1
                continue
            chemin = os.path.join(MAN, dos["id"] + ".json")
            m = json.load(open(chemin, encoding="utf-8"))
            fl = (m.get("patho") or {}).get("arrows") or []
            change = False
            for l in dos.get("lesions", []):
                n = l.get("n")
                if not isinstance(n, int) or n >= len(fl):
                    raise SystemExit(f"{dos['id']} : flèche {n} absente du manifeste")
                if fl[n].get("lesion_elementaire"):
                    deja += 1
                    continue
                manque = [c for c in CHAMPS if not l.get(c)]
                if manque:
                    raise SystemExit(f"{dos['id']}/{n} : champs vides {manque}")
                for c in CHAMPS:
                    fl[n][c] = l[c]
                fl[n]["fiche_audit"] = f"Gemini 4 Neon, audit Claude {v.get('date', '')}".strip()
                fusion += 1
                change = True
            if change and not o.essai:
                json.dump(m, open(chemin, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"fusionnées {fusion} · déjà décrites {deja} · dossiers non validés {ignores}")


if __name__ == "__main__":
    main()
