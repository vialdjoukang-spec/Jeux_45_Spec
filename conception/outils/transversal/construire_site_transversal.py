#!/usr/bin/env python3
"""construire_site_transversal.py — page de lecture des Sciences transversales (leçons AUDITÉES seulement).

Lit conception/donnees/**/transversales/lecons/<lettre>/*.json, garde les leçons au statut « AUDITÉ »,
et écrit conception/prototypes/transversal-site/{index.html,lecons.json}. Sommaire latéral numéroté par
discipline, colonne de lecture contenue, leçon ouverte en fenêtre. Signature : AAI (Anthropic AI).
"""
import glob, json, pathlib, re

RACINE = pathlib.Path(__file__).resolve().parents[3]
SORTIE = RACINE / "conception/prototypes/transversal-site"
lecons = []
for f in sorted(glob.glob(str(RACINE / "conception/donnees/**/transversales/lecons/*/*.json"), recursive=True)):
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    m = d.get("_meta", {})
    if m.get("statut") != "AUDITÉ":
        continue
    lecons.append({"id": d.get("id"), "titre": d.get("titre"), "discipline": m.get("discipline", d.get("lettre", "?")),
                   "lettre": d.get("lettre", "?"), "cas": d.get("casDOuverture", ""), "parties": d.get("parties", {}),
                   "sources": m.get("sources", [])})
lecons.sort(key=lambda x: (x["lettre"], x["id"] or ""))
SORTIE.mkdir(parents=True, exist_ok=True)
(SORTIE / "lecons.json").write_text(json.dumps(lecons, ensure_ascii=False), encoding="utf-8")
(SORTIE / "index.html").write_text("""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sciences transversales — leçons</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<style>
body{margin:0;background:#f5f9f1;font:14px/1.55 "Atkinson Hyperlegible Next",system-ui,sans-serif;color:#1d2733}
.cadre{display:grid;grid-template-columns:270px minmax(0,760px);gap:22px;max-width:1080px;margin:0 auto;padding:18px}
nav.som{position:sticky;top:48px;align-self:start;max-height:calc(100vh - 70px);overflow:auto;background:#fff;border:1px solid #d6e3cc;border-radius:12px;padding:10px 12px;font-size:13px}
nav.som ol{margin:0;padding-left:20px}nav.som li{margin:3px 0}nav.som a{color:#2d5a1e;text-decoration:none}
h1{font:600 22px "Atkinson Hyperlegible Next",sans-serif;margin:0 0 4px}p.but{color:#4b5d6e;margin:0 0 14px}
h2{font:600 16px "Atkinson Hyperlegible Next",sans-serif;margin:20px 0 8px;color:#2d5a1e}
.lec{background:#fff;border:1px solid #d6e3cc;border-left:4px solid #6a9a4a;border-radius:10px;padding:9px 13px;margin:0 0 8px;cursor:pointer}
.lec:hover{box-shadow:0 4px 14px rgba(45,90,30,.12)}.lec b{display:block}.lec small{color:#5b6b7c}
#voile{display:none;position:fixed;inset:0;background:rgba(20,30,20,.35);z-index:50}
#fen{display:none;position:fixed;z-index:60;top:5vh;left:50%;transform:translateX(-50%);width:min(780px,94vw);max-height:88vh;overflow:auto;background:#fff;border-radius:14px;padding:18px 22px;box-shadow:0 12px 40px rgba(0,0,0,.25)}
#fen h3{font:600 18px "Atkinson Hyperlegible Next",sans-serif;margin:0 0 8px}#fen .cas{background:#f1f7ec;border-radius:10px;padding:9px 12px;margin:0 0 10px}
#fen h4{margin:14px 0 4px;color:#1f5fa8}#fen p{text-align:justify;hyphens:auto;text-wrap:pretty}#fen .cas{font-weight:700;color:#1d3a55}#fen .src{font-size:12px;color:#5b6b7c}#fermer{float:right;border:0;background:#eef3ea;border-radius:8px;padding:4px 10px;cursor:pointer}
@media (max-width:720px){.cadre{grid-template-columns:minmax(0,1fr);padding:12px}nav.som{position:static;max-height:none}}
@media print{nav.som,#voile{display:none}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style></head><body>
<script src="https://vialdjoukang-spec.github.io/organigramme-examen-federal/reseau/barre-commune.js" defer></script>
<script src="https://vialdjoukang-spec.github.io/organigramme-examen-federal/reseau/ponts.js" defer></script>
<div class="cadre"><nav class="som"><b>Disciplines</b><ol id="som"></ol></nav>
<main><h1>Sciences transversales</h1><p class="but">Chaque leçon part d'un cas suisse et se termine par une décision. Seules les leçons auditées apparaissent ici ; cliquez sur une leçon pour l'ouvrir.</p><div id="liste"></div></main></div>
<div id="voile"></div><div id="fen"></div>
<script>
const esc = s => String(s || "").replace(/[&<>]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;"})[c]);
fetch("lecons.json").then(r => r.json()).then(L => {
  const par = {}; L.forEach(l => (par[l.discipline] = par[l.discipline] || []).push(l));
  const ds = Object.keys(par).sort();
  document.getElementById("som").innerHTML = ds.map((d, i) => `<li><a href="#d${i}">${esc(d)} (${par[d].length})</a></li>`).join("");
  document.getElementById("liste").innerHTML = ds.map((d, i) => `<h2 id="d${i}">${esc(d)}</h2>` + par[d].map(l => `<div class="lec" data-id="${l.id}"><b>${esc(l.titre)}</b><small>${esc(l.cas).slice(0, 140)}…</small></div>`).join("")).join("");
  const fen = document.getElementById("fen"), voile = document.getElementById("voile"), fermer = () => { fen.style.display = voile.style.display = "none"; };
  voile.onclick = fermer;
  const ouvrirLecon = id => {
    const l = L.find(y => y.id === id); if (!l) return;
    fen.innerHTML = `<button id="fermer">Fermer</button><h3>${esc(l.titre)}</h3><div class="cas">${esc(l.cas)}</div>` +
      Object.entries(l.parties).map(([t, v]) => `<h4>${esc(t)}</h4><p>${esc(typeof v === "string" ? v : JSON.stringify(v))}</p>`).join("") +
      (l.sources.length ? `<h4>Sources</h4><div class="src">${l.sources.map(esc).join("<br>")}</div>` : "");
    fen.style.display = voile.style.display = "block"; document.getElementById("fermer").onclick = fermer;
  };
  document.querySelectorAll(".lec").forEach(x => x.onclick = () => ouvrirLecon(x.dataset.id));
  // Lien direct depuis les ponts entre plateformes : #lecon=<id>
  const parHash = () => { const id = new URLSearchParams(location.hash.slice(1)).get("lecon"); if (id) ouvrirLecon(id); };
  window.addEventListener("hashchange", parHash); parHash();
});
</script></body></html>""", encoding="utf-8")
print(f"{len(lecons)} leçons auditées -> {SORTIE}")
