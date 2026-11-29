#!/usr/bin/env python3
"""Vérification mécanique des candidats Wikimedia Commons (0 token).

Pour chaque titre « File:… » proposé, l'API Commons confirme que le fichier existe, lit sa licence, son auteur
et sa description dans extmetadata, rejette toute licence hors liste blanche (NC, ND, droits réservés, licence
absente), puis télécharge la vignette de 1024 px du meilleur candidat. Le jugement médical (bonne modalité,
bon plan, lésion visible) reste à Claude, qui ouvre chaque image avant de la valider.
"""
import html, json, os, re, time, urllib.parse, urllib.request
import cache_http as ch

API = "https://commons.wikimedia.org/w/api.php"
UA = "Jeux45Spec-pipeline/1.0 (https://github.com/vialdjoukang-spec/Jeux_45_Spec)"
BLANCHE = re.compile(r"^(cc0|public domain|pd\b|pd-|cc[- ]by(-sa)?[- ]?\d)", re.I)
NOIRE = re.compile(r"\b(nc|nd)\b|non-?commercial|no-?deriv", re.I)


def _get(params):
    params = dict(params, format="json", formatversion="2")
    url = API + "?" + urllib.parse.urlencode(params)
    ttl = ch.JOUR if params.get("list") == "search" else 7 * ch.JOUR  # recherche : 1 jour ; métadonnées : 7 jours
    for essai in range(4):
        try:
            return json.loads(ch.get(url, ttl, UA))
        except Exception as e:  # 429 ou réseau : pause croissante, puis abandon propre
            time.sleep(5 * (essai + 1))
            err = e
    raise RuntimeError(f"API Commons injoignable : {err}")


def _texte(meta, cle):
    v = (meta.get(cle) or {}).get("value") or ""
    return html.unescape(re.sub(r"<[^>]+>", "", str(v))).strip()


def infos(titres):
    """Renvoie {titre: fiche} pour une liste de titres File:… (50 au plus par requête)."""
    out = {}
    for i in range(0, len(titres), 50):
        bloc = titres[i:i + 50]
        rep = _get({"action": "query", "titles": "|".join(bloc), "prop": "imageinfo",
                    "iiprop": "url|extmetadata|size|mime", "iiurlwidth": "1024"})
        for p in rep.get("query", {}).get("pages", []):
            t = p.get("title")
            if p.get("missing") or not p.get("imageinfo"):
                out[t] = {"existe": False}
                continue
            ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
            lic = _texte(m, "LicenseShortName")
            ok = bool(lic) and bool(BLANCHE.search(lic)) and not NOIRE.search(lic)
            out[t] = {"existe": True, "licence": lic, "licence_ok": ok, "licence_url": _texte(m, "LicenseUrl"),
                      "auteur": _texte(m, "Artist")[:200], "description": _texte(m, "ImageDescription")[:600],
                      "categories": _texte(m, "Categories")[:400], "mime": ii.get("mime"),
                      "largeur": ii.get("width"), "hauteur": ii.get("height"),
                      "page": ii.get("descriptionurl"), "vignette": ii.get("thumburl") or ii.get("url")}
        time.sleep(0.2)
    return out


def chercher(requete, n=5):
    """Recherche plein texte dans l'espace File: de Commons ; renvoie des titres."""
    rep = _get({"action": "query", "list": "search", "srnamespace": "6", "srsearch": requete + " filetype:bitmap", "srlimit": str(n)})
    time.sleep(1)
    return [s["title"] for s in rep.get("query", {}).get("search", [])]


def telecharger(url, chemin):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    miss = ch.STATS["miss"]
    corps = ch.get(url, 365 * ch.JOUR, UA, timeout=120)  # une vignette Commons ne change pas : cache long
    open(chemin, "wb").write(corps)
    if ch.STATS["miss"] > miss:
        time.sleep(1)
    return os.path.getsize(chemin)


def normaliser_titre(t):
    t = urllib.parse.unquote((t or "").strip()).replace("_", " ")
    t = re.sub(r"^https?://commons\.wikimedia\.org/wiki/", "", t)
    if not t.lower().startswith("file:"):
        t = "File:" + t
    return "File:" + t[5:].strip()
