# Contrat de la Pharmacologie refondue (toute modification passe par le coordinateur)

## Modèle de navigation (demande de Vial)
Région → systèmes qui traversent la région → organes du système → page organe (10 cases VIT DIT CAFé) → page lettre (pathologies) → fenêtre moyenne à 7 onglets (prise en charge pharmacologique).
Chaque niveau s'ouvre sur une nouvelle page pour que l'arbre ne explose jamais. Aucune infobulle au survol : un clic affiche une bande d'explication sous l'en-tête, qui ne recouvre jamais les cases.
Les 10 lettres : V Vasculaire, I Infectieux, T Traumatique, D Dégénératif, I Inflammatoire, T Tumoral, C Congénital, A Auto-immun, F Fonctionnel, É Endocrinien et métabolique.
Le Psychisme garde les chapitres CIM-10 F0 à F9 à la place des 10 lettres, avec la même mécanique de pages.

## Fichiers (dossier `donnees/`)
- `carte.json` : `{"lettres":[{"code","nom","couleur"}x10], "regions":[{"id","nom","couleur","phrase","systemes":[{"systeme":"<id>","organes":["<organe_id>"]}]}], "systemes":{"<id>":{"nom","couleur"}}, "organes":{"<organe_id>":{"nom","systeme","phrase"}}}`
  9 régions : Tête et cou ; Rachis, moelle et racines ; Thorax ; Abdomen ; Pelvis ; Membres et appareil locomoteur ; Peau et phanères ; Sang, immunité et atteintes systémiques ; Psychisme.
  14 systèmes : ceux de `SYSTEMES_14` dans `conception/outils/pharmaco/reseau_squelette.py` (lignes 68 à 83). Un organe appartient à un seul système et peut apparaître dans plusieurs régions.
- `organes/<organe_id>.json` : `{"organe","systeme","groupes":[{"code":"V","pathologies":[{"id","nom","cim","ssp":[{"code":"S2.5","fiche":"DX.3"}],"statut":"squelette"}],"aucune":false,"raison":""}]}`
  10 groupes par organe somatique (F0 à F9 pour le Psychisme). Quand un mécanisme ne produit aucune pathologie à traiter par médicament, `aucune` vaut `true` et `raison` contient une phrase verbale.
- `pathologies/<pathologie_id>.json` : `{"id","nom","organe","code","statut","onglets":{"strategie":[],"medicaments":[{"dci","ligne","indication_posologie","role"}],"a_savoir":[],"a_eviter":[{"avec","pourquoi","consequence"}],"associations_utiles":[{"avec","quand","contexte","pourquoi"}],"terrains":{"grossesse","allaitement","rein","foie","age"},"sources":[{"type":"ssp|aips","ref","url"}]}}`
- `medicaments/<dci>.json` : `{"dci","marque_ch","classe","mecanisme","a_savoir":[],"a_eviter":[{"avec","pourquoi","consequence"}],"associations_utiles":[{"avec","quand","contexte","pourquoi"}],"terrains":{},"posologies":[{"situation","dose","preuveAIPS"}],"sources":[],"statut"}`
  Amorce : `conception/prototypes/pharmaco-reseau/molecules.json` (311 DCI, posologies avec `preuveAIPS`) et `data/references/aips_corpus_index.json`.
- `attribution.json` : `{"<dci>":"<auteur>"}` pour la Phase 2.
- Statuts : `squelette` puis `redige` puis `audite_medical` puis `valide`.

## Fenêtre de pathologie
`<dialog>` large de `min(760px,94vw)`, haute de 72vh au plus. 7 onglets distincts, dans cet ordre : 1 Stratégie, 2 Médicaments, 3 À savoir, 4 À éviter, 5 Associations utiles, 6 Terrains, 7 Sources.
Les onglets 3, 4 et 5 portent un accent rouge ou ambre. Ils fusionnent le contenu de la pathologie et celui de chaque fiche médicament listée, un bloc par DCI.
Onglet vide : « Cet onglet recevra un contenu rédigé puis audité à l'étape 2. »

## Routes (hash)
`#` accueil ; `#region=<id>` ; `#region=<id>&systeme=<id>` ; `#organe=<id>` ; `#organe=<id>&lettre=<code>` ; `#organe=<id>&lettre=<code>&patho=<id>&onglet=<1-7>`.
Chaque page a un fil d'Ariane cliquable et un bouton Retour. Les cases d'une colonne ont toutes la même taille. La colonne principale se place à gauche.

## Interdits communs
- ZERO-QCM-PEEK : ne jamais ouvrir de fichier dont le chemin contient `qcm` ou `pratique`. Supprimer `qcm`, `vignettes_qcm`, `items` de tout JSON du Master chargé.
- Master `C:\Users\viald\OneDrive\Documents\1_Master_EFMH_Situations_Starting_Point` : lecture seule.
- Ne jamais toucher `C:\Users\viald\OneDrive\Documents\02_Projets_IA_et_Code\Jeux_45_Spec`.
- Ne jamais faire `git reset`, `checkout` ni `pull` dans `_worktree_frontend_optimo`. Ne jamais toucher `07_Espace_QCMs/` ni `reseau/qcm/`.
- Aucun `git commit` ni `git push` : seul le coordinateur les fait.
- PowerShell 5.1 : pas de `&&`, utiliser `@' ... '@ | python -`.
- Toute prose est en français, en phrases verbales (vérificateur : `conception/outils/pharmacologie/verifier_phrases.py <dossier>`, code de sortie 0 exigé).
- Police Atkinson Hyperlegible Next, palette de l'ancien `pharmaco-reseau/index.html`.
- Captures : Chrome headless `C:\Program Files\Google\Chrome\Application\chrome.exe --headless=new --window-size=1440,900 --virtual-time-budget=10000 --screenshot=<chemin.png> <url>`, enregistrées dans `C:\Users\viald\.gemini\antigravity\brain\bcfcc023-238e-43dd-b581-8e97691bf85c\`, puis regardées avec read_file. Signaler chaque capture sur sa propre ligne : `Screenshot: <chemin absolu> | <10 mots au plus>`.
