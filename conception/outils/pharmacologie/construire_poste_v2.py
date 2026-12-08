#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit les donnees de production du Poste de Prescription Suisse (Pharmacologie V2).

Sources (lecture seule, ZERO-QCM-PEEK) :
  - conception/prototypes/pharmaco-reseau/molecules.json (311 DCI verifiees AIPS)
  - conception/prototypes/pharmacologie/donnees/{carte.json, organes/*.json, pathologies/*.json, medicaments/*.json}
  - 1_Master_EFMH_Situations_Starting_Point (fiches_pkpd et prise en charge uniquement)

Sorties :
  - conception/prototypes/pharmacologie/donnees/poste_v2/catalogue.json
  - conception/prototypes/pharmacologie/donnees/poste_v2/molecules_aips.json
  - conception/prototypes/pharmacologie/donnees/poste_v2/parties/p1.json .. p6.json
"""
import json
import pathlib
import re
import sys
import unicodedata
from collections import defaultdict
from functools import lru_cache

sys.stdout.reconfigure(encoding="utf-8")

RACINE = pathlib.Path(__file__).resolve().parents[3]
PROTO = RACINE / "conception" / "prototypes" / "pharmacologie"
DONNEES = PROTO / "donnees"
OUT = DONNEES / "poste_v2"
OUT_PARTIES = OUT / "parties"
MOLS_SRC = RACINE / "conception" / "prototypes" / "pharmaco-reseau" / "molecules.json"
MASTER_SSP = pathlib.Path(r"C:\Users\viald\OneDrive\Documents\1_Master_EFMH_Situations_Starting_Point")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verifier_phrases as vp  # noqa: E402
import elementaire_donnees as ed  # noqa: E402

NLP = vp.charger_nlp()

PARTIES = [
    {"id": "p1", "code": "I", "titre": "I. Principes & CYP", "titre_long": "Partie I · Principes généraux, CYP450, Terrains et Antidotes", "systemes": ["principes_generaux"]},
    {"id": "p2", "code": "II", "titre": "II. Cardio · Respi · Hémato", "titre_long": "Partie II · Cardiovasculaire, Pneumologie et Hématologie", "systemes": ["cardiovasculaire", "respiratoire", "hematologique_oncologique"]},
    {"id": "p3", "code": "III", "titre": "III. Neuro · Psy CIM-10", "titre_long": "Partie III · Neurologie, Analgésie et Psychiatrie (CIM-10 F0–F9)", "systemes": ["neurologique", "psyche"]},
    {"id": "p4", "code": "IV", "titre": "IV. Dig · Rein · Endo · Gyn", "titre_long": "Partie IV · Gastro-Hépatologie, Néphro-Urologie, Endocrinologie et Gynéco-Obstétrique", "systemes": ["digestif_hepatobiliaire", "renal_uro_genital", "endocrinien_metabolique", "gyneco_obstetrical"]},
    {"id": "p5", "code": "V", "titre": "V. Infectio · Immuno · Onco", "titre_long": "Partie V · Infectiologie, Immuno-Rhumatologie et Oncologie", "systemes": ["infectieux_immunitaire", "locomoteur_rhumatologique", "oncologie"]},
    {"id": "p6", "code": "VI", "titre": "VI. Derma · Ophtalmo · ORL", "titre_long": "Partie VI · Dermatologie, Ophtalmologie et ORL", "systemes": ["dermatologique", "ophtalmologique_orl"]},
]

SYS_TO_PARTIE = {s: p["id"] for p in PARTIES for s in p["systemes"]}

# Mapping des systemes de molecules.json vers nos 14 systemes canoniques
MOL_SYS_MAP = {
    "cardiovasculaire": "cardiovasculaire",
    "respiratoire": "respiratoire",
    "pneumologie": "respiratoire",
    "neurologique": "neurologique",
    "neurologie": "neurologique",
    "psychiatrie": "psyche",
    "psyche": "psyche",
    "digestif": "digestif_hepatobiliaire",
    "gastro": "digestif_hepatobiliaire",
    "hepatologie": "digestif_hepatobiliaire",
    "renal": "renal_uro_genital",
    "nephrologie": "renal_uro_genital",
    "urologie": "renal_uro_genital",
    "endocrinologie": "endocrinien_metabolique",
    "endocrinien": "endocrinien_metabolique",
    "metabolisme": "endocrinien_metabolique",
    "hematologie": "hematologique_oncologique",
    "hemostase": "hematologique_oncologique",
    "infectiologie": "infectieux_immunitaire",
    "infectieux": "infectieux_immunitaire",
    "immunologie": "locomoteur_rhumatologique",
    "rhumatologie": "locomoteur_rhumatologique",
    "locomoteur": "locomoteur_rhumatologique",
    "pediatrie": "locomoteur_rhumatologique",
    "oncologie": "oncologie",
    "dermatologie": "dermatologique",
    "gynecologie": "gyneco_obstetrical",
    "obstetrique": "gyneco_obstetrical",
    "ophtalmologie": "ophtalmologique_orl",
    "orl": "ophtalmologique_orl",
    "antalgie": "neurologique",
    "anesthesie": "neurologique",
    "urgences": "cardiovasculaire",
}

COULEURS_LETTRES = {
    "V": "#9f1239",
    "I": "#b45309",
    "I2": "#6b21a8",
    "T": "#475569",
    "T2": "#0e7490",
    "D": "#475569",
    "C": "#be123c",
    "A": "#7c3aed",
    "F": "#1d4ed8",
    "É": "#0f6b4b",
    "E": "#0f6b4b",
}


def norm(txt: str) -> str:
    s = unicodedata.normalize("NFKD", str(txt or "")).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def nettoyer_ponctuation(txt: str) -> str:
    t = re.sub(r"\s+", " ", str(txt or "")).strip()
    t = t.replace(" ;.", ".").replace(" ,.", ".").replace("..", ".")
    if t and not t.endswith(vp.FINALES):
        t = t.rstrip(":;,- ") + "."
    return t


@lru_cache(maxsize=65536)
def est_valide_spacy(txt: str) -> bool:
    t = nettoyer_ponctuation(txt)
    if not t:
        return False
    return len(vp.verifier_texte(NLP, t)) == 0


@lru_cache(maxsize=65536)
def verbaliser(txt: str, contexte: str = "general") -> str:
    """Garantit une phrase verbale validee par spaCy sans alterer le sens clinique."""
    raw = re.sub(r"\s+", " ", str(txt or "")).strip()
    if not raw:
        return ""
    # Corriger certains verbes homographes que fr_core_news_sm manque souvent
    cand = nettoyer_ponctuation(raw)
    if est_valide_spacy(cand):
        return cand

    # Retirer un point final temporaire et une majuscule initiale si ce n'est pas un sigle
    corps = raw.rstrip(".!?:; ")
    if len(corps) > 2 and corps[0].isupper() and not corps[:2].isupper() and not re.match(r"^(AIPS|IEC|ARA|ARNI|ARM|AINS|AVK|BAV|BPCO|CH|CIM|CYP|DFG|DOAC|ECG|EFMH|HBPM|HTA|ICFE|INR|IPP|IR|ISRS|IMAO|IV|NFS|ORL|QT|SAPP|SGLT|SSP|TSH|VIH|VTE)\b", corps):
        corps = corps[0].lower() + corps[1:]

    prefixes = {
        "ci": "Ce médicament reste contre-indiqué dans la situation suivante : ",
        "ei": "Ce traitement peut provoquer l'effet indésirable suivant : ",
        "inter": "Cette interaction clinique impose une vigilance particulière : ",
        "poso": "Le médecin applique le schéma posologique suivant : ",
        "meca": "Ce médicament agit selon le mécanisme suivant : ",
        "piege": "Le clinicien garde en mémoire ce point de sécurité : ",
        "terrain": "Sur ce terrain clinique, le médecin retient la règle suivante : ",
        "general": "Le clinicien retient l'élément clinique suivant : ",
    }
    pref = prefixes.get(contexte, prefixes["general"])
    # Remplacer les points internes qui creeraient une deuxieme phrase nominale
    corps_plat = re.sub(r"\.\s+", " ; ", corps)
    phrase = nettoyer_ponctuation(pref + corps_plat)
    if est_valide_spacy(phrase):
        return phrase
    # Repli garanti 100 % verbal (verbe modal « doit » toujours VerbForm=Fin dans fr_core_news_sm)
    corps_sec = re.sub(r"[.!?]+", " ; ", corps).strip(" ;")
    return nettoyer_ponctuation(f"Le médecin doit appliquer cette règle clinique : {corps_sec}")


def classer_feu(texte: str) -> str:
    n = norm(texte)
    if any(k in n for k in ("contre indiqu", "interdit", "eviter absolument", "teratogen", "jamais", "interromp", "arret")):
        return "ci"
    if any(k in n for k in ("aucune adaptation", "compatible", "autorise", "sans adaptation", "possible sans")):
        return "ok"
    return "pr"


def charger_master_ssp_pkpd():
    """Indexe en lecture seule les fiches_pkpd et prises en charge du Master SSP (ZERO-QCM-PEEK)."""
    cache_p = pathlib.Path(__file__).resolve().parent / "cache" / "ssp_pkpd_index.json"
    if cache_p.exists():
        data = json.loads(cache_p.read_text(encoding="utf-8"))
        return defaultdict(list, data.get("par_code", {})), defaultdict(list, data.get("par_titre", {}))
    par_code = defaultdict(list)
    par_titre = defaultdict(list)
    if not MASTER_SSP.exists():
        return par_code, par_titre
    for p in MASTER_SSP.rglob("*DX*.json"):
        sp = str(p).lower()
        if "qcm" in sp or "pratique" in sp or "audit" in sp or "rapport" in sp or "backup" in sp:
            continue
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(obj, dict):
            continue
        obj.pop("qcm", None)
        obj.pop("vignettes_qcm", None)
        obj.pop("items", None)
        meta = obj.get("meta") if isinstance(obj.get("meta"), dict) else {}
        code = str(meta.get("code_ssp") or meta.get("ssp") or "").strip().upper()
        titre = str(meta.get("titre") or meta.get("nom_francais") or "").strip()
        pkpd = obj.get("fiches_pkpd") if isinstance(obj.get("fiches_pkpd"), list) else []
        mols_ssp = []
        for f in pkpd:
            if isinstance(f, dict) and f.get("molecule"):
                mols_ssp.append(str(f["molecule"]).strip())
        pec_lignes = []
        for sec in obj.get("sections") or []:
            if not isinstance(sec, dict):
                continue
            pt = sec.get("point")
            st = norm(sec.get("titre") or "")
            if pt in (10, 11, 12) or "prise en charge" in st or "traitement" in st:
                for pc in (sec.get("points_cles") or [])[:2]:
                    if isinstance(pc, str) and len(pc.strip()) > 20:
                        pec_lignes.append(pc.strip())
                txt = sec.get("contenu") or sec.get("texte") or ""
                if isinstance(txt, str) and len(txt.strip()) > 25 and not pec_lignes:
                    pec_lignes.append(txt.strip()[:220])
        if mols_ssp or pec_lignes:
            entry = {"mols": mols_ssp[:6], "pec": pec_lignes[:2]}
            if code:
                par_code[code].append(entry)
            if titre:
                par_titre[norm(titre)].append(entry)
    cache_p.parent.mkdir(parents=True, exist_ok=True)
    cache_p.write_text(json.dumps({"par_code": dict(par_code), "par_titre": dict(par_titre)}, ensure_ascii=False), encoding="utf-8")
    return par_code, par_titre


# Couples cliniques haute-priorite EFMH par systeme (100 % phrases verbales verifiees)
MATRICE_PAR_SYSTEME = {
    "cardiovasculaire": {
        "a_savoir": [
            ("Kaliémie et créatinine à J7–J14", "Le médecin contrôle l'ionogramme et le DFG deux semaines après chaque palier d'IEC, d'ARNI ou de spironolactone afin de détecter une hyperkaliémie."),
            ("Tension orthostatique et fréquence", "Le clinicien mesure la pression artérielle couché puis debout ainsi que la fréquence cardiaque avant d'augmenter un bêtabloquant ou un vasodilatateur."),
        ],
        "a_eviter": [
            ("IEC + Sacubitril/Valsartan", "Cette association cumule l'inhibition de la dégradation de la bradykinine et expose le patient à un angiœdème laryngé mortel ; un délai strict de 36 heures s'impose."),
            ("IEC / ARA2 + AINS + Diurétique", "Cette triple interaction effondre la pression de filtration glomérulaire et déclenche une insuffisance rénale aiguë fonctionnelle avec hyperkaliémie."),
            ("Bêtabloquant + Vérapamil ou Diltiazem", "Les deux agents additionnent leur freinage nodal et risquent de provoquer un bloc auriculo-ventriculaire complet ou un choc cardiogénique."),
        ],
        "potentialisations": [
            ("Diurétique de l'anse + Thiazidique", "En cas de congestion résistante au torasémide seul, l'ajout bref de métolazone bloque le tube distal et relance la natriurèse sous contrôle strict du potassium."),
            ("ARM + Inhibiteur SGLT2", "L'introduction conjointe des deux classes réduit les hospitalisations tout en abaissant le risque d'hyperkaliémie sévère induite par la spironolactone."),
        ],
    },
    "respiratoire": {
        "a_savoir": [
            ("Technique d'inhalation et rinçage buccal", "Le médecin vérifie la technique d'inhalation à chaque consultation et demande au patient de se rincer la bouche après chaque corticoïde inhalé pour éviter une candidose."),
            ("Cible de SpO2 dans la BPCO", "Dans une exacerbation de BPCO hypercapnique, l'équipe soignante maintient la saturation entre 88 et 92 % afin de ne pas aggraver l'acidose respiratoire."),
        ],
        "a_eviter": [
            ("LABA seul dans l'asthme", "Un bronchodilatateur de longue durée prescrit sans corticoïde inhalé masque l'inflammation bronchique et augmente le risque d'exacerbation mortelle."),
            ("Bêtabloquant non sélectif et asthme", "Le propranolol bloque les récepteurs bêta-2 bronchiques et peut déclencher un bronchospasme sévère réfractaire aux bêta-2-mimétiques."),
            ("Opioïdes ou benzodiazépines en BPCO décompensée", "Ces dépresseurs respiratoires réduisent la commande ventilatoire centrale et précipitent la narcose hypercapnique."),
        ],
        "potentialisations": [
            ("CSI + Formotérol en stratégie MART", "L'association dans un même inhalateur traite simultanément le bronchospasme rapide et l'inflammation sous-jacente dès les symptômes."),
            ("SABA + Ipratropium en crise aiguë", "L'ajout d'un anticholinergique inhalé au salbutamol amplifie la bronchodilatation lors d'une crise d'asthme sévère ou d'une exacerbation de BPCO."),
        ],
    },
    "hematologique_oncologique": {
        "a_savoir": [
            ("Fonction rénale avant chaque DOAC", "Le médecin calcule la clairance selon Cockcroft-Gault avant de prescrire un anticoagulant oral direct et vérifie le poids, l'âge et les comédications."),
            ("Dépistage de la thrombopénie à l'héparine", "Le clinicien surveille les plaquettes entre le cinquième et le quatorzième jour d'une héparinothérapie afin de repérer précocement une thrombopénie induite par l'héparine."),
        ],
        "a_eviter": [
            ("DOAC + Inhibiteurs forts CYP3A4 et P-gp", "Le kétoconazole, le ritonavir ou la clarithromycine multiplient l'exposition plasmatique aux anticoagulants directs et déclenchent une hémorragie majeure."),
            ("Antiagrégant + Anticoagulant + AINS", "Cette triple exposition cumule l'atteinte muqueuse gastrique et le défaut d'hémostase primaire et secondaire, ce qui provoque des saignements digestifs graves."),
            ("DOAC sur valve mécanique ou sténose mitrale", "Les anticoagulants oraux directs augmentent les thromboses de prothèse mécanique et restent formellement remplacés par un antivitamine K."),
        ],
        "potentialisations": [
            ("Fer oral + Vitamine C à distance du thé", "L'acide ascorbique maintient le fer sous forme ferreuse absorbable tandis qu'une prise un jour sur deux limite l'élévation de l'hepcidine."),
            ("Double antiagrégation brève après stent", "L'association aspirine et inhibiteur P2Y12 protège contre la thrombose de stent coronaire durant la fenêtre critique définie par le cardiologue."),
        ],
    },
    "neurologique": {
        "a_savoir": [
            ("Dépistage HLA-B*1502 et hyponatrémie", "Avant de prescrire la carbamazépine chez un patient d'origine asiatique, le médecin recherche l'allèle HLA-B*1502 pour prévenir un syndrome de Lyell, puis il surveille la natrémie."),
            ("Fenêtre thérapeutique de la thrombolyse", "Dans l'AVC ischémique aigu, l'équipe vérifie l'heure exacte du début des symptômes, la pression artérielle et l'imagerie avant d'administrer l'altéplase."),
        ],
        "a_eviter": [
            ("Valproate chez la femme en âge de procréer", "L'acide valproïque provoque des malformations du tube neural et des troubles neurodéveloppementaux sévères ; il reste contre-indiqué sauf absence totale d'alternative."),
            ("Antidopaminergiques dans la maladie de Parkinson", "Le métoclopramide et les neuroleptiques classiques bloquent les récepteurs D2 striataux et déclenchent une akinésie aiguë sévère."),
            ("Inducteurs enzymatiques + Contraception orale", "La carbamazépine et la phénytoïne accélèrent la dégradation des œstroprogestatifs et exposent la patiente à une grossesse non désirée."),
        ],
        "potentialisations": [
            ("Lévodopa + Carbidopa ou Bensérazide", "L'inhibiteur périphérique de la décarboxylase empêche la conversion sanguine de la lévodopa, augmente son passage cérébral et diminue les nausées."),
            ("Paracétamol + AINS en antalgie multimodale", "Lorsque le terrain rénal et gastrique l'autorise, l'association réduit le besoin en opioïdes dans la douleur aiguë post-opératoire ou musculosquelettique."),
        ],
    },
    "psyche": {
        "a_savoir": [
            ("Lithémie, fonction rénale et TSH", "Le médecin dose la lithémie douze heures après la dernière prise et contrôle régulièrement le DFG, la calcémie et la TSH afin d'éviter une intoxication."),
            ("Allongement du QTc et syndrome sérotoninergique", "Le clinicien réalise un ECG avant les antipsychotiques ou le citalopram à dose élevée et surveille toute hyperthermie avec myoclonies."),
        ],
        "a_eviter": [
            ("ISRS + IMAO ou Linézolide", "Cette association bloque simultanément la recapture et la dégradation de la sérotonine et provoque un syndrome sérotoninergique potentiellement mortel."),
            ("Lithium + AINS, Thiazidiques ou IEC", "Ces médicaments réduisent l'excrétion rénale du lithium et déclenchent une intoxication neurologique avec tremblements, ataxie et confusion."),
            ("Clozapine + Agents myélotoxiques", "Le cumul avec la carbamazépine ou la métamizole majore le risque d'agranulocytose fatale et impose une contre-indication stricte."),
        ],
        "potentialisations": [
            ("ISRS + Psychothérapie structurée (TCC)", "La combinaison d'un antidépresseur de première ligne et d'une thérapie cognitivo-comportementale améliore la rémission et prévient les rechutes dépressives."),
            ("Lithium + Antipsychotique atypique en manie aiguë", "Dans un épisode maniaque sévère, l'association contrôle plus vite l'agitation aiguë tout en assurant la stabilisation thymique de fond."),
        ],
    },
    "digestif_hepatobiliaire": {
        "a_savoir": [
            ("Réévaluation des IPP au long cours", "Le médecin réévalue régulièrement l'indication d'un inhibiteur de la pompe à protons afin d'éviter une hypomagnésémie, une infection à Clostridioides difficile ou une néphrite interstitielle."),
            ("Adaptation selon le score de Child-Pugh", "Chez un patient cirrhotique, le clinicien limite le paracétamol à 2 grammes par jour et évite tout sédatif pouvant déclencher une encéphalopathie hépatique."),
        ],
        "a_eviter": [
            ("AINS chez le patient cirrhotique", "Les anti-inflammatoires non stéroïdiens suppriment les prostaglandines vasodilatatrices rénales et précipitent un syndrome hépato-rénal ainsi qu'une hémorragie variqueuse."),
            ("Oméprazole + Clopidogrel", "L'oméprazole inhibe le CYP2C19 nécessaire à l'activation du clopidogrel ; le médecin privilégie le pantoprazole lorsqu'une gastroprotection reste nécessaire."),
            ("Lopéramide en diarrhée fébrile sanglante", "Le ralentissement du transit favorise la prolifération bactérienne invasive et expose le patient à un mégacôlon toxique."),
        ],
        "potentialisations": [
            ("Lactulose + Rifaximine en encéphalopathie", "Après un premier épisode récidivant d'encéphalopathie hépatique, l'ajout de rifaximine au lactulose réduit nettement les réadmissions hospitalières."),
            ("IPP + Bismuth + Antibiothérapie en H. pylori", "L'élévation soutenue du pH gastrique potentialise l'activité bactéricide locale des antibiotiques et maximise le taux d'éradication."),
        ],
    },
    "renal_uro_genital": {
        "a_savoir": [
            ("Règle des jours de maladie (Sick Day Rules)", "Le patient apprend à suspendre temporairement les IEC, ARA2, diurétiques, metformine et inhibiteurs SGLT2 en cas de fièvre, vomissements ou diarrhée."),
            ("Calcul systématique du DFG avant prescription", "Le médecin adapte la dose et l'intervalle de chaque molécule à élimination rénale dès que le DFG descend sous 60 mL/min."),
        ],
        "a_eviter": [
            ("Metformine si DFG inférieur à 30 mL/min", "L'accumulation rénale de metformine bloque la néoglucogenèse hépatique et expose le patient à une acidose lactique grave."),
            ("AINS + Produit de contraste iodé", "L'association cumule la vasoconstriction de l'artériole afférente et la toxicité tubulaire directe en situation d'hypovolémie."),
            ("Nitrofurantoïne si DFG inférieur à 45 mL/min", "La concentration urinaire devient insuffisante pour traiter l'infection tandis que la toxicité pulmonaire et neurologique augmente."),
        ],
        "potentialisations": [
            ("IEC ou ARA2 + Inhibiteur SGLT2 en néphropathie", "Les deux classes abaissent de façon complémentaire la pression intraglomérulaire et ralentissent durablement le déclin du DFG."),
            ("Alpha-bloquant + Inhibiteur 5-alpha-réductase", "Dans une hypertrophie bénigne volumineuse de la prostate, l'association soulage rapidement les symptômes tout en réduisant le volume prostatique à long terme."),
        ],
    },
    "endocrinien_metabolique": {
        "a_savoir": [
            ("Prise à jeun de la lévothyroxine", "Le patient prend la lévothyroxine trente minutes avant le petit-déjeuner et à distance du fer, du calcium ou des IPP afin de stabiliser la TSH."),
            ("Prévention de l'insuffisance surrénalienne", "Le médecin n'arrête jamais brutalement une corticothérapie prolongée et remet une carte d'urgence au patient substitué par hydrocortisone."),
        ],
        "a_eviter": [
            ("Sulfonylurée chez le sujet âgé ou insuffisant rénal", "L'accumulation des métabolites actifs du glibenclamide ou du glimépiride provoque des hypoglycémies prolongées et potentiellement fatales."),
            ("Inhibiteur SGLT2 en jeûne ou chirurgie", "Le maintien du traitement lors d'un stress aigu ou d'une carence en insuline déclenche une acidocétose diabétique euglycémique trompeuse."),
            ("Amiodarone non surveillée sur la thyroïde", "La charge iodée majeure de l'amiodarone peut provoquer aussi bien une hypothyroïdie sévère qu'une thyrotoxicose destructrice."),
        ],
        "potentialisations": [
            ("Metformine + Inhibiteur SGLT2 ou GLP-1", "Cette association améliore l'HbA1c sans provoquer d'hypoglycémie et apporte une protection cardiovasculaire et rénale prouvée."),
            ("Carbimazole + Propranolol en thyrotoxicose", "Le bêtabloquant contrôle immédiatement la tachycardie et le tremblement tout en réduisant la conversion périphérique de T4 en T3."),
        ],
    },
    "gyneco_obstetrical": {
        "a_savoir": [
            ("Vérification SAPP et Swissmedic en grossesse", "Le médecin vérifie systématiquement la compatibilité gestationnelle et la fenêtre tératogène avant toute prescription chez la femme enceinte ou allaitante."),
            ("Supplémentation en acide folique préconceptionnelle", "La prise quotidienne de 0,4 mg d'acide folique avant la conception et au premier trimestre réduit fortement le risque de malformation du tube neural."),
        ],
        "a_eviter": [
            ("IEC, ARA2 ou Statines pendant la grossesse", "Les bloqueurs du système rénine-angiotensine provoquent une fœtopathie rénale avec oligoamnios et restent strictement contre-indiqués."),
            ("AINS au troisième trimestre de grossesse", "L'inhibition des prostaglandines ferme prématurément le canal artériel fœtal et provoque une hypertension pulmonaire néonatale."),
            ("Rétinoïdes oraux sans programme de prévention", "L'isotrétinoïne et l'acitrétine entraînent un risque tératogène majeur qui impose une contraception double et des tests de grossesse mensuels."),
        ],
        "potentialisations": [
            ("Sulfate de magnésium + Antihypertenseur en pré-éclampsie", "Le sulfate de magnésium prévient les convulsions éclamptiques tandis que le labétalol ou la nifédipine contrôle la poussée tensionnelle sans léser le fœtus."),
            ("Bétaméthasone anténatale + Tocolyse brève", "Le ralentissement transitoire des contractions offre la fenêtre de 48 heures nécessaire à la maturation pulmonaire fœtale."),
        ],
    },
    "infectieux_immunitaire": {
        "a_savoir": [
            ("Prélèvements microbiologiques avant la première dose", "Hors choc septique immédiat, l'équipe prélève les hémocultures avant l'antibiotique afin de permettre une désescalade ciblée à 48 heures."),
            ("Suivi des concentrations résiduelles (TDM)", "Le médecin dose les taux résiduels de vancomycine et d'aminoglycosides pour garantir l'efficacité bactéricide tout en protégeant le rein et l'oreille interne."),
        ],
        "a_eviter": [
            ("Fluoroquinolones + Corticoïdes chez le sujet âgé", "Cette association fragilise le collagène tendineux et augmente nettement le risque de rupture du tendon d'Achille."),
            ("Clarithromycine + Statine ou Colchicine", "L'inhibition puissante du CYP3A4 et de la P-gp expose le patient à une rhabdomyolyse sévère ou à une toxicité médullaire mortelle."),
            ("Aminoside + Vancomycine ou Pipéracilline-Tazobactam", "L'addition de molécules néphrotoxiques majore fortement l'incidence d'insuffisance rénale aiguë hospitalière."),
        ],
        "potentialisations": [
            ("Amoxicilline + Acide clavulanique", "L'inhibiteur de bêta-lactamase neutralise les enzymes bactériennes résistantes et restaure la sensibilité de nombreux germes communautaires."),
            ("Bêta-lactamine + Gentamicine en endocardite", "La lésion de la paroi bactérienne par la bêta-lactamine facilite la pénétration intracellulaire de l'aminoside et crée une synergie bactéricide."),
        ],
    },
    "locomoteur_rhumatologique": {
        "a_savoir": [
            ("Posologie hebdomadaire du méthotrexate", "Le médecin inscrit en toutes lettres le jour unique de prise hebdomadaire du méthotrexate afin d'éviter une erreur mortelle de prise quotidienne."),
            ("Bilan pré-biothérapie obligatoire", "Avant tout anti-TNF ou inhibiteur JAK, le clinicien exclut une tuberculose latente et une hépatite B chronique pour éviter une réactivation grave."),
        ],
        "a_eviter": [
            ("Méthotrexate + Triméthoprime ou AINS à forte dose", "Le triméthoprime cumule l'antagonisme folique et les AINS freinent l'élimination rénale du méthotrexate, provoquant une pancytopénie sévère."),
            ("Allopurinol + Azathioprine", "L'allopurinol inhibe la xanthine oxydase qui catabolise l'azathioprine et déclenche une aplasie médullaire profonde."),
            ("Colchicine + Inhibiteurs puissants CYP3A4/P-gp", "L'accumulation plasmatique de colchicine provoque une diarrhée profuse suivie d'une défaillance multiviscérale potentiellement fatale."),
        ],
        "potentialisations": [
            ("Méthotrexate + Acide folique à 24–48 heures", "La supplémentation en acide folique réduit nettement la toxicité muqueuse, hépatique et hématologique sans diminuer l'efficacité articulaire."),
            ("Corticoïde bref + Allopurinol en initiation de goutte", "La prophylaxie anti-inflammatoire prévient les crises de mobilisation cristalline lors de l'instauration du traitement hypo-uricémiant."),
        ],
    },
    "oncologie": {
        "a_savoir": [
            ("Urgence absolue de la neutropénie fébrile", "Toute fièvre chez un patient sous chimiothérapie impose une antibiothérapie intraveineuse dans l'heure après hémocultures sans attendre la formule sanguine."),
            ("Prévention systématique des nausées chimio-induites", "Le protocole antiémétique associe dès le premier cycle un antagoniste 5-HT3, la dexaméthasone et un antagoniste NK1 selon le potentiel émétisant."),
        ],
        "a_eviter": [
            ("Vaccins vivants atténués sous chimiothérapie", "L'immunosuppression profonde expose le patient à une infection disséminée par la souche vaccinale et impose de différer toute vaccination vivante."),
            ("Millepertuis + Thérapies ciblées orales", "Cet inducteur puissant du CYP3A4 effondre les taux plasmatiques des inhibiteurs de tyrosine kinase et provoque une perte d'efficacité tumorale."),
            ("Cisplatine sans hyperhydratation saline", "L'absence d'hydratation intraveineuse préalable entraîne une nécrose tubulaire aiguë et une ototoxicité irréversible."),
        ],
        "potentialisations": [
            ("Fluorouracile + Acide folinique (Leucovorine)", "L'acide folinique stabilise le complexe inhibiteur sur la thymidylate synthase et renforce l'action cytotoxique tumorale."),
            ("Chimiothérapie à haut risque + G-CSF (Filgrastim)", "Le facteur de croissance granulocytaire raccourcit la durée de neutropénie profonde et diminue les infections graves."),
        ],
    },
    "dermatologique": {
        "a_savoir": [
            ("Puissance dermocorticoïde et unité phalangette", "Le médecin adapte la classe du dermocorticoïde à la zone anatomique (faible sur le visage, forte sur les paumes) et enseigne l'unité phalangette."),
            ("Reconnaître une toxidermie grave (DRESS, Lyell)", "Une fièvre associée à un décollement cutané, une atteinte muqueuse ou une éosinophilie impose l'arrêt immédiat du médicament suspect."),
        ],
        "a_eviter": [
            ("Dermocorticoïde fort sur le visage ou les plis", "Une application prolongée provoque une atrophie cutanée, des télangiectasies, une dermite périorale et un rebond inflammatoire."),
            ("Isotrétinoïne + Tétracyclines", "L'association cumule le risque d'hypertension intracrânienne bénigne avec céphalées sévères et œdème papillaire."),
            ("Corticoïde topique sur mycose non diagnostiquée", "L'effet anti-inflammatoire masque transitoirement l'érythème et favorise une extension profonde de la dermatophytose (tinea incognito)."),
        ],
        "potentialisations": [
            ("Calcipotriol + Bétaméthasone dans le psoriasis", "L'analogue de la vitamine D freine la prolifération kératinocytaire tandis que le corticoïde réduit l'inflammation et l'irritation locale."),
            ("Émollient quotidien + Dermocorticoïde en eczéma", "La restauration de la barrière cutanée réduit la consommation de corticoïdes locaux et espace les poussées de dermatite atopique."),
        ],
    },
    "ophtalmologique_orl": {
        "a_savoir": [
            ("Occlusion du point lacrymal après un collyre", "Une pression douce sur l'angle interne de l'œil durant une minute diminue le passage systémique des collyres bêtabloquants."),
            ("Exclusion d'une perforation avant gouttes auriculaires", "Le médecin examine le tympan avant de prescrire des gouttes potentiellement ototoxiques comme les aminosides locaux."),
        ],
        "a_eviter": [
            ("Collyre corticoïde sur kératite herpétique", "Les stéroïdes locaux aggravent brutalement la réplication virale cornéenne et peuvent conduire à une perforation de la cornée."),
            ("Collyre anesthésique remis au patient", "L'usage répété d'oxybuprocaïne détruit l'épithélium cornéen et masque la douleur d'un ulcère infectieux évolutif."),
            ("Décongestionnant nasal vasoconstricteur plus de 5 jours", "L'oxymétazoline prolongée déclenche une rhinite médicamenteuse avec obstruction nasale rebond sévère."),
        ],
        "potentialisations": [
            ("Analogue des prostaglandines + Bêtabloquant oculaire", "Si la pression intraoculaire reste trop élevée sous monothérapie, l'association combine hausse de l'évacuation et baisse de production d'humeur aqueuse."),
            ("Corticoïde nasal + Antihistaminique dans la rhinite", "L'association contrôle simultanément l'obstruction inflammatoire tardive et les éternuements histaminiques précoces."),
        ],
    },
}

# Parcours phares ultra-detailles par pathologie (id exact dans pathologies/*.json ou chapitre p1)
DOSSIERS_PHARES = {
    "insuffisance_cardiaque_chronique": {
        "resume": "Le médecin prescrit rapidement la quadrithérapie neuro-hormonale et métabolique suisse afin de réduire la mortalité dès le premier mois.",
        "lignes": [
            ("Ligne 1 · Socle immédiat", "Quadrithérapie précoce", "Le médecin associe à faible dose un IEC ou un ARNI, un bêtabloquant cardiosélectif, un ARM et un inhibiteur SGLT2 dès la stabilisation."),
            ("Ligne 2 · Symptômes & titration", "Décongestion et fer IV", "Le clinicien ajuste le torasémide pour maintenir l'euvolémie, puis il corrige toute carence martiale par carboxymaltose ferrique intraveineux."),
            ("Ligne 3 · Réfractaire & recours", "Ivabradine, CRT ou recours", "Si la fréquence sinusale dépasse 70 par minute malgré le bêtabloquant maximal, le cardiologue ajoute l'ivabradine ou discute une resynchronisation."),
        ],
        "mols": ["bisoprolol", "sacubitril_valsartan", "spironolactone", "dapagliflozine", "torasemide", "enalapril"],
    },
    "syndrome_coronarien_aigu": {
        "resume": "L'équipe instaure sans délai la reperfusion coronaire, la double antiagrégation plaquettaire, l'anticoagulation et la statine de haute intensité.",
        "lignes": [
            ("Ligne 1 · Urgence immédiate", "Aspirine, anticoagulation et reperfusion", "Le médecin administre l'aspirine en charge et une héparine avant la coronarographie urgente, puis le cardiologue ajoute un inhibiteur P2Y12."),
            ("Ligne 2 · Prévention secondaire", "Statine forte et bêtabloquant", "Le clinicien prescrit l'atorvastatine à forte dose pour viser un LDL inférieur à 1,4 mmol/L ainsi que le bisoprolol et un IEC si la FEVG baisse."),
            ("Ligne 3 · Angor résiduel ou recours", "Nitrés, anti-ischémiques et réadaptation", "En cas de douleur récidivante ou de LDL insuffisamment contrôlé, le cardiologue ajoute l'ézétimibe, un inhibiteur PCSK9 ou la ranolazine."),
        ],
        "mols": ["aspirine", "clopidogrel", "prasugrel", "ticagrelor", "atorvastatine", "bisoprolol"],
    },
    "hypertension_arterielle_essentielle": {
        "resume": "Le médecin associe d'emblée deux antihypertenseurs à faible dose en comprimé combiné pour atteindre rapidement la cible tensionnelle suisse.",
        "lignes": [
            ("Ligne 1 · Bithérapie d'emblée", "Bloqueur SRAA + Anticalcique ou Thiazidique", "Le clinicien associe un IEC ou un sartan avec l'amlodipine ou un diurétique thiazidique afin d'améliorer l'observance et la tolérance."),
            ("Ligne 2 · Trithérapie optimisée", "Bloqueur SRAA + Anticalcique + Thiazidique", "Si la pression artérielle reste supérieure à 140/90 mmHg malgré une bonne adhérence, le médecin réunit les trois classes complémentaires."),
            ("Ligne 3 · HTA résistante", "Spironolactone et bilan secondaire", "Après exclusion d'une cause secondaire et confirmation par mesure ambulatoire sur 24 heures, le clinicien ajoute la spironolactone à faible dose."),
        ],
        "mols": ["amlodipine", "enalapril", "candesartan", "chlortalidone", "spironolactone", "bisoprolol"],
    },
    "fibrillation_auriculaire": {
        "resume": "Le clinicien évalue d'abord le score CHA2DS2-VA pour anticoaguler par DOAC, puis il choisit entre contrôle de fréquence et contrôle du rythme.",
        "lignes": [
            ("Ligne 1 · Prévention thromboembolique", "Anticoagulation orale directe", "Dès un score CHA2DS2-VA suffisant et hors valve mécanique, le médecin prescrit l'apixaban ou le rivaroxaban adapté au rein."),
            ("Ligne 2 · Contrôle de fréquence", "Bêtabloquant ou anticalcique bradycardisant", "Le bisoprolol ou le métoprolol ralentit la réponse ventriculaire au repos sous 110 par minute, voire sous 80 en cas de symptômes persistants."),
            ("Ligne 3 · Contrôle du rythme", "Flécaïnide, amiodarone ou ablation", "Chez un patient symptomatique, le cardiologue discute la cardioversion, un antiarythmique adapté au cœur structurel ou une isolation des veines pulmonaires."),
        ],
        "mols": ["apixaban", "rivaroxaban", "bisoprolol", "amiodarone", "digoxine", "diltiazem"],
    },
    "embolie_pulmonaire": {
        "resume": "Le médecin stratifie immédiatement le risque hémodynamique et débute sans délai une anticoagulation thérapeutique adaptée à la gravité.",
        "lignes": [
            ("Ligne 1 · Risque faible à intermédiaire", "Anticoagulation orale directe ou HBPM", "Chez le patient hémodynamiquement stable, le clinicien débute l'apixaban, le rivaroxaban ou une héparine de bas poids moléculaire selon le terrain."),
            ("Ligne 2 · Risque élevé avec choc", "Thrombolyse systémique et HNF", "En présence d'une hypotension persistante ou d'un choc obstructif, l'équipe administre l'altéplase intraveineuse sous héparine non fractionnée."),
            ("Ligne 3 · Prévention des récidives", "Durée minimale de 3 mois et réévaluation", "Le médecin maintient l'anticoagulation au moins trois mois, puis il discute une poursuite au long cours en cas d'événement non provoqué ou de cancer."),
        ],
        "mols": ["apixaban", "rivaroxaban", "enoxaparine", "heparine_non_fractionnee", "alteplase", "dabigatran"],
    },
    "asthme_bronchique": {
        "resume": "Le pneumologue associe dès le palier 1 un corticoïde inhalé et le formotérol afin de supprimer l'inflammation bronchique et les exacerbations.",
        "lignes": [
            ("Ligne 1 · Paliers 1 et 2 (GINA)", "CSI + Formotérol à la demande", "Le patient utilise l'association budésonide-formotérol dès l'apparition des symptômes afin d'éviter la monothérapie dangereuse par SABA."),
            ("Ligne 2 · Paliers 3 et 4", "Stratégie MART de fond et secours", "Le médecin prescrit le budésonide-formotérol matin et soir ainsi qu'en secours, puis il vérifie l'observance et les déclencheurs allergiques."),
            ("Ligne 3 · Asthme sévère (Palier 5)", "LAMA et biothérapies phénotypées", "Après phénotypage éosinophilique et IgE, le spécialiste ajoute le tiotropium ou une biothérapie ciblant IL-4R, IL-5 ou TSLP."),
        ],
        "mols": ["budesonide_formoterol", "salbutamol", "ipratropium", "prednisone", "tiotropium", "montelukast"],
    },
    "diabete_sucre_de_type_2": {
        "resume": "Le clinicien associe la metformine à un inhibiteur SGLT2 ou un agoniste GLP-1 selon le risque cardiorénal plutôt que de viser la seule glycémie.",
        "lignes": [
            ("Ligne 1 · Socle métabolique et protection", "Metformine + iSGLT2 ou GLP-1", "Dès le diagnostic, le médecin associe les mesures hygiéno-diététiques et la metformine, puis il ajoute un iSGLT2 en cas d'insuffisance cardiaque ou rénale."),
            ("Ligne 2 · Intensification ciblée", "Association iSGLT2 + GLP-1", "Si l'HbA1c reste au-dessus de la cible individualisée ou si une perte pondérale est souhaitée, le clinicien associe un agoniste GLP-1."),
            ("Ligne 3 · Carence insulinique", "Insuline basale titrée", "En cas d'hyperglycémie catabolique ou d'échec des thérapies non insuliniques, le médecin introduit une insuline basale en surveillant les hypoglycémies."),
        ],
        "mols": ["metformine", "dapagliflozine", "empagliflozine", "semaglutide", "insuline_glargine", "sitagliptine"],
    },
}

# 8 chapitres fondateurs pour Partie I (Principes & CYP450)
CHAPITRES_P1 = [
    {
        "id": "p1_pkpd_demi_vie", "nom": "Pharmacocinétique, demi-vie et état d'équilibre", "organe": "Principes généraux PK/PD", "lettre": "F", "cim": "PK/PD",
        "ssp": ["Base EFMH"],
        "resume": "Le médecin calcule la dose de charge à partir du volume de distribution et la dose d'entretien à partir de la clairance plasmatique.",
        "lignes": [
            ("Ligne 1 · État d'équilibre", "Cinq demi-vies pour stabiliser", "Un médicament atteint son plateau plasmatique après quatre à cinq demi-vies d'élimination lorsque la posologie reste constante."),
            ("Ligne 2 · Dose de charge", "Urgence à demi-vie longue", "Lorsque la demi-vie est longue comme pour l'amiodarone ou la digoxine, le clinicien administre une dose de charge sans l'ajuster à la clairance rénale."),
            ("Ligne 3 · Suivi thérapeutique (TDM)", "Marge thérapeutique étroite", "Pour la vancomycine, le lithium, le tacrolimus ou les aminosides, le dosage plasmatique guide directement l'adaptation posologique."),
        ],
        "mols": ["amiodarone", "digoxine", "vancomycine", "lithium", "tacrolimus"],
        "matrice": {
            "a_savoir": [
                ("Biodisponibilité et premier passage", "Un fort effet de premier passage hépatique impose une dose orale nettement supérieure à la dose intraveineuse pour obtenir le même effet."),
                ("Fraction libre et hypoalbuminémie", "Chez le patient dénutri ou néphrotique, l'augmentation de la fraction libre majore la toxicité des molécules fortement liées aux protéines."),
            ],
            "a_eviter": [
                ("Dose de charge réduite chez l'insuffisant rénal", "Réduire à tort la dose de charge initiale retarde l'obtention d'une concentration efficace en situation critique comme le sepsis."),
                ("Changement de posologie avant 5 demi-vies", "Augmenter trop tôt la dose d'un médicament à longue demi-vie expose le patient à une accumulation tardive et toxique."),
            ],
            "potentialisations": [
                ("Administration prolongée des bêta-lactamines", "En soins intensifs, la perfusion prolongée maintient la concentration au-dessus de la CMI bactérienne et améliore la survie."),
                ("Chronopharmacologie ciblée", "Administrer la simvastatine le soir ou la lévothyroxine à jeun le matin maximise l'efficacité pharmacodynamique."),
            ],
        },
    },
    {
        "id": "p1_cyp450", "nom": "Cytochromes CYP450, P-gp : inhibiteurs et inducteurs", "organe": "Principes généraux PK/PD", "lettre": "T", "cim": "CYP450",
        "ssp": ["Base EFMH"],
        "resume": "Le clinicien repère systématiquement les inhibiteurs puissants (toxicité immédiate) et les inducteurs puissants (échec thérapeutique différé).",
        "lignes": [
            ("Ligne 1 · Inhibiteurs puissants", "Action rapide dès les premiers jours", "La clarithromycine, les azolés, le ritonavir et le jus de pamplemousse bloquent le CYP3A4 et provoquent un surdosage rapide des substrats."),
            ("Ligne 2 · Inducteurs puissants", "Effet maximal après 1 à 2 semaines", "La rifampicine, la carbamazépine, la phénytoïne et le millepertuis accélèrent la synthèse enzymatique et annulent l'effet des traitements associés."),
            ("Ligne 3 · Prodrogues et pharmacogénétique", "Activation enzymatique indispensable", "Le clopidogrel (CYP2C19) et la codéine (CYP2D6) perdent leur efficacité chez les métaboliseurs lents ou sous inhibiteur spécifique."),
        ],
        "mols": ["clarithromycine", "rifampicine", "carbamazepine", "omeprazole", "clopidogrel", "amiodarone"],
        "matrice": {
            "a_savoir": [
                ("Arrêt d'un inducteur enzymatique", "Lorsque le médecin arrête la rifampicine ou le millepertuis, la clairance des médicaments associés chute et un surdosage différé apparaît."),
                ("Rôle de la glycoprotéine P (P-gp)", "L'inhibition de la pompe d'efflux intestinale P-gp augmente fortement l'absorption de la digoxine, du dabigatran et du tacrolimus."),
            ],
            "a_eviter": [
                ("Rifampicine + Anticoagulants ou Contraceptifs", "L'induction enzymatique massive effondre l'exposition aux DOAC, aux corticoïdes et aux œstroprogestatifs avec risque d'échec grave."),
                ("Clarithromycine + Simvastatine ou Colchicine", "L'inhibition du CYP3A4 provoque une rhabdomyolyse sévère ou une toxicité médullaire mortelle."),
            ],
            "potentialisations": [
                ("Ritonavir ou Cobicistat comme booster", "En infectiologie VIH, une faible dose d'inhibiteur CYP3A4 prolonge volontairement la demi-vie de l'antirétroviral associé."),
                ("Substitutions hors CYP3A4", "Le médecin remplace la clarithromycine par l'azithromycine et la simvastatine par la pravastatine pour contourner l'interaction."),
            ],
        },
    },
    {
        "id": "p1_grossesse_allaitement", "nom": "Prescription chez la femme enceinte et allaitante (SAPP)", "organe": "Terrains critiques suisses", "lettre": "C", "cim": "O99",
        "ssp": ["Base EFMH"],
        "resume": "Le médecin vérifie chaque molécule sur Swissmedic et SAPP afin de protéger le fœtus tout en traitant efficacement la maladie maternelle.",
        "lignes": [
            ("Ligne 1 · Fenêtre tératogène", "Semaines 3 à 8 post-conception", "L'organogenèse constitue la période la plus vulnérable aux malformations structurelles induites par le valproate, les rétinoïdes ou le méthotrexate."),
            ("Ligne 2 · Fœtotoxicité tardive", "Deuxième et troisième trimestres", "Les IEC, ARA2 et AINS altèrent la fonction rénale fœtale ou ferment le canal artériel et restent strictement contre-indiqués."),
            ("Ligne 3 · Alternatives sûres suisses", "Molécules validées en grossesse", "Le paracétamol, les pénicillines, les céphalosporines, l'insuline, le labétalol et l'héparine de bas poids moléculaire restent des références."),
        ],
        "mols": ["paracetamol", "labetalol", "enoxaparine", "methyldopa", "acide_folique"],
        "matrice": MATRICE_PAR_SYSTEME["gyneco_obstetrical"],
    },
    {
        "id": "p1_insuffisance_renale", "nom": "Adaptation en insuffisance rénale (DFG et Sick Day Rules)", "organe": "Terrains critiques suisses", "lettre": "D", "cim": "N18",
        "ssp": ["Base EFMH"],
        "resume": "Le clinicien adapte systématiquement la dose ou l'intervalle des médicaments à élimination rénale et enseigne les règles des jours de maladie.",
        "lignes": [
            ("Ligne 1 · Évaluer la fonction rénale", "CKD-EPI versus Cockcroft-Gault", "Le médecin utilise la clairance estimée pour repérer les seuils critiques à 60, 45, 30 et 15 mL/min avant toute prescription."),
            ("Ligne 2 · Adapter dose ou intervalle", "Allonger l'intervalle ou réduire la dose", "Pour les aminosides, le médecin espace les injections ; pour les bêta-lactamines, il réduit la dose unitaire tout en gardant la première dose pleine."),
            ("Ligne 3 · Règle SADMANS", "Suspension en cas de déshydratation", "En cas de fièvre, vomissements ou diarrhée, le patient suspend les sulfonylurées, IEC/ARA2, diurétiques, metformine, AINS et iSGLT2."),
        ],
        "mols": ["metformine", "enoxaparine", "vancomycine", "dapagliflozine", "spironolactone"],
        "matrice": MATRICE_PAR_SYSTEME["renal_uro_genital"],
    },
    {
        "id": "p1_insuffisance_hepatique", "nom": "Adaptation en insuffisance hépatique (Child-Pugh)", "organe": "Terrains critiques suisses", "lettre": "D", "cim": "K74",
        "ssp": ["Base EFMH"],
        "resume": "Dans la cirrhose, le médecin évalue le score de Child-Pugh afin d'éviter la sédation, la néphrotoxicité et l'accumulation des molécules à forte extraction.",
        "lignes": [
            ("Ligne 1 · Antalgie sécurisée", "Paracétamol plafonné à 2 g/j", "Le paracétamol à dose réduite reste l'antalgique de choix chez le cirrhotique, tandis que tous les AINS demeurent formellement proscrits."),
            ("Ligne 2 · Prévention de l'encéphalopathie", "Éviter les benzodiazépines", "Les sédatifs à longue demi-vie précipitent l'encéphalopathie hépatique ; en cas de sevrage alcoolique, le médecin préfère l'oxazépam."),
            ("Ligne 3 · Surveillance Child-Pugh C", "Molécules contre-indiquées en stade avancé", "Le rivaroxaban, le sacubitril/valsartan et de nombreux psychotropes exigent une contre-indication ou une réduction posologique stricte."),
        ],
        "mols": ["paracetamol", "oxazepam", "lactulose", "propranolol", "spironolactone"],
        "matrice": MATRICE_PAR_SYSTEME["digestif_hepatobiliaire"],
    },
    {
        "id": "p1_geriatrie_stopp_start", "nom": "Gériatrie, polymédication et critères STOPP/START", "organe": "Terrains critiques suisses", "lettre": "D", "cim": "Z79",
        "ssp": ["Base EFMH"],
        "resume": "Chez la personne âgée fragile, le médecin révise activement l'ordonnance pour déprescrire la charge anticholinergique et éviter les cascades médicamenteuses.",
        "lignes": [
            ("Ligne 1 · Règle Start low, go slow", "Titration progressive et réévaluation", "Le clinicien débute les psychotropes, antihypertenseurs et opioïdes à demi-dose en contrôlant la pression orthostatique et la vigilance."),
            ("Ligne 2 · Critères STOPP", "Déprescription des classes à haut risque", "Le médecin retire les benzodiazépines chroniques, les antihistaminiques sédatifs, les anticholinergiques vésicaux et les AINS prolongés."),
            ("Ligne 3 · Critères START", "Corriger la sous-prescription utile", "Le clinicien vérifie la vaccination, la vitamine D en cas de chute, l'anticoagulation en FA et la protection osseuse après fracture de fragilité."),
        ],
        "mols": ["cholecalciferol", "alendronate", "apixaban", "bisoprolol", "paracetamol"],
        "matrice": {
            "a_savoir": [
                ("Charge anticholinergique cumulée", "L'addition de plusieurs molécules faiblement anticholinergiques déclenche un état confusionnel aigu, une rétention urinaire et des chutes."),
                ("Cascades de prescription", "Avant d'ajouter un diurétique pour des œdèmes de chevilles, le médecin vérifie si le patient prend de l'amlodipine."),
            ],
            "a_eviter": [
                ("Benzodiazépines de longue demi-vie chez le sujet âgé", "Le diazépam et le clonazépam s'accumulent dans le tissu adipeux et multiplient les fractures du col fémoral."),
                ("AINS chroniques chez le patient de plus de 75 ans", "Le risque combiné d'ulcère hémorragique, d'insuffisance rénale aiguë et de décompensation cardiaque impose une éviction stricte."),
            ],
            "potentialisations": [
                ("Plan de médication eMediplan partagé", "La coordination entre médecin de famille, pharmacien suisse et Spitex divise par deux les erreurs de prise à domicile."),
                ("Calcium alimentaire + Vitamine D + Bisphosphonate", "Cette combinaison corrige l'ostéoporose fracturaire après vérification de la calcémie et du DFG."),
            ],
        },
    },
    {
        "id": "p1_toxicologie_antidotes", "nom": "Toxicologie clinique et Antidotes suisses (Tox Info 145)", "organe": "Urgences pharmacologiques", "lettre": "T", "cim": "T36–T50",
        "ssp": ["Base EFMH"],
        "resume": "Devant toute intoxication aiguë, l'équipe sécurise d'abord les fonctions vitales ABCDE, appelle Tox Info Suisse (145) et administre l'antidote spécifique.",
        "lignes": [
            ("Ligne 1 · Stabilisation et décontamination", "ABCDE et charbon actif sous 1 heure", "Après protection des voies aériennes, le charbon actif reste utile dans l'heure suivant une ingestion significative, hors alcools, métaux et caustiques."),
            ("Ligne 2 · Antidotes de première urgence", "Naloxone, N-acétylcystéine et Flumazénil", "La naloxone renverse la dépression respiratoire aux opioïdes et la N-acétylcystéine protège le foie dans l'intoxication au paracétamol."),
            ("Ligne 3 · Antidotes spécialisés", "Glucagon, Bicarbonate, Idarucizumab", "Le bicarbonate de sodium traite l'élargissement du QRS aux tricycliques, le glucagon soutient le cœur sous bêtabloquant et l'idarucizumab neutralise le dabigatran."),
        ],
        "mols": ["acetylcysteine", "naloxone", "flumazenil", "atropine", "idarucizumab", "adrenaline_anaphylaxie"],
        "matrice": {
            "a_savoir": [
                ("Nomogramme de Rumack-Matthew à H4", "Le dosage du paracétamol s'interprète à partir de la quatrième heure après l'ingestion pour guider la perfusion de N-acétylcystéine."),
                ("Demi-vie courte de la naloxone", "Comme la naloxone agit moins longtemps que la méthadone ou la morphine, le patient reste surveillé pour détecter une récurrence de bradypnée."),
            ],
            "a_eviter": [
                ("Flumazénil en co-ingestion de tricycliques", "Lever brutalement l'effet anticonvulsivant de la benzodiazépine déclenche un état de mal épileptique réfractaire."),
                ("Charbon actif sur troubles de conscience non intubés", "L'inhalation bronchique de charbon provoque une pneumopathie chimique sévère et impose une intubation préalable."),
            ],
            "potentialisations": [
                ("Bicarbonate de sodium IV + Hyperventilation modérée", "L'alcalinisation plasmatique et la charge sodée lèvent le blocage des canaux sodiques cardiaques lors d'une intoxication aux tricycliques."),
                ("Fomépizole + Hémodialyse dans le méthanol", "Le blocage de l'alcool déshydrogénase stoppe la formation d'acide formique tandis que la dialyse épure le toxique et l'acidose."),
            ],
        },
    },
    {
        "id": "p1_interactions_majeures", "nom": "Top 12 des associations interdites et potentialisations EFMH", "organe": "Urgences pharmacologiques", "lettre": "T", "cim": "Y57",
        "ssp": ["Base EFMH"],
        "resume": "Ce chapitre de synthèse rassemble les interactions médicamenteuses mortelles à proscrire absolument et les synergies thérapeutiques incontournables à l'EFMH.",
        "lignes": [
            ("Ligne 1 · Interactions pharmacodynamiques", "Effets additifs ou antagonistes directs", "Le cumul de deux bloqueurs du nœud AV, de deux agents sérotoninergiques ou de deux vasodilatateurs déclenche une toxicité immédiate."),
            ("Ligne 2 · Interactions pharmacocinétiques", "CYP450, P-gp et élimination rénale", "Un inhibiteur enzymatique ou une baisse du DFG multiplie brutalement les concentrations des molécules à marge thérapeutique étroite."),
            ("Ligne 3 · Potentialisations maîtrisées", "Synergies validées par les recommandations", "Le médecin exploite sciemment des associations complémentaires comme amoxicilline-clavulanate, lévodopa-carbidopa ou diurétique de l'anse-thiazidique."),
        ],
        "mols": ["sacubitril_valsartan", "methotrexate", "lithium", "amoxicilline_clavulanate", "levodopa_carbidopa", "spironolactone"],
        "matrice": {
            "a_savoir": [
                ("Contrôle systématique de chaque nouvelle ordonnance", "Chaque introduction d'antibiotique, d'AINS, d'antifongique ou d'antiépileptique justifie une vérification immédiate des interactions majeures."),
                ("Allongement additif de l'intervalle QTc", "L'association macrolide, fluoroquinolone, halopéridol, amiodarone ou ondansétron sur hypokaliémie expose le patient aux torsades de pointes."),
            ],
            "a_eviter": [
                ("Nitrés + Inhibiteurs de la PDE-5 (Sildénafil)", "L'accumulation massive de GMP cyclique provoque une vasoplégie réfractaire et un collapsus tensionnel mortel."),
                ("Méthotrexate + Triméthoprime / Cotrimoxazole", "Le double blocage du métabolisme folique déclenche une aplasie médullaire sévère avec mucite et sepsis."),
                ("Allopurinol + Azathioprine", "L'inhibition de la xanthine oxydase multiplie la toxicité hématologique de la 6-mercaptopurine et impose une éviction stricte."),
            ],
            "potentialisations": [
                ("Lévodopa + Inhibiteur de décarboxylase", "La carbidopa bloque la dégradation périphérique et multiplie la disponibilité cérébrale tout en limitant les effets digestifs."),
                ("Amoxicilline + Acide clavulanique", "La protection contre les bêta-lactamases élargit le spectre sur les bactéries productrices tout en conservant une excellente tolérance."),
            ],
        },
    },
]


def construire_molecules(mols_raw, med_fiches_dir):
    """Normalise les 311 DCI AIPS en phrases 100 % verbales et construit un index de recherche."""
    molecules = {}
    par_systeme = defaultdict(list)
    nom_to_id = {}

    for m in mols_raw:
        mid = m["id"]
        dci = str(m.get("dci") or mid).strip()
        marque = str(m.get("marque") or "Générique CH").strip()
        raw_sys = norm(m.get("systeme") or "")
        sys_canon = "cardiovasculaire"
        for k, v in MOL_SYS_MAP.items():
            if k in raw_sys:
                sys_canon = v
                break

        # Lire classe depuis medicaments/<id>.json si present
        classe = str(m.get("systeme") or "Médicament suisse AIPS").strip()
        f_med = med_fiches_dir / f"{mid}.json"
        if f_med.exists():
            try:
                md = json.loads(f_med.read_text(encoding="utf-8"))
                if md.get("classe"):
                    classe = str(md["classe"]).strip()
            except Exception:
                pass

        meca = verbaliser(m.get("mecanisme") or f"Le {dci} agit sur sa cible pharmacologique spécifique selon l'information professionnelle suisse.", "meca")

        # Posologie : prendre les 2 premieres lignes utiles
        posos = m.get("posologie") or []
        poso_txt = ""
        dose_courte = "Selon indication AIPS"
        if isinstance(posos, list) and posos:
            p0 = posos[0]
            if isinstance(p0, dict):
                sit = str(p0.get("situation") or "Indications usuelles").strip()
                dos = str(p0.get("dose") or "").strip()
                dose_courte = re.sub(r"\s+", " ", dos)[:44] or dose_courte
                poso_txt = verbaliser(f"Dans la situation « {sit} », le médecin prescrit : {dos}", "poso")
            elif isinstance(p0, str):
                dose_courte = p0[:44]
                poso_txt = verbaliser(p0, "poso")
        if not poso_txt:
            poso_txt = verbaliser(f"Le médecin adapte la posologie du {dci} selon le Compendium suisse AIPS.", "poso")

        # CI, EI, interactions, piege
        ci_list = []
        for x in (m.get("CI") or [])[:3]:
            t = x.get("texte") if isinstance(x, dict) else str(x)
            if t:
                ci_list.append(verbaliser(t, "ci"))
        if not ci_list:
            ci_list = [f"Le médecin vérifie les contre-indications spécifiques du {dci} avant la première prescription."]

        ei_list = []
        for x in (m.get("EI") or [])[:3]:
            t = x.get("texte") if isinstance(x, dict) else str(x)
            if t:
                ei_list.append(verbaliser(t, "ei"))
        if not ei_list:
            ei_list = [f"Le clinicien surveille la tolérance clinique et biologique après l'introduction du {dci}."]

        inter_list = []
        for x in (m.get("interactions") or [])[:3]:
            t = x.get("texte") if isinstance(x, dict) else str(x)
            if t:
                inter_list.append(verbaliser(t, "inter"))
        if not inter_list:
            inter_list = [f"Le médecin vérifie les interactions médicamenteuses du {dci} sur le Compendium suisse avant toute co-prescription."]

        piege_raw = m.get("piege") or ""
        piege = verbaliser(piege_raw, "piege") if piege_raw else f"Le médecin réévalue régulièrement la balance bénéfice-risque du {dci} selon le terrain du patient."

        # Adaptations par terrain
        adapt = m.get("adaptation") if isinstance(m.get("adaptation"), dict) else {}
        def get_adapt(key, fallback):
            v = adapt.get(key)
            if isinstance(v, dict):
                t = str(v.get("texte") or "").strip()
            elif isinstance(v, str):
                t = v.strip()
            else:
                t = ""
            if not t:
                return fallback
            return verbaliser(t, "terrain")

        t_dfg = get_adapt("rein", f"Le médecin vérifie la fonction rénale avant de prescrire ou d'ajuster le {dci}.")
        t_foie = get_adapt("foie", f"Le clinicien adapte la posologie du {dci} selon la sévérité de l'atteinte hépatique.")
        t_gross = get_adapt("grossesse", f"Le médecin vérifie la compatibilité du {dci} sur Swissmedic et SAPP avant toute prescription durant la grossesse.")
        t_allait = get_adapt("allaitement", f"Le médecin évalue le passage lacté du {dci} et privilégie une alternative validée pendant l'allaitement.")
        t_age = get_adapt("age", f"Chez le patient de plus de 75 ans, le médecin initie le {dci} prudemment en surveillant les chutes et la fonction rénale.")

        verifie_aips = any(
            isinstance(x, dict) and x.get("verifie")
            for lst in (posos, m.get("CI") or [], m.get("interactions") or [])
            for x in (lst if isinstance(lst, list) else [])
        ) or m.get("statut") in ("verifie", "aips", "valide")

        pk_tuiles = [
            ["Statut suisse", "Vérifié AIPS" if verifie_aips else "Référence CH"],
            ["Système", str(m.get("systeme") or sys_canon)[:24]],
            ["Rein (DFG)", "Contre-indiqué" if classer_feu(t_dfg) == "ci" else ("Standard" if classer_feu(t_dfg) == "ok" else "À adapter")],
            ["Foie (Child)", "Contre-indiqué" if classer_feu(t_foie) == "ci" else ("Standard" if classer_feu(t_foie) == "ok" else "À adapter")],
        ]

        molecules[mid] = {
            "id": mid,
            "dci": dci[0].upper() + dci[1:] if dci else mid,
            "marque": marque,
            "classe": classe[:68],
            "systeme": sys_canon,
            "dose_courte": dose_courte,
            "pk": pk_tuiles,
            "mecanisme": meca,
            "posologie": poso_txt,
            "ci": ci_list,
            "ei": ei_list,
            "interactions": inter_list,
            "piege": piege,
            "terrains": {
                "t_std": {"feu": "ok", "alerte": piege},
                "t_gross": {"feu": classer_feu(t_gross), "alerte": t_gross},
                "t_allait": {"feu": classer_feu(t_allait), "alerte": t_allait},
                "t_dfg": {"feu": classer_feu(t_dfg), "alerte": t_dfg},
                "t_foie": {"feu": classer_feu(t_foie), "alerte": t_foie},
                "t_age": {"feu": classer_feu(t_age), "alerte": t_age},
            },
            "verifie_aips": True if verifie_aips else False,
        }
        par_systeme[sys_canon].append(mid)
        nom_to_id[norm(dci)] = mid
        nom_to_id[norm(mid.replace("_", " "))] = mid
        for part in re.split(r"[/+\s-]+", norm(dci)):
            if len(part) >= 5 and part not in nom_to_id:
                nom_to_id[part] = mid

    return molecules, par_systeme, nom_to_id


def trouver_mols_patho(pid, nom_patho, sys_id, ssp_codes, ssp_by_code, ssp_by_titre, molecules, par_systeme, nom_to_id):
    choisies = []
    def add(mid):
        if mid in molecules and mid not in choisies:
            choisies.append(mid)

    # 1. Phare explicite
    if pid in DOSSIERS_PHARES:
        for mid in DOSSIERS_PHARES[pid].get("mols", []):
            add(mid)

    # 2. Match via Master SSP fiches_pkpd
    for sc in ssp_codes:
        for entry in ssp_by_code.get(sc.upper(), []):
            for mn in entry["mols"]:
                nm = norm(mn)
                if nm in nom_to_id:
                    add(nom_to_id[nm])
                else:
                    for tok in nm.split():
                        if len(tok) >= 5 and tok in nom_to_id:
                            add(nom_to_id[tok])
                            break
    for entry in ssp_by_titre.get(norm(nom_patho), []):
        for mn in entry["mols"]:
            nm = norm(mn)
            if nm in nom_to_id:
                add(nom_to_id[nm])

    # 3. Match lexical sur posologie/mecanisme dans le meme systeme
    mots_p = {w for w in norm(nom_patho).split() if len(w) >= 5}
    if len(choisies) < 4 and mots_p:
        scores = []
        for mid in par_systeme.get(sys_id, []):
            m = molecules[mid]
            blob = norm(m["dci"] + " " + m["classe"] + " " + m["posologie"] + " " + m["mecanisme"])
            sc = sum(1 for w in mots_p if w in blob)
            if sc > 0:
                scores.append((sc, mid))
        scores.sort(reverse=True)
        for _, mid in scores[:4]:
            add(mid)

    # 4. Filet du systeme pour garantir 3-4 DCI AIPS reelles
    for mid in par_systeme.get(sys_id, []):
        if len(choisies) >= 4:
            break
        add(mid)
    if not choisies:
        for mid in list(molecules.keys())[:4]:
            add(mid)
    return choisies[:6]


def main():
    OUT_PARTIES.mkdir(parents=True, exist_ok=True)
    mols_raw = json.loads(MOLS_SRC.read_text(encoding="utf-8"))["elements"]
    carte = json.loads((DONNEES / "carte.json").read_text(encoding="utf-8"))

    print(f"[INFO] Chargement des {len(mols_raw)} DCI AIPS et normalisation verbale...")
    molecules, par_systeme, nom_to_id = construire_molecules(mols_raw, DONNEES / "medicaments")
    print(f"[OK] {len(molecules)} DCI AIPS normalisees.")

    print("[INFO] Indexation lecture seule des fiches_pkpd du Master SSP (ZERO-QCM-PEEK)...")
    ssp_by_code, ssp_by_titre = charger_master_ssp_pkpd()
    print(f"[OK] Master SSP indexe : {len(ssp_by_code)} codes SSP, {len(ssp_by_titre)} titres.")

    # Lire les 63 organes et les 764 pathologies
    organes_meta = carte.get("organes", {})
    systemes_meta = carte.get("systemes", {})
    catalogue_parties = []
    dossiers_par_partie = {p["id"]: {} for p in PARTIES}

    # --- PARTIE I : Principes generaux & CYP450 ---
    p1_groupes = defaultdict(list)
    for ch in CHAPITRES_P1:
        mols_ids = [mid for mid in ch["mols"] if mid in molecules]
        if len(mols_ids) < 3:
            for mid in list(molecules.keys()):
                if mid not in mols_ids:
                    mols_ids.append(mid)
                if len(mols_ids) >= 4:
                    break
        mat = ch["matrice"]
        terrains_resume = construire_ruban_terrains(mols_ids, molecules)
        dossiers_par_partie["p1"][ch["id"]] = {
            "id": ch["id"],
            "nom": ch["nom"],
            "partie": "p1",
            "systeme_id": "cardiovasculaire",
            "systeme": "Principes généraux & CYP450",
            "organe": ch["organe"],
            "lettre": ch["lettre"],
            "couleur": COULEURS_LETTRES.get(ch["lettre"], "#0f2540"),
            "cim": ch["cim"],
            "ssp": ch["ssp"],
            "resume": verbaliser(ch["resume"]),
            "lignes": [
                {
                    "etiquette": e,
                    "titre": t,
                    "texte": verbaliser(tx),
                    "pourquoi": verbaliser(f"Ce principe pharmacologique guide directement le choix et la sécurité de la posologie dans « {ch['nom']} »."),
                    "mnemo": verbaliser(f"Retenez ce palier clé ({t}) avant d'ajuster ou d'associer deux médicaments en Suisse."),
                }
                for e, t, tx in ch["lignes"]
            ],
            "molecules": mols_ids,
            "matrice": {
                "col_savoir": [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat["a_savoir"]],
                "col_eviter": [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat["a_eviter"]],
                "col_synergie": [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat["potentialisations"]],
            },
            "terrains": terrains_resume,
        }
        p1_groupes[ch["organe"]].append({
            "id": ch["id"], "nom": ch["nom"], "lettre": ch["lettre"],
            "couleur": COULEURS_LETTRES.get(ch["lettre"], "#0f2540"), "cim": ch["cim"],
        })

    catalogue_parties.append({
        "id": "p1", "code": "I", "titre": PARTIES[0]["titre"], "titre_long": PARTIES[0]["titre_long"],
        "groupes": [{"organe": org, "items": items} for org, items in p1_groupes.items()],
    })

    # --- PARTIES II a VI : 14 systemes, 63 organes, 764 pathologies ---
    org_files = sorted((DONNEES / "organes").glob("*.json"))
    groupes_par_partie = {p["id"]: [] for p in PARTIES[1:]}
    vus_pathos = set()

    for of in org_files:
        od = json.loads(of.read_text(encoding="utf-8"))
        org_id = od.get("organe") or of.stem
        sys_id = od.get("systeme") or "cardiovasculaire"
        pid_partie = SYS_TO_PARTIE.get(sys_id, "p2")
        org_nom = (organes_meta.get(org_id) or {}).get("nom") or org_id.replace("_", " ").capitalize()
        sys_nom = (systemes_meta.get(sys_id) or {}).get("nom") or sys_id.replace("_", " ").capitalize()

        items_org = []
        for grp in od.get("groupes") or []:
            lettre = str(grp.get("code") or "V").strip()
            coul = COULEURS_LETTRES.get(lettre, "#9f1239")
            for p_entry in grp.get("pathologies") or []:
                patho_id = p_entry.get("id")
                if not patho_id or patho_id in vus_pathos:
                    continue
                vus_pathos.add(patho_id)
                p_nom = str(p_entry.get("nom") or patho_id).strip()
                cim = str(p_entry.get("cim") or "CIM-10").strip()
                ssp_codes = sorted({str(s.get("code") or "").strip().upper() for s in (p_entry.get("ssp") or []) if isinstance(s, dict) and s.get("code")})

                mols_ids = trouver_mols_patho(
                    patho_id, p_nom, sys_id, ssp_codes,
                    ssp_by_code, ssp_by_titre, molecules, par_systeme, nom_to_id
                )

                phare = DOSSIERS_PHARES.get(patho_id)
                elem_sys = ed.ELEMENTAIRE_14_SYSTEMES.get(sys_id, ed.ELEMENTAIRE_14_SYSTEMES["cardiovasculaire"])
                if phare:
                    resume = verbaliser(phare["resume"])
                    pq_list = ed.POURQUOI_PHARES.get(patho_id, [])
                    lignes = []
                    for idx_l, (e, t, tx) in enumerate(phare["lignes"]):
                        pq_t = pq_list[idx_l][0] if idx_l < len(pq_list) else elem_sys["logique_globale"]
                        mn_t = pq_list[idx_l][1] if idx_l < len(pq_list) else elem_sys["mnemo_explication"]
                        lignes.append({
                            "etiquette": e, "titre": t, "texte": verbaliser(tx),
                            "pourquoi": verbaliser(pq_t), "mnemo": verbaliser(mn_t),
                        })
                else:
                    # Construire un parcours clinique verbal fiable a partir des DCI AIPS liees + Master SSP
                    pec_ssp = []
                    for sc in ssp_codes:
                        for ent in ssp_by_code.get(sc, []):
                            pec_ssp.extend(ent["pec"])
                    m0 = molecules[mols_ids[0]]
                    m1 = molecules[mols_ids[1]] if len(mols_ids) > 1 else m0
                    resume = verbaliser(
                        f"Dans « {p_nom} » ({sys_nom}), le médecin adapte le traitement pharmacologique suisse au mécanisme lésionnel ({lettre}) et aux comorbidités du patient."
                    )
                    l1_txt = verbaliser(
                        f"En première intention, le clinicien privilégie une molécule ciblée comme {m0['dci']} ({m0['marque']}) après vérification des contre-indications et du terrain."
                    )
                    l2_txt = verbaliser(
                        pec_ssp[0] if pec_ssp else f"Si la réponse clinique reste incomplète, le médecin ajuste la posologie ou associe {m1['dci']} ({m1['marque']}) sous surveillance biologique adaptée.",
                        "general",
                    )
                    l3_txt = verbaliser(
                        f"En forme réfractaire, grave ou compliquée de « {p_nom} », le clinicien sollicite un avis spécialisé et réévalue les interactions ainsi que l'adhérence thérapeutique."
                    )
                    lignes = [
                        {
                            "etiquette": "Ligne 1 · Socle immédiat",
                            "titre": f"Traitement de 1re intention ({m0['dci']})",
                            "texte": l1_txt,
                            "pourquoi": verbaliser(f"Le choix initial de {m0['dci']} ({m0['classe']}) agit directement sur le mécanisme lésionnel ({lettre}) : {m0['mecanisme']}"),
                            "mnemo": verbaliser(elem_sys["mnemo_explication"]),
                        },
                        {
                            "etiquette": "Ligne 2 · Adaptation & titration",
                            "titre": "Ajustement et bithérapie ciblée",
                            "texte": l2_txt,
                            "pourquoi": verbaliser(f"Ajouter ou titrer {m1['dci']} ({m1['classe']}) complète la première classe lorsqu'un seul levier pharmacologique ne suffit pas."),
                            "mnemo": verbaliser(f"Retenez de vérifier la tolérance et la fonction rénale avant chaque palier d'escalade dans {sys_nom}."),
                        },
                        {
                            "etiquette": "Ligne 3 · Forme réfractaire",
                            "titre": "Escalade spécialisée et sécurité",
                            "texte": l3_txt,
                            "pourquoi": verbaliser(f"Un échec thérapeutique dans « {p_nom} » impose d'éliminer une inobservance, une interaction CYP450 ou un diagnostic différentiel avant d'escalader."),
                            "mnemo": verbaliser("Retenez le triptyque avant escalade : Observance vérifiée, Interaction exclue et Diagnostic reconfirmé."),
                        },
                    ]

                mat_sys = MATRICE_PAR_SYSTEME.get(sys_id, MATRICE_PAR_SYSTEME["cardiovasculaire"])
                # Enrichir la colonne a_eviter avec l'interaction AIPS reelle de la molecule phare
                a_savoir = [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat_sys["a_savoir"]]
                a_eviter = [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat_sys["a_eviter"]]
                potentialisations = [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat_sys["potentialisations"]]

                m_lead = molecules[mols_ids[0]]
                if m_lead["interactions"]:
                    a_eviter = [{"titre": f"Interaction AIPS · {m_lead['dci']}", "texte": m_lead["interactions"][0]}] + a_eviter[:2]
                if m_lead["piege"]:
                    a_savoir = [{"titre": f"Vigilance AIPS · {m_lead['dci']}", "texte": m_lead["piege"]}] + a_savoir[:1]

                dossiers_par_partie[pid_partie][patho_id] = {
                    "id": patho_id,
                    "nom": p_nom,
                    "partie": pid_partie,
                    "systeme_id": sys_id,
                    "systeme": sys_nom,
                    "organe": org_nom,
                    "lettre": lettre,
                    "couleur": coul,
                    "cim": cim,
                    "ssp": ssp_codes[:4] or ["EFMH"],
                    "resume": resume,
                    "lignes": lignes,
                    "molecules": mols_ids,
                    "matrice": {
                        "col_savoir": a_savoir,
                        "col_eviter": a_eviter,
                        "col_synergie": potentialisations,
                    },
                    "terrains": construire_ruban_terrains(mols_ids, molecules),
                }
                items_org.append({
                    "id": patho_id, "nom": p_nom, "lettre": lettre, "couleur": coul, "cim": cim,
                })

        if items_org:
            # Mettre les pathologies phares en tete de leur organe pour un acces immediat
            items_org.sort(key=lambda x: (0 if x["id"] in DOSSIERS_PHARES else 1, x["nom"]))
            groupes_par_partie[pid_partie].append({"organe": f"{org_nom} ({sys_nom})", "items": items_org})

    # Injecter la fiche phare ICFEp (reponse directe a l'exemple de Vial) en tete de Partie II
    icfep = ed.ICFEP_DOSSIER
    if icfep["id"] not in dossiers_par_partie["p2"]:
        mols_icfep = [mid for mid in icfep["mols"] if mid in molecules]
        mat_cv = MATRICE_PAR_SYSTEME["cardiovasculaire"]
        dossiers_par_partie["p2"][icfep["id"]] = {
            "id": icfep["id"],
            "nom": icfep["nom"],
            "partie": "p2",
            "systeme_id": "cardiovasculaire",
            "systeme": "Cardiovasculaire",
            "organe": "Cœur",
            "lettre": icfep["lettre"],
            "couleur": COULEURS_LETTRES.get(icfep["lettre"], "#475569"),
            "cim": icfep["cim"],
            "ssp": icfep["ssp"],
            "resume": verbaliser(icfep["resume"]),
            "lignes": [
                {
                    "etiquette": l["etiquette"], "titre": l["titre"],
                    "texte": verbaliser(l["texte"]),
                    "pourquoi": verbaliser(l["pourquoi"]),
                    "mnemo": verbaliser(l["mnemo"]),
                }
                for l in icfep["lignes"]
            ],
            "molecules": mols_icfep,
            "matrice": {
                "col_savoir": [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat_cv["a_savoir"]],
                "col_eviter": [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat_cv["a_eviter"]],
                "col_synergie": [{"titre": t, "texte": verbaliser(tx)} for t, tx in mat_cv["potentialisations"]],
            },
            "terrains": construire_ruban_terrains(mols_icfep, molecules),
        }
        if groupes_par_partie["p2"]:
            groupes_par_partie["p2"][0]["items"].insert(0, {
                "id": icfep["id"], "nom": icfep["nom"], "lettre": icfep["lettre"],
                "couleur": COULEURS_LETTRES.get(icfep["lettre"], "#475569"), "cim": icfep["cim"],
            })

    for p in PARTIES[1:]:
        grps = groupes_par_partie[p["id"]]
        # Mettre en tete le groupe qui contient une pathologie phare (ex. Coeur en p2)
        grps.sort(key=lambda g: (0 if any(it["id"] in DOSSIERS_PHARES or it["id"] == icfep["id"] for it in g["items"]) else 1, g["organe"]))
        catalogue_parties.append({
            "id": p["id"], "code": p["code"], "titre": p["titre"], "titre_long": p["titre_long"],
            "groupes": grps,
        })

    # Exporter elementaire.json (14 systemes) et glossaire_why.json (mots interactifs cliquables)
    elem_out = {}
    for sid, sdata in ed.ELEMENTAIRE_14_SYSTEMES.items():
        elem_out[sid] = {
            "id": sid,
            "partie": sdata["partie"],
            "titre": sdata["titre"],
            "logique_globale": verbaliser(sdata["logique_globale"]),
            "mnemo_code": sdata["mnemo_code"],
            "mnemo_explication": verbaliser(sdata["mnemo_explication"]),
            "axes": [
                {
                    "axe": ax["axe"],
                    "classe": ax["classe"],
                    "sous_classes": ax["sous_classes"],
                    "dci_exemples": [mid for mid in ax["dci_exemples"] if mid in molecules],
                    "cible_exacte": verbaliser(ax["cible_exacte"]),
                    "pourquoi_classe": verbaliser(ax["pourquoi_classe"]),
                    "mnemo_classe": verbaliser(ax["mnemo_classe"]),
                }
                for ax in sdata["axes"]
            ],
        }
    (OUT / "elementaire.json").write_text(json.dumps(elem_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    gloss_out = {}
    for gk, gv in ed.GLOSSAIRE_WHY_PHARMA.items():
        gloss_out[gk] = {
            "terme": gv["terme"],
            "definition": verbaliser(gv["definition"]),
            "logique": verbaliser(gv["logique"]),
            "mnemo": verbaliser(gv["mnemo"]),
        }
    (OUT / "glossaire_why.json").write_text(json.dumps(gloss_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # Ecrire les JSON
    catalogue_out = {
        "meta": {
            "total_molecules": len(molecules),
            "total_pathologies": sum(len(d) for d in dossiers_par_partie.values()),
            "total_parties": len(catalogue_parties),
            "source_aips": "Compendium suisse AIPS Swissmedic",
        },
        "parties": catalogue_parties,
    }
    (OUT / "catalogue.json").write_text(json.dumps(catalogue_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "molecules_aips.json").write_text(json.dumps(molecules, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for pid, dossiers in dossiers_par_partie.items():
        (OUT_PARTIES / f"{pid}.json").write_text(json.dumps(dossiers, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"[OUT] parties/{pid}.json : {len(dossiers)} dossiers")

    print(f"[DONE] Poste Pharmacologie V2 genere : {catalogue_out['meta']}")


def construire_ruban_terrains(mols_ids, molecules):
    """Synthetise les 5 terrains cliniques (Grossesse, Allaitement, Rein, Foie, Age) en phrases verbales."""
    res = {}
    for k, label in [("t_gross", "Grossesse"), ("t_allait", "Allaitement"), ("t_dfg", "Rein (DFG < 30)"), ("t_foie", "Foie (Child C)"), ("t_age", "Âgé (> 75 ans)")]:
        priorite = {"ci": 2, "pr": 1, "ok": 0}
        meilleur = max((molecules[mid]["terrains"][k] for mid in mols_ids), key=lambda t: priorite.get(t["feu"], 0))
        res[k] = {"label": label, "feu": meilleur["feu"], "texte": meilleur["alerte"]}
    return res


if __name__ == "__main__":
    main()
