(function () {
  "use strict";

  const BASE = "donnees/poste_v2/";
  let CATALOGUE = null;
  let MOLECULES = null;
  let ELEMENTAIRE = null;
  let GLOSSAIRE = null;
  let TERM_RE = null;
  const CACHE_PARTIES = {};

  const state = {
    vue: "dossier",
    partie: "p2",
    patho: "insuffisance_cardiaque_fe_preservee",
    sysElem: "cardiovasculaire",
    mol: "dapagliflozine",
    terrain: "t_std",
    lettre: "TOUS",
    recherche: "",
  };

  const FEU_LABEL = { ci: "ÉVITER", pr: "ADAPTER", ok: "OK" };
  const TERRAIN_ALIAS = { std: "t_std", grossesse: "t_gross", allaitement: "t_allait", dfg: "t_dfg", foie: "t_foie", age: "t_age" };
  const TERRAIN_TITRES = {
    t_std: "Alerte clinique principale",
    t_gross: "Alerte terrain · Grossesse",
    t_dfg: "Alerte terrain · Rein (DFG < 30)",
    t_foie: "Alerte terrain · Foie (Child-Pugh C)",
    t_age: "Alerte terrain · Sujet âgé (> 75 ans)",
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

  function preparerRegexGlossaire() {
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

  function ouvrirWhy(titre, defTxt, logTxt, mnTxt) {
    document.getElementById("why-titre").textContent = titre;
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
        const item = GLOSSAIRE[b.dataset.whyKey];
        if (item) ouvrirWhy(`Clé pharmacologique · ${item.terme}`, item.definition, item.logique, item.mnemo);
      });
    });
  }

  async function chargerPartie(pid) {
    if (CACHE_PARTIES[pid]) return CACHE_PARTIES[pid];
    const resp = await fetch(`${BASE}parties/${pid}.json`);
    if (!resp.ok) throw new Error(`Impossible de charger ${pid}`);
    CACHE_PARTIES[pid] = await resp.json();
    return CACHE_PARTIES[pid];
  }

  function renderBarreHaut() {
    document.getElementById("btn-elementaire").classList.toggle("on", state.vue === "elementaire");
    document.getElementById("btn-cat-dci").classList.toggle("on", state.vue === "catalogue");
    const bar = document.getElementById("bar-parties");
    bar.innerHTML = CATALOGUE.parties
      .map(
        (p) =>
          `<button type="button" class="p-btn${state.vue === "dossier" && state.partie === p.id ? " on" : ""}" data-pid="${esc(p.id)}">${esc(p.titre)}</button>`
      )
      .join("");
    bar.querySelectorAll(".p-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        state.vue = "dossier";
        state.partie = btn.dataset.pid;
        state.lettre = "TOUS";
        const pObj = CATALOGUE.parties.find((x) => x.id === state.partie);
        const premier = pObj && pObj.groupes[0] && pObj.groupes[0].items[0];
        if (premier) state.patho = premier.id;
        renderBarreHaut();
        renderIndex();
        await renderVuePrincipale();
      });
    });
  }

  function renderFiltreLettres(pObj) {
    const box = document.getElementById("vdc-filtre");
    const lettres = new Set();
    (pObj.groupes || []).forEach((g) => (g.items || []).forEach((it) => lettres.add(it.lettre)));
    const ordre = ["TOUS", ...Array.from(lettres)];
    box.innerHTML = ordre
      .map(
        (l) =>
          `<button type="button" class="vdc-chip${state.lettre === l ? " on" : ""}" data-l="${esc(l)}">${l === "TOUS" ? "Tous" : esc(l)}</button>`
      )
      .join("");
    box.querySelectorAll(".vdc-chip").forEach((b) => {
      b.addEventListener("click", () => {
        state.lettre = b.dataset.l;
        renderIndex();
      });
    });
  }

  function renderIndex() {
    const pObj = CATALOGUE.parties.find((x) => x.id === state.partie) || CATALOGUE.parties[0];
    document.getElementById("idx-titre").textContent = `${pObj.titre} · Index VIT DIT CAFé`;
    renderFiltreLettres(pObj);

    const q = norm(state.recherche);
    const listEl = document.getElementById("idx-liste");
    const htmlParts = [];
    let count = 0;

    (pObj.groupes || []).forEach((g) => {
      const filtres = (g.items || []).filter((it) => {
        if (state.lettre !== "TOUS" && it.lettre !== state.lettre) return false;
        if (q && !norm(it.nom + " " + it.cim + " " + g.organe).includes(q)) return false;
        return true;
      });
      if (!filtres.length) return;
      htmlParts.push(`<div class="idx-ch">${esc(g.organe)}</div>`);
      filtres.forEach((it) => {
        count += 1;
        htmlParts.push(
          `<button type="button" class="idx-btn${state.vue === "dossier" && state.patho === it.id ? " on" : ""}" data-patho="${esc(it.id)}">` +
            `<span class="vdc" style="--vc:${esc(it.couleur || "#9f1239")}">${esc(it.lettre)}</span>` +
            `<span>${esc(it.nom)}</span></button>`
        );
      });
    });

    if (!count) {
      htmlParts.push(`<div class="idx-leg">Aucune pathologie ne correspond au filtre actif dans cette partie ; essayez un autre mot-clé ou ouvrez le Catalogue 311 DCI.</div>`);
    }

    listEl.innerHTML = htmlParts.join("");
    listEl.querySelectorAll(".idx-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        state.vue = "dossier";
        state.patho = btn.dataset.patho;
        renderBarreHaut();
        listEl.querySelectorAll(".idx-btn").forEach((x) => x.classList.toggle("on", x === btn));
        await renderVuePrincipale();
      });
    });
  }

  function renderInspecteur() {
    const m = MOLECULES[state.mol] || Object.values(MOLECULES)[0];
    if (!m) return;
    document.getElementById("i-nom").textContent = m.dci;
    document.getElementById("i-sub").textContent = `${m.marque} · ${m.classe}`;
    document.getElementById("i-pk").innerHTML = (m.pk || [])
      .map(([k, v]) => `<div class="pk-cell"><small>${esc(k)}</small><b>${esc(v)}</b></div>`)
      .join("");
    document.getElementById("i-mec").innerHTML = lierTermes(m.mecanisme);
    document.getElementById("i-poso").innerHTML = lierTermes(m.posologie);

    const tObj = (m.terrains && m.terrains[state.terrain]) || m.terrains.t_std;
    document.getElementById("i-alerte-titre").textContent = TERRAIN_TITRES[state.terrain] || "Alerte terrain active";
    document.getElementById("i-alerte").innerHTML = lierTermes(tObj ? tObj.alerte : m.piege);

    const ciEi = [...(m.ci || []).slice(0, 2), ...(m.ei || []).slice(0, 2)];
    document.getElementById("i-ci-ei").innerHTML = ciEi.map((x) => `<li>${lierTermes(x)}</li>`).join("");
    document.getElementById("i-badge").textContent = m.verifie_aips ? "Posologie vérifiée AIPS" : "Référence Compendium CH";
    brancherTermes(document.querySelector(".insp"));
  }

  function renderElementaire() {
    const sysObj = ELEMENTAIRE[state.sysElem] || Object.values(ELEMENTAIRE)[0];
    if (!sysObj) return;
    const premierDci = sysObj.axes[0] && sysObj.axes[0].dci_exemples && sysObj.axes[0].dci_exemples[0];
    if (premierDci && MOLECULES[premierDci]) state.mol = premierDci;

    const sysBtns = Object.values(ELEMENTAIRE)
      .map(
        (s) =>
          `<button type="button" class="sys-el-btn${s.id === sysObj.id ? " on" : ""}" data-sid="${esc(s.id)}">${esc(s.titre.replace("0. Pharmacologie Élémentaire — ", ""))}</button>`
      )
      .join("");

    const rows = sysObj.axes
      .map(
        (ax, idx) =>
          `<tr>` +
          `<td><strong>${esc(ax.axe)}</strong></td>` +
          `<td><strong>${esc(ax.classe)}</strong><br><small>${esc(ax.sous_classes)}</small></td>` +
          `<td>${lierTermes(ax.pourquoi_classe)}<br><button type="button" class="why-btn" data-el-idx="${idx}">Pourquoi cette classe ? · Mnémo</button></td>` +
          `<td>${(ax.dci_exemples || [])
            .filter((mid) => MOLECULES[mid])
            .map((mid) => `<button type="button" class="why-term" data-dci-pick="${esc(mid)}">${esc(MOLECULES[mid].dci)}</button>`)
            .join(" · ")}</td>` +
          `</tr>`
      )
      .join("");

    const zone = document.getElementById("zone-principale");
    zone.innerHTML =
      `<header class="head-patho"><div>` +
      `<div class="sur">Prémisse Obligatoire en Amont · Classification Logico-Déductive des 14 Systèmes</div>` +
      `<h1>${esc(sysObj.titre)}</h1>` +
      `<p>${lierTermes(sysObj.logique_globale)}</p></div>` +
      `<div class="badges-hp"><span class="b-chip">Mnémo ${esc(sysObj.mnemo_code)}</span><span class="b-chip">${sysObj.axes.length} familles clés</span></div></header>` +
      `<section class="bloc"><div class="bloc-t"><h2>Choisir le système à maîtriser avant les pathologies</h2><span>14 systèmes disponibles</span></div>` +
      `<div class="sys-tabs-el">${sysBtns}</div>` +
      `<div class="mnemo-hero"><div class="mnemo-code">${esc(sysObj.mnemo_code)}</div><p>${lierTermes(sysObj.mnemo_explication)}</p></div>` +
      `<table class="el-tab"><thead><tr><th>Axe logique</th><th>Classe et sous-classes</th><th>Pourquoi cette classe existe</th><th>DCI AIPS (cliquer)</th></tr></thead><tbody>${rows}</tbody></table></section>`;

    zone.querySelectorAll(".sys-el-btn").forEach((b) => {
      b.addEventListener("click", () => {
        state.sysElem = b.dataset.sid;
        renderElementaire();
      });
    });
    zone.querySelectorAll("[data-el-idx]").forEach((b) => {
      b.addEventListener("click", () => {
        const ax = sysObj.axes[Number(b.dataset.elIdx)];
        if (ax) ouvrirWhy(`${ax.classe} (${ax.axe})`, ax.cible_exacte, ax.pourquoi_classe, ax.mnemo_classe);
      });
    });
    zone.querySelectorAll("[data-dci-pick]").forEach((b) => {
      b.addEventListener("click", () => {
        state.mol = b.dataset.dciPick;
        renderInspecteur();
      });
    });
    brancherTermes(zone);
    renderInspecteur();
  }

  function renderCatalogueDci() {
    const zone = document.getElementById("zone-principale");
    const q = norm(state.recherche);
    const items = Object.values(MOLECULES)
      .filter((m) => !q || norm(`${m.dci} ${m.marque} ${m.classe} ${m.systeme}`).includes(q))
      .sort((a, b) => a.dci.localeCompare(b.dci, "fr"));

    zone.innerHTML =
      `<header class="head-patho"><div>` +
      `<div class="sur">Compendium Suisse · Base AIPS Swissmedic</div>` +
      `<h1>Catalogue des ${items.length} DCI vérifiées</h1>` +
      `<p>Cliquez sur n'importe quelle carte DCI pour afficher immédiatement sa fiche pharmacocinétique, sa posologie suisse et son alerte terrain dans l'Inspecteur à droite.</p>` +
      `</div><div class="badges-hp"><span class="b-chip">${items.length} / ${CATALOGUE.meta.total_molecules} DCI</span></div></header>` +
      `<section class="bloc"><div class="bloc-t"><h2>Molécules suisses classées par ordre alphabétique</h2><span>Cliquer une carte actualise l'Inspecteur AIPS</span></div>` +
      `<div class="mol-grid">` +
      items
        .map(
          (m) =>
            `<button type="button" class="mol-card${state.mol === m.id ? " on" : ""}" data-mol="${esc(m.id)}">` +
            `<span class="mc-cls">${esc(m.classe.slice(0, 26))}</span>` +
            `<span class="mc-dci">${esc(m.dci)}</span>` +
            `<span class="mc-ch">${esc(m.marque)}</span>` +
            `<span class="mc-dose">${esc(m.dose_courte)}</span></button>`
        )
        .join("") +
      `</div></section>`;

    zone.querySelectorAll(".mol-card").forEach((card) => {
      card.addEventListener("click", () => {
        state.mol = card.dataset.mol;
        zone.querySelectorAll(".mol-card").forEach((c) => c.classList.toggle("on", c === card));
        renderInspecteur();
      });
    });
  }

  async function renderVuePrincipale() {
    if (state.vue === "elementaire") {
      renderElementaire();
      return;
    }
    if (state.vue === "catalogue") {
      renderCatalogueDci();
      renderInspecteur();
      return;
    }

    const dossiers = await chargerPartie(state.partie);
    let d = dossiers[state.patho];
    if (!d) {
      const k0 = Object.keys(dossiers)[0];
      d = dossiers[k0];
      state.patho = k0;
    }
    if (!d) return;

    if (!d.molecules.includes(state.mol) && d.molecules.length) {
      state.mol = d.molecules[0];
    }

    const sysKey = d.systeme_id || "cardiovasculaire";
    const elemSys = ELEMENTAIRE[sysKey] || ELEMENTAIRE.cardiovasculaire;
    const couleursLigne = ["#0f6b4b", "#1d4ed8", "#9f1239"];

    const molCardsHtml = d.molecules
      .map((mid) => MOLECULES[mid])
      .filter(Boolean)
      .map(
        (m) =>
          `<button type="button" class="mol-card${state.mol === m.id ? " on" : ""}" data-mol="${esc(m.id)}">` +
          `<span class="mc-cls">${esc(m.classe.slice(0, 24))}</span>` +
          `<span class="mc-dci">${esc(m.dci)}</span>` +
          `<span class="mc-ch">${esc(m.marque)}</span>` +
          `<span class="mc-dose">${esc(m.dose_courte)}</span></button>`
      )
      .join("");

    const colHtml = (items) =>
      (items || [])
        .map((it) => `<div class="sec-item"><b>${esc(it.titre)}</b><p>${lierTermes(it.texte)}</p></div>`)
        .join("");

    const terrainsKeys = ["t_gross", "t_allait", "t_dfg", "t_foie", "t_age"];
    const terrHtml = terrainsKeys
      .map((tk) => {
        const t = d.terrains[tk];
        if (!t) return "";
        const actif = state.terrain === tk ? " focus-t" : "";
        return (
          `<div class="t-box${actif}" data-tbox="${esc(tk)}">` +
          `<div class="th"><b>${esc(t.label)}</b><span class="feu ${esc(t.feu)}">${esc(FEU_LABEL[t.feu] || "ADAPTER")}</span></div>` +
          `<p>${lierTermes(t.texte)}</p></div>`
        );
      })
      .join("");

    const zone = document.getElementById("zone-principale");
    zone.innerHTML =
      `<div class="premisse-bar">` +
      `<p><strong>Prémisse en amont (${esc(elemSys.mnemo_code)}) :</strong> ${esc(elemSys.mnemo_explication)}</p>` +
      `<button type="button" class="premisse-go" id="btn-go-elem">Ouvrir la Pharmacologie Élémentaire</button></div>` +
      `<header class="head-patho"><div>` +
      `<div class="sur">${esc(d.systeme)} · ${esc(d.organe)} · Mécanisme ${esc(d.lettre)}</div>` +
      `<h1>${esc(d.nom)}</h1>` +
      `<p>${lierTermes(d.resume)}</p></div>` +
      `<div class="badges-hp"><span class="b-chip">CIM-10 ${esc(d.cim)}</span><span class="b-chip">SSP ${esc((d.ssp || []).join(" · "))}</span></div></header>` +
      `<section class="bloc"><div class="bloc-t"><h2>1. Escalier des lignes thérapeutiques suisses</h2><span>Cliquer « Pourquoi ce choix ? » pour la logique et le mnémotechnique</span></div>` +
      `<div class="lignes-3">` +
      d.lignes
        .map(
          (l, i) =>
            `<div class="lig" style="--lc:${couleursLigne[i % 3]}"><div class="lt">${esc(l.etiquette)}</div><h3>${esc(l.titre)}</h3><p>${lierTermes(l.texte)}</p>` +
            `<button type="button" class="why-btn" data-ligne-idx="${i}">Pourquoi ce choix ? · Mnémo</button></div>`
        )
        .join("") +
      `</div></section>` +
      `<section class="bloc"><div class="bloc-t"><h2>2. Molécules phares suisses (cliquer une carte actualise l'Inspecteur AIPS)</h2><span>${d.molecules.length} DCI vérifiées Swissmedic</span></div>` +
      `<div class="mol-grid">${molCardsHtml}</div></section>` +
      `<section class="bloc"><div class="bloc-t"><h2>3. Matrice critique : À savoir · Associations à éviter · Potentialisations utiles</h2><span>Priorité absolue EFMH</span></div>` +
      `<div class="sec-3">` +
      `<div class="sec-col amb"><h3>À savoir et surveiller</h3>${colHtml(d.matrice.col_savoir)}</div>` +
      `<div class="sec-col red"><h3>Associations à éviter</h3>${colHtml(d.matrice.col_eviter)}</div>` +
      `<div class="sec-col grn"><h3>Potentialisations utiles</h3>${colHtml(d.matrice.col_synergie)}</div>` +
      `</div></section>` +
      `<section class="bloc"><div class="bloc-t"><h2>4. Adaptations par terrain (cliquer un filtre en haut met le terrain en surbrillance)</h2><span>Feu tricolore clinique</span></div>` +
      `<div class="terr-5">${terrHtml}</div></section>`;

    document.getElementById("btn-go-elem").addEventListener("click", () => {
      state.sysElem = sysKey;
      state.vue = "elementaire";
      renderBarreHaut();
      renderElementaire();
    });

    zone.querySelectorAll("[data-ligne-idx]").forEach((b) => {
      b.addEventListener("click", () => {
        const l = d.lignes[Number(b.dataset.ligneIdx)];
        if (l) ouvrirWhy(`${l.etiquette} — ${l.titre}`, l.texte, l.pourquoi, l.mnemo);
      });
    });

    zone.querySelectorAll(".mol-card").forEach((card) => {
      card.addEventListener("click", () => {
        state.mol = card.dataset.mol;
        zone.querySelectorAll(".mol-card").forEach((c) => c.classList.toggle("on", c === card));
        renderInspecteur();
      });
    });

    brancherTermes(zone);
    renderInspecteur();
    return d;
  }

  function appliquerTerrain(t) {
    state.terrain = t;
    document.querySelectorAll(".t-pill").forEach((b) => b.classList.toggle("on", b.dataset.terrain === t));
    document.querySelectorAll(".t-box").forEach((box) => box.classList.toggle("focus-t", box.dataset.tbox === t));
    renderInspecteur();
  }

  async function init() {
    const [catResp, molResp, elemResp, glResp] = await Promise.all([
      fetch(`${BASE}catalogue.json`),
      fetch(`${BASE}molecules_aips.json`),
      fetch(`${BASE}elementaire.json`),
      fetch(`${BASE}glossaire_why.json`),
    ]);
    CATALOGUE = await catResp.json();
    MOLECULES = await molResp.json();
    ELEMENTAIRE = await elemResp.json();
    GLOSSAIRE = await glResp.json();
    preparerRegexGlossaire();

    const h = new URLSearchParams((location.hash || "").slice(1));
    if (h.get("vue") === "elementaire") state.vue = "elementaire";
    if (h.get("catalogue") === "1") state.vue = "catalogue";
    if (h.get("sys") && ELEMENTAIRE[h.get("sys")]) state.sysElem = h.get("sys");
    if (h.get("partie") && CATALOGUE.parties.some((p) => p.id === h.get("partie"))) {
      state.partie = h.get("partie");
    }
    if (h.get("patho")) state.patho = h.get("patho");
    if (h.get("mol") && MOLECULES[h.get("mol")]) state.mol = h.get("mol");
    if (h.get("terrain")) {
      const rawT = h.get("terrain");
      state.terrain = TERRAIN_ALIAS[rawT] || rawT;
    }

    document.querySelectorAll(".t-pill").forEach((b) => {
      b.addEventListener("click", () => appliquerTerrain(b.dataset.terrain));
    });

    document.getElementById("btn-elementaire").addEventListener("click", () => {
      state.vue = state.vue === "elementaire" ? "dossier" : "elementaire";
      renderBarreHaut();
      renderVuePrincipale();
    });

    document.getElementById("btn-cat-dci").addEventListener("click", async () => {
      state.vue = state.vue === "catalogue" ? "dossier" : "catalogue";
      renderBarreHaut();
      await renderVuePrincipale();
    });

    document.getElementById("btn-close-why").addEventListener("click", () => {
      document.getElementById("dlg-why").close();
    });

    document.getElementById("champ-recherche").addEventListener("input", () => {
      state.recherche = document.getElementById("champ-recherche").value || "";
      renderIndex();
      if (state.vue === "catalogue") renderCatalogueDci();
    });

    renderBarreHaut();
    renderIndex();
    const dossierActif = await renderVuePrincipale();
    appliquerTerrain(state.terrain);

    if (h.get("why") && dossierActif && state.vue === "dossier") {
      const m = /^ligne(\d+)$/.exec(h.get("why"));
      if (m) {
        const l = dossierActif.lignes[Number(m[1])];
        if (l) ouvrirWhy(`${l.etiquette} — ${l.titre}`, l.texte, l.pourquoi, l.mnemo);
      }
    }
  }

  init().catch((err) => {
    document.getElementById("zone-principale").innerHTML =
      `<div class="chargement">Une erreur technique empêche le chargement des données pharmacologiques : ${esc(err.message)}.</div>`;
  });
})();
