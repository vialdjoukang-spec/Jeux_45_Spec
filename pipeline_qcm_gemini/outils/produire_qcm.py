#!/usr/bin/env python3
"""Ouvrier Gemini : rédige les QCM d'une vague, lot par lot, puis vérifie les médias Commons (licence libre).

- Reprise : un lot dont la sortie existe déjà n'est jamais rappelé.
- Cache : empreinte sha256 (modèle, effort, consignes, lot) → réponse ; une relance après panne ne repaie rien.
- Médias : seuls les fichiers Commons existants, sous licence CC0, PD, CC BY ou CC BY-SA, sont gardés. Un item image,
  courbe ou vidéo sans média valide passe en statut « média manquant » : il n'est jamais publié sans son média.
- Coût : journal _couts.jsonl ; arrêt au plafond.
Usage : python produire_qcm.py --vague G_v01 [--max-usd 3] [--effort medium]
"""
import argparse, datetime, glob, hashlib, json, os, sys, time

ICI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(ICI); R = os.path.dirname(D)
sys.path.insert(0, os.path.join(R, "pipeline_imagerie_gemini", "outils"))
from proposer_gemini import appeler, extraire, PRIX_ENTREE, PRIX_SORTIE  # noqa: E402
import verifier_commons as vc  # noqa: E402


def main():
    a = argparse.ArgumentParser(); a.add_argument("--vague", required=True); a.add_argument("--max-usd", type=float, default=3.0)
    a.add_argument("--effort", default="medium"); a.add_argument("--modele", default="gemini-4-neon"); a.add_argument("--max-lots", type=int, default=999)
    o = a.parse_args()
    cle = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY absente.")
    systeme = open(os.path.join(D, "PROMPT_QCM.md"), encoding="utf-8").read() + "\n\n# Document joint : les 75 caractéristiques\n\n" + open(os.path.join(D, "CARACTERISTIQUES_75.md"), encoding="utf-8").read()
    sortie = os.path.join(D, "sorties", o.vague); os.makedirs(sortie, exist_ok=True)
    lots = sorted(glob.glob(os.path.join(D, "lots", o.vague, "lot_*.json")))
    a_faire = [f for f in lots if not os.path.exists(os.path.join(sortie, os.path.basename(f)))][:o.max_lots]
    print(f"Vague {o.vague} : {len(a_faire)} lot(s) à rédiger sur {len(lots)} ; plafond {o.max_usd} $", flush=True)
    total = 0.0
    for f in a_faire:
        if total >= o.max_usd:
            print("Plafond atteint : arrêt."); break
        lot = json.load(open(f, encoding="utf-8")); t0 = time.time()
        texte = "Lot à rédiger :\n" + json.dumps(lot["items"], ensure_ascii=False, indent=1)
        emp = hashlib.sha256("\x00".join([o.modele, o.effort, systeme, texte]).encode()).hexdigest()
        cg = os.path.join(D, ".cache_gemini", emp + ".json")
        if os.path.exists(cg):
            rep = json.load(open(cg)); rep["usageMetadata"] = {}
        else:
            try:
                rep = appeler(o.modele, cle, systeme, texte, o.effort)
            except SystemExit as ex:
                print(f"{os.path.basename(f)} sauté : {ex}", flush=True); continue
            if (rep.get("candidates") or [{}])[0].get("content"):
                os.makedirs(os.path.dirname(cg), exist_ok=True); json.dump(rep, open(cg, "w"))
        u = rep.get("usageMetadata", {}); tin = u.get("promptTokenCount", 0); tout = u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
        cout = tin / 1e6 * PRIX_ENTREE + tout / 1e6 * PRIX_SORTIE; total += cout
        try:
            r, nrech, web = extraire(rep); statut = "ok"
        except Exception as ex:
            r, nrech, web, statut = None, 0, [], f"réponse rejetée : {ex}"
        if r:
            plan = {it["id"]: it for it in lot["items"]}
            for it in r.get("items", []):
                p = plan.get(it.get("id"), {})
                it["_plan"] = {k: p.get(k) for k in ("ssp", "cible", "format", "support", "caracteristiques_focus", "sequence") if p.get(k) is not None}
                it["_audit"] = "à auditer par Claude"
                if p.get("support") in ("image", "courbe", "video"):
                    titres = [t if t.startswith("File:") else "File:" + t for t in (it.get("media_commons") or [])][:3]
                    fiches = vc.infos(titres) if titres else {}
                    bons = [{"titre": t, **{k: v for k, v in x.items() if k in ("licence", "licence_url", "auteur", "page", "vignette", "mime", "description")}}
                            for t, x in fiches.items() if x.get("existe") and x.get("licence_ok")]
                    it["media"] = bons[:1]
                    if not bons:
                        it["_audit"] = "média manquant : item non publiable tant qu'un média libre réel n'est pas trouvé"
            json.dump({"vague": o.vague, "lot": os.path.basename(f), "modele": f"{o.modele} ({o.effort})", "date": datetime.date.today().isoformat(),
                       "recherches_web": nrech, "sources_web": web[:30], "items": r.get("items", [])},
                      open(os.path.join(sortie, os.path.basename(f)), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        ligne = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "vague": o.vague, "lot": os.path.basename(f), "items": len(lot["items"]),
                 "recherches_web": nrech, "cout_usd": round(cout, 4), "duree_s": round(time.time() - t0), "statut": statut}
        open(os.path.join(sortie, "_couts.jsonl"), "a").write(json.dumps(ligne, ensure_ascii=False) + "\n"); print(json.dumps(ligne, ensure_ascii=False), flush=True)
    # Copie locale de chaque média retenu (la page doit marcher hors ligne) : sorties/<vague>/medias/<id>.<ext>
    for f in sorted(glob.glob(os.path.join(sortie, "lot_*.json"))):
        doc = json.load(open(f, encoding="utf-8")); change = False
        for it in doc.get("items", []):
            for m in it.get("media") or []:
                if m.get("fichier") or not m.get("vignette"): continue
                ext = ".webm" if "video" in (m.get("mime") or "") else ".jpg" if "jpeg" in (m.get("mime") or "") else ".png"
                rel = os.path.join("medias", it["id"] + ext)
                try:
                    vc.telecharger(m["vignette"], os.path.join(sortie, rel)); m["fichier"] = rel; change = True
                except Exception as ex:
                    print("média non téléchargé", it["id"], ex, flush=True)
        if change: json.dump(doc, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Total {o.vague} : {round(total, 3)} $")


if __name__ == "__main__":
    main()
