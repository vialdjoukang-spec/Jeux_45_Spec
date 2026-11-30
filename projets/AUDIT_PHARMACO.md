# Audit mécanique de la pharmacologie (30.11.2026, 0 token)

Passe Gemini complète : 116/116 organes, 631 pathologies, 2 368 classes, 2 982 molécules (branche pipeline/pharmaco-gemini).

| Contrôle | Résultat |
|---|---|
| Champs obligatoires vides | 0 |
| Molécules signalées non commercialisées en Suisse | 97 |
| Molécules portant « à vérifier » | 406 (14 %) |
| Molécules dont la source est une page générique | 763 (26 %) |
| Pathologies avec alerte de Gemini | 117 (19 %) |
| Recherches web faites par Gemini | 0 : les sources viennent de sa mémoire |

Sources citées au niveau des pathologies : compendium.ch (420), swissmedicinfo.ch (251), doi.org (136), revmed.ch (47), PubMed (39), ESMO (36), SSI guidelines (34).

Verdict : rien n'entre dans la Pentade avant la vérification des posologies contre l'AIPS (sondage par système, puis les 406 « à vérifier » et les 117 alertes en priorité). Les 2 982 posologies ne peuvent pas toutes être relues à la main ; la règle retenue est : sondage de 10 % par système, et tout système dont le sondage révèle une erreur de dose est relu en entier.

## Confrontation à l'AIPS (30.11.2026, 0 token)

Index : export officiel Refdata du 08.10.2026 (dépôt organigramme-examen-federal), 4 646 informations professionnelles FR, 4 372 avec posologie ; outil `pipeline_pharmaco_gemini/aips/confronter_aips.py`, résultat `projets/AUDIT_AIPS.json`.

| Verdict mécanique (2 982 molécules) | Nombre |
|---|---|
| Doses retrouvées dans l'AIPS | 1 981 |
| Doses à relire (au moins une valeur absente de l'AIPS) | 675 |
| Sans dose chiffrée | 262 |
| Introuvable dans l'index (à confirmer : forme latine, fiche FR manquante, retrait) | 64 (52 DCI) |

Prioritaires (« à vérifier » ou pathologie avec alerte) : 932, dont 221 « doses à relire » et 33 introuvables.
Limite : une dose « retrouvée » n'est qu'un indice (même nombre présent dans la fiche) ; une dose « à relire » peut venir d'une autre indication ou d'une autre unité. Relecture médicale à faire en commençant par les 221 prioritaires.


Mise à jour du 30.11.2026 (11:30) : index réaligné sur l'export Refdata du jour (téléchargé par Claude avec l'accord de Vial) : 50 fiches retirées, 57 nouvelles, 4 653 fiches au total. Résultats ci-dessous recalculés dans projets/AUDIT_AIPS.json.
