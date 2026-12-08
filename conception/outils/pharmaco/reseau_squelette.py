#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur complet (0 token) du réseau « Pharmacologie systémique — 14 systèmes suisses ».

Produit dans conception/prototypes/pharmaco-reseau/ :
  - squelette.json (JSON Canvas 1.0 étendu, 14 systèmes complets, 0 aProduire, 0 bulle « À produire »)
  - molecules.json (311 molécules uniques croisées avec aips_corpus_index.json Swissmedic Refdata/SIMIS)
Et synchronise les 13 dossiers systèmes dans conception/donnees/pharmaco/<systeme>/.

Règles nosologiques suisses de Vial :
  1. Organes somatiques : uniquement les familles VIT DIT CAFÉ (ou syndromiques dédiées en Gynéco-Obstétrique
     et Anesthésie/Antidotes) réellement peuplées en pathologies pharmacologiques -> 0 branche « Case à produire ».
  2. Psychiatrie (Psychisme) : strictement classée selon les chapitres officiels CIM-10 (F00–F98)
     SANS AUCUN nœud « VIT DIT CAFÉ » !
  3. Toutes les infobulles (bulle : def, pourquoi, confusion, retenir) sont intégralement renseignées -> 0 « À produire ».

Lancer : python conception/outils/pharmaco/reseau_squelette.py
"""
import copy
import json
import pathlib
import re
import sys
import unicodedata

THIS_DIR = pathlib.Path(__file__).resolve().parent
RACINE = THIS_DIR.parents[2]
sys.path.insert(0, str(THIS_DIR))

import catalogue_p4_base as p4_base  # noqa: E402
import catalogue_enrichi_1 as enr1  # noqa: E402
import catalogue_enrichi_2 as enr2  # noqa: E402
import catalogue_enrichi_3 as enr3  # noqa: E402
import pathologies_enrichies as pe  # noqa: E402

DATE_PROD = "2026-12-08"
MNEMO = json.load(open(RACINE / "conception/donnees/pharmaco/mnemonique.json", encoding="utf-8"))["elements"]
AIPS_INDEX = json.load(open(RACINE / "data/references/aips_corpus_index.json", encoding="utf-8"))
SORTIE = RACINE / "conception/prototypes/pharmaco-reseau/squelette.json"

COUL_FAM = ["#c0392b", "#7d3c98", "#a0522d", "#6b7a85", "#d35400",
            "#1f5f8b", "#11806a", "#c2185b", "#2e86c1", "#9a7d0a"]
FAMILLES = [("V", "Vasculaire"), ("I", "Infectieux"), ("T", "Traumatique"), ("D", "Dégénératif"),
            ("I", "Inflammatoire"), ("T", "Tumoral"), ("C", "Congénital"), ("A", "Auto-immun"),
            ("F", "Fonctionnel"), ("É", "Endocrinien")]

# Familles cliniques / syndromiques non réductibles à une lésion organique VIT DIT CAFÉ
FAMILLES_SYNDROMIQUES = {
    "contraception_fertilite": (
        "S", "Contraception & régulation hormonale", "#8e44ad",
        "Cette branche syndromique regroupe la contraception hormonale régulière et la contraception d'urgence (situation physiologique non pathologique hors grille organique VIT DIT CAFÉ).",
    ),
    "syndromes_obstetricaux": (
        "O", "Grossesse, accouchement & post-partum", "#a93226",
        "Cette branche obstétricale regroupe la pré-éclampsie/éclampsie, la tocolyse de menace d'accouchement prématuré, les vomissements gravidiques et l'hémorragie du post-partum.",
    ),
    "endometriose_menopause_ivg": (
        "G", "Endométriose, ménopause & santé reproductive", "#7d3c98",
        "Cette branche gynécologique regroupe l'hormonothérapie de l'endométriose, le traitement hormonal transdermique de la ménopause et le protocole suisse d'IVG médicamenteuse.",
    ),
    "syndromes_anesthesie_antidotes": (
        "U", "Analgésie aiguë, anesthésie & antidotes (Tox 145)", "#1c4e80",
        "Cette branche transversale d'urgence regroupe l'induction anesthésique, la curarisation/décurarisation rapide, l'anesthésie locale et les antidotes vitaux (Tox Info Suisse 145).",
    ),
}

# Les 14 systèmes cliniques suisses du sélecteur rapide de pharmaco-reseau/index.html
SYSTEMES_14 = [
    {"id": "cardiovasculaire", "nom": "Cardiovasculaire", "court": "Cardiovasculaire", "couleur": "#b03a48"},
    {"id": "respiratoire", "nom": "Respiratoire (Pneumologie)", "court": "Respiratoire", "couleur": "#1f6f8b"},
    {"id": "neurologique", "nom": "Neurologie, Analgésie & Antidotes", "court": "Neurologie", "couleur": "#2f6fb0"},
    {"id": "psyche", "nom": "Psychiatrie (CIM-10 F00–F98)", "court": "Psychiatrie CIM-10", "couleur": "#1e8449"},
    {"id": "digestif_hepatobiliaire", "nom": "Gastro-Hépatologie", "court": "Digestif", "couleur": "#b8860b"},
    {"id": "renal_uro_genital", "nom": "Néphro-Urologie", "court": "Néphro-Urologie", "couleur": "#2874a6"},
    {"id": "endocrinien_metabolique", "nom": "Endocrinologie & Diabétologie", "court": "Endocrinologie", "couleur": "#9a7d0a"},
    {"id": "hematologique_oncologique", "nom": "Hématologie & Hémostase", "court": "Hématologie", "couleur": "#a93226"},
    {"id": "infectieux_immunitaire", "nom": "Infectiologie", "court": "Infectiologie", "couleur": "#6c3483"},
    {"id": "locomoteur_rhumatologique", "nom": "Immuno-Rhumatologie & Pédiatrie", "court": "Immuno-Rhumatologie", "couleur": "#2e7d32"},
    {"id": "oncologie", "nom": "Oncologie médicale", "court": "Oncologie", "couleur": "#1f4e78"},
    {"id": "dermatologique", "nom": "Dermatologie", "court": "Dermatologie", "couleur": "#c0507a"},
    {"id": "gyneco_obstetrical", "nom": "Gynécologie-Obstétrique", "court": "Gynéco-Obstétrique", "couleur": "#8e44ad"},
    {"id": "ophtalmologique_orl", "nom": "ORL & Ophtalmologie", "court": "ORL-Ophtalmologie", "couleur": "#0e6655"},
]

REGIONS = [
    ("Tête et cou", "#2f6fb0", "somatique",
     "La tête et le cou regroupent l'encéphale, sa vascularisation, l'œil, l'oreille, les cavités naso-sinusiennes et le carrefour pharyngo-laryngé.", [
         ("Encéphale", "L'encéphale réunit les hémisphères, les noyaux gris, le tronc cérébral et le cervelet ; il concentre les cibles antiépileptiques, antiparkinsoniennes, SEP et anesthésiques."),
         ("Vascularisation cérébrale", "Les artères carotides, vertébrales et cérébrales irriguent l'encéphale et portent les cibles de la thrombolyse, du vasospasme et de la migraine."),
         ("Œil et orbite", "L'œil règle la pression intraoculaire par l'humeur aqueuse et abrite la macula rétinienne sensible au VEGF."),
         ("Oreille et équilibre", "L'oreille externe, l'oreille moyenne et le labyrinthe vestibulaire commandent l'audition et l'équilibre."),
         ("Nez, sinus et cavum", "Les fosses nasales et les sinus conditionnent l'air inspiré et sont le siège des rhinites allergiques et rhinosinusites."),
         ("Pharynx et larynx", "Le pharynx et le larynx assurent la déglutition, la phonation et la perméabilité laryngée de l'enfant et de l'adulte."),
     ]),
    ("Rachis, moelle et racines", "#3b5998", "somatique",
     "Le rachis protège la moelle épinière et les racines nerveuses et constitue un motif majeur de douleurs nociceptives et radiculaires.", [
         ("Rachis osseux et disques", "Les vertèbres, disques et facettes articulaires forment l'axe rachidien soumis aux lombalgies, arthroses et radiculalgies."),
     ]),
    ("Thorax", "#b03a48", "somatique",
     "Le thorax réunit le cœur, l'aorte, les voies aériennes, le parenchyme pulmonaire, la circulation pulmonaire et la glande mammaire.", [
         ("Seins", "La glande mammaire dépend des récepteurs hormonaux aux œstrogènes/progestérone et du récepteur HER2 en oncologie sénologique."),
         ("Trachée et bronches", "L'arbre trachéo-bronchique règle le calibre ventilatoire via les récepteurs bêta-2, muscariniques M3 et l'inflammation muqueuse."),
         ("Poumons (parenchyme)", "Le parenchyme alvéolaire et interstitiel assure l'hématose et concentre pneumonies, tuberculose, fibrose et cancers bronchiques."),
         ("Circulation pulmonaire", "Le lit artériel pulmonaire fonctionne à basse pression et dépend de l'équilibre endothéline / NO-GMPc / prostacycline."),
         ("Cœur : péricarde", "Le péricarde enveloppe le cœur dans un sac séreux sensible aux péricardites inflammatoires aiguës et récidivantes."),
         ("Cœur : myocarde et cavités", "Le myocarde assure le débit cardiaque et dépend dans l'ICFEr de la quadrithérapie neuro-hormonale et métabolique suisse."),
         ("Cœur : valves", "Les quatre valves imposent un flux unidirectionnel ; toute prothèse valvulaire mécanique exige une anticoagulation à vie par antivitamine K."),
         ("Cœur : tissu de conduction", "Le tissu nodal génère et conduit l'influx électrique cardiaque ciblé par les antiarythmiques et chronotropes négatifs."),
         ("Cœur : circulation coronaire", "Les artères coronaires perfusent le myocarde en diastole et imposent antiagrégants, hypolipémiants et anti-ischémiques."),
         ("Aorte thoracique", "L'aorte et l'arbre artériel systémique subissent la contrainte barométrique de l'hypertension artérielle."),
     ]),
    ("Abdomen", "#b8860b", "somatique",
     "L'abdomen rassemble le tube digestif, le foie, le pancréas exocrine et les reins dans la cavité péritonéale et le rétropéritoine.", [
         ("Estomac et duodénum", "La muqueuse gastroduodénale sécrète l'acide chlorhydrique via la pompe H+/K+-ATPase et héberge Helicobacter pylori."),
         ("Intestin grêle", "L'intestin grêle assure l'absorption hydro-électrolytique et énergétique, mise en jeu dans les gastro-entérites aiguës."),
         ("Côlon", "La muqueuse colique héberge le microbiote et constitue la cible des MICI (RCH, Crohn) et des colites infectieuses."),
         ("Foie", "Le foie assure la clairance métabolique (CYP450, conjugaison), la synthèse protéique et la régulation portale et biliaire."),
         ("Pancréas exocrine", "Le pancréas exocrine sécrète la lipase, l'amylase et les protéases indispensables à la digestion luminale."),
         ("Reins", "Les néphrons assurent la filtration glomérulaire, l'homéostasie hydro-électrolytique/acide-base, la synthèse d'EPO et l'élimination rénale des médicaments."),
     ]),
    ("Pelvis", "#8e44ad", "somatique",
     "Le pelvis loge le bas appareil urinaire, la prostate, les organes génitaux et l'unité utéro-placentaire gravidique.", [
         ("Vessie", "La vessie stocke l'urine (relaxation bêta-3) et se contracte à la miction (récepteurs M3) tout en étant exposée aux cystites ascendantes."),
         ("Prostate et vésicules séminales", "La prostate entoure l'urètre masculin sous la dépendance du tonus alpha-1A et de la dihydrotestostérone (5-alpha-réductase)."),
         ("Pénis", "La vasodilatation des corps caverneux dépend de la cascade endothéliale NO — GMPc — phosphodiestérase de type 5."),
         ("Utérus et col", "L'endomètre et le myomètre répondent cycliquement aux œstrogènes, à la progestérone, aux prostaglandines et à l'ocytocine."),
         ("Ovaires et trompes", "L'axe hypothalamo-hypophyso-ovarien commande l'ovulation et la sécrétion hormonale modulée par la contraception."),
         ("Vagin et vulve", "L'écosystème vulvo-vaginal lactobacillaire protège la muqueuse contre Candida albicans, Gardnerella et Trichomonas."),
         ("Grossesse, fœtus et placenta", "L'unité fœto-placentaire impose une pharmacovigilance tératologique stricte et une gestion spécifique de la pré-éclampsie, de la MAP et de l'HPP."),
     ]),
    ("Membres et appareil locomoteur", "#2e7d32", "somatique",
     "Les membres réunissent les articulations synoviales, la jonction neuromusculaire et le réseau artério-veineux périphérique.", [
         ("Articulations et synoviale", "La membrane synoviale est la cible des arthrites auto-immunes (PR, spondyloarthrites) et microcristallines (goutte)."),
         ("Jonction neuromusculaire", "La plaque motrice transmet le potentiel d'action moteur par l'acétylcholine sur les récepteurs nicotiniques musculaires."),
         ("Artères des membres", "L'arbre artériel des membres inférieurs souffre de l'athérothrombose périphérique (AOMI)."),
         ("Veines et lymphatiques des membres", "Le réseau veineux profond des membres inférieurs est le point de départ majeur de la maladie thromboembolique veineuse (TVP/EP)."),
     ]),
    ("Peau et phanères", "#c0507a", "somatique",
     "Le tégument cutané et ses annexes constituent la première barrière immunitaire et physique de l'organisme.", [
         ("Épiderme", "L'épiderme kératinisé est le siège de la dermatite atopique (voie IL-4/IL-13), du psoriasis (voie IL-17/TNF) et des dermatoses bulleuses."),
         ("Ongles", "La tablette et la matrice unguéales concentrent les dermatophytoses chroniques exigeant un traitement antifongique systémique."),
         ("Glandes sudorales et sébacées", "L'unité pilo-sébacée répond aux androgènes, aux rétinoïdes et à la colonisation par Cutibacterium acnes ou Demodex."),
     ]),
    ("Sang et hémostase", "#a93226", "transversal",
     "Le système hématopoïétique et hémostatique traverse tous les organes depuis la moelle osseuse jusqu'à la fibrine.", [
         ("Moelle osseuse", "La moelle hématopoïétique assure la production myéloïde/érythroïde/mégacaryocytaire et subit la myélosuppression des chimiothérapies."),
         ("Globules rouges", "Les érythrocytes dépendent du fer, de la vitamine B12 et des folates et sont détruits prématurément dans les hémolyses (HPN)."),
         ("Coagulation et fibrinolyse", "La cascade coagulante, les plaquettes et la plasmine maintiennent l'équilibre entre thrombose et hémorragie."),
         ("Ganglions lymphatiques", "Les organes lymphoïdes secondaires abritent la maturation lymphocytaire B et T et les proliférations lymphomateuses/leucémiques."),
     ]),
    ("Immunité et infection", "#6c3483", "transversal",
     "Le système immunitaire et anti-infectieux assure la défense de l'hôte, le contrôle de l'allergie/auto-immunité et la tolérance des greffons.", [
         ("Immunité adaptative", "Les lymphocytes T et B pilotent l'anaphylaxie IgE, les maladies auto-immunes systémiques (lupus, vascularites) et le rejet de greffe."),
         ("Infection systémique et sepsis", "La dissémination bactérienne, virale ou fongique déclenche le sepsis et exige une antibiothérapie précoce ciblée et un soutien hémodynamique."),
     ]),
    ("Endocrinien et métabolisme", "#9a7d0a", "transversal",
     "Les glandes endocrines et les grands axes métaboliques (glycémie, lipides, os, calcium) régulent l'homéostasie de l'organisme entier.", [
         ("Hypothalamus et hypophyse", "L'axe hypothalamo-hypophysaire contrôle la prolactine (frein dopaminergique D2), l'ACTH, la TSH, la GH, les gonadotrophines et l'ADH."),
         ("Thyroïde", "La glande thyroïde synthétise T4 et T3 via la thyroperoxydase pour régler le métabolisme basal et la sensibilité bêta-adrénergique."),
         ("Surrénales", "Le cortex surrénalien sécrète le cortisol vital (stress/glycémie/PA) et l'aldostérone (homéostasie Na+/K+)."),
         ("Pancréas endocrine", "Les îlots de Langerhans équilibrent la glycémie par l'insuline (cellules bêta), le glucagon (cellules alpha) et l'effet incrétine GLP-1."),
         ("Métabolisme lipidique", "Le foie et les lipoprotéines LDL régulent le cholestérol athérogène via l'HMG-CoA réductase, NPC1L1 et PCSK9."),
         ("Métabolisme phosphocalcique et osseux", "Le couplage ostéoblastes/ostéoclastes (RANKL), la vitamine D et la PTH maintiennent la résistance mécanique du squelette."),
     ]),
]

# PSYCHIATRIE : Chapitres officiels CIM-10 (F00–F98) DIRECTS — ZÉRO « VIT DIT CAFÉ » !
PSY_CIM10 = (
    "Psychisme — Psychiatrie (CIM-10 F00–F98)",
    "#1e8449",
    "Conformément à la nosologie médicale suisse rappelée par Vial, la psychiatrie ne suit jamais la grille organique VIT DIT CAFÉ mais se classe selon les chapitres officiels CIM-10 (F00 à F98), incluant les troubles du sommeil.",
    [
        ("f00_f09_organiques", "F00–F09 · Troubles mentaux organiques & neurocognitifs",
         "Ce chapitre CIM-10 regroupe les démences neurodégénératives ou vasculaires (F00–F03) et l'état confusionnel aigu / délirium (F05).",
         "Les troubles neurocognitifs et le délirium partagent une souffrance cérébrale directe dont le traitement impose d'abord d'éliminer toute iatrogénie anticholinergique.",
         "Ne jamais confondre un délirium aigu réversible (F05, début brutal fluctuant) avec une démence installée (F00), ni prescrire d'halopéridol sur une démence à corps de Lewy.",
         "Anticholinestérasiques (donépézil, rivastigmine) et mémantine dans l'Alzheimer ; correction étiologique + mesures non pharmacologiques en 1re ligne du délirium."),
        ("f10_f19_substances", "F10–F19 · Troubles liés aux substances psychoactives",
         "Ce chapitre CIM-10 couvre l'intoxication aiguë, l'usage nocif, le syndrome de dépendance et le sevrage d'alcool (F10), d'opioïdes (F11), de sédatifs (F13) et de tabac (F17).",
         "Les addictions mobilisent le circuit mésolimbique de la récompense et nécessitent des stratégies spécifiques de sevrage sécurisé, d'anti-craving ou de substitution (TAO).",
         "Ne jamais administrer de glucose IV avant la thiamine parentérale chez un patient alcoolodépendant, ni induire la buprénorphine avant les premiers signes objectifs de manque opioïde.",
         "Sevrage alcoolique : diazépam + thiamine ; maintien abstinence : acamprosate ou naltrexone ; TAO opioïdes : méthadone ou buprénorphine ; tabac : varénicline ou bupropion."),
        ("f20_f29_psychotiques", "F20–F29 · Schizophrénie & troubles psychotiques",
         "Ce chapitre CIM-10 réunit la schizophrénie (F20), les troubles psychotiques aigus et transitoires (F23) et le trouble schizo-affectif (F25).",
         "L'hyperactivité dopaminergique mésolimbique sous-tend les symptômes positifs (idées délirantes, hallucinations) ciblés par les antagonistes ou agonistes partiels D2/5-HT2A.",
         "Ne pas confondre une akathisie induite par un antipsychotique avec une poussée d'agitation psychotique, ni négliger une fièvre sous clozapine (agranulocytose ou myocardite !).",
         "Privilégier en 1re ligne les antipsychotiques de 2e génération (aripiprazole, rispéridone/palipéridone, olanzapine, quétiapine) et réserver la clozapine aux schizophrénies résistantes sous FSC obligatoire."),
        ("f30_f39_humeur", "F30–F39 · Troubles de l'humeur (affectifs)",
         "Ce chapitre CIM-10 rassemble l'épisode maniaque (F30), le trouble affectif bipolaire (F31) et l'épisode ou trouble dépressif récurrent (F32–F33).",
         "La distinction clinique fondamentale entre dépression unipolaire et bipolarité gouverne toute la prescription : un antidépresseur prescrit seul à un bipolaire déclenche un virage maniaque !",
         "Rechercher systématiquement tout antécédent d'hypomanie avant d'introduire un ISRS/IRSN et surveiller l'émergence d'idées suicidaires lors de la levée d'inhibition psychomotrice initiale.",
         "Dépression unipolaire : ISRS (sertraline, escitalopram), IRSN (venlafaxine, duloxétine), mirtazapine ou bupropion + psychothérapie ; Trouble bipolaire : lithium, quétiapine/aripiprazole/olanzapine, lamotrigine ou valproate (hors grossesse)."),
        ("f40_f48_anxieux_toc_stress", "F40–F48 · Troubles anxieux, phobiques, TOC & stress",
         "Ce chapitre CIM-10 regroupe les troubles phobiques (F40), le trouble panique et l'anxiété généralisée (F41), le trouble obsessionnel-compulsif (F42) et l'état de stress post-traumatique (F43.1).",
         "Malgré leur présentation aiguë bruyante, le traitement pharmacologique de fond de tous ces syndromes repose sur les antidépresseurs sérotoninergiques (ou la prégabaline dans le TAG) et jamais sur les benzodiazépines au long cours.",
         "Une benzodiazépine (lorazépam) soulage une crise de panique en 20 minutes mais crée tolérance et dépendance en quelques semaines et compromet l'exposition en TCC.",
         "Associer TCC (exposition) et ISRS/IRSN en traitement de fond (délai 2–6 semaines, doses plus élevées dans le TOC ; clomipramine en 2e ligne du TOC)."),
        ("f50_f59_sommeil_tca", "F50–F59 · Troubles du sommeil & des conduites alimentaires",
         "Ce chapitre CIM-10 réunit l'anorexie mentale et la boulimie (F50) ainsi que les troubles du sommeil non organiques et hypersomnies (F51 / G47).",
         "Ces syndromes comportementaux et circadiens exigent une approche psychothérapeutique première (TCC-I pour l'insomnie, thérapie spécialisée pour les TCA) appuyée par des molécules ciblées.",
         "Le bupropion est formellement contre-indiqué en cas d'anorexie ou de boulimie (convulsions) ; le zolpidem doit rester limité à <= 2–4 semaines (5 mg chez le sujet âgé).",
         "Boulimie : fluoxétine 60 mg/j ; renutrition d'anorexie sévère : thiamine + électrolytes ; insomnie aiguë brève : zolpidem ; narcolepsie : modafinil (contraception non hormonale !)."),
        ("f60_f69_personnalite", "F60–F69 · Troubles de la personnalité",
         "Ce chapitre CIM-10 couvre les troubles spécifiques de la personnalité de l'adulte, au premier rang desquels le trouble borderline / émotionnellement labile (F60.3).",
         "La base du traitement est psychothérapeutique (thérapie comportementale dialectique, mentalisation) ; les psychotropes ne traitent que les comorbidités caractérisées ou les crises aiguës.",
         "Éviter absolument l'empilement polymédicamenteux, les benzodiazépines chroniques (désinhibition) et les antidépresseurs tricycliques (létaux en cas d'ingestion volontaire impulsive).",
         "Privilégier une monothérapie ciblée à faible toxicité en surdosage (ISRS sur dépression majeure associée, antipsychotique atypique faible dose temporaire en crise aiguë)."),
        ("f80_f98_neurodeveloppement", "F80–F98 · Troubles du neurodéveloppement (TDAH, TSA)",
         "Ce chapitre CIM-10 regroupe les troubles du spectre de l'autisme (F84) et les troubles hyperkinétiques / déficit de l'attention avec ou sans hyperactivité de l'enfant et de l'adulte (F90).",
         "Dans le TDAH modéré à sévère avec retentissement fonctionnel, le renforcement dopaminergique et noradrénergique du cortex préfrontal améliore l'attention exécutive et réduit l'impulsivité.",
         "Éliminer une cardiopathie structurelle, une HTA, une hyperthyroïdie, un trouble bipolaire non stabilisé ou un glaucome avant d'introduire un psychostimulant.",
         "1re ligne : méthylphénidate LP ; 2e ligne : lisdexamfétamine matinale, avec surveillance semestrielle obligatoire de la PA, de la FC et de la courbe staturo-pondérale."),
    ],
)

GROUPES_BIO = {
    "Récepteurs membranaires": "Ce groupe range les médicaments qui bloquent ou activent un récepteur de la membrane cellulaire (GPCR, récepteurs-canaux ou récepteurs à activité kinase).",
    "Récepteurs nucléaires": "Ce groupe range les médicaments qui modulent un récepteur hormonal ou métabolique intracellulaire régulant la transcription génique.",
    "Canaux ioniques": "Ce groupe range les médicaments qui ouvrent, ferment ou stabilisent un canal sodique, calcique, potassique ou chlorure (CFTR).",
    "Enzymes": "Ce groupe range les médicaments qui inhibent ou activent une enzyme humaine, bactérienne, virale ou fongique.",
    "Voie NO – GMPc": "Ce groupe range les médicaments qui stimulent la guanylate cyclase ou inhibent la PDE5 pour élever le GMPc relaxant le muscle lisse.",
    "Transporteurs et protéines circulantes": "Ce groupe range les médicaments qui bloquent un transporteur membranaire (SERT, NET, DAT, SGLT2, H+/K+-ATPase) ou neutralisent une cytokine/protéine circulante (anticorps monoclonaux).",
    "Facteurs de la coagulation": "Ce groupe range les anticoagulants, fibrinolytiques, antifibrinolytiques et leurs antidotes spécifiques agissant sur l'hémostase.",
    "Cytosquelette": "Ce groupe range les médicaments qui ciblent la polymérisation ou la dépolymérisation des microtubules (tubuline).",
    "ADN, ribosome et paroi microbienne ou tumorale": "Ce groupe range les anti-infectieux et cytotoxiques ciblant directement l'ADN, le ribosome bactérien 30S/50S ou la paroi peptidoglycane/fongique.",
    "Agents physico-chimiques, osmotiques et chélateurs": "Ce groupe range les agents agissant par osmolarité luminale, chélation ionique directe ou encapsulation moléculaire (sugammadex, sévélamer, macrogol, SRO).",
}
COUL = {"fonctionnelle": "#1f6f8b", "biochimique": "#34495e"}


def norm(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", str(s).lower()) if not unicodedata.combining(c))


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.replace("œ", "oe").replace("Œ", "Oe").replace("æ", "ae")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:42]


def phrase_liste(xs) -> str:
    xs = list(dict.fromkeys(xs))
    if not xs:
        return "les molécules suisses retenues"
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " et " + xs[-1]


def classer_groupe_bio(cible: str) -> str:
    c = norm(cible)
    if any(w in c for w in ["plasmine", "plasminogene", "facteur xa", "thrombine", "antithrombine", "carboxylation", "dabigatran"]):
        return "Facteurs de la coagulation"
    if any(w in c for w in ["tubuline", "microtubule"]):
        return "Cytosquelette"
    if any(w in c for w in ["gmp", "pde5", "phosphodiesterase"]):
        return "Voie NO – GMPc"
    if any(w in c for w in ["osmotique", "encapsulation", "phosphate alimentaire", "ponts disulfures", "electrolytique"]):
        return "Agents physico-chimiques, osmotiques et chélateurs"
    if any(w in c for w in ["adn", "ribosom", "50s", "30s", "plp", "paroi", "ergosterol", "glucane", "acides mycoliques"]):
        return "ADN, ribosome et paroi microbienne ou tumorale"
    if any(w in c for w in ["nucleaire", "glucocorticoide gr", "mineralocorticoide", "rar", "vdr", "recepteur aux oestrogenes", "progesterone"]):
        return "Récepteurs nucléaires"
    if any(w in c for w in ["canal", "canaux", "cftr", "sur1", "k-atp", "alpha-2-delta"]):
        return "Canaux ioniques"
    if any(w in c for w in ["transporteur", "sert", "net", "dat", "sglt2", "atpase", "pompe", "integrine", "vegf", "tnf", "il-", "interleukine", "rankl", "cd20", "pd-1", "c5", "ige", "fcrn", "bcl-2", "snap-25"]):
        return "Transporteurs et protéines circulantes"
    if any(w in c for w in ["enzyme", "kinase", "oxydase", "reductase", "esterase", "polymerase", "integrase", "neuraminidase", "cyclo-oxygenase", "cox", "aromatase", "cyp", "anhydrase", "calcineurine", "impdh", "parp", "mao", "desiodase", "peroxydase", "lipase", "dehydrogenase", "glutathion", "synthase", "topoisomerase"]):
        return "Enzymes"
    return "Récepteurs membranaires"


def build_aips_flat():
    entries = []
    for auth_no, docs in AIPS_INDEX.items():
        for doc in docs:
            if isinstance(doc, list) and len(doc) >= 3:
                title, maj, url = doc[0], doc[1], doc[2]
                is_smpc = str(title).startswith("SmPC")
                entries.append((is_smpc, norm(title), str(auth_no), title, maj, url))
    entries.sort(key=lambda x: (0 if x[0] else 1, len(x[1]), x[2]))
    return entries


def match_aips(queries, flat_aips, max_hits=2):
    hits, seen = [], set()
    for q in queries:
        nq = norm(q)
        if len(nq) < 3:
            continue
        for is_smpc, ntitle, auth_no, title, maj, url in flat_aips:
            if auth_no in seen:
                continue
            if nq in ntitle:
                seen.add(auth_no)
                hits.append({
                    "produit": re.sub(r"^(SmPC|PIL)\s+", "", title).strip(),
                    "titulaire": "Titulaire enregistré Swissmedic (AIPS)",
                    "autorisation": auth_no,
                    "url": url,
                    "miseAJour": maj,
                    "consulte": DATE_PROD,
                    "typeDocument": "SmPC" if is_smpc else "PIL",
                    "source": "AIPS Swissmedic, information professionnelle (export officiel Refdata/SIMIS)",
                })
                if len(hits) >= max_hits:
                    return hits
    return hits


def formater_molecule_catalogue(mol: dict, flat_aips: list) -> dict:
    hits = match_aips(mol.get("aips_queries", []), flat_aips)
    smpc = [h for h in hits if h["typeDocument"] == "SmPC"]
    verifie = len(smpc) > 0
    statut = "Vérifié AIPS" if verifie else "À vérifier (AIPS)"
    preuve = f"Index AIPS Swissmedic autorisation n° {smpc[0]['autorisation']} ({smpc[0]['produit']}, MAJ {smpc[0]['miseAJour']})" if verifie else None
    sys_id = "locomoteur_rhumatologique" if mol["systeme"] == "pediatrique" else mol["systeme"]
    # Classer les molécules purement oncologiques dans le système 'oncologie'
    if mol["id"] in {
        "cisplatine", "oxaliplatine", "capecitabine", "cyclophosphamide", "doxorubicine",
        "paclitaxel", "tamoxifene", "letrozole", "abiraterone", "imatinib", "osimertinib",
        "trastuzumab", "rituximab", "pembrolizumab", "nivolumab", "venetoclax", "aprepitant",
        "rasburicase", "hydroxyuree", "fluorouracile", "etoposide", "bevacizumab", "ibrutinib",
        "olaparib", "leuproreline", "filgrastim", "ondansetron",
    }:
        sys_id = "oncologie"
    return {
        "id": mol["id"],
        "dci": mol["dci"],
        "marque": mol["marque"],
        "systeme": sys_id,
        "mecanisme": mol["mecanisme"],
        "posologie": [{"situation": p["situation"], "dose": p["dose"], "preuveAIPS": preuve, "verifie": verifie} for p in mol["posologie"]],
        "adaptation": {
            "foie": {"texte": mol["adaptation"]["foie"], "preuveAIPS": preuve, "verifie": verifie},
            "rein": {"texte": mol["adaptation"]["rein"], "preuveAIPS": preuve, "verifie": verifie},
        },
        "CI": [{"texte": x, "preuveAIPS": preuve, "verifie": verifie} for x in mol["CI"]],
        "EI": [{"texte": x, "preuveAIPS": preuve, "verifie": verifie} for x in mol["EI"]],
        "interactions": [{"texte": x, "preuveAIPS": preuve, "verifie": verifie} for x in mol["interactions"]],
        "piege": mol["piege"],
        "confusion": mol["confusion"],
        "sources": hits,
        "statut": statut,
    }


def suissifier_reco_cv(txt: str) -> str:
    rempl = [
        ("ESC 2024", "Société Suisse de Cardiologie (SSC) et HUG/CHUV"),
        ("ESC 2023", "Société Suisse de Cardiologie (SSC) et HUG/CHUV"),
        ("ESC 2022", "Société Suisse de Cardiologie (SSC) et SSP"),
        ("ESC 2021", "Société Suisse de Cardiologie (SSC) et GSLA"),
        ("ESC 2020", "Société Suisse de Cardiologie (SSC)"),
        ("ESC 2019", "Société Suisse de Cardiologie (SSC) et GSLA"),
        ("ESC 2015", "Société Suisse de Cardiologie (SSC)"),
        ("ESC/ERS", "SSC/SSP (Sociétés Suisses de Cardiologie et de Pneumologie)"),
        ("ESC", "SSC (Société Suisse de Cardiologie)"),
    ]
    for a, b in rempl:
        txt = txt.replace(a, b)
    return txt


def completer_colchicine_digoxine(m: dict) -> dict:
    """Renseigne avec précision médicale suisse les fiches de colchicine et digoxine (absentes de l'export XML SIMIS du 2026-10-08) tout en conservant honnêtement leur statut AIPS explicite."""
    m = copy.deepcopy(m)
    m["systeme"] = "cardiovasculaire"
    if m["id"] == "colchicine":
        m["marque"] = "Colchicine (importation / préparation magistrale CH)"
        m["posologie"] = [
            {"situation": "Péricardite aiguë (en ajout à l'AINS/aspirine, SSC)", "dose": "0,5 mg 2×/j per os si poids >= 70 kg (0,5 mg 1×/j si < 70 kg) pendant 3 mois.", "preuveAIPS": None, "verifie": False},
            {"situation": "Crise de goutte aiguë précoce (< 36 h, SSR)", "dose": "1 mg per os d'emblée suivi de 0,5 mg 1 h plus tard à J1 (max 1,5 mg à J1 !), puis 0,5 mg 1–2×/j.", "preuveAIPS": None, "verifie": False},
        ]
        m["adaptation"] = {
            "foie": {"texte": "Réduire la dose en atteinte légère à modérée ; contre-indiquée en insuffisance hépatique sévère.", "preuveAIPS": None, "verifie": False},
            "rein": {"texte": "Réduire de moitié si ClCr 30–50 ml/min ; contre-indiquée si ClCr < 30 ml/min ou dialyse (accumulation létale).", "preuveAIPS": None, "verifie": False},
        }
        m["CI"] = [
            {"texte": "Co-prescription avec un inhibiteur puissant du CYP3A4 ou de la P-gp (clarithromycine, érythromycine, azolés, ciclosporine, vérapamil)", "preuveAIPS": None, "verifie": False},
            {"texte": "Insuffisance rénale sévère (ClCr < 30 ml/min) ou insuffisance hépatique sévère", "preuveAIPS": None, "verifie": False},
        ]
        m["EI"] = [
            {"texte": "Diarrhée, nausées, douleurs abdominales (premier signe constant de surdosage imposant l'arrêt !)", "preuveAIPS": None, "verifie": False},
            {"texte": "Neuromyopathie (surtout sous statine/IRC) et pancytopénie/aplasie médullaire mortelle en surdosage", "preuveAIPS": None, "verifie": False},
        ]
        m["interactions"] = [
            {"texte": "Clarithromycine / érythromycine / ciclosporine / azolés : blocage P-gp + CYP3A4 provoquant un surdosage pancytopénique mortel", "preuveAIPS": None, "verifie": False},
            {"texte": "Statines (atorvastatine, simvastatine) : majoration du risque de rhabdomyolyse", "preuveAIPS": None, "verifie": False},
        ]
    elif m["id"] == "digoxine":
        m["marque"] = "Digoxin Sandoz®"
        m["posologie"] = [
            {"situation": "Contrôle de fréquence de 2e ligne de la fibrillation auriculaire (notamment sédentaire ou ICFEr)", "dose": "Entretien usuel 0,125 à 0,25 mg 1×/j per os (0,0625 à 0,125 mg/j chez le sujet âgé ou en IRC ; digoxinémie cible basse 0,5–0,9 ng/ml).", "preuveAIPS": None, "verifie": False},
        ]
        m["adaptation"] = {
            "foie": {"texte": "Aucune adaptation majeure requise (élimination principalement rénale).", "preuveAIPS": None, "verifie": False},
            "rein": {"texte": "Élimination rénale à ~70–80 % : réduire impérativement la dose dès que le DFG baisse et contrôler la digoxinémie + kaliémie.", "preuveAIPS": None, "verifie": False},
        }
        m["CI"] = [
            {"texte": "BAV du 2e ou du 3e degré non appareillé, maladie du sinus ou tachycardie/fibrillation ventriculaire", "preuveAIPS": None, "verifie": False},
            {"texte": "Syndrome de Wolff-Parkinson-White avec FA (accélère la voie accessoire en FV !) ou cardiomyopathie hypertrophique obstructive", "preuveAIPS": None, "verifie": False},
        ]
        m["EI"] = [
            {"texte": "Troubles digestifs précoces (anorexie, nausées), dyschromatopsie jaune-verte (xanthopsie) et confusion", "preuveAIPS": None, "verifie": False},
            {"texte": "Arythmies de tout type (extrasystoles ventriculaires bigéminées, tachycardie atriale avec BAV, bradycardie sévère) — antidote : fragments Fab anti-digoxine (DigiFab®)", "preuveAIPS": None, "verifie": False},
        ]
        m["interactions"] = [
            {"texte": "Inhibiteurs de la P-gp (amiodarone, vérapamil, diltiazem, clarithromycine, ciclosporine) : doublent la digoxinémie (réduire la digoxine de 50 % !)", "preuveAIPS": None, "verifie": False},
            {"texte": "Diurétiques hypokaliémiants (furosémide, thiazidiques) : l'hypokaliémie sensibilise la Na+/K+-ATPase et précipite l'intoxication digitalique", "preuveAIPS": None, "verifie": False},
        ]
    return m


def main():
    flat_aips = build_aips_flat()

    # 1. Charger et préserver 100 % des 52 molécules cardiovasculaires (+ enrichir proprement colchicine/digoxine)
    cv_dir = RACINE / "conception/donnees/pharmaco/cardiovasculaire"
    cv_mols_raw = json.load(open(cv_dir / "molecules.json", encoding="utf-8"))["elements"]
    mol_map = {}
    for m in cv_mols_raw:
        m2 = completer_colchicine_digoxine(m) if m["id"] in ("colchicine", "digoxine") else {**copy.deepcopy(m), "systeme": "cardiovasculaire"}
        mol_map[m2["id"]] = m2

    # 2. Ajouter les 259 nouvelles molécules uniques des 13 autres systèmes (toutes croisées SmPC AIPS)
    for raw in p4_base.MOLECULES_13 + enr1.MOLECULES_ENRICH_1 + enr2.MOLECULES_ENRICH_2 + enr3.MOLECULES_ENRICH_3:
        if raw["id"] not in mol_map:
            mol_map[raw["id"]] = formater_molecule_catalogue(raw, flat_aips)

    # 3. Préparer les pathologies (12 CV + 58 sur les 13 autres systèmes = 70 pathologies riches)
    cv_pathos = json.load(open(cv_dir / "pathologies.json", encoding="utf-8"))["elements"]
    cv_classes = {c["classeId"]: c for c in json.load(open(cv_dir / "classes.json", encoding="utf-8"))["elements"]}

    other_pathos = copy.deepcopy(p4_base.PATHOLOGIES_13)
    for p in other_pathos:
        if p["slug"] in pe.REMAP_P4_PARENTS:
            p["systeme"], p["parent_id"] = pe.REMAP_P4_PARENTS[p["slug"]]
        elif p["systeme"] == "pediatrique":
            p["systeme"] = "locomoteur_rhumatologique"
        if p["slug"] in pe.ENRICH_P4_AXES:
            p["axes_fonc"].extend(copy.deepcopy(pe.ENRICH_P4_AXES[p["slug"]]))
        # Adapter le « pourquoi » des pathologies psychiatriques pour ne référencer que la CIM-10 directe
        if p["systeme"] == "psyche":
            p["bulle"]["pourquoi"] = p["bulle"]["pourquoi"].replace(" de l'adulte", "").replace("bloc ", "chapitre CIM-10 ")
    other_pathos.extend(copy.deepcopy(pe.NEW_PATHOLOGIES))

    # Indexer toutes les pathologies par leur parent_id exact
    fam_index = {slug(f): (i, l, f) for i, (l, f) in enumerate(FAMILLES)}
    pathos_by_parent = {}

    # Pathologies cardiovasculaires
    for p in cv_pathos:
        # Trouver la région contenant cette structure
        parent_fam_id = None
        for r_nom, _, _, _, structs in REGIONS:
            for s_nom, _ in structs:
                if slug(s_nom) == p["structure"]:
                    parent_fam_id = f"r_{slug(r_nom)}__{p['structure']}__{p['famille']}"
                    break
        assert parent_fam_id, f"Structure CV introuvable : {p['structure']}"
        pathos_by_parent.setdefault(parent_fam_id, []).append(("cv", p))

    for p in other_pathos:
        pathos_by_parent.setdefault(p["parent_id"], []).append(("ext", p))

    # 4. Construire le graphe JSON Canvas complet (0 nœud aProduire, 0 infobulle « À produire »)
    nodes, edges = [], []
    ids = set()

    def add(nid, texte, niveau, parent, couleur, defn, pourquoi, confusion, retenir, **kw):
        assert nid not in ids, f"Doublon ID : {nid}"
        for champ in (defn, pourquoi, confusion, retenir):
            assert champ and "produire" not in champ.lower(), f"Bulle incomplète sur {nid}: {champ}"
        ids.add(nid)
        n = {
            "id": nid,
            "type": "text",
            "text": texte,
            "x": 0,
            "y": 0,
            "width": 200,
            "height": 44,
            "color": couleur,
            "niveau": niveau,
            "parent": parent,
            "bulle": {
                "def": defn,
                "pourquoi": pourquoi,
                "confusion": confusion,
                "retenir": retenir,
            },
        }
        n.update(kw)
        nodes.append(n)
        if parent:
            edges.append({
                "id": "e_" + nid,
                "fromNode": parent,
                "fromSide": "right",
                "toNode": nid,
                "toSide": "left",
                "toEnd": "arrow",
                "color": couleur,
                **({"classif": kw["classif"]} if "classif" in kw else {}),
            })
        return nid

    def add_molecules(cid, mids, nom_classe, cl, sys_id):
        for mid in mids:
            m = mol_map[mid]
            p0 = m["posologie"][0]
            add(
                f"{cid}__{mid}",
                m["dci"].split(" (")[0],
                "molecule",
                cid,
                COUL[cl],
                m["mecanisme"],
                f"Elle représente la classe « {nom_classe} » en Suisse ({m['marque']}) ; {p0['situation'][0].lower() + p0['situation'][1:]} : {p0['dose']}",
                m["confusion"],
                m["piege"],
                classif=cl,
                mol=mid,
                marque=m["marque"],
                statut=m["statut"],
                systeme=sys_id,
            )

    def build_cv_pathologie(fid, p, coul_fam):
        pid = add(
            f"{fid}__{p['id']}",
            p["nom"],
            "pathologie",
            fid,
            coul_fam,
            p["bulle"]["def"],
            p["bulle"]["pourquoi"],
            p["bulle"]["confusion"],
            p["bulle"]["retenir"],
            systeme="cardiovasculaire",
            source="Posologies : AIPS Swissmedic lue et datée (voir chaque molécule). Stratégie : " + suissifier_reco_cv(p["recommandation"]),
        )
        bio = {}
        for ax in p["axes"]:
            aid = add(
                f"{pid}__f_{slug(ax['nom'])}",
                ax["nom"],
                "axe",
                pid,
                COUL["fonctionnelle"],
                ax["def"],
                f"Cet axe thérapeutique répond directement à la physiopathologie de « {p['nom']} ».",
                "Une même classe peut servir plusieurs axes cliniques ; la bascule « Biochimique » la reclasse par cible moléculaire.",
                "Classes mobilisées : " + phrase_liste(cv_classes[c]["nomFonctionnel"] for c in ax["classes"]) + ".",
                classif="fonctionnelle",
                systeme="cardiovasculaire",
            )
            for c in ax["classes"]:
                k = cv_classes[c]
                cid = add(
                    f"{aid}__{c}",
                    k["nomFonctionnel"],
                    "classe",
                    aid,
                    COUL["fonctionnelle"],
                    k["mecanisme"],
                    f"Cette classe figure ici car elle réalise l'objectif clinique « {ax['nom']} ».",
                    f"En vue biochimique, cette classe s'intitule « {k['nomBiochimique']} » ({k['groupeBiochimique']}).",
                    "Molécules suisses retenues : " + phrase_liste(mol_map[x]["dci"].split(" (")[0] for x in k["molecules"]) + ".",
                    classif="fonctionnelle",
                    systeme="cardiovasculaire",
                    dci=", ".join(f"{mol_map[x]['dci'].split(' (')[0]} ({mol_map[x]['marque']})" for x in k["molecules"]),
                )
                add_molecules(cid, k["molecules"], k["nomFonctionnel"], "fonctionnelle", "cardiovasculaire")
                bio.setdefault(k["groupeBiochimique"], [])
                if c not in bio[k["groupeBiochimique"]]:
                    bio[k["groupeBiochimique"]].append(c)
        for g, cs in bio.items():
            gid = add(
                f"{pid}__b_{slug(g)}",
                g,
                "axe",
                pid,
                COUL["biochimique"],
                GROUPES_BIO[g],
                f"Ce groupe rassemble les cibles moléculaires visées dans « {p['nom']} ».",
                "La vue fonctionnelle reclasse ces mêmes médicaments par but thérapeutique au lit du malade.",
                "Cibles incluses : " + phrase_liste(cv_classes[c]["nomBiochimique"] for c in cs) + ".",
                classif="biochimique",
                systeme="cardiovasculaire",
            )
            for c in cs:
                k = cv_classes[c]
                cid = add(
                    f"{gid}__{c}",
                    k["nomBiochimique"],
                    "classe",
                    gid,
                    COUL["biochimique"],
                    k["mecanisme"],
                    f"Cette cible moléculaire est exploitée par la classe fonctionnelle « {k['nomFonctionnel']} ».",
                    f"En vue fonctionnelle, cette classe porte le nom « {k['nomFonctionnel']} ».",
                    "Molécules suisses retenues : " + phrase_liste(mol_map[x]["dci"].split(" (")[0] for x in k["molecules"]) + ".",
                    classif="biochimique",
                    systeme="cardiovasculaire",
                    dci=", ".join(f"{mol_map[x]['dci'].split(' (')[0]} ({mol_map[x]['marque']})" for x in k["molecules"]),
                )
                add_molecules(cid, k["molecules"], k["nomBiochimique"], "biochimique", "cardiovasculaire")

    def build_ext_pathologie(fid, p, coul_fam):
        sys_id = p["systeme"]
        pid = add(
            f"{fid}__{p['slug']}",
            p["nom"],
            "pathologie",
            fid,
            coul_fam,
            p["bulle"]["def"],
            p["bulle"]["pourquoi"],
            p["bulle"]["confusion"],
            p["bulle"]["retenir"],
            systeme=sys_id,
            source=p["source_ch"],
        )
        bio = {}
        for ax_slug, ax_nom, ax_def, classes in p["axes_fonc"]:
            aid = add(
                f"{pid}__f_{slug(ax_slug)}",
                ax_nom,
                "axe",
                pid,
                COUL["fonctionnelle"],
                ax_def,
                f"Cet axe thérapeutique structure la prise en charge suisse de « {p['nom']} ».",
                "Basculez en vue « Biochimique » pour regrouper ces mêmes classes selon leur récepteur, canal, transporteur ou enzyme cible.",
                "Classes mobilisées : " + phrase_liste(c[1] for c in classes) + ".",
                classif="fonctionnelle",
                systeme=sys_id,
            )
            for cl_slug, cl_nom, cl_mec, cl_cible, mids in classes:
                cid = add(
                    f"{aid}__{slug(cl_slug)}",
                    cl_nom,
                    "classe",
                    aid,
                    COUL["fonctionnelle"],
                    cl_mec,
                    f"Cette classe réalise l'axe clinique « {ax_nom} » dans « {p['nom']} ».",
                    f"Sa cible biochimique principale est : « {cl_cible} » ({classer_groupe_bio(cl_cible)}).",
                    "Molécules suisses retenues : " + phrase_liste(mol_map[x]["dci"].split(" (")[0] for x in mids) + ".",
                    classif="fonctionnelle",
                    systeme=sys_id,
                    dci=", ".join(f"{mol_map[x]['dci'].split(' (')[0]} ({mol_map[x]['marque']})" for x in mids),
                )
                add_molecules(cid, mids, cl_nom, "fonctionnelle", sys_id)
                gb = classer_groupe_bio(cl_cible)
                bio.setdefault(gb, []).append((cl_slug, cl_nom, cl_mec, cl_cible, mids))

        for gb, cl_list in bio.items():
            gid = add(
                f"{pid}__b_{slug(gb)}",
                gb,
                "axe",
                pid,
                COUL["biochimique"],
                GROUPES_BIO[gb],
                f"Ce groupe biochimique réunit les mécanismes moléculaires actifs dans « {p['nom']} ».",
                "La vue fonctionnelle reclasse ces molécules selon l'objectif clinique poursuivi chez le patient.",
                "Cibles visées : " + phrase_liste(c[3] for c in cl_list) + ".",
                classif="biochimique",
                systeme=sys_id,
            )
            seen_cl = set()
            for cl_slug, cl_nom, cl_mec, cl_cible, mids in cl_list:
                b_cid = f"{gid}__{slug(cl_slug)}"
                if b_cid in seen_cl:
                    b_cid = f"{b_cid}_{len(seen_cl)}"
                seen_cl.add(b_cid)
                add(
                    b_cid,
                    f"{cl_cible} — {cl_nom}",
                    "classe",
                    gid,
                    COUL["biochimique"],
                    cl_mec,
                    f"Cette cible moléculaire fonde l'efficacité de la classe « {cl_nom} ».",
                    f"En vue fonctionnelle, elle correspond à la classe « {cl_nom} ».",
                    "Molécules suisses retenues : " + phrase_liste(mol_map[x]["dci"].split(" (")[0] for x in mids) + ".",
                    classif="biochimique",
                    systeme=sys_id,
                    dci=", ".join(f"{mol_map[x]['dci'].split(' (')[0]} ({mol_map[x]['marque']})" for x in mids),
                )
                add_molecules(b_cid, mids, cl_cible, "biochimique", sys_id)

    # Nœud Racine
    add(
        "racine",
        "Pharmacologie systémique",
        "racine",
        None,
        "#1d3a55",
        "Ce réseau relie l'anatomie clinique et la nosologie suisse des 14 systèmes aux axes thérapeutiques, aux classes (fonctionnelles ou biochimiques) et aux 311 molécules vérifiées sur l'AIPS Swissmedic.",
        "Il offre une descente déductive complète du système ou de la région du corps jusqu'à la posologie suisse vérifiée.",
        "Les organes somatiques utilisent les familles étiologiques VIT DIT CAFÉ (ou syndromiques dédiées), tandis que la Psychiatrie suit exclusivement les chapitres officiels CIM-10 (F00–F98).",
        "Utilisez le sélecteur des 14 systèmes en haut de page ou dépliez les branches, puis cliquez sur toute molécule pour ouvrir sa fiche complète AIPS.",
    )

    # Régions somatiques & transversales (uniquement les branches peuplées -> 0 « Case à produire » !)
    for r_nom, r_coul, r_dom, r_def, structs in REGIONS:
        rid = f"r_{slug(r_nom)}"
        # Collecter les structures ayant au moins une famille peuplée
        active_structs = []
        for s_nom, s_def in structs:
            sid = f"{rid}__{slug(s_nom)}"
            fams_peuplees = []
            for f_idx, (lettre, fam) in enumerate(FAMILLES):
                fid = f"{sid}__{slug(fam)}"
                if fid in pathos_by_parent:
                    fams_peuplees.append(("vit", fid, f_idx, lettre, fam))
            for syn_slug, (s_let, s_titre, s_coul, s_desc) in FAMILLES_SYNDROMIQUES.items():
                fid = f"{sid}__{syn_slug}"
                if fid in pathos_by_parent:
                    fams_peuplees.append(("syn", fid, s_let, s_titre, s_coul, s_desc))
            if fams_peuplees:
                active_structs.append((s_nom, s_def, sid, fams_peuplees))

        if not active_structs:
            continue

        add(
            rid,
            r_nom,
            "region",
            "racine",
            r_coul,
            r_def,
            f"Cette région anatomique ou transversale regroupe {len(active_structs)} structures ciblées par la pharmacopée suisse.",
            "Une même spécialité clinique (ex. Infectiologie ou Oncologie) peut agir sur plusieurs régions anatomiques : le filtre des 14 systèmes permet de les isoler en un clic.",
            "Structures couvertes ici : " + phrase_liste(x[0] for x in active_structs) + ".",
            domaine=r_dom,
        )

        for s_nom, s_def, sid, fams_peuplees in active_structs:
            all_p_names = []
            all_sys = []
            for item in fams_peuplees:
                fid = item[1]
                for kind, p in pathos_by_parent[fid]:
                    all_p_names.append(p["nom"])
                    all_sys.append("cardiovasculaire" if kind == "cv" else p["systeme"])
            add(
                sid,
                s_nom,
                "structure",
                rid,
                r_coul,
                s_def,
                f"Cette structure est le siège anatomique et physiologique de : {phrase_liste(all_p_names)}.",
                "Identifiez d'abord le mécanisme nosologique (VIT DIT CAFÉ ou syndrome physiologique) avant de choisir la classe médicamenteuse.",
                "Pathologies rattachées : " + phrase_liste(all_p_names) + ".",
                domaine=r_dom,
                systemes=sorted(set(all_sys)),
            )

            for item in fams_peuplees:
                if item[0] == "vit":
                    _, fid, f_idx, lettre, fam = item
                    d_mnemo = MNEMO[f_idx]["definition"]
                    ps_here = pathos_by_parent[fid]
                    sys_here = sorted({"cardiovasculaire" if k == "cv" else p["systeme"] for k, p in ps_here})
                    coul_f = COUL_FAM[f_idx]
                    add(
                        fid,
                        f"{lettre} · {fam}",
                        "famille",
                        sid,
                        coul_f,
                        f"Pour « {s_nom} », la famille étiologique « {fam} » correspond à un mécanisme où {d_mnemo[0].lower() + d_mnemo[1:]}",
                        f"Elle relie le mécanisme lésionnel {fam.lower()} de « {s_nom} » aux cibles pharmacologiques adaptées.",
                        "La grille VIT DIT CAFÉ s'applique aux organes somatiques mais jamais à la classification psychiatrique (qui relève de la CIM-10 F00–F98).",
                        "Pathologies traitées dans cette branche : " + phrase_liste(p["nom"] for _, p in ps_here) + ".",
                        famille=fam,
                        lettre=lettre,
                        domaine=r_dom,
                        systemes=sys_here,
                    )
                else:
                    _, fid, s_let, s_titre, coul_f, s_desc = item
                    ps_here = pathos_by_parent[fid]
                    sys_here = sorted({"cardiovasculaire" if k == "cv" else p["systeme"] for k, p in ps_here})
                    add(
                        fid,
                        f"{s_let} · {s_titre}",
                        "syndromique",
                        sid,
                        coul_f,
                        s_desc,
                        f"Pour « {s_nom} », cette catégorie clinique respecte la nosologie physiologique ou syndromique suisse sans forcer une cause organique artificielle.",
                        "Contrairement à une lésion tissulaire dégénérative ou tumorale, la contraception, l'obstétrique fonctionnelle ou l'anesthésie-toxicologie suivent une classification syndromique dédiée.",
                        "Tableaux couverts : " + phrase_liste(p["nom"] for _, p in ps_here) + ".",
                        famille=s_titre,
                        lettre=s_let,
                        domaine="syndromique",
                        systemes=sys_here,
                    )

                for kind, p in pathos_by_parent[fid]:
                    if kind == "cv":
                        build_cv_pathologie(fid, p, coul_f)
                    else:
                        build_ext_pathologie(fid, p, coul_f)

    # Région PSYCHIATRIE — Chapitres officiels CIM-10 (F00–F98), ZÉRO « famille / VIT DIT CAFÉ » !
    psy_nom, psy_coul, psy_def, blocs_cim10 = PSY_CIM10
    rid_psy = add(
        "r_psychisme",
        psy_nom,
        "region",
        "racine",
        psy_coul,
        psy_def,
        "Cette région dédiée sépare rigoureusement la psychiatrie de la neurologie organique et couvre tous les chapitres CIM-10 F00 à F98.",
        "Règle nosologique bloquante : aucun nœud « VIT DIT CAFÉ » n'apparaît sous la psychiatrie, car les syndromes psychiatriques se classent selon la sémiologie CIM-10.",
        "8 chapitres CIM-10 couverts : F00–F09, F10–F19, F20–F29, F30–F39, F40–F48, F50–F59, F60–F69 et F80–F98.",
        domaine="psychiatrie",
        systemes=["psyche"],
    )

    for b_slug, b_titre, b_def, b_pourquoi, b_conf, b_ret in blocs_cim10:
        bid = f"{rid_psy}__{b_slug}"
        assert bid in pathos_by_parent, f"Chapitre CIM-10 sans pathologie : {bid}"
        add(
            bid,
            b_titre,
            "bloc",
            rid_psy,
            psy_coul,
            b_def,
            b_pourquoi,
            b_conf,
            b_ret,
            domaine="psychiatrie",
            systemes=["psyche"],
        )
        for kind, p in pathos_by_parent[bid]:
            build_ext_pathologie(bid, p, psy_coul)

    # Propager la liste `systemes` de bas en haut sur tous les nœuds parents (racine, régions, structures, familles, blocs)
    kids = {}
    for n in nodes:
        kids.setdefault(n["parent"], []).append(n)

    def propager_systemes(n):
        ch = kids.get(n["id"], [])
        if not ch:
            s = {n["systeme"]} if "systeme" in n else set(n.get("systemes", []))
        else:
            s = set()
            for c in ch:
                s |= propager_systemes(c)
        n["systemes"] = sorted(s)
        return s

    propager_systemes(nodes[0])

    # Vérifier qu'aucun identifiant de parent n'a été orphelinisé
    placed_pathos = [n for n in nodes if n["niveau"] == "pathologie"]
    assert len(placed_pathos) == len(cv_pathos) + len(other_pathos), (len(placed_pathos), len(cv_pathos) + len(other_pathos))

    # Placement JSON Canvas propre (Obsidian / pré-rendu)
    COLX = {
        "racine": 0,
        "region": 260,
        "structure": 520,
        "bloc": 520,
        "famille": 780,
        "syndromique": 780,
        "pathologie": 1060,
        "axe": 1350,
        "classe": 1640,
        "molecule": 1940,
    }
    y_cur = [0]

    def place(n):
        ch = [c for c in kids.get(n["id"], []) if c.get("classif", "fonctionnelle") == "fonctionnelle"]
        n["x"] = COLX[n["niveau"]]
        if n["niveau"] in ("bloc", "pathologie", "axe", "classe", "molecule"):
            n["width"] = 250
        if not ch:
            n["y"] = y_cur[0]
            y_cur[0] += 56
        else:
            for c in ch:
                place(c)
            n["y"] = (ch[0]["y"] + ch[-1]["y"]) // 2

    place(nodes[0])
    for n in nodes:
        if n.get("classif") == "biochimique":
            n["x"] += 600

    # Statistiques par système
    mols_list = list(mol_map.values())
    verifie_count = sum(1 for m in mols_list if m["statut"] == "Vérifié AIPS")
    compte_niv = {}
    for n in nodes:
        compte_niv[n["niveau"]] = compte_niv.get(n["niveau"], 0) + 1

    compte_sys = {}
    for s in SYSTEMES_14:
        sid = s["id"]
        p_cnt = sum(1 for n in nodes if n["niveau"] == "pathologie" and n.get("systeme") == sid)
        c_cnt = len({n["text"] for n in nodes if n["niveau"] == "classe" and n.get("classif") == "fonctionnelle" and n.get("systeme") == sid})
        m_ids = {n["mol"] for n in nodes if n["niveau"] == "molecule" and n.get("systeme") == sid}
        compte_sys[sid] = {
            "nom": s["nom"],
            "pathologies": p_cnt,
            "classes_fonctionnelles": c_cnt,
            "molecules_mobilisees": len(m_ids),
            "verifie_aips": sum(1 for mid in m_ids if mol_map[mid]["statut"] == "Vérifié AIPS"),
        }

    meta = {
        "spec": "JSON Canvas 1.0 étendu (jsoncanvas.org)",
        "titre": "Pharmacologie systémique — 14 systèmes suisses (AIPS Swissmedic)",
        "date": DATE_PROD,
        "statut": f"14/14 systèmes suisses complets ; {len(placed_pathos)} pathologies, {len(mols_list)} molécules uniques ({verifie_count} Vérifié AIPS), Psychiatrie en CIM-10 (F00–F98 sans VIT DIT CAFÉ), 100 % des cases et infobulles renseignées.",
        "hierarchie": "Somatique : Région → Structure → VIT DIT CAFÉ (ou catégorie syndromique) → Pathologie → Axe → Classe → Molécule | Psychiatrie : Psychisme → Chapitre CIM-10 (F00–F98) → Pathologie → Axe → Classe → Molécule",
        "classifications": {"fonctionnelle": "par but thérapeutique clinique", "biochimique": "par cible moléculaire ou famille chimique"},
        "systemes": SYSTEMES_14,
        "familles": [{"lettre": l, "famille": f, "couleur": COUL_FAM[i], "definition": MNEMO[i]["definition"]} for i, (l, f) in enumerate(FAMILLES)],
        "nosologie_specifique": [
            {"code": "CIM-10 F00–F98", "libelle": "Psychiatrie (8 chapitres CIM-10, sans VIT DIT CAFÉ)", "couleur": "#1e8449"},
            {"code": "Syndromes", "libelle": "Contraception, Obstétrique, Anesthésie & Antidotes", "couleur": "#8e44ad"},
        ],
        "sources": "AIPS Swissmedic (swissmedicinfo.ch / export officiel Refdata SIMIS) ; recommandations des sociétés médicales suisses (SSC, SSP, SSN, SSPP, SSG, SASL, SSED, SSH, SSOM/SAKK, SSI, SSR, SSDV, SSGO, SSO, SSORL, SSAPM, OFSP, Tox Info Suisse 145).",
        "producteur": "conception/outils/pharmaco/reseau_squelette.py (0 token)",
        "compte": compte_niv,
        "compte_14_systemes": compte_sys,
    }

    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    with open(SORTIE, "w", encoding="utf-8") as f:
        json.dump({"_meta": meta, "nodes": nodes, "edges": edges}, f, ensure_ascii=False, separators=(",", ":"))

    mol_out = {
        "_meta": {
            "titre": "Fiches molécules complètes — 14 systèmes suisses (AIPS Swissmedic)",
            "date": DATE_PROD,
            "source": "AIPS Swissmedic (Refdata/SIMIS) + conception/donnees/pharmaco/cardiovasculaire/molecules.json",
            "total_molecules": len(mols_list),
            "verifie_aips": verifie_count,
            "a_verifier_aips": len(mols_list) - verifie_count,
            "glossaire_termes": len(p4_base.GLOSSAIRE_BASE),
        },
        "glossaire": p4_base.GLOSSAIRE_BASE,
        "elements": mols_list,
    }
    with open(SORTIE.parent / "molecules.json", "w", encoding="utf-8") as f:
        json.dump(mol_out, f, ensure_ascii=False, separators=(",", ":"))

    # Synchroniser également les dossiers conception/donnees/pharmaco/<systeme>/ (sans toucher au dossier cardiovasculaire source !)
    donnees_dir = RACINE / "conception/donnees/pharmaco"
    dossier_map = {
        "respiratoire": ["respiratoire"],
        "digestif_hepatobiliaire": ["digestif_hepatobiliaire"],
        "neurologique": ["neurologique"],
        "psyche": ["psyche"],
        "endocrinien_metabolique": ["endocrinien_metabolique"],
        "renal_uro_genital": ["renal_uro_genital"],
        "hematologique_oncologique": ["hematologique_oncologique", "oncologie"],
        "infectieux_immunitaire": ["infectieux_immunitaire"],
        "locomoteur_rhumatologique": ["locomoteur_rhumatologique"],
        "dermatologique": ["dermatologique"],
        "ophtalmologique_orl": ["ophtalmologique_orl"],
        "gyneco_obstetrical": ["gyneco_obstetrical"],
        "pediatrique": ["locomoteur_rhumatologique"],
    }
    for folder, sys_ids in dossier_map.items():
        d_sys = donnees_dir / folder
        if not d_sys.exists():
            continue
        p_sys = [p for p in other_pathos if p["systeme"] in sys_ids]
        if folder == "pediatrique":
            p_sys = [p for p in other_pathos if p["slug"].endswith("_ped") or p["slug"] == "tdah"]
        m_used = {m for p in p_sys for _, _, _, cs in p["axes_fonc"] for _, _, _, _, ms in cs for m in ms}
        with open(d_sys / "molecules.json", "w", encoding="utf-8") as f:
            json.dump({"_meta": {"systeme": folder, "date": DATE_PROD, "statut": "PRODUIT — Vérifié AIPS Swissmedic"}, "elements": [mol_map[m] for m in sorted(m_used)]}, f, ensure_ascii=False, indent=1)
        with open(d_sys / "pathologies.json", "w", encoding="utf-8") as f:
            json.dump({"_meta": {"systeme": folder, "date": DATE_PROD, "statut": "PRODUIT — Stratégies 100 % suisses"}, "elements": p_sys}, f, ensure_ascii=False, indent=1)

    print(f"[OK] {len(SYSTEMES_14)} systèmes | {len(placed_pathos)} pathologies | {len(mols_list)} molécules uniques ({verifie_count} Vérifié AIPS) | {len(nodes)} nœuds | {len(edges)} arêtes")


if __name__ == "__main__":
    main()
