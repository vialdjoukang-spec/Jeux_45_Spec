#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit les donnees de production du Poste d'Interpretation Paraclinique V2 (SI / kPa).

Sources (lecture seule, ZERO-QCM-PEEK, aucune lecture de pratique_*.json) :
  - conception/prototypes/paraclinique/donnees/reseau_imagerie.json
  - conception/prototypes/paraclinique/donnees/reseau_biologie.json
  - conception/prototypes/biologie-site/donnees/examens.json
  - conception/prototypes/paraclinique/donnees/reseau_explorations.json

Sorties :
  - conception/prototypes/paraclinique/donnees/poste_v2/catalogue.json
  - conception/prototypes/paraclinique/donnees/poste_v2/pilier_imagerie.json
  - conception/prototypes/paraclinique/donnees/poste_v2/pilier_biologie.json
  - conception/prototypes/paraclinique/donnees/poste_v2/pilier_explorations.json
  - conception/prototypes/paraclinique/donnees/poste_v2/pilier_strategie.json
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
PARA_DON = RACINE / "conception" / "prototypes" / "paraclinique" / "donnees"
BIO_EX = RACINE / "conception" / "prototypes" / "biologie-site" / "donnees" / "examens.json"
OUT = PARA_DON / "poste_v2"

sys.path.insert(0, str(RACINE / "conception" / "outils" / "pharmacologie"))
import verifier_phrases as vp  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hyperclarte_donnees as hd  # noqa: E402

NLP = vp.charger_nlp()

SYS_BIO_NOMS = {
    "S1": "S1 · Neurologie",
    "S2": "S2 · Psychiatrie et Sommeil",
    "S3": "S3 · Cardiovasculaire",
    "S4": "S4 · Respiratoire",
    "S5": "S5 · Digestif et Hépatobiliaire",
    "S6": "S6 · Néphrologie et Urologie",
    "S7": "S7 · Gynécologie et Obstétrique",
    "S8": "S8 · Endocrinologie et Métabolisme",
    "S9": "S9 · Hématologie et Hémostase",
    "S10": "S10 · Infectiologie et Immunologie",
    "S11": "S11 · Rhumatologie et Locomoteur",
    "S12": "S12 · Dermatologie et ORL",
    "T": "Transversal · Urgences et Toxicologie",
}


def norm(txt: str) -> str:
    s = unicodedata.normalize("NFKD", str(txt or "")).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def slug(txt: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", norm(txt)).strip("_")[:64] or "item"


def nettoyer(txt: str) -> str:
    t = re.sub(r"\s+", " ", str(txt or "")).strip()
    t = t.replace(" ;.", ".").replace(" ,.", ".").replace("..", ".")
    if t and not t.endswith(vp.FINALES):
        t = t.rstrip(":;,- ") + "."
    return t


@lru_cache(maxsize=65536)
def est_valide(txt: str) -> bool:
    t = nettoyer(txt)
    if not t:
        return False
    return len(vp.verifier_texte(NLP, t)) == 0


@lru_cache(maxsize=65536)
def verbaliser(txt: str, mode: str = "general") -> str:
    raw = re.sub(r"\s+", " ", str(txt or "")).strip()
    if not raw:
        return ""
    # Corriger tutoiement herite eventuel pour un registre medical uniforme
    raw = re.sub(r"\bTu\s+", "Le clinicien ", raw)
    cand = nettoyer(raw)
    if est_valide(cand):
        return cand
    corps = raw.rstrip(".!?:; ")
    corps_plat = re.sub(r"\.\s+", " ; ", corps)
    if len(corps_plat) > 2 and corps_plat[0].isupper() and not corps_plat[:2].isupper() and not re.match(r"^(CT|IRM|ECG|EEG|GDS|ORaP|SI|kPa|SpO2|PaO2|PaCO2|DFG|VGM|INR|CRP|PCT|BNP|TSH|HBPM|AINS|EFMH|SSP|US|RX|PET|TEP|LCR)\b", corps_plat):
        corps_plat = corps_plat[0].lower() + corps_plat[1:]
    prefixes = {
        "voir": "L'examen met en évidence l'anomalie suivante : ",
        "prouve": "Ce profil oriente le clinicien vers l'interprétation suivante : ",
        "geste": "Devant ce résultat, le médecin applique la conduite suivante : ",
        "piege": "Le clinicien évite le piège suivant : ",
        "seuil": "Ce seuil clinique guide la décision : ",
        "smarter": "Selon Smarter Medicine Suisse, le médecin évite la démarche suivante : ",
        "general": "Le clinicien retient l'élément diagnostique suivant : ",
    }
    pref = prefixes.get(mode, prefixes["general"])
    ph = nettoyer(pref + corps_plat)
    if est_valide(ph):
        return ph
    corps_sec = re.sub(r"[.!?]+", " ; ", corps).strip(" ;")
    return nettoyer(f"Le médecin doit appliquer cette règle diagnostique : {corps_sec}")


# Fiches phares ultra-detaillees en tete de Pilier II (Biologie SI)
FICHES_BIO_PHARES = [
    {
        "id": "bio_gazometrie_arterielle_kpa",
        "titre": "Gazométrie artérielle (kPa)",
        "groupe": "Gaz du sang & Électrolytes",
        "badge": "1re int.",
        "sur": "Pilier II · Biologie clinique suisse (SI) · SSP F2.1 & F2.7",
        "nom_long": "Gazométrie artérielle, équilibre acido-basique et trou anionique",
        "resume": "Cet examen évalue simultanément l'oxygénation, la ventilation alvéolaire en kilopascals et la nature exacte d'un trouble métabolique ou mixte.",
        "securite": [
            ["Prélèvement", "Artère radiale héparinée"],
            ["Condition", "Noter la FiO2 exacte"],
            ["Délai labo", "Analyser en < 15 min"],
            ["Sécurité", "Tester arcade palmaire"],
        ],
        "frise": {
            "premiere_intention": "Le médecin demande une gazométrie artérielle devant toute détresse respiratoire, tout choc ou toute confusion aiguë inexpliquée.",
            "etalon_or": "Le sang artériel reste la seule référence fiable pour mesurer la PaO2 réelle et calculer le gradient alvéolo-artériel.",
            "smarter_medicine": "Le clinicien ne répète pas une ponction artérielle douloureuse chez un patient stable si le sang veineux et la SpO2 suffisent pour suivre le pH.",
        },
        "etapes": [
            {"titre": "Qualifier le pH global", "texte": "Lorsque le pH descend sous 7,35, le patient présente une acidémie ; au-delà de 7,45, il présente une alcalémie."},
            {"titre": "Identifier le trouble primaire", "texte": "Si la PaCO2 varie dans le sens opposé au pH, l'origine primaire est respiratoire ; si les bicarbonates suivent le pH, elle est métabolique."},
            {"titre": "Calculer le trou anionique corrigé", "texte": "Dans toute acidose métabolique, le clinicien calcule Na − Cl − HCO3 et ajoute 2,5 mmol/L par tranche de 10 g/L d'albumine sous 40 g/L."},
            {"titre": "Vérifier la compensation attendue", "texte": "Si la PaCO2 mesurée s'écarte de la formule de Winter, le patient présente un trouble acido-basique mixte associé."},
        ],
        "jauges": [
            {"nom": "pH artériel", "norme": "7,35 — 7,45", "seuil_note": "Un pH inférieur à 7,20 menace la contractilité myocardique et diminue la réponse aux catécholamines."},
            {"nom": "PaCO2 (ventilation alvéolaire)", "norme": "4,7 — 6,0 kPa (35–45 mmHg)", "seuil_note": "Une hypercapnie aiguë révèle une hypoventilation alvéolaire et impose d'évaluer la vigilance."},
            {"nom": "Bicarbonates (HCO3−)", "norme": "22 — 26 mmol/L", "seuil_note": "Une chute des bicarbonates reflète soit un tamponnement d'acides organiques soit une perte digestive ou rénale."},
            {"nom": "Trou anionique plasmatique", "norme": "8 — 12 mmol/L", "seuil_note": "Un trou anionique élevé oriente vers le lactate, les corps cétoniques, l'urémie ou les toxiques (méthanol, éthylène glycol)."},
        ],
        "profils": [
            {"nom": "Acidose métabolique TA élevé", "voir": "Le pH descend sous 7,35, les bicarbonates chutent sous 22 mmol/L, la PaCO2 baisse par compensation et le trou anionique dépasse 12 mmol/L.", "prouve": "Des acides non mesurés s'accumulent dans le plasma, comme dans le choc lactique, l'acidocétose diabétique, l'insuffisance rénale ou l'intoxication au méthanol.", "geste": "Le médecin dose aussitôt le lactate, la cétonémie, la créatinine et le trou osmolaire afin de traiter la cause sans retarder la réanimation."},
            {"nom": "Acidose métabolique TA normal", "voir": "Le pH descend sous 7,35, les bicarbonates baissent, le chlore augmente et le trou anionique reste normal entre 8 et 12 mmol/L.", "prouve": "Le patient perd des bicarbonates par voie digestive lors de diarrhées abondantes ou par défaut d'acidification rénale dans une acidose tubulaire.", "geste": "Le clinicien calcule le trou anionique urinaire pour distinguer une perte digestive extrarénale d'une acidose tubulaire rénale."},
            {"nom": "Acidose respiratoire aiguë", "voir": "Le pH chute sous 7,35, la PaCO2 dépasse 6,0 kPa et les bicarbonates demeurent presque normaux en phase aiguë.", "prouve": "La ventilation alvéolaire s'effondre brutalement, par exemple lors d'un surdosage d'opioïdes, d'un asthme épuisé ou d'une exacerbation sévère de BPCO.", "geste": "Le médecin sécurise immédiatement les voies aériennes, discute la ventilation non invasive et cible une SpO2 entre 88 et 92 % chez le patient BPCO."},
            {"nom": "Alcalose métabolique", "voir": "Le pH dépasse 7,45, les bicarbonates excèdent 26 mmol/L et la PaCO2 s'élève modérément par hypoventilation compensatrice.", "prouve": "Le patient perd des ions acides par vomissements répétés ou par traitement diurétique prolongé avec contraction volémique et hypokaliémie.", "geste": "Le médecin mesure le chlore urinaire et corrige la volémie ainsi que le déficit en potassium afin de permettre au rein d'éliminer l'excès de bicarbonates."},
        ],
        "radar": {
            "faux_positifs": [
                "Une bulle d'air laissée dans la seringue élève artificiellement la PaO2 et abaisse faussement la PaCO2.",
                "Un excès d'héparine liquide dilue l'échantillon et abaisse faussement les bicarbonates mesurés.",
            ],
            "faux_negatifs": [
                "Une hypoalbuminémie sévère masque un trou anionique élevé si le clinicien oublie la correction de Figge.",
                "Un pH normal n'exclut jamais un double trouble lorsqu'une acidose métabolique et une alcalose respiratoire se compensent.",
            ],
        },
        "cas_modal": [
            "Un patient diabétique de type 1 arrive aux urgences avec une dyspnée ample, un pH à 7,18, une PaCO2 à 3,1 kPa, des bicarbonates à 9 mmol/L, un sodium à 138 mmol/L et un chlore à 101 mmol/L.",
            "Le trou anionique atteint 28 mmol/L et confirme une acidose métabolique à trou anionique élevé convenablement compensée par l'hyperventilation.",
            "Le médecin vérifie aussitôt la kaliémie avant de démarrer le remplissage par NaCl 0,9 % et l'insuline intraveineuse.",
        ],
    }
]

# 12 algorithmes suisses de Strategie & Smarter Medicine (Pilier IV)
ALGORITHMES_STRATEGIE = [
    ("strat_douleur_thoracique", "Douleur thoracique aiguë (ECG + Tropo 0/1 h)", "Urgences vitales", "Urgence",
     "Cet algorithme écarte rapidement les cinq causes vitales : syndrome coronarien aigu, embolie pulmonaire, dissection aortique, pneumothorax et tamponnade.",
     "Le médecin réalise un ECG 12 dérivations en moins de dix minutes et dose la troponine hypersensible à H0 et H1.",
     "La coronarographie urgente reste la référence dans le STEMI tandis que l'angio-CT thoracique tranche la dissection aortique ou l'embolie pulmonaire.",
     "Le clinicien ne demande pas de D-dimères chez un patient à forte probabilité pré-test ni de radiographie avant l'ECG.",
     [("Score HEART", "0–3 faible risque", "Un score HEART inférieur ou égal à 3 associé à une troponine 0/1 h négative autorise un retour sécurisé."),
      ("Délai ECG", "< 10 minutes", "Tout sus-décalage ST impose une reperfusion coronaire immédiate sans attendre les résultats biologiques.")]),
    ("strat_dyspnee_aigue", "Dyspnée aiguë (Écho POCUS + GDS + NT-proBNP)", "Urgences vitales", "Urgence",
     "L'approche intégrée combine la gazométrie en kilopascals, l'échographie pulmonaire au lit du patient et le NT-proBNP pour séparer cause cardiaque et cause respiratoire.",
     "Le médecin mesure la SpO2, réalise un ECG et pratique une gazométrie artérielle en cas de détresse ou d'hypercapnie suspectée.",
     "L'échocardiographie transthoracique et l'angio-CT thoracique confirment respectivement l'insuffisance cardiaque aiguë et l'embolie pulmonaire.",
     "Le clinicien évite un angio-CT systématique lorsque le score de Wells est bas et que les D-dimères ajustés à l'âge reviennent négatifs.",
     [("NT-proBNP exclusion", "< 300 ng/L", "Une valeur inférieure à 300 ng/L écarte avec une très haute probabilité une insuffisance cardiaque aiguë."),
      ("PaO2 artérielle", "10,0 — 13,3 kPa", "Une PaO2 inférieure à 8,0 kPa signe une insuffisance respiratoire hypoxémique sévère.")]),
    ("strat_cephalee_brutale", "Céphalée en coup de tonnerre (CT < 6 h + PL)", "Urgences vitales", "Urgence",
     "Toute céphalée maximale en moins d'une minute impose d'exclure une hémorragie sous-arachnoïdienne par rupture d'anévrisme.",
     "Le médecin prescrit un CT cérébral sans contraste en urgence absolue dans les six premières heures.",
     "Si le CT est réalisé après six heures et reste normal, la ponction lombaire à la douzième heure recherche une xanthochromie.",
     "Le clinicien ne réalise pas d'imagerie cérébrale de routine pour une migraine typique sans drapeau rouge (Smarter Medicine).",
     [("Sensibilité CT < 6 h", "> 98 %", "Un scanner natif réalisé et lu par un radiologue dans les six heures exclut presque totalement l'hémorragie sous-arachnoïdienne."),
      ("Délai xanthochromie", ">= 12 heures", "La bilirubine apparaît dans le liquide céphalorachidien douze heures après le saignement méningé.")]),
    ("strat_abdomen_aigu", "Abdomen aigu (US vs CT injecté + Lipase)", "Urgences vitales", "1re int.",
     "La stratégie d'imagerie abdominale choisit l'échographie pour les voies biliaires et le jeune sujet, et le CT injecté pour les tableaux complexes ou âgés.",
     "Le médecin dose la formule sanguine, la CRP, la lipase, le bilan hépatique et réalise un test de grossesse chez toute femme en âge de procréer.",
     "Le CT abdominal avec contraste identifie avec la plus haute précision une perforation, une ischémie mésentérique ou une diverticulite compliquée.",
     "Le clinicien ne prescrit pas d'abdomen sans préparation (ASP), car cet examen possède une sensibilité insuffisante et retarde le diagnostic.",
     [("Lipase pancréatite", "> 3 × normale", "Une lipase supérieure à trois fois la norme associée à une douleur typique suffit pour diagnostiquer une pancréatite aiguë."),
      ("Lactate artériel", "< 2,0 mmol/L", "Une élévation inexpliquée du lactate devant une douleur abdominale intense évoque une ischémie mésentérique.")]),
    ("strat_avc_aigu", "Déficit neurologique brutal (CT natif + Angio-CT)", "Urgences vitales", "Urgence",
     "Devant une suspicion d'AVC aigu, le temps économisé préserve directement le parenchyme cérébral viable dans la zone de pénombre.",
     "L'équipe contrôle immédiatement la glycémie capillaire et réalise un CT cérébral natif suivi d'un angio-CT des troncs supra-aortiques.",
     "L'IRM cérébrale avec séquence de diffusion reste l'étalon-or pour dater un AVC du réveil ou repérer un infarctus de la fosse postérieure.",
     "Le clinicien ne retarde jamais la thrombolyse intraveineuse pour obtenir une IRM si le CT natif exclut déjà l'hémorragie.",
     [("Glycémie capillaire", "4,0 — 10,0 mmol/L", "Une hypoglycémie sévère peut mimer parfaitement un déficit focal et se corrige immédiatement."),
      ("Fenêtre thrombolyse", "< 4,5 heures", "L'altéplase s'administre au plus vite dans les quatre heures trente après le dernier moment vu sain.")]),
    ("strat_embolie_pulmonaire", "Suspicion d'embolie pulmonaire (Wells + D-dimères ajustés)", "Urgences vitales", "Exclusion",
     "La démarche bayésienne associe probabilité clinique pré-test et D-dimères ajustés à l'âge pour éviter des scanners irradiants inutiles.",
     "Le médecin calcule le score de Wells ou de Genève révisé avant tout examen complémentaire.",
     "L'angio-CT thoracique multibarette confirme l'embolie pulmonaire chez le patient à forte probabilité ou à D-dimères positifs.",
     "Le clinicien ne prescrit pas de D-dimères lorsque la probabilité clinique est élevée, car un résultat négatif ne suffit pas à écarter le diagnostic.",
     [("Seuil D-dimères > 50 ans", "Âge × 10 µg/L", "Après 50 ans, le seuil ajusté à l'âge augmente la spécificité sans perte de sécurité diagnostique."),
      ("Critères PERC", "8 critères = 0", "Chez un patient à très faible risque remplissant les huit critères PERC, aucun dosage de D-dimères n'est nécessaire.")]),
    ("strat_sepsis_fievre", "Fièvre sévère et Sepsis (Hémocultures + Lactate < 1 h)", "Urgences vitales", "Urgence",
     "Le paquet de soins de la première heure associe prélèvements microbiologiques, dosage du lactate et antibiothérapie précoce.",
     "L'équipe prélève deux paires d'hémocultures aérobie-anaérobie et mesure le lactate artériel ou veineux avant la première dose d'antibiotique.",
     "La culture bactérienne avec antibiogramme reste l'étalon-or permettant la désescalade ciblée à 48 heures.",
     "Le clinicien ne traite pas une bactériurie asymptomatique sur une bandelette urinaire chez la personne âgée hors grossesse ou chirurgie urologique.",
     [("Lactate sepsis", "> 2,0 mmol/L", "Un lactate supérieur à 2 mmol/L signale une hypoperfusion tissulaire et impose une réévaluation rapide après remplissage."),
      ("Procalcitonine", "< 0,25 µg/L", "Une procalcitonine basse aide à raccourcir en toute sécurité la durée d'antibiothérapie dans les infections respiratoires.")]),
    ("strat_ira_nephro", "Insuffisance rénale aiguë (Écho rénale + Sédiment + FENa)", "Médecine interne", "1re int.",
     "Une élévation aiguë de la créatinine s'analyse en trois compartiments : prérénal fonctionnel, intrinsèque parenchymateux et postrénal obstructif.",
     "Le médecin réalise une échographie rénale rapide pour écarter un obstacle et examine le sédiment urinaire ainsi que la fraction d'excrétion du sodium.",
     "La biopsie rénale demeure l'étalon-or lorsqu'une glomérulonéphrite rapidement progressive est suspectée devant des cylindres hématiques.",
     "Le clinicien évite les produits de contraste iodés non urgents et suspend immédiatement les AINS, IEC et la metformine.",
     [("Créatinine KDIGO 1", "+26,5 µmol/L en 48 h", "Une hausse même modeste de la créatinine plasmatique signe déjà une lésion rénale aiguë avérée."),
      ("FENa prérénal", "< 1 %", "Une fraction d'excrétion du sodium inférieure à 1 % oriente vers une hypoperfusion rénale hors diurétiques.")]),
    ("strat_bilan_hepatique", "Cytolyse versus Cholestase (Écho voies biliaires)", "Médecine interne", "1re int.",
     "Le rapport entre transaminases et phosphatases alcalines oriente d'emblée vers une atteinte hépatocellulaire ou une obstruction biliaire.",
     "Le médecin dose ASAT, ALAT, GGT, phosphatases alcalines, bilirubine totale et conjuguée, INR et albumine, puis il prescrit une échographie abdominale.",
     "La cholangio-IRM (MRCP) ou l'écho-endoscopie représente la référence non invasive pour détecter un petit calcul de la voie biliaire principale.",
     "Le clinicien évite une CPRE purement diagnostique en raison du risque élevé de pancréatite aiguë post-procédure.",
     [("Ratio ASAT/ALAT > 2", "Orientation alcoolique", "Un rapport ASAT sur ALAT supérieur à 2 avec élévation des GGT évoque une hépatopathie alcoolique."),
      ("INR > 1,5 aigu", "Insuffisance hépatique", "Une chute rapide du facteur V ou un INR élevé associé à une encéphalopathie impose un transfert en centre de transplantation.")]),
    ("strat_lombalgie_smarter", "Lombalgie aiguë commune (Smarter Medicine Suisse)", "Ambulatoire · Smarter Medicine", "Smarter Medicine",
     "En l'absence de drapeau rouge neurologique, infectieux, néoplasique ou fracturaire, aucune imagerie lombaire ne doit être demandée durant les six premières semaines.",
     "Le médecin réalise un examen neurologique ciblé des racines L4–S1 et recherche les drapeaux rouges (syndrome de la queue de cheval, fièvre, cancer).",
     "L'IRM lombaire sans contraste constitue l'étalon-or en urgence uniquement devant un déficit moteur progressif ou des troubles sphinctériens.",
     "Le clinicien ne prescrit pas de radiographie ni d'IRM précoce pour une lombalgie mécanique simple, car les anomalies dégénératives fortuites augmentent les interventions inutiles.",
     [("Délai sans imagerie", "6 semaines", "La majorité des lombalgies aiguës communes guérissent spontanément sous mobilisation douce et antalgie simple."),
      ("Queue de cheval", "Urgence < 24 h", "Une anesthésie en selle ou une rétention urinaire impose une IRM lombaire et un avis neurochirurgical immédiats.")]),
    ("strat_bilan_ambulatoire", "Bilan ambulatoire raisonné (Smarter Medicine Top-5)", "Ambulatoire · Smarter Medicine", "Smarter Medicine",
     "En médecine interne ambulatoire suisse, chaque test biologique ou cliché doit répondre à une question clinique précise susceptible de modifier la prise en charge.",
     "Le médecin limite le dépistage aux tests validés selon l'âge et les facteurs de risque : pression artérielle, profil lipidique, glycémie et dépistages oncologiques recommandés.",
     "La TSH seule suffit comme examen de première ligne pour dépister une dysthyroïdie avant de doser la T4 libre si la TSH est anormale.",
     "Le clinicien ne prescrit ni bilan sanguin annuel à large spectre chez un adulte asymptomatique, ni dosage systématique de vitamine D, ni PSA sans décision partagée.",
     [("TSH de dépistage", "0,4 — 4,0 mU/L", "Une TSH normale écarte une dysthyroïdie périphérique sans nécessiter de dosage de T3 ni de T4."),
      ("Bilan préopératoire", "Ciblé sur l'anamnèse", "Chez un patient ASA 1 ou 2 opéré d'une chirurgie mineure, aucun bilan biologique ni ECG de routine n'est indiqué.")]),
    ("strat_grossesse_orap", "Imagerie en grossesse et pédiatrie (Règles ORaP)", "Ambulatoire · Smarter Medicine", "Smarter Medicine",
     "Le principe ALARA et l'ordonnance suisse sur la radioprotection (ORaP) privilégient les modalités non irradiantes sans jamais retarder un diagnostic vital maternel.",
     "Le médecin choisit en première intention l'échographie ou l'IRM sans gadolinium chaque fois que la performance diagnostique est équivalente.",
     "En cas d'urgence vitale maternelle comme une embolie pulmonaire ou un polytraumatisme, le CT reste pleinement justifié car la dose fœtale demeure loin du seuil tératogène.",
     "Le clinicien évite le gadolinium durant la grossesse et limite les clichés radiographiques répétés chez l'enfant.",
     [("Seuil tératogène fœtal", "> 100 mGy", "Une radiographie thoracique ou un angio-CT maternel délivre moins de 1 mGy au fœtus, bien en dessous du seuil de risque."),
      ("Principe ORaP", "Justification & Optimisation", "Toute exposition ionisante en Suisse exige une justification clinique tracée et la dose la plus basse raisonnablement possible.")]),
]


def construire_imagerie():
    d = json.loads((PARA_DON / "reseau_imagerie.json").read_text(encoding="utf-8"))
    noeuds = {n["id"]: n for n in d["noeuds"]}
    enfants = defaultdict(list)
    for n in d["noeuds"]:
        for p in n.get("de") or []:
            enfants[p].append(n)

    def ancetre_type(nid, target_type):
        vus = set()
        pile = list(noeuds[nid].get("de") or [])
        while pile:
            cur = pile.pop(0)
            if cur in vus or cur not in noeuds:
                continue
            vus.add(cur)
            if noeuds[cur].get("type") == target_type:
                return noeuds[cur]
            pile.extend(noeuds[cur].get("de") or [])
        return None

    fiches = {}
    groupes = defaultdict(list)
    vus_cle = set()

    for n in d["noeuds"]:
        if n.get("type") != "Examen":
            continue
        reg = ancetre_type(n["id"], "Région")
        org = ancetre_type(n["id"], "Organe")
        mod_id = next((p for p in (n.get("de") or []) if p in noeuds and str(noeuds[p].get("type", "")).startswith("Modalité")), None)
        mod = noeuds[mod_id] if mod_id else None

        reg_nom = reg["texte"] if reg else "Corps entier"
        org_nom = org["texte"] if org else reg_nom
        mod_nom = mod["texte"] if mod else "Imagerie"
        mod_type = mod.get("type", "") if mod else ""
        ex_nom = n["texte"]
        titre_aff = f"{ex_nom} · {org_nom}" if org_nom.lower() not in ex_nom.lower() else ex_nom
        fid = f"img_{slug(n['id'])}"
        cle_dedup = (norm(reg_nom), norm(org_nom), norm(ex_nom))
        if cle_dedup in vus_cle:
            continue
        vus_cle.add(cle_dedup)

        b = n.get("bulle") or {}
        niveaux = [c for c in enfants[n["id"]] if c.get("type") == "Niveau d'indication"]
        pathos = []
        badge = "1re int."
        for niv in niveaux:
            nt = norm(niv.get("texte", ""))
            if "reference" in nt or "etalon" in nt or "gold" in nt:
                badge = "Étalon-or"
            for p in enfants[niv["id"]]:
                if p.get("type") == "Pathologie":
                    pathos.append((niv.get("texte", "Indication"), p))

        # Irradiation ORaP selon modalite
        if "ultrasons" in norm(mod_type) or "resonance" in norm(mod_type):
            dose_txt = "0 mSv (non irradiant)"
            secu_txt = "Contrôler implants / claustrophobie" if "resonance" in norm(mod_type) else "Compatible grossesse"
        elif "gamma" in norm(mod_type) or "positons" in norm(mod_type):
            dose_txt = "Médecine nucléaire (ORaP)"
            secu_txt = "Exclure grossesse avant traceur"
        else:
            dose_txt = "Rayons X (principe ALARA)"
            secu_txt = "Vérifier DFG et allergie si iode"

        resume = verbaliser(b.get("def") or f"L'examen « {titre_aff} » explore {org_nom} par {mod_nom} afin d'orienter la décision clinique.")
        frise = {
            "premiere_intention": verbaliser(b.get("pourquoi") or f"Le médecin choisit {ex_nom} lorsque la présentation clinique de {org_nom} justifie cette modalité en première approche."),
            "etalon_or": verbaliser(b.get("avantage") or b.get("discriminant") or f"Cet examen fournit des repères anatomiques et lésionnels décisifs pour confirmer l'hypothèse principale."),
            "smarter_medicine": verbaliser(b.get("plutot") or b.get("limite") or "Le clinicien évite toute imagerie redondante ou irradiante qui ne modifie pas la prise en charge thérapeutique.", "smarter"),
        }

        etapes = [
            {"titre": "Vérifier l'indication et le terrain", "texte": verbaliser(f"Avant de prescrire {ex_nom}, le médecin vérifie la question clinique, la fonction rénale et le statut de grossesse.")},
            {"titre": "Contrôler la qualité technique", "texte": verbaliser(f"Le clinicien vérifie les critères de réussite de l'acquisition ({mod_nom}) avant d'interpréter les structures de {org_nom}.")},
            {"titre": "Rechercher le signe cardinal", "texte": verbaliser(b.get("signe") or b.get("retenir") or f"Le lecteur recherche systématiquement le signe radiologique principal attendu dans {org_nom}.", "voir")},
            {"titre": "Mesurer le seuil décisionnel", "texte": verbaliser(b.get("seuil") or b.get("discriminant") or "Le médecin confronte les mesures obtenues aux seuils critiques guidant l'urgence chirurgicale ou médicale.", "seuil")},
        ]

        jauges = [
            {"nom": f"Exposition ORaP ({mod_nom})", "norme": dose_txt, "seuil_note": verbaliser(f"Le médecin applique les règles suisses ORaP et choisit une alternative non irradiante si elle répond à la question.")},
            {"nom": "Seuil / Signe discriminant", "norme": (b.get("seuil") or "Critère morphologique")[:38], "seuil_note": verbaliser(b.get("discriminant") or b.get("retenir") or "Ce critère sépare une variante bénigne d'une lésion menaçante.", "seuil")},
        ]

        profils = []
        for niv_lbl, p in pathos[:4]:
            pb = p.get("bulle") or {}
            profils.append({
                "nom": p["texte"][:42],
                "voir": verbaliser(pb.get("def") or pb.get("signe") or f"L'examen montre des signes compatibles avec {p['texte']} ({niv_lbl}).", "voir"),
                "prouve": verbaliser(pb.get("pourquoi") or pb.get("retenir") or f"Ce tableau radiologique étaye le diagnostic de {p['texte']} dans le contexte clinique approprié.", "prouve"),
                "geste": verbaliser(pb.get("conduite") or f"Le clinicien corrèle l'image à la clinique et engage la prise en charge spécifique de {p['texte']}.", "geste"),
            })
        if not profils:
            profils.append({
                "nom": "Aspect normal vs lésionnel",
                "voir": verbaliser(b.get("signe") or f"L'examen évalue la morphologie et la symétrie de {org_nom}.", "voir"),
                "prouve": verbaliser(b.get("discriminant") or f"L'absence d'anomalie rassure mais s'interprète toujours avec la probabilité pré-test.", "prouve"),
                "geste": verbaliser(b.get("retenir") or f"Le médecin adapte la suite diagnostique ou thérapeutique au résultat corrélé à l'examen clinique.", "geste"),
            })

        fp = [verbaliser(b.get("confusion") or "Une variante anatomique normale ou un artéfact de mouvement peut mimer une lésion aiguë.", "piege")]
        fn = [verbaliser(b.get("limite") or "Une lésion très précoce ou de petite taille peut rester invisible et nécessiter une modalité plus sensible.", "piege")]

        fiches[fid] = {
            "id": fid,
            "pilier": "imagerie",
            "titre": titre_aff,
            "groupe": reg_nom,
            "badge": badge,
            "sur": f"Pilier I · Imagerie ({mod_nom}) · {reg_nom}",
            "nom_long": f"{ex_nom} — {org_nom}",
            "resume": resume,
            "securite": [
                ["Modalité", mod_nom[:26]],
                ["Organe ciblé", org_nom[:26]],
                ["Exposition", dose_txt[:26]],
                ["Sécurité", secu_txt[:26]],
            ],
            "frise": frise,
            "etapes": etapes,
            "jauges": jauges,
            "profils": profils,
            "radar": {"faux_positifs": fp, "faux_negatifs": fn},
            "cas_modal": [
                verbaliser(f"Dans l'exploration de {org_nom}, le médecin prescrit « {ex_nom} » en précisant l'hypothèse prioritaire sur la demande radiologique."),
                verbaliser(b.get("retenir") or f"Le clinicien confronte toujours le compte rendu radiologique à la sémiologie recueillie au lit du patient."),
            ],
        }
        groupes[reg_nom].append({"id": fid, "titre": titre_aff, "badge": badge})

    return fiches, [{"groupe": g, "items": items} for g, items in groupes.items()]


def construire_biologie():
    bio_net = json.loads((PARA_DON / "reseau_biologie.json").read_text(encoding="utf-8"))
    bio_ex = json.loads(BIO_EX.read_text(encoding="utf-8"))
    outils = bio_net.get("outils") or {}

    # Indexer quelques infos de reseau_biologie par bioFiche
    par_biofiche = {}
    for n in bio_net["noeuds"]:
        bf = n.get("bioFiche")
        if bf:
            par_biofiche[bf] = n

    fiches = {}
    groupes = defaultdict(list)

    # 1. Injecter la fiche phare Gazometrie kPa en premier
    for f0 in FICHES_BIO_PHARES:
        fiches[f0["id"]] = {**f0, "pilier": "biologie"}
        groupes[f0["groupe"]].append({"id": f0["id"], "titre": f0["titre"], "badge": f0["badge"]})

    # 2. Ajouter les 213 fiches detaillees SI suisses de biologie-site/examens.json
    for ex in bio_ex:
        ex_id = ex["id"]
        fid = f"bio_{slug(ex_id)}"
        titre = ex["titre"]
        sys_code = str(ex.get("systeme") or "T")
        grp_nom = SYS_BIO_NOMS.get(sys_code, "Biologie suisse SI")
        matrice = ex.get("matrice") or "Sang veineux"
        disc = ", ".join(ex.get("disciplines") or ["Biochimie"])
        niveaux = ex.get("niveaux") or []
        badge = "Urgence" if any("urgence" in norm(x) for x in niveaux) else ("Étalon-or" if any("confirmation" in norm(x) or "diagnostic" in norm(x) for x in niveaux) else "1re int.")

        nb = (par_biofiche.get(ex_id) or {}).get("bulle") or {}
        nom_exact = ex.get("nom_exact") or titre
        usage = nb.get("usage") or f"Cette analyse de {disc.lower()} mesure {titre} en unités SI suisses pour orienter le diagnostic et le suivi."
        prel = nb.get("prel") or matrice

        pathos = ex.get("pathologies") or []
        profils = []
        for p in pathos[:4]:
            pnom = p.get("nom") or "Profil pathologique"
            profils.append({
                "nom": pnom[:42],
                "voir": verbaliser(f"Une variation significative de {titre} accompagne ce tableau clinique : {pnom}.", "voir"),
                "prouve": verbaliser(f"Ce résultat biologique renforce l'hypothèse de {pnom} lorsqu'il concorde avec l'anamnèse et le status.", "prouve"),
                "geste": verbaliser(f"Le médecin confirme l'étiologie de {pnom}, recherche les critères de gravité et adapte la prise en charge.", "geste"),
            })
        if not profils:
            profils.append({
                "nom": "Normal versus Pathologique",
                "voir": verbaliser(f"Le laboratoire rend la valeur de {titre} en unités SI suisses avec son intervalle de référence.", "voir"),
                "prouve": verbaliser(f"Un résultat hors norme impose d'analyser la cinétique, le contexte clinique et les comédications.", "prouve"),
                "geste": verbaliser(f"Le clinicien complète le bilan de manière ciblée et contrôle l'évolution après traitement.", "geste"),
            })

        fiches[fid] = {
            "id": fid,
            "pilier": "biologie",
            "titre": titre,
            "groupe": grp_nom,
            "badge": badge,
            "sur": f"Pilier II · Biologie suisse SI ({disc}) · {grp_nom}",
            "nom_long": titre,
            "resume": verbaliser(usage),
            "securite": [
                ["Prélèvement", str(matrice)[:26]],
                ["Discipline", str(disc)[:26]],
                ["Méthode CH", str(nom_exact)[:26]],
                ["Référence", "Unités SI suisses"],
            ],
            "frise": {
                "premiere_intention": verbaliser(f"Le médecin prescrit le dosage de {titre} devant une suspicion clinique ciblée relevant de {grp_nom}."),
                "etalon_or": verbaliser(f"La méthode de référence suisse ({nom_exact[:90]}) garantit une mesure analytique fiable."),
                "smarter_medicine": verbaliser(f"Le clinicien évite de répéter {titre} sans question clinique nouvelle ni délai biologique suffisant.", "smarter"),
            },
            "etapes": [
                {"titre": "Contrôler les conditions pré-analytiques", "texte": verbaliser(f"L'équipe vérifie la matrice adaptée ({prel[:90]}), le tube et le délai d'acheminement.")},
                {"titre": "Lire la valeur en unités SI suisses", "texte": verbaliser(f"Le médecin compare la concentration de {titre} aux normes suisses ajustées au sexe, à l'âge ou à la grossesse.")},
                {"titre": "Intégrer les facteurs confondants", "texte": verbaliser(f"Le clinicien tient compte de la fonction rénale, des médicaments en cours et de l'état d'hydratation.")},
                {"titre": "Décider l'examen de confirmation", "texte": verbaliser(f"En cas de résultat pathologique ou discordant, le médecin prescrit l'examen discriminant approprié.")},
            ],
            "jauges": [
                {"nom": f"Mesure SI · {titre}", "norme": "Intervalle labo CH", "seuil_note": verbaliser(f"Toute valeur franchement hors norme de {titre} impose une corrélation immédiate avec l'état clinique du patient.")},
                {"nom": "Qualité pré-analytique", "norme": str(matrice)[:24], "seuil_note": verbaliser(f"Le respect strict du prélèvement ({matrice}) prévient les erreurs analytiques les plus fréquentes.")},
            ],
            "profils": profils,
            "radar": {
                "faux_positifs": [
                    verbaliser(f"Une interférence médicamenteuse, une hémolyse ou un prélèvement hors condition peut élever faussement {titre}.", "piege"),
                    verbaliser("Une variabilité biologique physiologique impose parfois un contrôle avant d'engager un traitement lourd."),
                ],
                "faux_negatifs": [
                    verbaliser(f"Un prélèvement trop précoce ou réalisé sous traitement déjà débuté peut normaliser faussement {titre}.", "piege"),
                    verbaliser("Une valeur normale n'écarte jamais un diagnostic urgent si la probabilité clinique pré-test reste élevée."),
                ],
            },
            "cas_modal": [
                verbaliser(f"Analyse suisse de référence : {nom_exact}."),
                verbaliser(f"Les pathologies principales associées à {titre} regroupent : {', '.join(p.get('nom','') for p in pathos[:3]) or 'les situations cliniques de ' + grp_nom}."),
            ],
        }
        groupes[grp_nom].append({"id": fid, "titre": titre, "badge": badge})

    # Exporter aussi les 45 calculateurs/criteres suisses pour la modale
    calc_list = []
    for cid, o in list(outils.items())[:45]:
        if isinstance(o, dict) and o.get("nom"):
            calc_list.append({
                "id": cid,
                "nom": str(o.get("nom")),
                "formule": str(o.get("formule") or o.get("seuil") or "Critère clinique suisse"),
                "texte": verbaliser(o.get("usage") or o.get("interpretation") or o.get("def") or f"Cet outil clinique suisse aide à interpréter {o.get('nom')} au lit du patient."),
            })

    return fiches, [{"groupe": g, "items": items} for g, items in groupes.items()], calc_list


def construire_explorations():
    d = json.loads((PARA_DON / "reseau_explorations.json").read_text(encoding="utf-8"))
    noeuds = {n["id"]: n for n in d["noeuds"]}
    enfants = defaultdict(list)
    for n in d["noeuds"]:
        for p in n.get("de") or []:
            enfants[p].append(n)

    def ancetre_fct(nid):
        pile = list(noeuds[nid].get("de") or [])
        vus = set()
        while pile:
            cur = pile.pop(0)
            if cur in vus or cur not in noeuds:
                continue
            vus.add(cur)
            if noeuds[cur].get("type") in ("Fonction", "Groupe"):
                return noeuds[cur]["texte"]
            pile.extend(noeuds[cur].get("de") or [])
        return "Explorations fonctionnelles"

    fiches = {}
    groupes = defaultdict(list)
    for n in d["noeuds"]:
        if n.get("type") not in ("Exploration", "Endoscopie"):
            continue
        fid = f"exp_{slug(n['id'])}"
        titre = n["texte"]
        fct = ancetre_fct(n["id"])
        est_endo = n.get("type") == "Endoscopie"
        badge = "Étalon-or" if est_endo else "1re int."
        b = n.get("bulle") or {}

        # Recolter trace normal, traces pathologiques, seuils, conduite
        ch = enfants[n["id"]]
        normaux = [c for c in ch if c.get("type") == "Tracé normal"]
        pathos = [c for c in ch if c.get("type") == "Tracé pathologique"]
        seuils = [c for c in ch if c.get("type") == "Seuils"]

        norm_txt = ((normaux[0].get("bulle") or {}).get("def") if normaux else "") or f"Le tracé normal confirme l'intégrité fonctionnelle explorée par {titre}."
        seuil_txt = ((seuils[0].get("bulle") or {}).get("def") if seuils else "") or b.get("seuil") or "Les valeurs mesurées se comparent aux normes suisses ajustées à l'âge et au sexe."

        profils = [{
            "nom": "Tracé ou aspect normal",
            "voir": verbaliser(norm_txt, "voir"),
            "prouve": verbaliser(f"Un résultat normal lors de {titre} écarte une anomalie fonctionnelle permanente au moment de l'enregistrement.", "prouve"),
            "geste": verbaliser("Si les symptômes restent paroxystiques, le clinicien discute un enregistrement prolongé ou un test de provocation.", "geste"),
        }]
        for tp in pathos[:3]:
            tb = tp.get("bulle") or {}
            # Chercher conduite enfant
            conduites = [x for x in enfants[tp["id"]] if x.get("type") == "Conduite à tenir"]
            c_txt = ((conduites[0].get("bulle") or {}).get("def") if conduites else "") or tb.get("retenir") or f"Le médecin identifie la cause de « {tp['texte']} » et initie la thérapeutique adaptée."
            profils.append({
                "nom": tp["texte"][:42],
                "voir": verbaliser(tb.get("def") or f"L'exploration met en évidence le profil suivant : {tp['texte']}.", "voir"),
                "prouve": verbaliser(tb.get("pourquoi") or f"Cette signature fonctionnelle confirme une atteinte compatible avec {tp['texte']}.", "prouve"),
                "geste": verbaliser(c_txt, "geste"),
            })

        fiches[fid] = {
            "id": fid,
            "pilier": "explorations",
            "titre": titre,
            "groupe": fct,
            "badge": badge,
            "sur": f"Pilier III · {'Endoscopie' if est_endo else 'Exploration fonctionnelle'} · {fct}",
            "nom_long": titre,
            "resume": verbaliser(b.get("def") or f"L'exploration « {titre} » mesure directement la fonction physiologique dans le domaine « {fct} »."),
            "securite": [
                ["Type", "Endoscopie" if est_endo else "Exploration fonct."],
                ["Fonction", fct[:26]],
                ["Préparation", "Jeûne / consentement" if est_endo else "Vérifier traitements"],
                ["Sécurité", "Surveillance post-geste" if est_endo else "Non invasif"],
            ],
            "frise": {
                "premiere_intention": verbaliser(b.get("pourquoi") or f"Le médecin recourt à {titre} pour objectiver un trouble fonctionnel suspecté à l'anamnèse."),
                "etalon_or": verbaliser(b.get("avantage") or f"{titre} apporte une mesure dynamique directe qui complète l'imagerie morphologique."),
                "smarter_medicine": verbaliser(b.get("limite") or b.get("plutot") or "Le clinicien évite un test invasif ou répété lorsque le diagnostic clinique est déjà acquis.", "smarter"),
            },
            "etapes": [
                {"titre": "Préparer le patient et les médicaments", "texte": verbaliser(f"Avant {titre}, l'équipe vérifie les traitements pouvant fausser le tracé ainsi que les contre-indications.")},
                {"titre": "Valider la qualité du signal", "texte": verbaliser("Le lecteur contrôle l'absence d'artéfacts techniques et la reproductibilité des courbes enregistrées.")},
                {"titre": "Comparer au tracé de référence", "texte": verbaliser(norm_txt)},
                {"titre": "Appliquer les seuils diagnostiques", "texte": verbaliser(seuil_txt, "seuil")},
            ],
            "jauges": [
                {"nom": "Seuils d'interprétation", "norme": "Référence suisse", "seuil_note": verbaliser(seuil_txt, "seuil")},
                {"nom": "Critère discriminant", "norme": "Normal vs Patho", "seuil_note": verbaliser(b.get("discriminant") or b.get("retenir") or "Le franchissement du seuil objective la sévérité et guide l'escalade thérapeutique.", "seuil")},
            ],
            "profils": profils,
            "radar": {
                "faux_positifs": [verbaliser(b.get("confusion") or "Un effort sous-maximal, un artéfact de capteur ou un traitement interférent peut simuler une anomalie.", "piege")],
                "faux_negatifs": [verbaliser(b.get("limite") or "Un trouble intermittent ou paroxystique peut passer inaperçu lors d'un enregistrement ponctuel court.", "piege")],
            },
            "cas_modal": [
                verbaliser(f"Dans le domaine « {fct} », l'exploration « {titre} » relie le symptôme du patient à une mesure physiologique objective."),
                verbaliser(b.get("retenir") or "L'interprétation finale confronte toujours le tracé au contexte clinique et aux comédications."),
            ],
        }
        groupes[fct].append({"id": fid, "titre": titre, "badge": badge})

    return fiches, [{"groupe": g, "items": items} for g, items in groupes.items()]


def construire_strategie():
    fiches = {}
    groupes = defaultdict(list)
    for aid, titre, grp, badge, resume, p1, gold, smarter, jauges_raw in ALGORITHMES_STRATEGIE:
        fiches[aid] = {
            "id": aid,
            "pilier": "strategie",
            "titre": titre,
            "groupe": grp,
            "badge": badge,
            "sur": f"Pilier IV · Stratégie diagnostique & Smarter Medicine · {grp}",
            "nom_long": titre,
            "resume": verbaliser(resume),
            "securite": [
                ["Priorité", badge],
                ["Cadre", "Recommandations CH"],
                ["Principe", "Probabilité pré-test"],
                ["Sobriété", "Smarter Medicine"],
            ],
            "frise": {
                "premiere_intention": verbaliser(p1),
                "etalon_or": verbaliser(gold),
                "smarter_medicine": verbaliser(smarter, "smarter"),
            },
            "etapes": [
                {"titre": "Évaluer la gravité vitale ABCDE", "texte": "Le clinicien vérifie immédiatement les paramètres vitaux afin d'orienter le patient vers la filière urgente si nécessaire."},
                {"titre": "Estimer la probabilité pré-test", "texte": "Un score clinique validé évite les examens inutiles à faible risque et les faux négatifs dangereux à haut risque."},
                {"titre": "Choisir l'examen le plus discriminant", "texte": verbaliser(p1)},
                {"titre": "Appliquer la règle Smarter Medicine", "texte": verbaliser(smarter, "smarter")},
            ],
            "jauges": [{"nom": n, "norme": val, "seuil_note": verbaliser(note)} for n, val, note in jauges_raw],
            "profils": [
                {"nom": "Risque faible / Exclusion", "voir": "Le score clinique pré-test reste bas et le test d'exclusion revient dans la norme suisse.", "prouve": "La valeur prédictive négative élevée permet d'écarter l'urgence sans multiplier les irradiations.", "geste": "Le médecin rassure le patient, remet des consignes claires de reconsultation et organise un suivi ambulatoire."},
                {"nom": "Risque élevé / Confirmation", "voir": "Les drapeaux rouges cliniques ou le test initial dépassent le seuil décisionnel critique.", "prouve": "La probabilité post-test impose de confirmer rapidement le diagnostic par l'examen de référence.", "geste": verbaliser(gold)},
            ],
            "radar": {
                "faux_positifs": ["Un test sensible prescrit à faible probabilité pré-test provoque des incidentalomes et une cascade d'examens invasifs inutiles."],
                "faux_negatifs": ["Utiliser un test d'exclusion biologique chez un patient à forte probabilité clinique expose à manquer une urgence vitale."],
            },
            "cas_modal": [
                verbaliser(resume),
                verbaliser(smarter, "smarter"),
            ],
        }
        groupes[grp].append({"id": aid, "titre": titre, "badge": badge})
    return fiches, [{"groupe": g, "items": items} for g, items in groupes.items()]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    print("[INFO] Construction Imagerie...")
    f_img, g_img = construire_imagerie()
    print(f"[OK] Imagerie : {len(f_img)} examens")

    print("[INFO] Construction Biologie SI + Calculateurs...")
    f_bio, g_bio, calcs = construire_biologie()
    print(f"[OK] Biologie SI : {len(f_bio)} fiches, {len(calcs)} calculateurs")

    print("[INFO] Construction Explorations & ECG...")
    f_exp, g_exp = construire_explorations()
    print(f"[OK] Explorations : {len(f_exp)} fiches")

    print("[INFO] Construction Strategie & Smarter Medicine...")
    f_str, g_str = construire_strategie()
    print(f"[OK] Strategie : {len(f_str)} algorithmes")

    catalogue = {
        "meta": {
            "total_imagerie": len(f_img),
            "total_biologie": len(f_bio),
            "total_explorations": len(f_exp),
            "total_strategie": len(f_str),
            "total_calculateurs": len(calcs),
        },
        "piliers": [
            {"id": "imagerie", "titre": f"I. Imagerie ({len(f_img)})", "entete": "Pilier I · Imagerie médicale & ORaP", "groupes": g_img},
            {"id": "biologie", "titre": f"II. Biologie SI ({len(f_bio)})", "entete": "Pilier II · Biologie suisse SI", "groupes": g_bio},
            {"id": "explorations", "titre": f"III. Explorations & ECG ({len(f_exp)})", "entete": "Pilier III · Explorations & Endoscopies", "groupes": g_exp},
            {"id": "strategie", "titre": f"IV. Stratégie & Smarter Medicine ({len(f_str)})", "entete": "Pilier IV · Algorithmes suisses", "groupes": g_str},
        ],
        "calculateurs": calcs,
    }

    def verbaliser_hc(hc):
        return {
            "anomalies_elementaires": [
                {
                    "code": a["code"], "terme": a["terme"],
                    "definition": verbaliser(a["definition"]),
                    "logique": verbaliser(a["logique"]),
                    "mnemo": verbaliser(a["mnemo"]),
                }
                for a in hc.get("anomalies_elementaires", [])
            ],
            "regroupement_syndromique": {
                "titre": hc["regroupement_syndromique"]["titre"],
                "formule_logique": verbaliser(hc["regroupement_syndromique"]["formule_logique"]),
                "mnemo_code": hc["regroupement_syndromique"]["mnemo_code"],
                "mnemo_detail": verbaliser(hc["regroupement_syndromique"]["mnemo_detail"]),
                "explication": verbaliser(hc["regroupement_syndromique"]["explication"]),
            },
            "gradation_5_niveaux": {
                k: [
                    {"nom": it["nom"], "pourquoi": verbaliser(it["pourquoi"]), "discriminant": verbaliser(it["discriminant"])}
                    for it in lst
                ]
                for k, lst in hc.get("gradation_5_niveaux", {}).items()
            },
        }

    print("[INFO] Enrichissement Hyperclarte pas-a-pas & Gradation 5 paliers sur les 4 piliers...")
    for pil_nom, fdict in [("imagerie", f_img), ("biologie", f_bio), ("explorations", f_exp), ("strategie", f_str)]:
        for fid, fobj in fdict.items():
            if fid in hd.HYPERCLARTE_PHARES:
                fobj["methode_hyperclarte"] = verbaliser_hc(hd.HYPERCLARTE_PHARES[fid])
            else:
                fobj["methode_hyperclarte"] = hd.generer_hyperclarte_generique(
                    pil_nom, fobj["titre"], fobj.get("groupe", pil_nom),
                    fobj.get("profils", []), fobj.get("radar", {}), verbaliser
                )

    premisse_out = {}
    for pk, pv in hd.PREMISSE_4_PILIERS.items():
        premisse_out[f"p_{pk}"] = {
            "id": pv["id"],
            "titre": pv["titre"],
            "logique_globale": verbaliser(pv["logique_globale"]),
            "mnemo_code": pv["mnemo_code"],
            "mnemo_explication": verbaliser(pv["mnemo_explication"]),
            "regles": [
                {
                    "axe": r["axe"], "classe": r["classe"],
                    "logique": verbaliser(r["logique"]),
                    "mnemo": verbaliser(r["mnemo"]),
                }
                for r in pv["regles"]
            ],
        }
    gloss_out = {
        gk: {
            "terme": gv["terme"],
            "definition": verbaliser(gv["definition"]),
            "logique": verbaliser(gv["logique"]),
            "mnemo": verbaliser(gv["mnemo"]),
        }
        for gk, gv in hd.GLOSSAIRE_WHY_PARA.items()
    }

    (OUT / "premisse.json").write_text(json.dumps(premisse_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "glossaire_why.json").write_text(json.dumps(gloss_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "catalogue.json").write_text(json.dumps(catalogue, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "pilier_imagerie.json").write_text(json.dumps(f_img, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "pilier_biologie.json").write_text(json.dumps(f_bio, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "pilier_explorations.json").write_text(json.dumps(f_exp, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "pilier_strategie.json").write_text(json.dumps(f_str, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("[DONE] Poste Paraclinique V2 genere :", catalogue["meta"])


if __name__ == "__main__":
    main()
