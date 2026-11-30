"""Confronte les molécules des sorties pharmaco à l'index AIPS (0 token, déterministe).

Pour chaque molécule : fiches AIPS trouvées (par DCI, puis par marque), autorisation en Suisse,
et contrôle mécanique des doses : chaque valeur « N mg » de notre posologie est-elle présente
dans la posologie AIPS d'au moins une fiche ? Sinon -> « écart à relire » (jugement médical ensuite).
Usage : confronter_aips.py <dossier sorties> <index_aips.jsonl[.gz]> <sortie.json>
"""
import glob, gzip, json, os, re, sys, unicodedata, collections

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]+", " ", s)

def racine(dci):
    mots = [m for m in norm(dci).split() if len(m) > 3 and m not in ("acide", "sodique", "potassique", "chlorhydrate", "sulfate", "phosphate", "acetate")]
    return mots[0][:7] if mots else ""

DOSE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(mg|µg|mcg|g|ui|ug)\b", re.I)
def doses(t):
    return {(m.group(1).replace(",", "."), m.group(2).lower().replace("mcg", "µg").replace("ug", "µg")) for m in DOSE.finditer(t or "")}

S, IDX, OUT = sys.argv[1:4]
op = gzip.open if IDX.endswith(".gz") else open
fiches = [json.loads(l) for l in op(IDX, "rt", encoding="utf-8")]
for f in fiches:
    f["_pa"] = norm(f.get("principes_actifs", "")); f["_prod"] = norm(f.get("produit", "")); f["_dos"] = doses(f.get("posologie", ""))
res, stats = [], collections.Counter()
for fn in sorted(glob.glob(os.path.join(S, "*", "*.json"))):
    d = json.load(open(fn, encoding="utf-8")); org = d.get("_meta", {}).get("organe", os.path.basename(fn))
    for p in d.get("pathologies", []):
        for c in p.get("classes", []):
            for m in c.get("molecules", []):
                dci = m.get("dci", ""); r = racine(dci); txt = json.dumps(m, ensure_ascii=False)
                hits = [f for f in fiches if r and r in f["_pa"]]
                if not hits and m.get("marque_ch"):
                    mq = norm(m["marque_ch"]).split()[:1]
                    hits = [f for f in fiches if mq and mq[0] in f["_prod"].split()]
                nos = doses(m.get("posologie_adulte", ""))
                aips = set().union(*[f["_dos"] for f in hits]) if hits else set()
                manquantes = sorted(f"{a} {u}" for a, u in nos if (a, u) not in aips)
                verdict = ("introuvable dans l'index AIPS (à confirmer)" if not hits else "doses à relire" if manquantes else "doses retrouvées" if nos else "sans dose chiffrée")
                stats[verdict] += 1
                res.append({"organe": org, "pathologie": p.get("nom"), "dci": dci, "marque_ch": m.get("marque_ch"),
                            "a_verifier": "vérifier" in txt.lower(), "alerte_pathologie": bool(p.get("alerte")),
                            "verdict": verdict, "doses_absentes_aips": manquantes[:6],
                            "fiches_aips": [{"produit": f["produit"], "url": f["url"], "date": f["date"]} for f in hits[:3]]})
json.dump({"date_index": "AIPS export Refdata 2026-11-30 (index 08.10 + delta)", "stats": stats, "molecules": res}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(res), dict(stats))
p = [x for x in res if x["a_verifier"] or x["alerte_pathologie"]]
print("prioritaires", len(p), dict(collections.Counter(x["verdict"] for x in p)))
