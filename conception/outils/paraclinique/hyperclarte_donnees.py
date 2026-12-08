#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Donnees d'hyperclarte logico-deductive V2.1 pour Paraclinique :
  - Premisse directe en amont « 0. Principes Elementaires » pour chacun des 4 Piliers
  - Methode pas-a-pas en Biologie SI (anomalies elementaires -> regroupement syndromique -> gradation 5 paliers)
  - Glossaire interactif cliquable (.why-term) en 100 % phrases verbales.
"""

PREMISSE_4_PILIERS = {
    "biologie": {
        "id": "biologie",
        "titre": "0. Prémisse Élémentaire — Maîtriser la Biologie Clinique Suisse (SI)",
        "logique_globale": "Un bilan biologique ne se lit jamais ligne par ligne de façon isolée : le clinicien isole d'abord chaque anomalie élémentaire en unités SI, les assemble en un syndrome biologique cohérent, puis parcourt les causes du plus fréquent au piège rare.",
        "mnemo_code": "A → S → 5P",
        "mnemo_explication": "Retenez la séquence A → S → 5P : Anomalie élémentaire qualifiée, Syndrome biologique regroupé (formule dédiée), puis 5 Paliers étiologiques (Ultra-fréquents, Fréquents, Moins fréquents, Rares EFMH et Pièges).",
        "regles": [
            {
                "axe": "Étape A · Anomalies élémentaires",
                "classe": "Nommer l'anomalie avec le mot sémiologique exact",
                "logique": "Traduire immédiatement un chiffre en terme dédié (microcytose, acidémie, cytolyse, cholestase, hyperosmolarité) supprime toute ambiguïté et ouvre la bonne branche diagnostique.",
                "mnemo": "Retenez de toujours vérifier la valeur corrigée (calcium corrigé par l'albumine, trou anionique corrigé, sodium corrigé par la glycémie).",
            },
            {
                "axe": "Étape B · Regroupement syndromique",
                "classe": "Relier 2 ou 3 anomalies élémentaires en un syndrome",
                "logique": "Une anomalie isolée trompe souvent, tandis que le croisement de trois paramètres (ex. VGM + réticulocytes + ferritine, ou pH + PaCO2 + HCO3− + TA) réduit immédiatement le champ des hypothèses.",
                "mnemo": "Retenez les 4 grands regroupements SI suisses : Acido-basique (GOLDMARK), Anémies (VGM/Rétic), Foie (R = ALAT/PAL) et Rein (KDIGO + FENa).",
            },
            {
                "axe": "Étape C · Gradation en 5 paliers",
                "classe": "Ultra-fréquents → Fréquents → Moins fréquents → Rares EFMH → Pièges",
                "logique": "Classer les diagnostics par probabilité réelle évite d'oublier une cause banale tout en gardant un radar permanent sur les diagnostics rares à fort impact d'examen fédéral et les artéfacts.",
                "mnemo": "Retenez de toujours vérifier en dernier le palier 5 (Pièges pré-analytiques : hémolyse, garrot, bulle d'air, pseudo-hyponatrémie).",
            },
        ],
    },
    "imagerie": {
        "id": "imagerie",
        "titre": "0. Prémisse Élémentaire — Choisir et Lire l'Imagerie Suisse (ORaP)",
        "logique_globale": "Avant de prescrire un cliché, le médecin choisit la physique adaptée au tissu recherché (air, os, liquide, sang frais, parenchyme cérébral) tout en respectant l'ordonnance suisse sur la radioprotection (ORaP).",
        "mnemo_code": "R · U · C · I · N",
        "mnemo_explication": "Retenez les 5 modalités R-U-C-I-N : Radiographie (air/os rapide), Ultrasons (liquide/biliaire/grossesse sans rayons), CT (urgence sang/thorax/abdomen), IRM (tissus mous/cerveau/moelle sans rayons) et Nucléaire (fonction métabolique).",
        "regles": [
            {
                "axe": "1. Choix physique",
                "classe": "Adapter l'onde au contraste naturel de l'organe",
                "logique": "Les ultrasons traversent mal l'air et l'os mais excellent sur le foie, la vésicule et le rein ; le CT voit l'os, l'air et le sang frais en secondes ; l'IRM détaille les tissus mous et la moelle.",
                "mnemo": "Retenez Sang frais urgent = CT natif ; Moelle, ligaments ou AVC précoce = IRM ; Enfant, femme enceinte ou vésicule = Échographie.",
            },
            {
                "axe": "2. Sécurité ORaP & Contraste",
                "classe": "Principe ALARA, fonction rénale et grossesse",
                "logique": "Tout produit de contraste iodé impose de vérifier le DFG et les allergies, tandis que l'IRM exclut tout implant ferromagnétique et évite le gadolinium durant la grossesse.",
                "mnemo": "Retenez les 3 questions avant CT injecté : Grossesse exclue, DFG contrôlé et Allergie documentée.",
            },
            {
                "axe": "3. Lecture systématique",
                "classe": "Anomalie élémentaire → Syndrome radiologique → 5 paliers",
                "logique": "Identifier d'abord la densité ou le signal élémentaire (hyperdense, hypodense, hyperintense T2, signe de la silhouette) puis la topographie anatomique évite l'effet tunnel.",
                "mnemo": "Retenez ABCDE sur une radiographie thoracique (Airways, Breathing, Cardiac, Diaphragm, Everything else).",
            },
        ],
    },
    "explorations": {
        "id": "explorations",
        "titre": "0. Prémisse Élémentaire — Lire un Tracé Fonctionnel ou un ECG",
        "logique_globale": "Contrairement à l'imagerie qui photographie une forme, une exploration fonctionnelle enregistre un signal vivant (électrique, mécanique ou gazeux) qui s'interprète toujours dans le même ordre strict.",
        "mnemo_code": "É · N · R · S",
        "mnemo_explication": "Retenez É-N-R-S : Étalonnage technique vérifié, Tracé Normal de référence, Rupture pathologique mesurée au seuil, puis Sanction thérapeutique immédiate.",
        "regles": [
            {
                "axe": "1. Qualité du signal",
                "classe": "Étalonnage, vitesse et artéfacts avant toute conclusion",
                "logique": "Sur un ECG (25 mm/s, 10 mm/mV) comme sur une spirométrie (courbe reproductible), une erreur technique ou une inversion d'électrodes mime faussement une pathologie grave.",
                "mnemo": "Retenez de toujours vérifier aVR négatif sur un ECG et l'effort maximal sur une spirométrie avant d'interpréter.",
            },
            {
                "axe": "2. Seuils discriminants",
                "classe": "Comparer au seuil suisse validé",
                "logique": "Des seuils nets séparent l'urgence de la variante bénigne : VEMS/CVF < 0,70 pour l'obstruction, QTc > 500 ms pour le risque de torsades, sus-décalage ST dans deux dérivations contiguës.",
                "mnemo": "Retenez qu'un tracé normal entre deux crises n'exclut jamais un trouble paroxystique (Holter ou test de provocation).",
            },
        ],
    },
    "strategie": {
        "id": "strategie",
        "titre": "0. Prémisse Élémentaire — Stratégie Bayésienne et Smarter Medicine Suisse",
        "logique_globale": "Un examen paraclinique n'a de valeur que si son résultat modifie la probabilité diagnostique au point de changer votre décision thérapeutique.",
        "mnemo_code": "P × S = D",
        "mnemo_explication": "Retenez P × S = D : Probabilité pré-test estimée cliniquement, Sensibilité/Spécificité choisie selon le but (exclure vs confirmer), pour obtenir une Décision utile (Smarter Medicine).",
        "regles": [
            {
                "axe": "1. Exclure vs Confirmer",
                "classe": "SnNout (Sensible exclut) et SpPin (Spécifique confirme)",
                "logique": "Un test très sensible (D-dimères, troponine hs) écarte la maladie lorsqu'il est négatif à faible probabilité, mais un résultat positif exige toujours une confirmation spécifique.",
                "mnemo": "Retenez SnNout = Sensible Négatif écarte ; SpPin = Spécifique Positif confirme.",
            },
            {
                "axe": "2. Sobriété Smarter Medicine",
                "classe": "Éviter les cascades d'incidentalomes",
                "logique": "Multiplier les examens sans hypothèse préalable crée des faux positifs anxieux et des actes invasifs évitables sans améliorer la survie du patient.",
                "mnemo": "Posez toujours la question avant de cocher la case : ce résultat changera-t-il concrètement mon traitement aujourd'hui ?",
            },
        ],
    },
}

# Methode d'hyperclarte pas-a-pas dediee pour les fiches phares (Biologie SI ++++++++)
HYPERCLARTE_PHARES = {
    "bio_gazometrie_arterielle_kpa": {
        "anomalies_elementaires": [
            {
                "code": "A1",
                "terme": "Acidémie (pH < 7,35) vs Alcalémie (pH > 7,45)",
                "definition": "Le pH artériel mesure la concentration en protons libres et indique immédiatement le sens global du déséquilibre acido-basique.",
                "logique": "Une variation du pH ne suffit jamais seule : elle indique seulement la résultante nette entre le trouble primaire et la compensation.",
                "mnemo": "Retenez pH normal = 7,40 (± 0,05) ; sous 7,20, le myocarde répond mal aux catécholamines.",
            },
            {
                "code": "A2",
                "terme": "Trou anionique corrigé (Na − Cl − HCO3)",
                "definition": "Le trou anionique estime les anions organiques non mesurés (lactate, corps cétoniques, urates, toxiques) dans le plasma.",
                "logique": "Chaque baisse de 10 g/L d'albumine sous 40 g/L abaisse artificiellement le TA de 2,5 mmol/L et peut masquer une acidose grave sans la correction de Figge.",
                "mnemo": "Retenez TA normal = 8 à 12 mmol/L et ajoutez 2,5 par tranche de 10 g/L d'albumine manquante.",
            },
            {
                "code": "A3",
                "terme": "Compensation attendue (Formule de Winter)",
                "definition": "En acidose métabolique, l'hyperventilation abaisse la PaCO2 attendue autour de (1,5 × HCO3 + 8) ± 2 mmHg (diviser par 7,5 pour les kPa).",
                "logique": "Si la PaCO2 mesurée dépasse la valeur attendue, le patient associe une acidose respiratoire cachée ; si elle est trop basse, une alcalose respiratoire s'ajoute.",
                "mnemo": "Le clinicien retient la formule de Winter pour dépister obligatoirement un double trouble acido-basique caché.",
            },
            {
                "code": "A4",
                "terme": "Gradient alvéolo-artériel et Trou osmolaire",
                "definition": "Le trou osmolaire compare l'osmolalité mesurée au laboratoire et l'osmolalité calculée (2 × Na + glucose + urée en mmol/L).",
                "logique": "Un trou osmolaire supérieur à 10 mosm/kg devant une acidose à trou anionique élevé signale la présence d'alcools toxiques (méthanol, éthylène glycol).",
                "mnemo": "Retenez Trou anionique élevé + Trou osmolaire élevé = intoxication aux alcools toxiques jusqu'à preuve du contraire.",
            },
        ],
        "regroupement_syndromique": {
            "titre": "Regroupement syndromique : pH + PaCO2 + HCO3− + Trou anionique corrigé",
            "formule_logique": "pH < 7,35 + HCO3− < 22 mmol/L + TA corrigé > 12 mmol/L = Acidose métabolique par accumulation d'acides organiques.",
            "mnemo_code": "GOLDMARK / HARDUP",
            "mnemo_detail": "Le médecin retient GOLDMARK pour le TA élevé (Glycols, Oxoproline, L-lactate, D-lactate, Méthanol, Aspirine, Rein, Kétoacidose) et HARDUP pour le TA normal (Hyperalimentation, Acétazolamide, Rein tubulaire, Diarrhée, Urétéro-sigmoïdostomie, Pancréas).",
            "explication": "L'assemblage séquentiel du pH, des bicarbonates, de la PaCO2 en kPa et du trou anionique corrigé classe avec certitude 100 % des troubles simples et mixtes en moins de soixante secondes.",
        },
        "gradation_5_niveaux": {
            "ultra_frequents": [
                {"nom": "Acidose lactique (Sepsis, Choc, Hypoperfusion)", "pourquoi": "L'hypoperfusion tissulaire bascule le métabolisme vers la glycolyse anaérobie productrice d'acide lactique.", "discriminant": "Le lactate plasmatique dépasse 2,0 mmol/L (souvent > 4,0) dans un contexte de sepsis, d'état de choc ou d'ischémie."},
                {"nom": "Acidocétose diabétique (DT1 ou iSGLT2)", "pourquoi": "La carence insulinique libère massivement des acides gras transformés en corps cétoniques acides par le foie.", "discriminant": "La cétonémie bêta-hydroxybutyrate dépasse 3,0 mmol/L ; la glycémie peut rester normale sous inhibiteur SGLT2."},
                {"nom": "Décompensation hypercapnique de BPCO", "pourquoi": "L'épuisement ventilatoire retient le CO2 alvéolaire au-delà de 6,0 kPa et effondre le pH artériel.", "discriminant": "La PaCO2 s'élève avec des bicarbonates souvent augmentés par compensation chronique préalable."},
            ],
            "frequents": [
                {"nom": "Insuffisance rénale aiguë ou chronique sévère", "pourquoi": "Le rein défaillant n'excrète plus les acides fixes (sulfates, phosphates) et ne régénère plus les bicarbonates.", "discriminant": "La créatinine et l'urée s'élèvent nettement avec une hyperkaliémie fréquente associée."},
                {"nom": "Diarrhées abondantes (Acidose hyperchlorémique TA normal)", "pourquoi": "Les selles liquides riches en bicarbonates provoquent une perte digestive compensée par une réabsorption de chlore.", "discriminant": "Le trou anionique plasmatique reste normal et le trou anionique urinaire devient franchement négatif."},
                {"nom": "Alcalose métabolique sur vomissements ou diurétiques", "pourquoi": "La perte gastrique d'acide chlorhydrique ou la contraction volémique élève les bicarbonates au-delà de 26 mmol/L.", "discriminant": "Le chlore urinaire descend sous 20 mmol/L lors des vomissements et la kaliémie diminue."},
            ],
            "moins_frequents": [
                {"nom": "Acidocétose alcoolique ou de jeûne prolongé", "pourquoi": "Le déficit en glycogène hépatique et l'alcoolisation orientent le métabolisme vers la cétogenèse sans hyperglycémie.", "discriminant": "La glycémie reste normale ou basse tandis que le patient présente des vomissements récents et un contexte d'alcoolisme."},
                {"nom": "Acidose tubulaire rénale (Types 1, 2 et 4)", "pourquoi": "Le tubule rénal ne sécrète plus les protons ou perd les bicarbonates malgré une filtration glomérulaire conservée.", "discriminant": "Le trou anionique plasmatique reste normal mais le trou anionique urinaire devient positif."},
            ],
            "rares_efmh": [
                {"nom": "Intoxication au méthanol ou à l'éthylène glycol", "pourquoi": "L'alcool déshydrogénase transforme ces alcools en acide formique (cécité) ou oxalique (cristaux rénaux).", "discriminant": "Un trou osmolaire > 10 mosm/kg accompagne une acidose sévère à TA élevé et impose le fomépizole en urgence."},
                {"nom": "Acidose à la 5-oxoproline (Paracétamol chronique)", "pourquoi": "L'épuisement du glutathion chez un patient dénutri sous paracétamol chronique et flucloxacilline provoque une accumulation de pyroglutamine.", "discriminant": "Le lactate, les cétones et la fonction rénale restent normaux malgré un trou anionique nettement élevé."},
                {"nom": "Intoxication aux salicylés (Aspirine)", "pourquoi": "Les salicylés stimulent directement le centre respiratoire tout en découplant la phosphorylation oxydative.", "discriminant": "Le bilan révèle un double trouble classique associant alcalose respiratoire primitive et acidose métabolique à TA élevé."},
            ],
            "pieges": [
                {"nom": "Hypoalbuminémie masquant un trou anionique élevé", "pourquoi": "L'albumine représente le principal anion non mesuré normal ; sa baisse fausse le calcul brut.", "discriminant": "Appliquez toujours la correction de Figge avant d'affirmer qu'un trou anionique est normal."},
                {"nom": "Double trouble masqué derrière un pH normal", "pourquoi": "Une acidose métabolique et une alcalose respiratoire simultanées peuvent ramener le pH exactement entre 7,35 et 7,45.", "discriminant": "Un pH normal accompagné d'une PaCO2 et de bicarbonates anormaux signe toujours un trouble mixte."},
                {"nom": "Bulle d'air ou délai > 15 min dans la seringue", "pourquoi": "L'air ambiant élève la PaO2 et abaisse la PaCO2, tandis que la glycolyse leucocytaire consomme l'oxygène et produit du lactate.", "discriminant": "Excluez tout artéfact pré-analytique devant un résultat incohérent avec la SpO2 et la clinique."},
            ],
        },
    },
}

# Glossaire interactif cliquable (.why-term) pour Paraclinique (Biologie, Imagerie, Explorations)
GLOSSAIRE_WHY_PARA = {
    "trou anionique": {
        "terme": "Trou anionique",
        "definition": "Le trou anionique (Na − Cl − HCO3) mesure indirectement les acides organiques non dosés en routine dans le plasma.",
        "logique": "Il sépare immédiatement les acidoses métaboliques par gain d'acide (TA > 12 mmol/L) des pertes de bicarbonates (TA normal).",
        "mnemo": "Retenez GOLDMARK si TA élevé et HARDUP si TA normal, toujours après correction par l'albumine.",
    },
    "acidémie": {
        "terme": "Acidémie",
        "definition": "L'acidémie correspond à un pH sanguin artériel inférieur à 7,35, traduisant un excès net d'ions H+ circulants.",
        "logique": "Elle se distingue de l'acidose (processus physiopathologique), car un patient peut présenter une acidose compensée ou mixte avec pH normal.",
        "mnemo": "Retenez le suffixe -ÉMIE = valeur du pH dans le sang, et -OSE = mécanisme en cours.",
    },
    "alcalémie": {
        "terme": "Alcalémie",
        "definition": "L'alcalémie correspond à un pH sanguin artériel supérieur à 7,45.",
        "logique": "Elle provient soit d'une hyperventilation alvéolaire (PaCO2 basse) soit d'une perte d'acides ou surcharge en bicarbonates (HCO3− élevé).",
        "mnemo": "Retenez qu'une alcalémie sévère abaisse le calcium ionisé et déclenche paresthésies et tétanie.",
    },
    "formule de winter": {
        "terme": "Formule de Winter",
        "definition": "La formule de Winter calcule la PaCO2 compensatrice attendue lors d'une acidose métabolique : PaCO2 (mmHg) = 1,5 × HCO3− + 8 ± 2.",
        "logique": "Tout écart au-delà de ± 2 mmHg (± 0,3 kPa) prouve qu'un second trouble respiratoire s'ajoute à l'acidose métabolique.",
        "mnemo": "Retenez 1,5 × HCO3 + 8, puis divisez par 7,5 pour obtenir la valeur suisse en kPa.",
    },
    "correction de figge": {
        "terme": "Correction de Figge",
        "definition": "La correction de Figge ajoute 2,5 mmol/L au trou anionique calculé pour chaque tranche de 10 g/L d'albumine en dessous de 40 g/L.",
        "logique": "L'albumine porte des charges négatives ; chez un patient dénutri ou cirrhotique, oublier cette correction fait rater une acidose lactique ou toxique.",
        "mnemo": "Retenez +2,5 au trou anionique chaque fois que l'albumine chute de 10 g/L sous 40.",
    },
    "trou osmolaire": {
        "terme": "Trou osmolaire",
        "definition": "Le trou osmolaire correspond à la différence entre l'osmolalité plasmatique mesurée et l'osmolalité calculée (2 × Na + glucose + urée).",
        "logique": "Une valeur supérieure à 10 mosm/kg révèle la présence de molécules osmotiquement actives non mesurées comme l'éthanol, le méthanol ou l'éthylène glycol.",
        "mnemo": "Retenez Trou osmolaire > 10 + Acidose TA élevé = appel immédiat à Tox Info 145 et fomépizole.",
    },
    "smarter medicine": {
        "terme": "Smarter Medicine",
        "definition": "Smarter Medicine Suisse rassemble les recommandations nationales identifiant les examens et traitements inutiles voire nuisibles.",
        "logique": "Éviter une radiographie en lombalgie commune ou des D-dimères à haut risque protège le patient contre les irradiations et les cascades d'incidentalomes.",
        "mnemo": "Retenez qu'en médecine suisse, savoir ne pas prescrire un examen inutile protège autant que prescrire le bon.",
    },
    "orap": {
        "terme": "ORaP",
        "definition": "L'Ordonnance suisse sur la radioprotection encadre strictement la justification et l'optimisation de chaque exposition médicale aux rayons ionisants.",
        "logique": "Le médecin choisit l'échographie ou l'IRM chaque fois qu'elles répondent aussi bien à la question, sans jamais retarder un CT vital.",
        "mnemo": "Retenez les deux piliers ORaP : Justification tracée et Dose minimale (ALARA).",
    },
    "kilopascals": {
        "terme": "Kilopascals (kPa)",
        "definition": "Le kilopascal constitue l'unité légale du Système International utilisée en Suisse pour exprimer la PaO2 et la PaCO2.",
        "logique": "Pour convertir rapidement, divisez les mmHg par 7,5 : une PaCO2 normale de 35–45 mmHg équivaut à 4,7–6,0 kPa.",
        "mnemo": "Retenez les deux bornes suisses en kPa : PaCO2 normale = 4,7 à 6,0 kPa et PaO2 normale = 10,0 à 13,3 kPa.",
    },
    "hypoalbuminémie": {
        "terme": "Hypoalbuminémie",
        "definition": "Une hypoalbuminémie correspond à une albumine plasmatique inférieure à 35 g/L, fréquente dans la cirrhose, le syndrome néphrotique ou l'inflammation.",
        "logique": "Elle abaisse faussement la calcémie totale et le trou anionique brut tout en augmentant la fraction libre de certains médicaments.",
        "mnemo": "Retenez les deux calculs à corriger dès que l'albumine baisse : Calcémie totale et Trou anionique.",
    },
    "d-dimères": {
        "terme": "D-dimères",
        "definition": "Les D-dimères mesurent des produits de dégradation de la fibrine stabilisée libérés lors de toute activation de la coagulation et de la fibrinolyse.",
        "logique": "Très sensibles mais peu spécifiques, ils servent uniquement à exclure une thrombose lorsque la probabilité pré-test est faible ou intermédiaire.",
        "mnemo": "Retenez le seuil ajusté après 50 ans : Âge × 10 µg/L, et jamais de D-dimères si le score de Wells est élevé.",
    },
    "lactate": {
        "terme": "Lactate",
        "definition": "Le lactate plasmatique reflète la production anaérobie d'acide lactique lors d'une hypoperfusion tissulaire, d'un sepsis ou d'une ischémie.",
        "logique": "Un lactate supérieur à 2,0 mmol/L signale une souffrance cellulaire occulte même si la pression artérielle paraît encore normale.",
        "mnemo": "Retenez Lactate > 2 mmol/L = alerte hypoperfusion ; sa décroissance sous remplissage confirme la réponse au traitement.",
    },
}


def generer_hyperclarte_generique(pilier, titre, groupe, profils, radar, verbaliser):
    """Genere une methode pas-a-pas 3 paliers + gradation 5 niveaux coherente pour toute fiche non phare."""
    p_noms = [p["nom"] for p in (profils or []) if p.get("nom")]
    anomalies = [
        {
            "code": "A1",
            "terme": f"Anomalie élémentaire de {titre[:32]}",
            "definition": verbaliser(f"Le médecin qualifie d'abord la variation élémentaire de {titre} par rapport aux valeurs de référence suisses."),
            "logique": verbaliser(f"Isoler précisément l'anomalie élémentaire évite de confondre une variante physiologique avec un syndrome pathologique dans {groupe}."),
            "mnemo": verbaliser(f"Retenez de toujours comparer {titre} au contexte clinique et aux normes ajustées au terrain."),
        },
        {
            "code": "A2",
            "terme": "Cinétique et sévérité critique",
            "definition": verbaliser(f"La vitesse d'apparition et l'amplitude de l'anomalie sur {titre} déterminent le degré d'urgence."),
            "logique": verbaliser("Une variation brutale traduit généralement une agression aiguë menaçante tandis qu'une dérive lente oriente vers une atteinte chronique."),
            "mnemo": verbaliser("Retenez de toujours comparer la valeur du jour aux résultats antérieurs du patient."),
        },
        {
            "code": "A3",
            "terme": "Corrélation pré-analytique et terrain",
            "definition": verbaliser(f"L'interprétation de {titre} intègre les conditions techniques, les médicaments en cours et la fonction rénale ou hépatique."),
            "logique": verbaliser("De nombreux traitements courants ou artéfacts techniques modifient ce paramètre sans véritable maladie sous-jacente."),
            "mnemo": verbaliser("Retenez de vérifier l'ordonnance et la qualité du prélèvement avant toute conclusion définitive."),
        },
    ]

    mnemo_code = "A → S → 5P" if pilier == "biologie" else ("R·U·C·I·N" if pilier == "imagerie" else ("É·N·R·S" if pilier == "explorations" else "P × S = D"))
    regroupement = {
        "titre": f"Regroupement syndromique · {titre}",
        "formule_logique": verbaliser(f"Le clinicien croise l'anomalie élémentaire de {titre} avec la clinique et les examens complémentaires de {groupe} pour définir le syndrome."),
        "mnemo_code": mnemo_code,
        "mnemo_detail": verbaliser(f"Retenez la logique {mnemo_code} : qualifiez l'anomalie élémentaire, assemblez le syndrome cohérent puis classez les diagnostics selon leur fréquence réelle."),
        "explication": verbaliser(f"Ce regroupement systématique relie directement le résultat de {titre} aux pathologies de {groupe} sans omission."),
    }

    u1 = p_noms[0] if len(p_noms) > 0 else f"Étiologie courante de {groupe}"
    f1 = p_noms[1] if len(p_noms) > 1 else f"Présentation classique liée à {titre}"
    m1 = p_noms[2] if len(p_noms) > 2 else f"Cause secondaire ou iatrogène dans {groupe}"
    r1 = p_noms[3] if len(p_noms) > 3 else f"Variante rare à haut rendement EFMH ({groupe})"
    fp0 = (radar.get("faux_positifs") or ["Un artéfact technique ou une interférence médicamenteuse peut simuler une anomalie."])[0]
    fn0 = (radar.get("faux_negatifs") or ["Un examen précoce ou un trouble intermittent peut masquer la pathologie."])[0]

    gradation = {
        "ultra_frequents": [
            {"nom": u1, "pourquoi": verbaliser(f"Ce tableau représente la cause prioritaire la plus fréquemment rencontrée devant une anomalie de {titre}."), "discriminant": verbaliser(f"La concordance entre l'anamnèse, le status ciblé et le résultat de {titre} confirme rapidement cette hypothèse.")},
        ],
        "frequents": [
            {"nom": f1, "pourquoi": verbaliser(f"Cette étiologie classique doit toujours être évaluée dès la première lecture de {titre}."), "discriminant": verbaliser("Le contexte clinique et un examen complémentaire simple permettent de la distinguer de la cause principale.")},
        ],
        "moins_frequents": [
            {"nom": m1, "pourquoi": verbaliser(f"Lorsque les causes usuelles manquent, le médecin recherche activement cette origine moins fréquente ou médicamenteuse."), "discriminant": verbaliser("La révision complète des médicaments et un bilan ciblé de deuxième ligne orientent le diagnostic.")},
        ],
        "rares_efmh": [
            {"nom": r1, "pourquoi": verbaliser(f"Cette entité rare reste un classique de l'examen fédéral suisse car son retard diagnostique engage le pronostic."), "discriminant": verbaliser("Un signe atypique ou une résistance au traitement initial doit déclencher la recherche spécifique.")},
        ],
        "pieges": [
            {"nom": "Artéfact pré-analytique ou faux positif", "pourquoi": verbaliser(fp0), "discriminant": verbaliser("Une discordance franche avec l'état clinique du patient impose un contrôle technique avant d'agir.")},
            {"nom": "Faux négatif ou stade trop précoce", "pourquoi": verbaliser(fn0), "discriminant": verbaliser("Une forte probabilité clinique pré-test impose de répéter l'examen ou de choisir la modalité de référence.")},
        ],
    }
    return {
        "anomalies_elementaires": anomalies,
        "regroupement_syndromique": regroupement,
        "gradation_5_niveaux": gradation,
    }
