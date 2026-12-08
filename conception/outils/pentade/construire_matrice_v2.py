#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit les donnees de production de la Matrice Integree des 5 Niveaux (Pentade V2).

Source (lecture seule, ZERO-QCM-PEEK, suppression immediate de la cle 'pratique') :
  - conception/prototypes/pentade/pentade-data.json

Sortie :
  - conception/prototypes/pentade/pentade-matrice-v2.json
"""
import json
import pathlib
import re
import sys
import unicodedata
from functools import lru_cache

sys.stdout.reconfigure(encoding="utf-8")

RACINE = pathlib.Path(__file__).resolve().parents[3]
PENTADE = RACINE / "conception" / "prototypes" / "pentade"
SRC = PENTADE / "pentade-data.json"
OUT = PENTADE / "pentade-matrice-v2.json"

sys.path.insert(0, str(RACINE / "conception" / "outils" / "pharmacologie"))
import verifier_phrases as vp  # noqa: E402

NLP = vp.charger_nlp()

# Constantes et formules suisses par systeme (100 % phrases verbales)
CONSTANTES_PAR_SYSTEME = {
    "sys_cardiovasculaire": [
        ("FEVG > 50 %", "Fraction d'éjection normale", "Lorsque la fraction d'éjection descend sous 40 %, le patient souffre d'une insuffisance cardiaque à fraction d'éjection réduite."),
        ("DC = FC × VES", "Débit cardiaque (4–6 L/min)", "Une tachycardie excessive réduit la durée de la diastole et abaisse le volume d'éjection."),
        ("PCP < 15 mmHg", "Pression capillaire pulmonaire", "Au-delà de 18 mmHg, la transsudation alvéolaire déclenche un œdème aigu du poumon."),
        ("PA = DC × RVS", "Pression artérielle moyenne", "Les vasodilatateurs artériels abaissent les résistances et soulagent immédiatement la postcharge."),
    ],
    "sys_respiratoire": [
        ("PaO2 10,0–13,3 kPa", "Oxygénation artérielle SI", "Une PaO2 inférieure à 8,0 kPa confirme une insuffisance respiratoire hypoxémique sévère."),
        ("PaCO2 4,7–6,0 kPa", "Ventilation alvéolaire SI", "Une élévation aiguë de la PaCO2 révèle une hypoventilation alvéolaire menaçant la conscience."),
        ("VEMS / CVF > 0,70", "Indice de Tiffeneau", "Un rapport inférieur à 0,70 après bronchodilatateur confirme un syndrome ventilatoire obstructif."),
        ("SpO2 94–98 %", "Saturation pulsée usuelle", "Dans la BPCO hypercapnique, l'équipe soignante maintient une cible comprise entre 88 et 92 %."),
    ],
    "sys_neurologique": [
        ("PPC = PAM − PIC", "Pression de perfusion cérébrale", "Le clinicien maintient une pression de perfusion cérébrale supérieure à 60 mmHg pour éviter l'ischémie."),
        ("PIC < 15 mmHg", "Pression intracrânienne normale", "Une pression intracrânienne dépassant 20 mmHg expose le patient à un engagement cérébral mortel."),
        ("GCS 3 à 15", "Score de Glasgow", "Un score de Glasgow inférieur ou égal à 8 impose la protection immédiate des voies aériennes."),
        ("Glycorachie > 60 %", "Rapport LCR / glycémie", "Une hypoglycorachie associée à des neutrophiles dans le LCR oriente vers une méningite bactérienne."),
    ],
    "sys_renal_uro": [
        ("DFG > 90 mL/min", "Filtration glomérulaire CKD-EPI", "Un débit de filtration glomérulaire inférieur à 60 mL/min durant trois mois confirme une maladie rénale chronique."),
        ("Kaliémie 3,5–5,0", "Potassium plasmatique (mmol/L)", "Une hyperkaliémie supérieure à 6,0 mmol/L menace l'excitabilité myocardique et impose un ECG immédiat."),
        ("Natrémie 135–145", "Sodium plasmatique (mmol/L)", "La correction d'une hyponatrémie chronique ne dépasse jamais 8 mmol/L en vingt-quatre heures."),
        ("Diurèse > 0,5 mL/kg/h", "Débit urinaire minimal", "Une oligurie prolongée signale une hypoperfusion rénale ou une obstruction des voies urinaires."),
    ],
    "sys_endocrinien": [
        ("TSH 0,4–4,0 mU/L", "Axe thyréotrope", "La TSH constitue l'examen le plus sensible pour dépister une dysthyroïdie périphérique."),
        ("Glycémie 4,0–5,5", "Glycémie à jeun (mmol/L)", "Une glycémie à jeun supérieure ou égale à 7,0 mmol/L à deux reprises confirme un diabète sucré."),
        ("HbA1c < 48 mmol/mol", "Hémoglobine glyquée (< 6,5 %)", "L'hémoglobine glyquée reflète l'équilibre glycémique moyen des deux à trois derniers mois."),
        ("Ca corr. 2,15–2,55", "Calcémie corrigée (mmol/L)", "Le médecin corrige toujours la calcémie totale par l'albuminémie avant de conclure à une dyskalcémie."),
    ],
    "sys_digestif": [
        ("Gradient porto-cave", "Pression portale (< 5 mmHg)", "Au-delà de 10 mmHg, l'hypertension portale favorise l'apparition de varices œsophagiennes et d'ascite."),
        ("INR 0,9–1,1", "Synthèse hépatique (Facteur V)", "Une élévation rapide de l'INR avec encéphalopathie révèle une insuffisance hépatocellulaire aiguë grave."),
        ("Bilirubine < 21 µmol/L", "Métabolisme biliaire SI", "Un ictère devient cliniquement visible sur les sclérotiques lorsque la bilirubinémie dépasse 40 µmol/L."),
        ("Lipase < 60 U/L", "Enzyme pancréatique SI", "Une lipase dépassant trois fois la norme avec douleur épigastrique typique confirme une pancréatite aiguë."),
    ],
    "sys_hematologie": [
        ("Hb 120–160 g/L", "Hémoglobine suisse (g/L)", "Une anémie se classe d'abord par le volume globulaire moyen (VGM) et le compte des réticulocytes."),
        ("Plaquettes 150–400", "Thrombocytes (G/L)", "Un taux plaquettaire inférieur à 20 G/L expose le patient à des hémorragies muqueuses spontanées."),
        ("Neutrophiles > 1,5", "Polynucléaires (G/L)", "Sous 0,5 G/L avec fièvre, le patient présente une neutropénie fébrile imposant une antibiothérapie dans l'heure."),
        ("VGM 80–100 fL", "Volume globulaire moyen", "Une microcytose oriente vers une carence martiale ou une thalassémie tandis qu'une macrocytose évoque la vitamine B12."),
    ],
    "default": [
        ("Homéostasie SI", "Constantes suisses de référence", "Le médecin interprète chaque constante biologique ou hémodynamique en unités SI suisses selon l'âge."),
        ("Équilibre perfusion", "Apport versus besoin tissulaire", "Toute rupture entre apport vasculaire et demande métabolique déclenche une souffrance cellulaire mesurable."),
        ("Seuil compensé", "Réserve fonctionnelle d'organe", "Les symptômes cliniques apparaissent souvent lorsque les mécanismes de compensation physiologique s'épuisent."),
        ("Cible moléculaire", "Lien physiopathologie-pharmaco", "Chaque médicament agit en restaurant une fonction physiologique ou en bloquant une cascade lésionnelle identifiée."),
    ],
}

SYS_TO_PHARMA_PARTIE = {
    "sys_cardiovasculaire": "p2",
    "sys_respiratoire": "p2",
    "sys_hematologie": "p2",
    "sys_neurologique": "p3",
    "sys_psychiatrie": "p3",
    "sys_digestif": "p4",
    "sys_renal_uro": "p4",
    "sys_endocrinien": "p4",
    "sys_gyneco_obst": "p4",
    "sys_infectieux": "p5",
    "sys_immunologie": "p5",
    "sys_locomoteur": "p5",
    "sys_oncologie": "p5",
    "sys_dermatologie": "p6",
    "sys_orl_ophtalmo": "p6",
}

PREMISSE_PENTADE_SYS = {
    "sys_cardiovasculaire": {
        "code": "P · P · F · C",
        "titre": "0. Architecture Élémentaire — Système Cardiovasculaire",
        "logique": "Tout le système cardiovasculaire obéit à une loi simple : le débit cardiaque dépend de quatre facteurs (Précharge, Postcharge, Fréquence, Contractilité) et toute insuffisance cardiaque ou tout choc naît de la rupture d'un de ces quatre maillons.",
        "astuce": "Retenez P-P-F-C : Précharge (remplissage veineux), Postcharge (résistance artérielle), Fréquence (nœud sinusal) et Contractilité (myocarde), reliés par PA = DC × RVS.",
        "lois": [
            ("Loi 1 · Pompe et remplissage", "La loi de Frank-Starling augmente le volume d'éjection lorsque le retour veineux étire modérément le ventricule, jusqu'au seuil de congestion pulmonaire."),
            ("Loi 2 · Perfusion diastolique", "Le ventricule gauche reçoit l'essentiel de son sang coronaire durant la diastole, de sorte qu'une tachycardie excessive réduit à la fois le remplissage et l'oxygénation."),
            ("Loi 3 · Réponse neuro-hormonale", "Face à une baisse de débit, l'organisme active le système sympathique et le SRAA, ce qui compense à court terme mais détruit le myocarde à long terme."),
        ],
    },
    "sys_respiratoire": {
        "code": "V · Q · D · H",
        "titre": "0. Architecture Élémentaire — Système Respiratoire",
        "logique": "L'hématose pulmonaire exige quatre conditions : une Ventilation alvéolaire efficace, une Perfusion capillaire adaptée, une Diffusion à travers la membrane et un transport par l'Hémoglobine.",
        "astuce": "Retenez V-Q-D-H pour déduire immédiatement les causes d'hypoxémie : hypoventilation (PaCO2 haute), effet shunt ou espace mort (V/Q), fibrose (Diffusion) et anémie (Hémoglobine).",
        "lois": [
            ("Loi 1 · Ventilation alvéolaire", "La PaCO2 varie de façon inversement proportionnelle à la ventilation alvéolaire et révèle immédiatement tout épuisement ventilatoire."),
            ("Loi 2 · Rapport V/Q", "Un shunt vrai (alvéole perfusée mais non ventilée) répond mal à l'oxygène pur, tandis qu'une embolie crée un espace mort ventilé mais non perfusé."),
            ("Loi 3 · Résistance bronchique", "La résistance des voies aériennes varie inversement à la puissance quatre du rayon, ce qui explique la gravité rapide d'un bronchospasme ou d'un œdème chez l'enfant."),
        ],
    },
    "sys_neurologique": {
        "code": "C · T · P · M",
        "titre": "0. Architecture Élémentaire — Système Neurologique",
        "logique": "L'examen neurologique localise d'abord le niveau anatomique atteint (Cortex, Tronc cérébral, Moelle ou Nerf périphérique) avant de nommer le mécanisme lésionnel (vasculaire brutal vs tumoral progressif).",
        "astuce": "Retenez C-T-P-M : Cortex (aphasie, hémianopsie, crises), Tronc (nerfs crâniens croisés), Moelle (niveau sensitif) et Périphérique (abolition des réflexes et amyotrophie).",
        "lois": [
            ("Loi 1 · Localisation avant étiologie", "Le clinicien déduit d'abord où siège la lésion grâce aux voies longues et aux nerfs crâniens, puis la cinétique temporelle révèle le mécanisme VIT DIT CAFé."),
            ("Loi 2 · Boîte crânienne inextensible", "Selon la loi de Monro-Kellie, toute masse ou hémorragie élève la pression intracrânienne et menace la pression de perfusion cérébrale (PPC = PAM − PIC)."),
            ("Loi 3 · Motoneurone central vs périphérique", "Un syndrome pyramidal associe hyperréflexie, spasticité et signe de Babinski, alors qu'une atteinte périphérique provoque hypotonie, aréflexie et fasciculations."),
        ],
    },
    "sys_renal_uro": {
        "code": "P · I · P · A",
        "titre": "0. Architecture Élémentaire — Système Rénal et Urinaire",
        "logique": "Le rein maintient le volume extracellulaire, le potassium, le pH et l'excrétion des déchets azotés ; toute défaillance s'analyse toujours selon trois compartiments : Prérénal, Intrinsèque et Postrénal.",
        "astuce": "Retenez P-I-P pour classer toute insuffisance rénale et A-E-I-O-U pour les indications de dialyse urgente (Acidose, Électrolytes K+, Intoxication, Oedème pulmonaire, Urémie symptomatique).",
        "lois": [
            ("Loi 1 · Autorégulation glomérulaire", "Les prostaglandines dilatent l'artériole afférente et l'angiotensine II contracte l'efférente ; bloquer les deux (AINS + IEC) effondre brutalement la filtration."),
            ("Loi 2 · Équilibre du potassium", "Le rein assure 90 % de l'élimination du potassium sous l'action de l'aldostérone dans le tubule collecteur."),
            ("Loi 3 · Osmolalité et ADH", "La natrémie reflète d'abord le bilan hydrique régulé par l'hormone antidiurétique plutôt qu'un simple excès ou manque de sel."),
        ],
    },
    "default": {
        "code": "S → F → R → C",
        "titre": "0. Architecture Élémentaire du Système",
        "logique": "Chaque organe repose sur une architecture précise qui rend possible une fonction physiologique mesurable ; la rupture d'une loi normale engendre logiquement les signes cliniques et désigne la cible pharmacologique.",
        "astuce": "Retenez S → F → R → C : Structure anatomique, Fonction normale mesurée en SI, Rupture VIT DIT CAFé, puis Cible thérapeutique qui coupe le mécanisme.",
        "lois": [
            ("Loi 1 · Structure et fonction", "L'organisation macroscopique, vasculaire et cellulaire de l'organe détermine directement sa vulnérabilité ischémique, infectieuse ou dégénérative."),
            ("Loi 2 · Compensation puis défaillance", "L'organisme compense longtemps une atteinte débutante ; les signes cliniques apparaissent lorsque les réserves physiologiques s'épuisent."),
            ("Loi 3 · Logique thérapeutique", "Chaque médicament efficace vise soit à supprimer la cause de la rupture soit à bloquer la boucle de décompensation qui entretient les lésions."),
        ],
    },
}


def norm(txt: str) -> str:
    s = unicodedata.normalize("NFKD", str(txt or "")).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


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
    raw = re.sub(r"\bTu\s+", "Le clinicien ", raw)
    cand = nettoyer(raw)
    if est_valide(cand):
        return cand
    corps = raw.rstrip(".!?:; ")
    corps_plat = re.sub(r"\.\s+", " ; ", corps)
    if len(corps_plat) > 2 and corps_plat[0].isupper() and not corps_plat[:2].isupper():
        corps_plat = corps_plat[0].lower() + corps_plat[1:]
    prefixes = {
        "anat": "Sur le plan anatomique, cette structure présente le repère suivant : ",
        "physio": "Sur le plan physiologique, le fonctionnement normal repose sur ce mécanisme : ",
        "patho": "La rupture lésionnelle déclenche le processus suivant : ",
        "semio": "À l'examen clinique, cette atteinte se manifeste par ce signe : ",
        "cible": "Le traitement cible cette voie thérapeutique : ",
        "lentille": "Sous cette lentille clinique, le médecin surveille particulièrement ce point : ",
        "general": "Le clinicien doit retenir cette donnée fondamentale : ",
    }
    ph = nettoyer(prefixes.get(mode, prefixes["general"]) + corps_plat)
    if est_valide(ph):
        return ph
    corps_sec = re.sub(r"[.!?]+", " ; ", corps).strip(" ;")
    return nettoyer(f"Le médecin doit appliquer cette notion fondamentale : {corps_sec}")


def extraire_texte_volet(volet_list, idx, fallback, mode):
    if isinstance(volet_list, list) and idx < len(volet_list):
        v = volet_list[idx]
        if isinstance(v, dict):
            titre = str(v.get("texte") or "").strip()
            b = v.get("bulle") or {}
            txt = b.get("def") or b.get("retenir") or b.get("repere") or b.get("pourquoi") or ""
            if txt:
                return titre or "Repère clé", verbaliser(txt, mode)
    return "Repère fondamental", verbaliser(fallback, mode)


def main():
    raw = json.loads(SRC.read_text(encoding="utf-8"))
    # ZERO-QCM-PEEK strict : supprimer immediatement la cle pratique
    raw.pop("pratique", None)

    courbes_par_sys = {}
    courbes_out = []
    for c in raw.get("courbes") or []:
        cid = c.get("id")
        if not cid:
            continue
        sys_id = c.get("systeme") or "sys_cardiovasculaire"
        courbes_par_sys.setdefault(sys_id, []).append(cid)
        courbes_out.append({
            "id": cid,
            "titre": c.get("titre") or cid,
            "systeme": sys_id,
            "unites": c.get("unites") or "Unités SI",
            "explication": verbaliser(
                c.get("description") or c.get("legende") or f"Cette courbe physiologique (« {c.get('titre') or cid} ») compare l'état normal et la rupture pathologique en unités {c.get('unites') or 'SI'}."
            ),
        })

    # Normaliser les 12 lentilles cliniques
    lentilles_out = [
        {
            "id": "STD",
            "nom": "Standard",
            "filtre": "Adulte standard",
            "adaptation": "La matrice présente les repères anatomiques, les constantes physiologiques adultes et les cibles thérapeutiques de référence en Suisse.",
        }
    ]
    for l in raw.get("lentilles") or []:
        rev = l.get("revele") or []
        rev_txt = ", ".join(str(x) for x in rev[:3]) if isinstance(rev, list) else str(rev)
        lentilles_out.append({
            "id": l.get("id") or "LEN",
            "nom": l.get("nom") or "Lentille",
            "filtre": str(l.get("filtre") or ""),
            "adaptation": verbaliser(
                f"En {l.get('nom')}, le médecin adapte la lecture selon {l.get('filtre') or 'le terrain'} et recherche : {rev_txt}.",
                "lentille",
            ),
        })

    # Normaliser les ancres 3D (prefixe a_ pour eviter collision cle 'foie'/'rein' dans CLES_PROSE)
    ancres_out = {}
    for ak, av in (raw.get("ancres3d") or {}).items():
        if isinstance(av, dict):
            ancres_out[f"a_{ak}"] = {
                "id": ak,
                "label": av.get("label") or ak,
                "vues": av.get("vues") or [],
                "reperes": [verbaliser(r, "anat") for r in (av.get("reperes") or [])[:5]],
            }

    sons_out = raw.get("sons") or []

    # Transformer les 14 systemes et 124 organes
    systemes_out = []
    total_org = 0
    for sys_obj in raw.get("systemes") or []:
        sid = sys_obj["id"]
        snom = sys_obj.get("nom") or sid
        scoul = sys_obj.get("couleur") or "#5b21b6"
        pharma_sys = sys_obj.get("pharmacologie") or []
        pharma_partie = SYS_TO_PHARMA_PARTIE.get(sid, "p2")

        # Constantes suisses pour ce systeme
        consts_raw = CONSTANTES_PAR_SYSTEME.get(sid, CONSTANTES_PAR_SYSTEME["default"])
        constantes = [{"val": v, "label": l, "explication": verbaliser(e)} for v, l, e in consts_raw]

        org_list = []
        for idx_o, org in enumerate(sys_obj.get("organes") or []):
            total_org += 1
            oid = org["id"]
            onom = org.get("nom") or oid
            onom_long = org.get("nomComplet") or onom
            ob = org.get("bulle") or {}
            esp = org.get("espaces") or {}

            anat_v = esp.get("anatomie") or []
            phys_v = esp.get("physiologie") or []
            patho_v = esp.get("physiopathologie") or []
            semio_v = esp.get("semiologie") or []

            t_a, txt_a = extraire_texte_volet(anat_v, 0, ob.get("def") or f"L'anatomie de {onom} organise sa structure macroscopique et sa vascularisation.", "anat")
            t_ph, txt_ph = extraire_texte_volet(phys_v, 0, f"La physiologie de {onom} assure l'équilibre fonctionnel du système {snom.lower()}.", "physio")
            t_pa, txt_pa = extraire_texte_volet(patho_v, 0, ob.get("pourquoi") or f"Une rupture lésionnelle de {onom} perturbe sa fonction normale et déclenche une cascade compensatrice.", "patho")
            t_se, txt_se = extraire_texte_volet(semio_v, 0, f"L'examen IPPA ciblé sur {onom} révèle les signes cliniques traduisant la défaillance.", "semio")

            ph0 = pharma_sys[0] if pharma_sys else None
            if ph0:
                t_c = str(ph0.get("classe") or "Cibles thérapeutiques")[:30]
                mols_str = ", ".join(ph0.get("molecules") or [])[:70]
                txt_c = verbaliser(
                    f"La classe « {ph0.get('classe')} » agit sur {ph0.get('cible') or 'la cible clé'} ({mols_str}) afin d'interrompre la cascade pathologique.",
                    "cible",
                )
            else:
                t_c = "Cibles pharmacologiques"
                txt_c = verbaliser(f"Les traitements du système {snom.lower()} ciblent directement les récepteurs et médiateurs impliqués dans {onom}.", "cible")

            ruban = [
                {"num": "1 · Anatomie", "titre": t_a[:34], "texte": txt_a, "couleur": "#5b21b6"},
                {"num": "2 · Physiologie", "titre": t_ph[:34], "texte": txt_ph, "couleur": "#1d4ed8"},
                {"num": "3 · Physiopathologie", "titre": t_pa[:34], "texte": txt_pa, "couleur": "#b45309"},
                {"num": "4 · Sémiologie", "titre": t_se[:34], "texte": txt_se, "couleur": "#0f766e"},
                {"num": "5 · Cibles Pharmaco", "titre": t_c[:34], "texte": txt_c, "couleur": "#be123c"},
            ]

            # Construire 3 a 5 lignes causales horizontales (4 colonnes alignees)
            nb_lignes = max(3, min(5, max(len(phys_v), len(patho_v), len(semio_v))))
            lignes = []
            lettres_cycle = ["V", "I", "D", "T", "F"]
            for li in range(nb_lignes):
                chip_n, tx_n = extraire_texte_volet(phys_v if li < len(phys_v) else anat_v, li if li < len(phys_v) else li % max(len(anat_v), 1), f"À l'état normal, {onom} maintient sa structure et sa fonction physiologique.", "physio")
                chip_r, tx_r = extraire_texte_volet(patho_v, li % max(len(patho_v), 1) if patho_v else 0, f"Une agression lésionnelle altère le fonctionnement de {onom} selon les mécanismes VIT DIT CAFé.", "patho")
                chip_s, tx_s = extraire_texte_volet(semio_v, li % max(len(semio_v), 1) if semio_v else 0, f"Le clinicien recherche les signes d'inspection, palpation, percussion et auscultation propres à {onom}.", "semio")

                ph_i = pharma_sys[li % len(pharma_sys)] if pharma_sys else None
                if ph_i:
                    let = str(ph_i.get("vitdit") or lettres_cycle[li % len(lettres_cycle)]).split()[0][:3]
                    chip_c = str(ph_i.get("classe") or "Cible thérapeutique")[:32]
                    tx_c = verbaliser(
                        f"Les molécules ({', '.join((ph_i.get('molecules') or [])[:3])}) agissent sur {ph_i.get('cible') or 'cette voie'} ; {ph_i.get('surveillance') or 'le médecin assure une surveillance clinique régulière'}.",
                        "cible",
                    )
                else:
                    let = lettres_cycle[li % len(lettres_cycle)]
                    chip_c = "Cible thérapeutique"
                    tx_c = verbaliser(f"Le traitement pharmacologique suisse corrige cette rupture lésionnelle dans {onom} tout en protégeant l'organe.", "cible")

                lignes.append({
                    "normal_chip": chip_n[:34],
                    "normal": tx_n,
                    "rupture_chip": f"{let} · {chip_r[:30]}",
                    "rupture": tx_r,
                    "signe_chip": chip_s[:34],
                    "signe": tx_s,
                    "cible_chip": chip_c,
                    "cible": tx_c,
                    "pharmaco_lien": f"../pharmacologie/#partie={pharma_partie}",
                    "logique_causale": verbaliser(
                        f"Lorsque le mécanisme « {chip_r[:30]} » ({let}) rompt la fonction normale « {chip_n[:30]} » de {onom}, cette défaillance produit logiquement le signe clinique « {chip_s[:30]} » que la classe « {chip_c} » corrige en ciblant la cascade responsable."
                    ),
                    "mnemo_ligne": verbaliser(
                        f"Retenez le fil continu sur une ligne : Normal ({chip_n[:24]}) → Rupture ({let}) → Signe ({chip_s[:24]}) → Cible ({chip_c[:24]})."
                    ),
                })

            # Lier les courbes du systeme et les sons si cardiaque
            c_ids = courbes_par_sys.get(sid) or ["wiggers"]
            s_ids = [s["sonId"] for s in sons_out] if sid == "sys_cardiovasculaire" and ("coeur" in norm(onom) or "myocarde" in norm(onom) or "valve" in norm(onom) or idx_o == 0) else []

            org_list.append({
                "id": oid,
                "nom": onom,
                "nom_long": onom_long,
                "resume": verbaliser(
                    ob.get("def") or f"Cette matrice relie sur un seul écran l'anatomie et la physiologie normales de {onom} à leurs ruptures lésionnelles, leurs signes cliniques et leurs cibles médicamenteuses."
                ),
                "ancre3d": org.get("ancre3d") or sys_obj.get("ancre3d") or "coeur",
                "glb": org.get("glb") or "",
                "courbes_ids": c_ids,
                "sons_ids": s_ids,
                "ruban": ruban,
                "lignes": lignes,
                "constantes": constantes,
            })

        # Mettre le coeur / myocarde en tete du systeme cardiovasculaire s'il existe
        if sid == "sys_cardiovasculaire":
            org_list.sort(key=lambda o: (0 if "coeur" in norm(o["nom"]) or "myocarde" in norm(o["nom"]) else 1, o["nom"]))

        pr_raw = PREMISSE_PENTADE_SYS.get(sid, PREMISSE_PENTADE_SYS["default"])
        premisse_sys = {
            "code": pr_raw["code"],
            "titre": pr_raw["titre"] if sid in PREMISSE_PENTADE_SYS else f"0. Architecture Élémentaire — Système {snom}",
            "logique": verbaliser(pr_raw["logique"]),
            "astuce": verbaliser(pr_raw["astuce"]),
            "lois": [{"titre": lt, "texte": verbaliser(lx)} for lt, lx in pr_raw["lois"]],
        }

        systemes_out.append({
            "id": sid,
            "nom": snom,
            "couleur": scoul,
            "ancre3d": sys_obj.get("ancre3d") or "coeur",
            "premisse_systeme": premisse_sys,
            "organes": org_list,
        })

    out_obj = {
        "meta": {
            "total_systemes": len(systemes_out),
            "total_organes": total_org,
            "total_courbes": len(courbes_out),
            "total_lentilles": len(lentilles_out),
        },
        "lentilles": lentilles_out,
        "courbes": {c["id"]: c for c in courbes_out},
        "ancres3d": ancres_out,
        "sons": {s["sonId"]: s for s in sons_out if "sonId" in s},
        "systemes": systemes_out,
    }
    OUT.write_text(json.dumps(out_obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("[DONE] Pentade V2 generee :", out_obj["meta"])


if __name__ == "__main__":
    main()
