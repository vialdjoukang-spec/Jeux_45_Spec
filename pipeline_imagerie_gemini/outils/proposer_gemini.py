#!/usr/bin/env python3
"""Pipeline Imagerie : Gemini (recherche Google) propose des clichés libres, Commons les vérifie (0 token).

Pour chaque lot de la file (FILE_CLICHES.json) non encore traité :
1. Gemini reçoit le lot et PROMPT_CLICHES.md, cherche sur le web et propose des titres Commons ;
2. verifier_commons.py confirme l'existence, la licence et l'auteur ; si aucun titre ne passe, une recherche
   Commons de repli utilise les requêtes anglaises de Gemini (marquée « repli, non jugé par Gemini ») ;
3. la vignette 1024 px du meilleur candidat patho et du meilleur candidat normal est téléchargée dans candidats/ ;
4. tout est écrit dans propositions/<lot>.json et le coût dans couts.jsonl.
Rien ne touche au jeu : Claude ouvre chaque image, valide ou rejette dans AUDIT_CLAUDE.json, puis seulement
il écrit l'atlas (manifest IMG-xxx) et atlas_liens sur main.
La clé vient UNIQUEMENT de la variable d'environnement GEMINI_API_KEY (secret GitHub).
"""
import argparse, datetime, http.client, hashlib, json, os, re, sys, time, urllib.error, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import verifier_commons as vc  # noqa: E402
import verifier_pmc as vp  # noqa: E402

D = os.path.dirname(ICI)
PRIX_ENTREE, PRIX_SORTIE = 3.00, 15.00  # $ par million de tokens (Gemini 4 Neon)


def appeler(modele, cle, systeme, texte, effort):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent"
    corps = {"systemInstruction": {"parts": [{"text": systeme}]},
             "contents": [{"role": "user", "parts": [{"text": texte}]}],
             "tools": [{"google_search": {}}],
             "generationConfig": {"temperature": 0.2, "thinkingConfig": {"thinkingLevel": effort}}}
    req = urllib.request.Request(url, data=json.dumps(corps).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": cle})
    # 429 « spend-based rate limit » : on attend de plus en plus longtemps (1, 2, 4, 8, 8 min) au lieu d'abandonner.
    attentes = [60, 120, 240, 480, 480]
    for essai in range(len(attentes) + 1):
        try:
            with urllib.request.urlopen(req, timeout=1800) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode()[:600]
            print(f"HTTP {e.code} : {detail[:200]}", flush=True)
            if e.code in (429, 500, 503, 504) and essai < len(attentes):
                time.sleep(attentes[essai]); continue
            raise SystemExit(f"API Gemini : HTTP {e.code} — {detail}")
        except (TimeoutError, urllib.error.URLError, ConnectionError, http.client.IncompleteRead, json.JSONDecodeError) as e:
            print(f"Réponse interrompue ({type(e).__name__}) ; essai {essai + 1}", flush=True)
            if essai < len(attentes):
                time.sleep(30); continue
    raise SystemExit("API Gemini : aucune réponse complète après plusieurs essais")


def extraire(rep):
    cand = (rep.get("candidates") or [{}])[0]
    txt = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []) if not p.get("thought"))
    m = re.search(r"```json\s*(\{.*\})\s*```", txt, re.S) or re.search(r"(\{.*\})", txt, re.S)
    if not m:
        raise ValueError("pas de JSON dans la réponse")
    g = cand.get("groundingMetadata", {})
    return json.loads(m.group(1)), len(g.get("webSearchQueries") or []), [c.get("web", {}).get("uri") for c in g.get("groundingChunks", []) if c.get("web")]


def message(lot, exclus):
    lignes = []
    for e in lot:
        x = {k: e[k] for k in ("id", "besoin", "region", "organe", "modalite", "examen", "pathologie", "signe") if e.get(k)}
        if e.get("cliche_patho"):
            x["cliche_pathologique_existant"] = e["cliche_patho"]
        if exclus.get(e["id"]):
            x["titres_deja_rejetes_par_claude"] = exclus[e["id"]]
        lignes.append(x)
    return "Lot à traiter (un objet par élément) :\n" + json.dumps(lignes, ensure_ascii=False, indent=1)


def verifier(e, prop, dossier_img):
    """Vérifie les candidats Commons d'un élément, avec repli par recherche ; télécharge le meilleur de chaque rôle."""
    res = {"id": e["id"], "besoin": e["besoin"], "pathologie": e["pathologie"], "modalite": e["modalite"],
           "examen": e["examen"], "organe_stem": e["organe_stem"], "atlas": e.get("atlas"),
           "gemini": prop, "retenus": {}, "statut": "aucun candidat"}
    roles = ["normal"] if e["besoin"] == "normal" else ["patho", "normal"]
    for role in roles:
        titres = [vc.normaliser_titre(c.get("titre")) for c in (prop.get(role) or []) if c.get("source", "commons") == "commons" and c.get("titre")]
        origine = "gemini"
        fiches = vc.infos(titres) if titres else {}
        bons = [t for t in titres if fiches.get(t, {}).get("licence_ok")]
        if not bons and role == "normal":  # repli seulement pour le normal : en passe 4, 0 repli « patho » sur 9 n'était exploitable
            for q in (prop.get("requetes_commons") or [])[:2]:
                q2 = q + (" normal" if role == "normal" and "normal" not in q.lower() else "")
                tr = vc.chercher(q2)
                f2 = vc.infos(tr) if tr else {}
                fiches.update(f2)
                bons = [t for t in tr if f2.get(t, {}).get("licence_ok")]
                if bons:
                    origine = "repli_recherche_commons (non jugé par Gemini)"
                    break
        res.setdefault("verification", {})[role] = {t: fiches.get(t) for t in set(titres) | set(bons)}
        if not bons:  # figures d'articles PMC en libre accès (CC BY, CC BY-SA, CC0), vérifiées par Europe PMC
            for c in [c for c in (prop.get("pmc") or []) if (c.get("role") or "patho") == role][:3]:
                chemin = os.path.join(dossier_img, f"{e['id']}_{role}.jpg")
                try:
                    v = vp.verifier(c.get("pmcid"), c.get("figure") or "", chemin)
                except Exception as ex:
                    v = {"statut": f"erreur : {ex}", "pmcid": c.get("pmcid")}
                res["verification"].setdefault(role + "_pmc", []).append(v)
                if v.get("statut") == "ok":
                    res["retenus"][role] = {"titre": f"{v['pmcid']} {v['figure']}", "origine": "pmc (Europe PMC)", "licence": v["licence"],
                                            "auteur": v["auteur"], "description": v["legende"], "page": v["page"], "vignette": v["image"],
                                            "article": f"{v['titre_article']} — {v['journal']} {v['annee']}", "fichier": os.path.relpath(chemin, D)}
                    break
        if bons:
            t = bons[0]; f = fiches[t]
            chemin = os.path.join(dossier_img, f"{e['id']}_{role}.jpg")
            try:
                f["octets"] = vc.telecharger(f["vignette"], chemin)
                res["retenus"][role] = dict(f, titre=t, origine=origine, fichier=os.path.relpath(chemin, D),
                                            alternatives=bons[1:3])
            except Exception as ex:
                res["retenus"][role] = dict(f, titre=t, origine=origine, erreur_telechargement=str(ex))
    if res["retenus"]:
        res["statut"] = "à auditer par Claude" if all(r in res["retenus"] for r in roles) else "partiel : à auditer par Claude"
    return res


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--max-elements", type=int, default=20); a.add_argument("--taille-lot", type=int, default=10)
    a.add_argument("--max-usd", type=float, default=3.0); a.add_argument("--modele", default="gemini-4-neon")
    a.add_argument("--effort", default="medium"); a.add_argument("--besoin", default="", help="patho_et_normal | normal | vide = tous")
    a.add_argument("--relancer-vides", action="store_true", help="reprendre aussi les éléments restés sans candidat")
    o = a.parse_args()
    cle = os.environ.get("GEMINI_API_KEY")
    if not cle:
        sys.exit("GEMINI_API_KEY absente : ajoute-la dans les secrets du dépôt (jamais dans un fichier).")
    file = json.load(open(os.path.join(D, "FILE_CLICHES.json")))["elements"]
    audit = json.load(open(os.path.join(D, "AUDIT_CLAUDE.json"))) if os.path.exists(os.path.join(D, "AUDIT_CLAUDE.json")) else {"elements": {}}
    os.makedirs(os.path.join(D, "propositions"), exist_ok=True)
    deja = {}
    for f in os.listdir(os.path.join(D, "propositions")):
        if f.endswith(".json"):
            for r in json.load(open(os.path.join(D, "propositions", f)))["resultats"]:
                deja[r["id"]] = r["statut"]
    # à faire : jamais proposé, ou rejeté par Claude (avec ses titres exclus), ou sans candidat la dernière fois
    exclus = {i: v.get("titres_rejetes", []) for i, v in audit["elements"].items() if v.get("verdict") == "rejeté"}
    a_faire = [e for e in file if (not o.besoin or e["besoin"] == o.besoin)
               and audit["elements"].get(e["id"], {}).get("verdict") != "validé"
               and (e["id"] not in deja or e["id"] in exclus or (o.relancer_vides and deja[e["id"]] == "aucun candidat"))]
    a_faire = a_faire[:o.max_elements]
    print(f"{len(a_faire)} élément(s) dans cette passe ; lots de {o.taille_lot} ; plafond {o.max_usd} $", flush=True)
    systeme = open(os.path.join(D, "PROMPT_CLICHES.md")).read()
    total = 0.0
    for i in range(0, len(a_faire), o.taille_lot):
        if total >= o.max_usd:
            print("Plafond de dépense atteint : arrêt."); break
        lot = a_faire[i:i + o.taille_lot]
        nom = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        t0 = time.time()
        texte = message(lot, exclus)
        emp = hashlib.sha256("\x00".join([o.modele, o.effort, systeme, texte]).encode()).hexdigest()
        cg = os.path.join(D, ".cache_gemini", emp + ".json")
        if os.path.exists(cg):  # même prompt, même modèle, même gabarit : on ne repaie pas
            rep = json.load(open(cg)); rep["usageMetadata"] = {}; print(f"lot {nom} : réponse Gemini reprise du cache ({emp[:10]})", flush=True)
        else:
            rep = appeler(o.modele, cle, systeme, texte, o.effort)
            if (rep.get("candidates") or [{}])[0].get("content"):  # jamais une réponse vide en cache
                os.makedirs(os.path.dirname(cg), exist_ok=True); json.dump(rep, open(cg, "w"))
        u = rep.get("usageMetadata", {})
        tin = u.get("promptTokenCount", 0); tout = u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
        cout = tin / 1e6 * PRIX_ENTREE + tout / 1e6 * PRIX_SORTIE; total += cout
        try:
            r, nrech, web = extraire(rep)
            props = {x.get("id"): x for x in r.get("elements", [])}
            statut = "ok"
        except Exception as ex:
            props, nrech, web, statut = {}, 0, [], f"réponse rejetée : {ex}"
            os.makedirs(os.path.join(D, "propositions", "_rejets"), exist_ok=True)
            json.dump(rep, open(os.path.join(D, "propositions", "_rejets", nom + ".json"), "w"), ensure_ascii=False, indent=1)
        resultats = [verifier(e, props.get(e["id"], {}), os.path.join(D, "candidats")) for e in lot]
        json.dump({"lot": nom, "modele": f"{o.modele} ({o.effort})", "recherches_web": nrech, "sources_web": web,
                   "statut_reponse": statut, "resultats": resultats},
                  open(os.path.join(D, "propositions", nom + ".json"), "w"), ensure_ascii=False, indent=1)
        ligne = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "lot": nom, "elements": len(lot),
                 "avec_candidat": sum(bool(x["retenus"]) for x in resultats), "recherches_web": nrech,
                 "tokens_entree": tin, "tokens_sortie_et_reflexion": tout, "cout_usd": round(cout, 4),
                 "duree_s": round(time.time() - t0), "statut": statut}
        open(os.path.join(D, "couts.jsonl"), "a").write(json.dumps(ligne, ensure_ascii=False) + "\n")
        print(json.dumps(ligne, ensure_ascii=False), flush=True)
    print(f"Total de la passe : {round(total, 3)} $ ; cache HTTP : {vc.ch.STATS['hits']} réutilisées, {vc.ch.STATS['miss']} téléchargées")


if __name__ == "__main__":
    main()
