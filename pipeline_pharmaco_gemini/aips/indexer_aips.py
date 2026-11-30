"""Index AIPS (Swissmedic, informations professionnelles FR) -> JSON compact.

Entrée : AipsDownload_*.xml (export officiel Refdata, dépôt organigramme-examen-federal).
Sortie : index_aips.jsonl, une ligne par fiche : produit, n° d'autorisation, titulaire,
principes actifs, posologie (section « Posologie/Mode d'emploi »), contre-indications, url, date.
Lecture seule des fichiers publics files.refdata.ch, 4 requêtes en parallèle, cache disque.
"""
import concurrent.futures as cf, hashlib, html, json, os, re, sys, time, urllib.request

XML, OUT = sys.argv[1], sys.argv[2]
CACHE = os.environ.get("AIPS_CACHE", ".cache_aips")
os.makedirs(CACHE, exist_ok=True)
s = open(XML, encoding="utf-8").read()
fiches = []
for b in s.split("<MedicinalDocumentsBundle>")[1:]:
    if "<Type>SmPC</Type>" not in b or "<Domain>Human</Domain>" not in b:
        continue
    aut = re.findall(r"<RegulatedAuthorization>\s*<Identifier>(\d+)", b)
    tit = re.search(r"<Holder>.*?<Name>(.*?)</Name>", b, re.S)
    for a in re.findall(r"<AttachedDocument>(.*?)</AttachedDocument>", b, re.S):
        if "<Language>fr</Language>" not in a:
            continue
        u = re.search(r"(https://files\.refdata\.ch/\S+?-fr\.html)", a)
        d = re.search(r"<Description>(.*?)</Description>", a)
        st = re.search(r"<Start>(.*?)</Start>", a)
        if u:
            fiches.append({"produit": html.unescape(d.group(1)) if d else "", "autorisation": aut[:1], "titulaire": html.unescape(tit.group(1)) if tit else "",
                           "url": u.group(1), "date": st.group(1)[:10] if st else ""})

def texte(h):
    h = re.sub(r"(?is)<(script|style).*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</h\d>|</tr>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    return re.sub(r"[ \t\xa0]+", " ", re.sub(r"\n\s*\n+", "\n", t)).strip()

TITRES = ["Composition", "Principes actifs", "Forme galénique", "Indications/Possibilités d'emploi", "Posologie/Mode d'emploi", "Contre-indications",
          "Mises en garde et précautions", "Interactions", "Grossesse, allaitement", "Effets indésirables", "Surdosage", "Propriétés/Effets"]

def _rx(nom):
    return re.compile(r"(?im)^\W{0,4}" + re.escape(nom).replace("\\'", "['’]").replace("'", "['’]") + r"\W{0,4}$")

def section(t, nom, suivants):
    m = _rx(nom).search(t)
    if not m:
        return ""
    fins = [x.start() for x in (_rx(n).search(t, m.end()) for n in suivants) if x]
    return t[m.end():min(fins) if fins else m.end() + 10000].strip()[:10000]

def un(f):
    k = os.path.join(CACHE, hashlib.sha256(f["url"].encode()).hexdigest()[:20] + ".html")
    if not os.path.exists(k):
        try:
            with urllib.request.urlopen(urllib.request.Request(f["url"], headers={"User-Agent": "Jeux45Spec-audit-AIPS/1.0"}), timeout=30) as r:
                open(k, "wb").write(r.read())
        except Exception as e:
            return dict(f, erreur=str(e)[:80])
        time.sleep(0.25)
    t = texte(open(k, encoding="utf-8", errors="replace").read())
    pa = section(t, "Principes actifs", ["Excipients", "Forme galénique", "Forme galénique et quantité de principe actif par unité"]) or section(t, "Composition", ["Forme galénique", "Forme galénique et quantité de principe actif par unité"])
    return dict(f, principes_actifs=pa[:600], posologie=section(t, "Posologie/Mode d'emploi", ["Contre-indications"]),
                contre_indications=section(t, "Contre-indications", ["Mises en garde"])[:2500])

with cf.ThreadPoolExecutor(4) as ex, open(OUT, "w", encoding="utf-8") as o:
    n = e = 0
    for r in ex.map(un, fiches):
        o.write(json.dumps(r, ensure_ascii=False) + "\n"); n += 1; e += "erreur" in r
        if n % 250 == 0:
            print(n, "/", len(fiches), "erreurs", e, flush=True)
print("fiches", len(fiches), "écrites", n, "erreurs", e)
