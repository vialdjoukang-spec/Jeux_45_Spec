# Relais Gemini — un seul compte Google, deux producteurs (30.11.2026)

Google limite la **vitesse de dépense** du compte (HTTP 429 « spend-based rate limit »). Les deux producteurs se partagent donc la cadence :

| Producteur | Où | Parallélisme | Sur HTTP 429 |
|---|---|---|---|
| Cours SSP (`prod_api_gemini_parallel.py`) | PC de Vial | 2 ouvriers par défaut (avant : 6) | attente 1 → 2 → 4 → 8 → 8 min |
| Imagerie et lésions | GitHub Actions | 1 passe à la fois (file propre) | attente 1 → 2 → 4 → 8 → 8 min |
| Pharmacologie | GitHub Actions | 2 ouvriers (avant : 7) | idem ; un organe en échec est sauté puis repris à la passe suivante |

Plafond simultané : 5 appels au plus quand tout tourne, 3 la nuit (le PC ne relance rien seul).
Règle : aucune passe ne réessaie en rafale ; un échec ne détruit jamais ce qui est produit (reprise par fichier existant).
