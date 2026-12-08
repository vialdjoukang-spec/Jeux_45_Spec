(function () {
  "use strict";

  let DATA = null;
  const state = {
    vue: "matrice",
    sysId: "sys_cardiovasculaire",
    orgId: "",
    lentilleId: "STD",
    filtreOrg: "",
  };

  function ouvrirWhy(titre, logTxt, mnTxt) {
    document.getElementById("why-titre").textContent = titre;
    document.getElementById("why-log").textContent = logTxt;
    document.getElementById("why-mn").textContent = mnTxt;
    const dlg = document.getElementById("dlg-why");
    if (!dlg.open) dlg.showModal();
  }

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

  function getSys() {
    return DATA.systemes.find((s) => s.id === state.sysId) || DATA.systemes[0];
  }

  function getOrg(sys) {
    return sys.organes.find((o) => o.id === state.orgId) || sys.organes[0];
  }

  function renderSystemes() {
    document.getElementById("btn-prem-sys").classList.toggle("on", state.vue === "premisse");
    const bar = document.getElementById("bar-systemes");
    bar.innerHTML = DATA.systemes
      .map(
        (s) =>
          `<button type="button" class="s-btn${state.sysId === s.id ? " on" : ""}" data-sid="${esc(s.id)}">${esc(s.nom)}</button>`
      )
      .join("");
    bar.querySelectorAll(".s-btn").forEach((b) => {
      b.addEventListener("click", () => {
        state.sysId = b.dataset.sid;
        const sys = getSys();
        state.orgId = sys.organes[0] ? sys.organes[0].id : "";
        state.filtreOrg = "";
        document.getElementById("champ-org").value = "";
        renderSystemes();
        renderOrganes();
        renderMatrice();
      });
    });
  }

  function renderLentilles() {
    const rapides = ["STD", "PED", "GER", "URG"];
    const bar = document.getElementById("bar-lentilles");
    const sel = document.getElementById("sel-lentilles");

    const topL = DATA.lentilles.filter((l) => rapides.includes(l.id));
    const autresL = DATA.lentilles.filter((l) => !rapides.includes(l.id));

    bar.innerHTML = topL
      .map(
        (l) =>
          `<button type="button" class="l-pill${state.lentilleId === l.id ? " on" : ""}" data-lid="${esc(l.id)}">${esc(l.nom)}</button>`
      )
      .join("");

    sel.innerHTML =
      `<option value="">Autres lentilles (${autresL.length})...</option>` +
      autresL
        .map(
          (l) =>
            `<option value="${esc(l.id)}"${state.lentilleId === l.id ? " selected" : ""}>${esc(l.nom)}</option>`
        )
        .join("");

    bar.querySelectorAll(".l-pill").forEach((b) => {
      b.addEventListener("click", () => {
        state.lentilleId = b.dataset.lid;
        sel.value = "";
        renderLentilles();
        renderMatrice();
      });
    });

    sel.onchange = () => {
      if (sel.value) {
        state.lentilleId = sel.value;
        renderLentilles();
        renderMatrice();
      }
    };
  }

  function renderOrganes() {
    const sys = getSys();
    document.getElementById("org-titre").textContent = `${sys.nom} · ${sys.organes.length} structures`;
    const q = norm(state.filtreOrg);
    const items = sys.organes.filter((o) => !q || norm(`${o.nom} ${o.nom_long}`).includes(q));
    const listEl = document.getElementById("org-liste");
    listEl.innerHTML = items
      .map(
        (o) =>
          `<button type="button" class="o-btn${state.orgId === o.id ? " on" : ""}" data-oid="${esc(o.id)}">` +
          `<span>${esc(o.nom)}</span><small>5 niveaux</small></button>`
      )
      .join("");
    listEl.querySelectorAll(".o-btn").forEach((b) => {
      b.addEventListener("click", () => {
        state.vue = "matrice";
        state.orgId = b.dataset.oid;
        renderSystemes();
        listEl.querySelectorAll(".o-btn").forEach((x) => x.classList.toggle("on", x === b));
        renderMatrice();
      });
    });
  }

  function dessinerCourbe(canvas, courbeId, unites) {
    const ctx = canvas.getContext("2d");
    const W = canvas.width;
    const H = canvas.height;
    ctx.clearRect(0, 0, W, H);
    ctx.strokeStyle = "#334155";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(34, 16);
    ctx.lineTo(34, H - 24);
    ctx.lineTo(W - 14, H - 24);
    ctx.stroke();

    ctx.fillStyle = "#334155";
    ctx.font = "700 10px sans-serif";
    ctx.fillText(unites.slice(0, 18), 6, 13);

    const k = norm(courbeId);
    if (k.includes("boucle") || k.includes("pression") || k.includes("wiggers") || k.includes("starling")) {
      // Boucle Pression-Volume normale vs ICFEr
      ctx.strokeStyle = "#1d4ed8";
      ctx.lineWidth = 2.4;
      ctx.fillStyle = "rgba(29,78,216,.12)";
      ctx.beginPath();
      ctx.rect(82, 46, 76, 102);
      ctx.fill();
      ctx.stroke();

      ctx.strokeStyle = "#be123c";
      ctx.lineWidth = 2.4;
      ctx.fillStyle = "rgba(190,18,60,.12)";
      ctx.beginPath();
      ctx.rect(144, 82, 70, 58);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#1d4ed8";
      ctx.fillText("Normal", 96, 40);
      ctx.fillStyle = "#be123c";
      ctx.fillText("Pathologique", 154, 76);
    } else if (k.includes("hbo2") || k.includes("dissociation") || k.includes("oxy")) {
      // Sigmoide HbO2 normale vs deplacee a droite
      const drawSig = (shift, col) => {
        ctx.strokeStyle = col;
        ctx.lineWidth = 2.4;
        ctx.beginPath();
        for (let i = 0; i <= 100; i += 2) {
          const x = 36 + (i / 100) * (W - 60);
          const t = (i - shift) / 14;
          const yVal = 1 / (1 + Math.exp(-t));
          const y = H - 26 - yVal * (H - 58);
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
      };
      drawSig(34, "#1d4ed8");
      drawSig(48, "#be123c");
      ctx.fillStyle = "#1d4ed8";
      ctx.fillText("Normal", 64, 42);
      ctx.fillStyle = "#be123c";
      ctx.fillText("Acidose / fièvre", 142, 118);
    } else {
      // Courbe debit-volume / reponse physiologique comparee
      ctx.strokeStyle = "#1d4ed8";
      ctx.lineWidth = 2.4;
      ctx.beginPath();
      ctx.moveTo(42, H - 26);
      ctx.quadraticCurveTo(88, 22, W - 26, H - 26);
      ctx.stroke();

      ctx.strokeStyle = "#be123c";
      ctx.lineWidth = 2.4;
      ctx.beginPath();
      ctx.moveTo(42, H - 26);
      ctx.quadraticCurveTo(96, 98, W - 36, H - 26);
      ctx.stroke();

      ctx.fillStyle = "#1d4ed8";
      ctx.fillText("Normal", 84, 40);
      ctx.fillStyle = "#be123c";
      ctx.fillText("Rupture", 148, 108);
    }
  }

  function ouvrirModalCourbes(org) {
    const dlg = document.getElementById("dlg-vis");
    const ids = org.courbes_ids && org.courbes_ids.length ? org.courbes_ids : Object.keys(DATA.courbes).slice(0, 3);
    let activeId = ids[0];

    function drawContent() {
      const c = DATA.courbes[activeId] || Object.values(DATA.courbes)[0];
      document.getElementById("vis-titre").textContent = `Module visuel sur clic — ${c.titre}`;
      const body = document.getElementById("vis-body");
      body.innerHTML =
        `<div class="crb-tabs">${ids
          .map((cid) => {
            const co = DATA.courbes[cid];
            return co
              ? `<button type="button" class="crb-btn${cid === activeId ? " on" : ""}" data-cid="${esc(cid)}">${esc(co.titre)}</button>`
              : "";
          })
          .join("")}</div>` +
        `<div class="pv-sim"><div class="pv-canvas"><canvas id="pv-cv" width="268" height="196"></canvas></div>` +
        `<div><p>${esc(c.explication)}</p>` +
        `<p>La courbe bleue illustre le comportement physiologique de référence tandis que la courbe rouge représente le décalage pathologique observé en clinique.</p>` +
        `<p>Ce module reste rangé sur clic afin que la matrice causale principale demeure parfaitement lisible.</p></div></div>`;

      dessinerCourbe(document.getElementById("pv-cv"), c.id, c.unites || "SI");
      body.querySelectorAll(".crb-btn").forEach((b) => {
        b.addEventListener("click", () => {
          activeId = b.dataset.cid;
          drawContent();
        });
      });
    }

    drawContent();
    dlg.showModal();
  }

  function ouvrirModal3D(org) {
    const dlg = document.getElementById("dlg-vis");
    const ancre = DATA.ancres3d[`a_${org.ancre3d}`] || DATA.ancres3d[org.ancre3d] || Object.values(DATA.ancres3d)[0];
    document.getElementById("vis-titre").textContent = `Repère 3D anatomique — ${org.nom}`;
    const sonsHtml = (org.sons_ids || [])
      .map((sid) => DATA.sons[sid])
      .filter(Boolean)
      .map(
        (s) =>
          `<p><strong>Auscultation (${esc(s.nom)} · ${esc(s.foyer)}) :</strong> Le clinicien écoute ce bruit caractéristique au foyer indiqué.</p>` +
          `<audio controls src="${esc(s.fichier)}" style="width:100%;margin-bottom:8px;"></audio>`
      )
      .join("");

    document.getElementById("vis-body").innerHTML =
      `<p><strong>Zone anatomique 3D :</strong> ${esc(ancre ? ancre.label : org.nom_long)}.</p>` +
      `<ul class="rep-ul">${((ancre && ancre.reperes) || []).map((r) => `<li>${esc(r)}</li>`).join("")}</ul>` +
      sonsHtml +
      `<a class="btn-3d-ext" href="../moteur/reseau3d.html#tetrade.json">Ouvrir le Corps 3D rotatif</a>`;
    dlg.showModal();
  }

  function renderPremisseSys(sys) {
    const pr = sys.premisse_systeme;
    const zone = document.getElementById("zone-matrice");
    zone.innerHTML =
      `<header class="org-head"><div>` +
      `<div class="sur">Prémisse Directe en Amont · Lois Fondamentales du Système ${esc(sys.nom)}</div>` +
      `<h1>${esc(pr.titre)}</h1>` +
      `<p>${esc(pr.logique)}</p></div>` +
      `<div class="vis-btns"><button type="button" class="btn-vis pri" id="btn-ret-mat">Ouvrir la Matrice par organe →</button></div></header>` +
      `<section class="panel"><div class="panel-h"><h2>Mnémotechnique directeur (${esc(pr.code)})</h2><span>À maîtriser avant chaque organe</span></div>` +
      `<p style="margin:0;font-size:13.6px;"><strong>${esc(pr.code)} :</strong> ${esc(pr.astuce)}</p></section>` +
      `<section class="panel"><div class="panel-h"><h2>Les 3 lois fondamentales du fonctionnement normal</h2><span>Toute pathologie naît de la rupture d'une de ces lois</span></div>` +
      `<div class="lois-3">${(pr.lois || [])
        .map((l) => `<div class="loi-card"><h3>${esc(l.titre)}</h3><p>${esc(l.texte)}</p></div>`)
        .join("")}</div></section>`;
    document.getElementById("btn-ret-mat").addEventListener("click", () => {
      state.vue = "matrice";
      renderSystemes();
      renderMatrice();
    });
  }

  function renderMatrice() {
    const sys = getSys();
    if (state.vue === "premisse") {
      renderPremisseSys(sys);
      return null;
    }
    const org = getOrg(sys);
    if (!org) return null;
    state.orgId = org.id;

    const pr = sys.premisse_systeme;
    const lentille = DATA.lentilles.find((l) => l.id === state.lentilleId) || DATA.lentilles[0];
    const lensBanner =
      lentille && lentille.id !== "STD"
        ? `<div class="lens-banner"><b>Lentille active · ${esc(lentille.nom)} :</b> ${esc(lentille.adaptation)}</div>`
        : "";

    const idxOrg = sys.organes.findIndex((o) => o.id === org.id) + 1;
    const zone = document.getElementById("zone-matrice");
    zone.innerHTML =
      `<div class="premisse-bar">` +
      `<p><strong>Prémisse en amont (${esc(pr.code)}) :</strong> ${esc(pr.astuce)}</p>` +
      `<button type="button" class="premisse-go" id="btn-go-pr-sys">Ouvrir l'Architecture Élémentaire</button></div>` +
      lensBanner +
      `<header class="org-head"><div>` +
      `<div class="sur">Système ${esc(sys.nom)} · Structure ${idxOrg}/${sys.organes.length} · Continuum Pentade</div>` +
      `<h1>${esc(org.nom_long || org.nom)}</h1>` +
      `<p>${esc(org.resume)}</p></div>` +
      `<div class="vis-btns">` +
      `<button type="button" class="btn-vis pri" id="btn-open-courbe">Ouvrir les courbes physiologiques (${org.courbes_ids.length})</button>` +
      `<button type="button" class="btn-vis" id="btn-open-3d">Ouvrir le repère 3D et auscultation</button>` +
      `</div></header>` +
      `<section class="ruban-5" aria-label="Synthèse des 5 niveaux de la Pentade">${org.ruban
        .map(
          (r) =>
            `<div class="niv" style="--nc:${esc(r.couleur)}"><div class="nt">${esc(r.num)}</div><b>${esc(r.titre)}</b><p>${esc(r.texte)}</p></div>`
        )
        .join("")}</section>` +
      `<section class="panel"><div class="panel-h"><h2>Chaîne causale intégrée : du Normal au Traitement sur une seule ligne</h2><span>Cliquer « Pourquoi ce lien ? » explicite la déduction complète</span></div>` +
      `<div class="mat-wrap"><table class="mat"><thead><tr>` +
      `<th class="c1">1–2. Normal (Structure &amp; Fonction)</th>` +
      `<th class="c2">3. Rupture (VIT DIT CAFé)</th>` +
      `<th class="c3">4. Signe clinique (IPPA)</th>` +
      `<th class="c4">5. Cible thérapeutique</th></tr></thead><tbody>` +
      org.lignes
        .map(
          (l, li) =>
            `<tr>` +
            `<td><span class="chip ch-n">${esc(l.normal_chip)}</span><br>${esc(l.normal)}</td>` +
            `<td><span class="chip ch-r">${esc(l.rupture_chip)}</span><br>${esc(l.rupture)}</td>` +
            `<td><span class="chip ch-s">${esc(l.signe_chip)}</span><br>${esc(l.signe)}</td>` +
            `<td><span class="chip ch-c">${esc(l.cible_chip)}</span><br>${esc(l.cible)}<br>` +
            `<button type="button" class="why-row-btn" data-why-row="${li}">Pourquoi ce lien ? · Mnémo</button> ` +
            `<a class="ph-link" href="${esc(l.pharmaco_lien)}">Voir en Pharmacologie →</a></td>` +
            `</tr>`
        )
        .join("") +
      `</tbody></table></div></section>` +
      `<section class="panel"><div class="panel-h"><h2>Constantes et formules suisses à maîtriser</h2><span>Unités SI · mmHg · kPa</span></div>` +
      `<div class="const-4">${org.constantes
        .map(
          (c) =>
            `<div class="c-box"><div class="cv">${esc(c.val)}</div><div class="cl">${esc(c.label)}</div><p>${esc(c.explication)}</p></div>`
        )
        .join("")}</div></section>`;

    document.getElementById("btn-go-pr-sys").addEventListener("click", () => {
      state.vue = "premisse";
      renderSystemes();
      renderPremisseSys(sys);
    });
    zone.querySelectorAll("[data-why-row]").forEach((b) => {
      b.addEventListener("click", () => {
        const l = org.lignes[Number(b.dataset.whyRow)];
        if (l) ouvrirWhy(`Lien causal — ${l.normal_chip} → ${l.cible_chip}`, l.logique_causale, l.mnemo_ligne);
      });
    });
    document.getElementById("btn-open-courbe").addEventListener("click", () => ouvrirModalCourbes(org));
    document.getElementById("btn-open-3d").addEventListener("click", () => ouvrirModal3D(org));
    return org;
  }

  async function init() {
    const r = await fetch("pentade-matrice-v2.json");
    DATA = await r.json();

    const h = new URLSearchParams((location.hash || "").slice(1));
    if (h.get("vue") === "premisse") state.vue = "premisse";
    if (h.get("sys") && DATA.systemes.some((s) => s.id === h.get("sys"))) {
      state.sysId = h.get("sys");
    }
    const sys = getSys();
    state.orgId = h.get("org") && sys.organes.some((o) => o.id === h.get("org"))
      ? h.get("org")
      : (sys.organes[0] ? sys.organes[0].id : "");

    if (h.get("lentille") && DATA.lentilles.some((l) => l.id === h.get("lentille"))) {
      state.lentilleId = h.get("lentille");
    }

    document.getElementById("btn-prem-sys").addEventListener("click", () => {
      state.vue = state.vue === "premisse" ? "matrice" : "premisse";
      renderSystemes();
      renderMatrice();
    });
    document.getElementById("champ-org").addEventListener("input", (e) => {
      state.filtreOrg = e.target.value || "";
      renderOrganes();
    });
    document.getElementById("btn-close-vis").addEventListener("click", () => {
      document.getElementById("dlg-vis").close();
    });
    document.getElementById("btn-close-why").addEventListener("click", () => {
      document.getElementById("dlg-why").close();
    });

    renderSystemes();
    renderLentilles();
    renderOrganes();
    const orgActif = renderMatrice();

    if (h.get("modale") === "courbe" || h.get("modale") === "1") {
      ouvrirModalCourbes(getOrg(getSys()));
    } else if (h.get("modale") === "3d") {
      ouvrirModal3D(getOrg(getSys()));
    } else if (h.get("why") && orgActif) {
      const m = /^ligne(\d+)$/.exec(h.get("why"));
      if (m) {
        const l = orgActif.lignes[Number(m[1])];
        if (l) ouvrirWhy(`Lien causal — ${l.normal_chip} → ${l.cible_chip}`, l.logique_causale, l.mnemo_ligne);
      }
    }
  }

  init().catch((err) => {
    document.getElementById("zone-matrice").innerHTML =
      `<div class="chargement">Une erreur technique empêche le chargement de la Matrice Pentade : ${esc(err.message)}.</div>`;
  });
})();
