#!/usr/bin/env python3
"""Audit mécanique des QCM rédigés (0 token) : chaque défaut détectable par règle est signalé, avec le numéro de la caractéristique.

Le jugement médical reste à Claude : ce script trie, il ne valide pas le fond.
Usage : python auditer_qcm.py DOSSIER_SORTIES [--json rapport.json]
"""
import argparse, collections, glob, json, os, re

MOTS_ABSOLUS = re.compile(r"\b(toujours|jamais|exclusivement|systématiquement|uniquement|aucun cas)\b", re.I)
FOURRE_TOUT = re.compile(r"toutes les réponses|aucune des réponses|aucune réponse|[A-E] et [A-E] sont", re.I)
NEGATION_Q = re.compile(r"\b(ne|n')\b[^.]*\b(pas|jamais|aucun|aucune)\b|\bsauf\b|\bexception\b|\bfausse?\b", re.I)
SUPERLATIF = re.compile(r"plus (directement|fortement|évocateur|évocatrice|probable|appropriée?|adaptée?|indiquée?|urgente?|pertinente?|utile|fréquente?)|prochaine étape|première intention|prioritaire|en premier|meilleure?", re.I)
MARQUES = re.compile(r"\b(Dafalgan|Panadol|Voltaren|Ponstan|Irfen|Brufen|Aspirine|Plavix|Xarelto|Eliquis|Lixiana|Marcoumar|Sintrom|Augmentin|Co-Amoxi|Ciproxine|Tamiflu|Concor|Beloc|Zestril|Seroquel|Zyprexa|Temesta|Xanax|Cipralex|Deroxat|Trittico|Lyrica|Tramal|Oxycontin|Novalgin|Pantozol|Nexium|Euthyrox|Glucophage|Januvia|Ozempic|Lasix|Torem|Aldactone)\b")


def verifier(it):
    d = []  # (caractéristique, message)
    f, v, q = it.get("format"), it.get("vignette", ""), it.get("question", "")
    plan = it.get("_plan", {})
    if plan.get("format") and f != plan.get("format"): d.append((40, f"format {f} au lieu de {plan.get('format')}"))
    if not re.match(r"^(Un|Une|Le|La|L')?\s*(homme|femme|garçon|fille|nourrisson|patient|patiente|enfant|adolescent|adolescente|nouveau-né)?.{0,40}\d+\s*(ans|mois|semaines|jours|heures)", v, re.I): d.append((2, "la vignette n'ouvre pas par l'âge et le sexe"))
    if not re.search(r"cabinet|urgences|déchocage|service|EMS|hôpital|policlinique|maternité|garde|domicile|consultation|pédiatre|médecin de famille|soins intensifs|centre", v, re.I): d.append((9, "lieu de soins absent"))
    if "?" in v + q or "!" in v + q: d.append((4, "point d'interrogation ou d'exclamation"))
    if re.search(r"\*\*|__|<b>|<strong>", v): d.append((7, "mise en relief typographique"))
    if f != "Kprime" and NEGATION_Q.search(q): d.append((22, "question négative"))
    if not SUPERLATIF.search(q) and f != "Kprime": d.append((18, "pas de superlatif relatif dans la question"))
    if MARQUES.search(json.dumps(it, ensure_ascii=False)): d.append((67, "nom commercial au lieu de la DCI : " + MARQUES.search(json.dumps(it, ensure_ascii=False)).group(0)))
    if f == "A":
        ops = it.get("options") or []
        if not 3 <= len(ops) <= 5: d.append((41, f"{len(ops)} options"))
        lettres = [o.get("lettre") for o in ops]
        if it.get("reponse") not in lettres: d.append((42, "réponse absente des options"))
        txt = [o.get("texte", "") for o in ops]
        if any(FOURRE_TOUT.search(t) for t in txt): d.append((51, "option fourre-tout"))
        if any(MOTS_ABSOLUS.search(t) for t in txt): d.append((69, "adverbe absolu dans une option"))
        if txt:
            lg = [len(t) for t in txt]; bonne = next((o.get("texte", "") for o in ops if o.get("lettre") == it.get("reponse")), "")
            if len(bonne) > 1.6 * (sum(lg) / len(lg)) and len(bonne) > 40: d.append((50, "bonne réponse nettement plus longue"))
            rares = {w for w in re.findall(r"[a-zà-ÿ]{9,}", bonne.lower())} & {w for w in re.findall(r"[a-zà-ÿ]{9,}", v.lower())}
            if rares: d.append((70, "écho lexical vignette → bonne réponse : " + ", ".join(sorted(rares)[:3])))
        manq = [l for l in lettres if l != it.get("reponse") and l not in (it.get("distracteurs") or {})]
        if manq: d.append((52, f"distracteurs non expliqués : {manq}"))
    elif f == "Kprime":
        k = it.get("kprime") or []
        if len(k) != 4: d.append((43, f"{len(k)} affirmations au lieu de 4"))
        if any(not isinstance(x.get("vrai"), bool) for x in k): d.append((43, "verdict vrai/faux manquant"))
    elif f == "LongMenu":
        lm = it.get("longmenu") or {}
        if not lm.get("reponse"): d.append((46, "réponse attendue absente"))
        if len(lm.get("pieges") or []) < 8: d.append((48, "moins de 8 termes voisins pièges"))
    if plan.get("support") in ("image", "courbe", "video") and not it.get("media"): d.append((33, "média réel et libre absent"))
    foc = set(plan.get("caracteristiques_focus") or []); just = {int(k) for k in (it.get("justification_caracteristiques") or {}) if str(k).isdigit()}
    if foc - just: d.append((0, f"caractéristiques focus non justifiées : {sorted(foc - just)}"))
    de = it.get("difficulte_estimee")
    if not isinstance(de, (int, float)) or not .5 <= de <= .9: d.append((71, f"difficulté estimée hors 0,5–0,9 : {de}"))
    if not it.get("explication") or not it.get("a_retenir"): d.append((0, "correction incomplète"))
    src = it.get("sources") or []
    if not src: d.append((63, "aucune source"))
    elif all(re.match(r"^https?://[^/]+/?$", s) for s in src): d.append((63, "sources réduites à des pages d'accueil"))
    if it.get("alerte"): d.append((0, "alerte de Gemini : " + it["alerte"][:160]))
    return d


def main():
    a = argparse.ArgumentParser(); a.add_argument("dossier"); a.add_argument("--json"); o = a.parse_args()
    items = [it for f in sorted(glob.glob(os.path.join(o.dossier, "lot_*.json"))) for it in json.load(open(f, encoding="utf-8")).get("items", [])]
    rapport = {}; compte = collections.Counter(); propres = 0; focus = collections.Counter(); mob = collections.Counter()
    for it in items:
        d = verifier(it); rapport[it.get("id")] = d
        propres += not d
        for c, _ in d: compte[c] += 1
        for c in (it.get("_plan") or {}).get("caracteristiques_focus") or []: focus[c] += 1
        for c in it.get("caracteristiques_mobilisees") or []: mob[c] += 1
    print(f"{len(items)} items · {propres} sans défaut mécanique · défauts par caractéristique : {dict(compte.most_common())}")
    print(f"caractéristiques en focus : {len(focus)}/75 · mobilisées déclarées : {len(mob)}/75 · absentes : {sorted(set(range(1, 76)) - set(mob))}")
    print("formats", collections.Counter(it.get("format") for it in items), "· réponses A", collections.Counter(it.get("reponse") for it in items if it.get("format") == "A"))
    for k, d in rapport.items():
        if d: print(" ", k, "·", " | ".join(f"[{c}] {m}" for c, m in d))
    if o.json: json.dump(rapport, open(o.json, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
