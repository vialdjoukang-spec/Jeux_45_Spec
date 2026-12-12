"""Tableau de bord des examens complémentaires par système (0 token).
Lit les bilans des pathologies de la Tétrade (conception/donnees/tetrade/<systeme>/organes/*.json, bulle.bilan),
classe chaque examen par catégorie (Imagerie, Biologie, Explorations fonctionnelles, Endoscopie, Anatomopathologie et ponctions),
le range du plus demandé au moins demandé et calcule deux jauges :
  - jauge usuelle : part des pathologies usuelles du système (paliers « Très fréquentes » et « Fréquentes ») dont le bilan demande l'examen ;
  - jauge totale  : part de toutes les pathologies du système (4 paliers) dont le bilan demande l'examen.
Les gestes cliniques (examen clinique, scores, critères, PA, pouls) ne sont pas des examens complémentaires : ils sont exclus.
Sortie : conception/prototypes/paraclinique/examens_systemes.json, lu par conception/prototypes/paraclinique/examens-systemes.html.
Usage : python3 projets/outils/examens_par_systeme.py      Signature : AAI (Anthropic AI)"""
import collections, datetime, glob, json, os, re, unicodedata

RAC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SORTIE = os.path.join(RAC, "conception", "prototypes", "paraclinique", "examens_systemes.json")
SYSTEMES = [  # numérotation S1–S12 de la Paraclinique V2 (catalogue.json, pilier Biologie) → dossiers Tétrade
    ("S1", "Neurologie", ["neurologique"]), ("S2", "Psychiatrie et Sommeil", ["psyche"]),
    ("S3", "Cardiovasculaire", ["cardiovasculaire"]), ("S4", "Respiratoire", ["respiratoire"]),
    ("S5", "Digestif et Hépatobiliaire", ["digestif_hepatobiliaire"]), ("S6", "Néphrologie et Urologie", ["renal_uro_genital"]),
    ("S7", "Gynécologie et Obstétrique", ["gyneco_obstetrical"]), ("S8", "Endocrinologie et Métabolisme", ["endocrinien_metabolique"]),
    ("S9", "Hématologie et Hémostase", ["hematologique_oncologique"]), ("S10", "Infectiologie et Immunologie", ["infectieux_immunitaire"]),
    ("S11", "Rhumatologie et Locomoteur", ["locomoteur_rhumatologique"]), ("S12", "Dermatologie et ORL", ["dermatologique", "ophtalmologique_orl"]),
]
# Périmètre de Claude (paraclinique-secours, branche relais/claude) : seul S6 est attesté le 12.12.2026 (pilote « Créatinine, DFG, urée »).
# Les autres systèmes s'affichent par leur nom seulement. Ajouter ici un code dès que Lumina attribue un nouveau système à Claude.
PERIMETRE_CLAUDE = {"S6"}
CATEGORIES = ["Imagerie", "Biologie", "Explorations fonctionnelles", "Endoscopie et exploration chirurgicale", "Anatomopathologie et ponctions", "Autres"]
USUELS = ("Très fréquentes", "Fréquentes")
GROUPE = {"Imagerie": "Imagerie", "Biologie": "Biologie", "Microbiologie": "Biologie", "Génétique": "Biologie",
          "Explorations": "Explorations fonctionnelles", "Mesures": "Explorations fonctionnelles", "Allergologie": "Explorations fonctionnelles",
          "Endoscopie": "Endoscopie et exploration chirurgicale", "Chirurgie": "Endoscopie et exploration chirurgicale", "Anatomopathologie": "Anatomopathologie et ponctions",
          "Ponction": "Anatomopathologie et ponctions"}
CLINIQUE = {"Clinique", "Score", "Échelle"}
R = lambda p: re.compile(p, re.I)
REGLES = [  # (catégorie, motif) dans l'ordre : le premier motif trouvé décide
    (None, R(r"^((examen (clinique|neuro|physique|ophtalmo\w* clinique)|anamn|interrogatoire|inspection|palpation|toucher|crit[eè]res?\b|score|questionnaire|[eé]chelle|diagnostic (positif|clinique)|clinique\b|pa\b|pression art[eé]rielle$|pouls|fr\b|fc\b|temp[eé]rature|poids|imc\b|taille\b|surveillance clinique|[eé]volution|entretien|[eé]valuation (clinique|psych|g[eé]riatr|fonction)|auscultation|recherche de souffle|examen (de|du|des|a|à) |examen debout|pupilles|monofilament|diagnostic d.exclusion|r[eè]gle |sofa|qsofa|discussion|concertation|mesures? |correction au|concordance|variabilit[eé]|sondage|classification|calendrier|agenda))")),
    ("Biologie", R(r"culture|h[eé]moculture|pcr\b|s[eé]rolog|antibiogramme|ecbu|bandelette|g[eé]n[eé]tique|caryotype|sperm|gaz du sang|gazom[eé]trie")),
    ("Endoscopie et exploration chirurgicale", R(r"exploration chirurg|scopie|endoscop|cpre|cholangio-?pancr[eé]atographie r[eé]trograde|fibroscop|cath[eé]t[eé]risme")),
    ("Anatomopathologie et ponctions", R(r"biopsi|histolog|cytolog|ex[eé]r[eè]se|anatomo|ponction|frottis|immunohisto|my[eé]logramme|aspiration")),
    ("Imagerie", R(r"[eé]cho|radio|\bct\b|scanner|tomodensito|\birm\b|angio|doppler|scinti|\bpet\b|\btep\b|mammo|densitom|dexa|urographie|transit|opacification|art[eé]riograph|phl[eé]bograph|coronarograph|clich[eé]|\boct\b|imagerie|ett\b|eto\b|cystograph|[eé]lastograph|ur[eé]t[hr]*rograph|hyst[eé]rosalpingo|bili-?irm|cholangio-?irm|\bus\b")),
    ("Explorations fonctionnelles", R(r"\becg\b|[eé]lectrocardio|holter|\beeg\b|[eé]lectroenc|\bemg\b|enmg|[eé]lectromyo|[eé]lectroneuromyo|spirom|pl[eé]thysmo|d[eé]bit|dlco|polygraph|polysomno|[eé]preuve|test d|tilt|audiog|audiom|tympano|imp[eé]danc|manom[eé]trie|ph-?m[eé]trie|potentiels? [eé]voqu|champ visuel|fond d|tonom|capillaroscop|scope|spo|oxym|mapa|\bips\b|index de pression|urodynam|vid[eé]onystagmo|r[eé]flexe|acuit[eé]|r[eé]fraction|lampe a fente|biomicroscop|prick|patch|tests? cutan|fibroelastograph|[eé]lastom[eé]trie|fibroscan|monitor")),
    ("Biologie", R(r"sang|s[eé]rique|plasma|dosage|ferritine|transferrine|crp\b|pct\b|procalcitonine|cr[eé]atinin|ur[eé]e|nfs|h[eé]mogramme|formule|plaquette|h[eé]moglobine|h[eé]matocrite|tsh|t4|t3|cortisol|acth|glyc[eé]mie|hba1c|insulin|peptide|ionogramme|sodium|potassium|natr|kali|calc|phosph|magn|lactat|troponine|bnp|d-?dim|bilan|lipase|amylase|transaminase|asat|alat|ggt|bilirubin|albumin|prot[eé]in|[eé]lectrophor|immunofix|anticorps|\bac\b|\bigg?\b|\biga\b|\bigm\b|\bige\b|complément|ana\b|anca|facteur rhumato|anti-|vitamine|b12|folate|fer\b|ldh|ck\b|cpk|myoglobine|ammoni|osmolal|urin|prot[eé]inurie|albuminurie|lcr|liquide|h[eé]mostase|tp\b|inr|tca|fibrin|groupe|rai\b|coombs|toxi|alcool|parac[eé]tamol|lithi|taux|marqueur|psa|ca ?125|ca ?19|cea|ace\b|afp|hcg|[bβ]-?hcg|prolactin|lh\b|fsh|oestradiol|testost[eé]ron|progest|androg|catecholam|m[eé]tan[eé]phrin|r[eé]nine|aldost[eé]ron|pth|gaz|ph\b|ex[ae]m[ae]n direct|antig[eè]n|quantiferon|igra|tuberculin|virale|charge|g[eé]notyp|uricémie|acide urique|dfg|clairance|lipid|cholest[eé]rol|triglyc|hdl|ldl|parathormone|r[eé]ticulocyt|haptoglobin|calprotectin|leucocyt|\bvs\b|s[eé]dimentation|pylori|adamts|androst|dhea|c[eé]ton|glucose|cha[iî]nes l[eé]g|chylomicron|bicarbonat|kappa|lambda|cryoglob|hormone|igf|gh\b|calcitonin|thyroglob|chromogranin|copeptin|ammon|homocyst|zinc|cuivre|c[eé]ruloplasmin|bact[eé]rio|parasitolog|coproculture|selles|antig[eè]nur|serolog|frottis sanguin|goutte [eé]paisse")),
]


def sa(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def nettoyer(t):
    t = re.sub(r"\([^)]*\)", "", t)
    t = re.sub(r"\s+(si|en cas|chez|selon|pour|à la recherche|si besoin|au besoin|éventuel\w*)\b.*$", "", t, flags=re.I)
    return re.sub(r"\s+", " ", t).strip(" .;:-–")


ALIAS = [  # synonymes regroupés pour un classement juste (motif sur le texte sans accents → nom canonique)
    (R(r"^(ecg|electrocardiogramme)\b(?!.*(effort|apparent))"), "ECG 12 dérivations"),
    (R(r"^(echocardiographie|echographie cardiaque|ett)\b(?!.*(trans-?oesophag|eto|stress|dobutamine|effort))"), "Échocardiographie transthoracique"),
    (R(r"^(radiographie|radio|cliche) (du |de |des )?(thorax|thoracique|pulmonaire)"), "Radiographie du thorax"),
    (R(r"^(ct|scanner|tomodensitometrie) (du |de |des )?(thorax|thoracique)"), "CT thoracique"),
    (R(r"^(fsc|nfs|hemogramme|formule sanguine)"), "Formule sanguine complète (FSC)"),
    (R(r"^creatinin"), "Créatinine"), (R(r"^crp\b"), "CRP"), (R(r"^tsh\b"), "TSH"), (R(r"^hba1c\b"), "HbA1c"),
    (R(r"^gaz(ometrie)? (du sang|arteriel)"), "Gaz du sang artériel"), (R(r"^holter\b(?!.*tension)"), "Holter ECG"),
    (R(r"^spirometrie"), "Spirométrie"), (R(r"^(spo|oxymetrie)"), "SpO₂ (oxymétrie)"),
    (R(r"^h[eé]mocultures?"), "Hémocultures"), (R(r"^(ionogramme|electrolytes)"), "Ionogramme"),
    (R(r"^(culture d.urines?|urocultures?|ecbu|examen cytobacteriologique)"), "Culture d'urine (uroculture)"),
    (R(r"^bandelettes?( urinaire| du premier jet)?$|^bandelette urinaire"), "Bandelette urinaire"), (R(r"^sediment"), "Sédiment urinaire"),
    (R(r"^(potassium|kaliemie)"), "Potassium (kaliémie)"), (R(r"^(sodium|natremie)"), "Sodium (natrémie)"), (R(r"^(calcium|calcemie)"), "Calcium (calcémie)"),
    (R(r"^(gazometrie|gaz du sang)"), "Gaz du sang artériel"), (R(r"^(serologies? )?(vih|hiv)\b"), "Sérologie VIH"),
    (R(r"^(serologies? )?(hepatites?|vhb|vhc)\b"), "Sérologies VHB et VHC"), (R(r"^pcr .*premier jet"), "PCR sur premier jet d'urine (IST)"),
    (R(r"spermogramme"), "Spermogramme"), (R(r"^rapport proteines/creatinine"), "Rapport protéines/créatinine urinaire"),
    (R(r"^rapport albumine/creatinine"), "Rapport albumine/créatinine urinaire"), (R(r"^biopsie renale"), "Biopsie rénale"),
    (R(r"^cystoscopie"), "Cystoscopie"), (R(r"^debitmetrie"), "Débitmétrie urinaire"), (R(r"^urethrographie|^uretrographie"), "Urétrographie rétrograde et mictionnelle"),
    (R(r"^(echographie|echo) (renale|vesicale|de l.appareil urinaire|reno-vesicale)"), "Échographie rénale et vésicale"),
    (R(r"^(echographie|echo-?doppler) scrotal|^echographie testiculaire"), "Échographie scrotale (Doppler)"),
    (R(r"^(ct|scanner) abdominal"), "CT abdominal"), (R(r"^uro-?(ct|scanner)"), "Uro-CT"), (R(r"^(irm )?multiparametrique|^irm prostatique"), "IRM prostatique multiparamétrique"),
    (R(r"^echographie (vesicale )?(avec )?residu"), "Échographie vésicale avec résidu post-mictionnel"),
    (R(r"^glycemie\b"), "Glycémie"), (R(r"^(lactate|lactates)"), "Lactate"), (R(r"^ph urinaire"), "pH urinaire"),
]


QUALIF = re.compile(r"\s+(apr[eè]s .*|avant .*|pendant .*|toutes? les .*|tous les .*|r[eé]p[eé]t[eé]e?s?|en urgence|sans h[eé]molyse|plasmatiques?|s[eé]riques?|de contr[oô]le|initiale?s?|[aà] \d.*|si .*)$", re.I)


def decouper(brut):
    """Retire les parenthèses, découpe aux « ; , puis + et ou », retire les qualificatifs de temps ou de technique,
    et rattache au précédent un fragment qui n'est pas lui-même un examen (préposition, adjectif isolé)."""
    morceaux = []
    for m in re.split(r"[;,]| puis | \+ | et ", re.sub(r"\([^)]*\)", "", brut)):
        m = QUALIF.sub("", nettoyer(m)).strip()
        if len(m) < 2:
            continue
        seul = classer(m, "")[0] in (None, "Autres") and not ALIAS_TROUVE(m)
        if morceaux and (re.match(r"^(du|de|des|d'|sur|en|avec|au|aux|à|a|le|la|les|par)\b", m, re.I) or (seul and len(m.split()) <= 3 and m[0].islower())):
            morceaux[-1] += " et " + m
        else:
            morceaux.append(m)
    return morceaux


def ALIAS_TROUVE(piece):
    p = sa(piece)
    return any(motif.search(p) for motif, _ in ALIAS)


def canonique(piece):
    p = sa(piece)
    for motif, nom in ALIAS:
        if motif.search(p):
            return nom
    return piece[0].upper() + piece[1:]


def classer(piece, groupe):
    p = sa(piece)
    for cat, motif in REGLES:
        if motif.search(p):
            return cat, True
    if groupe in GROUPE:
        return GROUPE[groupe], False
    return ("Autres", False)


def main():
    donnees, nb_inclus, nb_exclus = [], 0, 0
    for code, nom, dossiers in SYSTEMES:
        if code not in PERIMETRE_CLAUDE:
            donnees.append({"code": code, "nom": nom, "perimetre": False})
            continue
        patho_total, patho_usuel = 0, 0
        ex = collections.defaultdict(lambda: {"total": set(), "usuel": set(), "noms": collections.Counter(), "cat": collections.Counter(),
                                              "visees": collections.Counter(), "intention": 0, "gold": 0})
        fichiers = sorted(f for d in dossiers for f in glob.glob(os.path.join(RAC, "conception", "donnees", "tetrade", d, "organes", "*.json")))
        for f in fichiers:
            organe = os.path.basename(f)[:-5]
            for palier, liste in (json.load(open(f, encoding="utf-8")).get("pathologies") or {}).items():
                for i, pat in enumerate(liste or []):
                    pid = f"{organe}/{palier}/{i}"
                    patho_total += 1
                    usuel = palier in USUELS
                    patho_usuel += usuel
                    for visee, groupes in ((pat.get("bulle") or {}).get("bilan") or {}).items():
                        if not isinstance(groupes, dict):
                            continue
                        for groupe, items in groupes.items():
                            if groupe in CLINIQUE:
                                nb_exclus += len(items or [])
                                continue
                            for it in items or []:
                                brut = it[0] if isinstance(it, list) and it else str(it)
                                for piece in decouper(brut):
                                    cat, _ = classer(piece, groupe)
                                    if cat is None:
                                        nb_exclus += 1
                                        continue
                                    piece = canonique(piece)
                                    cle = re.sub(r"[^a-z0-9]+", " ", sa(piece)).strip()
                                    e = ex[cle]
                                    e["total"].add(pid)
                                    if usuel:
                                        e["usuel"].add(pid)
                                    e["noms"][piece[0].upper() + piece[1:]] += 1
                                    e["cat"][cat] += 1
                                    e["visees"][visee] += 1
                                    e["intention"] += groupe == "1re intention"
                                    e["gold"] += groupe == "Gold standard"
                                    nb_inclus += 1
        cats = {c: [] for c in CATEGORIES}
        for e in ex.values():
            cat = e["cat"].most_common(1)[0][0]
            n, u = len(e["total"]), len(e["usuel"])
            cats[cat].append({"examen": e["noms"].most_common(1)[0][0], "demandes": n, "demandesUsuelles": u,
                              "jaugeUsuelle": round(100 * u / patho_usuel, 1) if patho_usuel else 0.0,
                              "jaugeTotale": round(100 * n / patho_total, 1) if patho_total else 0.0,
                              "premiereIntention": e["intention"], "goldStandard": e["gold"],
                              "visees": dict(e["visees"].most_common())})
        for c in cats:
            cats[c].sort(key=lambda x: (-x["demandes"], -x["demandesUsuelles"], x["examen"]))
        donnees.append({"code": code, "nom": nom, "perimetre": True, "pathologies": patho_total, "pathologiesUsuelles": patho_usuel,
                        "examensDistincts": sum(len(v) for v in cats.values()),
                        "categories": [{"categorie": c, "examens": cats[c]} for c in CATEGORIES if cats[c]]})
    quand = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime("%d.%m.%Y %H:%M")
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    json.dump({"_meta": {"genere": "projets/outils/examens_par_systeme.py", "mesure_le": quand,
                         "source": "conception/donnees/tetrade/<systeme>/organes/*.json → pathologies[palier][].bulle.bilan",
                         "jaugeUsuelle": "part des pathologies des paliers « Très fréquentes » et « Fréquentes » dont le bilan demande l'examen",
                         "jaugeTotale": "part de toutes les pathologies du système (4 paliers) dont le bilan demande l'examen",
                         "mentionsIncluses": nb_inclus, "mentionsCliniquesExclues": nb_exclus,
                         "signature": "AAI (Anthropic AI)"},
               "systemes": donnees}, open(SORTIE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    P = [s for s in donnees if s["perimetre"]]
    print(f"{len(donnees)} systèmes dont {len(P)} dans le périmètre ; {sum(s['pathologies'] for s in P)} pathologies ; "
          f"{sum(s['examensDistincts'] for s in P)} examens distincts ; mentions incluses {nb_inclus}, exclues {nb_exclus}")


if __name__ == "__main__":
    main()
