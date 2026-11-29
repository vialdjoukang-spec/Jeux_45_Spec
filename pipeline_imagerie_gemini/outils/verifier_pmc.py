#!/usr/bin/env python3
"""Vérification mécanique des figures d'articles PMC en libre accès (0 token).

Pour un PMCID proposé par Gemini : Europe PMC donne la licence de l'article (seules CC0, CC BY et CC BY-SA
passent), le texte intégral JATS donne les figures (étiquette, légende, nom de fichier) ; la figure demandée
est retrouvée par son étiquette (« Figure 2 », « Fig. 2 »), sinon par les mots de la légende, puis téléchargée.
Test autonome : python verifier_pmc.py PMC3405563 "Figure 1" /tmp/essai.jpg
"""
import html, json, re, sys, time, urllib.error, urllib.request
import cache_http as ch

UA = "Jeux45Spec-pipeline/1.0 (https://github.com/vialdjoukang-spec/Jeux_45_Spec)"
API = "https://www.ebi.ac.uk/europepmc/webservices/rest"
LIC_OK = re.compile(r"^cc0$|^cc[ -]by$|^cc[ -]by[ -]sa$|^cc[ -]by[ -]\d|^cc[ -]by[ -]sa[ -]\d|public domain", re.I)


def _get(url, binaire=False):
    err = None
    for essai in range(3):
        try:
            miss = ch.STATS["miss"]
            d = ch.get(url, 30 * ch.JOUR, UA, timeout=40)  # licence, texte intégral et figures : stables, 30 jours
            if ch.STATS["miss"] > miss:
                time.sleep(0.5)
            return d if binaire else d.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:  # 4xx : inutile de réessayer (fichier absent, accès refusé)
            err = e
            if e.code < 500 and e.code != 429:
                break
            time.sleep(4 * (essai + 1))
        except Exception as e:
            err = e; time.sleep(4 * (essai + 1))
    raise RuntimeError(f"{url} : {err}")


def licence(pmcid):
    j = json.loads(_get(f"{API}/search?query=PMCID:{pmcid}&resultType=core&format=json"))
    res = (j.get("resultList", {}).get("result") or [{}])[0]
    lic = (res.get("license") or "").strip()
    return {"licence": lic, "licence_ok": bool(lic) and bool(LIC_OK.search(lic)) and not re.search(r"\b(nc|nd)\b", lic, re.I),
            "titre_article": res.get("title", ""), "journal": (res.get("journalInfo") or {}).get("journal", {}).get("title", ""),
            "auteurs": res.get("authorString", "")[:200], "annee": res.get("pubYear", "")}


def _txt(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s or "")).split())


def figures(pmcid):
    x = _get(f"{API}/{pmcid}/fullTextXML")
    out = []
    for f in re.findall(r"<fig[\s>].*?</fig>", x, re.S):
        g = re.search(r'<graphic[^>]*xlink:href="([^"]+)"', f)
        if not g:
            continue
        out.append({"label": _txt((re.search(r"<label>(.*?)</label>", f, re.S) or [None, ""])[1]),
                    "legende": _txt((re.search(r"<caption>(.*?)</caption>", f, re.S) or [None, ""])[1])[:700], "href": g.group(1)})
    return out


def choisir(figs, demande):
    d = (demande or "").lower()
    n = re.search(r"(\d+)\s*([a-z])?\b", d)
    if n:
        for f in figs:
            m = re.search(r"(\d+)", f["label"])
            if m and m.group(1) == n.group(1):
                return f
    mots = set(re.findall(r"[a-z]{5,}", d))
    best = max(figs, key=lambda f: len(mots & set(re.findall(r"[a-z]{5,}", f["legende"].lower()))), default=None)
    return best if best and mots & set(re.findall(r"[a-z]{5,}", best["legende"].lower())) else None


def telecharger(pmcid, href, chemin):
    noms = [href] if re.search(r"\.(jpe?g|png|gif|tif)$", href, re.I) else [href + ".jpg", href + ".png", href]
    for nom in noms:
        for base in (f"https://europepmc.org/articles/{pmcid}/bin/", f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/"):
            try:
                d = _get(base + nom, binaire=True)
                if d[:2] == b"\xff\xd8" or d[:4] == b"\x89PNG" or d[:3] == b"GIF":
                    from PIL import Image
                    import io
                    im = Image.open(io.BytesIO(d)).convert("RGB"); im.thumbnail((1024, 1024)); im.save(chemin, quality=88)
                    return base + nom
            except Exception:
                continue
    raise RuntimeError(f"image introuvable pour {pmcid} {href}")


def verifier(pmcid, demande, chemin):
    pmcid = "PMC" + re.sub(r"\D", "", str(pmcid))
    lic = licence(pmcid)
    if not lic["licence_ok"]:
        return dict(lic, pmcid=pmcid, statut=f"licence refusée ({lic['licence'] or 'absente'})")
    figs = figures(pmcid)
    f = choisir(figs, demande)
    if not f:
        return dict(lic, pmcid=pmcid, statut=f"figure non retrouvée parmi {len(figs)}")
    url = telecharger(pmcid, f["href"], chemin)
    return dict(lic, pmcid=pmcid, statut="ok", figure=f["label"], legende=f["legende"], image=url,
                page=f"https://europepmc.org/article/PMC/{pmcid}", auteur=lic["auteurs"])


if __name__ == "__main__":
    print(json.dumps(verifier(sys.argv[1], sys.argv[2], sys.argv[3]), ensure_ascii=False, indent=1))
