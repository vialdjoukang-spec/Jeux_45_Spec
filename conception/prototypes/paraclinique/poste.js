(function () {
  "use strict";

  const BASE = "donnees/poste_v2/";
  let CATALOGUE = null;
  let PREMISSE = null;
  let GLOSSAIRE = null;
  let TERM_RE = null;
  const CACHE_PILIERS = {};

  const state = {
    vue: "fiche",
    pilier: "biologie",
    id: "bio_gazometrie_arterielle_kpa",
    profilIdx: 0,
    recherche: "",
  };

  const NIVEAUX_5 = [
    ["ultra_frequents", "1. Ultra-fréquents", "#b91c1c"],
    ["frequents", "2. Fréquents", "#0c7c59"],
    ["moins_frequents", "3. Moins fréquents", "#9a4e08"],
    ["rares_efmh", "4. Rares à connaître (EFMH)", "#6d28d9"],
    ["pieges", "5. Les pièges", "#334155"],
  ];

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

  function preparerRegex() {
    const keys = Object.keys(GLOSSAIRE || {}).sort((a, b) => b.length - a.length);
    if (!keys.length) return;
    const escaped = keys.map((k) => k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    TERM_RE = new RegExp(`(?<![A-Za-zÀ-ÿ0-9])(${escaped.join("|")})(?![A-Za-zÀ-ÿ0-9])`, "gi");
  }

  function lierTermes(texte) {
    const safe = esc(texte);
    if (!TERM_RE) return safe;
    return safe.replace(TERM_RE, (m) => {
      const k = m.toLowerCase();
      if (!GLOSSAIRE[k]) return m;
      return `<button type="button" class="why-term" data-why-key="${esc(k)}">${m} ?</button>`;
    });
  }

  function ouvrirWhy(titre, defTxt, logTxt, mnTxt, l1, l2, l3) {
    document.getElementById("why-titre").textContent = titre;
    document.getElementById("why-l1").textContent = l1 || "Définition sémiologique";
    document.getElementById("why-l2").textContent = l2 || "Logique déductive (Pourquoi ?)";
    document.getElementById("why-l3").textContent = l3 || "Mnémotechnique / Critère discriminant";
    document.getElementById("why-def").textContent = defTxt;
    document.getElementById("why-log").textContent = logTxt;
    document.getElementById("why-mn").textContent = mnTxt;
    const dlg = document.getElementById("dlg-why");
    if (!dlg.open) dlg.showModal();
  }

  function brancherTermes(root) {
    root.querySelectorAll(".why-term").forEach((b) => {
      b.addEventListener("click", (ev) => {
        ev.stopPropagation();
        const it = GLOSSAIRE[b.dataset.whyKey];
        if (it) ouvrirWhy(`Clé sémiologique · ${it.terme}`, it.definition, it.logique, it.mnemo);
      });
    });
  }

  async function chargerPilier(pid) {
    if (CACHE_PILIERS[pid]) return CACHE_PILIERS[pid];
    const r = await fetch(`${BASE}pilier_${pid}.json`);
    if (!r.ok) throw new Error(`Impossible de charger le pilier ${pid}`);
    CACHE_PILIERS[pid] = await r.json();
    return CACHE_PILIERS[pid];
  }

  function renderPiliers() {
    document.getElementById("btn-premisse").classList.toggle("on", state.vue === "premisse");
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
        await renderVue();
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
          `<button type="button" class="ex-btn${state.vue === "fiche" && state.id === it.id ? " on" : ""}" data-id="${esc(it.id)}">` +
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
        state.vue = "fiche";
        state.id = b.dataset.id;
        state.profilIdx = 0;
        renderPiliers();
        listEl.querySelectorAll(".ex-btn").forEach((x) => x.classList.toggle("on", x === b));
        await renderVue();
      });
    });
  }

  function renderPremisse() {
    const pr = PREMISSE[`p_${state.pilier}`] || PREMISSE[state.pilier] || PREMISSE.p_biologie;
    const desk = document.getElementById("zone-fiche");
    desk.innerHTML =
      `<header class="ex-head"><div>` +
      `<div class="sur">Prémisse Directe en Amont · Méthode d'Interprétation Logico-Déductive</div>` +
      `<h1>${esc(pr.titre)}</h1>` +
      `<p>${lierTermes(pr.logique_globale)}</p></div>` +
      `<div class="secu-4"><div class="s-pill"><small>Clé mentale</small><b>${esc(pr.mnemo_code)}</b></div>` +
      `<div class="s-pill"><small>Méthode</small><b>Pas à pas · 5 paliers</b></div></div></header>` +
      `<section class="panel"><div class="panel-h"><h2>Architecture de rétention immédiate</h2><span>À maîtriser avant chaque examen</span></div>` +
      `<div class="syn-box"><div class="syn-code">${esc(pr.mnemo_code)}</div><p>${lierTermes(pr.mnemo_explication)}</p></div></section>` +
      `<section class="panel"><div class="panel-h"><h2>Les règles élémentaires de ce pilier</h2><span>Cliquer sur un terme souligné ouvre son explication</span></div>` +
      `<div class="prem-grid">${pr.regles
        .map(
          (r) =>
            `<div class="prem-card"><small>${esc(r.axe)}</small><h3>${esc(r.classe)}</h3>` +
            `<p>${lierTermes(r.logique)}</p><p><strong>Mnémotechnique :</strong> ${lierTermes(r.mnemo)}</p></div>`
        )
        .join("")}</div>` +
      `<div class="btn-row"><button type="button" class="btn-cas" id="btn-back-fiche">Ouvrir la fiche d'examen sélectionnée →</button></div></section>`;

    document.getElementById("btn-back-fiche").addEventListener("click", async () => {
      state.vue = "fiche";
      renderPiliers();
      renderListe();
      await renderVue();
    });
    brancherTermes(desk);
  }

  function renderProfilBox(f) {
    const profs = f.profils || [];
    const p = profs[state.profilIdx] || profs[0];
    if (!p) return;
    document.getElementById("p-voir").innerHTML = lierTermes(p.voir);
    document.getElementById("p-prouve").innerHTML = lierTermes(p.prouve);
    document.getElementById("p-geste").innerHTML = lierTermes(p.geste);
    brancherTermes(document.getElementById("zone-profil-grid"));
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

  async function renderVue() {
    if (state.vue === "premisse") {
      renderPremisse();
      return null;
    }

    const data = await chargerPilier(state.pilier);
    let f = data[state.id];
    if (!f) {
      const k0 = Object.keys(data)[0];
      f = data[k0];
      state.id = k0;
    }
    if (!f) return null;

    const pr = PREMISSE[`p_${state.pilier}`] || PREMISSE[state.pilier] || PREMISSE.p_biologie;
    const hc = f.methode_hyperclarte || {};
    const anoms = hc.anomalies_elementaires || [];
    const syn = hc.regroupement_syndromique || {};
    const g5 = hc.gradation_5_niveaux || {};

    const g5Html = NIVEAUX_5.map(([cle, label, coul]) => {
      const list = g5[cle] || [];
      if (!list.length) return "";
      return (
        `<div class="g5-row" style="--gc:${coul}">` +
        `<div class="g5-tag">${esc(label)}</div>` +
        `<div class="g5-pills">${list
          .map(
            (dx, idx) =>
              `<button type="button" class="dx-pill" data-g5-cle="${esc(cle)}" data-g5-idx="${idx}">${esc(dx.nom)} ?</button>`
          )
          .join("")}</div></div>`
      );
    }).join("");

    const desk = document.getElementById("zone-fiche");
    desk.innerHTML =
      `<div class="premisse-bar">` +
      `<p><strong>Prémisse en amont (${esc(pr.mnemo_code)}) :</strong> ${esc(pr.mnemo_explication)}</p>` +
      `<button type="button" class="premisse-go" id="btn-go-prem">Ouvrir la Prémisse du Pilier</button></div>` +
      `<header class="ex-head"><div>` +
      `<div class="sur">${esc(f.sur)}</div>` +
      `<h1>${esc(f.nom_long || f.titre)}</h1>` +
      `<p>${lierTermes(f.resume)}</p></div>` +
      `<div class="secu-4">${(f.securite || [])
        .map(([k, v]) => `<div class="s-pill"><small>${esc(k)}</small><b>${esc(v)}</b></div>`)
        .join("")}</div></header>` +
      `<section class="panel"><div class="panel-h"><h2>1. Méthode pas-à-pas : Anomalies élémentaires → Syndrome → Gradation en 5 paliers</h2><span>Cliquer sur chaque puce ouvre l'explication logico-déductive</span></div>` +
      `<div class="hc-step"><div class="hc-lbl">Étape A · Identifier les anomalies élémentaires (cliquer)</div>` +
      `<div class="anom-grid">${anoms
        .map(
          (a, i) =>
            `<button type="button" class="anom-btn" data-anom-idx="${i}"><small>${esc(a.code)} · Anomalie élémentaire</small><b>${esc(a.terme)}</b><span>Cliquer : Pourquoi ? · Mnémo →</span></button>`
        )
        .join("")}</div></div>` +
      `<div class="hc-step"><div class="hc-lbl">Étape B · Regroupement syndromique et mnémotechnique</div>` +
      `<div class="syn-box"><div class="syn-code">${esc(syn.mnemo_code || "A → S → 5P")}</div><div>` +
      `<p><strong>${esc(syn.titre || "Regroupement syndromique")} :</strong> ${lierTermes(syn.formule_logique || "")}</p>` +
      `<p>${lierTermes(syn.mnemo_detail || "")}</p></div></div></div>` +
      `<div class="hc-step"><div class="hc-lbl">Étape C · Gradation étiologique stricte en 5 paliers (cliquer un diagnostic)</div>` +
      `<div class="grad-5">${g5Html}</div></div></section>` +
      `<section class="panel"><div class="panel-h"><h2>2. Séquence de prescription et règle Smarter Medicine Suisse</h2><span>Décision avant examen</span></div>` +
      `<div class="frise-3">` +
      `<div class="f-card c1"><div class="ft">1re intention</div><p>${lierTermes(f.frise.premiere_intention)}</p></div>` +
      `<div class="f-card c2"><div class="ft">Étalon-or (Gold standard)</div><p>${lierTermes(f.frise.etalon_or)}</p></div>` +
      `<div class="f-card c3"><div class="ft">À éviter (Smarter Medicine)</div><p>${lierTermes(f.frise.smarter_medicine)}</p></div>` +
      `</div></section>` +
      `<section class="panel"><div class="panel-h"><h2>3. Lecture systématique en 4 étapes et jauges des normes suisses (SI)</h2><span>Méthode reproductible</span></div>` +
      `<div class="split-2"><div class="steps">${(f.etapes || [])
        .map(
          (st, i) =>
            `<div class="step"><span class="sn">${i + 1}</span><div><b>${esc(st.titre)}</b><p>${lierTermes(st.texte)}</p></div></div>`
        )
        .join("")}</div>` +
      `<div class="gauges">${(f.jauges || [])
        .map(
          (g) =>
            `<div class="g-row"><div class="g-top"><b>${esc(g.nom)}</b><span>${esc(g.norme)}</span></div>` +
            `<div class="g-bar"><i></i></div><p>${lierTermes(g.seuil_note)}</p></div>`
        )
        .join("")}</div></div></section>` +
      `<section class="panel"><div class="panel-h"><h2>4. Matrice interactive de profils diagnostiques et Radar des pièges</h2><span>Normal versus Pathologique</span></div>` +
      `<div class="prof-tabs" role="tablist">${(f.profils || [])
        .map(
          (prItem, i) =>
            `<button type="button" class="prof-btn${i === state.profilIdx ? " on" : ""}" data-idx="${i}">${esc(prItem.nom)}</button>`
        )
        .join("")}</div>` +
      `<div class="prof-grid" id="zone-profil-grid">` +
      `<div class="prof-box"><small>Ce que montre l'examen</small><p id="p-voir"></p></div>` +
      `<div class="prof-box"><small>Ce que cela prouve</small><p id="p-prouve"></p></div>` +
      `<div class="prof-box"><small>Geste immédiat et suite</small><p id="p-geste"></p></div>` +
      `</div>` +
      `<div class="btn-row">` +
      `<button type="button" class="btn-cas" id="btn-open-cas">Ouvrir le cas chiffré et les repères suisses</button>` +
      `<button type="button" class="btn-cas" id="btn-open-calcs">Ouvrir les ${(CATALOGUE.calculateurs || []).length} formules et critères SI</button>` +
      `</div>` +
      `<div class="radar-2" style="margin-top:11px;">` +
      `<div class="rad fp"><h3>Faux positifs et artéfacts</h3><ul>${(f.radar.faux_positifs || []).map((x) => `<li>${lierTermes(x)}</li>`).join("")}</ul></div>` +
      `<div class="rad fn"><h3>Faux négatifs et pièges masqués</h3><ul>${(f.radar.faux_negatifs || []).map((x) => `<li>${lierTermes(x)}</li>`).join("")}</ul></div>` +
      `</div></section>`;

    renderProfilBox(f);

    document.getElementById("btn-go-prem").addEventListener("click", () => {
      state.vue = "premisse";
      renderPiliers();
      renderPremisse();
    });

    desk.querySelectorAll("[data-anom-idx]").forEach((b) => {
      b.addEventListener("click", () => {
        const a = anoms[Number(b.dataset.anomIdx)];
        if (a) ouvrirWhy(`${a.code} · ${a.terme}`, a.definition, a.logique, a.mnemo);
      });
    });

    desk.querySelectorAll("[data-g5-cle]").forEach((b) => {
      b.addEventListener("click", () => {
        const cle = b.dataset.g5Cle;
        const item = (g5[cle] || [])[Number(b.dataset.g5Idx)];
        const niv = NIVEAUX_5.find((x) => x[0] === cle);
        if (item) {
          ouvrirWhy(
            `${niv ? niv[1] : "Diagnostic"} — ${item.nom}`,
            `Ce diagnostic appartient au palier « ${niv ? niv[1] : cle} » lors de l'interprétation de ${f.titre}.`,
            item.pourquoi,
            item.discriminant,
            "Rang étiologique",
            "Mécanisme et raison (Pourquoi ?)",
            "Critère discriminant clé"
          );
        }
      });
    });

    desk.querySelectorAll(".prof-btn").forEach((b) => {
      b.addEventListener("click", () => {
        state.profilIdx = Number(b.dataset.idx);
        desk.querySelectorAll(".prof-btn").forEach((x) => x.classList.toggle("on", x === b));
        renderProfilBox(f);
      });
    });

    document.getElementById("btn-open-cas").addEventListener("click", () => ouvrirModalCas(f));
    document.getElementById("btn-open-calcs").addEventListener("click", ouvrirModalCalculateurs);
    brancherTermes(desk);
    return f;
  }

  async function init() {
    const [catR, premR, glR] = await Promise.all([
      fetch(`${BASE}catalogue.json`),
      fetch(`${BASE}premisse.json`),
      fetch(`${BASE}glossaire_why.json`),
    ]);
    CATALOGUE = await catR.json();
    PREMISSE = await premR.json();
    GLOSSAIRE = await glR.json();
    preparerRegex();

    const h = new URLSearchParams((location.hash || "").slice(1));
    if (h.get("vue") === "premisse") state.vue = "premisse";
    if (h.get("pilier") && CATALOGUE.piliers.some((p) => p.id === h.get("pilier"))) {
      state.pilier = h.get("pilier");
      const pObj = CATALOGUE.piliers.find((x) => x.id === state.pilier);
      const first = pObj && pObj.groupes[0] && pObj.groupes[0].items[0];
      if (first) state.id = first.id;
    }
    if (h.get("id")) state.id = h.get("id");

    document.getElementById("btn-premisse").addEventListener("click", async () => {
      state.vue = state.vue === "premisse" ? "fiche" : "premisse";
      renderPiliers();
      await renderVue();
    });
    document.getElementById("champ-recherche").addEventListener("input", (e) => {
      state.recherche = e.target.value || "";
      renderListe();
    });
    document.getElementById("btn-close-cas").addEventListener("click", () => {
      document.getElementById("dlg-cas").close();
    });
    document.getElementById("btn-close-why").addEventListener("click", () => {
      document.getElementById("dlg-why").close();
    });

    renderPiliers();
    renderListe();
    const f = await renderVue();

    if (h.get("why") && f && f.methode_hyperclarte) {
      const m = /^anom(\d+)$/.exec(h.get("why"));
      if (m) {
        const a = (f.methode_hyperclarte.anomalies_elementaires || [])[Number(m[1])];
        if (a) ouvrirWhy(`${a.code} · ${a.terme}`, a.definition, a.logique, a.mnemo);
      }
    }
  }

  init().catch((err) => {
    document.getElementById("zone-fiche").innerHTML =
      `<div class="chargement">Une erreur technique empêche le chargement du poste paraclinique : ${esc(err.message)}.</div>`;
  });
})();
