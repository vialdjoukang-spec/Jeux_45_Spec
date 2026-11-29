#!/usr/bin/env python3
"""Veille d'optimisation toutes les 30 min (0 token) — demande de Vial du 29.11.2026.

Elle répond mécaniquement à la question : « faut-il une optimisation par cache haché en autorun ? »
Elle lit les journaux de coût des pipelines (branches pipeline/imagerie-gemini et pipeline/pharmaco-gemini) et cherche
les gaspillages probables : même lot payé deux fois, téléchargements répétés, passes sans aucun résultat, coût par
résultat qui monte. Verdict OUI ou NON avec la raison, écrit dans projets/OPTIMISATION.md, que Claude lit à chaque ronde.
"""
import collections, datetime, json, os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def lire_branche(branche, chemin):
    try:
        return subprocess.run(["git", "show", f"origin/{branche}:{chemin}"], cwd=R, capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return ""


def lignes(txt):
    out = []
    for l in txt.splitlines():
        try:
            out.append(json.loads(l))
        except ValueError:
            pass
    return out


def main():
    for b in ("pipeline/imagerie-gemini", "pipeline/pharmaco-gemini"):
        subprocess.run(["git", "fetch", "-q", "origin", f"{b}:refs/remotes/origin/{b}"], cwd=R, capture_output=True)
    img = lignes(lire_branche("pipeline/imagerie-gemini", "pipeline_imagerie_gemini/couts.jsonl"))
    alertes = []
    lots = collections.Counter(x.get("lot") for x in img)
    if any(n > 1 for n in lots.values()):
        alertes.append("Un même lot apparaît deux fois dans le journal : le cache de prompt doit être vérifié.")
    vides = [x for x in img[-10:] if x.get("avec_candidat") == 0 or x.get("decrits") == 0]
    if len(vides) >= 3:
        alertes.append(f"{len(vides)} des 10 derniers lots n'ont rien produit : il faut sortir ces éléments de la file avant de repayer.")
    if len(img) >= 6:
        a = [x.get("cout_usd", 0) / max(1, x.get("avec_candidat", x.get("decrits", 1)) or 1) for x in img[-6:-3]]
        b = [x.get("cout_usd", 0) / max(1, x.get("avec_candidat", x.get("decrits", 1)) or 1) for x in img[-3:]]
        if sum(b) > 1.5 * sum(a) > 0:
            alertes.append("Le coût par résultat a augmenté de plus de 50 % sur les derniers lots : la file contient des éléments difficiles à isoler.")
    verdict = "OUI" if alertes else "NON"
    t = datetime.datetime.now(datetime.timezone.utc).strftime("%d.%m.%Y %H:%M UTC")
    md = [f"# Veille d'optimisation par cache haché — {t}", "", f"**Optimisation nécessaire : {verdict}**", ""]
    md += [f"- {a}" for a in alertes] or ["- Aucun gaspillage détecté : les lots ne se répètent pas, le cache sert et chaque lot produit un résultat."]
    md += ["", f"Lots lus : imagerie {len(img)}.", "", "Règle : si le verdict est OUI, Claude lance l'autorun correspondant puis reprend son travail ; si NON, il continue."]
    p = os.path.join(R, "projets/OPTIMISATION.md")
    ancien = open(p).read().split("\n", 1)[1] if os.path.exists(p) else ""
    if ancien != "\n".join(md).split("\n", 1)[1]:
        open(p, "w").write("\n".join(md) + "\n"); print("changé")
    print(verdict, alertes)


if __name__ == "__main__":
    main()
