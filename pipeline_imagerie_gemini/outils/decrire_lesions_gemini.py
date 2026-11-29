#!/usr/bin/env python3
"""Pipeline Imagerie, volet « description des lésions » : Gemini rédige, Claude audite (0 token hors Gemini).

Pour chaque dossier d'atlas dont les flèches n'ont pas encore de description structurée (lésion élémentaire,
aspect sur l'examen, comment l'identifier, syndrome, diagnostics afférents, sources), Gemini reçoit le dossier
(diagnostic, cliché, légende de l'auteur, flèches) et rédige les champs selon PROMPT_LESIONS.md. Le résultat va
dans descriptions/<lot>.json ; rien n'entre dans l'atlas avant l'audit de Claude (fusion par outils/fusionner_descriptions.py).
Même cache que les clichés : un prompt déjà envoyé n'est jamais repayé.
"""
import argparse, datetime, glob, hashlib, json, os, sys, time

ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from proposer_gemini import appeler, extraire, PRIX_ENTREE, PRIX_SORTIE  # noqa: E402

D = os.path.dirname(ICI); R = os.path.dirname(D)
MAN = os.path.join(R, "conception/donnees/paraclinique/atlas/manifest")


def a_decrire():
    deja = set()
    for f in glob.glob(os.path.join(D, "descriptions", "*.json")):
        deja |= {x["id"] for x in json.load(open(f)).get("dossiers", [])}
    out = []
    for f in sorted(glob.glob(os.path.join(MAN, "IMG-*.json"))):
        m = json.load(open(f)); fl = (m.get("patho") or {}).get("arrows") or []
        if m["id"] in deja or not fl or all(a.get("lesion_elementaire") for a in fl):
            continue
        out.append({"id": m["id"], "diagnostic": m.get("dx"), "cliche": m.get("cliche"),
                    "legende_auteur": ((m.get("patho") or {}).get("caption_source") or "")[:500],
                    "lesions": [{"n": j, "nom": a.get("label"), "role": a.get("role"), "definition": a.get("definition"),
                                 "indice": a.get("evidence")} for j, a in enumerate(fl)]})
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--max-dossiers", type=int, default=40); a.add_argument("--taille-lot", type=int, default=8)
    a.add_argument("--max-usd", type=float, default=3.0); a.add_argument("--modele", default="gemini-4-neon")
    a.add_argument("--effort", default="medium")
    o = a.parse_args()
    cle = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY absente : ajoute-la dans les secrets du dépôt.")
    file = a_decrire()[:o.max_dossiers]
    print(f"{len(file)} dossier(s) à décrire ; lots de {o.taille_lot} ; plafond {o.max_usd} $", flush=True)
    systeme = open(os.path.join(D, "PROMPT_LESIONS.md")).read(); total = 0.0
    os.makedirs(os.path.join(D, "descriptions"), exist_ok=True)
    for i in range(0, len(file), o.taille_lot):
        if total >= o.max_usd:
            print("Plafond de dépense atteint : arrêt."); break
        lot = file[i:i + o.taille_lot]; nom = datetime.datetime.now().strftime("%Y%m%d-%H%M%S"); t0 = time.time()
        texte = "Dossiers à décrire :\n" + json.dumps(lot, ensure_ascii=False, indent=1)
        emp = hashlib.sha256("\x00".join([o.modele, o.effort, systeme, texte]).encode()).hexdigest()
        cg = os.path.join(D, ".cache_gemini", emp + ".json")
        if os.path.exists(cg):
            rep = json.load(open(cg)); rep["usageMetadata"] = {}
        else:
            rep = appeler(o.modele, cle, systeme, texte, o.effort)
            if (rep.get("candidates") or [{}])[0].get("content"):
                os.makedirs(os.path.dirname(cg), exist_ok=True); json.dump(rep, open(cg, "w"))
        u = rep.get("usageMetadata", {})
        tin = u.get("promptTokenCount", 0); tout = u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
        cout = tin / 1e6 * PRIX_ENTREE + tout / 1e6 * PRIX_SORTIE; total += cout
        try:
            r, nrech, web = extraire(rep); statut = "ok"
        except Exception as ex:
            r, nrech, web, statut = {"dossiers": []}, 0, [], f"réponse rejetée : {ex}"
        json.dump({"lot": nom, "modele": f"{o.modele} ({o.effort})", "recherches_web": nrech, "sources_web": web, "statut": statut,
                   "entrees": lot, "dossiers": r.get("dossiers", [])}, open(os.path.join(D, "descriptions", nom + ".json"), "w"), ensure_ascii=False, indent=1)
        ligne = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "volet": "lesions", "lot": nom, "dossiers": len(lot),
                 "decrits": len(r.get("dossiers", [])), "recherches_web": nrech, "cout_usd": round(cout, 4), "duree_s": round(time.time() - t0), "statut": statut}
        open(os.path.join(D, "couts.jsonl"), "a").write(json.dumps(ligne, ensure_ascii=False) + "\n"); print(json.dumps(ligne, ensure_ascii=False), flush=True)
    print(f"Total de la passe : {round(total, 3)} $")


if __name__ == "__main__":
    main()
