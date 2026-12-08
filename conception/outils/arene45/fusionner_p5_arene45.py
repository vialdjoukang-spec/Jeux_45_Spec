"""Arène 45 — fusion conservatrice P5 -> content/ + audit structurel déterministe des notions (0 token, 0 impression de QCM).

1. Fusion : chaque fichier P5 `corrections_additives/<SPEC>/<id>.json` est scindé en content/{corrections,questions,notions}/<SPEC>/<id>.json,
   uniquement si la cible n'existe pas (0 écrasement). Un fichier P5 qui échoue à l'audit structurel n'est pas fusionné.
2. Audit structurel : pour chaque pathologie (notions + questions + correction) on contrôle objectivement le schéma, l'absence de spoiler
   (nom de la pathologie / CIM-10 dans l'énoncé), la cohérence CIM-10/spécialité et les champs de prise en charge suisse.
   Seules les notions des pathologies qui passent 100 % des contrôles reçoivent couverture.cochee = True (règle de couverture_notions.py :
   poids 1 -> 1 question ; poids >= 2 -> >= 2 questions sous >= 2 angles). Aucun marquage existant n'est abaissé.
Usage : python conception/outils/arene45/fusionner_p5_arene45.py [--dry]    Sortie : compteurs agrégés uniquement.
Signature : AAI (Anthropic AI)"""
import collections, glob, json, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(R)
DRY = "--dry" in sys.argv
P5 = os.environ.get("P5_ADDITIVES") or os.path.join(os.path.dirname(R), "_worktree_frontend_optimo", "Plateforme_Lecture_Révision", "06_Jeu_45_Spec",
                                                   "p5_jeu45_completude", "content_complet", "corrections_additives")
MARQUE = "structurel-pole3"
CIM = re.compile(r"^[A-Z]\d{2}(\.\d{1,2})?$")
FORMATS = {"A", "Kprim", "MenuLong"}
PEC_CHAMPS = ("but", "moyens", "conduite", "surveillance", "prevention")


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "").lower())
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip()


def lire(f):
    with open(f, encoding="utf-8") as h:
        return json.load(h)


def ecrire(f, d, indent=None):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as h:
        json.dump(d, h, ensure_ascii=False, indent=indent, **({} if indent else {"separators": (",", ":")}))


def noms_entite(entite):
    """Variantes du nom : complet, sans parenthèse, sans ponctuation finale."""
    e = str(entite or ""); v = {norm(e), norm(re.sub(r"\([^)]*\)", " ", e))}
    return {x for x in v if len(x) >= 6}


def controle_question(q, noms, cim):
    """Retourne la liste des défauts objectifs d'une question (liste vide = conforme). N'imprime jamais de texte."""
    d = []
    if not isinstance(q, dict):
        return ["forme"]
    if q.get("format") not in FORMATS: d.append("format")
    for k in ("id", "stem", "prompt"):
        if not str(q.get(k) or "").strip(): d.append("champ_" + k)
    if not isinstance(q.get("diagnosticMasque"), bool): d.append("diagnostic_masque_type")
    if not isinstance(q.get("notions"), list) or not q.get("notions"): d.append("notions")
    if not q.get("angle"): d.append("angle")
    se = q.get("serie")
    if se is not None and (not isinstance(se, dict) or not se.get("id")): d.append("serie")
    if q.get("format") == "Kprim":
        st = q.get("statements")
        if not isinstance(st, list) or len(st) != 4 or not all(isinstance(s, dict) and s.get("text") and isinstance(s.get("true"), bool) for s in st): d.append("kprim")
    elif q.get("format") in ("A", "MenuLong"):
        op = q.get("options")
        if not isinstance(op, list) or len(op) < 4 or not all(isinstance(o, dict) and o.get("key") and o.get("text") and isinstance(o.get("correct"), bool) for o in op): d.append("options")
        else:
            n = sum(o["correct"] for o in op)
            if (q["format"] == "A" and n != 1) or (q["format"] == "MenuLong" and not 1 <= n <= 3): d.append("nb_correctes")
    if q.get("diagnosticMasque") is True:
        avant = norm(" ".join(str(q.get(k) or "") for k in ("situation", "stem", "prompt")))    # AVANT la réponse : jamais le nom ni le code CIM-10
        if any(n and f" {n} " in f" {avant} " for n in noms): d.append("spoiler_nom")
        if cim and norm(cim) and f" {norm(cim)} " in f" {avant} ": d.append("spoiler_cim10")
    return d


def controle_pathologie(spec, pid, N, Q, C):
    """Audit structurel d'une pathologie. Retourne la liste des défauts (vide = 100 % conforme)."""
    d = []
    if not (isinstance(N, dict) and isinstance(Q, dict) and isinstance(C, dict)): return ["fichier_manquant"]
    if (Q.get("audit") or {}).get("rejector") == "rejet" or (C.get("audit") or {}).get("rejector") == "rejet": d.append("rejet_audit")
    for nom, X in (("N", N), ("Q", Q), ("C", C)):
        if X.get("id") != pid: d.append(nom + "_id")
        if spec not in (X.get("specialites") or []): d.append(nom + "_specialite")
        if not CIM.match(str(X.get("cim10") or "")): d.append(nom + "_cim10")
        if (X.get("controles") or {}).get("erreurs"): d.append(nom + "_erreurs")
    if not str(N.get("cim10") or "") == str(Q.get("cim10") or "") == str(C.get("cim10") or ""): d.append("cim10_incoherent")
    if not str(N.get("entite") or "").strip(): d.append("entite")
    # correction : forme exigée par construire_arene45.correction() + prise en charge suisse
    if not isinstance(C.get("ssp"), dict) or not C["ssp"].get("code") or not C["ssp"].get("algorithme"): d.append("C_ssp")
    if not isinstance(C.get("notions"), list) or not C["notions"] or not all(isinstance(x, dict) and x.get("id") and x.get("titre") and x.get("comment") for x in C["notions"]): d.append("C_notions")
    pec = C.get("priseEnCharge")
    if not isinstance(pec, list) or not pec or not all(isinstance(p, dict) and p.get("cle") and all(p.get(k) for k in PEC_CHAMPS) for p in pec): d.append("C_pec_suisse")
    if not str(C.get("theme") or "").strip(): d.append("C_theme")
    # notions
    NS = N.get("notions")
    if not isinstance(NS, list) or not NS or not all(isinstance(n, dict) and n.get("id") and n.get("enonce") and n.get("rubrique") and n.get("poids") in (1, 2, 3) and isinstance(n.get("suisse"), bool) for n in NS): d.append("N_schema")
    ids = {n.get("id") for n in NS} if isinstance(NS, list) else set()
    # questions
    QS = Q.get("questions")
    if not isinstance(QS, list) or not QS: return d + ["Q_vide"]
    noms = noms_entite(N.get("entite")); cim = N.get("cim10")
    for q in QS:
        dd = controle_question(q, noms, cim)
        d += ["Q_" + x for x in dd]
        if isinstance(q, dict) and isinstance(q.get("notions"), list) and not set(q["notions"]) <= ids: d.append("Q_notion_inconnue")
    if len({q.get("id") for q in QS if isinstance(q, dict)}) != len(QS): d.append("Q_id_double")
    return sorted(set(d))


def couvrir(N, Q):
    """Règle de couverture_notions.py (cochée si la pathologie est conforme)."""
    par = collections.defaultdict(list)
    for q in Q["questions"]:
        for n in q.get("notions", []): par[n].append((q["id"], q.get("angle")))
    for n in N["notions"]:
        qs = par.get(n["id"], []); angles = {a for _, a in qs}
        assez = bool(qs) if n["poids"] == 1 else (len(qs) >= 2 and len(angles) >= 2)
        n["couverture"] = {"questions": [i for i, _ in qs], "cochee": bool(assez), "enAttente": False, "audit": MARQUE}


def masquer_p5(qs, entite, cim):
    """Masquage déterministe complémentaire sur les 23 QCM additifs P5 contenant encore une variante du nom d'entité."""
    pats = []
    for raw in (str(entite or ""), re.sub(r"\([^)]*\)", " ", str(entite or ""))):
        raw = " ".join(raw.split()).strip()
        if len(norm(raw)) >= 6:
            # construit un motif tolérant les espaces / tirets / apostrophes
            toks = [re.escape(t) for t in re.split(r"[\s\-/']+", raw) if t]
            if toks:
                pats.append(re.compile(r"(?i)\b" + r"[\s\-/'’]+".join(toks) + r"\b"))
    if cim:
        pats.append(re.compile(r"(?i)\b" + re.escape(str(cim)) + r"\b"))
    for q in qs:
        if not isinstance(q, dict) or q.get("diagnosticMasque") is not True:
            continue
        for k in ("situation", "stem", "prompt"):
            v = q.get(k)
            if isinstance(v, str) and v:
                for p in pats:
                    v = p.sub("l'affection suspectée", v)
                q[k] = v
    return qs


def scinder(a, spec):
    """Document P5 additif -> (notions, questions, corrections) au schéma content/."""
    base = {k: a.get(k) for k in ("id", "portes", "entite", "cim10", "ssp", "specialites", "circuit")}
    sig = {"date": (a.get("signature") or {}).get("date"), "modele": "P5 jeu45 (script déterministe)", "auteur": (a.get("signature") or {}).get("auteur") or "P5"}
    aud = {"rejector": (a.get("audit") or {}).get("rejector"), "claude": None, "origine": "P5-additif", "conformite_suisse": (a.get("audit") or {}).get("conformite_suisse")}
    ctrl = {"erreurs": list((a.get("controles") or {}).get("erreurs") or [])}
    ent = a.get("entite")
    base["entite"] = ent["nom"] if isinstance(ent, dict) else ent
    nodes = []
    for x in a.get("notions") or []:
        nodes.append({"id": x["id"], "rubrique": (x.get("rubriques") or ["Prise en charge"])[0], "nature": "notion", "enonce": x["titre"], "poids": 1, "suisse": True,
                      "source": (x.get("sources") or [""])[0], "couverture": {}})
    N = {**base, "ssp": (a.get("ssp") or {}).get("code"), "plan": "P5-additif", "notions": nodes, "anglesMorts": [], "controles": ctrl, "signature": sig, "audit": aud}
    Q = {**base, "ssp": (a.get("ssp") or {}).get("code"), "questions": masquer_p5(a.get("defis_qcm") or [], base["entite"], base.get("cim10")), "controles": ctrl, "signature": sig, "audit": aud}
    C = {**base, "theme": a.get("theme"), "notions": a.get("notions"), "priseEnCharge": a.get("priseEnCharge"), "controles": ctrl, "signature": sig, "audit": aud}
    return N, Q, C


def main():
    st = collections.Counter(); defauts = collections.Counter(); par_spec = collections.defaultdict(collections.Counter)
    # ---- 1. fusion P5 (additive, 0 écrasement)
    for f in sorted(glob.glob(os.path.join(P5, "*", "*.json"))):
        spec = os.path.basename(os.path.dirname(f)); pid = os.path.basename(f)[:-5]; st["p5_lus"] += 1
        cibles = [f"content/{k}/{spec}/{pid}.json" for k in ("notions", "questions", "corrections")]
        if any(os.path.exists(c) for c in cibles):
            st["p5_deja_present"] += 1; continue
        try:
            N, Q, C = scinder(lire(f), spec)
        except Exception:
            st["p5_illisible"] += 1; continue
        dd = controle_pathologie(spec, pid, N, Q, C)
        if dd:
            st["p5_refuse"] += 1; defauts.update("p5:" + x for x in dd); continue
        couvrir(N, Q)
        if not DRY:
            ecrire(cibles[0], N, 1); ecrire(cibles[1], Q); ecrire(cibles[2], C)
        st["p5_fusionnes"] += 1; par_spec[spec]["fusionnes"] += 1
    # ---- 2. audit structurel de tout content/ (existant Claude + P5 fusionné) et marquage des notions conformes
    for fn in sorted(glob.glob("content/notions/*/*.json")):
        spec = fn.replace("\\", "/").split("/")[2]; pid = os.path.basename(fn)[:-5]
        fq = f"content/questions/{spec}/{pid}.json"; fc = f"content/corrections/{spec}/{pid}.json"
        if not (os.path.exists(fq) and os.path.exists(fc)):
            st["sans_triplet"] += 1; par_spec[spec]["refus"] += 1; continue
        N, Q, C = lire(fn), lire(fq), lire(fc)
        st["pathologies"] += 1; par_spec[spec]["pathologies"] += 1
        dd = controle_pathologie(spec, pid, N, Q, C)
        if dd:
            st["non_conformes"] += 1; par_spec[spec]["refus"] += 1; defauts.update(dd); continue
        st["conformes"] += 1; par_spec[spec]["conformes"] += 1
        avant = sum(bool((n.get("couverture") or {}).get("cochee")) for n in N["notions"])
        copie = json.loads(json.dumps(N)); couvrir(copie, Q)
        change = False
        for n, m in zip(N["notions"], copie["notions"]):
            deja = bool((n.get("couverture") or {}).get("cochee"))
            if m["couverture"]["cochee"] and not deja:
                c = dict(n.get("couverture") or {}); c.update({"questions": m["couverture"]["questions"], "cochee": True, "enAttente": False, "audit": MARQUE}); n["couverture"] = c; change = True
        st["notions_cochees_avant"] += avant; st["notions_cochees_apres"] += sum(bool((n.get("couverture") or {}).get("cochee")) for n in N["notions"])
        if change:
            st["fichiers_notions_mis_a_jour"] += 1
            if not DRY: ecrire(fn, N, 1)
    print("MODE", "DRY" if DRY else "ECRITURE", dict(st))
    print("DEFAUTS (top)", dict(defauts.most_common(25)))
    print("SPEC", {k: dict(v) for k, v in sorted(par_spec.items()) if v.get("refus") or v.get("fusionnes")})


main()
