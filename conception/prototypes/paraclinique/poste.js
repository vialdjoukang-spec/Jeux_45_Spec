(function () {
  "use strict";

  const BASE = "donnees/poste_v2/";
  let CATALOGUE = null;
  const CACHE_PILIERS = {};

  const state = {
    pilier: "biologie",
    id: "bio_gazometrie_arterielle_kpa",
    profilIdx: 0,
    recherche: "",
  };

  function norm(s) {
    return String(s || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase();
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  async function chargerPilier(pid) {
    if (CACHE_PILIERS[pid]) return CACHE_PILIERS[pid];
    const r = await fetch(`${BASE}pilier_${pid}.json`);
    if (!r.ok) throw new Error(`Impossible de charger le pilier ${pid}`);
    CACHE_PILIERS[pid] = await r.json();
    return CACHE_PILIERS[pid];
  }

  function renderPiliers() {
    const bar = document.getElementById("bar-piliers");
    bar.innerHTML = CATALOGUE.piliers
      .map(
        (p) =>
          `<button type="button" class="pil${state.pilier === p.id ? " on" : ""}" data-pid="${esc(p.id)}">${esc(p.titre)}</button>`
      )
      .join("");
    bar.querySelectorAll(".pil").forEach((b) => {
      b.addEventListener("click", async () => {
        state.pilier = b.dataset.pid;
        state.profilIdx = 0;
        const pObj = CATALOGUE.piliers.find((x) => x.id === state.pilier);
        const first = pObj && pObj.groupes[0] && pObj.groupes[0].items[0];
        if (first) state.id = first.id;
        renderPiliers();
        renderListe();
        await renderFiche();
      });
    });
  }

  function renderListe() {
    const pObj = CATALOGUE.piliers.find((x) => x.id === state.pilier) || CATALOGUE.piliers[0];
    document.getElementById("nav-titre").textContent = pObj.entete || pObj.titre;
    const q = norm(state.recherche);
    const out = [];
    let count = 0;

    (pObj.groupes || []).forEach((g) => {
      const filt = (g.items || []).filter(
        (it) => !q || norm(`${it.titre} ${g.groupe} ${it.badge}`).includes(q)
      );
      if (!filt.length) return;
      out.push(`<div class="nav-grp">${esc(g.groupe)}</div>`);
      filt.forEach((it) => {
        count += 1;
        out.push(
          `<button type="button" class="ex-btn${state.id === it.id ? " on" : ""}" data-id="${esc(it.id)}">` +
            `<span>${esc(it.titre)}</span><span class="ex-tag">${esc(it.badge)}</span></button>`
        );
      });
    });

    if (!count) {
      out.push(`<div class="nav-grp">Aucun examen ne correspond à ce filtre dans ce pilier.</div>`);
    }

    const listEl = document.getElementById("nav-liste");
    listEl.innerHTML = out.join("");
    listEl.querySelectorAll(".ex-btn").forEach((b) => {
      b.addEventListener("click", async () => {
        state.id = b.dataset.id;
        state.profilIdx = 0;
        listEl.querySelectorAll(".ex-btn").forEach((x) => x.classList.toggle("on", x === b));
        await renderFiche();
      });
    });
  }

  function renderProfilBox(f) {
    const profs = f.profils || [];
    const p = profs[state.profilIdx] || profs[0];
    if (!p) return;
    document.getElementById("p-voir").textContent = p.voir;
    document.getElementById("p-prouve").textContent = p.prouve;
    document.getElementById("p-geste").textContent = p.geste;
  }

  function ouvrirModalCas(f) {
    const dlg = document.getElementById("dlg-cas");
    document.getElementById("cas-titre").textContent = `Cas clinique et repères suisses — ${f.titre}`;
    document.getElementById("cas-body").innerHTML = (f.cas_modal || [])
      .map((p) => `<p>${esc(p)}</p>`)
      .join("");
    dlg.showModal();
  }

  function ouvrirModalCalculateurs() {
    const dlg = document.getElementById("dlg-cas");
    const calcs = CATALOGUE.calculateurs || [];
    document.getElementById("cas-titre").textContent = `Formules et critères suisses (${calcs.length} outils)`;
    document.getElementById("cas-body").innerHTML = calcs
      .map(
        (c) =>
          `<div class="calc-item"><b>${esc(c.nom)}</b><code>${esc(c.formule)}</code><p>${esc(c.texte)}</p></div>`
      )
      .join("");
    dlg.showModal();
  }

  async function renderFiche() {
    const data = await chargerPilier(state.pilier);
    let f = data[state.id];
    if (!f) {
      const k0 = Object.keys(data)[0];
      f = data[k0];
      state.id = k0;
    }
    if (!f) return;

    const desk = document.getElementById("zone-fiche");
    desk.innerHTML =
      `<header class="ex-head"><div>` +
      `<div class="sur">${esc(f.sur)}</div>` +
      `<h1>${esc(f.nom_long || f.titre)}</h1>` +
      `<p>${esc(f.resume)}</p></div>` +
      `<div class="secu-4">${(f.securite || [])
        .map(([k, v]) => `<div class="s-pill"><small>${esc(k)}</small><b>${esc(v)}</b></div>`)
        .join("")}</div></header>` +
      `<section class="panel"><div class="panel-h"><h2>1. Séquence de prescription et règle Smarter Medicine Suisse</h2><span>Décision avant examen</span></div>` +
      `<div class="frise-3">` +
      `<div class="f-card c1"><div class="ft">1re intention</div><p>${esc(f.frise.premiere_intention)}</p></div>` +
      `<div class="f-card c2"><div class="ft">Étalon-or (Gold standard)</div><p>${esc(f.frise.etalon_or)}</p></div>` +
      `<div class="f-card c3"><div class="ft">À éviter (Smarter Medicine)</div><p>${esc(f.frise.smarter_medicine)}</p></div>` +
      `</div></section>` +
      `<section class="panel"><div class="panel-h"><h2>2. Lecture systématique en 4 étapes et jauges des normes suisses (SI)</h2><span>Méthode reproductible</span></div>` +
      `<div class="split-2"><div class="steps">${(f.etapes || [])
        .map(
          (st, i) =>
            `<div class="step"><span class="sn">${i + 1}</span><div><b>${esc(st.titre)}</b><p>${esc(st.texte)}</p></div></div>`
        )
        .join("")}</div>` +
      `<div class="gauges">${(f.jauges || [])
        .map(
          (g) =>
            `<div class="g-row"><div class="g-top"><b>${esc(g.nom)}</b><span>${esc(g.norme)}</span></div>` +
            `<div class="g-bar"><i></i></div><p>${esc(g.seuil_note)}</p></div>`
        )
        .join("")}</div></div></section>` +
      `<section class="panel"><div class="panel-h"><h2>3. Matrice interactive de profils diagnostiques (cliquer un profil)</h2><span>Normal versus Pathologique</span></div>` +
      `<div class="prof-tabs" role="tablist">${(f.profils || [])
        .map(
          (pr, i) =>
            `<button type="button" class="prof-btn${i === state.profilIdx ? " on" : ""}" data-idx="${i}">${esc(pr.nom)}</button>`
        )
        .join("")}</div>` +
      `<div class="prof-grid">` +
      `<div class="prof-box"><small>Ce que montre l'examen</small><p id="p-voir"></p></div>` +
      `<div class="prof-box"><small>Ce que cela prouve</small><p id="p-prouve"></p></div>` +
      `<div class="prof-box"><small>Geste immédiat et suite</small><p id="p-geste"></p></div>` +
      `</div>` +
      `<div class="btn-row">` +
      `<button type="button" class="btn-cas" id="btn-open-cas">Ouvrir le cas chiffré et les repères suisses</button>` +
      `<button type="button" class="btn-cas" id="btn-open-calcs">Ouvrir les ${(CATALOGUE.calculateurs || []).length} formules et critères SI</button>` +
      `</div></section>` +
      `<section class="panel"><div class="panel-h"><h2>4. Radar des pièges d'interprétation (Faux positifs et Faux négatifs)</h2><span>Erreurs classiques à l'EFMH</span></div>` +
      `<div class="radar-2">` +
      `<div class="rad fp"><h3>Faux positifs et artéfacts</h3><ul>${(f.radar.faux_positifs || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` +
      `<div class="rad fn"><h3>Faux négatifs et pièges masqués</h3><ul>${(f.radar.faux_negatifs || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` +
      `</div></section>`;

    renderProfilBox(f);

    desk.querySelectorAll(".prof-btn").forEach((b) => {
      b.addEventListener("click", () => {
        state.profilIdx = Number(b.dataset.idx);
        desk.querySelectorAll(".prof-btn").forEach((x) => x.classList.toggle("on", x === b));
        renderProfilBox(f);
      });
    });

    document.getElementById("btn-open-cas").addEventListener("click", () => ouvrirModalCas(f));
    document.getElementById("btn-open-calcs").addEventListener("click", ouvrirModalCalculateurs);
  }

  async function init() {
    const resp = await fetch(`${BASE}catalogue.json`);
    CATALOGUE = await resp.json();

    const h = new URLSearchParams((location.hash || "").slice(1));
    if (h.get("pilier") && CATALOGUE.piliers.some((p) => p.id === h.get("pilier"))) {
      state.pilier = h.get("pilier");
      const pObj = CATALOGUE.piliers.find((x) => x.id === state.pilier);
      const first = pObj && pObj.groupes[0] && pObj.groupes[0].items[0];
      if (first) state.id = first.id;
    }
    if (h.get("id")) state.id = h.get("id");

    document.getElementById("champ-recherche").addEventListener("input", (e) => {
      state.recherche = e.target.value || "";
      renderListe();
    });
    document.getElementById("btn-close-cas").addEventListener("click", () => {
      document.getElementById("dlg-cas").close();
    });

    renderPiliers();
    renderListe();
    await renderFiche();
  }

  init().catch((err) => {
    document.getElementById("zone-fiche").innerHTML =
      `<div class="chargement">Une erreur technique empêche le chargement du poste paraclinique : ${esc(err.message)}.</div>`;
  });
})();
