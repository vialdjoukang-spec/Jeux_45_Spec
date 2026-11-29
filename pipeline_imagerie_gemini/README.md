# Pipeline Imagerie Gemini

But : trouver les clichés libres qui manquent à l'onglet Imagerie de Paraclinique (≈ 769 pathologies sans cliché, ≈ 162 sans cliché normal), sans rien publier dans le jeu avant l'audit de Claude.

## Chaîne
1. `outils/lister_cliches.py` (0 token) écrit `FILE_CLICHES.json` depuis la sortie du constructeur.
2. `outils/proposer_gemini.py` envoie un lot à Gemini 4 Neon (recherche Google obligatoire, `PROMPT_CLICHES.md`).
3. `outils/verifier_commons.py` (0 token) confirme chaque titre sur l'API Wikimedia Commons (existence, licence en liste blanche, auteur), fait une recherche de repli si besoin, et télécharge la vignette 1024 px dans `candidats/`.
4. Le résultat va dans `propositions/<lot>.json`, le coût dans `couts.jsonl`, le journal dans `derniere_passe.log`, tout sur la branche `pipeline/imagerie-gemini`.
5. **Audit de Claude** : il ouvre chaque image, vérifie modalité, plan, lésion visible, appariement du normal, absence d'identifiant et d'organe génital externe ; il note `validé` ou `rejeté` (avec raison et titres rejetés) dans `AUDIT_CLAUDE.json`. Un rejet repart automatiquement à la passe suivante, avec les titres exclus.
6. Seuls les clichés validés entrent dans l'atlas (`conception/donnees/paraclinique/atlas/manifest/IMG-xxx.json`, images, `atlas_liens/`) sur `main`, selon `atlas/HARNESS.md`.

## Lancer une passe
GitHub → Actions → « Pipeline Imagerie Gemini (clichés libres) » → Run workflow, branche `main`.
Première passe conseillée : 20 pathologies, lots de 10, plafond 3 $.
