#!/usr/bin/env python3
"""construire_site_transversal.py — page de lecture des Sciences transversales (leçons AUDITÉES seulement).

Lit conception/donnees/tetrade/transversales/lecons/<lettre>/*.json (théorie, statut « AUDITÉ »),
les jumeaux pratiques conception/donnees/pratique/tetrade/transversales/lecons/<lettre>/*.json (défis P6)
et les exemples suisses conception/donnees/pratique/tetrade/transversales/exemples_ch/<lettre>.json.
Écrit conception/prototypes/transversal-site/ :
  index.html            page de lecture (colonne sobre) + fenêtre modale « 🇨🇭 Exemples concrets CH & Exercices »
  lecons.json           leçons théoriques (inchangé) + compteurs ex/df/exParties (pas de contenu lourd)
  exemples_pratique.json  exemples concrets suisses par leçon (chargé à la demande)
  defis_pratique.json     défis pratiques par leçon (chargés à la demande ; corrections masquées dans l'interface)
Usage : python construire_site_transversal.py [--strict]   (--strict : code 1 si une leçon n'a pas ses exemples/défis)
Signature : AAI (Anthropic AI).
"""
import glob, json, pathlib, re, sys

RACINE = pathlib.Path(__file__).resolve().parents[3]
SORTIE = RACINE / "conception/prototypes/transversal-site"
THEORIE = RACINE / "conception/donnees/tetrade/transversales/lecons"
PRATIQUE = RACINE / "conception/donnees/pratique/tetrade/transversales/lecons"
EXEMPLES = RACINE / "conception/donnees/pratique/tetrade/transversales/exemples_ch"


def lire(f):
    return json.loads(pathlib.Path(f).read_text(encoding="utf-8"))


def num_partie(titre):
    m = re.match(r"\s*(\d+)", titre or "")
    return int(m.group(1)) if m else 0


# ---- 1. Exemples concrets suisses (compilés) --------------------------------------------------------------
exemples = {}
for f in sorted(glob.glob(str(EXEMPLES / "[A-Z].json"))):
    exemples.update(lire(f))

# ---- 2. Défis pratiques P6 (par id de leçon = ref de l'entité) --------------------------------------------
CLES_DEFI = ("id", "type", "mode", "niveau", "points", "tempsSec", "correction", "casSuisse", "options",
             "bonneReponse", "situation", "repliqueAttendue", "erreursAEviter")
defis = {}
for f in sorted(glob.glob(str(PRATIQUE / "*/*.json"))):
    d = lire(f)
    if d.get("_meta", {}).get("statut") != "AUDITÉ":
        continue
    for e in d.get("entites", []):
        for df in e.get("defis", []):
            if df.get("id") and df.get("correction", {}).get("pourquoiJuste"):
                defis.setdefault(e["ref"], []).append({k: df[k] for k in CLES_DEFI if k in df})

# ---- 3. Leçons théoriques (inchangées) --------------------------------------------------------------------
lecons = []
for f in sorted(glob.glob(str(THEORIE / "*/*.json"))):
    d = lire(f)
    m = d.get("_meta", {})
    if m.get("statut") != "AUDITÉ":
        continue
    i = d.get("id")
    ex = exemples.get(i, {})
    lecons.append({"id": i, "titre": d.get("titre"), "discipline": m.get("discipline", d.get("lettre", "?")),
                   "lettre": d.get("lettre", "?"), "cas": d.get("casDOuverture", ""), "parties": d.get("parties", {}),
                   "sources": m.get("sources", []),
                   "ex": len(ex.get("exemples", [])), "df": len(defis.get(i, [])),
                   "exParties": sorted({e["partie"] for e in ex.get("exemples", []) if isinstance(e.get("partie"), int)})})
lecons.sort(key=lambda x: (x["lettre"], x["id"] or ""))

SORTIE.mkdir(parents=True, exist_ok=True)
(SORTIE / "lecons.json").write_text(json.dumps(lecons, ensure_ascii=False), encoding="utf-8")
ids = {l["id"] for l in lecons}
(SORTIE / "exemples_pratique.json").write_text(
    json.dumps({k: v for k, v in sorted(exemples.items()) if k in ids}, ensure_ascii=False), encoding="utf-8")
(SORTIE / "defis_pratique.json").write_text(
    json.dumps({k: v for k, v in sorted(defis.items()) if k in ids}, ensure_ascii=False), encoding="utf-8")

HTML = r"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sciences transversales — leçons</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<style>
body{margin:0;background:#f5f9f1;font:14px/1.55 "Atkinson Hyperlegible Next",system-ui,sans-serif;color:#1d2733}
.cadre{display:grid;grid-template-columns:270px minmax(0,760px);gap:22px;max-width:1080px;margin:0 auto;padding:18px}
nav.som{position:sticky;top:calc(var(--barre-h, 0px) + 14px);align-self:start;max-height:calc(100vh - var(--barre-h, 0px) - 28px);overflow:auto;background:#fff;border:1px solid #d6e3cc;border-radius:12px;padding:10px 12px;font-size:13px}
nav.som ol{margin:0;padding-left:20px}nav.som li{margin:3px 0}nav.som a{color:#2d5a1e;text-decoration:none}
h1{font:600 22px "Atkinson Hyperlegible Next",sans-serif;margin:0 0 4px}p.but{color:#4b5d6e;margin:0 0 14px}
.tete{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
#aide-b{flex:none;border:1px solid #b9cfa9;background:#fff;color:#2d5a1e;border-radius:999px;padding:5px 12px;font-weight:600;font-size:13px;font-family:inherit;cursor:pointer}
#aide-b:hover{background:#eef6e8}
h2{font:600 16px "Atkinson Hyperlegible Next",sans-serif;margin:20px 0 8px;color:#2d5a1e}
.lec{background:#fff;border:1px solid #d6e3cc;border-left:4px solid #6a9a4a;border-radius:10px;padding:9px 13px;margin:0 0 8px;cursor:pointer}
.lec:hover{box-shadow:0 4px 14px rgba(45,90,30,.12)}.lec b{display:block}.lec small{color:#5b6b7c}
#voile{display:none;position:fixed;inset:0;background:rgba(20,30,20,.35);z-index:50}
#fen{display:none;position:fixed;z-index:60;top:5vh;left:50%;transform:translateX(-50%);width:min(780px,94vw);max-height:88vh;overflow:auto;background:#fff;border-radius:14px;padding:18px 22px;box-shadow:0 12px 40px rgba(0,0,0,.25)}
#fen h3{font:600 18px "Atkinson Hyperlegible Next",sans-serif;margin:0 0 8px}#fen .cas{background:#f1f7ec;border-radius:10px;padding:9px 12px;margin:0 0 10px}
#fen h4{margin:14px 0 4px;color:#1f5fa8}#fen p{text-align:justify;hyphens:auto;text-wrap:pretty}#fen .cas{font-weight:700;color:#1d3a55}#fen .src{font-size:12px;color:#5b6b7c}
.barre-fen{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin:0 0 10px}
.btn-ch{border:1px solid #c8102e;background:#fff5f5;color:#8a0f21;border-radius:999px;padding:6px 14px;font:700 13px "Atkinson Hyperlegible Next",system-ui,sans-serif;cursor:pointer;line-height:1.3}
.btn-ch:hover{background:#ffe9ea}.btn-ch:focus-visible,#fermer:focus-visible,#aide-b:focus-visible{outline:3px solid #1f5fa8;outline-offset:2px}
.btn-ch.mini{padding:1px 9px;font-size:11.5px;margin-left:8px;vertical-align:middle;font-weight:600}
#fermer{border:0;background:#eef3ea;border-radius:8px;padding:4px 10px;cursor:pointer;font:inherit}
dialog{border:0;border-radius:14px;padding:0;width:min(860px,95vw);max-height:90vh;box-shadow:0 14px 48px rgba(0,0,0,.35);color:#1d2733;font:14px/1.55 "Atkinson Hyperlegible Next",system-ui,sans-serif;overflow:hidden}
dialog[open]{display:flex;flex-direction:column}
dialog::backdrop{background:rgba(20,30,20,.5)}
.mh{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;padding:14px 18px 8px;border-bottom:3px solid #c8102e;background:#fff}
.mh small{color:#8a0f21;font-weight:700}.mh h3{margin:2px 0 0;font:600 17px "Atkinson Hyperlegible Next",sans-serif}
.x{border:0;background:#eef3ea;border-radius:8px;width:32px;height:32px;font-size:16px;cursor:pointer;flex:none}.x:hover{background:#dfe9d8}
.onglets{display:flex;gap:4px;padding:8px 14px 0;background:#faf6f6;border-bottom:1px solid #e3d3d3}
.onglets button{border:1px solid #e3d3d3;border-bottom:0;background:#fff;border-radius:10px 10px 0 0;padding:8px 14px;font-weight:600;font-size:13px;font-family:inherit;color:#5b6b7c;cursor:pointer}
.onglets button[aria-selected=true]{background:#c8102e;border-color:#c8102e;color:#fff}
#mod-c,#aide-c{overflow:auto;padding:14px 18px 20px;background:#fff}
.ex-intro{background:#f1f7ec;border-left:4px solid #6a9a4a;border-radius:8px;padding:9px 13px;margin:0 0 12px}
.ex{border:1px solid #d6e3cc;border-radius:12px;padding:11px 14px;margin:0 0 12px;background:#fff}
.ex.cible{box-shadow:0 0 0 3px #f2b8bf;border-color:#c8102e}
.ex h4{margin:0 0 4px;font:700 15px "Atkinson Hyperlegible Next",sans-serif;color:#1d3a55}
.tag{display:inline-block;background:#e8f0fa;color:#1f5fa8;border-radius:999px;padding:0 9px;font-size:11.5px;font-weight:700;margin-bottom:4px}
.ctx{color:#34495e;margin:0 0 6px}.ex ol{margin:6px 0;padding-left:22px}.ex li{margin:3px 0}
table.t{border-collapse:collapse;width:100%;margin:8px 0;font-size:13px}table.t th,table.t td{border:1px solid #d6e3cc;padding:5px 8px;text-align:left;vertical-align:top}table.t th{background:#eef6e8}
.res{background:#fff8e6;border-radius:8px;padding:7px 11px;margin-top:6px;font-weight:600}
.cmp{margin:14px 0}.cmp h4{margin:0 0 6px;color:#2d5a1e;font:700 15px "Atkinson Hyperlegible Next",sans-serif}
.piege{background:#fff1ee;border:1px solid #f0b8aa;border-left:5px solid #d9480f;border-radius:10px;padding:10px 14px;margin:12px 0}
.piege b{color:#a63a0a}.ret{background:#eef6e8;border-radius:10px;padding:8px 14px;margin:12px 0}.ret ul{margin:4px 0;padding-left:20px}
.vide{color:#5b6b7c;font-style:italic}
.intro-qcm{background:#eef3fa;border-radius:8px;padding:8px 12px;margin:0 0 12px;color:#1d3a55}
.defi{border:1px solid #cfdbe9;border-radius:12px;padding:11px 14px;margin:0 0 14px;background:#fff}
.dm{display:flex;flex-wrap:wrap;gap:8px;font-size:12px;color:#5b6b7c;margin-bottom:6px}.dm .pa{background:#e8f0fa;color:#1f5fa8;font-weight:700;border-radius:999px;padding:0 9px}
.enonce{margin:4px 0 8px;font-weight:600}.opt{display:flex;gap:8px;align-items:flex-start;border:1px solid #d6dde6;border-radius:8px;padding:6px 10px;margin:5px 0;cursor:pointer}
.opt:hover{background:#f4f8fc}.opt.ok{background:#e3f5e1;border-color:#2e8b2e}.opt.ko{background:#fde8e6;border-color:#c0392b}.opt input{margin-top:4px}
.rev,.rec{border:1px solid #1f5fa8;background:#1f5fa8;color:#fff;border-radius:8px;padding:6px 14px;font-weight:700;font-size:13px;font-family:inherit;cursor:pointer;margin:6px 6px 0 0}
.rec{background:#fff;color:#1f5fa8}.rev:focus-visible,.rec:focus-visible,.onglets button:focus-visible,.x:focus-visible{outline:3px solid #1f5fa8;outline-offset:2px}
textarea{width:100%;box-sizing:border-box;margin-top:4px;border:1px solid #cfdbe9;border-radius:8px;padding:6px 8px;font:inherit}
.rep{display:block;font-size:13px;color:#34495e}
.corr{margin-top:8px;border-top:2px dashed #cfdbe9;padding-top:8px}.corr .v{font-weight:800}.corr .v.ok{color:#1e7a1e}.corr .v.ko{color:#b3261e}
.corr h5{margin:8px 0 2px;font-size:13px;color:#1f5fa8}.corr p{margin:2px 0}.corr ul{margin:2px 0;padding-left:20px}
#aide-c ol{padding-left:20px}#aide-c li{margin:6px 0}
@media (max-width:720px){.cadre{grid-template-columns:minmax(0,1fr);padding:12px}nav.som{position:static;max-height:none}.onglets button{padding:7px 9px;font-size:12px}}
@media print{nav.som,#voile,dialog,.btn-ch,#aide-b{display:none!important}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style></head><body>
<script src="https://vialdjoukang-spec.github.io/organigramme-examen-federal/reseau/barre-commune.js" defer></script>
<script src="https://vialdjoukang-spec.github.io/organigramme-examen-federal/reseau/ponts.js" defer></script>
<div class="cadre"><nav class="som"><b>Disciplines</b><ol id="som"></ol></nav>
<main><div class="tete"><h1>Sciences transversales</h1><button id="aide-b" type="button">? Mode d'emploi</button></div><p class="but">Chaque leçon part d'un cas suisse et se termine par une décision. Seules les leçons auditées apparaissent ici ; cliquez sur une leçon pour l'ouvrir.</p><div id="liste"></div></main></div>
<div id="voile"></div><div id="fen"></div>
<dialog id="mod" aria-labelledby="mod-t"><div class="mh"><div><small>🇨🇭 Exemples concrets CH &amp; Exercices</small><h3 id="mod-t"></h3></div><button class="x" id="mod-x" type="button" aria-label="Fermer la fenêtre">✕</button></div>
<div class="onglets" role="tablist"><button role="tab" id="t-ex" type="button" aria-selected="true">Exemples concrets en Suisse</button><button role="tab" id="t-qcm" type="button" aria-selected="false">Exercices &amp; QCM cachés</button></div><div id="mod-c" role="tabpanel"></div></dialog>
<dialog id="aide" aria-labelledby="aide-t"><div class="mh"><div><small>Mode d'emploi</small><h3 id="aide-t">Comment utiliser cette page</h3></div><button class="x" id="aide-x" type="button" aria-label="Fermer">✕</button></div>
<div id="aide-c"><ol>
<li><b>Lire.</b> Cliquez sur une leçon : elle s'ouvre dans une fenêtre. La page de fond ne change jamais.</li>
<li><b>Comprendre avec des exemples.</b> Dans la leçon, le bouton rouge <b>🇨🇭 Exemples concrets CH &amp; Exercices</b> ouvre une seconde fenêtre. Le petit bouton <b>🇨🇭 Exemple</b> à côté d'un titre de partie ouvre directement l'exemple de cette partie.</li>
<li><b>Onglet « Exemples concrets en Suisse ».</b> Cas chiffrés expliqués étape par étape (en CHF, avec qui paie quoi), comparatifs « comment ça marche concrètement en Suisse » et encadré « Piège fréquent » pour qui découvre le système.</li>
<li><b>Onglet « Exercices &amp; QCM cachés ».</b> Trois défis par leçon (cas-décision, QCM A / K′, simulation). Répondez d'abord, puis cliquez sur <b>Vérifier ma réponse</b> ou <b>Révéler la correction</b> : rien n'est affiché avant.</li>
<li><b>Fermer.</b> Bouton ✕ ou touche <b>Échap</b>. Vous revenez exactement où vous étiez.</li></ol></div></dialog>
<script>
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"})[c]);
const cache = {};
const charger = u => cache[u] || (cache[u] = fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); }).catch(e => { delete cache[u]; throw e; }));
const ouvrir = d => { if (d.open) return; if (d.showModal) d.showModal(); else d.setAttribute("open", ""); };
const fermerD = d => { if (d.close) d.close(); else d.removeAttribute("open"); };
const aide = document.getElementById("aide");
document.getElementById("aide-b").onclick = () => ouvrir(aide);
document.getElementById("aide-x").onclick = () => fermerD(aide);
aide.addEventListener("click", e => { if (e.target === aide) fermerD(aide); });

fetch("lecons.json").then(r => r.json()).then(L => {
  const par = {}; L.forEach(l => (par[l.discipline] = par[l.discipline] || []).push(l));
  const ds = Object.keys(par).sort();
  document.getElementById("som").innerHTML = ds.map((d, i) => `<li><a href="#d${i}">${esc(d)} (${par[d].length})</a></li>`).join("");
  document.getElementById("liste").innerHTML = ds.map((d, i) => `<h2 id="d${i}">${esc(d)}</h2>` + par[d].map(l => `<div class="lec" data-id="${l.id}"><b>${esc(l.titre)}</b><small>${esc(l.cas).slice(0, 140)}…</small></div>`).join("")).join("");
  const fen = document.getElementById("fen"), voile = document.getElementById("voile"), fermer = () => { fen.style.display = voile.style.display = "none"; };
  voile.onclick = fermer;

  // ---------- Fenêtre modale « Exemples concrets CH & Exercices » ----------
  const mod = document.getElementById("mod"), mc = document.getElementById("mod-c"), tEx = document.getElementById("t-ex"), tQ = document.getElementById("t-qcm");
  let courante = null, cpt = 0;
  const tableau = (cols, lignes) => `<table class="t"><thead><tr>${cols.map(c => `<th>${esc(c)}</th>`).join("")}</tr></thead><tbody>${lignes.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
  const rendreExemples = (l, ex, partie) => {
    if (!ex) return `<p class="vide">Les exemples concrets de cette leçon ne sont pas encore disponibles.</p>`;
    const noms = {}; Object.keys(l.parties).forEach(k => { noms[parseInt(k, 10)] = k; });
    let h = `<div class="ex-intro"><b>Comment ça marche concrètement en Suisse.</b> ${esc(ex.intro)}</div>`;
    let premier = true;
    h += (ex.exemples || []).map((e, k) => {
      const cible = partie && e.partie === partie && premier; if (cible) premier = false;
      return `<section class="ex${cible ? " cible" : ""}" data-partie="${e.partie}"><span class="tag">Exemple ${k + 1} · ${esc(noms[e.partie] || "Partie " + e.partie)}</span><h4>${esc(e.titre)}</h4>` +
        `<p class="ctx">${esc(e.contexte)}</p><ol>${(e.etapes || []).map(s => `<li>${esc(s)}</li>`).join("")}</ol>` +
        (e.chiffres && e.chiffres.length ? tableau(["Poste", "Valeur"], e.chiffres) : "") + `<div class="res">➜ ${esc(e.resultat)}</div></section>`;
    }).join("");
    if (ex.comparatif) h += `<div class="cmp"><h4>${esc(ex.comparatif.titre)}</h4>${tableau(ex.comparatif.colonnes.length ? [""].concat(ex.comparatif.colonnes) : [], ex.comparatif.lignes)}</div>`;
    if (ex.piege) h += `<div class="piege"><b>⚠ Piège fréquent pour un praticien découvrant le système suisse.</b><br>${esc(ex.piege)}</div>`;
    if (ex.aRetenir && ex.aRetenir.length) h += `<div class="ret"><b>À retenir</b><ul>${ex.aRetenir.map(s => `<li>${esc(s)}</li>`).join("")}</ul></div>`;
    return h;
  };
  const libMode = d => d.type === "simulation" ? "Simulation" : (/QCM/.test(d.mode) ? "QCM A / K′" : "Cas-décision");
  const corrHtml = d => `<h5>Pourquoi c'est juste</h5><p>${esc(d.correction.pourquoiJuste)}</p><h5>Pourquoi les autres réponses sont fausses</h5><p>${esc(d.correction.pourquoiFaux)}</p>`;
  const rendreDefi = (d, n) => {
    const box = document.createElement("div"); box.className = "defi";
    const meta = `<div class="dm"><span class="pa">Défi ${n} · ${libMode(d)}</span><span>Niveau ${esc(d.niveau)}</span><span>${esc(d.points)} pts</span><span>⏱ ${esc(d.tempsSec)} s</span></div>`;
    if (d.type === "simulation") {
      box.innerHTML = meta + `<p class="enonce">${esc(d.situation)}</p><label class="rep">Votre réponse (facultatif : formulez-la d'abord)<textarea rows="3"></textarea></label><button type="button" class="rev">Révéler la correction</button><div class="corr" hidden></div>`;
      const b = box.querySelector(".rev"), c = box.querySelector(".corr");
      b.onclick = () => {
        if (c.hidden) { c.innerHTML = `<h5>Réplique attendue</h5><p>${esc(d.repliqueAttendue)}</p><h5>Erreurs à éviter</h5><ul>${(d.erreursAEviter || []).map(s => `<li>${esc(s)}</li>`).join("")}</ul>` + corrHtml(d); c.hidden = false; b.textContent = "Masquer la correction"; }
        else { c.innerHTML = ""; c.hidden = true; b.textContent = "Révéler la correction"; }
      };
    } else {
      const nom = "q" + (++cpt);
      const consigne = /QCM/.test(d.mode) ? `<p class="vide">Une seule réponse attendue : choisissez l'affirmation qui se distingue des autres.</p>` : "";
      box.innerHTML = meta + `<p class="enonce">${esc(d.casSuisse)}</p>${consigne}` + d.options.map((o, i) => `<label class="opt"><input type="radio" name="${nom}" value="${i}"><span>${esc(o)}</span></label>`).join("") +
        `<button type="button" class="rev">Vérifier ma réponse</button><button type="button" class="rec" hidden>Recommencer</button><div class="corr" hidden></div>`;
      const b = box.querySelector(".rev"), r = box.querySelector(".rec"), c = box.querySelector(".corr");
      b.onclick = () => {
        const sel = box.querySelector("input:checked");
        if (!sel) { c.hidden = false; c.innerHTML = `<p class="vide">Choisissez d'abord une réponse, puis vérifiez.</p>`; return; }
        const juste = d.options[+sel.value] === d.bonneReponse;
        box.querySelectorAll(".opt").forEach((lab, i) => { lab.classList.remove("ok", "ko"); if (d.options[i] === d.bonneReponse) lab.classList.add("ok"); else if (lab.contains(sel)) lab.classList.add("ko"); });
        box.querySelectorAll("input").forEach(x => x.disabled = true);
        c.innerHTML = `<p class="v ${juste ? "ok" : "ko"}">${juste ? "✔ Bonne réponse" : "✘ Pas la bonne réponse"}</p><p><b>Réponse attendue :</b> ${esc(d.bonneReponse)}</p>` + corrHtml(d);
        c.hidden = false; b.hidden = true; r.hidden = false;
      };
      r.onclick = () => {
        box.querySelectorAll(".opt").forEach(lab => lab.classList.remove("ok", "ko"));
        box.querySelectorAll("input").forEach(x => { x.disabled = false; x.checked = false; });
        c.innerHTML = ""; c.hidden = true; b.hidden = false; r.hidden = true;
      };
    }
    return box;
  };
  const montrer = (onglet, partie) => {
    const l = courante; tEx.setAttribute("aria-selected", onglet === "ex"); tQ.setAttribute("aria-selected", onglet === "qcm");
    mc.innerHTML = `<p class="vide">Chargement…</p>`; mc.scrollTop = 0;
    if (onglet === "ex") {
      charger("exemples_pratique.json").then(E => {
        if (courante !== l) return; mc.innerHTML = rendreExemples(l, E[l.id], partie);
        const c = mc.querySelector(".ex.cible"); if (c) c.scrollIntoView({block: "start"});
      }).catch(() => { mc.innerHTML = `<p class="vide">Impossible de charger les exemples (servez la page via http).</p>`; });
    } else {
      charger("defis_pratique.json").then(D => {
        if (courante !== l) return; const liste = D[l.id] || [];
        mc.innerHTML = `<div class="intro-qcm"><b>Exercices &amp; QCM cachés.</b> ${liste.length} défis. Répondez d'abord ; la correction n'apparaît qu'après <b>Vérifier ma réponse</b> / <b>Révéler la correction</b>.</div>`;
        if (!liste.length) mc.innerHTML += `<p class="vide">Pas encore d'exercices pour cette leçon.</p>`;
        liste.forEach((d, i) => mc.appendChild(rendreDefi(d, i + 1)));
      }).catch(() => { mc.innerHTML = `<p class="vide">Impossible de charger les exercices (servez la page via http).</p>`; });
    }
  };
  const ouvrirMod = (l, onglet, partie) => { courante = l; document.getElementById("mod-t").textContent = l.titre; ouvrir(mod); montrer(onglet || "ex", partie || 0); };
  tEx.onclick = () => courante && montrer("ex", 0); tQ.onclick = () => courante && montrer("qcm", 0);
  document.getElementById("mod-x").onclick = () => fermerD(mod);
  mod.addEventListener("click", e => { if (e.target === mod) fermerD(mod); });
  mod.addEventListener("close", () => { if (!mod.open) { courante = null; mc.innerHTML = ""; } });

  // ---------- Leçon ouverte en fenêtre (colonne de lecture inchangée) ----------
  const ouvrirLecon = id => {
    const l = L.find(y => y.id === id); if (!l) return;
    const a = l.ex || l.df;
    fen.innerHTML = `<div class="barre-fen">${a ? `<button type="button" class="btn-ch" id="ch-b">🇨🇭 Exemples concrets CH &amp; Exercices</button>` : "<span></span>"}<button type="button" id="fermer" aria-label="Fermer la leçon">✕ Fermer</button></div><h3>${esc(l.titre)}</h3><div class="cas">${esc(l.cas)}</div>` +
      Object.entries(l.parties).map(([t, v]) => { const n = parseInt(t, 10); return `<h4>${esc(t)}${(l.exParties || []).indexOf(n) >= 0 ? `<button type="button" class="btn-ch mini" data-partie="${n}">🇨🇭 Exemple</button>` : ""}</h4><p>${esc(typeof v === "string" ? v : JSON.stringify(v))}</p>`; }).join("") +
      (l.sources.length ? `<h4>Sources</h4><div class="src">${l.sources.map(esc).join("<br>")}</div>` : "");
    fen.style.display = voile.style.display = "block"; fen.scrollTop = 0; document.getElementById("fermer").onclick = fermer;
    const cb = document.getElementById("ch-b"); if (cb) cb.onclick = () => ouvrirMod(l, "ex", 0);
    fen.querySelectorAll("button[data-partie]").forEach(b => b.onclick = () => ouvrirMod(l, "ex", +b.dataset.partie));
  };
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !mod.open && !aide.open && fen.style.display === "block") fermer(); });
  document.querySelectorAll(".lec").forEach(x => x.onclick = () => ouvrirLecon(x.dataset.id));
  // Lien direct depuis les ponts entre plateformes : #lecon=<id> (&exemples=1 ouvre aussi la fenêtre d'exemples)
  const parHash = () => { const p = new URLSearchParams(location.hash.slice(1)), id = p.get("lecon"); if (id) { ouvrirLecon(id); const l = L.find(y => y.id === id); if (l && p.get("exemples")) ouvrirMod(l, "ex", 0); } };
  window.addEventListener("hashchange", parHash); parHash();
});
</script></body></html>
"""
(SORTIE / "index.html").write_text(HTML, encoding="utf-8")

# ---- Rapport -----------------------------------------------------------------------------------------------
n, n_ex, n_df = len(lecons), sum(1 for l in lecons if l["ex"]), sum(l["df"] for l in lecons)
n_df_l = sum(1 for l in lecons if l["df"] == 3)
print(f"{n}/228 leçons auditées -> {SORTIE}")
print(f"{n_ex}/{n} jeux d'exemples concrets CH ({sum(l['ex'] for l in lecons)} exemples) ; {n_df_l}/{n} leçons avec 3 défis ; {n_df} défis pratiques cachés")
if "--strict" in sys.argv and (n != 228 or n_ex != n or n_df != 684):
    sys.exit(1)
