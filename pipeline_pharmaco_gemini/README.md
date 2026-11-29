# Pipeline Pharmacologie Gemini — 5e espace de la Pentade

Progression : région → structure topographique → système → organe → VIT DIT CAFé → pathologie → classes (bascule fonctionnelle / biochimique) → molécules suisses.

1. `conception/outils/pharmaco/squelette.py` (0 token) tire des 631 pathologies de la Tétrade le squelette et `FILE.json` (116 organes, 14 systèmes).
2. Le workflow « Pipeline Pharmacologie Gemini » lance **14 ouvriers en parallèle** (7 à la fois), un par système ; chacun écrit `sorties/<système>/<organe>.json` sur la branche `pipeline/pharmaco-gemini`.
3. Claude audite chaque organe (posologies AIPS, disponibilité suisse, classes, pièges) avant toute entrée dans le jeu.
4. L'espace Pharmacologie de la Pentade se construit ensuite à partir des seules sorties auditées.
