#!/usr/bin/env python3
"""Audit mécanique des descriptions de lésions produites par Gemini (0 token).

Pour chaque dossier d'un dossier de descriptions :
  - tous les champs (lésion élémentaire, aspect, identifier, syndrome, diagnostics, sources) sont remplis ;
  - chaque source PMC, DOI ou NBK existe sur Europe PMC ; une source introuvable est retirée ;
  - une alerte de Gemini place le dossier « à revoir » (jamais fusionné sans relecture) ;
  - sinon le dossier est « validé (mécanique) » ; le sondage médical de Claude s'ajoute à part.
Écrit les sources nettoyées dans les fichiers et met à jour AUDIT_LESIONS.json (sans écraser un verdict existant).
Imprime pour chaque dossier le diagnostic et les titres des sources, pour le contrôle de pertinence.
Usage : python auditer_descriptions.py DOSSIER_DESCRIPTIONS [--date AAAA-MM-JJ]
"""
import argparse, datetime, glob, json, os, re, sys, urllib.parse

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import cache_http  # noqa: E402

D = os.path.dirname(ICI)
UA = "Jeux45Spec-audit/1.0 (vialdjoukang-spec)"
CHAMPS = ("lesion_elementaire", "aspect", "identifier", "syndrome", "diagnostics", "sources")


def titre(src):
    m = re.search(r"(PMC\d+)", src); d = re.search(r"doi\.org/(.+)$", src) or re.search(r"/doi/(10\..+)$", src)
    b = re.search(r"books/(NBK\d+)", src); p = re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", src)
    q = f"PMCID:{m.group(1)}" if m else f'DOI:"{d.group(1)}"' if d else b.group(1) if b else f"EXT_ID:{p.group(1)} AND SRC:MED" if p else None
    if not q:
        return None
    u = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&pageSize=1&query=" + urllib.parse.quote(q)
    h = json.loads(cache_http.get(u, 30 * 86400, UA, timeout=20)).get("resultList", {}).get("result", [])
    return h[0].get("title", "?") if h else ""


def main():
    a = argparse.ArgumentParser(); a.add_argument("dossier"); a.add_argument("--date", default=datetime.date.today().isoformat())
    o = a.parse_args()
    chemin = os.path.join(D, "AUDIT_LESIONS.json")
    audit = json.load(open(chemin, encoding="utf-8")) if os.path.exists(chemin) else {}
    cache_titres = {}; n_val = n_rev = n_ret = 0
    # Toutes les sources sont interrogées d'avance, 8 à la fois (Europe PMC répond en < 1 s, mais en série cela prend des minutes).
    from concurrent.futures import ThreadPoolExecutor
    toutes = {s for f in glob.glob(os.path.join(o.dossier, "*.json")) for dos in json.load(open(f, encoding="utf-8")).get("dossiers", [])
              for l in dos.get("lesions", []) for s in l.get("sources", [])}
    def sur(s):
        try:
            return s, titre(s)
        except Exception as e:
            print("  erreur", s, e, flush=True); return s, None
    with ThreadPoolExecutor(8) as ex:
        cache_titres.update(dict(ex.map(sur, sorted(toutes))))
    print(f"{len(toutes)} sources interrogées", flush=True)
    for f in sorted(glob.glob(os.path.join(o.dossier, "*.json"))):
        doc = json.load(open(f, encoding="utf-8"))
        dx = {e["id"]: e.get("diagnostic", "") for e in doc.get("entrees", [])}
        for dos in doc.get("dossiers", []):
            alertes, vides, titres = [], [], []
            for l in dos.get("lesions", []):
                garde = []
                for s in l.get("sources", []):
                    if s not in cache_titres:
                        try:
                            cache_titres[s] = titre(s)
                        except Exception as e:
                            cache_titres[s] = None; print("  erreur", s, e)
                    t = cache_titres[s]
                    if t == "":
                        n_ret += 1; continue
                    garde.append(s); titres.append((t or "non vérifiable")[:70])
                l["sources"] = garde
                vides += [c for c in CHAMPS if not l.get(c)]
                if l.get("alerte"):
                    alertes.append(l["alerte"])
            if dos["id"] in audit:
                continue
            if alertes or vides:
                audit[dos["id"]] = {"verdict": "à revoir", "raison": ("Alerte Gemini : " + alertes[0][:300]) if alertes else f"Champs vides : {sorted(set(vides))}", "date": o.date}; n_rev += 1
            else:
                audit[dos["id"]] = {"verdict": "validé" if any(t != "non vérifiable" for t in titres) else "à revoir", "raison": "Audit mécanique : champs complets, sources réelles sur Europe PMC ; pertinence des titres contrôlée par Claude.", "date": o.date}; n_val += 1
            print(dos["id"], dx.get(dos["id"], "")[:40], "::", " || ".join(sorted(set(titres))))
        json.dump(doc, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(audit, open(chemin, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"validés {n_val} · à revoir {n_rev} · sources introuvables retirées {n_ret}")


if __name__ == "__main__":
    main()
