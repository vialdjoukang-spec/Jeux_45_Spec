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

CLES_PROSE = {"phrase", "raison", "strategie", "a_savoir", "pourquoi", "consequence", "quand",
              "contexte", "mecanisme", "role", "indication_posologie", "grossesse", "allaitement",
              "rein", "foie", "age", "dose", "situation_texte"}
FINALES = (".", "?", "!", "…", ".»", "?»", "!»", ".)", ".\"", "»")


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
    for tok in doc:
        if tok.pos_ in ("VERB", "AUX") and "Fin" in tok.morph.get("VerbForm"):
            return True
    return False


def verifier_texte(nlp, texte):
    """Rend la liste des phrases fautives dans texte."""
    fautes = []
    for ph in phrases_de(texte):
        if not ph.endswith(FINALES):
            fautes.append((ph, "ponctuation finale absente"))
            continue
        if not a_verbe_conjugue(nlp(ph)):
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
