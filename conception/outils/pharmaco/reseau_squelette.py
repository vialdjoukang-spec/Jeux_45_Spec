#!/usr/bin/env python3
"""Squelette du réseau « Pharmacologie systémique » (0 token).

Produit conception/prototypes/pharmaco-reseau/squelette.json au format JSON Canvas 1.0
étendu : Région → Structure → famille VIT DIT CAFÉ → (pathologie → axe → classe).
Aucune posologie : les feuilles portent « aProduire: true ».
Lancer : python3 conception/outils/pharmaco/reseau_squelette.py
"""
import json, re, unicodedata, pathlib

RACINE = pathlib.Path(__file__).resolve().parents[3]
MNEMO = json.load(open(RACINE / "conception/donnees/pharmaco/mnemonique.json"))["elements"]
SORTIE = RACINE / "conception/prototypes/pharmaco-reseau/squelette.json"
AP = "À produire."

COUL_FAM = ["#c0392b", "#7d3c98", "#a0522d", "#6b7a85", "#d35400",
            "#1f5f8b", "#11806a", "#c2185b", "#2e86c1", "#9a7d0a"]
FAMILLES = [("V", "Vasculaire"), ("I", "Infectieux"), ("T", "Traumatique"), ("D", "Dégénératif"),
            ("I", "Inflammatoire"), ("T", "Tumoral"), ("C", "Congénital"), ("A", "Auto-immun"),
            ("F", "Fonctionnel"), ("É", "Endocrinien")]

# (région, couleur, domaine, phrase, [(structure, « Ce que c'est »)])
REGIONS = [
 ("Tête et cou", "#2f6fb0", "somatique",
  "La tête et le cou regroupent les structures que l'on traverse du cuir chevelu jusqu'aux vaisseaux du cou ; la thyroïde, les parathyroïdes et l'hypophyse se rangent dans la région Endocrinien.", [
  ("Cuir chevelu", "Le cuir chevelu recouvre la voûte du crâne et porte les cheveux."),
  ("Boîte crânienne et massif facial", "Les os du crâne protègent l'encéphale et ceux de la face soutiennent les organes des sens."),
  ("Méninges et LCR", "Les méninges enveloppent l'encéphale et la moelle, et le liquide cérébro-spinal circule entre elles."),
  ("Encéphale", "L'encéphale réunit les hémisphères, les noyaux gris, le tronc cérébral et le cervelet ; il relève de la neurologie."),
  ("Vascularisation cérébrale", "Les artères carotides et vertébrales irriguent l'encéphale, et les sinus veineux le drainent."),
  ("Nerfs crâniens", "Les douze paires de nerfs crâniens innervent la tête, le cou et une partie des viscères."),
  ("Œil et orbite", "L'œil capte la lumière et l'orbite le loge avec ses muscles, ses paupières et ses voies lacrymales."),
  ("Oreille et équilibre", "L'oreille transmet le son et l'oreille interne renseigne le cerveau sur l'équilibre."),
  ("Nez, sinus et cavum", "Les fosses nasales et les sinus réchauffent l'air, et le cavum les relie au pharynx."),
  ("Cavité buccale, dents et glandes salivaires", "La bouche broie et humidifie les aliments grâce aux dents et aux glandes salivaires."),
  ("Pharynx et larynx", "Le pharynx aiguille l'air et les aliments, et le larynx protège les voies aériennes et produit la voix."),
  ("Vaisseaux du cou", "Les carotides, les vertébrales et les jugulaires traversent le cou entre la tête et le thorax."),
  ("Ganglions et masses cervicales", "Les ganglions cervicaux drainent la lymphe de la tête et du cou et révèlent souvent une maladie voisine."),
 ]),
 ("Rachis, moelle et racines", "#3b5998", "somatique",
  "Le rachis protège la moelle épinière et laisse sortir les racines nerveuses ; il relève de la neurologie et de l'appareil locomoteur.", [
  ("Rachis osseux et disques", "Les vertèbres et les disques forment l'axe porteur et mobile du tronc."),
  ("Moelle épinière", "La moelle épinière conduit les ordres moteurs et les messages sensitifs entre l'encéphale et le corps."),
  ("Cône terminal et queue de cheval", "La moelle se termine par le cône, puis les racines lombo-sacrées forment la queue de cheval."),
  ("Racines et plexus", "Les racines quittent la moelle et se regroupent en plexus avant de former les nerfs des membres."),
 ]),
 ("Thorax", "#b03a48", "somatique",
  "Le thorax contient le cœur, les poumons et les gros vaisseaux, protégés par la paroi costale et séparés de l'abdomen par le diaphragme.", [
  ("Paroi thoracique et côtes", "Les côtes, le sternum et les muscles intercostaux protègent les organes et assurent la ventilation."),
  ("Seins", "Les seins contiennent la glande mammaire, qui produit le lait après l'accouchement."),
  ("Plèvre", "La plèvre tapisse les poumons et la paroi et permet leur glissement à chaque respiration."),
  ("Trachée et bronches", "La trachée et les bronches conduisent l'air jusqu'aux bronchioles."),
  ("Poumons (parenchyme)", "Le parenchyme pulmonaire échange l'oxygène et le gaz carbonique à travers les alvéoles."),
  ("Circulation pulmonaire", "Les artères pulmonaires amènent le sang veineux aux poumons, qui le rendent oxygéné au cœur gauche."),
  ("Médiastin", "Le médiastin sépare les deux poumons et loge le cœur, les gros vaisseaux, la trachée, l'œsophage et le thymus."),
  ("Cœur : péricarde", "Le péricarde enveloppe le cœur dans un sac séreux qui limite sa dilatation."),
  ("Cœur : myocarde et cavités", "Le myocarde contracte les quatre cavités et propulse le sang dans les deux circulations."),
  ("Cœur : valves", "Les quatre valves imposent au sang un sens unique à travers le cœur."),
  ("Cœur : tissu de conduction", "Le tissu nodal génère l'influx électrique et le conduit des oreillettes aux ventricules."),
  ("Cœur : circulation coronaire", "Les artères coronaires nourrissent le myocarde en oxygène, surtout pendant la diastole."),
  ("Aorte thoracique", "L'aorte thoracique distribue le sang du ventricule gauche vers la tête, les membres supérieurs et l'abdomen."),
  ("Œsophage", "L'œsophage propulse le bol alimentaire du pharynx jusqu'à l'estomac."),
  ("Diaphragme", "Le diaphragme sépare le thorax de l'abdomen et constitue le principal muscle inspiratoire."),
 ]),
 ("Abdomen", "#b8860b", "somatique",
  "L'abdomen loge le tube digestif, ses glandes annexes, les reins et les gros vaisseaux, dans la cavité péritonéale et le rétropéritoine.", [
  ("Paroi abdominale", "Les muscles et les aponévroses de la paroi contiennent les viscères et peuvent laisser passer une hernie."),
  ("Péritoine", "Le péritoine tapisse la cavité abdominale et enveloppe une grande partie des viscères."),
  ("Estomac et duodénum", "L'estomac acidifie et brasse les aliments, puis le duodénum reçoit la bile et le suc pancréatique."),
  ("Intestin grêle", "L'intestin grêle absorbe la plus grande partie des nutriments."),
  ("Appendice", "L'appendice prolonge le cæcum et s'enflamme volontiers chez l'enfant et l'adulte jeune."),
  ("Côlon", "Le côlon réabsorbe l'eau et forme les selles."),
  ("Rectum et canal anal", "Le rectum stocke les selles et le canal anal en contrôle l'évacuation."),
  ("Foie", "Le foie métabolise les nutriments et les médicaments, synthétise les protéines et produit la bile."),
  ("Vésicule et voies biliaires", "La vésicule concentre la bile et les voies biliaires la conduisent au duodénum."),
  ("Pancréas exocrine", "Le pancréas exocrine sécrète les enzymes qui digèrent les graisses, les protéines et les sucres."),
  ("Rate", "La rate filtre le sang, détruit les globules usés et participe à l'immunité."),
  ("Reins", "Les reins filtrent le sang, règlent l'eau et les électrolytes et éliminent de nombreux médicaments."),
  ("Uretères", "Les uretères conduisent l'urine des reins jusqu'à la vessie."),
  ("Rétropéritoine", "Le rétropéritoine loge les reins, les surrénales, l'aorte et la veine cave derrière le péritoine."),
  ("Aorte abdominale et artères digestives", "L'aorte abdominale nourrit les viscères par le tronc cœliaque et les artères mésentériques."),
  ("Veines caves et système porte", "La veine porte conduit le sang digestif au foie, et les veines caves le ramènent au cœur."),
 ]),
 ("Pelvis", "#8e44ad", "somatique",
  "Le pelvis contient la vessie, les organes génitaux internes et le plancher pelvien, ainsi que l'utérus gravide pendant la grossesse.", [
  ("Vessie", "La vessie stocke l'urine et la vidange sous contrôle nerveux."),
  ("Urètre", "L'urètre conduit l'urine de la vessie vers l'extérieur."),
  ("Prostate et vésicules séminales", "La prostate entoure l'urètre de l'homme et produit une partie du liquide séminal."),
  ("Testicules et scrotum", "Les testicules produisent les spermatozoïdes et la testostérone."),
  ("Pénis", "Le pénis assure l'érection et le passage de l'urine et du sperme."),
  ("Utérus et col", "L'utérus accueille la grossesse et le col le relie au vagin."),
  ("Ovaires et trompes", "Les ovaires produisent les ovocytes et les hormones, et les trompes les conduisent vers l'utérus."),
  ("Vagin et vulve", "Le vagin et la vulve forment le tractus génital externe de la femme."),
  ("Plancher pelvien", "Les muscles du plancher pelvien soutiennent les viscères et participent à la continence."),
  ("Grossesse, fœtus et placenta", "Le placenta échange les gaz et les nutriments entre la mère et le fœtus et laisse passer de nombreux médicaments."),
  ("Post-partum et allaitement", "Le post-partum ramène l'organisme à l'état antérieur, et l'allaitement transmet certains médicaments au nourrisson."),
 ]),
 ("Membres et appareil locomoteur", "#2e7d32", "somatique",
  "Les membres réunissent os, articulations, muscles, tendons, nerfs et vaisseaux, que l'on parcourt de la racine vers l'extrémité.", [
  ("Épaule", "L'épaule relie le membre supérieur au tronc et offre la plus grande mobilité du corps."),
  ("Coude, poignet et main", "Le coude, le poignet et la main orientent et exécutent les gestes fins."),
  ("Hanche et bassin", "La hanche et le bassin transmettent le poids du tronc aux membres inférieurs."),
  ("Genou", "Le genou fléchit la jambe et supporte de fortes charges grâce aux ménisques et aux ligaments."),
  ("Cheville et pied", "La cheville et le pied amortissent et propulsent le corps à la marche."),
  ("Os longs et squelette", "Les os soutiennent le corps, stockent le calcium et abritent la moelle hématopoïétique."),
  ("Articulations et synoviale", "La synoviale nourrit le cartilage et lubrifie les articulations mobiles."),
  ("Muscles striés squelettiques", "Les muscles squelettiques produisent le mouvement volontaire."),
  ("Tendons, ligaments et bourses", "Les tendons transmettent la force du muscle à l'os, et les ligaments stabilisent les articulations."),
  ("Nerfs périphériques", "Les nerfs périphériques conduisent la motricité et la sensibilité des membres ; ils relèvent de la neurologie."),
  ("Jonction neuromusculaire", "La jonction neuromusculaire transmet l'influx du nerf au muscle par l'acétylcholine ; elle relève de la neurologie."),
  ("Artères des membres", "Les artères des membres apportent le sang oxygéné aux muscles et à la peau."),
  ("Veines et lymphatiques des membres", "Les veines et les lymphatiques ramènent le sang et la lymphe des membres vers le tronc."),
 ]),
 ("Peau et phanères", "#c0507a", "somatique",
  "La peau et ses annexes forment la barrière externe du corps, que l'on décrit de la surface vers la profondeur.", [
  ("Épiderme", "L'épiderme forme la couche superficielle et imperméable de la peau."),
  ("Derme et hypoderme", "Le derme porte les vaisseaux et les nerfs de la peau, et l'hypoderme stocke la graisse."),
  ("Cheveux et poils", "Les follicules pileux produisent les cheveux et les poils selon un cycle de croissance."),
  ("Ongles", "La matrice unguéale produit l'ongle, qui protège l'extrémité des doigts et des orteils."),
  ("Glandes sudorales et sébacées", "Les glandes sudorales règlent la température et les glandes sébacées graissent la peau."),
  ("Muqueuses", "Les muqueuses tapissent les orifices et les cavités ouvertes sur l'extérieur."),
  ("Plaies, ulcères et escarres", "Une plaie, un ulcère ou une escarre interrompt la barrière cutanée et cicatrise plus ou moins vite."),
 ]),
 ("Sang et hémostase", "#a93226", "transversal",
  "Le sang et l'hémostase forment un système transversal qui touche tout le corps à partir de la moelle osseuse.", [
  ("Moelle osseuse", "La moelle osseuse produit toutes les cellules du sang à partir des cellules souches."),
  ("Globules rouges", "Les globules rouges transportent l'oxygène grâce à l'hémoglobine."),
  ("Globules blancs", "Les globules blancs défendent l'organisme contre les infections."),
  ("Plaquettes", "Les plaquettes forment le clou plaquettaire qui arrête le saignement."),
  ("Coagulation et fibrinolyse", "La cascade de la coagulation consolide le caillot et la fibrinolyse le dissout ensuite."),
  ("Ganglions lymphatiques", "Les ganglions filtrent la lymphe et y présentent les antigènes aux lymphocytes."),
 ]),
 ("Immunité et infection", "#6c3483", "transversal",
  "L'immunité forme un système transversal qui défend tout le corps, des barrières jusqu'aux organes lymphoïdes.", [
  ("Barrières", "La peau, les muqueuses et leur microbiote empêchent la plupart des germes d'entrer."),
  ("Immunité innée", "L'immunité innée reconnaît rapidement les motifs communs des germes et déclenche l'inflammation."),
  ("Immunité adaptative", "Les lymphocytes B et T reconnaissent un antigène précis et gardent sa mémoire."),
  ("Complément", "Le complément marque et perce les germes et amplifie l'inflammation."),
  ("Thymus et organes lymphoïdes", "Le thymus éduque les lymphocytes T, et les organes lymphoïdes organisent la réponse immune."),
  ("Infection systémique et sepsis", "Le sepsis survient quand la réponse de l'hôte à une infection endommage ses propres organes."),
 ]),
 ("Endocrinien et métabolisme", "#9a7d0a", "transversal",
  "Le système endocrinien et le métabolisme forment un ensemble transversal : les glandes de la tête, du cou et de l'abdomen y sont réunies.", [
  ("Hypothalamus et hypophyse", "L'hypothalamus commande l'hypophyse, qui pilote les autres glandes endocrines."),
  ("Épiphyse", "L'épiphyse sécrète la mélatonine selon l'alternance du jour et de la nuit."),
  ("Thyroïde", "La thyroïde produit les hormones qui règlent le métabolisme de base."),
  ("Parathyroïdes", "Les parathyroïdes règlent la calcémie par la parathormone."),
  ("Surrénales", "Les surrénales produisent le cortisol, l'aldostérone, les androgènes et les catécholamines."),
  ("Pancréas endocrine", "Les îlots du pancréas sécrètent l'insuline et le glucagon qui règlent la glycémie."),
  ("Gonades (axe hormonal)", "Les ovaires et les testicules produisent les hormones sexuelles sous le contrôle de l'hypophyse."),
  ("Tissu adipeux et métabolisme énergétique", "Le tissu adipeux stocke l'énergie et sécrète des hormones qui règlent l'appétit."),
  ("Métabolisme lipidique", "Les lipoprotéines transportent le cholestérol et les triglycérides entre le foie et les tissus."),
  ("Métabolisme phosphocalcique et osseux", "Le calcium, le phosphate, la vitamine D et la parathormone règlent la solidité de l'os."),
  ("Eau, sodium et potassium", "Les reins et les hormones maintiennent l'eau et les électrolytes dans des limites étroites."),
 ]),
]

# Psychisme : CIM-10, par groupe d'âge ; le sommeil y est rangé (ordre de Vial).
PSY = ("Psychisme (psychiatrie)", "#1e8449",
  "Le psychisme relève de la psychiatrie, séparée de la neurologie ; il se classe selon la CIM-10 et par groupe d'âge, et il inclut le sommeil.", [
  ("Enfant et adolescent", "Ce groupe réunit les troubles qui débutent avant 18 ans ou qui demandent une prise en charge pédopsychiatrique.", [
    ("F70–F79 Retard mental", "Ce bloc range les déficits intellectuels apparus pendant le développement."),
    ("F80–F89 Troubles du développement psychologique", "Ce bloc range les troubles du langage, des apprentissages et du spectre de l'autisme."),
    ("F90–F98 Troubles du comportement et des émotions de l'enfance", "Ce bloc range l'hyperactivité, les troubles des conduites, les tics et l'énurésie."),
    ("F30–F39 et F40–F48 chez l'enfant", "Ce bloc range la dépression et l'anxiété, qui s'expriment autrement chez l'enfant."),
    ("Sommeil de l'enfant (F51, G47)", "Ce bloc range les insomnies, les parasomnies et les troubles du rythme veille-sommeil de l'enfant."),
  ]),
  ("Adulte", "Ce groupe réunit les troubles psychiatriques de l'adulte entre 18 et 65 ans environ.", [
    ("F10–F19 Troubles liés aux substances", "Ce bloc range l'intoxication, l'abus, la dépendance et le sevrage des substances psychoactives."),
    ("F20–F29 Schizophrénie et troubles délirants", "Ce bloc range les troubles psychotiques non organiques."),
    ("F30–F39 Troubles de l'humeur", "Ce bloc range les épisodes dépressifs, maniaques et le trouble bipolaire."),
    ("F40–F48 Troubles névrotiques et liés au stress", "Ce bloc range l'anxiété, les phobies, le TOC, les réactions au stress et les troubles somatoformes."),
    ("F50 Troubles des conduites alimentaires", "Ce bloc range l'anorexie mentale, la boulimie et les troubles apparentés."),
    ("Sommeil de l'adulte (F51, G47)", "Ce bloc range l'insomnie, l'hypersomnie et les troubles du rythme ; le sommeil se traite ici, en psychiatrie."),
    ("F60–F69 Troubles de la personnalité", "Ce bloc range les modes durables et rigides de pensée et de relation."),
  ]),
  ("Sujet âgé", "Ce groupe réunit les troubles qui touchent surtout la personne de plus de 65 ans.", [
    ("F00–F09 Troubles mentaux organiques", "Ce bloc range les démences et le delirium."),
    ("F30–F39 Dépression du sujet âgé", "Ce bloc range la dépression tardive, souvent masquée par des plaintes somatiques ou cognitives."),
    ("F10–F19 Substances chez le sujet âgé", "Ce bloc range l'usage d'alcool et de benzodiazépines, fréquent et souvent méconnu après 65 ans."),
    ("Sommeil du sujet âgé (F51, G47)", "Ce bloc range l'insomnie et les troubles du rythme liés au vieillissement."),
  ]),
 ])

# Exemple complet : Cœur, circulation coronaire → Vasculaire → cardiopathie ischémique.
SOURCE_EX = "AIPS Swissmedic (swissmedicinfo.ch) ; noms commerciaux suisses à vérifier ; recommandations ESC 2024 (syndromes coronariens chroniques)."
EX_FONCTIONNELLE = [
 ("Soulager l'angor (anti-angineux)", "Cet axe réduit la consommation d'oxygène du myocarde ou augmente son apport pour faire céder la douleur.", [
   ("Bêtabloquants", "bisoprolol (Concor®), métoprolol (Beloc Zok®)", "Les bêtabloquants ralentissent le cœur et allongent la diastole, ce qui améliore la perfusion coronaire."),
   ("Inhibiteurs calciques", "amlodipine (Norvasc®), diltiazem (Dilzem®)", "Les inhibiteurs calciques relâchent les artères et, pour certains, ralentissent le cœur."),
   ("Dérivés nitrés", "nitroglycérine sublinguale, isosorbide mononitrate", "Les dérivés nitrés dilatent les veines et les coronaires et soulagent la crise d'angor."),
   ("Ivabradine", "ivabradine (Procoralan®)", "L'ivabradine ralentit le nœud sinusal sans toucher à la contractilité."),
   ("Ranolazine", "ranolazine (Ranexa®)", "La ranolazine réduit la surcharge calcique de la cellule ischémique."),
 ]),
 ("Prévenir la thrombose (antithrombotiques)", "Cet axe empêche le caillot de se former sur une plaque fissurée.", [
   ("Antiagrégant de fond", "acide acétylsalicylique (Aspirine Cardio®)", "L'acide acétylsalicylique bloque la synthèse du thromboxane par les plaquettes."),
   ("Inhibiteurs P2Y12", "clopidogrel (Plavix®), ticagrélor (Brilique®)", "Les inhibiteurs P2Y12 empêchent l'ADP d'activer les plaquettes."),
   ("Anticoagulant à faible dose", "rivaroxaban (Xarelto®)", "Le rivaroxaban à faible dose, associé à l'aspirine, réduit les événements chez certains patients à haut risque."),
 ]),
 ("Stabiliser la plaque (hypolipémiants)", "Cet axe abaisse le LDL-cholestérol pour stabiliser la plaque et réduire les infarctus.", [
   ("Statines", "atorvastatine (Sortis®), rosuvastatine (Crestor®)", "Les statines abaissent le LDL-cholestérol et stabilisent la plaque d'athérome."),
   ("Ézétimibe", "ézétimibe (Ezetrol®)", "L'ézétimibe réduit l'absorption intestinale du cholestérol."),
   ("Anti-PCSK9", "évolocumab (Repatha®), alirocumab (Praluent®)", "Les anti-PCSK9 augmentent le nombre de récepteurs au LDL sur le foie."),
 ]),
 ("Freiner le remodelage (bloqueurs du SRAA)", "Cet axe protège le cœur et les vaisseaux en cas d'hypertension, de diabète ou de dysfonction ventriculaire.", [
   ("IEC", "ramipril (Triatec®), lisinopril (Zestril®)", "Les IEC réduisent la formation d'angiotensine II et protègent le myocarde."),
   ("Sartans (ARA II)", "candésartan (Atacand®), losartan (Cosaar®)", "Les sartans bloquent le récepteur AT1 quand l'IEC n'est pas toléré."),
 ]),
]
EX_BIOCHIMIQUE = [
 ("Récepteurs membranaires", "Ces classes se fixent sur un récepteur de la membrane cellulaire et en bloquent le signal.", [
   ("Antagonistes β1-adrénergiques", "bisoprolol (Concor®), métoprolol (Beloc Zok®)", "Ces molécules bloquent le récepteur β1 du cœur, couplé à la protéine Gs."),
   ("Antagonistes P2Y12 (thiénopyridines, triazolopyrimidines)", "clopidogrel (Plavix®), ticagrélor (Brilique®)", "Ces molécules bloquent le récepteur plaquettaire de l'ADP, de manière irréversible pour le clopidogrel."),
   ("Antagonistes du récepteur AT1 (sartans)", "candésartan (Atacand®), losartan (Cosaar®)", "Ces molécules empêchent l'angiotensine II d'agir sur son récepteur AT1."),
 ]),
 ("Canaux ioniques", "Ces classes ferment ou ralentissent un canal ionique de la membrane.", [
   ("Dihydropyridines (canal calcique L vasculaire)", "amlodipine (Norvasc®)", "Les dihydropyridines ferment surtout les canaux calciques L des artérioles."),
   ("Non-dihydropyridines (benzothiazépine, phénylalkylamine)", "diltiazem (Dilzem®), vérapamil (Isoptin®)", "Ces molécules ferment aussi les canaux calciques du cœur et ralentissent la conduction."),
   ("Inhibiteur du canal HCN (courant If)", "ivabradine (Procoralan®)", "L'ivabradine bloque le canal qui porte le courant pacemaker du nœud sinusal."),
   ("Inhibiteur du courant sodique tardif", "ranolazine (Ranexa®)", "La ranolazine bloque le courant sodique tardif du myocyte."),
 ]),
 ("Enzymes", "Ces classes inhibent une enzyme et privent la voie biologique de son produit.", [
   ("Inhibiteur irréversible de la COX-1 (salicylé)", "acide acétylsalicylique (Aspirine Cardio®)", "L'aspirine acétyle la cyclo-oxygénase 1 des plaquettes pour toute leur durée de vie."),
   ("Inhibiteurs de la HMG-CoA réductase (statines)", "atorvastatine (Sortis®), rosuvastatine (Crestor®)", "Les statines inhibent l'enzyme clé de la synthèse hépatique du cholestérol."),
   ("Inhibiteurs de l'enzyme de conversion (IEC)", "ramipril (Triatec®), lisinopril (Zestril®)", "Les IEC inhibent l'enzyme qui transforme l'angiotensine I en angiotensine II."),
   ("Inhibiteur direct du facteur Xa (xaban)", "rivaroxaban (Xarelto®)", "Le rivaroxaban inhibe directement le facteur Xa de la coagulation."),
 ]),
 ("Voie du monoxyde d'azote", "Ces classes libèrent du NO, qui active la guanylate cyclase et relâche le muscle lisse.", [
   ("Esters nitriques (donneurs de NO)", "nitroglycérine, isosorbide mononitrate", "Les esters nitriques libèrent du NO, qui augmente le GMP cyclique du muscle lisse vasculaire."),
 ]),
 ("Transporteurs et protéines circulantes", "Ces classes bloquent un transporteur ou neutralisent une protéine du plasma.", [
   ("Inhibiteur du transporteur NPC1L1", "ézétimibe (Ezetrol®)", "L'ézétimibe bloque le transporteur intestinal NPC1L1 du cholestérol."),
   ("Anticorps monoclonaux anti-PCSK9", "évolocumab (Repatha®), alirocumab (Praluent®)", "Ces anticorps neutralisent la PCSK9, qui détruit d'ordinaire les récepteurs au LDL."),
 ]),
]


def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("œ", "oe").replace("Œ", "Oe").replace("æ", "ae")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:40]


nodes, edges = [], []
ids = set()


def bulle(defn, pourquoi=AP, confusion=AP, retenir=AP):
    return {"def": defn, "pourquoi": pourquoi, "confusion": confusion, "retenir": retenir}


def add(nid, texte, niveau, parent, couleur, defn, **kw):
    assert nid not in ids, nid
    ids.add(nid)
    n = {"id": nid, "type": "text", "text": texte, "x": 0, "y": 0, "width": 200, "height": 44,
         "color": couleur, "niveau": niveau, "parent": parent, "bulle": bulle(defn, *kw.pop("rub", ()))}
    n.update(kw)
    nodes.append(n)
    if parent:
        edges.append({"id": "e_" + nid, "fromNode": parent, "fromSide": "right",
                      "toNode": nid, "toSide": "left", "toEnd": "arrow", "color": couleur,
                      **({"classif": kw["classif"]} if "classif" in kw else {})})
    return nid


def familles(pid, nom_structure, domaine, exemple=False):
    for i, (lettre, fam) in enumerate(FAMILLES):
        d = MNEMO[i]["definition"]
        fid = add(f"{pid}__{slug(fam)}", f"{lettre} · {fam}", "famille", pid, COUL_FAM[i],
                  f"Cette branche range les atteintes de la famille « {fam} » pour « {nom_structure} » : {d[0].lower() + d[1:]}",
                  famille=fam, lettre=lettre, domaine=domaine, aProduire=not (exemple and i == 0))
        if exemple and i == 0:
            exemple_coronaire(fid)


def exemple_coronaire(fid):
    pid = add(fid + "__cardiopathie_ischemique", "Cardiopathie ischémique (syndrome coronarien chronique)",
              "pathologie", fid, COUL_FAM[0],
              "La cardiopathie ischémique survient quand une plaque d'athérome rétrécit une coronaire et prive le myocarde d'oxygène à l'effort.",
              rub=("Elle se range en « Vasculaire » parce qu'un défaut d'apport sanguin lèse le myocarde.",
                   "La péricardite et le reflux gastro-œsophagien imitent la douleur, mais ils ne dépendent pas de l'effort.",
                   "Le traitement combine toujours un axe symptomatique (angor) et un axe pronostique (antithrombotique et hypolipémiant)."),
              exemple=True, source=SOURCE_EX)
    add(fid + "__sca", "Syndrome coronarien aigu", "pathologie", fid, COUL_FAM[0],
        "Le syndrome coronarien aigu survient quand une plaque se rompt et qu'un thrombus obstrue brutalement une coronaire.",
        aProduire=True)
    for cl, groupes in (("fonctionnelle", EX_FONCTIONNELLE), ("biochimique", EX_BIOCHIMIQUE)):
        for g, gdef, classes in groupes:
            gid = add(f"{pid}__{cl[0]}_{slug(g)}", g, "axe", pid, "#34495e" if cl == "biochimique" else "#1f6f8b",
                      gdef, classif=cl)
            for c, dci, cdef in classes:
                add(f"{gid}__{slug(c)}", c, "classe", gid, "#34495e" if cl == "biochimique" else "#1f6f8b",
                    cdef, classif=cl, dci=dci, aProduire=True,
                    rub=(f"Cette classe figure ici parce qu'elle sert l'axe « {g} ».", AP, AP))


add("racine", "Pharmacologie systémique", "racine", None, "#1d3a55",
    "Ce réseau descend de la région du corps vers ses structures, puis vers les familles d'atteintes VIT DIT CAFÉ, les pathologies et les classes de médicaments.")
for r, coul, dom, rdef, structs in REGIONS:
    rid = add("r_" + slug(r), r, "region", "racine", coul, rdef, domaine=dom)
    for s, sdef in structs:
        sid = add(f"{rid}__{slug(s)}", s, "structure", rid, coul, sdef, domaine=dom,
                  sousDomaine="neurologie" if "neurologie" in sdef or s in ("Moelle épinière", "Racines et plexus", "Cône terminal et queue de cheval", "Nerfs crâniens", "Méninges et LCR", "Vascularisation cérébrale") else None)
        familles(sid, s, dom, exemple=(s == "Cœur : circulation coronaire"))
r, coul, rdef, ages = PSY
rid = add("r_psychisme", r, "region", "racine", coul, rdef, domaine="psychiatrie")
for a, adef, blocs in ages:
    aid = add(f"{rid}__{slug(a)}", a, "age", rid, coul, adef, domaine="psychiatrie")
    for b, bdef in blocs:
        bid = add(f"{aid}__{slug(b)}", b, "bloc", aid, coul, bdef, domaine="psychiatrie")
        familles(bid, b, "psychiatrie")

for n in nodes:
    if n.get("sousDomaine") is None:
        n.pop("sousDomaine", None)

# Positions JSON Canvas (arbre entièrement déplié, classification fonctionnelle) pour Obsidian.
COLX = {"racine": 0, "region": 260, "structure": 520, "age": 520, "bloc": 780, "famille": 1040, "pathologie": 1300, "axe": 1580, "classe": 1860}
kids = {}
for n in nodes:
    kids.setdefault(n["parent"], []).append(n)
y = [0]


def place(n):
    ch = [c for c in kids.get(n["id"], []) if c.get("classif", "fonctionnelle") == "fonctionnelle"]
    if n["niveau"] == "famille" and n["aProduire"]:
        ch = []
    n["x"] = COLX[n["niveau"]] if n["niveau"] != "famille" or not n["id"].startswith("r_psychisme") else COLX["famille"]
    if n["niveau"] in ("pathologie", "axe", "classe"):
        n["width"] = 250
    if not ch:
        n["y"] = y[0]; y[0] += 56
    else:
        for c in ch:
            place(c)
        n["y"] = (ch[0]["y"] + ch[-1]["y"]) // 2


place(nodes[0])
for n in nodes:
    if n.get("classif") == "biochimique":
        n["x"] += 600

meta = {"spec": "JSON Canvas 1.0 étendu (jsoncanvas.org)", "titre": "Pharmacologie systémique — squelette",
        "date": "2026-12-04", "statut": "Squelette : charpente sans posologie ; feuilles « aProduire ».",
        "hierarchie": "Région → structure (psychisme : groupe d'âge → bloc CIM-10) → famille VIT DIT CAFÉ → pathologie → axe → classe",
        "classifications": {"fonctionnelle": "par but thérapeutique", "biochimique": "par cible moléculaire ou famille chimique"},
        "familles": [{"lettre": l, "famille": f, "couleur": COUL_FAM[i], "definition": MNEMO[i]["definition"]} for i, (l, f) in enumerate(FAMILLES)],
        "sources": "AIPS Swissmedic (swissmedicinfo.ch) pour toute posologie future ; DCI avec nom commercial suisse.",
        "producteur": "conception/outils/pharmaco/reseau_squelette.py (0 token)",
        "compte": {}}
for n in nodes:
    meta["compte"][n["niveau"]] = meta["compte"].get(n["niveau"], 0) + 1
SORTIE.parent.mkdir(parents=True, exist_ok=True)
json.dump({"_meta": meta, "nodes": nodes, "edges": edges}, open(SORTIE, "w"), ensure_ascii=False, separators=(",", ":"))
print(meta["compte"], len(edges), SORTIE.stat().st_size)
