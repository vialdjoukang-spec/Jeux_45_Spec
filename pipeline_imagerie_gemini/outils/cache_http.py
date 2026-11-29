#!/usr/bin/env python3
"""Cache disque des requêtes HTTP du pipeline (skill optimisation-par-cache-hache-autorun, niveau réseau).

Clé : sha256 de l'URL. Valeur : le corps de la réponse et sa date. Une entrée sert tant qu'elle a moins de
`ttl` secondes ; une erreur n'est jamais mise en cache. Le dossier vit hors du dépôt (`.cache_http/`, ignoré
par git) et survit d'une passe à l'autre par actions/cache dans le workflow.
Statistiques : cache_http.STATS (hits, miss) ; python cache_http.py --etat pour l'état du dossier.
"""
import hashlib, json, os, sys, time, urllib.request

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".cache_http")
STATS = {"hits": 0, "miss": 0}
JOUR = 86400


def _chemin(url):
    h = hashlib.sha256(url.encode()).hexdigest()
    return os.path.join(D, h[:2], h)


def lire(url, ttl):
    p = _chemin(url)
    try:
        meta = json.load(open(p + ".json"))
        if time.time() - meta["t"] < ttl:
            STATS["hits"] += 1
            return open(p, "rb").read()
    except (OSError, ValueError, KeyError):
        pass
    return None


def ecrire(url, corps):
    p = _chemin(url)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(corps)
    json.dump({"url": url, "t": time.time(), "octets": len(corps)}, open(p + ".json", "w"))


def get(url, ttl, ua, timeout=60):
    """Renvoie le corps (bytes) depuis le cache s'il est frais, sinon le télécharge et le met en cache."""
    c = lire(url, ttl)
    if c is not None:
        return c
    STATS["miss"] += 1
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        corps = r.read()
    ecrire(url, corps)  # atteint seulement si la requête a réussi : jamais d'erreur en cache
    return corps


if __name__ == "__main__" and "--etat" in sys.argv:
    n = o = 0
    for r, _, fs in os.walk(D):
        for f in fs:
            if f.endswith(".json"):
                n += 1; o += json.load(open(os.path.join(r, f)))["octets"]
    print(f"{n} réponses en cache, {round(o / 1e6, 1)} Mo, dossier {D}")
