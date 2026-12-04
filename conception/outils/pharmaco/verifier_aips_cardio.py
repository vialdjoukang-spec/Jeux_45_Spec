#!/usr/bin/env python3
"""Double contrôle des fiches molécules cardiovasculaires contre l'AIPS Swissmedic (0 token).

Pour chaque molécule de conception/donnees/pharmaco/cardiovasculaire/molecules.json, le script
télécharge l'information professionnelle (URL officielle files.refdata.ch, cache disque), puis vérifie :
1. que chaque « preuveAIPS » (posologie, adaptation, CI, EI, interactions) figure mot pour mot dans l'AIPS ;
2. que chaque nombre écrit dans une posologie ou une adaptation figure aussi dans l'AIPS.
Sortie 0 = tout est vert ; sortie 1 = écarts listés. Lancer : python3 conception/outils/pharmaco/verifier_aips_cardio.py
"""
import hashlib, html, json, os, pathlib, re, sys, unicodedata, urllib.request

R = pathlib.Path(__file__).resolve().parents[3]
CACHE = pathlib.Path(os.environ.get("AIPS_CACHE", "/tmp/cache_aips_cardio")); CACHE.mkdir(exist_ok=True)
M = json.load(open(R / "conception/donnees/pharmaco/cardiovasculaire/molecules.json"))["elements"]


def texte(url):
    k = CACHE / (hashlib.sha256(url.encode()).hexdigest()[:20] + ".html")
    if not k.exists():
        k.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "audit-AIPS/1.0"}), timeout=40).read())
    h = re.sub(r"(?is)<(script|style).*?</\1>", " ", k.read_text("utf-8", "replace"))
    return html.unescape(re.sub(r"<[^>]+>", " ", h))


def norm(s):
    return re.sub(r"\s+", "", unicodedata.normalize("NFC", s)).lower().replace("’", "'")


ecarts, n_ok, n_av = [], 0, 0
for m in M:
    if not m["sources"]:
        n_av += 1
        continue
    T = " ".join(texte(s["url"]) for s in m["sources"])
    Tn = norm(T)
    Tnum = re.sub(r"\s", "", T).replace(",", ".").replace("'", "").replace("’", "")
    champs = [("posologie", p) for p in m["posologie"]] + [("adaptation", v) for v in m["adaptation"].values()] + \
             [(c, x) for c in ("CI", "EI", "interactions") for x in m[c]]
    for c, x in champs:
        if not x.get("preuveAIPS") or norm(x["preuveAIPS"]) not in Tn:
            ecarts.append(f"{m['id']} · {c} · preuve absente : {x.get('preuveAIPS')}")
    for c, x in champs[:len(m["posologie"]) + len(m["adaptation"])]:
        for n in re.findall(r"\d+(?:[.,]\d+)?", x.get("dose") or x.get("texte", "")):
            if not re.search(r"(?<![\d])" + re.escape(n.replace(",", ".")) + r"(?![\d])", Tnum):
                ecarts.append(f"{m['id']} · {c} · nombre {n} absent de l'AIPS")
    n_ok += 1
print(f"Molécules contrôlées contre l'AIPS : {n_ok} ; à vérifier (pas d'AIPS lue) : {n_av}")
for e in ecarts:
    print("  ❌", e)
print("🟩 Double contrôle vert" if not ecarts else f"🟥 {len(ecarts)} écart(s)")
sys.exit(1 if ecarts else 0)
