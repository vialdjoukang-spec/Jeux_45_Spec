# -*- coding: utf-8 -*-
"""Pathologies supplémentaires haute densité EFMH couvrant l'ensemble des 311 molécules uniques,
avec Psychiatrie strictement classée selon les chapitres officiels CIM-10 (F00–F98) sans VIT DIT CAFÉ,
Gynécologie-Obstétrique avec situations physiologiques/syndromiques dédiées, Oncologie séparée de l'Hématologie bénigne,
et Analgésie / Anesthésie / Soins intensifs / Antidotes rattachés à leur nosologie clinique exacte.
"""


def _p(systeme, parent_id, slug, nom, defn, pourquoi, confusion, retenir, reco_ch, axes):
    return {
        "systeme": systeme,
        "parent_id": parent_id,
        "slug": slug,
        "nom": nom,
        "source_ch": f"Posologies : AIPS Swissmedic (export officiel Refdata/SIMIS). Stratégie : {reco_ch}",
        "bulle": {
            "def": defn,
            "pourquoi": pourquoi,
            "confusion": confusion,
            "retenir": retenir,
        },
        "axes_fonc": axes,
    }


# Remplacement / reclassement des pathologies P4 dont le parent change dans la nouvelle nosologie :
# - Psychiatrie : blocs directs CIM-10 F00–F98 sous r_psychisme (sans couche âge redondante ni VIT DIT CAFÉ !)
# - Contraception & Obstétrique : familles syndromiques dédiées sous Pelvis
# - Oncologie : système distinct « oncologie » (séparant les 14 systèmes cliniques demandés)
REMAP_P4_PARENTS = {
    "depression_majeure": ("psyche", "r_psychisme__f30_f39_humeur"),
    "trouble_bipolaire": ("psyche", "r_psychisme__f30_f39_humeur"),
    "schizophrenie": ("psyche", "r_psychisme__f20_f29_psychotiques"),
    "troubles_anxieux": ("psyche", "r_psychisme__f40_f48_anxieux_toc_stress"),
    "dependance_alcool": ("psyche", "r_psychisme__f10_f19_substances"),
    "tdah": ("psyche", "r_psychisme__f80_f98_neurodeveloppement"),
    "contraception": ("gyneco_obstetrical", "r_pelvis__ovaires_et_trompes__contraception_fertilite"),
    "preeclampsie_hpp": ("gyneco_obstetrical", "r_pelvis__grossesse_foetus_et_placenta__syndromes_obstetricaux"),
    "neutropenie_febrile_support": ("oncologie", "r_sang_et_hemostase__moelle_osseuse__tumoral"),
}

# Enrichissement direct des pathologies P4 existantes avec nos nouvelles molécules suisses
ENRICH_P4_AXES = {
    "depression_majeure": [
        ("antidepresseurs_2e_ligne", "Adapter selon le profil symptomatique (insomnie, fatigue, résistance)",
         "Cet axe mobilise les antidépresseurs sédatifs, noradrénergiques/dopaminergiques ou glutamatergiques selon la clinique.", [
             ("isrs_autres", "Autres ISRS de 1re intention", "Ces ISRS offrent des profils pharmacocinétiques complémentaires sous contrôle du QTc.", "Transporteur SERT de la sérotonine", ["escitalopram", "fluoxetine", "citalopram"]),
             ("irsn_autres", "IRSN à visée thymique et algique", "La duloxétine couvre simultanément la dépression et les douleurs neuropathiques.", "Transporteurs SERT et NET", ["duloxetine"]),
             ("nassa_sari", "Antidépresseurs sédatifs alpha-2 / 5-HT2 (NaSSA, SARI)", "Ces molécules restaurent le sommeil et l'appétit sans nausées ni dysfonction sexuelle.", "Récepteurs alpha-2, 5-HT2A et H1", ["mirtazapine", "trazodone"]),
             ("ndri_nmda", "Inhibiteur NDRI éveillant et antagoniste NMDA rapide", "Le bupropion cible l'anhédonie/fatigue et l'eskétamine nasale les dépressions résistantes.", "Transporteurs NET/DAT et récepteurs NMDA", ["bupropion", "ketamine"]),
         ])
    ],
    "trouble_bipolaire": [
        ("stabilisateurs_preventifs", "Stabiliser la manie et prévenir les rechutes dépressives bipolaires",
         "Cet axe complète le lithium par les antiépileptiques thymorégulateurs et les antipsychotiques atypiques.", [
             ("antipsychotiques_bipolaires", "Antipsychotiques atypiques thymorégulateurs", "Ils contrôlent rapidement l'accès maniaque aigu et la dépression bipolaire (quétiapine).", "Récepteurs dopaminergiques D2 et sérotoninergiques 5-HT2A", ["aripiprazole", "olanzapine", "quetiapine"]),
             ("antiepileptiques_thymo", "Anticonvulsivants thymorégulateurs", "Le valproate traite la manie (hors femme en âge de procréer) et la lamotrigine prévient les rechutes dépressives.", "Canaux sodiques voltage-dépendants et système GABA/glutamate", ["valproate", "lamotrigine"]),
         ])
    ],
    "schizophrenie": [
        ("antipsychotiques_resistants_depot", "Traiter la résistance, l'observance au long cours et les dystonies aiguës",
         "Cet axe couvre les agonistes partiels D2, les formes injectables mensuelles, la schizophrénie résistante et la gestion des effets extrapyramidaux.", [
             ("ap2g_complet", "Agonistes partiels D2 et antipsychotiques atypiques à action prolongée", "L'aripiprazole préserve le bilan métabolique et la palipéridone injectable sécurise l'observance.", "Récepteurs D2 et 5-HT2A", ["aripiprazole", "olanzapine", "quetiapine", "paliperidone"]),
             ("clozapine_resist", "Antipsychotique de recours des schizophrénies résistantes", "La clozapine est la seule molécule supérieure dans les psychoses réfractaires sous contrôle FSC obligatoire.", "Récepteurs 5-HT2A, D4, M1 et H1", ["clozapine"]),
             ("ap1g_correcteur", "Neuroleptique incisif D2 et correcteur anticholinergique d'urgence", "L'halopéridol contrôle l'agitation aiguë (hors Parkinson) et le bipéridène lève en quelques minutes une dystonie aiguë.", "Récepteurs D2 striataux et muscariniques M1", ["haloperidol", "biperidene"]),
         ])
    ],
    "troubles_anxieux": [
        ("toc_anxiete_options", "Couvrir le TOC réfractaire et l'anxiété généralisée",
         "Cet axe complète la sertraline et la prégabaline par l'escitalopram, la duloxétine et la clomipramine.", [
             ("isrs_irsn_anx", "ISRS et IRSN anxiolytiques de fond", "Ils constituent le traitement pharmacologique de fond non addictif des troubles anxieux et du TOC.", "Transporteurs SERT et NET", ["escitalopram", "fluoxetine", "duloxetine"]),
             ("tricyclique_toc", "Antidépresseur tricyclique sérotoninergique de 2e ligne du TOC", "La clomipramine reste la référence des TOC résistants aux ISRS.", "Transporteurs SERT/NET", ["clomipramine"]),
         ])
    ],
    "dependance_alcool": [
        ("sevrage_opioides_tabac", "Traiter le delirium tremens, la dépendance aux opioïdes et le tabagisme (F10–F17)",
         "Cet axe réunit l'ensemble des traitements suisses d'addictologie et de prévention de Gayet-Wernicke.", [
             ("sevrage_bzd_b1", "Benzodiazépine longue durée et neuroprotection vitaminique B1", "Le diazépam prévient les crises de sevrage/delirium tremens et la thiamine parentérale prévient l'encéphalopathie de Gayet-Wernicke.", "Récepteurs GABA-A et pyruvate déshydrogénase", ["diazepam", "thiamine"]),
             ("anti_craving_opioides", "Antagoniste mu anti-craving et traitements agonistes opioïdes (TAO)", "La naltrexone réduit les rechutes alcooliques tandis que buprénorphine et méthadone stabilisent la dépendance aux opioïdes.", "Récepteurs opioïdes mu", ["naltrexone", "buprenorphine", "methadone"]),
             ("sevrage_tabac", "Agoniste partiel nicotinique et NDRI du sevrage tabagique", "La varénicline et le bupropion doublent à triplent les chances d'arrêt complet du tabac.", "Récepteurs nicotiniques alpha-4-bêta-2 et transporteurs NET/DAT", ["varenicline", "bupropion"]),
         ])
    ],
    "tdah": [
        ("psychostimulants_2e_ligne", "Prolonger la couverture quotidienne du TDAH",
         "Cet axe ajoute le promédicament dexamfétaminique de longue durée en cas de réponse partielle au méthylphénidate.", [
             ("amphetaminique_lp", "Promédicament amphétaminique à libération érythrocytaire", "La lisdexamfétamine assure 13 à 14 heures de contrôle attentionnel en prise matinale unique.", "Transporteurs DAT et NET préfrontaux", ["lisdexamfetamine"]),
         ])
    ],
    "asthme": [
        ("biotherapies_asthme_leucotrienes", "Cibler l'inflammation de type 2 sévère et les leucotriènes",
         "Cet axe couvre l'asthme aigu grave aux urgences, les anti-leucotriènes et les biothérapies de l'asthme sévère éosinophilique/atopique.", [
             ("sama_crise_cortico", "Anticholinergique rapide (SAMA) et corticothérapie orale de crise", "L'ipratropium nébulisé et une cure courte de prednisone complètent le salbutamol dans l'exacerbation sévère.", "Récepteurs muscariniques M3 et glucocorticoïdes", ["ipratropium", "prednisone"]),
             ("antileucotriene_bio", "Antagoniste des leucotriènes et anticorps anti-IL-5 / anti-IL-4R", "Le montélukast cible l'asthme d'effort/aspirine, tandis que le mépolizumab et le dupilumab ciblent l'asthme sévère de type 2.", "Récepteur CysLT1, interleukine-5 et récepteur IL-4Ralpha", ["montelukast", "mepolizumab", "dupilumab"]),
         ])
    ],
    "bpco": [
        ("double_bronchodilatation_mucolyse", "Optimiser la double bronchodilatation LABA+LAMA et l'exacerbation",
         "Cet axe privilégie l'association LABA+LAMA sans CSI chez le patient BPCO non éosinophilique.", [
             ("laba_lama_fixe", "Double bronchodilatation inhalée LABA + LAMA 24 h", "L'association indacatérol + glycopyrronium améliore la dyspnée et réduit les exacerbations sans surrisque de pneumonie.", "Récepteurs bêta-2 et muscariniques M3", ["indacaterol_glycopyrronium"]),
             ("mucolytique_adj", "Mucolytique thiolé adjuvant", "La N-acétylcystéine fluidifie les sécrétions bronchiques visqueuses.", "Ponts disulfures des mucoprotéines", ["acetylcysteine"]),
         ])
    ],
    "fibrose_pulmonaire": [
        ("pirfenidone_fpi", "Alternative antifibrosante inhibant le TGF-bêta",
         "Cet axe complète le nintédanib par le second antifibrosant homologué dans la FPI.", [
             ("antifibrosant_pirf", "Antifibrosants pyridones", "La pirfénidone ralentit le déclin de la capacité vitale forcée sous photoprotection stricte et arrêt du tabac.", "Voie profibrosante du TGF-bêta", ["pirfenidone"]),
         ])
    ],
    "pneumonie_communautaire": [
        ("atypiques_allergie_grippe", "Couvrir les germes intracellulaires atypiques, la légionellose et la grippe grave",
         "Cet axe complète l'amoxicilline/ceftriaxone par les macrolides, la quinolone respiratoire et l'antiviral antigrippal.", [
             ("macrolides_resp", "Macrolides actifs sur Legionella et Mycoplasma", "La clarithromycine et l'azithromycine ciblent les bactéries intracellulaires dépourvues de paroi.", "Sous-unité ribosomale bactérienne 50S", ["clarithromycine", "azithromycine"]),
             ("fq_resp_grippe", "Fluoroquinolone respiratoire et inhibiteur de la neuraminidase", "La lévofloxacine traite la légionellose ou l'allergie grave aux bêta-lactamines ; l'oseltamivir traite la pneumonie grippale.", "ADN gyrase bactérienne et neuraminidase Influenza A/B", ["levofloxacine", "oseltamivir"]),
         ])
    ],
    "rgo_ulcere": [
        ("eradication_hp_hemorragie", "Éradiquer Helicobacter pylori et traiter l'ulcère hémorragique",
         "Cet axe couvre le protocole IV haute dose post-endoscopie et la quadrithérapie bismuthée suisse.", [
             ("ipp_iv_hp", "IPP haute dose et quadrithérapie bismuthée anti-H. pylori", "L'ésoméprazole maintient un pH intragastrique > 6 pour stabiliser le caillot ulcéreux et potentialise Pylera® contre H. pylori.", "Pompe H+/K+-ATPase, paroi et ADN/ribosome d'H. pylori", ["esomeprazole", "bismuth_quadritherapie"]),
         ])
    ],
    "mici": [
        ("immunosupp_integrine_mici", "Maintenir la rémission sans corticoïdes par antipurique ou anti-intégrine digestive",
         "Cet axe complète la mésalazine et l'infliximab par l'azathioprine, l'adalimumab et le védolizumab sélectif du tube digestif.", [
             ("thiopurine_mici", "Antimétabolites thiopurines d'épargne cortisonique", "L'azathioprine maintient la rémission au long cours sous surveillance FSC/pancréas/foie (et interdiction de l'allopurinol).", "Synthèse de novo des purines lymphocytaires", ["azathioprine"]),
             ("biotherapies_mici", "Anti-TNF sous-cutané et anticorps anti-intégrine alpha-4-bêta-7", "L'adalimumab et le védolizumab (sélectif intestinal) contrôlent les MICI modérées à sévères.", "TNF-alpha et intégrine intestinale alpha-4-bêta-7", ["adalimumab", "vedolizumab"]),
         ])
    ],
    "cirrhose_encephalopathie": [
        ("rifaximine_varices_shr", "Prévenir les récidives d'encéphalopathie et traiter la rupture de varices / SHR",
         "Cet axe associe l'antibiotique non absorbé au lactulose et contrôle l'hypertension portale hémorragique aiguë.", [
             ("atb_non_absorbe", "Antibiotiques luminaux non absorbés", "La rifaximine s'ajoute au lactulose pour prévenir les récidives d'encéphalopathie hépatique.", "ARN polymérase de la flore colique ammoniogène", ["rifaximine"]),
             ("vasoactif_splanchnique", "Vasoconstricteurs splanchniques analogues de la vasopressine", "La terlipressine abaisse en urgence la pression portale lors d'une hémorragie variqueuse et restaure la perfusion rénale dans le SHR (+ albumine).", "Récepteurs vasculaires V1 splanchniques", ["terlipressine"]),
         ])
    ],
    "epilepsie": [
        ("antiepileptiques_spectre_complet", "Adapter l'antiépileptique au syndrome (focal vs généralisé) et à l'état de mal",
         "Cet axe complète le lévétiracétam et le midazolam buccal par l'arsenal antiépileptique suisse.", [
             ("bloqueurs_na_focaux", "Stabilisateurs des canaux sodiques (épilepsies focales et névralgie trigéminale)", "La lamotrigine, le lacosamide et la carbamazépine contrôlent les crises focales (attention à l'induction CYP majeure de la carbamazépine).", "Canaux sodiques voltage-dépendants neuronaux", ["lamotrigine", "lacosamide", "carbamazepine"]),
             ("large_spectre_eme", "Antiépileptiques à large spectre et benzodiazépine IV d'état de mal", "Le valproate et le topiramate (tératogènes strictement restreints) couvrent les crises généralisées ; le clonazépam IV traite l'état de mal.", "Système GABAergique, canaux Na+/Ca2+ et récepteurs AMPA", ["valproate", "topiramate", "clonazepam", "gabapentine"]),
         ])
    ],
    "parkinson": [
        ("agonistes_imaob_parkinson", "Réduire les fluctuations motrices (« wearing-off ») aux côtés de la lévodopa",
         "Cet axe prolonge la stimulation dopaminergique striatale par un IMAO-B ou un agoniste D2/D3.", [
             ("imaob_agonisted2", "Inhibiteurs sélectifs de la MAO-B et agonistes dopaminergiques non ergotés", "La rasagiline freine la dégradation de la dopamine et le pramipexole stimule directement D2/D3 (surveiller le contrôle des impulsions !).", "Enzyme MAO-B cérébrale et récepteurs dopaminergiques D2/D3", ["rasagiline", "pramipexole"]),
         ])
    ],
    "migraine": [
        ("prophylaxie_migraine_cgrp", "Prévenir les crises fréquentes (prophylaxie de fond et anticorps anti-CGRP)",
         "Cet axe distingue clairement le traitement de crise (sumatriptan, AINS, métoclopramide) du traitement prophylactique mensuel.", [
             ("prophylaxie_orale_botox", "Prophylaxies orales classiques et toxine botulique (migraine chronique)", "L'amitriptyline et le topiramate réduisent la fréquence des crises ; la toxine botulique A cible la migraine chronique réfractaire.", "Transporteurs monoaminergiques, canaux Na+/AMPA et SNAP-25", ["amitriptyline", "topiramate", "toxine_botulique_a"]),
             ("anticorps_cgrp", "Anticorps monoclonaux anti-récepteur du CGRP", "L'érénumab bloque spécifiquement la voie trigémino-vasculaire du CGRP en injection mensuelle.", "Récepteur du peptide relié au gène de la calcitonine (CGRP)", ["erenumab"]),
         ])
    ],
    "avc_ischemique": [
        ("thrombolyse_tnk_hsa", "Réaliser la thrombolyse intraveineuse (< 4,5 h) et prévenir le vasospasme d'HSA",
         "Cet axe couvre la fibrinolyse cérébrale aiguë et la protection calcique de l'hémorragie sous-arachnoïdienne.", [
             ("fibrinolytiques_avc", "Activateurs du plasminogène recombinants (thrombolyse IV)", "L'altéplase et la ténectéplase (0,25 mg/kg) recanalisent l'artère cérébrale occluse dans les 4,5 h hors contre-indication hémorragique.", "Plasminogène lié à la fibrine du thrombus", ["alteplase", "tenecteplase"]),
             ("antivasospasme_hsa", "Dihydropyridine cérébro-sélective post-rupture anévrismale", "La nimodipine orale (60 mg toutes les 4 h × 21 j) prévient l'ischémie cérébrale retardée après hémorragie méningée.", "Canaux calciques L des artères cérébrales", ["nimodipine"]),
         ])
    ],
    "sclerose_en_plaques": [
        ("sep_haute_efficacite_spasticite", "Bloquer le trafic lymphocytaire vers le SNC et traiter la spasticité",
         "Cet axe complète l'ocrélizumab par les bloqueurs d'intégrine/S1P et les antispastiques.", [
             ("trafic_lymphocytaire_sep", "Anticorps anti-intégrine VLA-4 et modulateur des récepteurs S1P", "Le natalizumab (surveiller index virus JC !) et le fingolimod (scope ECG 6 h à J1 !) bloquent l'entrée des lymphocytes autoréactifs dans le SNC.", "Intégrine alpha-4 (VLA-4) et récepteurs S1P1 ganglionnaires", ["natalizumab", "fingolimod"]),
             ("spasticite_sep", "Agoniste GABA-B antispastique médullaire", "Le baclofène réduit la spasticité pyramidale douloureuse sans jamais devoir être arrêté brutalement.", "Récepteurs métabotropiques GABA-B spinaux", ["baclofene"]),
         ])
    ],
    "diabete_type_2": [
        ("dt2_escalade_dt1_hypo", "Couvrir tout le spectre diabétologique suisse (DT1/acidocétose, incrétines, hypoglycémie)",
         "Cet axe complète la metformine, le sémaglutide, les SGLT2i et la glargine par l'insuline rapide, les gliptines, le gliclazide et le glucagon d'urgence.", [
             ("insuline_rapide_urgence", "Analogues rapides d'insuline prandiale / IV et glucagon nasal/IM de secours", "L'insuline aspart couvre les repas et l'acidocétose (si K+ >= 3,3 mmol/l !), tandis que le glucagon sauve l'hypoglycémie sévère inconsciente.", "Récepteur à l'insuline et récepteur hépatique au glucagon", ["insuline_aspart", "glucagon"]),
             ("dpp4_glp1_su", "Analogue quotidien du GLP-1, inhibiteur de la DPP-4 et sulfonylurée", "Le liraglutide protège le système cardiovasculaire et réduit le poids ; la sitagliptine est neutre/sûre chez le sujet âgé ; le gliclazide expose à l'hypoglycémie.", "Récepteur GLP-1, enzyme DPP-4 et canal pancréatique K-ATP (SUR1)", ["liraglutide", "sitagliptine", "gliclazide"]),
         ])
    ],
    "dysthyroidies": [
        ("ptu_grossesse_crise", "Gérer la maladie de Basedow au 1er trimestre de grossesse et la crise thyréotoxique",
         "Cet axe ajoute le propylthiouracile en complément de la lévothyroxine et du carbimazole.", [
             ("thionamide_ptu", "Thionamide bloquant la TPO et la conversion périphérique T4 -> T3", "Le propylthiouracile remplace le carbimazole au 1er trimestre de grossesse et bloque la T3 dans l'orage thyroïdien.", "Thyroperoxydase thyroïdienne et désiodase périphérique de type 1", ["propylthiouracile"]),
         ])
    ],
    "osteoporose": [
        ("denosumab_zoledronate_vitd", "Freiner puissamment la résorption osseuse et prévenir l'effet rebond",
         "Cet axe complète l'alendronate oral par le zolédronate annuel, le dénosumab semestriel et la vitamine D3.", [
             ("antiresorptifs_inj", "Anticorps anti-RANKL et bisphosphonate intraveineux annuel", "Le dénosumab s'injecte tous les 6 mois (même en IRC) mais exige obligatoirement un relais par zolédronate IV à l'arrêt pour éviter le rebond fracturaire vertébral !", "Ligand RANKL et farnésyl pyrophosphate synthase ostéoclastique", ["denosumab", "zoledronate"]),
             ("vitamine_d_os", "Supplémentation essentielle en vitamine D3 native", "Le cholécalciférol (800 UI/j) garantit l'absorption calcique et prévient l'hypocalcémie sous anti-résorptifs puissants.", "Précurseur du calcitriol activant le récepteur nucléaire VDR", ["cholecalciferol"]),
         ])
    ],
    "insuffisance_surrenalienne": [
        ("mineralocorticoide_addison", "Substituer l'aldostérone dans l'insuffisance surrénalienne primaire (Addison)",
         "Cet axe associe le minéralocorticoïde à l'hydrocortisone lorsque la corticosurrénale elle-même est détruite.", [
             ("mineralo_pur", "Minéralocorticoïdes synthétiques", "La fludrocortisone restaure la volémie, la natrémie et l'excrétion potassique dans la maladie d'Addison (inutile en insuffisance secondaire hypophysaire).", "Récepteur nucléaire aux minéralocorticoïdes (MR) rénal", ["fludrocortisone"]),
         ])
    ],
    "infections_urinaires": [
        ("pyelonephrite_prostatite_fq_blse", "Traiter les pyélonéphrites, prostatites aiguës et entérobactéries BLSE documentées",
         "Cet axe complète la fosfomycine, la nitrofurantoïne et la ceftriaxone par les molécules à forte diffusion parenchymateuse/prostatique.", [
             ("fq_cotrim_uro", "Fluoroquinolone et cotrimoxazole à haute diffusion prostatique et rénale", "La ciprofloxacine et le cotrimoxazole (sur antibiogramme) offrent un relais oral optimal des pyélonéphrites et prostatites bactériennes.", "ADN gyrase bactérienne et voie des folates (DHPS/DHFR)", ["ciprofloxacine", "cotrimoxazole"]),
             ("carbapeneme_opat", "Carbapénème parentéral ambulatoire 1×/j anti-BLSE", "L'ertapénem traite en 1 perfusion quotidienne les pyélonéphrites à entérobactéries BLSE sans sélectionner de Pseudomonas résistant.", "Protéines de liaison aux pénicillines (PLP) des Gram- BLSE", ["ertapenem"]),
         ])
    ],
    "hbp": [
        ("hyperactivite_vesicale_pde5", "Traiter les symptômes irritatifs d'hyperactivité vésicale associés",
         "Cet axe complète la tamsulosine et le finastéride par le tadalafil quotidien et les relaxants du détrusor.", [
             ("beta3_antim3_pde5", "Agoniste bêta-3 vésical, antimuscarinique M3 et inhibiteur PDE5 quotidien", "Le mirabégron (sans confusion cognitive, surveiller PA !), la solifénacine et le tadalafil 5 mg/j soulagent l'urgenturie et les troubles mictionnels.", "Récepteurs bêta-3, muscariniques M3 du détrusor et enzyme PDE5", ["mirabegron", "solifenacine", "tadalafil"]),
         ])
    ],
    "dysfonction_erectile": [
        ("ipde5_longue_duree", "Prolonger la fenêtre thérapeutique érectile sur 36 heures",
         "Cet axe ajoute le tadalafil au sildénafil avec la même interdiction absolue des dérivés nitrés.", [
             ("ipde5_tadalafil", "Inhibiteur de la PDE5 à longue demi-vie", "Le tadalafil agit jusqu'à 36 h et interdit tout dérivé nitré pendant au moins 48 heures.", "Phosphodiestérase de type 5 (voie NO-GMPc caverneuse)", ["tadalafil"]),
         ])
    ],
    "anemies_carentielles": [
        ("folates_hemolyse_complement", "Corriger la carence en folates (après exclusion carence B12) et traiter l'hémolyse HPN",
         "Cet axe complète le fer carboxymaltose et la vitamine B12 par l'acide folique et l'inhibiteur du complément C5.", [
             ("vitamine_b9", "Supplémentation en vitamine B9 (folates)", "L'acide folique traite l'anémie mégaloblastique foliprive (après dosage B12 !) et prévient le spina bifida en périconceptionnel.", "Synthèse des purines et de la thymidine érythroblastique", ["acide_folique"]),
             ("anti_c5_hpn", "Inhibiteur de la fraction C5 du complément (HPN et SHUa)", "L'éculizumab bloque l'hémolyse intravasculaire médiée par le complément sous vaccination antiméningococcique obligatoire.", "Protéine C5 du complément terminal", ["eculizumab"]),
         ])
    ],
    "neutropenie_febrile_support": [
        ("antiemetique_lyse_cefepime", "Sécuriser l'antibiothérapie empirique antipseudomonas, l'antiémèse et la lyse tumorale",
         "Cet axe complète le filgrastim, la pipéracilline-tazobactam et l'ondansétron dans les urgences et soins de support oncologiques.", [
             ("atb_neutropenie_blse", "Bêta-lactamines antipseudomonas de 1re ligne de la neutropénie fébrile", "Le céfépime et le méropénem couvrent en urgence (< 1 h) les bacilles Gram- dont Pseudomonas aeruginosa.", "Protéines de liaison aux pénicillines des bacilles Gram-", ["cefepime", "meropenem"]),
             ("anti_nk1_lyse", "Antagoniste NK1 antiémétique retardé et urate oxydase anti-lyse tumorale", "L'aprépitant prévient les vomissements retardés du cisplatine et la rasburicase détruit l'acide urique du syndrome de lyse tumorale (hors déficit G6PD !).", "Récepteurs centraux NK1 et dégradation enzymatique de l'urate", ["aprepitant", "rasburicase"]),
         ])
    ],
    "sepsis_infections_graves": [
        ("choc_septique_sarm_anaerobies", "Soutenir la pression artérielle (PAM >= 65 mmHg) et cibler SARM, BLSE et anaérobies",
         "Cet axe complète la flucloxacilline, la vancomycine, le valaciclovir et TDF/FTC par l'arsenal critique d'infectiologie hospitalière.", [
             ("vasopresseur_aminoside", "Vasopresseur alpha-1 de 1re ligne du choc septique et aminoside synergique", "La noradrénaline restaure la PAM >= 65 mmHg et la gentamicine en dose unique courte renforce la bactéricidie initiale.", "Récepteurs alpha-1 vasculaires et sous-unité ribosomale 30S", ["noradrenaline", "gentamicine"]),
             ("anti_sarm_anaerobies", "Oxazolidinone anti-SARM/ERV, lincosamide anti-toxinique et nitro-imidazolé", "Le linézolide diffuse dans le poumon SARM/ERV, la clindamycine bloque les toxines des fasciites nécrosantes et le métronidazole couvre les anaérobies.", "Ribosome 50S/30S et fragmentation radicalaire de l'ADN anaérobie", ["linezolide", "clindamycine", "metronidazole"]),
         ])
    ],
    "polyarthrite_rhumatoide": [
        ("biotherapies_jaki_pr", "Escalader vers les biothérapies ciblées (anti-TNF, anti-IL-6, anti-CD20) ou les JAKi",
         "Cet axe complète le méthotrexate par les traitements de fond biologiques et synthétiques ciblés de la rhumatologie suisse.", [
             ("biotherapies_pr", "Anticorps anti-TNF-alpha, anti-récepteur IL-6 et anti-CD20", "L'adalimumab, le tocilizumab (attention : masque la CRP et la fièvre !) et le rituximab (dépister VHB !) bloquent la destruction articulaire.", "TNF-alpha, récepteur IL-6R et antigène lymphocytaire B CD20", ["adalimumab", "tocilizumab", "rituximab"]),
             ("jaki_csdmard", "Inhibiteur oral de JAK1/JAK2 et immunomodulateur antimalarique", "Le baricitinib (surveiller risque CV/MTEV/zona) et l'hydroxychloroquine (pilier universel du lupus <= 5 mg/kg/j) modulent l'auto-immunité.", "Janus kinases JAK1/JAK2 et récepteurs endosomaux TLR7/9", ["baricitinib", "hydroxychloroquine"]),
         ])
    ],
    "goutte": [
        ("goutte_alternatives_irc", "Traiter la crise et l'hyperuricémie lorsque l'allopurinol ou la colchicine sont contre-indiqués",
         "Cet axe mobilise les alternatives suisses sûres en insuffisance rénale ou chez les porteurs HLA-B*58:01.", [
             ("crise_goutte_cortico_il1", "AINS, corticothérapie courte et anticorps anti-IL-1bêta", "Le diclofénac (hors risque CV/IRC), la prednisone orale (30–35 mg × 5 j, sûre en IRC !) ou le canakinumab jugulent l'arthrite microcristalline.", "Cyclo-oxygénases, récepteur glucocorticoïde et interleukine-1bêta", ["diclofenac", "prednisone", "canakinumab"]),
             ("febuxostat_urate", "Inhibiteur non purique de la xanthine oxydase", "Le fébuxostat abaisse l'uricémie < 360 µmol/l en cas d'intolérance à l'allopurinol (interdit sous azathioprine !).", "Enzyme xanthine oxydase", ["febuxostat"]),
         ])
    ],
    "douleurs_locomotrices": [
        ("paliers_antalgiques_suisses", "Adapter l'antalgie par mécanisme (nociceptif vs neuropathique) selon la pratique suisse",
         "Cet axe complète le paracétamol, l'ibuprofène et la prégabaline par le métamizole, les coxibs, les paliers II/III et les anti-neuropathiques.", [
             ("palier1_ains_coxib", "Pyrazolone non opioïde (Novalgine®) et AINS / inhibiteur COX-2", "Le métamizole (alerter sur l'agranulocytose !), le diclofénac et le célécoxib ciblent les douleurs aiguës et inflammatoires (hors CI cardiovasculaire/rénale).", "Cyclo-oxygénases COX-1/COX-2 et voies antinociceptives centrales", ["metamizole", "diclofenac", "celecoxib"]),
             ("neuropathique_opioides", "Anti-neuropathiques (SNRI/tricyclique/gabapentine/patch lidocaïne) et opioïdes", "La duloxétine, l'amitriptyline, la gabapentine et la lidocaïne ciblent la douleur neuropathique ; le tramadol, la morphine (+ macrogol !) et le fentanyl les douleurs sévères réfractaires.", "SERT/NET, canaux Ca2+ alpha-2-delta, Na+ et récepteurs opioïdes mu", ["duloxetine", "amitriptyline", "gabapentine", "lidocaine", "tramadol", "morphine", "fentanyl"]),
         ])
    ],
    "eczema_psoriasis_urticaire": [
        ("dermato_systemique_biotherapies", "Escalader vers les dermocorticoïdes très puissants, rétinoïdes et biothérapies ciblées",
         "Cet axe complète la mométasone, le calcipotriol/bêtaméthasone et la cétirizine pour les dermatoses inflammatoires sévères.", [
             ("topiques_cibles_dermato", "Dermocorticoïde classe IV et inhibiteur topique de la calcineurine sans atrophie", "Le clobétasol traite la pemphigoïde bulleuse et le lichen scléreux ; le tacrolimus pommade épargne la peau fine du visage et des paupières.", "Récepteurs glucocorticoïdes cutanés et calcineurine lymphocytaire T", ["clobetasol", "tacrolimus"]),
             ("biotherapies_retinoide_psoriasis_da", "Anticorps anti-IL-4R (dermatite atopique), anti-IL-17A / anti-TNF et acitrétine (psoriasis)", "Le dupilumab contrôle l'eczéma atopique sévère ; le sécukinumab (éviter si MICI !), l'adalimumab et l'acitrétine (contraception 3 ans post-arrêt !) contrôlent le psoriasis.", "Récepteur IL-4Ralpha, IL-17A, TNF-alpha et récepteurs nucléaires RAR", ["dupilumab", "secukinumab", "adalimumab", "acitretine"]),
         ])
    ],
    "acne_severe": [
        ("rosacee_demodex", "Distinguer et traiter la rosacée papulo-pustuleuse (sans dermocorticoïde !)",
         "Cet axe ajoute le traitement topique anti-inflammatoire/anti-Demodex et la cycline orale de la rosacée.", [
             ("anti_rosacee", "Avermectine topique et cycline anti-inflammatoire", "L'ivermectine 1 % crème et la doxycycline (jamais associée à l'isotrétinoïne : risque d'HTIC !) contrôlent la rosacée papulo-pustuleuse.", "Canaux Cl- des Demodex et sous-unité ribosomale 30S / métalloprotéases", ["ivermectine_topique", "doxycycline"]),
         ])
    ],
    "mycoses_cutanees_ongles": [
        ("malassezia_dermite_seborrheique", "Traiter les levuroses superficielles à Malassezia (dermite séborrhéique, pityriasis versicolor)",
         "Cet axe complète la terbinafine systémique (dermatophytes) par l'imidazolé topique actif sur les levures.", [
             ("imidazole_topique_peau", "Antifongique imidazolé topique (crème et shampooing)", "Le kétoconazole 2 % élimine Malassezia furfur sur le cuir chevelu, le visage et le tronc sans toxicité hépatique.", "Enzyme fongique lanostérol 14-alpha-déméthylase (CYP51)", ["ketoconazole_topique"]),
         ])
    ],
    "glaucome": [
        ("iac_collyre_mydriase", "Compléter l'hypotonie oculaire sans bêtabloquant et sécuriser le fond d'œil",
         "Cet axe ajoute l'inhibiteur topique de l'anhydrase carbonique et rappelle le risque d'angle étroit sous mydriatique.", [
             ("iac_ophtalmo", "Inhibiteurs topiques de l'anhydrase carbonique", "Le dorzolamide abaisse la sécrétion d'humeur aqueuse chez l'asthmatique (attention : Cosopt® contient aussi du timolol !).", "Anhydrase carbonique II des procès ciliaires", ["dorzolamide"]),
             ("mydriatique_diag", "Antimuscarinique mydriatique court à visée diagnostique", "Le tropicamide dilate la pupille pour le fond d'œil mais est contre-indiqué sur angle irido-cornéen étroit non iridotomisé et interdit la conduite 4–6 h.", "Récepteurs muscariniques du sphincter irien", ["tropicamide"]),
         ])
    ],
    "rhinite_allergique": [
        ("decongestionnant_polypose", "Encadrer strictement le vasoconstricteur nasal court et traiter la polypose sévère",
         "Cet axe complète la mométasone nasale et la cétirizine.", [
             ("alpha1_nasal_court", "Vasoconstricteur alpha-1 nasal (strictement <= 5–7 jours)", "La xylométazoline désobstrue rapidement le nez bouché aigu mais provoque une rhinite médicamenteuse rebond au-delà d'une semaine.", "Récepteurs alpha-1-adrénergiques des sinusoïdes nasaux", ["xylometazoline"]),
             ("biotherapie_polypose", "Anticorps anti-IL-4Ralpha de la rhinosinusite chronique avec polypose nasale sévère", "Le dupilumab réduit les polypes nasaux et restaure l'odorat dans les polyposes réfractaires.", "Sous-unité IL-4Ralpha (inflammation de type 2)", ["dupilumab"]),
         ])
    ],
    "contraception": [
        ("contraception_urgence_ulipristal", "Assurer la contraception d'urgence post-coïtale jusqu'à 120 heures",
         "Cet axe complète la contraception œstroprogestative par le modulateur sélectif des récepteurs de la progestérone.", [
             ("sprm_urgence", "Modulateur sélectif des récepteurs de la progestérone (contraception d'urgence)", "L'ulipristal 30 mg retarde l'ovulation jusqu'à 120 h après le rapport (attendre 5 jours avant de reprendre un progestatif + préservatif !).", "Récepteurs hypothalamo-hypophysaires et ovariens de la progestérone", ["ulipristal"]),
         ])
    ],
    "preeclampsie_hpp": [
        ("tranexamique_tocolyse_nvg", "Compléter les urgences obstétricales suisses (HPP < 3 h, menace d'accouchement prématuré, vomissements gravidiques)",
         "Cet axe enrichit le labétalol, le sulfate de magnésium et l'ocytocine par l'antifibrinolytique, le tocolytique, les prostaglandines et l'antiémétique gravidique.", [
             ("antifibrinolytique_prostaglandine_hpp", "Antifibrinolytique précoce (< 3 h) et analogue de PGE1 obstétrical", "L'acide tranexamique 1 g IV réduit la mortalité de l'HPP s'il est injecté dans les 3 h ; le misoprostol assure la maturation cervicale (jamais sur utérus cicatriciel !) ou l'évacuation utérine.", "Plasminogène (sites lysine) et récepteurs myométriaux aux prostaglandines EP", ["acide_tranexamique", "misoprostol"]),
             ("tocolyse_antiemetique_grossesse", "Antagoniste des récepteurs à l'ocytocine (tocolyse 48 h) et antiémétique gravidique", "L'atosiban retarde l'accouchement prématuré de 48 h le temps de la maturation pulmonaire fœtale ; doxylamine + pyridoxine est la 1re ligne des nausées gravidiques.", "Récepteurs utérins à l'ocytocine et récepteurs H1 centraux", ["atosiban", "doxylamine_pyridoxine"]),
         ])
    ],
    "candidose_vulvovaginale": [
        ("fluconazole_vaginose", "Traiter par voie orale (hors grossesse) et différencier la vaginose bactérienne",
         "Cet axe complète le clotrimazole vaginal par le triazolé oral monodose et le traitement de la vaginose/trichomonase.", [
             ("triazole_oral_nitroimidazole", "Triazolé oral monodose et nitro-imidazolé anti-anaérobie/Trichomonas", "Le fluconazole 150 mg traite en prise unique la candidose vulvovaginale (contre-indiqué pendant la grossesse !), tandis que le métronidazole traite la vaginose à Gardnerella et Trichomonas.", "CYP51 fongique et ADN des germes anaérobies/protozoaires", ["fluconazole", "metronidazole"]),
         ])
    ],
}


# Nouvelles pathologies cliniques complètes couvrant l'ensemble des chapitres CIM-10 psychiatriques et des 14 systèmes EFMH
NEW_PATHOLOGIES = [
    # ==================== PSYCHIATRIE : CHAPITRES CIM-10 (F00–F98, SANS VIT DIT CAFÉ !) ====================
    _p("psyche", "r_psychisme__f00_f09_organiques", "demences_delirium",
       "Démences neurocognitives (F00–F03) et délirium aigu (F05)",
       "Ce chapitre CIM-10 réunit le déclin cognitif chronique (maladie d'Alzheimer, démence parkinsonienne/corps de Lewy) et l'état confusionnel aigu fluctuant (délirium).",
       "En psychiatrie suisse, ces troubles appartiennent au bloc CIM-10 F00–F09 des troubles mentaux organiques et neurocognitifs.",
       "Un délirium aigu fluctuant (F05 : infection, globe vésical, fécalome, médicament anticholinergique) ne doit jamais être pris pour une démence débutante ni recevoir de benzodiazépine (hors sevrage alcoolique).",
       "Dans la maladie d'Alzheimer on associe anticholinestérasique (donépézil/rivastigmine, contrôler ECG !) ou mémantine sans anticholinergique concomitant ; dans le délirium hyperactif dangereux réfractaire aux mesures environnementales, halopéridol à très faible dose (jamais en Parkinson/Lewy -> quétiapine/clozapine !).",
       "Société Suisse de Psychiatrie et Psychothérapie de la Personne Âgée (SSPPEA) et protocoles gériatriques HUG/CHUV.",
       [
           ("soutenir_cognition_alzheimer", "Soutenir la transmission cholinergique et moduler les récepteurs NMDA (F00–F02)",
            "Cet axe ralentit modestement le déclin cognitif et fonctionnel dans la maladie d'Alzheimer et la démence parkinsonienne.", [
                ("anticholinesterasiques_centraux", "Inhibiteurs centraux de l'acétylcholinestérase", "Le donépézil oral et la rivastigmine transdermique augmentent l'acétylcholine corticale (surveiller la conduction cardiaque PR/FC !).", "Acétylcholinestérase et butyrylcholinestérase centrales", ["donepezil", "rivastigmine"]),
                ("antagoniste_nmda_demence", "Antagoniste non compétitif des récepteurs NMDA", "La mémantine réduit l'excitotoxicité glutamatergique chronique dans les stades modérés à sévères (plafonner à 10 mg/j si ClCr < 30 ml/min).", "Récepteurs glutamatergiques NMDA", ["memantine"]),
            ]),
           ("controler_delirium_hyperactif", "Contrôler l'agitation dangereuse du délirium après traitement de la cause somatique (F05)",
            "Cet axe intervient uniquement après correction de la cause organique et échec de la réorientation non pharmacologique.", [
                ("neuroleptique_delirium", "Antipsychotiques à faible dose de courte durée", "L'halopéridol à mini-dose (0,25–0,5 mg) traite le délirium hyperactif sévère hors syndrome parkinsonien ; la quétiapine ou la rispéridone faible dose sont des alternatives.", "Récepteurs dopaminergiques D2 et sérotoninergiques 5-HT2A", ["haloperidol", "quetiapine", "risperidone"]),
            ]),
       ]),

    _p("psyche", "r_psychisme__f50_f59_sommeil_tca", "insomnie_narcolepsie_tca",
       "Troubles du sommeil (F51/G47) et des conduites alimentaires (F50)",
       "Ce chapitre CIM-10 regroupe l'insomnie non organique, les hypersomnies centrales (narcolepsie) et les troubles des conduites alimentaires (anorexie mentale, boulimie, hyperphagie boulimique).",
       "Selon l'organisation nosologique suisse retenue ici, la clinique du sommeil et des conduites alimentaires se rattache au bloc CIM-10 F50–F59.",
       "Dans l'insomnie chronique, la TCC de l'insomnie (TCC-I) est la 1re ligne ; les hypnotiques Z (zolpidem) ne se prescrivent jamais au long cours, et le bupropion est strictement contre-indiqué dans l'anorexie/boulimie (convulsions !).",
       "Prévenir le syndrome de renutrition inappropriée de l'anorexie sévère par thiamine + phosphore/potassium/magnésium ; utiliser la fluoxétine (60 mg/j) dans la boulimie et le modafinil dans la narcolepsie (contraception non hormonale !).",
       "Société Suisse de Recherche sur le Sommeil, de Médecine du Sommeil et de Chronobiologie (SSSSC) et SSPP.",
       [
           ("traiter_insomnie_narcolepsie", "Encadrer l'hypnose brève et traiter la narcolepsie",
            "Cet axe limite les hypnotiques aux crises aiguës courtes et restaure la vigilance diurne dans la narcolepsie.", [
                ("hypnotiques_courts", "Agonistes GABA-A hypnotiques Z et antidépresseur sédatif non addictif", "Le zolpidem (<= 2–4 semaines, 5 mg après 65 ans) induit le sommeil ; la trazodone à faible dose évite la dépendance lors d'une dépression insomniante.", "Sous-unité alpha-1 GABA-A et récepteurs 5-HT2A/H1", ["zolpidem", "trazodone"]),
                ("psychostimulant_eveillant", "Agents éveillants centraux de la narcolepsie", "Le modafinil réduit les accès diurnes de sommeil de la narcolepsie mais inactive la pilule contraceptive orale (induction CYP3A4).", "Transporteur DAT de la dopamine et circuits hypocrétinergiques", ["modafinil"]),
            ]),
           ("accompagner_tca_renutrition", "Réduire les crises boulimiques et sécuriser la renutrition",
            "Cet axe complète la psychothérapie spécialisée des troubles alimentaires et sécurise la renutrition somatique.", [
                ("isrs_boulimie_b1", "ISRS haute dose anti-boulimique et vitamine B1 de renutrition", "La fluoxétine (60 mg/j) réduit les accès boulimiques, la lisdexamfétamine cible l'hyperphagie boulimique sévère et la thiamine prévient le Gayet-Wernicke lors de la renutrition d'une anorexie grave.", "Transporteurs SERT, DAT/NET et pyruvate déshydrogénase", ["fluoxetine", "lisdexamfetamine", "thiamine"]),
            ]),
       ]),

    _p("psyche", "r_psychisme__f60_f69_personnalite", "troubles_personnalite_crises",
       "Troubles de la personnalité (F60.3 borderline) et régulation des crises aiguës",
       "Les troubles de la personnalité (notamment émotionnellement labile / borderline F60.3) représentent des modes durables d'instabilité affective, relationnelle et comportementale dont le traitement de fond est psychothérapeutique (TCD, TBM).",
       "Ce chapitre correspond au bloc officiel CIM-10 F60–F69 de la classification psychiatrique.",
       "Aucun médicament ne « guérit » un trouble de la personnalité borderline : la polypharmacie chronique et les benzodiazépines au long cours aggravent la désinhibition impulsive et le risque d'intoxication volontaire.",
       "La psychothérapie structurée (dialectique comportementale TCD ou basée sur la mentalisation) est la 1re ligne ; la pharmacothérapie reste ciblée, ponctuelle et limitée aux comorbidités franches (dépression majeure, décompensation aiguë).",
       "Société Suisse de Psychiatrie et Psychothérapie (SSPP) — recommandations sur le trouble borderline.",
       [
           ("traiter_comorbidites_crise_f60", "Traiter les épisodes dépressifs comorbides ou contenir une crise aiguë sévère",
            "Cet axe privilégie des molécules peu létales en cas de surdosage impulsif et proscrit les tricycliques.", [
                ("isrs_securises_f60", "ISRS à faible toxicité en surdosage pour dépression/anxiété comorbide", "La sertraline ou l'escitalopram traitent un épisode dépressif caractérisé associé (jamais de tricyclique cardiotoxique chez un patient à risque suicidaire !).", "Transporteur SERT de la sérotonine", ["sertraline", "escitalopram"]),
                ("ap2g_crise_f60", "Antipsychotiques atypiques à faible dose lors de symptômes dissociatifs/impulsifs aigus", "La quétiapine ou l'aripiprazole à faible dose limitée dans le temps aident à traverser une décompensation aiguë sans la désinhibition durable des benzodiazépines.", "Récepteurs D2 et 5-HT2A/5-HT1A", ["quetiapine", "aripiprazole", "lamotrigine"]),
            ]),
       ]),

    # ==================== ONCOLOGIE (14e SYSTÈME CLINIQUE DISTINCT) ====================
    _p("oncologie", "r_thorax__poumons_parenchyme__tumoral", "cancers_bronchopulmonaires_digestifs",
       "Cancers solides thoraciques et digestifs (chimiothérapies, TKI et immunothérapie)",
       "La prise en charge systémique des carcinomes bronchiques (CBNPC, CBPC) et digestifs (colorectal, gastrique, pancréatique, CHC) associe sels de platine, fluoropyrimidines, taxanes/étoposide, inhibiteurs d'EGFR/VEGF et immunothérapie anti-PD-1.",
       "Cette pathologie illustre l'oncologie médicale des tumeurs solides au sein de la famille « Tumoral ».",
       "Ne jamais débuter le 5-FU ou la capécitabine sans dépistage préalable du déficit en DPD (et interdiction absolue de la brivudine !), ni le bévacizumab dans un carcinome bronchique épidermoïde.",
       "Rechercher systématiquement les biomarqueurs prédictifs (mutation EGFR -> osimertinib ; expression PD-L1 / statut MSI-H -> pembrolizumab/nivolumab) et guetter à chaque consultation les toxicités auto-immunes sous anti-PD-1.",
       "Société Suisse d'Oncologie Médicale (SSOM / SAKK) et colloques multidisciplinaires HUG/CHUV/USZ/Insel.",
       [
           ("cytotoxiques_platine_5fu", "Détruire les cellules en division par chimiothérapie cytotoxique (FOLFOX, CAPOX, BEP, platine-étoposide)",
            "Cet axe combine agents platines, antimétabolites fluoropyrimidiniques (après test DPD !) et poisons du fuseau ou de la topoisomérase II.", [
                ("sels_de_platine", "Dérivés du platine formant des adduits de l'ADN", "Le cisplatine exige une hyperhydratation saline + magnésium + triple antiémèse ; l'oxaliplatine (dilué en G5 %) provoque une neuropathie au froid.", "Ponts intra- et inter-brins de l'ADN", ["cisplatine", "oxaliplatine"]),
                ("fluoropyrimidines_topo_taxane", "Fluoropyrimidines (5-FU, capécitabine), taxane et inhibiteur de topoisomérase II", "Le 5-FU et la capécitabine bloquent la thymidylate synthase (test DPD obligatoire !) ; le paclitaxel fige les microtubules et l'étoposide casse l'ADN via la topoisomérase II.", "Thymidylate synthase, bêta-tubuline et topoisomérase II", ["fluorouracile", "capecitabine", "paclitaxel", "etoposide"]),
            ]),
           ("cibles_immunotherapie_onco", "Cibler les mutations oncogéniques, l'angiogenèse et lever les points de contrôle immunitaires",
            "Cet axe personnalise le traitement selon la biologie moléculaire tumorale et réactive l'immunité T antitumorale.", [
                ("tki_egfr_anti_vegf", "Inhibiteur de tyrosine kinase EGFR de 3e génération et anticorps anti-VEGF", "L'osimertinib cible les CBNPC EGFR-mutés (y compris métastases cérébrales) ; le bévacizumab bloque la néo-angiogenèse (surveiller HTA, protéinurie et perforations !).", "Domaine tyrosine kinase EGFR muté et VEGF-A circulant", ["osimertinib", "bevacizumab"]),
                ("inhibiteurs_pd1", "Anticorps monoclonaux inhibiteurs de point de contrôle anti-PD-1", "Le pembrolizumab et le nivolumab restaurent la cytotoxicité lymphocytaire T au prix d'effets indésirables immunomédiés multi-organes traités par corticoïdes précoces.", "Récepteur inhibiteur lymphocytaire T PD-1", ["pembrolizumab", "nivolumab"]),
            ]),
       ]),

    _p("oncologie", "r_thorax__seins__tumoral", "cancers_hormonodependants_sein_prostate_ovaire",
       "Cancers du sein, de l'ovaire et de la prostate (hormonothérapies, anti-HER2, anti-PARP)",
       "Les cancers hormonosensibles du sein (RH+ et/ou HER2+), de la prostate et les cancers ovariens/mammaires déficients en recombinaison homologue (BRCA) bénéficient d'hormonothérapies, d'anticorps anti-HER2 et d'inhibiteurs de PARP.",
       "Elle regroupe dans le pôle Oncologie les stratégies ciblées hormonales et de létalité synthétique.",
       "Sous tamoxifène, interdire la paroxétine et la fluoxétine (bloquent le CYP2D6) ; sous létrozole, vérifier que la patiente est bien ménopausée ; sous abiratérone, ne jamais oublier la prednisone associée ; sous leuproréline, prévenir le flare-up métastatique rachidien !",
       "Contrôler la FEVG tous les 3 mois sous trastuzumab (jamais co-perfusé avec la doxorubicine !) et réaliser une ostéodensitométrie DXA sous inhibiteur de l'aromatase ou castration androgénique.",
       "Société Suisse d'Oncologie Médicale (SSOM), SAKK et Société Suisse de Sénologie / Gynécologie.",
       [
           ("hormonotherapie_sein_prostate", "Bloquer la signalisation hormonale œstrogénique ou androgénique",
            "Cet axe prive les cellules tumorales RH+ mammaires ou prostatiques de leur stimulus prolifératif hormonal.", [
                ("serm_aromatase", "SERM (tamoxifène) et inhibiteur de l'aromatase (létrozole)", "Le tamoxifène bloque le récepteur ER mammaire (surveiller TVP et endomètre !) ; le létrozole tarit les œstrogènes post-ménopausiques (surveiller la DMO !).", "Récepteur aux œstrogènes ER et enzyme aromatase CYP19", ["tamoxifene", "letrozole"]),
                ("deprivation_androgenique", "Agoniste de la GnRH et inhibiteur de la biosynthèse androgénique CYP17", "La leuproréline réalise une castration chimique (couvrir le flare-up initial !) et l'abiratérone (à jeun + prednisone obligatoire !) bloque les androgènes surrénaliens et intratumoraux.", "Récepteur hypophysaire GnRH et enzyme CYP17A1", ["leuproreline", "abiraterone"]),
            ]),
           ("anti_her2_parp_anthra", "Cibler le récepteur HER2, la déficience BRCA (PARP) et les anthracyclines",
            "Cet axe exploite la surexpression HER2 et la létalité synthétique des tumeurs mutées BRCA1/2.", [
                ("anticorps_her2_anthra", "Anticorps monoclonal anti-HER2 et anthracycline intercalante", "Le trastuzumab transforme la survie des cancers HER2+ et s'administre en séquence séparée de la doxorubicine (plafond cumulatif 450–550 mg/m²) sous suivi FEVG.", "Récepteur membranaire HER2 (ERBB2) et topoisomérase II-alpha", ["trastuzumab", "doxorubicine"]),
                ("inhibiteur_parp", "Inhibiteurs de PARP (létalité synthétique BRCA/HRD)", "L'olaparib en comprimés piège PARP sur l'ADN et détruit sélectivement les cellules tumorales déficientes en BRCA1/2 sous surveillance mensuelle de l'hémogramme.", "Enzymes nucléaires PARP1 et PARP2", ["olaparib"]),
            ]),
       ]),

    _p("oncologie", "r_sang_et_hemostase__ganglions_lymphatiques__tumoral", "hemopathies_malignes_lymphomes_leucemies",
       "Hémopathies malignes (lymphomes B, LLC, LMC, syndromes myéloprolifératifs)",
       "Les hémopathies lymphoïdes et myéloïdes sont le modèle historique des thérapies ciblées : anticorps anti-CD20 (R-CHOP), inhibiteurs de BCR-ABL1, de BTK et de BCL-2, et cytoréduction myéloproliférative.",
       "Cette branche onco-hématologique relie la cible moléculaire clonale (CD20, BCR-ABL1, BTK, BCL-2) à la surveillance spécifique suisse.",
       "Trois urgences vitales à prévenir : réactivation fulminante du VHB sous rituximab (dépister AgHBs + anti-HBc !), syndrome de lyse tumorale hyperkaliémique à l'escalade du vénétoclax, et fibrillation auriculaire / saignement sous ibrutinib.",
       "Dans la LMC en phase chronique, l'observance quotidienne stricte à l'imatinib permet une espérance de vie proche de la population générale.",
       "Société Suisse d'Hématologie (SSH), SAKK et centres universitaires d'onco-hématologie suisses.",
       [
           ("immuno_chimio_lymphome_llc", "Éradiquer les clones lymphoïdes B (anti-CD20, alkylant, inhibiteurs BTK et BCL-2)",
            "Cet axe combine immunochimiothérapie (R-CHOP) et thérapies orales ciblées sans chimiothérapie de la LLC.", [
                ("anti_cd20_alkylant", "Anticorps monoclonal anti-CD20 et moutarde azotée alkylante", "Le rituximab déplète les lymphocytes B CD20+ (sérologie VHB complète obligatoire !) et le cyclophosphamide alkyle l'ADN (+ mesna/hydratation contre la cystite à l'acroléine).", "Antigène membranaire B CD20 et brins d'ADN", ["rituximab", "cyclophosphamide"]),
                ("btk_bcl2", "Inhibiteur covalent de BTK et BH3-mimétique inhibiteur de BCL-2", "L'ibrutinib bloque le signal du BCR (surveiller FA et hémostase !) et le vénétoclax restaure l'apoptose mitochondriale (escalade sur 5 semaines contre la lyse tumorale !).", "Tyrosine kinase de Bruton (BTK) et protéine anti-apoptotique BCL-2", ["ibrutinib", "venetoclax"]),
            ]),
           ("tki_lmc_smp", "Inhiber BCR-ABL1 dans la LMC et cytoréduire les syndromes myéloprolifératifs / drépanocytose",
            "Cet axe contrôle les proliférations myéloïdes clonales et induit l'HbF.", [
                ("tki_bcr_abl_hu", "Inhibiteur de tyrosine kinase BCR-ABL1 et inhibiteur de la ribonucléotide réductase", "L'imatinib cible le chromosome Philadelphie (LMC) et c-KIT (GIST) ; l'hydroxyurée cytoréduit la polyglobulie de Vaquez/TE et prévient les crises drépanocytaires.", "Kinase oncogénique BCR-ABL1/KIT et ribonucléotide réductase", ["imatinib", "hydroxyuree"]),
            ]),
       ]),

    # ==================== HÉMATOLOGIE & HÉMOSTASE ====================
    _p("hematologique_oncologique", "r_sang_et_hemostase__coagulation_et_fibrinolyse__vasculaire", "reversion_anticoagulants_pti_hemorragies",
       "Hémorragies graves sous anticoagulants (antidotes spécifiques) et thrombopénies (PTI)",
       "La maîtrise de l'hémostase d'urgence exige d'associer chaque anticoagulant à son antidote exact (idarucizumab pour dabigatran, andexanet alfa ou CCP pour anti-Xa, CCP + vitamine K1 pour AVK) et de stimuler la mégacaryopoïèse ou bloquer la destruction dans le PTI.",
       "Elle se rattache à « Coagulation et fibrinolyse » et « Plaquettes » au sein du système Hématologie & Hémostase.",
       "La vitamine K1 seule agit trop lentement (6–12 h) dans une hémorragie intracrânienne sous Marcoumar® (associer immédiatement du CCP !) et elle est totalement inefficace sur les AOD.",
       "Injecter l'acide tranexamique dans les 3 premières heures d'un polytraumatisme hémorragique ; prendre l'eltrombopag strictement à distance de tout produit laitier.",
       "Société Suisse d'Hématologie (SSH), Groupe de travail Hémostase et protocoles d'urgence HUG/CHUV/USZ.",
       [
           ("reverser_anticoagulants_fibrinolyse", "Neutraliser en urgence un anticoagulant et freiner l'hyperfibrinolyse (< 3 h)",
            "Cet axe restaure immédiatement la génération de thrombine et stabilise le caillot fibrineux lors d'une hémorragie vitale.", [
                ("antidotes_aod_avk", "Antidotes spécifiques du dabigatran, des anti-Xa et des antivitamines K", "L'idarucizumab neutralise le dabigatran en quelques minutes, l'andexanet alfa séquestre apixaban/rivaroxaban et la phytoménadione IV (+ CCP !) inverse durablement les AVK.", "Dabigatran libre, inhibiteurs du facteur Xa et gamma-carboxylation II-VII-IX-X", ["idarucizumab", "andexanet_alfa", "phytomenadione"]),
                ("antifibrinolytique_ddavp", "Antifibrinolytique lysinique et libérateur endothélial de facteur von Willebrand", "L'acide tranexamique bloque la plasmine (< 3 h post-trauma/HPP, contre-indiqué en hématurie haute !) ; la desmopressine haute dose libère le vWF dans le Willebrand de type 1.", "Plasminogène et récepteurs endothéliaux V2", ["acide_tranexamique", "desmopressine"]),
            ]),
           ("remonter_plaquettes_pti", "Bloquer la destruction macrophagique et stimuler le récepteur de la thrombopoïétine (PTI)",
            "Cet axe sécurise le chiffre plaquettaire >= 50 G/l dans le purpura thrombopénique immunologique.", [
                ("igiv_tpor_pti", "Immunoglobulines IV polyvalentes, corticoïdes et agoniste du récepteur TPO", "Les IgIV + prednisone remontent rapidement les plaquettes en urgence hémorragique ; l'eltrombopag (à distance du calcium laitier !) stimule les mégacaryocytes en 2e ligne.", "Récepteurs macrophagiques Fcgamma et récepteur mégacaryocytaire TPO-R (c-Mpl)", ["immunoglobulines_iv", "prednisone", "eltrombopag"]),
            ]),
       ]),

    # ==================== INFECTIOLOGIE APPROFONDIE ====================
    _p("infectieux_immunitaire", "r_thorax__poumons_parenchyme__infectieux", "tuberculose_vih_hepatites_mycoses_paludisme",
       "Tuberculose (RIPE), VIH, hépatites virales B/C, mycoses invasives et paludisme",
       "Ce pôle infectiologique majeur couvre la quadrithérapie antituberculeuse standard, la trithérapie antirétrovirale moderne, la guérison pangénotypique du VHC, le contrôle du VHB, les antifongiques systémiques et les antipaludiques.",
       "Elle rassemble les grandes infections chroniques, opportunistes et tropicales incontournables à l'EFMH.",
       "Ne jamais utiliser de rifampicine en monothérapie active (induction CYP3A4 massive !) ; ne jamais associer amiodarone et sofosbuvir/velpatasvir ; ne jamais traiter Aspergillus par fluconazole seul ni Mucor par voriconazole.",
       "Quadrithérapie RIPE 2 mois (+ vitamine B6 avec INH, test Ishihara sous éthambutol) puis RI 4 mois ; Biktarvy® ou dolutégravir à distance des cations ; Riamet® impérativement avec un repas gras (et artésunate IV si un seul signe de paludisme grave !).",
       "Société Suisse d'Infectiologie (SSI), Ligue pulmonaire suisse / OFSP, Swiss HIV Cohort Study (SHCS), SASL et Swiss TPH.",
       [
           ("erer_tuberculose_ripe", "Stériliser Mycobacterium tuberculosis par la quadrithérapie standard RIPE",
            "Cet axe associe 4 antituberculeux pendant 2 mois puis rifampicine + isoniazide pendant 4 mois pour prévenir toute résistance.", [
                ("ripe_4_mol", "Antituberculeux majeurs de 1re ligne (Rifampicine, Isoniazide, Pyrazinamide, Éthambutol)", "La rifampicine (inducteur CYP majeur, urines orange) et le pyrazinamide stérilisent ; l'isoniazide (+ vitamine B6 !) tue les bacilles réplicatifs ; l'éthambutol (surveiller vision rouge-vert !) protège contre la résistance initiale.", "ARN polymérase rpoB, synthèse des acides mycoliques/arabinogalactane et membrane acide", ["rifampicine", "isoniazide", "pyrazinamide", "ethambutol"]),
            ]),
           ("controler_vih_vhb_vhc_hsv", "Supprimer la réplication du VIH/VHB, guérir le VHC et traiter l'encéphalite HSV",
            "Cet axe couvre les antiviraux directs à haute barrière génétique et l'urgence neuro-infectieuse herpétique.", [
                ("arv_vih_vhb_vhc", "Inhibiteurs d'intégrase VIH, analogue anti-VHB et AAD pangénotypique anti-VHC", "Biktarvy® et le dolutégravir contrôlent le VIH (espacer du fer/calcium !) ; l'entécavir bloque le VHB ; Epclusa® guérit > 95 % des VHC en 12 semaines (interdire l'amiodarone !).", "Intégrase VIH, polymérase VHB et complexes NS5B/NS5A du VHC", ["bictegravir_taf_ftc", "dolutegravir", "entecavir", "sofosbuvir_velpatasvir"]),
                ("aciclovir_iv_hsv", "Analogue nucléosidique IV de l'encéphalite herpétique", "L'aciclovir IV (10 mg/kg/8 h perfusé sur >= 1 h avec hydratation) se débute dès la moindre suspicion clinique de méningo-encéphalite à HSV.", "ADN polymérase des herpèsvirus après activation par la thymidine kinase virale", ["aciclovir"]),
            ]),
           ("traiter_mycoses_paludisme_lyme", "Éradiquer les mycoses invasives, le paludisme à P. falciparum et la borréliose / angine",
            "Cet axe adapte l'anti-infectieux précis à la levure, au champignon filamenteux, au Plasmodium ou au spirochète.", [
                ("antifongiques_syst", "Triazolés (fluconazole, voriconazole), échinocandine (caspofungine) et AmBisome®", "La caspofungine traite empiriquement la candidémie en USI, le voriconazole l'aspergillose invasive (suivi TDM !), l'AmBisome® la mucormycose (surveiller K+/Mg2+ !) et le fluconazole les candidoses sensibles.", "CYP51 ergostérol, bêta-(1,3)-D-glucane synthase et pores d'ergostérol", ["fluconazole", "voriconazole", "caspofungine", "amphotericine_b_liposomale"]),
                ("antipaludiques_lyme_orl_cdiff", "Antipaludiques (Riamet®, Malarone®), cycline anti-Lyme, pénicilline V/céfuroxime et anti-C. difficile", "Riamet® (au repas gras !) traite l'accès simple à P. falciparum et Malarone® le prévient ; la doxycycline traite l'érythème migrant ; la fidaxomicine orale cible C. difficile.", "Complexe mitochondrial/hème parasitaire, ribosome 30S, PLP et ARN polymérase de C. difficile", ["artemether_lumefantrine", "atovaquone_proguanil", "doxycycline", "penicilline_v", "cefuroxime", "fidaxomicine"]),
            ]),
       ]),

    # ==================== NEUROLOGIE & URGENCES ANESTHÉSIE / ANTIDOTES ====================
    _p("neurologique", "r_membres_et_appareil_locomoteur__jonction_neuromusculaire__auto_immun", "myasthenie_sla_guillain_barre",
       "Myasthénie grave, syndrome de Guillain-Barré et sclérose latérale amyotrophique",
       "Ces atteintes périphériques et du motoneurone ciblent la transmission neuromusculaire post-synaptique (anticorps anti-RACh), les racines/nerfs myélinisés (polyradiculonévrite aiguë) ou les motoneurones centraux et périphériques (SLA).",
       "Elle s'inscrit directement sur la « Jonction neuromusculaire » et les nerfs périphériques du réseau neurologique.",
       "Chez le myasthénique, proscrire formellement aminosides, fluoroquinolones, macrolides, bêtabloquants et curares ; dans le Guillain-Barré, les corticoïdes seuls sont inefficaces (utiliser IgIV ou plasmaphérèse !).",
       "Surveiller la capacité vitale forcée au lit (risque d'épuisement diaphragmatique brutal) devant toute poussée myasthénique ou polyradiculonévrite ascendante.",
       "Société Suisse de Neurologie (SSN) et centres neuromusculaires universitaires suisses.",
       [
           ("restaurer_jnm_immunomoduler", "Renforcer l'acétylcholine à la plaque motrice et neutraliser les auto-anticorps",
            "Cet axe associe le traitement symptomatique quotidien de la myasthénie et l'immunomodulation d'urgence des crises.", [
                ("anticholinesterasique_periph", "Inhibiteur périphérique de l'acétylcholinestérase", "La pyridostigmine ne franchit pas la BHE et prolonge l'action de l'acétylcholine sur la jonction neuromusculaire.", "Acétylcholinestérase de la fente synaptique neuromusculaire", ["pyridostigmine"]),
                ("igiv_complement_nm", "Immunoglobulines IV haute dose et inhibiteur du complément C5", "Les IgIV (2 g/kg sur 5 j) traitent la crise myasthénique aiguë et le Guillain-Barré ; l'éculizumab cible les myasthénies réfractaires anti-RACh+.", "Auto-anticorps circulants / récepteurs FcRn et fraction C5 du complément", ["immunoglobulines_iv", "eculizumab"]),
            ]),
           ("freiner_excitotoxicite_sla", "Ralentir la dégénérescence motoneuronale dans la SLA",
            "Cet axe protège partiellement les motoneurones de la toxicité glutamatergique.", [
                ("antiglutamate_sla", "Inhibiteur de la libération présynaptique de glutamate", "Le riluzole prolonge la survie sans trachéotomie dans la SLA sous contrôle mensuel puis trimestriel des transaminases.", "Canaux sodiques inactivés et terminaisons glutamatergiques", ["riluzole"]),
            ]),
       ]),

    _p("neurologique", "r_tete_et_cou__encephale__syndromes_anesthesie_antidotes", "anesthesie_analgesie_aigue_antidotes",
       "Analgésie aiguë, sédation-anesthésie péri-opératoire et antidotes d'urgence (Tox Info 145)",
       "Ce module transversal regroupe les agents d'induction anesthésique, la curarisation/décurarisation rapide, l'anesthésie locale et les antidotes vitaux des intoxications aiguës (opioïdes, paracétamol, benzodiazépines).",
       "Une branche syndromique dédiée évite de forcer une étiquette étiologique organique sur l'anesthésie-réanimation et la toxicologie d'urgence suisse.",
       "Trois pièges mortels : 1) la naloxone agit moins longtemps que la méthadone ou le fentanyl patch (risque de remorphinisation !) ; 2) le flumazénil est contre-indiqué en co-intoxication aux tricycliques ou chez l'épileptique ; 3) en choc hémorragique ou asthme aigu grave, induire par kétamine et non par un bolus hypotenseur de propofol !",
       "Appeler Tox Info Suisse (numéro d'urgence national 145) devant toute intoxication complexe ; démarrer la N-acétylcystéine IV idéalement dans les 8 h d'une intoxication au paracétamol ; conseiller 7 jours de préservatif après sugammadex sous pilule.",
       "Société Suisse d'Anesthésiologie et de Médecine Périopératoire (SSAPM), SSMUS et Tox Info Suisse (145).",
       [
           ("induire_anesthesie_curariser", "Induire l'hypnose, curariser en séquence rapide (RSI) et décurariser en sécurité",
            "Cet axe adapte l'agent d'induction à l'hémodynamique du patient et sécurise l'intubation à estomac plein.", [
                ("hypnotiques_anesthesiques", "Hypnotique GABAergique IV, anesthésique dissociatif NMDA et anesthésique local amide", "Le propofol assure une induction/réveil rapides (attention à l'hypotension et au PRIS !) ; la kétamine préserve la PA en choc et bronchodilate ; la lidocaïne bloque la conduction nociceptive locale (1 % = 10 mg/ml).", "Récepteurs GABA-A, récepteurs NMDA et canaux sodiques axonaux", ["propofol", "ketamine", "lidocaine"]),
                ("curare_sugammadex", "Curare aminostéroïdien non dépolarisant et cyclodextrine d'encapsulation spécifique", "Le rocuronium (1,2 mg/kg en RSI sans hyperkaliémie !) paralyse la plaque motrice en 60 s et le sugammadex l'encapsule en 2 min (attention : neutralise la contraception hormonale pendant 7 jours !).", "Récepteurs nicotiniques musculaires et encapsulation plasmatique directe", ["rocuronium", "sugammadex"]),
            ]),
           ("administrer_antidotes_vitaux", "Administrer les antidotes vitaux des intoxications aiguës (opioïdes, paracétamol, BZD)",
            "Cet axe cible spécifiquement le toxique parallèlement à la sécurisation ABCDE des voies aériennes.", [
                ("antidotes_tox_145", "Antagonistes opioïde (naloxone) et GABA-A (flumazénil) et donneur de glutathion (NAC)", "La naloxone titrée restaure la fréquence respiratoire >= 12/min (surveiller >= 6–24 h !) ; la N-acétylcystéine IV régénère le glutathion hépatique contre le NAPQI du paracétamol ; le flumazénil est réservé aux sédations BZD pures sans tricyclique ni épilepsie.", "Récepteurs opioïdes mu, site BZD du récepteur GABA-A et synthèse hépatique de glutathion", ["naloxone", "acetylcysteine", "flumazenil"]),
            ]),
       ]),

    # ==================== PNEUMOLOGIE / DIGESTIF / NÉPHRO / ENDOCRINO / RHUMATO / GYNÉCO / OPHTALMO / ORL ====================
    _p("respiratoire", "r_thorax__circulation_pulmonaire__vasculaire", "htap_et_mucoviscidose",
       "Hypertension artérielle pulmonaire (HTAP groupe 1) et mucoviscidose (CFTR)",
       "L'HTAP précapillaire du groupe 1 résulte d'un remodelage vasoconstricteur et prolifératif des artérioles pulmonaires, tandis que la mucoviscidose découle d'une mutation du canal chlorure épithélial CFTR (F508del) épaississant le mucus bronchique et pancréatique.",
       "Elles complètent le système respiratoire sur la circulation pulmonaire (Vasculaire) et l'épithélium bronchique.",
       "Ne jamais prescrire de vasodilatateur spécifique d'HTAP (bosentan, sildénafil) sans cathétérisme cardiaque droit en centre expert (aggrave l'OAP si HTAP post-capillaire du cœur gauche groupe 2 !).",
       "Sous bosentan : transaminases ET test de grossesse mensuels + contraception non purement hormonale ; sous Trikafta® : prise obligatoire avec un repas contenant des lipides (+ Creon®).",
       "Société Suisse sur l'Hypertension Pulmonaire (SSPH), SSP et centres suisses de la mucoviscidose.",
       [
           ("vasodilater_arteres_pulmonaires", "Cibler les voies de l'endothéline et du NO-GMPc dans l'HTAP du groupe 1",
            "Cet axe abaisse les résistances vasculaires pulmonaires en centre de référence après cathétérisme droit.", [
                ("anti_endotheline_pde5", "Antagoniste des récepteurs de l'endothéline (ERA) et inhibiteur de la PDE5", "Le bosentan bloque l'endothéline-1 (transaminases mensuelles, tératogène et inducteur CYP3A4 !) et le sildénafil stabilise le GMPc vasodilatateur pulmonaire (interdit sous dérivés nitrés !).", "Récepteurs ETA/ETB de l'endothéline et phosphodiestérase de type 5", ["bosentan", "sildenafil"]),
            ]),
           ("corriger_cftr_mucoviscidose", "Restaurer la fonction du canal chlorure CFTR muté dans la mucoviscidose",
            "Cet axe corrige directement le défaut moléculaire F508del et transforme la fonction respiratoire.", [
                ("modulateurs_cftr", "Trithérapie correctrice et potentiatrice de la protéine CFTR", "L'association éléxacaftor + tézacaftor + ivacaftor (Trikafta®, prise avec graisses !) restaure l'hydratation mucociliaire sous suivi hépatique et ophtalmologique.", "Protéine canal chlorure épithéliale CFTR", ["ivacaftor_tezacaftor_elexacaftor"]),
            ]),
       ]),

    _p("digestif_hepatobiliaire", "r_abdomen__pancreas_exocrine__fonctionnel", "troubles_transit_pancreas_exocrine",
       "Insuffisance pancréatique exocrine, vomissements, diarrhée aiguë et constipation",
       "Ce pôle fonctionnel et sécrétoire digestif réunit la maldigestion lipidique par déficit enzymatique pancréatique et la pharmacologie raisonnée des symptômes digestifs quotidiens (nausées, diarrhée non invasive, constipation/fécalome).",
       "Il relie la physiologie sécrétoire et motrice digestive aux règles suisses de bon usage.",
       "Trois erreurs classiques : prendre le Creon® à jeun avant le repas (inefficace !), prescrire de l'Imodium® sur une diarrhée sanglante fébrile ou à C. difficile (mégacôlon toxique !), ou donner du Paspertin® à un parkinsonien ou > 5 jours.",
       "Enzymes pancréatiques (40 000–50 000 U lipase) au milieu de chaque repas ; macrogol en 1re intention de la constipation et dès J1 de tout opioïde ; SRO au cœur de toute diarrhée aiguë.",
       "Société Suisse de Gastroentérologie (SSG) et médecine de premier recours HUG/CHUV.",
       [
           ("substituer_lipase_pancreatique", "Remplacer la sécrétion enzymatique luminale du pancréas exocrine",
            "Cet axe corrige la stéatorrhée, l'amaigrissement et la malabsorption des vitamines liposolubles A, D, E, K.", [
                ("enzymes_pancreatiques", "Extraits pancréatiques gastro-résistants (pancréatine)", "La pancréatine (Creon®) libère la lipase dans le duodénum lorsqu'elle est avalée au cours de chaque repas sans être croquée.", "Hydrolyse intraluminale des triglycérides, protéines et amidon", ["pancreatine"]),
            ]),
           ("reguler_motricite_digestive", "Contrôler les vomissements aigus (<= 5 j), la constipation et la diarrhée bénigne",
            "Cet axe encadre strictement les modificateurs de la motricité gastro-intestinale.", [
                ("antiemetiques_digestifs", "Antagonistes D2 prokinétiques et antagonistes 5-HT3", "Le métoclopramide (<= 5 jours, max 30 mg/j, interdit en Parkinson !) et l'ondansétron contrôlent les nausées et vomissements aigus.", "Récepteurs D2 de l'area postrema et récepteurs vagaux/centraux 5-HT3", ["metoclopramide", "ondansetron"]),
                ("laxatif_antidiarrheique", "Laxatif osmotique iso-osmotique (macrogol) et agoniste mu périphérique (lopéramide)", "Le macrogol hydrate les selles sans fermentation ; le lopéramide ralentit les diarrhées aiguës afébriles non sanglantes après réhydratation orale.", "Rétention hydrique osmotique luminale et récepteurs opioïdes mu myentériques", ["macrogol", "loperamide"]),
            ]),
       ]),

    _p("renal_uro_genital", "r_abdomen__reins__degeneratif", "insuffisance_renale_chronique_complications",
       "Maladie rénale chronique (néphroprotection, anémie rénale, troubles minéraux osseux et diabète insipide)",
       "La prise en charge globale de l'insuffisance rénale chronique associe la néphroprotection glomérulaire (IEC/sartan + inhibiteur de SGLT2) à la correction ciblée de l'anémie par déficit en EPO, de l'hyperphosphatémie et de l'hyperparathyroïdie secondaire.",
       "Elle structure la pharmacologie néphrologique sur l'organe « Reins » (Dégénératif / Métabolique).",
       "Ne jamais viser une hémoglobine > 120 g/l sous époétine (surmortalité par AVC/thrombose !), ne jamais prendre le sévélamer hors des repas, et surveiller l'hypocalcémie sous cinacalcet ainsi que l'hyponatrémie sous desmopressine.",
       "Toute baisse aiguë de volémie (gastro-entérite, fièvre, jeûne chirurgical) impose la règle suisse des « sick day rules » : suspendre temporairement SGLT2i, metformine, IEC/sartan, diurétiques et AINS !",
       "Société Suisse de Néphrologie (SSN) et recommandations KDIGO adaptées en Suisse.",
       [
           ("proteger_nephron_corriger_anemie", "Freiner la perte de DFG et corriger l'anémie rénale dans la cible 100–120 g/l",
            "Cet axe abaisse la pression intraglomérulaire et stimule l'érythropoïèse après recharge martiale.", [
                ("nephroprotection_sglt2_sraa", "Bloqueurs du SRAA et inhibiteurs du cotransporteur SGLT2 néphroprotecteurs", "Le ramipril/candésartan et la dapagliflozine/empagliflozine réduisent l'albuminurie et ralentissent la progression vers la dialyse (diabétiques ou non).", "Enzyme de conversion / récepteur AT1 et cotransporteur tubulaire SGLT2", ["ramipril", "dapagliflozine"]),
                ("epo_fer_irc", "Agents stimulants l'érythropoïèse (ASE) et recharge martiale IV", "L'époétine/darbépoétine s'introduit après correction de la carence martiale (fer carboxymaltose) sans jamais dépasser une cible d'Hb de 100–120 g/l.", "Récepteur médullaire de l'érythropoïétine et réserves de ferritine", ["epoetine_alfa", "fer_carboxymaltose"]),
            ]),
           ("controler_phosphore_pth_eau", "Maîtriser l'hyperphosphatémie, l'hyperparathyroïdie secondaire et la réabsorption d'eau libre",
            "Cet axe protège les artères des calcifications phosphocalciques en IRC avancée et substitue le déficit central en ADH.", [
                ("chelateur_calcimimetique", "Chélateur non calcique du phosphate et calcimimétique parathyroïdien", "Le sévélamer capte le phosphate au milieu des repas sans apporter de calcium ; le cinacalcet sensibilise le récepteur CaSR pour freiner la PTH en dialyse (surveiller l'hypocalcémie !).", "Phosphate alimentaire intraluminal et récepteur parathyroïdien CaSR", ["sevelamer", "cinacalcet"]),
                ("analogue_v2_adh", "Agoniste sélectif des récepteurs V2 rénaux de la vasopressine", "La desmopressine traite le diabète insipide central sous restriction hydrique vespérale stricte pour éviter toute hyponatrémie convulsive.", "Récepteurs V2 du tube collecteur rénal (aquaporines-2)", ["desmopressine"]),
            ]),
       ]),

    _p("endocrinien_metabolique", "r_endocrinien_et_metabolisme__hypothalamus_et_hypophyse__tumoral", "prolactinome_et_pathologies_hypophysaires",
       "Hyperprolactinémie et adénomes hypophysaires à prolactine (prolactinome)",
       "L'adénome lactotrope hypophysaire sécrétant de la prolactine entraîne galactorrhée, aménorrhée/hypogonadisme et, au stade de macroadénome (>= 10 mm), céphalées et hémianopsie bitemporale par compression chiasmatique.",
       "Elle illustre dans le système Endocrinologie la seule tumeur hypophysaire dont le traitement de 1re intention (même compressive !) est médical.",
       "Avant toute IRM hypophysaire pour hyperprolactinémie modérée, exclure grossesse, hypothyroïdie primaire et médicaments antagonistes D2 (rispéridone, palipéridone, halopéridol, métoclopramide) !",
       "La cabergoline orale prise le soir au repas normalise la prolactine et fait fondre le macroprolactinome en quelques jours/semaines sans chirurgie transsphénoïdale de première ligne.",
       "Société Suisse d'Endocrinologie et de Diabétologie (SSED).",
       [
           ("freiner_lactotropes_d2", "Rétablir le frein dopaminergique tonique sur les cellules lactotropes hypophysaires",
            "Cet axe normalise la prolactinémie, restaure l'axe gonadotrope/fertilité et réduit le volume tumoral.", [
                ("agoniste_d2_hypophyse", "Agonistes dopaminergiques D2 sélectifs à longue durée d'action", "La cabergoline (1–2 prises hebdomadaires) est le traitement de 1re intention des micro- et macroprolactinomes et de l'inhibition post-partum de la lactation.", "Récepteurs dopaminergiques D2 des cellules lactotropes", ["cabergoline"]),
            ]),
       ]),

    _p("locomoteur_rhumatologique", "r_immunite_et_infection__immunite_adaptative__auto_immun", "lupus_vascularites_et_transplantation",
       "Lupus systémique, artérite à cellules géantes (Horton) et immunosuppression de greffe",
       "Ce pôle d'immunologie clinique regroupe le lupus érythémateux systémique (et néphropathie lupique), l'urgence vasculitique de l'artérite à cellules géantes et la trithérapie antirejet des greffes d'organes solides.",
       "Elle relie directement les cibles de l'immunité adaptative (calcineurine/IL-2, synthèse purique IMPDH, IL-6, TLR7/9) aux protocoles de sécurité suisses.",
       "Trois règles vitales : 1) ne jamais arrêter le Plaquenil® pendant une grossesse lupique, mais arrêter impérativement le CellCept® >= 6 semaines avant conception (relais Imurek®) ; 2) dans un Horton avec signes visuels, démarrer les corticoïdes haute dose SANS attendre la biopsie/écho temporale ; 3) chez le greffé sous tacrolimus/ciclosporine, proscrire pamplemousse, millepertuis, AINS et macrolides non adaptés !",
       "Sous tocilizumab (épargne cortisonique du Horton), la CRP reste normale même en cas d'infection grave ou de perforation diverticulaire.",
       "Société Suisse de Rhumatologie (SSR), Société Suisse d'Allergologie et d'Immunologie (SSAI) et Swisstransplant.",
       [
           ("controler_lupus_horton", "Éteindre la vascularite de Horton en urgence et contrôler le lupus systémique",
            "Cet axe protège le nerf optique dans l'artérite à cellules géantes et préserve le rein dans la néphropathie lupique.", [
                ("cortico_anti_il6_horton", "Glucocorticoïdes systémiques et anticorps anti-récepteur de l'IL-6", "La prednisone haute dose immédiate prévient la cécité du Horton et le tocilizumab hebdomadaire permet le sevrage cortisonique durable.", "Récepteur nucléaire glucocorticoïde GR et récepteur de l'IL-6", ["prednisone", "tocilizumab"]),
                ("hcq_mmf_lupus", "Antimalarique immunomodulateur de fond et inhibiteur d'IMPDH", "L'hydroxychloroquine (<= 5 mg/kg/j, maintenue pendant la grossesse !) est le socle de tout lupus ; le mycophénolate mofétil (tératogène majeur !) traite la néphropathie lupique.", "Récepteurs endosomaux TLR7/9 et enzyme IMPDH lymphocytaire", ["hydroxychloroquine", "mycophenolate_mofetil"]),
            ]),
           ("prevenir_rejet_greffe", "Prévenir le rejet cellulaire et humoral en transplantation d'organe solide",
            "Cet axe repose sur un inhibiteur de la calcineurine piloté par dosage sanguin résiduel associé au MMF/azathioprine.", [
                ("inhibiteurs_calcineurine", "Inhibiteurs de la calcineurine (tacrolimus et ciclosporine)", "Le tacrolimus et la ciclosporine bloquent la transcription d'IL-2 des lymphocytes T sous suivi strict du taux résiduel C0, de la créatinine et des interactions CYP3A4.", "Complexe FKBP12/cyclophiline — calcineurine (voie NFAT/IL-2)", ["tacrolimus", "ciclosporine", "azathioprine"]),
            ]),
       ]),

    _p("gyneco_obstetrical", "r_pelvis__uterus_et_col__endometriose_menopause_ivg", "endometriose_menopause_et_ivg_medicamenteuse",
       "Endométriose, ménopause (THM) et interruption médicamenteuse de grossesse",
       "Cette branche syndromique gynécologique réunit le traitement hormonal continu de l'endométriose douloureuse, le traitement hormonal substitutif transdermique du syndrome climatérique et le protocole séquentiel suisse d'interruption médicamenteuse de grossesse.",
       "Elle respecte la nosologie gynécologique suisse en distinguant la régulation hormonale et la santé reproductive des atteintes purement organiques.",
       "Jamais d'estradiol systémique seul chez une femme non hystérectomisée (cancer de l'endomètre -> associer la progestérone micronisée !), et exclure obligatoirement par échographie une grossesse extra-utérine avant toute prise de mifépristone.",
       "Préférer l'estradiol transdermique (sans surrisque thromboembolique veineux de 1er passage hépatique) ; prendre le diénogest 2 mg/j en continu sans pause.",
       "Société Suisse de Gynécologie et d'Obstétrique (SSGO) et cadre légal art. 119–120 CP.",
       [
           ("atrofier_endometriose_substituer_menopause", "Mettre au repos l'endométriose et substituer la ménopause symptomatique par voie transdermique",
            "Cet axe soulage les dysménorrhées/douleurs pelviennes chroniques et corrige les bouffées de chaleur invalidantes.", [
                ("progestatif_endometriose_thm", "Progestatif sélectif continu (diénogest) et estradiol transdermique", "Le diénogest 2 mg/j en continu atrophie les foyers d'endométriose ; l'estradiol transdermique (+ progestérone si utérus en place !) corrige la carence œstrogénique sans surrisque thrombotique hépatique.", "Récepteurs de la progestérone PR et récepteurs aux œstrogènes ER", ["dienogest", "estradiol_transdermique"]),
            ]),
           ("realiser_ivg_medicamenteuse", "Conduire le protocole séquentiel d'interruption médicamenteuse de grossesse intra-utérine",
            "Cet axe associe l'antiprogestatif préparateur à la prostaglandine utérotonique 36–48 h plus tard.", [
                ("mifepristone_misoprostol", "Antiprogestatif stéroïdien (mifépristone) suivi d'un analogue de PGE1 (misoprostol)", "Après exclusion échographique d'une GEU, la mifépristone détache la décidua et sensibilise l'utérus au misoprostol (+ antalgie AINS, anti-D si Rh- selon terme et contrôle à J14).", "Récepteurs déciduaux de la progestérone et récepteurs myométriaux aux prostaglandines", ["mifepristone", "misoprostol"]),
            ]),
       ]),

    _p("ophtalmologique_orl", "r_tete_et_cou__oeil_et_orbite__vasculaire", "dmla_humide_et_infections_oculo_auriculaires",
       "DMLA néovasculaire (anti-VEGF intravitréens), kératites et otites externes",
       "La dégénérescence maculaire liée à l'âge exsudative (« humide ») et l'œdème maculaire diabétique menacent la vision centrale par néovascularisation choroïdienne VEGF-dépendante, tandis que les otites externes et kératites bactériennes sur lentilles exigent une fluoroquinolone topique non ototoxique.",
       "Elle complète le pôle Ophtalmologie-ORL sur la rétine maculaire et les épithéliums cornéens et auriculaires.",
       "Deux urgences absolues : 1) douleur + rougeur + baisse visuelle 1 à 7 jours après une injection intravitréenne = endophtalmie aiguë ! 2) sur tympan perforé ou aérateur transtympanique, interdire tout aminoside auriculaire ototoxique et n'utiliser que l'ofloxacine/ciprofloxacine !",
       "Devant des métamorphopsies d'apparition rapide (lignes ondulées à la grille d'Amsler), adresser rapidement à l'ophtalmologue pour OCT maculaire et anti-VEGF intravitréen.",
       "Société Suisse d'Ophtalmologie (SSO) et Société Suisse d'Oto-Rhino-Laryngologie (SSORL).",
       [
           ("bloquer_vegf_retinien", "Résorber les néovaisseaux choroïdiens et l'œdème maculaire par injection intravitréenne",
            "Cet axe préserve et améliore l'acuité visuelle centrale selon un schéma mensuel puis « treat-and-extend ».", [
                ("anti_vegf_intravitreen", "Protéine de fusion anti-VEGF intravitréenne", "L'aflibercept piège le VEGF-A et le PlGF dans le vitré sous asepsie chirurgicale stricte et éducation aux signes d'endophtalmie.", "Facteurs angiogéniques intraoculaires VEGF-A, VEGF-B et PlGF", ["aflibercept"]),
            ]),
           ("traiter_otite_externe_keratite", "Éradiquer Pseudomonas aeruginosa et S. aureus sans aucune ototoxicité cochléaire",
            "Cet axe sécurise le traitement local du conduit auditif externe (même à tympan ouvert) et des infections oculaires externes.", [
                ("fq_topique_orl_opht", "Fluoroquinolone topique auriculaire et ophtalmique", "L'ofloxacine topique détruit Pseudomonas et les staphylocoques sans léser l'oreille interne (retirer immédiatement les lentilles de contact en cas de kératite !).", "ADN gyrase et topoisomérase IV bactériennes", ["ofloxacine_auriculaire_oculaire"]),
            ]),
       ]),
]
