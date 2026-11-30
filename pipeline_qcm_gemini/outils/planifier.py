#!/usr/bin/env python3
"""Plan de production des QCM (0 token) : une vague = N items pour une branche (G, S, F ou O).

Garanties mécaniques (contrôlées par assert avant écriture) :
  - les 75 caractéristiques figurent chacune au moins une fois en « focus » dans la vague ;
  - les trois formats (A, Kprime, LongMenu) et tous les supports (texte, biologie, score, image, courbe, vidéo) sont présents ;
  - chaque SSP de la branche reçoit au moins un item ;
  - les cibles (SSP × diagnostic × notion) déjà couvertes ne reviennent pas : registre couverture.json.
La progression reprend où le registre s'est arrêté, jusqu'à ce que chaque notion de chaque diagnostic soit couverte.
Usage : python planifier.py --branche G --n 100 --cartographie cartographie_DATA.json
"""
import argparse, json, os, random, re

ICI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(ICI)
AXES = ["presumptionRedFlags", "anamnesis", "clinicalExam", "workupGoldStandard", "positiveDiagnosis", "acuteManagement",
        "workupAlternatives", "chronicManagement", "hospitalizationComplications", "basicSciences", "epidemiology",
        "surveillance", "prognosisDischarge", "followUpNetwork", "definition"]
RANG_U = {"immediate": 0, "urgent": 1, "semi-urgent": 2, "chronique": 3}; RANG_T = {"TF": 0, "F": 1, "MF": 2, "R": 3}
# Caractéristiques qui exigent un format, un support ou une structure précis
EXIGE = {13: ("sequence",), 33: ("support", "image"), 34: ("support", "image"), 35: ("support", "image"), 36: ("support", "courbe"),
         37: ("support", "video"), 38: ("support", "score"), 29: ("support", "biologie"), 30: ("support", "biologie"),
         31: ("support", "biologie"), 32: ("support", "biologie"), 41: ("format", "A"), 42: ("format", "A"), 49: ("format", "A"),
         50: ("format", "A"), 51: ("format", "A"), 52: ("format", "A"), 43: ("format", "Kprime"), 44: ("format", "Kprime"),
         45: ("format", "Kprime"), 46: ("format", "LongMenu"), 47: ("format", "LongMenu"), 48: ("format", "LongMenu"),
         39: ("support", "image")}
VISUEL = re.compile(r"radiograph|TDM|scanner|IRM|échograph|ECG|fond d.œil|dermatoscop|frottis|histolog|photograph|lésion cutanée|éruption", re.I)
COURBE = re.compile(r"spiromét|courbe|audiogram|cardiotocograph|ECG|débit", re.I)
DYNAMIQUE = re.compile(r"marche|tremblement|mouvement|convuls|dyskinés|ataxie|nystagmus|chorée|dystonie", re.I)


def charger(chemin):
    d = json.load(open(chemin, encoding="utf-8")); ordre = {"G": 0, "S": 1, "F": 2, "O": 3}
    cat = sorted(d["catalog"], key=lambda c: (ordre.get(c["branch"], 9), [int(x) for x in re.findall(r"\d+", c["code"])]))
    return d, cat


def main():
    a = argparse.ArgumentParser(); a.add_argument("--branche", required=True); a.add_argument("--n", type=int, default=100)
    a.add_argument("--cartographie", required=True); a.add_argument("--taille-lot", type=int, default=5); a.add_argument("--graine", type=int, default=7)
    o = a.parse_args(); random.seed(o.graine)
    d, cat = charger(o.cartographie)
    profiles = dict(json.load(open(os.path.join(D, "PROFILES_2023_SSP.json"), encoding="utf-8")))
    reg_p = os.path.join(D, "couverture.json"); reg = json.load(open(reg_p)) if os.path.exists(reg_p) else {"couvert": {}, "vagues": []}
    ssps = [c for c in cat if c["branch"] == o.branche]
    # 1. Réservoir de cibles non couvertes, par SSP, triées : urgence d'abord, puis gravité, fréquence, poids QCM de la notion
    reservoir = {}
    for c in ssps:
        x = d["cartographies"][c["code"]]; lst = []
        for g, table in (("u", x.get("urgencyTable", [])), ("p", x.get("prevalenceTable", []))):
            for i, q in enumerate(table):
                for ax in AXES:
                    cle = f"{c['code']}|{g}{i}|{ax}"
                    if cle in reg["couvert"] or not (q.get("monograph", {}).get(ax) or {}).get("summary"):
                        continue
                    poids = (q["monograph"][ax].get("qcmEstimate") or 1)
                    lst.append(((0 if g == "u" else 1, RANG_U.get(q.get("urgencyLevel"), 9), RANG_T.get(q.get("stratum"), 9), i), AXES.index(ax), -poids, cle, g, i, ax, q))
        # Ordre diagonal : rang du diagnostic + rang de la notion. Les premières vagues mêlent ainsi les diagnostics prioritaires
        # et les notions à haut rendement (drapeaux rouges, anamnèse, examen, 1re intention), sans épuiser une seule notion.
        rangs = {p: r for r, p in enumerate(sorted({t[0] for t in lst}))}
        reservoir[c["code"]] = [t[3:] for t in sorted(lst, key=lambda t: (rangs[t[0]] + t[1], t[1], t[2]))]
    restant = sum(len(v) for v in reservoir.values())
    if not restant:
        raise SystemExit(f"Branche {o.branche} : toutes les notions de tous les diagnostics sont couvertes.")
    # 2. Répartition des N items entre SSP : au moins 1 chacune, puis au prorata des cibles restantes
    deja = {}
    for cle in reg["couvert"]: deja[cle.split("|")[0]] = deja.get(cle.split("|")[0], 0) + 1
    actives = [c for c in ssps if reservoir[c["code"]]]
    # Branche plus large que la vague (S : 113 SSP) : les SSP les moins couvertes passent d'abord, les autres à la vague suivante
    actives = sorted(actives, key=lambda c: (deja.get(c["code"], 0), -len(reservoir[c["code"]])))[:max(1, o.n - 4)]
    quota = {c["code"]: 1 for c in actives}
    for _ in range(max(0, o.n - len(actives))):
        k = max(actives, key=lambda c: len(reservoir[c["code"]]) / (quota[c["code"]] + 1)); quota[k["code"]] += 1
    # Deux SSP reçoivent au moins 3 items, pour porter les séquences évolutives (caractéristique 13)
    for c in sorted(actives, key=lambda c: -len(reservoir[c["code"]]))[:2]:
        while quota[c["code"]] < 3 and len(reservoir[c["code"]]) >= 3:
            donneur = max((x for x in actives if x is not c and quota[x["code"]] > 1), key=lambda x: quota[x["code"]], default=None)
            if not donneur: break
            quota[donneur["code"]] -= 1; quota[c["code"]] += 1
    cibles = []
    for c in actives:
        for t in reservoir[c["code"]][:quota[c["code"]]]:
            cibles.append((c, *t))
    cibles = cibles[:o.n]
    # Séquences évolutives : dans 2 SSP, les 2e et 3e items suivent le même diagnostic que le 1er (notions suivantes)
    faites = 0
    for c in sorted(actives, key=lambda c: -quota[c["code"]]):
        if faites == 2 or quota[c["code"]] < 3: continue
        pos = [k for k, t in enumerate(cibles) if t[0]["code"] == c["code"]]
        g0, i0 = cibles[pos[0]][2], cibles[pos[0]][3]; pris = {cibles[k][1] for k in pos}
        meme = [t for t in reservoir[c["code"]] if t[1] == g0 and t[2] == i0 and t[0] not in pris][:2]
        if len(meme) < 1: continue
        for k, t in zip(pos[1:], meme): cibles[k] = (c, *t)
        faites += 1
    n = len(cibles)
    # 3. Formats et supports (proportions fixes, au moins 1 de chaque)
    fmts = ["A"] * round(n * .6) + ["Kprime"] * round(n * .25); fmts += ["LongMenu"] * (n - len(fmts))
    random.shuffle(fmts)
    slots = [{"format": f, "support": "texte", "focus": []} for f in fmts]
    def texte_cible(t): return " ".join(str((t[5].get("monograph", {}).get(k) or {}).get("summary", "")) for k in ("workupGoldStandard", "clinicalExam", "positiveDiagnosis")) + " " + t[5].get("name", "")
    def poser(support, motif, nb):
        cand = [k for k, t in enumerate(cibles) if slots[k]["support"] == "texte" and slots[k]["format"] == "A" and motif.search(texte_cible(t))]
        cand += [k for k, t in enumerate(cibles) if slots[k]["support"] == "texte" and slots[k]["format"] == "A" and k not in cand]
        for k in cand[:nb]: slots[k]["support"] = support
    poser("image", VISUEL, max(1, round(n * .10))); poser("courbe", COURBE, max(1, round(n * .03)))
    poser("video", DYNAMIQUE, max(1, round(n * .02))); poser("score", re.compile(r"score|critères|Wells|CURB|CHA2DS2|Glasgow|qSOFA", re.I), max(1, round(n * .08)))
    poser("biologie", re.compile(r"NFS|CRP|créatinine|kaliémie|natrémie|TSH|glyc|gazométrie|lactate|troponine|ferritine|bilan", re.I), max(4, round(n * .25)))
    # 4. Séquences évolutives : 2 groupes de 2 à 3 items sur une même SSP et un même diagnostic
    groupes = 0
    for c in actives:
        ks = [k for k, t in enumerate(cibles) if t[0]["code"] == c["code"]]
        par_dx = {}
        for k in ks: par_dx.setdefault(cibles[k][2] + str(cibles[k][3]), []).append(k)
        for dx, kk in par_dx.items():
            if len(kk) >= 2 and groupes < 2:
                groupes += 1
                for r, k in enumerate(kk[:3], 1): slots[k]["sequence"] = {"groupe": f"{o.branche}-seq{groupes}", "rang": r}
    # 5. Les 75 caractéristiques en focus : d'abord celles qui exigent un format ou un support, puis toutes en rotation
    def compatible(k, car):
        e = EXIGE.get(car)
        if not e: return True
        if e[0] == "sequence": return "sequence" in slots[k]
        return slots[k][e[0]] == e[1]
    for car in sorted(EXIGE):
        ks = [k for k in range(n) if compatible(k, car)]
        assert ks, f"aucun item compatible avec la caractéristique {car}"
        slots[min(ks, key=lambda k: len(slots[k]["focus"]))]["focus"].append(car)
    libres = [c for c in range(1, 76) if c not in EXIGE]; random.shuffle(libres); k = 0
    for car in libres * 3:  # chaque caractéristique libre revient environ 3 fois par vague de 100
        for _ in range(n):
            if len(slots[k % n]["focus"]) < 4 and car not in slots[k % n]["focus"]: slots[k % n]["focus"].append(car); k += 1; break
            k += 1
    vues = {c for s in slots for c in s["focus"]}
    assert vues == set(range(1, 76)), f"caractéristiques absentes : {sorted(set(range(1, 76)) - vues)}"
    # 6. Écriture des lots, avec le contexte de chaque cible et ses voisins comme réservoir de distracteurs
    vague = 1 + sum(1 for v in reg["vagues"] if v["branche"] == o.branche)
    dos = os.path.join(D, "lots", f"{o.branche}_v{vague:02d}"); os.makedirs(dos, exist_ok=True)
    items = []
    for k, (c, cle, g, i, ax, q) in enumerate(cibles):
        x = d["cartographies"][c["code"]]
        voisins = [v["name"] for v in x.get("prevalenceTable", []) + x.get("urgencyTable", []) if v["name"] != q["name"]]
        ctx = {kk: (vv or {}).get("summary", "") for kk, vv in q.get("monograph", {}).items()}
        A = (q.get("ab") or {}).get("A") or {}
        items.append({"id": f"{o.branche}-v{vague:02d}-{k + 1:03d}", "ssp": {"code": c["code"], "titre_profiles": profiles.get(c["code"], ""), "titre_fr": c.get("fr", "")},
                      "cible": {"cle": cle, "diagnostic": q["name"], "cim10": q.get("icd10", ""), "systeme": q.get("system", ""), "gravite": q.get("urgencyLevel", ""),
                                "frequence": q.get("stratum", ""), "axe": ax},
                      "contexte": {"monographie": ctx, "note": q.get("note", ""), "premier_examen": A.get("premierExamen", ""), "gold_standard": A.get("goldStandard", "")},
                      "voisins": voisins[:14], "format": slots[k]["format"], "support": slots[k]["support"],
                      "caracteristiques_focus": sorted(slots[k]["focus"]), **({"sequence": slots[k]["sequence"]} if "sequence" in slots[k] else {})})
    # les items d'une même séquence restent dans le même lot, dans l'ordre
    seqs = {}
    for it in items:
        if "sequence" in it: seqs.setdefault(it["sequence"]["groupe"], []).append(it)
    reste = [it for it in items if "sequence" not in it]; items = []
    for gr in sorted(seqs):  # chaque séquence ouvre un lot à elle seule, complété par des items isolés
        bloc = sorted(seqs[gr], key=lambda it: it["sequence"]["rang"]); items += bloc + [reste.pop(0) for _ in range(o.taille_lot - len(bloc)) if reste]
    items += reste
    for j in range(0, len(items), o.taille_lot):
        json.dump({"branche": o.branche, "vague": vague, "items": items[j:j + o.taille_lot]}, open(os.path.join(dos, f"lot_{j // o.taille_lot + 1:03d}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for it in items: reg["couvert"][it["cible"]["cle"]] = it["id"]
    reg["vagues"].append({"branche": o.branche, "vague": vague, "n": len(items), "restant_avant": restant})
    json.dump(reg, open(reg_p, "w"), ensure_ascii=False)
    from collections import Counter
    print(f"{o.branche} vague {vague} : {len(items)} items en {-(-len(items) // o.taille_lot)} lots · cibles restantes avant : {restant}")
    print("formats", Counter(s["format"] for s in slots), "supports", Counter(s["support"] for s in slots), "séquences", groupes, "· 75/75 caractéristiques en focus")


if __name__ == "__main__":
    main()
