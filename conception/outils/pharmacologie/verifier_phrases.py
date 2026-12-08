#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérificateur BLOQUANT des phrases verbales (interdit : phrases nominales).

Usage : python verifier_phrases.py <dossier|fichier.json> [--cles a,b,c] [--max 40]
Parcourt les JSON, contrôle seulement les champs de prose, découpe en phrases,
rejette toute phrase sans verbe conjugué (VERB/AUX à VerbForm=Fin) ou sans ponctuation finale.
Code de sortie : 0 si aucune violation, 1 sinon.
"""
import argparse, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")

CLES_PROSE = {
    "phrase", "raison", "strategie", "a_savoir", "pourquoi", "consequence", "quand",
    "contexte", "mecanisme", "role", "indication_posologie", "grossesse", "allaitement",
    "rein", "foie", "age", "dose", "situation_texte", "sous_titre", "intro", "resume",
    "paragraphes", "points_cles", "liste",
}
FINALES = (".", "?", "!", "…", ".»", "?»", "!»", ".)", ".\"", "»")

# Filet ciblé uniquement pour les verbes conjugués français homographes de noms
# que fr_core_news_sm étiquette parfois NOUN après un groupe sujet.
VERBES_HOMOGRAPHES_FIN = {
    "compare", "comparent", "détaille", "détaillent", "résume", "résument",
    "bloque", "bloquent", "limite", "limitent", "mesure", "mesurent",
    "structure", "structurent", "guide", "guident", "prescrit", "prescrivent",
    "associe", "associent", "organise", "organisent", "réunit", "réunissent",
    "oppose", "opposent", "classe", "classent", "différencie", "différencient",
    "distingue", "distinguent", "hiérarchise", "hiérarchisent", "oriente", "orientent",
    "décrit", "décrivent", "enseigne", "enseignent", "additionne", "additionnent",
    "introduit", "introduisent", "provient", "proviennent", "entraîne", "entraînent",
    "charge", "chargent", "mélange", "mélangent", "montre", "montrent",
    "accroît", "accroissent", "cible", "ciblent", "corrige", "corrigent",
    "protège", "protègent", "diminue", "diminuent", "augmente", "augmentent",
    "provoque", "provoquent", "expose", "exposent", "impose", "imposent",
    "évite", "évitent", "contrôle", "contrôlent", "surveille", "surveillent",
    "confirme", "confirment", "exclut", "excluent", "reflète", "reflètent",
    "sépare", "séparent", "quantifie", "quantifient", "prépare", "préparent",
    "évalue", "évaluent", "détecte", "détectent", "repère", "repèrent",
    "relie", "relient", "justifie", "justifient", "précise", "précisent",
    "rappelle", "rappellent", "signale", "signalent", "déclenche", "déclenchent",
    "révèle", "révèlent", "empêche", "empêchent", "favorise", "favorisent",
    "alerte", "alertent", "alerte", "complète", "complètent", "intègre", "intègrent",
}
DETERMINANTS_BLOQUANTS = {"le", "la", "les", "l'", "un", "une", "des", "du", "au", "aux", "ce", "cet", "cette", "ces", "son", "sa", "ses", "leur", "leurs", "mon", "ma", "mes", "notre", "votre", "d'", "de"}


def charger_nlp():
    import spacy
    return spacy.load("fr_core_news_sm", disable=["ner", "lemmatizer"])


def collecter(obj, cles, chemin=""):
    """Rend (chemin, cle, texte) pour chaque chaîne située sous une clé de prose."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in cles:
                yield from texte_sous(v, f"{chemin}/{k}", k)
            else:
                yield from collecter(v, cles, f"{chemin}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from collecter(v, cles, f"{chemin}[{i}]")


def texte_sous(v, chemin, cle):
    if isinstance(v, str):
        yield chemin, cle, v
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from texte_sous(x, f"{chemin}[{i}]", cle)
    elif isinstance(v, dict):
        for k, x in v.items():
            yield from texte_sous(x, f"{chemin}/{k}", k)


def phrases_de(texte):
    t = re.sub(r"\s+", " ", texte).strip()
    if not t:
        return []
    return [p.strip() for p in re.split(r"(?<=[.!?…])\s+(?=[«\"A-ZÀ-ÖØ-Ý0-9(])", t) if p.strip()]


def a_verbe_conjugue(doc):
    for i, tok in enumerate(doc):
        if tok.pos_ in ("VERB", "AUX") and "Fin" in tok.morph.get("VerbForm"):
            return True
    for i, tok in enumerate(doc):
        low = tok.text.lower()
        if i >= 1 and low in VERBES_HOMOGRAPHES_FIN:
            prev = doc[i - 1]
            if prev.text.lower() not in DETERMINANTS_BLOQUANTS and prev.pos_ not in ("DET", "ADP"):
                if any(t.pos_ in ("NOUN", "PRON", "PROPN") for t in doc[:i]):
                    return True
    return False


_CACHE_VERBE = {}


def verifier_texte(nlp, texte):
    """Rend la liste des phrases fautives dans texte."""
    fautes = []
    for ph in phrases_de(texte):
        if not ph.endswith(FINALES):
            fautes.append((ph, "ponctuation finale absente"))
            continue
        ok = _CACHE_VERBE.get(ph)
        if ok is None:
            ok = a_verbe_conjugue(nlp(ph))
            _CACHE_VERBE[ph] = ok
        if not ok:
            fautes.append((ph, "aucun verbe conjugué"))
    return fautes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cible")
    ap.add_argument("--cles", default="")
    ap.add_argument("--max", type=int, default=40)
    a = ap.parse_args()
    cles = set(CLES_PROSE) | {c for c in a.cles.split(",") if c}
    racine = pathlib.Path(a.cible)
    fichiers = [racine] if racine.is_file() else sorted(racine.rglob("*.json"))
    nlp = charger_nlp()
    total = nb_phrases = 0
    for f in fichiers:
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"{f}: JSON illisible ({e})")
            total += 1
            continue
        for chemin, cle, texte in collecter(data, cles):
            nb_phrases += len(phrases_de(texte))
            for ph, motif in verifier_texte(nlp, texte):
                total += 1
                if total <= a.max:
                    print(f"{f.name}:{chemin}: [{motif}] {ph[:140]}")
    print(f"RESULTAT fichiers={len(fichiers)} phrases={nb_phrases} violations={total}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
