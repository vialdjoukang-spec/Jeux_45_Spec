# Clichés manquants — Imagerie (Paraclinique)

Liste produite le 29.11.2026 par `pipeline_imagerie_gemini/outils/lister_cliches.py` (0 token). Elle compte **931** clichés à trouver : **769** pathologies n'ont aucun cliché (pathologique et normal), et **162** pathologies ont leur cliché pathologique mais pas de cliché normal apparié.

Légende : 🟥 il manque le cliché pathologique et le normal · 🟧 il manque seulement le normal apparié (le dossier d'atlas est indiqué).

## Sommaire

| # | Région | 🟥 | 🟧 | Total |
|---|---|---|---|---|
| 1 | [Abdomen](#1) | 136 | 20 | 156 |
| 2 | [Cou](#2) | 54 | 13 | 67 |
| 3 | [Membres et appareil locomoteur](#3) | 101 | 39 | 140 |
| 4 | [Peau et phanères](#4) | 8 | 1 | 9 |
| 5 | [Pelvis](#5) | 65 | 7 | 72 |
| 6 | [Rachis, moelle et racines](#6) | 45 | 24 | 69 |
| 7 | [Systèmes transversaux](#7) | 68 | 4 | 72 |
| 8 | [Thorax](#8) | 137 | 22 | 159 |
| 9 | [Tête et encéphale](#9) | 155 | 32 | 187 |

<a id="1"></a>
## 1. Abdomen

### 1.1 Aorte abdominale et vaisseaux digestifs (19)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Artériographie | Embolie mésentérique | Arrêt cupuliforme |  | `e58c598959` |
| 🟥 | Angiographie | Artériographie | Hémorragie digestive artérielle | Extravasation de contraste |  | `19073807a7` |
| 🟥 | Angiographie | Artériographie | Ischémie mésentérique aiguë occlusive | Occlusion de l'artère mésentérique |  | `51969dbd7a` |
| 🟥 | Angiographie | Artériographie | Ischémie mésentérique non occlusive | Ischémie mésentérique non occlusive |  | `a37ece9c18` |
| 🟥 | Angiographie | Artériographie | Ischémie non occlusive | Spasme diffus des branches |  | `a9aa58567a` |
| 🟥 | IRM | Angio-IRM | Dysplasie fibromusculaire | Aspect en collier de perles |  | `53982cc9a4` |
| 🟥 | IRM | Angio-IRM | Ischémie mésentérique chronique | Sténoses de deux artères digestives |  | `d67b5f073b` |
| 🟥 | IRM | Angio-IRM | Sténose athéromateuse rénale | Sténose ostiale |  | `3ce77cd991` |
| 🟥 | IRM | Angio-IRM | Sténose de l'artère rénale | Sténose d'une artère rénale |  | `5715a6141a` |
| 🟥 | Scanner | Angio-CT abdominal | Dissection aortique | Voile intimal |  | `0906e1c04f` |
| 🟥 | Scanner | Angio-CT abdominal | Embolie mésentérique | Défect de l'artère mésentérique supérieure |  | `d83d69db6a` |
| 🟧 | Scanner | Angio-CT abdominal | Ischémie mésentérique aiguë | Défect de l'artère mésentérique | IMG-193 | `ca390fb8f9` |
| 🟥 | Scanner | Angio-CT abdominal | Rupture d'anévrisme aortique | Hématome rétropéritonéal |  | `abdbafcf36` |
| 🟥 | Échographie et Doppler | Échodoppler des artères digestives et rénales | Ischémie mésentérique chronique | Sténose de l'artère mésentérique supérieure |  | `849f5d5cae` |
| 🟥 | Échographie et Doppler | Échodoppler des artères digestives et rénales | Sténose de l'artère rénale | Rapport rénal/aortique augmenté |  | `6b6b828711` |
| 🟥 | Échographie et Doppler | Échodoppler des artères digestives et rénales | Syndrome du ligament arqué médian | Compression cœliaque expiratoire |  | `4c0d391cc7` |
| 🟥 | Échographie et Doppler | Échographie de l'aorte abdominale | Aorte sous-anévrismale | Diamètre de 25 à 29 mm |  | `9d851851a6` |
| 🟥 | Échographie et Doppler | Échographie de l'aorte abdominale | Ectasie aortique | Diamètre de 25 à 29 mm |  | `9665b35bed` |
| 🟥 | Échographie et Doppler | Échographie de l'aorte abdominale | Rupture d'anévrisme | Hématome rétropéritonéal |  | `6c20b81de3` |

### 1.2 Appendice (8)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM sans injection | Appendicite de l'enfant | Œdème péri-appendiculaire |  | `20c13f392e` |
| 🟥 | IRM | IRM sans injection | Appendicite de la femme enceinte | Appendice épaissi en hypersignal T2 |  | `ed704036f2` |
| 🟥 | Scanner | CT abdominal injecté | Abcès appendiculaire | Collection rehaussée |  | `7dd82046f1` |
| 🟥 | Scanner | CT abdominal injecté | Appendicite aiguë | Appendice épaissi |  | `10ef17a02e` |
| 🟥 | Scanner | CT abdominal injecté | Appendicite perforée | Air extradigestif |  | `744292fd61` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Abcès appendiculaire | Collection en fosse iliaque droite |  | `d58315eecd` |
| 🟧 | Échographie et Doppler | Échographie abdominale | Appendicite aiguë simple | Appendice épaissi incompressible | IMG-194 | `2cc6833ecb` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Appendicite gangréneuse | Perte de stratification |  | `4b3d35cd69` |

### 1.3 Côlon, rectum et anus (15)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM pelvienne | Cancer du rectum | Tumeur de la paroi rectale |  | `efc47d1aa3` |
| 🟥 | IRM | IRM pelvienne | Fistule périanale de Crohn | Trajet fistuleux |  | `79cf5ede29` |
| 🟥 | Radiographie | Défécographie | Intussusception rectale | Invagination de la paroi rectale |  | `345b863e36` |
| 🟥 | Radiographie | Défécographie | Rectocèle | Hernie rectale antérieure |  | `6f1a8c39a8` |
| 🟥 | Radiographie | Radiographie de l'abdomen sans préparation | Ischémie colique avancée | Pneumatose pariétale |  | `4f5bdaae98` |
| 🟧 | Radiographie | Radiographie de l'abdomen sans préparation | Mégacôlon toxique | Dilatation colique ≥ 5,5 cm | IMG-203 | `f7cb7803c1` |
| 🟥 | Radiographie | Radiographie de l'abdomen sans préparation | Occlusion colique | Distension colique |  | `4258cc5325` |
| 🟥 | Scanner | CT abdominal | Occlusion colique tumorale | Masse sténosante |  | `65bdaf1eb7` |
| 🟧 | Scanner | CT abdominal | Occlusion du grêle sur brides | Zone de transition | IMG-200 | `a761f9230e` |
| 🟥 | Scanner | CT abdominal | Strangulation | Anse fermée |  | `3bdf018293` |
| 🟧 | Scanner | CT abdominal injecté | Diverticulite abcédée | Abcès péricolique | IMG-195 | `b63d8ea936` |
| 🟥 | Scanner | CT abdominal injecté | Diverticulite aiguë simple | Épaississement et infiltration |  | `e236dcd669` |
| 🟥 | Scanner | CT abdominal injecté | Diverticulite perforée | Air extradigestif |  | `da3b13daa6` |
| 🟥 | Scanner | Colo-CT | Adénome colorectal | Polype ≥ 6 mm |  | `3ae3e91cd4` |
| 🟥 | Scanner | Colo-CT | Cancer colorectal | Masse sténosante |  | `a0b7604ba3` |

### 1.4 Estomac et duodénum (13)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Transit œsogastroduodénal | Fuite après chirurgie gastrique | Contraste hors du tube digestif |  | `06a98de060` |
| 🟥 | Radiographie | Transit œsogastroduodénal | Sténose ulcéreuse du pylore | Pylore rétréci |  | `e3d81a12cc` |
| 🟥 | Radiographie | Transit œsogastroduodénal | Volvulus gastrique | Estomac retourné |  | `7e58ff31f1` |
| 🟥 | Scanner | CT abdominal | Cancer gastrique | Épaississement pariétal |  | `0c9a2d632f` |
| 🟧 | Scanner | CT abdominal | Carcinose péritonéale | Nodules péritonéaux | IMG-212 | `9798b68d0d` |
| 🟥 | Scanner | CT abdominal | Perforation gastroduodénale | Pneumopéritoine |  | `054dd844a2` |
| 🟥 | Scanner | CT abdominal injecté | Cancer gastrique perforé | Masse pariétale et air libre |  | `b0f9ae475a` |
| 🟥 | Scanner | CT abdominal injecté | Ulcère duodénal perforé | Air libre et infiltration péri-duodénale |  | `a40728bdb3` |
| 🟥 | Scanner | CT abdominal injecté | Ulcère gastrique perforé | Air libre et épaississement pariétal |  | `7cc7579aee` |
| 🟥 | Scanner | Radiographie de l'abdomen debout | Perforation colique | Air libre abondant |  | `dac0fc636f` |
| 🟥 | Scanner | Radiographie de l'abdomen debout | Ulcère gastroduodénal perforé | Croissant d'air sous les coupoles |  | `dcce0cccd2` |
| 🟥 | Scintigraphie | Scintigraphie de vidange gastrique | Gastroparésie diabétique | Rétention prolongée à 4 h |  | `83efb082c9` |
| 🟥 | Scintigraphie | Scintigraphie de vidange gastrique | Syndrome de dumping | Vidange trop rapide |  | `ed9bf80bf9` |

### 1.5 Foie (11)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM hépatique | Adénome hépatocellulaire | Hyposignal hépatobiliaire fréquent |  | `2eac997f52` |
| 🟥 | IRM | IRM hépatique | Hyperplasie nodulaire focale | Iso- ou hypersignal hépatobiliaire |  | `a8624d4bda` |
| 🟥 | IRM | IRM hépatique | Petit carcinome hépatocellulaire | Hyposignal hépatobiliaire et lavage |  | `9d9be7509d` |
| 🟥 | Scanner | CT abdominal triphasique | Thrombose porte tumorale | Thrombus qui se rehausse |  | `b74f29dbde` |
| 🟥 | Échographie et Doppler | Échodoppler portal | Syndrome de Budd-Chiari | Veines sus-hépatiques sans flux |  | `f0fdb0d2c7` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Carcinome hépatocellulaire | Nodule sur foie de cirrhose |  | `c01610370e` |
| 🟥 | Échographie et Doppler | Échographie de contraste | Carcinome hépatocellulaire | Rehaussement artériel, lavage tardif |  | `a2dd5ed9cd` |
| 🟥 | Échographie et Doppler | Échographie de contraste | Métastase hépatique | Lavage précoce et marqué |  | `8f90bd6f9e` |
| 🟥 | Échographie et Doppler | Élastographie | Cirrhose compensée | Rigidité hépatique élevée |  | `9223932461` |
| 🟥 | Échographie et Doppler | Élastographie | Hépatite virale chronique | Rigidité selon le stade de fibrose |  | `2fa071bc40` |
| 🟥 | Échographie et Doppler | Élastographie | MASLD avec fibrose | Rigidité élevée et CAP élevé |  | `ad4ec7a872` |

### 1.6 Intestin grêle (9)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | Entéro-IRM | Abcès de Crohn | Collection rehaussée |  | `549b9efef5` |
| 🟧 | IRM | Entéro-IRM | Maladie de Crohn iléale | Épaississement pariétal rehaussé | IMG-202 | `d83ad3ac48` |
| 🟥 | IRM | Entéro-IRM | Sténose de Crohn | Distension en amont |  | `96123e14fa` |
| 🟥 | Scanner | Entéro-CT | Abcès de Crohn | Collection mésentérique |  | `315019dcd9` |
| 🟥 | Scanner | Entéro-CT | Maladie de Crohn du grêle | Épaississement pariétal |  | `2d8448972b` |
| 🟥 | Scanner | Entéro-CT | Tumeur du grêle | Masse pariétale |  | `22f157a324` |
| 🟥 | Échographie et Doppler | Échographie des anses | Abcès de Crohn | Collection hypoéchogène |  | `7546fb51e4` |
| 🟥 | Échographie et Doppler | Échographie des anses | Maladie de Crohn iléale | Paroi épaissie > 3 mm |  | `397545886e` |
| 🟥 | Échographie et Doppler | Échographie des anses | Sténose de Crohn | Anse dilatée en amont |  | `0ba50f5d67` |

### 1.7 Pancréas (15)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM pancréatique et cholangio-IRM | Adénocarcinome isodense au CT | Lésion en hyposignal T1 |  | `f2a34d25ad` |
| 🟥 | IRM | IRM pancréatique et cholangio-IRM | Cystadénome séreux | Kyste microkystique en nid d'abeille |  | `65eb6fbdd9` |
| 🟧 | IRM | IRM pancréatique et cholangio-IRM | TIPMP des canaux secondaires | Kystes communiquant avec le canal | IMG-187 | `d731c18615` |
| 🟧 | Scanner | CT abdominal injecté | Adénocarcinome du pancréas | Masse hypodense infiltrante | IMG-186 | `35262bb378` |
| 🟧 | Scanner | CT abdominal injecté | Pancréatite aiguë œdémateuse | Pancréas augmenté, rehaussement homogène | IMG-184 | `38a7260514` |
| 🟥 | Scanner | CT abdominal injecté | Pancréatite nécrosante | Parenchyme non rehaussé |  | `44c4ca6ab1` |
| 🟥 | TEP-CT | PET au Ga-68-DOTATATE | Gastrinome | Foyer duodéno-pancréatique fixant |  | `4a73bf2f65` |
| 🟥 | TEP-CT | PET au Ga-68-DOTATATE | Insulinome | Fixation souvent faible ou absente |  | `2f2e722f3d` |
| 🟥 | TEP-CT | PET au Ga-68-DOTATATE | Tumeur neuroendocrine pancréatique | Fixation focale intense |  | `e3ecb3e13a` |
| 🟥 | TEP-CT | PET-CT | Adénocarcinome du pancréas métastatique | Foyers à distance hypermétaboliques |  | `14f88bbd5c` |
| 🟥 | TEP-CT | PET-CT | Pancréatite auto-immune | Fixation pancréatique diffuse |  | `8cb25cb4d6` |
| 🟥 | TEP-CT | PET-CT | Pancréatite chronique | Fixation focale trompeuse |  | `33d333942d` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Lithiase de la voie biliaire principale | Cholédoque dilaté |  | `545de199d1` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Pancréatite aiguë biliaire | Calculs vésiculaires |  | `5f192f0223` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Pseudokyste pancréatique | Collection anéchogène |  | `c9c30d1ae0` |

### 1.8 Paroi abdominale et hernies (4)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Scanner | CT abdominal | Hernie inguinale occulte | Sac inguinal non palpable |  | `82b20dbdc4` |
| 🟥 | Scanner | CT abdominal | Hernie étranglée | Anse non rehaussée dans le sac |  | `5efd6ba828` |
| 🟥 | Scanner | CT abdominal | Éventration complexe | Large défaut de la paroi ventrale |  | `57ced31395` |
| 🟧 | Échographie et Doppler | Échographie dynamique de la paroi | Hernie inguinale | Sac qui protrude au Valsalva | IMG-213 | `a69c4033bb` |

### 1.9 Péritoine et ascite (8)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Scanner | CT abdominopelvien | Abcès intra-abdominal | Collection à paroi rehaussée |  | `7a01c672ec` |
| 🟧 | Scanner | CT abdominopelvien | Carcinose péritonéale | Gâteau épiploïque | IMG-212 | `b50fa7792b` |
| 🟥 | Scanner | CT abdominopelvien | Perforation d'ulcère ou de côlon | Pneumopéritoine |  | `f078bc7282` |
| 🟥 | Scanner | CT abdominopelvien | Péritonite bactérienne secondaire | Suspicion de péritonite secondaire |  | `987782f9c7` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Ascite minime | Ascite de grade 1 |  | `9ddfbb53b8` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Carcinose péritonéale | Ascite cloisonnée et nodules |  | `8b2453e7ae` |
| 🟧 | Échographie et Doppler | Échographie abdominale | Cirrhose décompensée | Ascite anéchogène et foie dysmorphique | IMG-211 | `51deaeb450` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Hémopéritoine traumatique | Liquide libre échogène à l'E-FAST |  | `91713499a9` |

### 1.10 Rate (15)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM abdominale | Hémangiome splénique | Remplissage centripète |  | `f22e6e9308` |
| 🟥 | IRM | IRM abdominale | Kyste splénique | Hypersignal T2 homogène |  | `dfe94e417f` |
| 🟥 | IRM | IRM abdominale | Lymphome splénique | Nodules à diffusion restreinte |  | `08933cb914` |
| 🟥 | Scanner | CT abdominal | Abcès splénique | Collection à paroi rehaussée |  | `b25062a52d` |
| 🟧 | Scanner | CT abdominal | Infarctus splénique | Zone en coin non rehaussée | IMG-191 | `761970b4b8` |
| 🟧 | Scanner | CT abdominal | Traumatisme de la rate | Lacération avec hémopéritoine | IMG-190 | `19ab97229d` |
| 🟥 | Scintigraphie | Scintigraphie aux globules rouges dénaturés | Rate accessoire | Foyer fixant près du hile |  | `1dec60ca6b` |
| 🟥 | Scintigraphie | Scintigraphie aux globules rouges dénaturés | Récidive d'une thrombopénie immune | Rate accessoire fixante |  | `2037eb0bda` |
| 🟥 | Scintigraphie | Scintigraphie aux globules rouges dénaturés | Splénose post-traumatique | Foyers péritonéaux multiples |  | `56fac4acd2` |
| 🟥 | TEP-CT | PET-CT | Activation médullaire et splénique | Fixation diffuse après facteurs de croissance |  | `265217465d` |
| 🟥 | TEP-CT | PET-CT | Lymphome B diffus à grandes cellules | Masse splénique fixante |  | `be1b86bbc0` |
| 🟥 | TEP-CT | PET-CT | Lymphome de Hodgkin | Nodules spléniques fixants |  | `805d560873` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Cirrhose avec hypertension portale | Splénomégalie homogène |  | `2958c75a3b` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Lymphome | Splénomégalie ou nodules hypoéchogènes |  | `829eb65e3c` |
| 🟥 | Échographie et Doppler | Échographie abdominale | Rupture traumatique de la rate | Liquide libre périsplénique |  | `a1f5f3508e` |

### 1.11 Reins (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM rénale | Colique néphrétique de grossesse | Calcul suspecté pendant la grossesse |  | `bbef12541a` |
| 🟥 | Scanner | CT abdominal natif | Calcul d'acide urique | Calcul invisible à la radiographie |  | `f759021041` |
| 🟧 | Scanner | CT abdominal natif | Colique néphrétique | Calcul urinaire | IMG-217 | `bb9264fd29` |
| 🟥 | Scanner | Uro-CT | Lithiase urinaire | Calcul confirmé au CT natif |  | `e8c0fc2ca9` |
| 🟥 | Scintigraphie | Scintigraphie DMSA | Atrophie rénale | Fonction différentielle hors 45-55 % |  | `9280460b67` |
| 🟥 | Scintigraphie | Scintigraphie DMSA | Cicatrice de pyélonéphrite | Défaut cortical à bords nets, rétracté |  | `1a942a2766` |
| 🟥 | Scintigraphie | Scintigraphie DMSA | Pyélonéphrite aiguë | Défaut cortical flou, sans rétraction |  | `50a282add2` |
| 🟥 | Scintigraphie | Scintigraphie MAG3 | Dilatation sans obstruction | Demi-vidange < 10 min |  | `e53d21645b` |
| 🟥 | Scintigraphie | Scintigraphie MAG3 | Syndrome de la jonction pyélo-urétérale | Demi-vidange prolongée |  | `8eb4d1bc12` |
| 🟥 | Échographie et Doppler | Échodoppler des artères rénales | Sténose de l'artère rénale | Sténose de l'artère rénale |  | `9f4fe0e7e8` |

### 1.12 Rétropéritoine (7)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM rétropéritonéale | Fibrose rétropéritonéale active | Hypersignal T2 de la plaque |  | `bfb0279c9d` |
| 🟥 | IRM | IRM rétropéritonéale | Fibrose rétropéritonéale maligne | Masse hétérogène volumineuse |  | `7058cb23ff` |
| 🟥 | IRM | IRM rétropéritonéale | Sarcome rétropéritonéal pelvien | Masse et extension locale |  | `0a1f98f01f` |
| 🟥 | Scanner | CT abdominopelvien injecté | Fibrose rétropéritonéale idiopathique | Plaque périaortique homogène |  | `cd6a0663a0` |
| 🟥 | Scanner | CT abdominopelvien injecté | Hématome rétropéritonéal | Collection hyperdense spontanée |  | `a8f2a42933` |
| 🟥 | Scanner | CT abdominopelvien injecté | Liposarcome rétropéritonéal | Masse graisseuse hétérogène |  | `226b300a9d` |
| 🟥 | Scanner | CT abdominopelvien injecté | Lymphome rétropéritonéal | Masse qui soulève l'aorte |  | `9e5eaae4ec` |

### 1.13 Surrénales (5)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM surrénalienne | Adénome surrénalien | Perte de signal en déphasage |  | `98e72c224e` |
| 🟧 | Scanner | CT surrénalien | Adénome surrénalien | Masse homogène de densité ≤ 10 | IMG-224 | `3adfd55805` |
| 🟥 | Scanner | CT surrénalien | Corticosurrénalome possible | Masse ≥ 4 cm, hétérogène ou > 20 |  | `0f254be458` |
| 🟥 | Scintigraphie | Scintigraphie MIBG | Phéochromocytome | Fixation d'un phéochromocytome |  | `d1927225d8` |
| 🟥 | TEP-CT | PET au Ga-68-DOTATATE | Paragangliome | Fixation d'un paragangliome |  | `7901299273` |

### 1.14 Uretères (3)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Urétéropyélographie rétrograde | Calcul urétéral | Calcul déjà confirmé |  | `21be330ade` |
| 🟧 | Scanner | Uro-CT | Colique néphrétique | Calcul urétéral | IMG-217 | `25048895d6` |
| 🟥 | Échographie et Doppler | Échographie | Colique néphrétique | Calcul ou dilatation pyélocalicielle |  | `aeebe1ca7d` |

### 1.15 Veines caves et système porte (4)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Cavographie | Cirrhose avec hypertension portale | Gradient ≥ 10 mmHg |  | `c60c337345` |
| 🟥 | IRM | Angio-IRM | Syndrome de Budd-Chiari possible | Obstruction veineuse |  | `8888e3b99b` |
| 🟥 | Scanner | Angio-CT veineux abdominal | Thrombose splanchnique | Thrombose veineuse splanchnique |  | `043c5055d5` |
| 🟥 | Échographie et Doppler | Échodoppler portal et sus-hépatique | Cirrhose décompensée | Ascite |  | `9d8de0391e` |

### 1.16 Vésicule et voies biliaires (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | Cholangio-IRM | Cholangiocarcinome | Sténose unique irrégulière |  | `7501bb770f` |
| 🟥 | IRM | Cholangio-IRM | Cholangite sclérosante primitive | Aspect en chapelet |  | `7f45662f76` |
| 🟥 | IRM | Cholangio-IRM | Lithiase de la voie biliaire principale | Lacune en hyposignal |  | `b3f360c5ed` |
| 🟥 | Scanner | CT abdominal | Cancer de la vésicule biliaire | Masse pariétale infiltrante |  | `f347bd9f91` |
| 🟧 | Scanner | CT abdominal | Cholangiocarcinome | Masse hilaire et dilatation | IMG-179 | `4bcd30f2b3` |
| 🟥 | Scanner | CT abdominal | Cholécystite gangréneuse | Paroi non rehaussée |  | `9e4b8cd355` |
| 🟥 | Scintigraphie | Scintigraphie hépatobiliaire | Cholécystite aiguë lithiasique | Vésicule non visualisée |  | `04c4d99557` |
| 🟥 | Scintigraphie | Scintigraphie hépatobiliaire | Fuite biliaire après cholécystectomie | Traceur dans le péritoine |  | `577ff0f647` |
| 🟥 | Scintigraphie | Scintigraphie hépatobiliaire | Obstruction cholédocienne | Pas de passage intestinal |  | `152bcd3bc2` |
| 🟧 | Échographie et Doppler | Échographie abdominale | Lithiase de la voie biliaire principale | Cholédoque dilaté | IMG-178 | `51f4b5acab` |

<a id="2"></a>
## 2. Cou

### 2.1 Ganglions cervicaux (13)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟧 | Scanner | CT cervical | Cancer de l’oropharynx lié à l’HPV | Ganglion kystique du niveau II | IMG-062 | `05bd62bdb9` |
| 🟥 | Scanner | CT cervical | Hyperplasie ganglionnaire | Axe court supérieur à 8 mm |  | `fda782e3c0` |
| 🟥 | Scanner | CT cervical | Métastase de carcinome épidermoïde | Ganglion nécrosé |  | `f32140e38e` |
| 🟥 | Scanner | CT cervical | Métastase ganglionnaire cervicale | Nécrose centrale ganglionnaire |  | `2b9e6171f7` |
| 🟥 | TEP-CT | PET-CT | Lymphome de Hodgkin | Foyers ganglionnaires hypermétaboliques |  | `ba9f391464` |
| 🟥 | TEP-CT | PET-CT | Lymphome résistant au traitement | Score de Deauville 4 ou 5 |  | `5ad03c9d58` |
| 🟥 | TEP-CT | PET-CT | Métastase de primitif caché | Foyer pharyngé isolé |  | `1d5261c949` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Adénomégalie réactionnelle | Axe court supérieur à 8 mm |  | `75e3deeae9` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Lymphome | Ganglion rond sans hile |  | `946248816e` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Métastase de cancer papillaire | Microcalcifications ganglionnaires |  | `fc5e3a35ea` |
| 🟧 | Échographie et Doppler | Échographie ganglionnaire | Métastase ganglionnaire | Nécrose kystique intraganglionnaire | IMG-071 | `73cf480d48` |
| 🟧 | Échographie et Doppler | Échographie ganglionnaire | Métastase ganglionnaire cervicale | Nécrose centrale | IMG-071 | `e5827e93f1` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Tuberculose ganglionnaire | Ganglions confluents avec œdème |  | `29bc993a17` |

### 2.2 Larynx et pharynx (9)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM cervicale | Cancer de l’oropharynx | Hypersignal STIR d’une masse |  | `4a2ca2a32f` |
| 🟥 | IRM | IRM cervicale | Cancer du larynx | Envahissement du cartilage |  | `5614bc6cc3` |
| 🟥 | Scanner | CT cervical injecté | Cancer de l’hypopharynx | Masse rehaussée tardivement |  | `c4d3efbf86` |
| 🟥 | Scanner | CT cervical injecté | Cancer du larynx | Masse rehaussée tardivement |  | `c6be09885a` |
| 🟥 | Scanner | CT cervical injecté | Métastase ganglionnaire cervicale | Ganglion cervical suspect |  | `3e10e24bf6` |
| 🟥 | TEP-CT | PET-CT | Métastase de primitif caché | Foyer pharyngé hypermétabolique |  | `fc06c46780` |
| 🟥 | TEP-CT | PET-CT | Métastase à distance | Foyer de FDG non physiologique |  | `b7c50a9147` |
| 🟥 | TEP-CT | PET-CT | Reliquat tumoral après traitement | Fixation persistante à 12 semaines |  | `fb0d3bf144` |
| 🟥 | TEP-CT | PET-CT | Récidive d'un cancer oto-rhino-laryngologie | Fixation au site traité |  | `6a4605689d` |

### 2.3 Masses cervicales et kystes (6)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | CT ou IRM cervicale injectée | Kyste branchial | Kyste pur latéral |  | `b0dbbfcc1f` |
| 🟥 | IRM | CT ou IRM cervicale injectée | Kyste du tractus thyréoglosse | Masse médiane hypodense |  | `3623da19fb` |
| 🟥 | IRM | CT ou IRM cervicale injectée | Métastase kystique de carcinome | Masse tissulaire avec portion kystique |  | `0e01011006` |
| 🟥 | Échographie et Doppler | Échographie cervicale | Kyste branchial | Kyste ovale avasculaire du secteur IIA |  | `747056c13d` |
| 🟧 | Échographie et Doppler | Échographie cervicale | Kyste du tractus thyréoglosse | Kyste médian près de l’os hyoïde | IMG-074 | `4a79afb87b` |
| 🟥 | Échographie et Doppler | Échographie cervicale | Métastase kystique | Ganglion avec composante kystique |  | `f479a75ae4` |

### 2.4 Parathyroïdes (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Scanner | CT 4D | Adénome parathyroïdien | Prise artérielle précoce |  | `0ff18a5c5c` |
| 🟥 | Scanner | CT 4D | Adénome parathyroïdien ectopique | Lésion du sillon trachéo-œsophagien |  | `89ed396616` |
| 🟥 | Scintigraphie | Scintigraphie au sestamibi | Adénome parathyroïdien | Foyer persistant sur images tardives |  | `267e91cd02` |
| 🟥 | Scintigraphie | Scintigraphie au sestamibi | Hyperplasie parathyroïdienne | Foyers multiples |  | `5713e5bc15` |
| 🟥 | Scintigraphie | Scintigraphie au sestamibi | Parathyroïde ectopique | Foyer ectopique |  | `5b69587090` |
| 🟥 | Scintigraphie | Scintigraphie au sestamibi | Parathyroïde ectopique médiastinale | Foyer médiastinal |  | `ad1c658b53` |
| 🟥 | TEP-CT | PET-choline | Adénome parathyroïdien | Foyer rétrothyroïdien |  | `0cddd85b71` |
| 🟥 | TEP-CT | PET-choline | Nodule thyroïdien oxyphile | Foyer intrathyroïdien |  | `c5cd25d8cf` |
| 🟧 | Échographie et Doppler | Échographie cervicale | Adénome parathyroïdien | Nodule hypoéchogène rétrothyroïdien | IMG-070 | `1caaf02da6` |
| 🟥 | Échographie et Doppler | Échographie cervicale | Kyste parathyroïdien | Lésion kystique anéchogène |  | `e32458d6c3` |

### 2.5 Thyroïde (14)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Scanner | CT cervicothoracique | Cancer thyroïdien invasif | Invasion trachéale ou œsophagienne |  | `460b38ac81` |
| 🟥 | Scanner | CT cervicothoracique | Goitre plongeant | Extension rétrosternale |  | `6c524ceb25` |
| 🟧 | Scintigraphie | Scintigraphie thyroïdienne | Adénome toxique | Nodule chaud | IMG-068 | `54c7065f77` |
| 🟥 | Scintigraphie | Scintigraphie thyroïdienne | Goitre multinodulaire toxique | Foyers chauds et froids mêlés |  | `53d82eff65` |
| 🟥 | Scintigraphie | Scintigraphie thyroïdienne | Maladie de Basedow | Hyperfixation diffuse homogène |  | `c225529dbc` |
| 🟧 | Scintigraphie | Scintigraphie thyroïdienne | Nodule toxique | Nodule chaud | IMG-068 | `2f1d80d0e3` |
| 🟥 | Scintigraphie | Scintigraphie thyroïdienne | Thyroïdite subaiguë | Fixation diffuse effondrée |  | `eefa7333a5` |
| 🟧 | Scintigraphie | Scintigraphie thyroïdienne | Tissu thyroïdien ectopique | Fixation ectopique | IMG-075 | `20e8c954f8` |
| 🟥 | Scintigraphie | Scintigraphie à l'iode 131 corps entier | Cancer folliculaire métastatique | Fixation pulmonaire ou osseuse |  | `0bedd06c4c` |
| 🟥 | Scintigraphie | Scintigraphie à l'iode 131 corps entier | Cancer papillaire métastatique | Fixation cervicale ganglionnaire |  | `a970648706` |
| 🟧 | Échographie et Doppler | Échographie thyroïdienne | Cancer papillaire de la thyroïde | Microcalcifications | IMG-067 | `e86a6fa81b` |
| 🟧 | Échographie et Doppler | Échographie thyroïdienne | Carcinome thyroïdien | Microcalcifications | IMG-067 | `45ae6a0c23` |
| 🟥 | Échographie et Doppler | Échographie thyroïdienne | Kyste thyroïdien | Kyste pur ou nodule spongiforme |  | `6a2a691307` |
| 🟥 | Échographie et Doppler | Échographie thyroïdienne | Nodule colloïde bénin | Nodule ovale isoéchogène |  | `86f4b897f9` |

### 2.6 Vaisseaux du cou et de la tête (15)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | Angio-IRM cervicale | Dissection carotidienne | Irrégularité de la carotide haute |  | `e205054ad4` |
| 🟥 | IRM | Angio-IRM cervicale | Sténose carotidienne | Rétrécissement de l’ACI |  | `fcc8bbbbf9` |
| 🟥 | IRM | Angio-IRM cervicale | Sténose carotidienne athéromateuse | Sténose d'au moins 50 % (NASCET) |  | `ce3b715a56` |
| 🟥 | Scanner | Angio-CT des troncs supra-aortiques | Dissection vertébrale | Irrégularité d’une artère vertébrale |  | `f798d1ae8d` |
| 🟥 | Scanner | Angio-CT des troncs supra-aortiques | Occlusion carotidienne | Occlusion artérielle |  | `77c393be50` |
| 🟥 | Scanner | Angio-CT des troncs supra-aortiques | Sténose carotidienne | Rétrécissement de l’ACI |  | `f53ac4dc9e` |
| 🟥 | Scanner | Angio-CT des troncs supra-aortiques | Sténose carotidienne athéromateuse | Sténose d'au moins 50 % (NASCET) |  | `64b6bffcc2` |
| 🟥 | TEP-CT | PET-CT des gros vaisseaux | Artérite de Takayasu | Fixation de toute l’aorte |  | `6ed0f63093` |
| 🟥 | TEP-CT | PET-CT des gros vaisseaux | Artérite à cellules géantes | Fixation de grade 3 |  | `ee2e8893a8` |
| 🟥 | Échographie et Doppler | Échodoppler des troncs supra-aortiques | Occlusion carotidienne | Absence de flux dans l’ACI |  | `d77524f989` |
| 🟧 | Échographie et Doppler | Échodoppler des troncs supra-aortiques | Sténose carotidienne athéromateuse | Sténose d'au moins 50 % (NASCET) | IMG-076 | `5f6518e935` |
| 🟧 | Échographie et Doppler | Échodoppler des troncs supra-aortiques | Sténose carotidienne modérée | Vitesse de 125 à 230 cm/s | IMG-076 | `56d24110e0` |
| 🟥 | Échographie et Doppler | Échodoppler des troncs supra-aortiques | Sténose carotidienne serrée | Vitesse au-delà de 230 cm/s |  | `bc077a2f35` |
| 🟧 | Échographie et Doppler | Échographie des artères temporales | Artérite à cellules géantes | Signe du halo | IMG-080 | `c507b5098e` |
| 🟥 | Échographie et Doppler | Échographie des artères temporales | Athérosclérose temporale | Paroi hétérogène et excentrée |  | `babb97c807` |

<a id="3"></a>
## 3. Membres et appareil locomoteur

### 3.1 Articulations et synoviale (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM articulaire | Arthrite septique | Synovite |  | `b5ec4a7a02` |
| 🟥 | IRM | IRM articulaire | Ostéomyélite | Ostéomyélite débutante |  | `93d83a4f9d` |
| 🟧 | IRM | IRM articulaire | Ostéonécrose aseptique | Œdème intra-osseux | IMG-292 | `6f87e804b9` |
| 🟥 | Radiographie | Radiographies | Arthropathie à pyrophosphate | Chondrocalcinose |  | `27118d784d` |
| 🟧 | Radiographie | Radiographies | Goutte | Érosion à l'emporte-pièce | IMG-308 | `5972e0adec` |
| 🟧 | Radiographie | Radiographies | Goutte avancée | Érosion à l'emporte-pièce | IMG-308 | `a19cbc6b8d` |
| 🟧 | Radiographie | Radiographies | Polyarthrite rhumatoïde | Érosion de rhumatisme | IMG-280 | `6c9a83dfc4` |
| 🟥 | Échographie et Doppler | Échographie articulaire | Arthrite à pyrophosphate | Dépôts de chondrocalcinose |  | `61b235ae1b` |
| 🟥 | Échographie et Doppler | Échographie articulaire | Goutte | Signe du double contour |  | `f03d5d87de` |
| 🟥 | Échographie et Doppler | Échographie articulaire | Polyarthrite rhumatoïde | Synovite |  | `2cff8cdc57` |

### 3.2 Artères des membres (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Artériographie | Artériopathie oblitérante des membres inférieurs | Sténose à traiter |  | `a5e0c73dfb` |
| 🟥 | Angiographie | Artériographie | Ischémie aiguë de membre | Occlusion artérielle aiguë |  | `52b8e39ad8` |
| 🟥 | Angiographie | Artériographie | Ischémie chronique menaçant le membre | Atteinte des artères jambières et du pied |  | `502d999e3c` |
| 🟥 | IRM | Angio-IRM | Artériopathie oblitérante des membres inférieurs | Sténose artérielle |  | `59cd29b634` |
| 🟥 | IRM | Angio-IRM | Artériopathie oblitérante des membres inférieurs à revasculariser | Sténoses et occlusions, sans irradiation |  | `55eb483c17` |
| 🟥 | IRM | Angio-IRM | Ischémie aiguë de membre | Occlusion artérielle aiguë |  | `31ad110b7c` |
| 🟥 | Scanner | Angio-CT des membres inférieurs | Artériopathie oblitérante des membres inférieurs | Sténose athéromateuse |  | `cda033a3a2` |
| 🟥 | Scanner | Angio-CT des membres inférieurs | Artériopathie oblitérante des membres inférieurs à revasculariser | Sténoses ou occlusions cartographiées |  | `612efce566` |
| 🟥 | Scanner | Angio-CT des membres inférieurs | Ischémie aiguë de membre | Occlusion artérielle aiguë |  | `67a945da1c` |
| 🟥 | Échographie et Doppler | Échodoppler artériel | Artériopathie oblitérante des membres inférieurs | Sténose artérielle significative |  | `fc1b4ebdae` |
| 🟥 | Échographie et Doppler | Échodoppler artériel | Artériopathie oblitérante des membres inférieurs symptomatique | Sténose ou occlusion localisée |  | `881f801fb3` |
| 🟥 | Échographie et Doppler | Échodoppler artériel | Ischémie aiguë de membre | Perte du signal artériel, membre menacé |  | `5d810d2824` |

### 3.3 Cheville et pied (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM | Contusion osseuse du talus | Œdème osseux de contusion |  | `bd4e0a9413` |
| 🟥 | IRM | IRM | Entorse grave ou lésion tendineuse | Lésion ligamentaire ou tendineuse profonde |  | `69921fa9c7` |
| 🟥 | IRM | IRM | Fracture ostéochondrale du talus | Fracture ostéochondrale |  | `4c77302b2c` |
| 🟥 | IRM | IRM du pied | Ostéite du pied diabétique | Œdème médullaire et destruction osseuse |  | `8d7cfede61` |
| 🟥 | IRM | IRM du pied | Pied de Charcot | Œdème médullaire sans infection certaine |  | `16840ce582` |
| 🟥 | Radiographie | Radiographies cheville et pied | Fracture de la base du cinquième métatarsien | Trait de la base du cinquième métatarsien |  | `ddc380c093` |
| 🟧 | Radiographie | Radiographies cheville et pied | Fracture malléolaire | Trait malléolaire | IMG-304 | `4a0e37315d` |
| 🟥 | Scanner | CT | Fracture du talus | Fracture occulte |  | `acab28a68a` |
| 🟥 | Scanner | CT | Fracture du talus ou du calcanéus | Trait talaire ou calcanéen occulte |  | `5320cf572a` |
| 🟥 | Échographie et Doppler | Échographie | Entorse de cheville | Atteinte ligamentaire |  | `9106bb3a2f` |
| 🟥 | Échographie et Doppler | Échographie | Entorse latérale de cheville | Rupture du ligament latéral externe |  | `84541a3357` |
| 🟧 | Échographie et Doppler | Échographie | Rupture du tendon d'Achille | Solution de continuité du tendon d'Achille | IMG-305 | `bbcc270f17` |

### 3.4 Coude, poignet et main (11)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM du poignet | Entorse scapholunaire | Lésion du ligament scapholunaire |  | `990d134465` |
| 🟥 | IRM | IRM du poignet | Fracture du scaphoïde | Fracture du scaphoïde |  | `276001cdca` |
| 🟥 | IRM | IRM du poignet | Fracture occulte du scaphoïde | Œdème du scaphoïde |  | `c85a92d2e7` |
| 🟧 | Radiographie | Radiographie des mains | Polyarthrite rhumatoïde | Érosions marginales | IMG-280 | `5b57f81ee5` |
| 🟧 | Radiographie | Radiographies du poignet et de la main | Fracture de l'extrémité distale du radius | Fracture de l'extrémité distale du radius | IMG-277 | `119f0e4f2b` |
| 🟧 | Radiographie | Radiographies du poignet et de la main | Fracture du scaphoïde | Trait de fracture du scaphoïde | IMG-278 | `b380865b5a` |
| 🟥 | Radiographie | Radiographies du poignet et de la main | Luxation des os du carpe | Rupture des lignes de Gilula |  | `b1d3417be5` |
| 🟥 | Scanner | CT | Fracture du scaphoïde | Trait déplacé du scaphoïde |  | `c5e6e944f6` |
| 🟥 | Échographie et Doppler | Échographie | Bursite ou arthrite | Épanchement ou bursite |  | `76dcf1e32a` |
| 🟥 | Échographie et Doppler | Échographie | Rupture tendineuse de la main | Solution de continuité tendineuse |  | `94cbf08b5e` |
| 🟥 | Échographie et Doppler | Échographie | Syndrome du canal carpien | Nerf médian élargi au canal |  | `59860c8512` |

### 3.5 Genou (9)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟧 | IRM | IRM du genou | Lésion méniscale | Trait méniscal à la surface | IMG-298 | `8eeda2e03e` |
| 🟧 | IRM | IRM du genou | Rupture du ligament croisé antérieur | Solution de continuité du LCA | IMG-298 | `ad3e2bc015` |
| 🟧 | Radiographie | Radiographie du genou | Fracture du plateau tibial | Trait de fracture du genou | IMG-299 | `7c243657a6` |
| 🟧 | Radiographie | Radiographie du genou | Gonarthrose | Pincement fémorotibial en charge | IMG-300 | `8400ad50be` |
| 🟥 | Scanner | Arthro-CT | Corps étranger intra-articulaire | Corps étranger intra-articulaire |  | `9289e14da0` |
| 🟥 | Scanner | Arthro-CT | Lésion méniscale | Déchirure méniscale |  | `f481df26a7` |
| 🟥 | Scanner | Arthro-CT | Lésion ostéochondrale du genou | Brèche chondrale opacifiée |  | `f8543502b6` |
| 🟥 | Échographie et Doppler | Échographie | Arthrite du genou | Épanchement intra-articulaire |  | `b1e44c0466` |
| 🟧 | Échographie et Doppler | Échographie | Kyste poplité | Kyste poplité | IMG-301 | `68e1dbac23` |

### 3.6 Hanche et bassin (14)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | Arthro-IRM | Conflit fémoro-acétabulaire | Bosse cam ou prise pincer |  | `c1a87a9dec` |
| 🟥 | IRM | Arthro-IRM | Lésion du labrum | Lésion du labrum acétabulaire |  | `44348aa82c` |
| 🟥 | IRM | IRM | Fracture de contrainte du col | Ligne de fracture de contrainte |  | `859fb55209` |
| 🟧 | IRM | IRM | Ostéonécrose aseptique | Ostéonécrose | IMG-292 | `642b49e16e` |
| 🟧 | IRM | IRM | Ostéonécrose de la tête fémorale | Liseré d'ostéonécrose | IMG-292 | `1a6866c033` |
| 🟧 | Radiographie | Radiographie du bassin de l'enfant | Maladie de Legg-Calvé-Perthes | Tête aplatie ou fragmentée | IMG-295 | `5161e4c7f1` |
| 🟧 | Radiographie | Radiographie du bassin de l'enfant | Épiphysiolyse de l'adolescent | Glissement de l'épiphyse fémorale | IMG-294 | `bf90e77b0f` |
| 🟧 | Radiographie | Radiographie du bassin et de la hanche | Coxarthrose | Pincement coxal et ostéophytes | IMG-291 | `0653b7403a` |
| 🟧 | Radiographie | Radiographie du bassin et de la hanche | Fracture du col du fémur | Fracture du fémur proximal | IMG-289 | `f432ec66cd` |
| 🟧 | Radiographie | Radiographie du bassin et de la hanche | Fracture du col fémoral | Trait de fracture du col ou du bassin | IMG-289 | `565314ddbe` |
| 🟥 | Scanner | CT | Fracture complexe de hanche ou du bassin | Trait comminutif du cotyle ou du col |  | `ad416c81df` |
| 🟥 | Scanner | CT | Fracture du col du fémur | Fracture non déplacée |  | `a1e1d44ad7` |
| 🟧 | Échographie et Doppler | Échographie de hanche | Arthrite septique de hanche | Épanchement antérieur | IMG-296 | `d0f7e4963e` |
| 🟥 | Échographie et Doppler | Échographie de hanche | Dysplasie développementale de la hanche | Hanche instable ou mal couverte |  | `a01c8b870b` |

### 3.7 Muscles (5)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM musculaire | Lésion profonde des ischio-jambiers | IRM si lésion difficile à évaluer |  | `a77f498c63` |
| 🟥 | IRM | IRM musculaire | Myopathie nécrosante auto-immune | Hypersignal STIR |  | `aa7bcb9c8f` |
| 🟥 | IRM | IRM musculaire | Myopathies inflammatoires auto-immunes | Hypersignal STIR (œdème musculaire) |  | `d044d1f34d` |
| 🟧 | Échographie et Doppler | Échographie musculaire | Déchirure musculaire | Lésion de haut grade | IMG-323 | `0709dd7784` |
| 🟧 | Échographie et Doppler | Échographie musculaire | Lésions musculaires aiguës sportives | Gravité de la lésion, hématome | IMG-323 | `507aa1a0d9` |

### 3.8 Nerfs périphériques (8)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM du plexus | Neuropathie démyélinisante héréditaire | Nerfs élargis chez l'enfant |  | `b7f6aa40ca` |
| 🟥 | IRM | IRM du plexus | Polyradiculonévrite chronique | Hypertrophie du plexus |  | `7144ce3cd5` |
| 🟥 | IRM | IRM du plexus | Polyradiculonévrite inflammatoire démyélinisante chronique | Racines élargies et en hypersignal T2 |  | `0f2c18d55c` |
| 🟥 | IRM | IRM du plexus | Syndrome de Guillain-Barré | Prise de contraste des racines |  | `bb33bb6189` |
| 🟥 | Échographie et Doppler | Échographie nerveuse | Neuropathie démyélinisante héréditaire | Nerfs élargis, piège diagnostique |  | `ddd1a9acbc` |
| 🟥 | Échographie et Doppler | Échographie nerveuse | Polyradiculonévrite chronique | Section nerveuse augmentée |  | `23d13a52e3` |
| 🟥 | Échographie et Doppler | Échographie nerveuse | Polyradiculonévrite inflammatoire démyélinisante chronique | Élargissement d'au moins deux sites proximaux |  | `e99cc3b6f8` |
| 🟥 | Échographie et Doppler | Échographie nerveuse | Polyradiculonévrite inflammatoire démyélinisante chronique à début aigu | Nerfs élargis avant quatre semaines |  | `7a8495e90e` |

### 3.9 Os longs et squelette (21)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM | Ostéomyélite | Œdème médullaire et collection |  | `c7fbfce6d3` |
| 🟥 | IRM | IRM | Tumeur osseuse | Masse médullaire ou des parties molles |  | `c6098453e7` |
| 🟥 | Ostéodensitométrie | Ostéodensitométrie | Ostéoporose | T-score < -2,5 |  | `92f0829296` |
| 🟥 | Ostéodensitométrie | Ostéodensitométrie | Ostéoporose postménopausique | T-score < −2,5 |  | `11a8caf741` |
| 🟥 | Radiographie | Bilan radiologique du squelette | Maltraitance de l'enfant | Fractures d'âges différents chez l'enfant |  | `2e10a7e014` |
| 🟥 | Radiographie | Bilan radiologique du squelette | Maltraitance physique de l'enfant | Fracture occulte |  | `1ea8986133` |
| 🟥 | Radiographie | Bilan radiologique du squelette | Myélome | Lyses multiples du squelette |  | `d2add94a3e` |
| 🟥 | Radiographie | Bilan radiologique du squelette | Myélome multiple | Lésion lytique |  | `5546bc897b` |
| 🟥 | Radiographie | Radiographies standard | Fracture d'un os long | Trait de fracture diaphysaire |  | `b4427662a4` |
| 🟧 | Radiographie | Radiographies standard | Tumeur osseuse primitive | Lésion osseuse | IMG-318 | `7ed7492fbd` |
| 🟥 | Radiographie | Radiographies standard | Tumeur ou ostéomyélite | Réaction périostée |  | `bf6be79b78` |
| 🟥 | Radiographie | Âge osseux | Avance de maturation | Âge osseux en avance sur l'âge civil |  | `8e8f6ebf1e` |
| 🟥 | Radiographie | Âge osseux | Petite taille pathologique | Âge osseux décalé |  | `93f1dc0398` |
| 🟥 | Radiographie | Âge osseux | Retard de croissance ou de puberté | Âge osseux en retard sur l'âge civil |  | `111f189c94` |
| 🟥 | Scanner | CT | Fracture complexe | Trait comminutif ou articulaire |  | `5a26610a22` |
| 🟥 | Scanner | CT | Fracture du col du fémur | Fracture non déplacée |  | `c9df8b7749` |
| 🟥 | Scanner | CT | Tumeur osseuse | Rupture corticale et matrice |  | `7e0ef999ad` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Fracture de contrainte | Foyer unique d'hyperfixation |  | `e0a2868412` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Ostéomyélite | Foyer d'hyperfixation |  | `7b0caf5351` |
| 🟥 | TEP-CT | PET-CT | Myélome multiple | Lésion osseuse hypermétabolique |  | `1177d2c8ba` |
| 🟥 | TEP-CT | PET-CT | Métastases ou tumeur primitive | Foyer osseux hypermétabolique |  | `c82dec6b45` |

### 3.10 Tendons et ligaments (8)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM | Entorse de cheville persistante | Œdème intra-osseux |  | `8729aef9ef` |
| 🟧 | IRM | IRM | Lésion méniscale | Lésion méniscale associée | IMG-298 | `fe9575644d` |
| 🟧 | IRM | IRM | Rupture du LCA | Rupture d'un ligament croisé | IMG-298 | `1b0fffc839` |
| 🟥 | IRM | IRM | Rupture du LCP | Rupture d'un ligament croisé |  | `2b1d07315c` |
| 🟥 | Échographie et Doppler | Échographie tendineuse | Luxation des tendons péroniers | Luxation des péroniers |  | `25b6456d92` |
| 🟧 | Échographie et Doppler | Échographie tendineuse | Rupture du tendon d'Achille | Solution de continuité | IMG-305 | `afccbbeeb8` |
| 🟧 | Échographie et Doppler | Échographie tendineuse | Rupture transfixiante de la coiffe | Solution de continuité | IMG-269 | `c3d85c9074` |
| 🟥 | Échographie et Doppler | Échographie tendineuse | Tendinopathie rotulienne | Épaississement hypoéchogène |  | `013b1fb3f5` |

### 3.11 Veines des membres (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Phlébographie | Thrombose veineuse profonde | Défaut de remplissage |  | `756fea6cc7` |
| 🟥 | Angiographie | Phlébographie | Thrombose veineuse profonde du membre supérieur | Obstruction veineuse sous-clavière |  | `4f0b392c31` |
| 🟥 | Angiographie | Phlébographie | Thrombose veineuse profonde à échographie non concluante | Lacune endoluminale opacifiée |  | `82d0a59f1a` |
| 🟥 | Scanner | Phlébo-CT | Compression par une masse pelvienne | Compression extrinsèque d'une veine iliaque |  | `e0f0e06f12` |
| 🟥 | Scanner | Phlébo-CT | Thrombose veineuse profonde | Thrombus pelvien ou cave |  | `a195814ae1` |
| 🟥 | Scanner | Phlébo-CT | Thrombose veineuse profonde iliaque ou cave | Défaut endoluminal pelvien ou cave |  | `7cf74b5e39` |
| 🟧 | Échographie et Doppler | Échodoppler veineux des membres inférieurs… | Thrombose veineuse profonde | TVP proximale | IMG-310 | `af5d230774` |
| 🟧 | Échographie et Doppler | Échodoppler veineux des membres inférieurs… | Thrombose veineuse profonde du membre supérieur | Obstruction sous-clavière ou axillaire | IMG-286 | `84e57a33d9` |
| 🟧 | Échographie et Doppler | Échodoppler veineux des membres inférieurs… | Thrombose veineuse profonde isolée du mollet | Thrombus distal vu à l'écho de toute la jambe | IMG-310 | `97efed99ad` |
| 🟧 | Échographie et Doppler | Échodoppler veineux des membres inférieurs… | Thrombose veineuse profonde proximale du membre inférieur | Veine fémorale ou poplitée non compressible | IMG-310 | `8aa9b2ced0` |
| 🟥 | Échographie et Doppler | Échodoppler veineux superficiel | Ulcère veineux | Perforante incontinente près de l'ulcère |  | `2fc73e2817` |
| 🟧 | Échographie et Doppler | Échodoppler veineux superficiel | Varices des membres inférieurs | Reflux d'un tronc saphène | IMG-312 | `ead81e66bb` |

### 3.12 Épaule (18)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM et arthro-IRM | Fracture occulte de l'épaule | Œdème osseux |  | `b3ef17eb61` |
| 🟥 | IRM | IRM et arthro-IRM | Instabilité de l'épaule | Lésion du labrum |  | `856d202826` |
| 🟥 | IRM | IRM et arthro-IRM | Lésion du labrum | Lésion du bourrelet |  | `387ac8b6c0` |
| 🟥 | IRM | IRM et arthro-IRM | Omarthrite | Synovite glénohumérale |  | `551d8bb29a` |
| 🟥 | IRM | IRM et arthro-IRM | Rupture de la coiffe des rotateurs | Rupture transfixiante de coiffe |  | `cab5fd3de5` |
| 🟥 | Radiographie | Radiographie de l'articulation… | Arthrose acromio-claviculaire | Pincement et ostéophytes AC |  | `c0c8aafd66` |
| 🟧 | Radiographie | Radiographie de l'articulation… | Luxation acromio-claviculaire | Clavicule surélevée | IMG-271 | `b2eeb9539e` |
| 🟧 | Radiographie | Radiographie de l'épaule | Fracture de l'humérus proximal | Trait de fracture | IMG-268 | `0dd43a01d8` |
| 🟧 | Radiographie | Radiographie de l'épaule | Luxation glénohumérale | Tête humérale non centrée | IMG-267 | `fb71e3b894` |
| 🟥 | Radiographie | Radiographie de l'épaule | Omarthrose | Arthrose gléno-humérale |  | `03354d33c5` |
| 🟥 | Radiographie | Radiographie de l'épaule | Rupture de la coiffe des rotateurs | Espace sous-acromial < 6 mm |  | `e1717a659c` |
| 🟧 | Radiographie | Radiographie de l'épaule | Tendinite calcifiante | Calcification de la coiffe | IMG-270 | `c3149f867a` |
| 🟥 | Scanner | Arthro-CT | Fracture articulaire de l'épaule | Trait de fracture complexe |  | `0be5eb2d8f` |
| 🟥 | Scanner | Arthro-CT | Fracture de la glène | Trait de fracture |  | `6166f73fbe` |
| 🟥 | Scanner | Arthro-CT | Instabilité avec fragment osseux | Corps étranger intra-articulaire |  | `d3c5fe4c00` |
| 🟥 | Échographie et Doppler | Échographie de l'épaule | Bursite sous-acromiale | Bourse liquidienne épaissie |  | `85a461453c` |
| 🟧 | Échographie et Doppler | Échographie de l'épaule | Rupture de la coiffe des rotateurs | Solution de continuité tendineuse | IMG-269 | `2866a3dddf` |
| 🟥 | Échographie et Doppler | Échographie de l'épaule | Tendinite calcifiante | Calcification intra-tendineuse |  | `b1d3cb3521` |

<a id="4"></a>
## 4. Peau et phanères

### 4.1 Peau (3)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Échographie et Doppler | Échographie cutanée haute fréquence | Carcinome basocellulaire | Lésion hypoéchogène dermique |  | `eaf16ec97d` |
| 🟥 | Échographie et Doppler | Échographie cutanée haute fréquence | Mélanome cutané | Lésion hypoéchogène vascularisée |  | `5a03ed3ad6` |
| 🟥 | Échographie et Doppler | Échographie cutanée haute fréquence | Métastase ganglionnaire | Ganglion arrondi sans hile |  | `5d8683838d` |

### 4.2 Plaies, ulcères et escarres (6)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM | Abcès plantaire | Collection des tissus mous |  | `f542309e6a` |
| 🟥 | IRM | IRM | Ostéomyélite du pied diabétique | Hyposignal T1 médullaire |  | `8ff81583ab` |
| 🟥 | IRM | IRM | Pied de Charcot aigu | Œdème médullaire réactif |  | `da49aebbd7` |
| 🟥 | Échographie et Doppler | Échodoppler veineux | Syndrome postthrombotique | Reflux profond > 1 s |  | `898392e0dc` |
| 🟥 | Échographie et Doppler | Échodoppler veineux | Ulcère veineux | Reflux superficiel ou profond |  | `cc1c2c8081` |
| 🟧 | Échographie et Doppler | Échodoppler veineux | Varices | Reflux superficiel > 0,5 s | IMG-312 | `b048e8bd35` |

<a id="5"></a>
## 5. Pelvis

### 5.1 Grossesse, fœtus et placenta (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM fœtale | Agénésie du corps calleux | Anomalie cérébrale fœtale |  | `13bf3565a9` |
| 🟥 | IRM | IRM fœtale | Anomalie pulmonaire fœtale | Anomalie pulmonaire |  | `9aea7c1bf2` |
| 🟥 | IRM | IRM fœtale | Malformation cérébrale fœtale | Anomalie à l'étude multiplanaire |  | `cc28adb620` |
| 🟥 | Échographie et Doppler | Doppler ombilical et cérébral fœtal | Insuffisance placentaire | Flux télédiastolique absent |  | `48b8bfff54` |
| 🟥 | Échographie et Doppler | Doppler ombilical et cérébral fœtal | Retard de croissance intra-utérin | Index ombilical élevé |  | `159f77e760` |
| 🟥 | Échographie et Doppler | Échographie de la longueur cervicale | Faux travail | Col de plus de 15 mm |  | `509af76d3d` |
| 🟥 | Échographie et Doppler | Échographie de la longueur cervicale | Travail prématuré | Col de 15 mm au plus |  | `e1f43340e3` |
| 🟧 | Échographie et Doppler | Échographie endovaginale précoce | Grossesse non évolutive | Embryon sans activité cardiaque | IMG-259 | `f90dd61d36` |
| 🟥 | Échographie et Doppler | Échographie obstétricale | Malformation fœtale | Anomalie morphologique |  | `3cac429db7` |
| 🟧 | Échographie et Doppler | Échographie obstétricale | Trisomie 21 | Clarté nucale augmentée | IMG-260 | `e92826f92d` |

### 5.2 Plancher pelvien (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM dynamique du pelvis | Cystocèle | Descente vésicale > 1 cm |  | `64e45916f8` |
| 🟥 | IRM | IRM dynamique du pelvis | Entérocèle | Contenu herniaire visible |  | `366ba7daee` |
| 🟧 | IRM | IRM dynamique du pelvis | Prolapsus des organes pelviens | Cystocèle à l'effort | IMG-266 | `9a5b08450b` |
| 🟧 | IRM | IRM dynamique du pelvis | Rectocèle | Rectocèle de grade II ou plus | IMG-266 | `209669f771` |
| 🟥 | Radiographie | Défécographie | Dyssynergie anorectale | Puborectal non relâché |  | `cc0be3e34d` |
| 🟥 | Radiographie | Défécographie | Défécation dyssynergique | Puborectal non relâché |  | `2f8f9b51a9` |
| 🟥 | Radiographie | Défécographie | Prolapsus rectal interne | Invagination rectale |  | `d2ca026a48` |
| 🟥 | Radiographie | Défécographie | Rectocèle | Poche rectale antérieure |  | `938a671c9d` |
| 🟥 | Échographie et Doppler | Échographie périnéale | Diverticule urétral | Poche paraurétrale |  | `97a32730c5` |
| 🟥 | Échographie et Doppler | Échographie périnéale | Incontinence urinaire d'effort | Hypermobilité urétrale |  | `1ca597bb42` |

### 5.3 Post-partum et allaitement (5)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟧 | Échographie et Doppler | Échographie mammaire | Abcès lactationnel | Collection liquidienne infectée | IMG-163 | `a93b568ec6` |
| 🟥 | Échographie et Doppler | Échographie mammaire | Galactocèle | Collection kystique |  | `e2891a64b1` |
| 🟥 | Échographie et Doppler | Échographie mammaire | Mastite inflammatoire | Œdème sans collection |  | `3f15d39dc4` |
| 🟥 | Échographie et Doppler | Échographie pelvienne | Caillot intra-utérin | Masse sans flux Doppler |  | `6605fa32e2` |
| 🟥 | Échographie et Doppler | Échographie pelvienne | Rétention de produits de conception | Masse vascularisée au Doppler |  | `50c3089826` |

### 5.4 Prostate et vésicules séminales (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM prostatique multiparamétrique | Adénocarcinome prostatique | PI-RADS ≥ 3 |  | `cb769573e7` |
| 🟥 | IRM | IRM prostatique multiparamétrique | Cancer de la prostate ISUP 2 ou plus | Lésion PI-RADS 4 ou 5 |  | `0f92b254ae` |
| 🟥 | IRM | IRM prostatique multiparamétrique | Hyperplasie bénigne de la prostate | Nodules de la zone de transition |  | `d94379bc10` |
| 🟥 | IRM | IRM prostatique multiparamétrique | Prostatite | Hyposignal T2 diffus |  | `f1a00cf41b` |
| 🟥 | TEP-CT | PET-PSMA | Maladie de Paget | Fixation osseuse non tumorale |  | `55ce91d043` |
| 🟥 | TEP-CT | PET-PSMA | Métastases ganglionnaires | Fixation ganglionnaire pelvienne |  | `3374a62522` |
| 🟥 | TEP-CT | PET-PSMA | Métastases osseuses | Foyers osseux fixants |  | `ba01867c9a` |
| 🟥 | TEP-CT | PET-PSMA | Récidive biochimique | Fixation au-dessus du bruit de fond |  | `22bd702e76` |
| 🟥 | Échographie et Doppler | Échographie transrectale | Abcès de la prostate | Abcès prostatique |  | `4b9ce8d817` |
| 🟥 | Échographie et Doppler | Échographie transrectale | Abcès prostatique | Collection intraprostatique |  | `d53e5d1699` |
| 🟥 | Échographie et Doppler | Échographie transrectale | Hyperplasie bénigne de la prostate | Volume augmenté |  | `5708223a7d` |
| 🟥 | Échographie et Doppler | Échographie transrectale | Obstruction des canaux éjaculateurs | Vésicules séminales dilatées |  | `48e6baa210` |

### 5.5 Pénis et urètre masculin (4)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Urétrographie rétrograde | Rupture de l'urètre après fracture du bassin | Interruption de la colonne de contraste |  | `5e3f7abc6c` |
| 🟥 | Radiographie | Urétrographie rétrograde | Sténose de l'urètre antérieur | Rétrécissement urétral |  | `6340d83ce4` |
| 🟥 | Échographie et Doppler | Échodoppler pénien | Dysfonction érectile artérielle | Pic systolique bas |  | `a42aefca74` |
| 🟥 | Échographie et Doppler | Échodoppler pénien | Dysfonction érectile veino-occlusive | Vitesse télédiastolique élevée |  | `0bd0f2fe8e` |

### 5.6 Testicules et scrotum (2)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Scanner | CT thoraco-abdominal | Séminome métastatique | Adénopathie rétropéritonéale |  | `2e12ab3f9f` |
| 🟥 | Scanner | CT thoraco-abdominal | Tumeur germinale non séminomateuse | Nodules pulmonaires |  | `06b3e59700` |

### 5.7 Utérus, col, ovaires et annexes (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM pelvienne | Cancer de l'endomètre | Invasion myométriale |  | `13c6a7c56e` |
| 🟥 | IRM | IRM pelvienne | Cancer du col | Rupture de l'anneau stromal |  | `c780359797` |
| 🟥 | IRM | IRM pelvienne | Tumeur ovarienne à malignité limite | Masse annexielle indéterminée |  | `4faecc0754` |
| 🟥 | Radiographie | Hystérosalpingographie | Hydrosalpinx | Obstruction tubaire |  | `2cedef1036` |
| 🟥 | Radiographie | Hystérosalpingographie | Obstruction tubaire | Absence de passage du contraste |  | `e54fe25906` |
| 🟥 | Radiographie | Hystérosalpingographie | Polype de l'endomètre | Lacune de la cavité |  | `fb4bd4aba0` |
| 🟥 | Radiographie | Hystérosonographie | Hydrosalpinx | Obstruction tubaire |  | `4d8d9b0f1a` |
| 🟥 | Radiographie | Hystérosonographie | Myome sous-muqueux | Lésion intra-cavitaire |  | `28696237b1` |
| 🟥 | Radiographie | Hystérosonographie | Obstruction tubaire | Absence de passage tubaire |  | `20a88516f9` |
| 🟥 | Radiographie | Hystérosonographie | Polype endométrial | Lésion intracavitaire |  | `9962b19a56` |
| 🟥 | Échographie et Doppler | Échographie pelvienne endovaginale et… | Cancer de l'ovaire | Masse annexielle suspecte |  | `9376c90321` |
| 🟥 | Échographie et Doppler | Échographie pelvienne endovaginale et… | Malformation utérine | Anomalie de la cavité |  | `9b3288d294` |

### 5.8 Vessie et urètre (17)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Cystographie rétrograde et mictionnelle | Reflux vésico-urétéral | Reflux de contraste |  | `6dbbe4f07b` |
| 🟥 | Radiographie | Cystographie rétrograde et mictionnelle | Rupture extrapéritonéale de vessie | Flammèches périvésicales |  | `27fdbb5ca8` |
| 🟥 | Radiographie | Cystographie rétrograde et mictionnelle | Rupture intrapéritonéale de vessie | Fuite intrapéritonéale |  | `6c86e9f6f8` |
| 🟥 | Radiographie | Cystographie rétrograde et mictionnelle | Rupture vésicale extrapéritonéale | Flammèches périvésicales |  | `ec1ec5d989` |
| 🟥 | Radiographie | Cystographie rétrograde et mictionnelle | Rupture vésicale intrapéritonéale | Contraste autour des anses |  | `5c6ccc7273` |
| 🟥 | Radiographie | Urétrographie rétrograde | Rupture de l'urètre | Fuite de contraste urétrale |  | `5d81c90dc3` |
| 🟥 | Radiographie | Urétrographie rétrograde | Rupture de l'urètre antérieur | Fuite après chute à califourchon |  | `f107802bce` |
| 🟥 | Radiographie | Urétrographie rétrograde | Rupture de l'urètre postérieur | Fuite de contraste après fracture du bassin |  | `b2a190ddbc` |
| 🟥 | Radiographie | Urétrographie rétrograde | Sténose de l'urètre | Rétrécissement urétral |  | `6a7c8a03bc` |
| 🟥 | Scanner | Uro-CT | Carcinome urothélial | Lacune de la voie excrétrice |  | `83525c0cdf` |
| 🟧 | Scanner | Uro-CT | Lithiase urinaire | Calcul radio-opaque | IMG-217 | `44091441a1` |
| 🟥 | Scanner | Uro-CT | Tumeur de la voie excrétrice supérieure | Lacune de la voie excrétrice |  | `d3a02d51b6` |
| 🟥 | Scanner | Uro-CT | Tumeur de vessie | Épaississement pariétal focal |  | `387f354c02` |
| 🟧 | Échographie et Doppler | Échographie vésicale et résidu post-mictionnel | Hyperplasie bénigne de la prostate | Paroi épaissie et résidu | IMG-239 | `9ff7fad18b` |
| 🟥 | Échographie et Doppler | Échographie vésicale et résidu post-mictionnel | Hypoactivité du détrusor | Résidu élevé sans paroi épaissie |  | `ec17a3f431` |
| 🟥 | Échographie et Doppler | Échographie vésicale et résidu post-mictionnel | Rétention aiguë d'urine | Globe vésical |  | `4f4e5d8cf4` |
| 🟥 | Échographie et Doppler | Échographie vésicale et résidu post-mictionnel | Tumeur de vessie | Lésion endovésicale |  | `a5b124ae70` |

<a id="6"></a>
## 6. Rachis, moelle et racines

### 6.1 Moelle épinière (18)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | Angio-IRM médullaire | Fistule artérioveineuse durale ou malformation artérioveineuse… | Shunt artérioveineux avec dilatation veineuse médullaire. |  | `46d409798d` |
| 🟥 | IRM | Angio-IRM médullaire | Fistule durale spinale | Vaisseaux périmédullaires serpigineux |  | `2465b9c60f` |
| 🟧 | IRM | Angio-IRM médullaire | Infarctus médullaire | Hypersignal T2 en territoire artériel. | IMG-098 | `242272b59f` |
| 🟥 | IRM | Angio-IRM médullaire | Myélopathie congestive | Œdème médullaire central étendu |  | `ac1850a910` |
| 🟧 | IRM | IRM médullaire avec gadolinium | Compression médullaire métastatique | Moelle comprimée par une masse | IMG-088 | `cca6998e34` |
| 🟥 | IRM | IRM médullaire avec gadolinium | Hernie discale avec compression médullaire | Compression extrinsèque du sac dural. |  | `09a5b37d3e` |
| 🟥 | IRM | IRM médullaire avec gadolinium | Maladies du spectre de la neuromyélite optique | Hypersignal T2 étendu |  | `f68878b47c` |
| 🟧 | IRM | IRM médullaire avec gadolinium | Myélite transverse | Hypersignal T2 intramédullaire, parfois étendu sur trois segments ou plus, ce qui doit alors faire rechercher une neuromyélite optique (Wingerchuk et al., 2015). | IMG-100 | `4c4db79309` |
| 🟥 | IRM | IRM médullaire avec gadolinium | Sclérose en plaques | Lésions en hypersignal T2 courtes, étendues sur moins de trois segments vertébraux, en périphérie de la moelle et le plus souvent cervicales, sans effet de masse, selon les critères de McDonald révisés (Thompson et al., 2018). |  | `80fc4b9b79` |
| 🟧 | IRM | IRM médullaire avec gadolinium | Syringomyélie | Cavité intramédullaire. | IMG-103 | `d6e5736b9e` |
| 🟧 | IRM | IRM médullaire avec gadolinium | Épendymome médullaire | Masse intramédullaire centrale et bien limitée, qui prend le contraste de façon homogène, souvent avec un kyste ou une syringomyélie associée. | IMG-102 | `d9ec0d22c0` |
| 🟥 | Scanner | Myélo-CT | Avulsion radiculaire du plexus brachial | Avulsion préganglionnaire d'une racine |  | `bfaaad86c4` |
| 🟥 | Scanner | Myélo-CT | Compression médullaire métastatique | Arrêt du contraste dans le canal |  | `546257085d` |
| 🟥 | Scanner | Myélo-CT | Fistule durale spinale | Vaisseaux proéminents sur plusieurs étages |  | `10fe5cdb95` |
| 🟥 | Scanner | Myélo-CT | Hernie discale | Défaut de remplissage en regard du disque. |  | `2e42116f78` |
| 🟥 | Scanner | Myélo-CT | Hernie discale traumatique | Rétrécissement du sac dural |  | `3cf4f8dedf` |
| 🟥 | Scanner | Myélo-CT | Hématome extradural rachidien | Rétrécissement du sac dural |  | `f2bad0a866` |
| 🟥 | Scanner | Myélo-CT | Sténose du canal rachidien | Rétrécissement du sac dural avec bloc partiel. |  | `9a31c9c24b` |

### 6.2 Queue de cheval et cône terminal (2)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM lombosacrée en urgence | Hernie discale lombaire | Hernie discale massive |  | `452ae80447` |
| 🟧 | IRM | IRM lombosacrée en urgence | Syndrome de la queue de cheval | Compression de la queue de cheval | IMG-104 | `83dd43a50e` |

### 6.3 Rachis osseux (33)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM des sacro-iliaques | Sacro-iliite ancienne | Érosions et sclérose |  | `ce5ae88384` |
| 🟧 | IRM | IRM des sacro-iliaques | Spondyloarthrite axiale | Œdème osseux sous-chondral | IMG-092 | `04977ac21b` |
| 🟧 | IRM | IRM du rachis | Abcès épidural | Collection épidurale | IMG-091 | `9e2c328359` |
| 🟧 | IRM | IRM du rachis | Compression médullaire métastatique | Compression médullaire en T2 | IMG-088 | `205cc6b634` |
| 🟥 | IRM | IRM du rachis | Hernie discale | Protrusion ou extrusion discale comprimant une racine. |  | `1c9208aa5c` |
| 🟧 | IRM | IRM du rachis | Métastase vertébrale | Lésion focale de la moelle osseuse | IMG-088 | `88ab6d3ffe` |
| 🟧 | IRM | IRM du rachis | Métastases vertébrales | Hyposignal T1 focal des corps vertébraux. | IMG-088 | `769660af1a` |
| 🟧 | IRM | IRM du rachis | Spondylodiscite | Œdème discal et vertébral | IMG-090 | `9ad1646797` |
| 🟧 | IRM | IRM du rachis | Spondylodiscite infectieuse | Œdème osseux et prise de contraste discale. | IMG-090 | `5753531f4b` |
| 🟥 | Ostéodensitométrie | Ostéodensitométrie | Fracture vertébrale ostéoporotique | Fracture vertébrale à la VFA |  | `4d09096c6f` |
| 🟥 | Ostéodensitométrie | Ostéodensitométrie | Ostéoporose | T-score de -2,5 DS ou moins |  | `16b98c2bf9` |
| 🟥 | Radiographie | Radiographie du rachis entier | Cyphose de Scheuermann | Cyphose dorsale accentuée avec cunéiformisation d'au moins 5 degrés sur au moins trois vertèbres consécutives, selon les critères de Sørensen (1964). |  | `01d68befda` |
| 🟥 | Radiographie | Radiographie du rachis entier | Scoliose dégénérative de l'adulte | Déséquilibre sagittal avec pincement discal. |  | `57fa006e58` |
| 🟧 | Radiographie | Radiographie du rachis entier | Scoliose idiopathique | Angle de Cobb supérieur à 10 degrés avec rotation vertébrale. | IMG-095 | `e9c215b58b` |
| 🟧 | Radiographie | Radiographie du rachis entier | Scoliose idiopathique de l’adolescent | Angle de Cobb ≥ 10° | IMG-095 | `94cded7920` |
| 🟥 | Radiographie | Radiographie du rachis entier | Scoliose évolutive | Courbure de plus de 20° |  | `97bcac6618` |
| 🟥 | Radiographie | Radiographies du rachis | Arthrose vertébrale | Ostéophytes et pincement discal. |  | `1ed08a89dd` |
| 🟧 | Radiographie | Radiographies du rachis | Fracture ostéoporotique vertébrale | Perte de hauteur d’un corps vertébral | IMG-087 | `ba518c8790` |
| 🟧 | Radiographie | Radiographies du rachis | Scoliose | Déformation de la statique | IMG-095 | `4eeb4778cc` |
| 🟧 | Radiographie | Radiographies du rachis | Scoliose idiopathique de l'adolescent | Scoliose avec angle de Cobb supérieur à 10 degrés. | IMG-095 | `2dffda2728` |
| 🟥 | Radiographie | Radiographies du rachis | Spondylodiscite évoluée | Destruction des plateaux vertébraux |  | `394a05d6e4` |
| 🟧 | Radiographie | Radiographies du rachis | Tassement vertébral ostéoporotique | Tassement d'un corps vertébral. | IMG-087 | `b3e2efcae3` |
| 🟧 | Scanner | CT du rachis | Fracture avec atteinte du canal | Recul d’un fragment dans le canal | IMG-094 | `beeba87ec4` |
| 🟧 | Scanner | CT du rachis | Fracture comminutive | Recul du mur postérieur | IMG-094 | `bf6a14ee79` |
| 🟧 | Scanner | CT du rachis | Fracture traumatique du rachis | Trait de fracture vertébrale | IMG-094 | `ca2a4e1665` |
| 🟧 | Scanner | CT du rachis | Fracture vertébrale traumatique | Trait de fracture avec éventuel déplacement. | IMG-094 | `6c1aaa86f2` |
| 🟥 | Scanner | CT du rachis | Métastase vertébrale | Lyse osseuse. |  | `23d4c65cec` |
| 🟥 | Scanner | CT du rachis | Spondylodiscite | Érosion des plateaux et abcès |  | `0474f88d55` |
| 🟥 | Scanner | CT du rachis | Sténose lombaire | Rétrécissement du canal. |  | `ceb496b78d` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Fracture occulte | Foyer d'hyperfixation linéaire sur un os. |  | `2f3b3abc46` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Myélome multiple | Hypofixation focale |  | `1f239a36d1` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Métastases vertébrales | Foyer d'hyperfixation focale |  | `7533e722e4` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Spondylodiscite | Hyperfixation vertébrale et discale. |  | `d6d0710764` |

### 6.4 Racines et plexus (16)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Amyotrophie névralgique | Hypersignal T2 du plexus |  | `c547860c2c` |
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Avulsion radiculaire traumatique | Pseudoméningocèle. |  | `85961f5b31` |
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Avulsion traumatique du plexus brachial | Absence de racine spinale |  | `ddacf1c0b6` |
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Plexopathie néoplasique | Masse au contact du plexus |  | `34ac2ce393` |
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Plexopathie radique | Hypersignal T2 d'un tronc après radiothérapie. |  | `519d603e20` |
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Radiculoplexopathie diabétique | Prise de contraste des racines |  | `3956ef6178` |
| 🟥 | IRM | IRM du plexus brachial ou lombosacré | Tumeur du plexus | Masse en regard du plexus. |  | `9f88a62114` |
| 🟥 | IRM | IRM rachidienne | Hernie discale lombaire | Hernie discale séquestrée |  | `bbedb78309` |
| 🟥 | IRM | IRM rachidienne | Hernie discale radiculaire | Compression radiculaire. |  | `7cec210f11` |
| 🟥 | IRM | IRM rachidienne | Radiculopathie compressive | Racine comprimée par le disque |  | `0389d8c89d` |
| 🟥 | IRM | IRM rachidienne | Radiculopathie par hernie discale | Hernie au contact de la racine |  | `ecbb464619` |
| 🟥 | IRM | IRM rachidienne | Sténose foraminale | Rétrécissement du trou de conjugaison. |  | `62386e26b3` |
| 🟥 | IRM | Myélo-CT | Débord discal | Empreinte discale sur le sac |  | `1f2f3e3927` |
| 🟥 | IRM | Myélo-CT | Hernie discale | Gaine radiculaire amputée |  | `b7a08df2b8` |
| 🟧 | Scanner | CT du rachis lombaire | Fracture vertébrale | Trait de fracture vertébral | IMG-094 | `f4d49ece4f` |
| 🟥 | Scanner | CT du rachis lombaire | Sténose foraminale osseuse | Foramen rétréci par de l’os |  | `1494ab6b73` |

<a id="7"></a>
## 7. Systèmes transversaux

### 7.1 Corps entier (26)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM corps entier | Myélome indolent | Infiltration médullaire diffuse |  | `0a19f48d21` |
| 🟥 | IRM | IRM corps entier | Myélome multiple | Lésions focales médullaires multiples |  | `90fbc69cbd` |
| 🟥 | IRM | IRM corps entier | Plasmocytome solitaire | Lésion focale unique |  | `c7e1bd14dc` |
| 🟥 | IRM | IRM corps entier | Syndrome de Li-Fraumeni | Tumeur découverte en surveillance |  | `39079c76cd` |
| 🟥 | Scanner | CT corps entier | Fracture de côtes | Trait de fracture costal |  | `746deb9d5f` |
| 🟧 | Scanner | CT corps entier | Fracture du bassin | Fracture de l’anneau pelvien | IMG-290 | `c444f5eb4f` |
| 🟧 | Scanner | CT corps entier | Hématome sous-dural | Collection hyperdense en croissant | IMG-025 | `897e223885` |
| 🟧 | Scanner | CT corps entier | Lésion de la rate | Lacération splénique et hémopéritoine | IMG-190 | `c04c412cd3` |
| 🟥 | Scanner | CT corps entier | Rupture traumatique de l’aorte | Hématome médiastinal et faux anévrisme |  | `74ae95920f` |
| 🟥 | Scintigraphie | Scintigraphie aux leucocytes marqués | Fièvre d’origine inconnue | Foyer infectieux croissant |  | `afec882161` |
| 🟥 | Scintigraphie | Scintigraphie aux leucocytes marqués | Infection de prothèse articulaire | Fixation périprothétique croissante |  | `e7265f68da` |
| 🟥 | Scintigraphie | Scintigraphie aux leucocytes marqués | Infection d’un greffon vasculaire | Fixation le long de la prothèse |  | `05565c5984` |
| 🟥 | Scintigraphie | Scintigraphie aux leucocytes marqués | Ostéomyélite du pied diabétique | Fixation osseuse croissante |  | `5adfbfb4e2` |
| 🟥 | Scintigraphie | Scintigraphie osseuse corps entier | Fracture de fatigue | Hyperfixation focale linéaire |  | `d68daf8d9e` |
| 🟥 | Scintigraphie | Scintigraphie osseuse corps entier | Hyperparathyroïdie | Superscan |  | `e00a01ad01` |
| 🟥 | Scintigraphie | Scintigraphie osseuse corps entier | Maladie de Paget | Hyperfixation intense d’un os entier |  | `fb44c29fa4` |
| 🟥 | Scintigraphie | Scintigraphie osseuse corps entier | Métastases d’un cancer du sein | Foyers multiples et dispersés |  | `cd57fad947` |
| 🟥 | TEP-CT | PET-CT corps entier | Fièvre d’origine inconnue | Foyer infectieux ou inflammatoire révélé |  | `d6a2c85450` |
| 🟥 | TEP-CT | PET-CT corps entier | Infection d’un greffon vasculaire | Foyer autour de la prothèse |  | `1f85cf2e1d` |
| 🟥 | TEP-CT | PET-CT corps entier | Lymphome de Hodgkin | Foyers ganglionnaires hypermétaboliques |  | `0a81c16b4c` |
| 🟥 | TEP-CT | PET-CT corps entier | Myélome avec atteinte extramédullaire | Foyers osseux et tissulaires |  | `2382d51dec` |
| 🟥 | Échographie et Doppler | eFAST | Hémothorax | Épanchement pleural basal |  | `0f5aebd324` |
| 🟥 | Échographie et Doppler | eFAST | Lésion de la rate | Liquide spléno-rénal |  | `594a3c71ab` |
| 🟥 | Échographie et Doppler | eFAST | Lésion du foie | Liquide hépato-rénal |  | `5017317e8e` |
| 🟥 | Échographie et Doppler | eFAST | Pneumothorax | Glissement pleural aboli |  | `85dcc0cce8` |
| 🟥 | Échographie et Doppler | eFAST | Tamponnade péricardique | Épanchement péricardique |  | `c11796dbfa` |

### 7.2 Croissance et développement de l'enfant (6)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Âge osseux | Puberté précoce centrale | Âge osseux en avance |  | `3555fa0a5c` |
| 🟥 | Radiographie | Âge osseux | Retard constitutionnel de croissance | Âge osseux en retard |  | `d4cc39ff2e` |
| 🟥 | Radiographie | Âge osseux | Thélarche prématurée | Âge osseux égal à l’âge réel |  | `658150162f` |
| 🟥 | Échographie et Doppler | Échographie des hanches du nourrisson | Dysplasie développementale de la hanche | Angle alpha de 43 à 49° |  | `e6ee2fdf93` |
| 🟥 | Échographie et Doppler | Échographie des hanches du nourrisson | Immaturité de hanche | Angle alpha de 55 à 59° |  | `eba2d6ff4e` |
| 🟥 | Échographie et Doppler | Échographie des hanches du nourrisson | Luxation congénitale de hanche | Angle alpha inférieur à 43° |  | `b8693f14c2` |

### 7.3 Moelle osseuse et ganglions (5)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Scanner | CT thoraco-abdominopelvien | Leucémie lymphoïde chronique | Adénopathies et splénomégalie |  | `128e0f444c` |
| 🟥 | Scanner | CT thoraco-abdominopelvien | Lymphome peu avide de fluorodésoxyglucose marqué au fluor 18 | Ganglion > 1,5 cm de grand axe |  | `63c9cc57f4` |
| 🟥 | TEP-CT | PET-CT | Leucémie lymphoïde chronique | Fixation faible |  | `b32dc29494` |
| 🟥 | TEP-CT | PET-CT | Lymphome de Hodgkin | Foyers hypermétaboliques |  | `5b88a79a95` |
| 🟧 | TEP-CT | PET-CT | Lymphome diffus à grandes cellules B | Foyers hypermétaboliques | IMG-324 | `d9487e7ac3` |

### 7.4 Psyché (7)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM cérébrale | Encéphalite herpétique | Hypersignal FLAIR et de diffusion temporal médial et insulaire |  | `cdae92ae1f` |
| 🟥 | IRM | IRM cérébrale | Encéphalite limbique auto-immune | Hypersignal FLAIR des lobes temporaux médiaux |  | `d7e35e78e4` |
| 🟥 | IRM | IRM cérébrale | Hydrocéphalie à pression normale | Indice d'Evans supérieur à 0,3 sans atrophie proportionnée |  | `1c2262941f` |
| 🟥 | IRM | IRM cérébrale | Maladie d'Alzheimer | Atrophie hippocampique et temporale médiale |  | `6517d578e2` |
| 🟥 | IRM | IRM cérébrale | Maladie de Wilson | Hypersignal T2 des noyaux gris centraux |  | `c81d3ed0f1` |
| 🟥 | IRM | IRM cérébrale | Métastases cérébrales | Lésions rehaussées avec œdème péri-lésionnel |  | `0f3f4de0b8` |
| 🟥 | IRM | IRM cérébrale | Sclérose en plaques | Lésions périventriculaires, juxtacorticales et infratentorielles |  | `a35c8c665f` |

### 7.5 Système lymphatique (16)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Lymphographie | Ascite chyleuse postopératoire | Fistule lymphatique abdominale |  | `dfea27df37` |
| 🟥 | Angiographie | Lymphographie | Chylothorax après œsophagectomie | Fuite du canal thoracique |  | `fda9fb021a` |
| 🟥 | Angiographie | Lymphographie | Syndrome de reflux chyleux | Reflux chyleux |  | `c1e214d878` |
| 🟥 | IRM | Lymphangio-IRM | Ascite chyleuse | Fuite des lymphatiques abdominaux |  | `83a796eaaf` |
| 🟥 | IRM | Lymphangio-IRM | Bronchite plastique | Reflux lymphatique pulmonaire |  | `ab7c18b0da` |
| 🟥 | IRM | Lymphangio-IRM | Chylothorax postopératoire | Fuite du canal thoracique |  | `62e36dea34` |
| 🟥 | IRM | Lymphangio-IRM | Malformation lymphatique | Trajet lymphatique atypique |  | `c4504049e0` |
| 🟥 | Scintigraphie | Lymphoscintigraphie | Cancer du sein de stade précoce | Ganglion sentinelle axillaire |  | `d1901e6092` |
| 🟥 | Scintigraphie | Lymphoscintigraphie | Lymphœdème primaire | Canaux absents ou transit ralenti |  | `ad3d1947cc` |
| 🟥 | Scintigraphie | Lymphoscintigraphie | Lymphœdème secondaire après curage | Reflux dermique |  | `37ca374a49` |
| 🟥 | Scintigraphie | Lymphoscintigraphie | Mélanome cutané | Ganglion sentinelle régional |  | `037886ada9` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Adénite réactionnelle | Ganglion ovale à hile conservé |  | `9df80820c5` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Adénite tuberculeuse | Ganglions confluents et nécrose |  | `75347d6f90` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Lymphome | Ganglion hypoéchogène réticulé |  | `22936eab58` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Métastase d’un cancer oto-rhino-laryngologie | Ganglion arrondi nécrotique |  | `610aa3b0a5` |
| 🟥 | Échographie et Doppler | Échographie ganglionnaire | Métastase d’un cancer papillaire | Microcalcifications ganglionnaires |  | `818ce81a32` |

### 7.6 Urgences et point-of-care (10)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Échographie et Doppler | eFAST | Hémothorax | Épanchement pleural basal |  | `f2cbe0c627` |
| 🟥 | Échographie et Doppler | eFAST | Lésion de la rate | Liquide spléno-rénal |  | `45a9636415` |
| 🟥 | Échographie et Doppler | eFAST | Lésion du foie | Liquide hépato-rénal |  | `ffde6d79a3` |
| 🟥 | Échographie et Doppler | eFAST | Pneumothorax | Glissement pleural aboli |  | `94665b498a` |
| 🟥 | Échographie et Doppler | eFAST | Tamponnade péricardique | Épanchement péricardique |  | `814ee5dd2c` |
| 🟥 | Échographie et Doppler | Échographie au lit du patient | Asthme ou bronchopneumopathie chronique obstructive | Lignes A et glissement |  | `54b4705d5a` |
| 🟥 | Échographie et Doppler | Échographie au lit du patient | Embolie pulmonaire | Thrombose veineuse profonde |  | `e900eda392` |
| 🟥 | Échographie et Doppler | Échographie au lit du patient | Pneumonie | Consolidation alvéolaire antérieure |  | `2abe18cf17` |
| 🟥 | Échographie et Doppler | Échographie au lit du patient | Pneumothorax | Point poumon |  | `f3914a501a` |
| 🟥 | Échographie et Doppler | Échographie au lit du patient | Œdème pulmonaire | Lignes B antérieures diffuses |  | `fa587ef52c` |

### 7.7 Évaluation gériatrique globale (2)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Ostéodensitométrie | Ostéodensitométrie | Ostéoporose post-ménopausique | T-score de -2,5 DS ou moins |  | `858e14e01b` |
| 🟥 | Ostéodensitométrie | Ostéodensitométrie | Ostéopénie | T-score entre -1 et -2,5 DS |  | `bf1b42c198` |

<a id="8"></a>
## 8. Thorax

### 8.1 Aorte thoracique et artères pulmonaires (20)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Angiographie pulmonaire | Embolie pulmonaire | Amputation d'une branche |  | `2df8aa156e` |
| 🟥 | Angiographie | Angiographie pulmonaire | Embolie pulmonaire aiguë | Lacune endoluminale |  | `ced91d548e` |
| 🟥 | Angiographie | Angiographie pulmonaire | Hypertension thromboembolique chronique | Sténoses en toile |  | `ac2febad44` |
| 🟥 | IRM | Angio-IRM aortique | Anévrisme de l'aorte thoracique | Dilatation anévrismale |  | `adf759517e` |
| 🟥 | IRM | Angio-IRM aortique | Dissection aortique | Voile intimal |  | `025d7577cb` |
| 🟥 | IRM | Angio-IRM aortique | Dissection aortique aiguë | Flap intimal |  | `6c6f765a54` |
| 🟥 | IRM | Angio-IRM aortique | Hématome intramural | Épaississement pariétal en croissant |  | `dc33ef4046` |
| 🟥 | Radiographie | Radiographie thoracique | Dissection aortique | Élargissement du médiastin |  | `69b5721252` |
| 🟥 | Radiographie | Radiographie thoracique | Hypertension pulmonaire | Artères pulmonaires dilatées |  | `8047a2be4d` |
| 🟥 | Radiographie | Radiographie thoracique | Infarctus pulmonaire | Bosse de Hampton |  | `e660fb4360` |
| 🟥 | Scanner | Angio-CT thoracique | Dissection aortique de type B | Voile intimal de l'aorte descendante |  | `d354d4be35` |
| 🟥 | Scintigraphie | Scintigraphie de ventilation-perfusion | Bronchopneumopathie chronique obstructive | Défauts concordants |  | `8f1842d858` |
| 🟥 | Scintigraphie | Scintigraphie de ventilation-perfusion | Embolie pulmonaire | Défauts non concordants |  | `bf08a85ef3` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Dissection aortique de type A | Racine dilatée avec voile |  | `df6e36572a` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Embolie pulmonaire grave | Rapport VD/VG ≥ 1 |  | `0eb1a34868` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Hypertension pulmonaire | Vitesse de fuite tricuspide élevée |  | `18aec844b6` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Dissection aortique aiguë | Flap intimal de l'aorte ascendante |  | `ab0b916a52` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Dissection aortique de type A | Voile intimal mobile |  | `234fc0bba7` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Embolie pulmonaire proximale | Thrombus dans l'artère pulmonaire |  | `a13daca226` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Tamponnade sur dissection | Épanchement péricardique |  | `1743567639` |

### 8.2 Cœur et péricarde (45)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Coronarographie | Dissection coronaire spontanée | Image de double lumière |  | `6996da17ff` |
| 🟥 | Angiographie | Coronarographie | Infarctus avec sus-décalage ST | Occlusion thrombotique |  | `8f14226777` |
| 🟥 | Angiographie | Coronarographie | Infarctus sans obstruction coronaire | Coronaires sans sténose |  | `4a658160f8` |
| 🟧 | Angiographie | Coronarographie | Maladie coronarienne épicardique | Sténose épicardique | IMG-144 | `deb003293f` |
| 🟥 | Angiographie | Coronarographie | Syndrome coronarien chronique | Sténose avec FFR ≤ 0,80 |  | `a990215177` |
| 🟥 | IRM | IRM cardiaque | Amylose cardiaque | Rehaussement diffus, T1 élevé |  | `918feb1ee8` |
| 🟥 | IRM | IRM cardiaque | Myocardite | Œdème et rehaussement non ischémique |  | `26cf17a357` |
| 🟥 | IRM | IRM cardiaque | Péricardite | Péricarde épaissi et rehaussé |  | `5ff9aee30a` |
| 🟥 | IRM | IRM cardiaque | Sarcoïdose cardiaque | Rehaussement intramural en plages |  | `036eb0dc39` |
| 🟧 | IRM | IRM cardiaque | Séquelle d'infarctus | Rehaussement sous-endocardique | IMG-143 | `80bbdd5577` |
| 🟥 | Radiographie | Radiographie thoracique | Cardiomyopathie dilatée | Silhouette cardiaque élargie |  | `558f6cec5c` |
| 🟥 | Radiographie | Radiographie thoracique | Insuffisance cardiaque | Surcharge interstitielle |  | `9bf94e56dd` |
| 🟥 | Radiographie | Radiographie thoracique | Épanchement péricardique abondant | Silhouette en carafe |  | `5a30564348` |
| 🟥 | Scanner | CT coronaire | Anomalie de naissance coronaire | Trajet interartériel |  | `7180a83cf6` |
| 🟥 | Scanner | CT coronaire | Athérosclérose infraclinique | Calcium sans sténose |  | `a29d514d86` |
| 🟧 | Scanner | CT coronaire | Maladie coronarienne chronique | Sténose coronaire | IMG-142 | `64bfe6b834` |
| 🟧 | Scanner | CT coronaire | Syndrome coronarien chronique | Sténose significative | IMG-142 | `1d8d97a7eb` |
| 🟥 | Scintigraphie | Scintigraphie aux diphosphonates | Amylose AL | Fixation faible ou absente |  | `fcf2e573c9` |
| 🟥 | Scintigraphie | Scintigraphie aux diphosphonates | Amylose AL cardiaque | Protéine monoclonale associée |  | `7b3518a1bf` |
| 🟧 | Scintigraphie | Scintigraphie aux diphosphonates | Amylose cardiaque à transthyrétine | Fixation de grade 2 ou 3 | IMG-150 | `932cf71cca` |
| 🟧 | Scintigraphie | Scintigraphie aux diphosphonates | Amylose à transthyrétine | Fixation myocardique de grade 2 ou 3 | IMG-150 | `d3f73cd919` |
| 🟥 | Scintigraphie | Scintigraphie aux diphosphonates | Cardiomyopathie hypertrophique | Absence de fixation |  | `b39b52eb50` |
| 🟥 | Scintigraphie | Scintigraphie de perfusion myocardique | Atteinte de trois vaisseaux | Dilatation ischémique transitoire |  | `b163267bba` |
| 🟥 | Scintigraphie | Scintigraphie de perfusion myocardique | Maladie coronarienne | Déficit réversible |  | `017b9cc128` |
| 🟥 | Scintigraphie | Scintigraphie de perfusion myocardique | Syndrome coronarien chronique | Défect réversible |  | `e0515d66ec` |
| 🟥 | Scintigraphie | Scintigraphie de perfusion myocardique | Séquelle d'infarctus | Défect fixe |  | `fc10e5513f` |
| 🟥 | TEP-CT | PET cardiaque | Endocardite sur prothèse | Hyperfixation périprothétique |  | `50aba4bddd` |
| 🟥 | TEP-CT | PET cardiaque | Infection de stimulateur | Foyer sur la poche ou les sondes |  | `1618e6c5fd` |
| 🟥 | TEP-CT | PET cardiaque | Sarcoïdose cardiaque | Fixation en plages |  | `124a41c379` |
| 🟥 | TEP-CT | PET cardiaque | Syndrome coronarien chronique | Défect de perfusion réversible |  | `049e2a9fd7` |
| 🟥 | Échographie et Doppler | Échocardiographie de stress | Cardiopathie ischémique avec dysfonction | Myocarde viable à faible dose |  | `d1ac706ddf` |
| 🟥 | Échographie et Doppler | Échocardiographie de stress | Insuffisance cardiaque à FE préservée | Signes d'insuffisance diastolique d'effort |  | `c729b54b99` |
| 🟥 | Échographie et Doppler | Échocardiographie de stress | Maladie coronarienne | Anomalie de contraction à l'effort |  | `78e24c350f` |
| 🟥 | Échographie et Doppler | Échocardiographie de stress | Rétrécissement aortique à bas débit | Réserve contractile présente ou absente |  | `76cf01503a` |
| 🟥 | Échographie et Doppler | Échocardiographie de stress | Syndrome coronarien chronique | Trouble de cinétique induit |  | `6f91fe75eb` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Cardiopathie ischémique | Trouble de cinétique segmentaire |  | `c37eb27034` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Insuffisance cardiaque | FEVG abaissée ou dysfonction diastolique |  | `2126df447c` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Péricardite | Épanchement péricardique |  | `c7054a14bf` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Péricardite avec épanchement | Décollement péricardique |  | `a2ad38f7fe` |
| 🟧 | Échographie et Doppler | Échocardiographie transthoracique | Rétrécissement aortique | Valve calcifiée, vitesse ≥ 4 m/s | IMG-148 | `50320e7b3d` |
| 🟥 | Échographie et Doppler | Échocardiographie transthoracique | Tamponnade | Collapsus des cavités droites |  | `30f7a9990a` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Accident vasculaire cérébral cryptogénique | Foramen ovale perméable |  | `eb5a0d1be2` |
| 🟧 | Échographie et Doppler | Échocardiographie transœsophagienne | Endocardite infectieuse | Végétation ou abcès | IMG-145 | `9b99d8a2bc` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Endocardite sur prothèse | Désinsertion ou fuite paravalvulaire |  | `61f6e2fee4` |
| 🟥 | Échographie et Doppler | Échocardiographie transœsophagienne | Fibrillation auriculaire | Thrombus de l'auricule gauche |  | `077b515ea7` |

### 8.3 Diaphragme et muscles respiratoires (8)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Radiographie thoracique | Hernie diaphragmatique | Image digestive intrathoracique |  | `1db7749e80` |
| 🟥 | Radiographie | Radiographie thoracique | Paralysie diaphragmatique | Coupole surélevée |  | `6fcb61eb9c` |
| 🟥 | Radiographie | Radioscopie dynamique | Amyotrophie névralgique | Ascension paradoxale |  | `de45d71cce` |
| 🟥 | Radiographie | Radioscopie dynamique | Lésion du nerf phrénique | Ascension paradoxale |  | `d6743d7575` |
| 🟥 | Radiographie | Radioscopie dynamique | Éventration diaphragmatique | Excursion réduite |  | `f594f08e98` |
| 🟥 | Échographie et Doppler | Échographie diaphragmatique | Dysfonction diaphragmatique de réanimation | Épaississement réduit |  | `06baba5182` |
| 🟥 | Échographie et Doppler | Échographie diaphragmatique | Paralysie ancienne | Muscle aminci et hyperéchogène |  | `3ad0a5ebfd` |
| 🟥 | Échographie et Doppler | Échographie diaphragmatique | Paralysie phrénique postopératoire | Mouvement paradoxal |  | `cbf13dbd43` |

### 8.4 Médiastin (13)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM médiastinale | Hyperplasie thymique | Chute du signal en opposition de phase |  | `043fb40f26` |
| 🟥 | IRM | IRM médiastinale | Kyste thymique | Hypersignal T2 non rehaussé |  | `3a9e905fe1` |
| 🟥 | IRM | IRM médiastinale | Neurofibrome en sablier | Extension dans un foramen |  | `5d994f6e61` |
| 🟥 | IRM | IRM médiastinale | Thymome | Masse solide rehaussée |  | `aa9bd42570` |
| 🟧 | Scanner | CT thoracique injecté | Cancer bronchique N2 | Ganglion médiastinal élargi | IMG-111 | `0f5b4d1f0c` |
| 🟥 | Scanner | CT thoracique injecté | Kyste bronchogénique | Lésion de densité liquide |  | `4fb8d7b0d6` |
| 🟥 | Scanner | CT thoracique injecté | Lymphome médiastinal | Masse antérieure avec adénopathies |  | `82388dc36a` |
| 🟥 | Scanner | CT thoracique injecté | Sarcoïdose | Adénopathies hilaires bilatérales |  | `68123c45c0` |
| 🟥 | Scanner | CT thoracique injecté | Schwannome | Masse paravertébrale |  | `8f18e57c5a` |
| 🟥 | Scanner | CT thoracique injecté | Tératome médiastinal | Calcifications d'une masse |  | `3b92b33eef` |
| 🟥 | TEP-CT | PET-CT | Cancer bronchique N2 | Ganglion médiastinal fixant |  | `ae4b2c576d` |
| 🟧 | TEP-CT | PET-CT | Lymphome | Masses ganglionnaires très fixantes | IMG-324 | `c7d2f059eb` |
| 🟥 | TEP-CT | PET-CT | Sarcoïdose | Fixation hilaire symétrique |  | `787cbc7f25` |

### 8.5 Paroi thoracique et côtes (11)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Radiographie du gril costal | Métastase costale | Lyse costale |  | `1e85f04696` |
| 🟥 | Scanner | CT thoracique | Hémothorax traumatique | Épanchement dense |  | `1b73efe8c4` |
| 🟥 | Scanner | CT thoracique | Métastase costale | Lésion lytique |  | `179918e027` |
| 🟥 | Scanner | CT thoracique | Volet costal | Fractures étagées multiples |  | `c16c6a2c24` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Fracture de fatigue costale | Foyer costal isolé |  | `1bf08206ff` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Fractures costales | Foyers costaux alignés |  | `b84515b5b9` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Fractures costales traumatiques | Foyers alignés sur des côtes voisines |  | `a9bebd5f26` |
| 🟥 | Échographie et Doppler | Échographie | Fracture costale | Irrégularité corticale |  | `71bdd277a7` |
| 🟥 | Échographie et Doppler | Échographie | Fracture costale non déplacée | Irrégularité corticale |  | `2782c9bdb1` |
| 🟥 | Échographie et Doppler | Échographie | Fracture du cartilage costal | Interruption chondrale |  | `ab35db99e8` |
| 🟥 | Échographie et Doppler | Échographie | Syndrome de Tietze | Tuméfaction chondrocostale |  | `f4747582c3` |

### 8.6 Plèvre (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Radiographie thoracique | Exposition à l'amiante | Plaques pleurales calcifiées |  | `343a87873b` |
| 🟥 | Radiographie | Radiographie thoracique | Hydropneumothorax | Niveau hydroaérique pleural |  | `2f2c6f1840` |
| 🟥 | Radiographie | Radiographie thoracique | Pleurésie | Épanchement pleural visible |  | `538c6fe982` |
| 🟧 | Scanner | CT thoracique injecté | Exposition à l'amiante | Plaques pleurales calcifiées | IMG-137 | `61827191eb` |
| 🟥 | Scanner | CT thoracique injecté | Métastases pleurales | Nodules pleuraux |  | `8074d8b001` |
| 🟥 | TEP-CT | PET-CT | Mésothéliome pleural | Hyperfixation pleurale |  | `5a23ab9627` |
| 🟥 | TEP-CT | PET-CT | Métastases pleurales | Foyers pleuraux multiples |  | `c8471d740f` |
| 🟥 | TEP-CT | PET-CT | Pleurodèse au talc | Fixation inflammatoire durable |  | `955510ed45` |
| 🟥 | Échographie et Doppler | Échographie pleurale | Empyème | Épanchement cloisonné |  | `f01891d896` |
| 🟥 | Échographie et Doppler | Échographie pleurale | Pneumothorax | Point poumon |  | `6e84e6441a` |
| 🟥 | Échographie et Doppler | Échographie pleurale | Épanchement parapneumonique compliqué | Cloisons dans l'épanchement |  | `569012bd36` |
| 🟥 | Échographie et Doppler | Échographie pleurale | Épanchement pleural malin | Épaississement pleural nodulaire |  | `9464bb8200` |

### 8.7 Poumons et voies aériennes (21)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Radiographie | Radiographie thoracique | Cancer bronchique | Nodule ou masse |  | `9bde3f466f` |
| 🟥 | Scanner | CT thoracique basse dose | Adénocarcinome peu invasif | Verre dépoli persistant |  | `e3ff090e35` |
| 🟧 | Scanner | CT thoracique basse dose | Cancer bronchique précoce | Nodule solide qui grossit | IMG-112 | `6334c7018d` |
| 🟧 | Scanner | CT thoracique basse dose | Nodule inflammatoire | Régression au contrôle | IMG-110 | `1bb5205192` |
| 🟧 | Scanner | CT thoracique haute résolution | Fibrose pulmonaire idiopathique | Aspect de PIC typique | IMG-115 | `22fe053dfc` |
| 🟧 | Scanner | CT thoracique haute résolution | Pneumopathie d'hypersensibilité | Mosaïque avec piégeage expiratoire | IMG-120 | `83c3f5b377` |
| 🟧 | Scanner | CT thoracique haute résolution | Pneumopathie interstitielle non spécifique d'une connectivite | Verre dépoli et réticulations basales | IMG-119 | `a300c88859` |
| 🟥 | Scanner | CT thoracique haute résolution | Sarcoïdose | Micronodules périlymphatiques |  | `95d174b277` |
| 🟧 | Scanner | CT thoracique natif | Bronchectasies | Bronche plus large que l'artère | IMG-117 | `ee6bbe84ef` |
| 🟥 | Scanner | CT thoracique natif | Bronchopneumopathie chronique obstructive avec emphysème | Zones hypodenses sans paroi |  | `0d98b6fb63` |
| 🟧 | Scanner | CT thoracique natif | Cancer bronchique | Masse à contours spiculés | IMG-111 | `39c4ce026f` |
| 🟥 | Scanner | CT thoracique natif | Tuberculose pulmonaire | Nodules et cavité apicale |  | `d6cd49c43e` |
| 🟥 | Scintigraphie | Scintigraphie de ventilation-perfusion | Bronchopneumopathie chronique obstructive ou pneumonie | Défauts concordants |  | `ce3b743da2` |
| 🟥 | Scintigraphie | Scintigraphie de ventilation-perfusion | Embolie pulmonaire | Défauts de perfusion discordants |  | `3fe2f9c3eb` |
| 🟥 | TEP-CT | PET-CT | Cancer bronchique non à petites cellules | Nodule et ganglions fixants |  | `d9a3c256c4` |
| 🟥 | TEP-CT | PET-CT | Sarcoïdose | Ganglions hilaires symétriques fixants |  | `a61cd577c0` |
| 🟥 | TEP-CT | PET-CT | Tuberculose | Fixation inflammatoire |  | `f17bbef381` |
| 🟥 | Échographie et Doppler | Échographie pulmonaire | Pneumonie | Condensation avec bronchogramme mobile |  | `0ff846a957` |
| 🟥 | Échographie et Doppler | Échographie pulmonaire | Pneumothorax | Point poumon |  | `065b9d960d` |
| 🟥 | Échographie et Doppler | Échographie pulmonaire | Épanchement pleural | Collection anéchogène déclive |  | `7790c52414` |
| 🟥 | Échographie et Doppler | Échographie pulmonaire | Œdème pulmonaire cardiogénique | Lignes B bilatérales diffuses |  | `7f160dc82a` |

### 8.8 Seins (17)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM mammaire | Cancer du sein | Prise de contraste suspecte |  | `4241c9a0e1` |
| 🟥 | IRM | IRM mammaire | Carcinome canalaire in situ | Rehaussement segmentaire |  | `26342314c8` |
| 🟥 | IRM | IRM mammaire | Carcinome invasif | Masse rehaussée avec lavage |  | `1f22105841` |
| 🟥 | IRM | IRM mammaire | Rupture d'implant | Lignes sinueuses intracapsulaires |  | `cba08263c9` |
| 🟥 | Mammographie | Mammographie | Carcinome canalaire in situ | Microcalcifications linéaires |  | `0a6567c234` |
| 🟥 | Mammographie | Mammographie | Carcinome canalaire invasif | Masse spiculée |  | `f311765da7` |
| 🟥 | Mammographie | Mammographie | Carcinome lobulaire invasif | Distorsion architecturale |  | `e0a31ed45d` |
| 🟥 | Mammographie | Mammographie | Fibroadénome | Masse ovale circonscrite |  | `df180d1744` |
| 🟥 | Mammographie | Tomosynthèse | Carcinome canalaire invasif | Masse spiculée |  | `ec3ed29c72` |
| 🟥 | Mammographie | Tomosynthèse | Carcinome lobulaire invasif | Distorsion architecturale |  | `ad3d999291` |
| 🟥 | Mammographie | Tomosynthèse | Cicatrice radiaire | Distorsion à centre clair |  | `33ccada4f8` |
| 🟥 | TEP-CT | PET-CT | Atteinte mammaire interne | Ganglion mammaire interne fixant |  | `e6ad48b091` |
| 🟥 | TEP-CT | PET-CT | Cancer du sein métastatique | Foyers osseux multiples |  | `6b03d5b686` |
| 🟥 | Échographie et Doppler | Échographie mammaire | Carcinome invasif | Masse irrégulière non parallèle |  | `1e4936a348` |
| 🟥 | Échographie et Doppler | Échographie mammaire | Fibroadénome | Masse ovale parallèle |  | `d78e2899d8` |
| 🟧 | Échographie et Doppler | Échographie mammaire | Kyste mammaire | Kyste simple anéchogène | IMG-162 | `0b57931d8f` |
| 🟥 | Échographie et Doppler | Échographie mammaire | Métastase axillaire | Cortex ganglionnaire épaissi |  | `9f24eab03a` |

### 8.9 Œsophage (12)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟧 | Radiographie | Transit œsophagien baryté | Achalasie | Image en bec d'oiseau | IMG-210 | `d1504217fb` |
| 🟥 | Radiographie | Transit œsophagien baryté | Cancer de l'œsophage | Sténose irrégulière à épaulement |  | `dda7830fec` |
| 🟥 | Radiographie | Transit œsophagien baryté | Diverticule de Zenker | Poche pharyngo-œsophagienne |  | `aceee42a3b` |
| 🟥 | Radiographie | Transit œsophagien baryté | Spasme œsophagien distal | Aspect en tire-bouchon |  | `7bf57d6edc` |
| 🟥 | Radiographie | Transit œsophagien baryté | Sténose cancéreuse | Dilatation œsophagienne |  | `ea13f1fcc2` |
| 🟥 | Scanner | CT thoraco-abdominal | Cancer de l'œsophage | Métastase à distance |  | `e9fefb79b7` |
| 🟧 | Scanner | CT thoraco-abdominal | Cancer de l'œsophage localisé | Épaississement pariétal asymétrique | IMG-198 | `11f505eedf` |
| 🟥 | Scanner | CT thoraco-abdominal | Cancer de l'œsophage métastatique | Métastases hépatiques |  | `7a36fe2aae` |
| 🟧 | Scanner | CT thoraco-abdominal | Syndrome de Boerhaave | Air médiastinal et épanchement | IMG-140 | `f58e49fe7f` |
| 🟥 | TEP-CT | PET-CT | Cancer de l'œsophage | Foyer distant fixant le FDG |  | `e446f87ba7` |
| 🟥 | TEP-CT | PET-CT | Cancer de l'œsophage métastatique | Foyer à distance |  | `054acc8312` |
| 🟥 | TEP-CT | PET-CT | Œsophagite radique | Fixation inflammatoire diffuse |  | `5cf86ec897` |

<a id="9"></a>
## 9. Tête et encéphale

### 9.1 Articulation temporo-mandibulaire et dents (9)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM des ATM | Arthrite de l'ATM | Épanchement articulaire |  | `697688ebd7` |
| 🟥 | IRM | IRM des ATM | Déplacement discal avec réduction | Disque déplacé qui se replace |  | `199dea7697` |
| 🟥 | IRM | IRM des ATM | Déplacement discal sans réduction | Disque déplacé qui reste en avant |  | `121558450a` |
| 🟥 | Radiographie | Orthopantomogramme | Arthrose de l'ATM | Condyle aplati ou asymétrique |  | `5c71966d62` |
| 🟥 | Radiographie | Orthopantomogramme | Fracture de la mandibule | Trait clair de la mandibule |  | `eda3afc88b` |
| 🟥 | Radiographie | Orthopantomogramme | Granulome apical | Clarté au bout d'une racine |  | `e7078f6742` |
| 🟥 | Scanner | Cone beam CT dentaire | Ankylose de l'ATM | Fusion osseuse de l'articulation |  | `ccc24b3ed9` |
| 🟥 | Scanner | Cone beam CT dentaire | Arthrite inflammatoire de l'ATM | Érosion corticale du condyle |  | `98627873f1` |
| 🟥 | Scanner | Cone beam CT dentaire | Arthrose de l'ATM | Ostéophyte du condyle |  | `ed962a3eac` |

### 9.2 Cavité buccale et glandes salivaires (25)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | Sialo-IRM | Lithiase salivaire | Calcul intracanalaire |  | `505ec1aaff` |
| 🟥 | IRM | Sialo-IRM | Sialadénite chronique | Canal dilaté en amont |  | `8e239b3313` |
| 🟥 | IRM | Sialo-IRM | Sialodochite sténosante | Sténose canalaire |  | `c9d13cea51` |
| 🟥 | IRM | Sialo-IRM | Sténose du canal de Sténon | Sténose canalaire sans calcul |  | `a796ae180d` |
| 🟥 | IRM | Sialo-IRM | Syndrome de Sjögren | Dilatation canalaire en chapelet |  | `7c404ddcb6` |
| 🟥 | Radiographie | Orthopantomogramme | Abcès apical | Lacune périapicale |  | `32ff74dbde` |
| 🟥 | Radiographie | Orthopantomogramme | Arthropathie temporo-mandibulaire | Asymétrie condylienne |  | `05786f58c7` |
| 🟥 | Radiographie | Orthopantomogramme | Fracture de la mandibule | Trait clair de la mandibule |  | `dff2889c66` |
| 🟥 | Radiographie | Orthopantomogramme | Granulome apical | Clarté au bout d'une racine |  | `18b7ebfca0` |
| 🟥 | Radiographie | Orthopantomogramme | Kyste radiculaire | Clarté arrondie bien limitée |  | `eaf12e1cf5` |
| 🟥 | Radiographie | Orthopantomogramme | Parodontite | Perte osseuse alvéolaire |  | `07653e4baa` |
| 🟥 | Scanner | CT cervicofacial | Abcès d'origine dentaire | Collection à paroi rehaussée |  | `b413bf3978` |
| 🟥 | Scanner | CT cervicofacial | Angine de Ludwig | Infiltration diffuse sans collection |  | `bab37b18af` |
| 🟥 | Scanner | CT cervicofacial | Médiastinite descendante | Extension au médiastin supérieur |  | `d84221ba64` |
| 🟥 | Scintigraphie | Scintigraphie salivaire | Obstruction canalaire | Captation normale sans excrétion |  | `7d0575e249` |
| 🟥 | Scintigraphie | Scintigraphie salivaire | Sialadénite après iode radioactif | Fraction d'excrétion abaissée |  | `90cc8053c1` |
| 🟥 | Scintigraphie | Scintigraphie salivaire | Sialadénite obstructive | Rétention du traceur |  | `f9cddc8946` |
| 🟥 | Scintigraphie | Scintigraphie salivaire | Sialadénite radique | Fraction d'excrétion abaissée |  | `f6f9900fb6` |
| 🟥 | Scintigraphie | Scintigraphie salivaire | Syndrome de Sjögren | Captation diminuée |  | `6e17a7f8f2` |
| 🟧 | Échographie et Doppler | Échographie des glandes salivaires | Adénome pléomorphe | Nodule intraglandulaire | IMG-072 | `94c2374f99` |
| 🟧 | Échographie et Doppler | Échographie des glandes salivaires | Lithiase salivaire | Calcul intracanalaire | IMG-073 | `cf7dabce90` |
| 🟧 | Échographie et Doppler | Échographie des glandes salivaires | Lithiase sous-mandibulaire | Image hyperéchogène avec ombre | IMG-073 | `266d750bee` |
| 🟥 | Échographie et Doppler | Échographie des glandes salivaires | Sialadénite obstructive | Dilatation canalaire |  | `6c61d7f99b` |
| 🟥 | Échographie et Doppler | Échographie des glandes salivaires | Syndrome de Sjögren | Parenchyme hétérogène de grade 2 ou plus |  | `0226b9b803` |
| 🟧 | Échographie et Doppler | Échographie des glandes salivaires | Tumeur des glandes salivaires | Hypoéchogénicité focale | IMG-072 | `376c783541` |

### 9.3 Encéphale (73)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | Angiographie | Artériographie cérébrale | Anévrisme intracrânien | Anévrisme |  | `b922f289f2` |
| 🟥 | Angiographie | Artériographie cérébrale | Hémorragie sous-arachnoïdienne anévrismale | Anévrisme |  | `3fedb95f1c` |
| 🟥 | Angiographie | Artériographie cérébrale | Malformation artério-veineuse | Shunt artério-veineux |  | `52680e7243` |
| 🟥 | Angiographie | Artériographie cérébrale | Malformation artérioveineuse | Fistule artérioveineuse |  | `5820d81ce7` |
| 🟥 | Angiographie | Artériographie cérébrale | Occlusion avant thrombectomie | Arrêt net du produit de contraste dans l'artère occluse |  | `cb57abae98` |
| 🟥 | Angiographie | Artériographie cérébrale | Vasospasme après hémorragie sous-arachnoïdienne | Vasospasme |  | `99479367de` |
| 🟥 | IRM | Angio-IRM | Accident ischémique transitoire d'origine athéromateuse | Sténose > 50 % |  | `88a2da5778` |
| 🟥 | IRM | Angio-IRM | Anévrisme intracrânien | Dilatation focale artérielle |  | `9b8934b6c4` |
| 🟥 | IRM | Angio-IRM | Anévrisme non rompu | Anévrisme visible |  | `060dd2035e` |
| 🟥 | IRM | Angio-IRM | Sténose artérielle intracrânienne | Sténose > 50 % |  | `27aaabaca4` |
| 🟥 | IRM | Angio-IRM | Sténose athéromateuse intracrânienne | Sténose > 50 % |  | `db0e04ff7b` |
| 🟥 | IRM | IRM cérébrale | Accident vasculaire cérébral du réveil | Discordance diffusion-FLAIR |  | `b39bcfcd19` |
| 🟥 | IRM | IRM cérébrale | Accident vasculaire cérébral ischémique | Restriction de diffusion |  | `bd258fd2dd` |
| 🟥 | IRM | IRM cérébrale | Maladie d'Alzheimer | Atrophie corticale ou hippocampique |  | `a9ed2217ad` |
| 🟧 | IRM | IRM cérébrale | Maladie des petits vaisseaux cérébraux | Hypersignal T2/FLAIR de la substance blanche | IMG-006 | `f808f18215` |
| 🟧 | IRM | IRM cérébrale | Sclérose en plaques | Hypersignal T2/FLAIR de la substance blanche | IMG-032 | `df49438918` |
| 🟥 | IRM | IRM fonctionnelle | Gliome en zone éloquente | Aire du langage contre la tumeur |  | `6769647a4e` |
| 🟥 | IRM | IRM fonctionnelle | Gliome péri-rolandique | Aire motrice déplacée |  | `63b8f5ebed` |
| 🟥 | IRM | IRM fonctionnelle | Tumeur cérébrale | Déplacement des aires fonctionnelles |  | `994a3abc87` |
| 🟥 | IRM | IRM fonctionnelle | Tumeur proche des aires motrices | Aire motrice déplacée |  | `9452046bf7` |
| 🟥 | IRM | Spectroscopie IRM | Abcès cérébral | Pic de lactate |  | `3605f3f9b6` |
| 🟥 | IRM | Spectroscopie IRM | Gliome | Élévation de la choline |  | `196baba8e5` |
| 🟥 | IRM | Spectroscopie IRM | Gliome de haut grade | Rapport Cho/NAA augmenté |  | `e6c37eac05` |
| 🟥 | IRM | Spectroscopie IRM | Radionécrose | Pic de lactate ou de lipides |  | `01efcdeb96` |
| 🟧 | Scanner | Angio-CT des vaisseaux intracrâniens | Accident vasculaire cérébral ischémique avec occlusion proximale | Occlusion d'un gros vaisseau | IMG-079 | `3cf198193e` |
| 🟧 | Scanner | Angio-CT des vaisseaux intracrâniens | Anévrisme intracrânien | Anévrisme | IMG-078 | `65d013e58b` |
| 🟥 | Scanner | Angio-CT des vaisseaux intracrâniens | Anévrisme rompu | Anévrisme intracrânien |  | `35755322bd` |
| 🟥 | Scanner | Angio-CT des vaisseaux intracrâniens | Hémorragie sous-arachnoïdienne anévrismale | Anévrisme intracrânien |  | `7593bd5dd0` |
| 🟥 | Scanner | Angio-CT des vaisseaux intracrâniens | Malformation artérioveineuse | Malformation vasculaire |  | `6736796795` |
| 🟧 | Scanner | Angio-CT des vaisseaux intracrâniens | Occlusion d'une artère cérébrale | Occlusion artérielle | IMG-079 | `245b6c61e1` |
| 🟥 | Scanner | Angio-CT des vaisseaux intracrâniens | Sténose intracrânienne athéromateuse | Sténose artérielle |  | `02cb379405` |
| 🟥 | Scanner | CT cérébral injecté | Abcès cérébral | Rehaussement pathologique |  | `d5d2ec9580` |
| 🟥 | Scanner | CT cérébral injecté | Abcès ou tumeur cérébrale | Prise de contraste parenchymateuse |  | `25966ee52e` |
| 🟥 | Scanner | CT cérébral injecté | Méningite | Prise de contraste méningée |  | `9084e3a6d9` |
| 🟥 | Scanner | CT cérébral injecté | Thrombose veineuse cérébrale | Défaut de remplissage d'un sinus veineux |  | `f484ef9727` |
| 🟥 | Scanner | CT cérébral injecté | Tumeur cérébrale | Rehaussement pathologique |  | `ce6ed2dfe4` |
| 🟥 | Scanner | CT cérébral natif | Hydrocéphalie | Dilatation ventriculaire |  | `a83f6ea351` |
| 🟧 | Scanner | CT cérébral natif | Hématome intracérébral | Hyperdensité spontanée | IMG-002 | `9df2f9ac8e` |
| 🟧 | Scanner | CT cérébral natif | Hématome sous-dural | Effet de masse | IMG-025 | `be9ded9467` |
| 🟧 | Scanner | CT cérébral natif | Hémorragie intracérébrale | Hyperdensité spontanée intracrânienne | IMG-002 | `2c71d00da6` |
| 🟧 | Scanner | CT cérébral natif | Hémorragie sous-arachnoïdienne | Sang dans les espaces sous-arachnoïdiens | IMG-003 | `f3caaa5706` |
| 🟧 | Scanner | CT cérébral natif | Infarctus cérébral ischémique | Hypodensité parenchymateuse | IMG-001 | `c70b991653` |
| 🟥 | Scanner | CT de perfusion | Accident vasculaire cérébral en fenêtre tardive | Cœur ischémique < 70 ml et discordance ≥ 1,8 |  | `ec3cd13e43` |
| 🟥 | Scanner | CT de perfusion | Accident vasculaire cérébral ischémique | Discordance ≥ 1,8 |  | `72ca73de5e` |
| 🟥 | Scanner | CT de perfusion | Accident vasculaire cérébral à début inconnu | Cœur ischémique < 30 ml |  | `39233e6e96` |
| 🟥 | Scanner | CT de perfusion | Infarctus cérébral aigu | Réduction du débit sanguin cérébral |  | `9fd06f6ccb` |
| 🟥 | Scanner | CT de perfusion | Occlusion proximale tardive | Cœur ischémique < 70 ml et discordance ≥ 1,8 |  | `a4db7f21e2` |
| 🟥 | Scintigraphie | DaTSCAN | Démence à corps de Lewy | Fixation putaminale réduite |  | `6f01e6065c` |
| 🟥 | Scintigraphie | DaTSCAN | Tremblement essentiel | Fixation striatale normale |  | `8aa558248d` |
| 🟥 | Scintigraphie | SPECT de perfusion cérébrale | Démence neurodégénérative | Hypoperfusion régionale |  | `e711960dee` |
| 🟥 | Scintigraphie | SPECT de perfusion cérébrale | Infarctus cérébral ancien | Hypoperfusion focale |  | `6e7d90b9b3` |
| 🟥 | Scintigraphie | SPECT de perfusion cérébrale | Épilepsie focale | Hyperperfusion ictale focale |  | `81c667435f` |
| 🟥 | Scintigraphie | SPECT de perfusion cérébrale | Épilepsie focale pharmacorésistante | Foyer hyperperfusé ictal |  | `aeb9bed1a0` |
| 🟥 | Scintigraphie | SPECT de perfusion cérébrale | Épilepsie temporale | Foyer hyperperfusé ictal |  | `2dd49e0401` |
| 🟥 | TEP-CT | PET amyloïde et PET tau | Angiopathie amyloïde | Fixation corticale amyloïde |  | `3b3c1213e5` |
| 🟥 | TEP-CT | PET amyloïde et PET tau | Démence non amyloïde | PET amyloïde négatif |  | `572cc3e643` |
| 🟥 | TEP-CT | PET amyloïde et PET tau | Maladie d'Alzheimer | Fixation du tau en région temporale médiane |  | `9bec2c993d` |
| 🟥 | TEP-CT | PET-FDG cérébral | Démence fronto-temporale | Hypométabolisme frontal ou temporal antérieur |  | `b04470625c` |
| 🟥 | TEP-CT | PET-FDG cérébral | Démence frontotemporale | Hypométabolisme régional |  | `dc5c859b7a` |
| 🟥 | TEP-CT | PET-FDG cérébral | Démence à corps de Lewy | Hypométabolisme régional |  | `4abde5cdb6` |
| 🟥 | TEP-CT | PET-FDG cérébral | Maladie d'Alzheimer | Hypométabolisme cortical pariétotemporal postérieur |  | `5f9e4df577` |
| 🟥 | Échographie et Doppler | Doppler transcrânien | Drépanocytose | Vitesses élevées |  | `aab5930864` |
| 🟥 | Échographie et Doppler | Doppler transcrânien | Hémorragie sous-arachnoïdienne | Vitesse ACM > 200 cm/s |  | `d1a717eba8` |
| 🟥 | Échographie et Doppler | Doppler transcrânien | Ischémie cérébrale retardée | Vitesse ACM > 200 cm/s |  | `f1a55cfc07` |
| 🟥 | Échographie et Doppler | Doppler transcrânien | Sténose de l'artère cérébrale moyenne | Vitesses élevées |  | `0f7d6e5350` |
| 🟥 | Échographie et Doppler | Doppler transcrânien | Vasospasme après hémorragie méningée | Vitesse ACM > 200 cm/s |  | `b218d96f21` |
| 🟥 | Échographie et Doppler | Doppler transcrânien | Vasospasme modéré | Vitesse ACM 120 à 200 cm/s |  | `94303b55bf` |
| 🟥 | Échographie et Doppler | Échographie transfontanellaire | Hydrocéphalie | Dilatation ventriculaire |  | `bf58a5c07b` |
| 🟥 | Échographie et Doppler | Échographie transfontanellaire | Hydrocéphalie post-hémorragique | Dilatation ventriculaire |  | `1d406d8391` |
| 🟧 | Échographie et Doppler | Échographie transfontanellaire | Hémorragie de la matrice germinale | Hyperéchogénicité germinale | IMG-031 | `4ec84ed9da` |
| 🟧 | Échographie et Doppler | Échographie transfontanellaire | Hémorragie intraventriculaire | Hyperéchogénicité germinale | IMG-031 | `bdb4a545b8` |
| 🟧 | Échographie et Doppler | Échographie transfontanellaire | Hémorragie intraventriculaire du prématuré | Hémorragie intraventriculaire | IMG-031 | `55ed26a3d7` |
| 🟥 | Échographie et Doppler | Échographie transfontanellaire | Leucomalacie périventriculaire | Leucomalacie périventriculaire |  | `02183b324c` |

### 9.4 Hypophyse et hypothalamus (4)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM hypophysaire dynamique | Macroadénome hypophysaire compressif | Macroadénome hypophysaire |  | `9fe5c70839` |
| 🟥 | IRM | IRM hypophysaire dynamique | Macroadénome non sécrétant | Lésion ≥ 10 mm |  | `8f1ea580fa` |
| 🟥 | IRM | IRM hypophysaire dynamique | Microadénome hypophysaire | Zone hypo-intense après injection |  | `ec49c32d24` |
| 🟧 | IRM | IRM hypophysaire dynamique | Prolactinome | Lésion < 10 mm | IMG-042 | `cdbf89bd32` |

### 9.5 Méninges et LCR (8)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM cérébrale et médullaire avec gadolinium | Carcinose leptoméningée | Prise de contraste leptoméningée |  | `dbb837f0b3` |
| 🟥 | IRM | IRM cérébrale et médullaire avec gadolinium | Hypotension intracrânienne | Rehaussement pachyméningé diffus |  | `b38ccb6856` |
| 🟥 | IRM | IRM cérébrale et médullaire avec gadolinium | Hypotension intracrânienne spontanée | Rehaussement pachyméningé lisse |  | `de559254d0` |
| 🟥 | IRM | IRM cérébrale et médullaire avec gadolinium | Méningite carcinomateuse | Rehaussement leptoméningé linéaire |  | `950e2b3824` |
| 🟥 | IRM | IRM cérébrale et médullaire avec gadolinium | Métastase leptoméningée nodulaire | Nodule leptoméningé rehaussé |  | `1bae41f7ef` |
| 🟥 | IRM | IRM cérébrale et médullaire avec gadolinium | Sclérose en plaques | Hypersignal T2 de la moelle |  | `16dd2598ab` |
| 🟥 | Scanner | Cisternographie | Hypotension intracrânienne spontanée | Traceur hors des espaces du LCR |  | `beb47f732d` |
| 🟥 | Scanner | Cisternographie | Rhinorrhée de liquide céphalorachidien | Traceur dans les tampons nasaux |  | `6ba0188f3e` |

### 9.6 Nerfs crâniens (6)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM cérébrale avec coupes fines du tronc et… | Accident vasculaire cérébral du tronc cérébral | Infarctus du tronc cérébral |  | `ad1d3d3b11` |
| 🟥 | IRM | IRM cérébrale avec coupes fines du tronc et… | Schwannome du nerf facial | Masse de l'angle pontocérébelleux |  | `01ce41a29d` |
| 🟥 | IRM | IRM cérébrale avec coupes fines du tronc et… | Tumeur de la parotide | Lésion parotidienne |  | `5ab159598d` |
| 🟧 | Scanner | CT de la base du crâne | Cholestéatome | Érosion du canal facial | IMG-056 | `1df6ad1a90` |
| 🟧 | Scanner | CT de la base du crâne | Fracture du rocher | Fracture du canal facial | IMG-059 | `d312571c4c` |
| 🟥 | Scanner | CT de la base du crâne | Schwannome du nerf facial | Foramen élargi |  | `8c23ad5c10` |

### 9.7 Nez, sinus et cavum (11)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM des sinus et du cavum | Abcès orbitaire | Extension orbitaire ou endocrânienne |  | `5207294d46` |
| 🟥 | IRM | IRM des sinus et du cavum | Carcinome du nasopharynx | Masse tissulaire rehaussée |  | `77b0379f98` |
| 🟥 | IRM | IRM des sinus et du cavum | Carcinome nasopharyngé | Masse nasosinusienne ou nasopharyngée |  | `13c56e71f1` |
| 🟥 | IRM | IRM des sinus et du cavum | Extension tumorale vers la base du crâne | Extension intracrânienne ou orbitaire |  | `8dba2c0fcd` |
| 🟥 | IRM | IRM des sinus et du cavum | Mucormycose rhino-orbitaire | Perte de rehaussement muqueux |  | `c27b497a72` |
| 🟥 | IRM | IRM des sinus et du cavum | Sinusite fongique invasive | Perte de rehaussement muqueux |  | `a1834dff1d` |
| 🟥 | Scanner | CT des sinus | Carcinome sinusal | Érosion osseuse |  | `be2fab0f27` |
| 🟧 | Scanner | CT des sinus | Complication orbitaire de sinusite | Comblement avec atteinte orbitaire | IMG-053 | `8f0e8aedc3` |
| 🟥 | Scanner | CT des sinus | Polypose nasosinusienne | Opacité muqueuse ou comblement sinusal |  | `5a887767ba` |
| 🟧 | Scanner | CT des sinus | Rhinosinusite chronique | Comblement muqueux des sinus | IMG-054 | `6585bf4dc2` |
| 🟧 | Scanner | CT des sinus | Sinusite aiguë ou chronique | Opacité muqueuse ou comblement sinusal | IMG-054 | `690d871344` |

### 9.8 Oreille et équilibre (11)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM de l'oreille interne | Labyrinthite | Rehaussement de la périlymphe |  | `33a4e7d045` |
| 🟥 | IRM | IRM de l'oreille interne | Maladie de Ménière | Hydrops vestibulaire significatif |  | `09a91c44bc` |
| 🟥 | IRM | IRM de l'oreille interne | Névrite vestibulaire | Rehaussement de la périlymphe |  | `845e4efc70` |
| 🟥 | IRM | IRM des angles pontocérébelleux | Méningiome de l'angle | Masse de l'APC à base durale |  | `24d9c8496b` |
| 🟧 | IRM | IRM des angles pontocérébelleux | Neurinome de l'acoustique | Masse de l'angle pontocérébelleux | IMG-019 | `745c1b7288` |
| 🟧 | IRM | IRM des angles pontocérébelleux | Schwannome vestibulaire | Masse rehaussée du CAI | IMG-019 | `8864641c3e` |
| 🟧 | Scanner | CT des rochers | Cholestéatome | Érosion osseuse de l'osselet | IMG-056 | `2af9af5b93` |
| 🟧 | Scanner | CT des rochers | Fracture du rocher | Trait de fracture du rocher | IMG-059 | `26add03310` |
| 🟥 | Scanner | CT des rochers | Malformation de l'oreille | Anomalie de la capsule labyrinthique |  | `b18456c4ce` |
| 🟥 | Scanner | CT des rochers | Neurinome de l'acoustique | Élargissement du conduit auditif interne |  | `b4c6249e9b` |
| 🟥 | Scanner | CT des rochers | Schwannome vestibulaire | Élargissement du conduit auditif interne |  | `4047982581` |

### 9.9 Os du crâne et de la face (20)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | IRM de la base du crâne | Métastase du clivus | Anomalie de la moelle du clivus |  | `c977d32421` |
| 🟥 | IRM | IRM de la base du crâne | Ostéomyélite centrale de la base | Infiltration des tissus mous préclivaux |  | `076132f8ea` |
| 🟥 | IRM | IRM de la base du crâne | Otite externe nécrosante | Anomalie de la moelle du clivus |  | `25a8d975eb` |
| 🟥 | Radiographie | Radiographie du crâne | Corps étranger maxillofacial | Corps étranger radio-opaque |  | `701d1fa34b` |
| 🟥 | Radiographie | Radiographie du crâne | Craniosténose | Suture prématurément fermée |  | `57518dc76d` |
| 🟥 | Radiographie | Radiographie du crâne | Fracture de la voûte | Trait de fracture de la voûte |  | `76dbaf36ea` |
| 🟥 | Radiographie | Radiographie du crâne | Fracture du crâne | Fracture linéaire du crâne |  | `2d0705ef1a` |
| 🟥 | Radiographie | Radiographie du crâne | Maltraitance du nourrisson | Fractures multiples ou croisant les sutures |  | `c2f7b58603` |
| 🟥 | Scanner | CT 3D craniofacial | Craniosténose | Fermeture précoce d'une suture |  | `affe39044b` |
| 🟥 | Scanner | CT 3D craniofacial | Craniosynostose syndromique | Plusieurs sutures fermées |  | `161dd893b1` |
| 🟥 | Scanner | CT 3D craniofacial | Scaphocéphalie | Suture fermée prématurément |  | `371a2d77b3` |
| 🟥 | Scanner | CT 3D craniofacial | Syndrome craniofacial de type Crouzon | Dysmorphie faciale |  | `8d7d55b6e6` |
| 🟥 | Scanner | CT 3D craniofacial | Traumatisme crânien infligé | Fracture complexe croisant une suture |  | `b5f4fd3705` |
| 🟥 | Scanner | CT du massif facial | Fracture de Le Fort | Comminution d'un pilier |  | `d8ffbba401` |
| 🟥 | Scanner | CT du massif facial | Fracture de la mandibule | Trait de fracture déplacé |  | `c494363f3a` |
| 🟧 | Scanner | CT du massif facial | Fracture du plancher orbitaire | Fracture du massif facial | IMG-047 | `e7188d86fb` |
| 🟥 | Scanner | CT du massif facial | Fracture du zygoma | Trait de fracture |  | `ca34a59de1` |
| 🟥 | Scanner | CT du massif facial | Tumeur osseuse de la face | Lyse osseuse |  | `3dd4ea4852` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Dysplasie fibreuse | Fixation intense et homogène d'un os |  | `710bf39a67` |
| 🟥 | Scintigraphie | Scintigraphie osseuse | Maladie de Paget | Fixation intense et homogène d'un os |  | `aa1b198915` |

### 9.10 Œil et orbite (20)

| | Modalité | Examen | Pathologie | Signe attendu | Atlas | id |
|---|---|---|---|---|---|---|
| 🟥 | IRM | CT et IRM orbitaires | Abcès sous-périosté de l'orbite | Collection orbitaire |  | `8960736458` |
| 🟥 | IRM | CT et IRM orbitaires | Cellulite orbitaire | Collection orbitaire |  | `30688e8b96` |
| 🟥 | IRM | CT et IRM orbitaires | Corps étranger intraorbitaire | Corps étranger hyperdense |  | `9d6ba2558f` |
| 🟥 | IRM | CT et IRM orbitaires | Fracture du plancher de l'orbite | Fracture d'une paroi orbitaire |  | `37b69e5926` |
| 🟥 | IRM | CT et IRM orbitaires | Méningiome de l'orbite | Masse orbitaire |  | `410cebf8fd` |
| 🟧 | IRM | CT et IRM orbitaires | Névrite optique | Élargissement du nerf optique | IMG-050 | `f63bd3f341` |
| 🟥 | IRM | CT et IRM orbitaires | Orbitopathie de Basedow | Élargissement d'un muscle extraoculaire |  | `74c67f284e` |
| 🟥 | Scanner | CT et IRM orbitaires | Abcès sous-périosté de l'orbite | Collection orbitaire |  | `e763c3e076` |
| 🟥 | Scanner | CT et IRM orbitaires | Cellulite orbitaire | Collection orbitaire |  | `17b540c04e` |
| 🟥 | Scanner | CT et IRM orbitaires | Corps étranger intraorbitaire | Corps étranger hyperdense |  | `161677c908` |
| 🟥 | Scanner | CT et IRM orbitaires | Fracture du plancher de l'orbite | Fracture d'une paroi orbitaire |  | `7fe942c011` |
| 🟥 | Scanner | CT et IRM orbitaires | Méningiome de l'orbite | Masse orbitaire |  | `2ec274d37c` |
| 🟥 | Scanner | CT et IRM orbitaires | Névrite optique | Élargissement du nerf optique |  | `8406371508` |
| 🟥 | Scanner | CT et IRM orbitaires | Orbitopathie de Basedow | Élargissement d'un muscle extraoculaire |  | `bb2ac503a0` |
| 🟧 | Échographie et Doppler | Échographie oculaire | Décollement de la rétine | Décollement de la rétine | IMG-052 | `cd80efce41` |
| 🟧 | Échographie et Doppler | Échographie oculaire | Décollement de rétine | Membrane attachée à la papille | IMG-052 | `bc2da5186c` |
| 🟧 | Échographie et Doppler | Échographie oculaire | Décollement de rétine rhegmatogène | Membrane attachée à la papille | IMG-052 | `5cb19bea64` |
| 🟥 | Échographie et Doppler | Échographie oculaire | Hémorragie du vitré | Échos mobiles dans le vitré |  | `c57d748379` |
| 🟥 | Échographie et Doppler | Échographie oculaire | Mélanome choroïdien | Masse intraoculaire ou choroïdienne |  | `c413ea1d6a` |
| 🟥 | Échographie et Doppler | Échographie oculaire | Rétinopathie diabétique proliférante | Bande de traction vitréorétinienne |  | `4d6edfeb99` |
