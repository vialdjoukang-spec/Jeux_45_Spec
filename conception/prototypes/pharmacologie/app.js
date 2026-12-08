"use strict";
(function () {
  var Q = new URLSearchParams(location.search);
  var RACINE = (Q.get("d") || "donnees").replace(/\/+$/, "") + "/";
  var STATUTS = { squelette: "Squelette", redige: "Rédigé", audite_medical: "Audité", valide: "Validé" };
  var CIM_F = { F0: "Troubles organiques", F1: "Substances psychoactives", F2: "Schizophrénie et délires", F3: "Troubles de l'humeur", F4: "Troubles anxieux et névrotiques", F5: "Syndromes comportementaux", F6: "Troubles de la personnalité", F7: "Retard mental", F8: "Troubles du développement", F9: "Troubles de l'enfance et de l'adolescence" };
  var ONGLETS = [
    ["strategie", "1 Stratégie", ""], ["medicaments", "2 Médicaments", ""], ["a_savoir", "3 À savoir", "ambre"],
    ["a_eviter", "4 À éviter", "rouge"], ["associations_utiles", "5 Associations utiles", "ambre"], ["terrains", "6 Terrains", ""], ["sources", "7 Sources", ""]
  ];
  var VIDE = "Cet onglet recevra un contenu rédigé puis audité à l'étape 2.";
  var cache = {};
  var $ = function (id) { return document.getElementById(id); };
  var page = $("page"), titre = $("titre"), ariane = $("ariane"), bande = $("bande"), fen = $("fenetre");

  function charger(chemin) {
    if (!cache[chemin]) {
      cache[chemin] = fetch(RACINE + chemin).then(function (r) { if (!r.ok) throw new Error(chemin + " : " + r.status); return r.json(); });
    }
    return cache[chemin];
  }
  function essayer(chemin) { return charger(chemin).catch(function () { return null; }); }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function route() {
    var p = new URLSearchParams(location.hash.replace(/^#/, "")), o = {};
    p.forEach(function (v, k) { o[k] = v; });
    return o;
  }
  function href(o) {
    var p = new URLSearchParams();
    ["region", "systeme", "organe", "lettre", "patho", "onglet"].forEach(function (k) { if (o[k]) p.set(k, o[k]); });
    var s = p.toString();
    return "#" + s;
  }
  function aller(o) { location.hash = href(o); }
  function montrerBande(texte, couleur, action, libelle) {
    bande.hidden = false;
    bande.textContent = "";
    bande.style.setProperty("--c", couleur || "#1357be");
    bande.appendChild(el("p", "", texte));
    if (action) { var b = el("button", "btn-ouvrir", libelle || "Ouvrir"); b.type = "button"; b.addEventListener("click", action); bande.appendChild(b); }
  }
  function cacherBande() { bande.hidden = true; bande.textContent = ""; }
  function fil(items) {
    ariane.textContent = "";
    items.forEach(function (it, i) {
      if (i) ariane.appendChild(el("span", "sep", "›"));
      if (it.r != null && i < items.length - 1) { var a = el("a", "", it.t); a.href = href(it.r); ariane.appendChild(a); }
      else ariane.appendChild(el("span", "", it.t));
    });
  }
  function caseBouton(nom, sous, couleur, onclic) {
    var b = el("button", "case"); b.type = "button";
    b.style.setProperty("--c", couleur || "#1357be");
    b.appendChild(el("span", "nom", nom));
    if (sous) b.appendChild(el("span", "sous", sous));
    b.addEventListener("click", function () {
      Array.prototype.forEach.call(document.querySelectorAll("button.case.actif"), function (x) { x.classList.remove("actif"); });
      b.classList.add("actif"); onclic(b);
    });
    return b;
  }
  function erreur(e) { page.textContent = ""; page.appendChild(el("div", "erreur", "Le chargement a échoué : " + e.message + ". Les données ne sont pas encore disponibles.")); }

  var parentRoute = null;
  function regler(titreTxt, items, parent) {
    titre.textContent = titreTxt; document.title = titreTxt + " · Pharmacologie";
    fil(items); parentRoute = parent; cacherBande();
    $("retour").disabled = parent == null;
  }

  /* ---------- Pages ---------- */
  function pageAccueil(carte) {
    regler("Pharmacologie : choisir une région", [{ t: "Accueil" }], null);
    page.textContent = "";
    page.appendChild(el("p", "consigne", "Cliquer une région affiche son résumé, puis le bouton Ouvrir la déploie."));
    var g = el("div", "grille-regions");
    carte.regions.forEach(function (r) {
      g.appendChild(caseBouton(r.nom, r.systemes.length + (r.systemes.length > 1 ? " systèmes" : " système"), r.couleur, function () {
        montrerBande(r.phrase || r.nom, r.couleur, function () { aller({ region: r.id }); }, "Ouvrir la région");
      }));
    });
    page.appendChild(g);
  }

  function trouverRegion(carte, id) { return carte.regions.filter(function (r) { return r.id === id; })[0]; }

  function pageRegion(carte, rid, sid) {
    var reg = trouverRegion(carte, rid);
    if (!reg) return erreur(new Error("région inconnue « " + rid + " »"));
    sessionStorage.setItem("pharmaco_region", JSON.stringify({ region: rid, systeme: sid || "" }));
    var items = [{ t: "Accueil", r: {} }, { t: reg.nom, r: sid ? { region: rid } : null }];
    var sys = sid ? carte.systemes[sid] : null;
    if (sys) items.push({ t: sys.nom });
    regler(reg.nom, items, sid ? { region: rid } : {});
    page.textContent = "";
    page.appendChild(el("p", "consigne", sid ? "Les flèches relient le système choisi à ses organes dans cette région." : "Cliquer un système pour voir ses organes dans cette région."));
    var grid = el("div", "deux-col");
    var gauche = el("div", "col"), milieu = el("div", "zone-fleches"), droite = el("div", "col");
    gauche.appendChild(el("h2", "", "Systèmes de la région"));
    droite.appendChild(el("h2", "", "Organes du système"));
    var boutonsSys = {};
    reg.systemes.forEach(function (s) {
      var info = carte.systemes[s.systeme] || { nom: s.systeme, couleur: "#1357be" };
      var b = caseBouton(info.nom, s.organes.length + (s.organes.length > 1 ? " organes" : " organe"), info.couleur, function () { aller({ region: rid, systeme: s.systeme }); });
      if (s.systeme === sid) b.classList.add("actif");
      boutonsSys[s.systeme] = b; gauche.appendChild(b);
    });
    var cibles = [];
    var sel = reg.systemes.filter(function (s) { return s.systeme === sid; })[0];
    if (!sel) droite.appendChild(el("div", "attente", "Choisissez un système à gauche pour afficher ses organes."));
    else sel.organes.forEach(function (oid) {
      var o = carte.organes[oid] || { nom: oid, phrase: "" };
      var b = caseBouton(o.nom, "", (carte.systemes[sid] || {}).couleur, function () {
        montrerBande(o.phrase || o.nom, (carte.systemes[sid] || {}).couleur, function () { aller({ organe: oid }); }, "Ouvrir l'organe");
      });
      cibles.push(b); droite.appendChild(b);
    });
    grid.appendChild(gauche); grid.appendChild(milieu); grid.appendChild(droite);
    page.appendChild(grid);
    if (sel) {
      var svgNS = "http://www.w3.org/2000/svg", svg = document.createElementNS(svgNS, "svg"); svg.id = "fleches";
      milieu.appendChild(svg);
      var tracer = function () {
        svg.textContent = "";
        var m = milieu.getBoundingClientRect(), s = boutonsSys[sid].getBoundingClientRect();
        var x0 = 0, y0 = s.top + s.height / 2 - m.top, couleur = (carte.systemes[sid] || {}).couleur || "#1357be";
        var defs = document.createElementNS(svgNS, "defs"), mk = document.createElementNS(svgNS, "marker");
        mk.setAttribute("id", "pointe"); mk.setAttribute("markerWidth", "10"); mk.setAttribute("markerHeight", "10"); mk.setAttribute("refX", "8"); mk.setAttribute("refY", "5"); mk.setAttribute("orient", "auto");
        var tri = document.createElementNS(svgNS, "path"); tri.setAttribute("d", "M0,0 L10,5 L0,10 z"); tri.setAttribute("fill", couleur); mk.appendChild(tri); defs.appendChild(mk); svg.appendChild(defs);
        cibles.forEach(function (c) {
          var r = c.getBoundingClientRect(), y1 = r.top + r.height / 2 - m.top, x1 = m.width - 2;
          var p = document.createElementNS(svgNS, "path");
          p.setAttribute("d", "M" + x0 + "," + y0 + " C" + (m.width * 0.5) + "," + y0 + " " + (m.width * 0.5) + "," + y1 + " " + x1 + "," + y1);
          p.setAttribute("fill", "none"); p.setAttribute("stroke", couleur); p.setAttribute("stroke-width", "2.5"); p.setAttribute("marker-end", "url(#pointe)");
          svg.appendChild(p);
        });
      };
      milieu.style.minHeight = Math.max(droite.offsetHeight, gauche.offsetHeight) + "px";
      requestAnimationFrame(tracer);
      window.addEventListener("resize", tracer, { once: true });
    }
  }

  function infosLettres(carte, organe) {
    var psy = organe.groupes.length && organe.groupes.every(function (g) { return /^F\d$/.test(g.code); });
    var src = psy && carte.lettres_psychisme ? carte.lettres_psychisme : carte.lettres;
    return src.map(function (l) { return { cle: l.code, code: l.lettre || l.code, nom: String(l.nom).replace(/^F\d\s*·\s*/, ""), couleur: l.couleur }; });
  }
  function groupeDe(organe, l) {
    return organe.groupes.filter(function (g) { return g.code === l.cle; })[0];
  }
  function lettresIndexees(infos) { return infos; }
  function contexteOrgane(carte, oid) {
    var mem = null; try { mem = JSON.parse(sessionStorage.getItem("pharmaco_region") || "null"); } catch (e) { }
    var o = carte.organes[oid] || { nom: oid, systeme: "" };
    var reg = mem && trouverRegion(carte, mem.region);
    var items = [{ t: "Accueil", r: {} }];
    if (reg && reg.systemes.some(function (s) { return s.organes.indexOf(oid) >= 0; })) {
      var sid = reg.systemes.filter(function (s) { return s.organes.indexOf(oid) >= 0; })[0].systeme;
      items.push({ t: reg.nom, r: { region: reg.id } });
      items.push({ t: (carte.systemes[sid] || {}).nom || sid, r: { region: reg.id, systeme: sid } });
      return { items: items, parent: { region: reg.id, systeme: sid }, o: o };
    }
    return { items: items, parent: {}, o: o };
  }

  function pageOrgane(carte, oid, lettreCle, pid, onglet) {
    var ctx = contexteOrgane(carte, oid);
    return charger("organes/" + oid + ".json").then(function (organe) {
      var lettres = lettresIndexees(infosLettres(carte, organe));
      if (!lettreCle) {
        regler(ctx.o.nom, ctx.items.concat([{ t: ctx.o.nom }]), ctx.parent);
        page.textContent = "";
        page.appendChild(el("p", "consigne", "Chaque case est un mécanisme de la maladie. Cliquer une case affiche son explication."));
        var g = el("div", "grille-organe");
        lettres.forEach(function (l) {
          var gr = groupeDe(organe, l), n = gr && gr.pathologies ? gr.pathologies.length : 0;
          var b = caseBouton("", "", l.couleur, function () {
            var txt = l.nom + " : " + (n ? n + (n > 1 ? " pathologies à traiter par médicament." : " pathologie à traiter par médicament.") : (gr && gr.raison) || "Aucune pathologie à traiter par médicament.");
            montrerBande(txt, l.couleur, function () { aller({ organe: oid, lettre: l.cle }); }, "Ouvrir la lettre");
          });
          b.textContent = "";
          b.appendChild(el("span", "lettre", l.code));
          b.appendChild(el("span", "nom", l.nom));
          b.appendChild(el("span", "sous" + (n ? "" : " vide"), n ? n + (n > 1 ? " pathologies" : " pathologie") : "Aucune pathologie"));
          g.appendChild(b);
        });
        page.appendChild(g);
        return;
      }
      var l = lettres.filter(function (x) { return x.cle === lettreCle; })[0];
      if (!l) throw new Error("lettre inconnue « " + lettreCle + " »");
      var gr = groupeDe(organe, l);
      regler(ctx.o.nom + " · " + l.code + " " + l.nom, ctx.items.concat([{ t: ctx.o.nom, r: { organe: oid } }, { t: l.code + " " + l.nom }]), { organe: oid });
      page.textContent = "";
      if (!gr || gr.aucune || !gr.pathologies || !gr.pathologies.length) {
        page.appendChild(el("div", "aucune", (gr && gr.raison) || "Aucune pathologie de ce mécanisme ne se traite par médicament dans cet organe."));
      } else {
        var liste = el("div", "liste-patho");
        gr.pathologies.forEach(function (p) {
          var b = caseBouton(p.nom, (p.cim ? "CIM-10 " + p.cim : "") + (p.ssp && p.ssp.length ? " · " + p.ssp.map(function (s) { return s.code; }).join(", ") : ""), l.couleur, function () { aller({ organe: oid, lettre: lettreCle, patho: p.id, onglet: "1" }); });
          b.appendChild(el("span", "pastille st-" + (p.statut || "squelette"), STATUTS[p.statut] || "Squelette"));
          liste.appendChild(b);
        });
        page.appendChild(liste);
      }
      if (pid) ouvrirFenetre(pid, onglet, oid, lettreCle); else fermerFenetre();
    });
  }

  /* ---------- Fenêtre ---------- */
  var fenetreCourante = null;
  function fermerFenetre() { fenetreCourante = null; if (fen.open) fen.close(); }
  function item(x) {
    if (x == null) return "";
    if (typeof x === "string") return x;
    return Object.keys(x).map(function (k) { return x[k]; }).filter(Boolean).join(" · ");
  }
  function liste(arr) { var ul = el("ul"); arr.forEach(function (x) { ul.appendChild(el("li", "", item(x))); }); return ul; }
  function ligneBloc(o, ordre, cls) {
    var b = el("div", "bloc " + (cls || ""));
    ordre.forEach(function (k) { if (o[k]) { var p = el("p"); p.style.margin = "2px 0"; var s = el("strong", "", (k === "consequence" ? "Conséquence" : k.charAt(0).toUpperCase() + k.slice(1).replace(/_/g, " ")) + " : "); p.appendChild(s); p.appendChild(document.createTextNode(o[k])); b.appendChild(p); } });
    return b;
  }
  function contenuOnglet(cle, patho, meds) {
    var on = patho.onglets || {}, c = document.createDocumentFragment(), vide = true;
    var cls = cle === "a_eviter" ? "rouge" : cle === "a_savoir" || cle === "associations_utiles" ? "ambre" : "";
    if (cle === "strategie") { if ((on.strategie || []).length) { vide = false; c.appendChild(liste(on.strategie)); } }
    else if (cle === "medicaments") {
      if ((on.medicaments || []).length) {
        vide = false; var t = el("table"), th = el("tr");
        ["DCI", "Ligne", "Indication et posologie", "Rôle"].forEach(function (h) { th.appendChild(el("th", "", h)); }); t.appendChild(th);
        on.medicaments.forEach(function (m) { var tr = el("tr"); [m.dci, m.ligne, m.indication_posologie, m.role].forEach(function (v) { tr.appendChild(el("td", "", v || "")); }); t.appendChild(tr); });
        c.appendChild(t);
      }
    }
    else if (cle === "terrains") {
      var T = on.terrains || {}, noms = { grossesse: "Grossesse", allaitement: "Allaitement", rein: "Insuffisance rénale", foie: "Insuffisance hépatique", age: "Âge" };
      Object.keys(noms).forEach(function (k) { if (T[k]) { vide = false; c.appendChild(el("h3", "", noms[k])); c.appendChild(el("p", "", item(T[k]))); } });
      meds.forEach(function (m) { var tm = m.terrains || {}; var ks = Object.keys(tm).filter(function (k) { return tm[k]; }); if (ks.length) { vide = false; c.appendChild(el("h3", "", m.dci)); ks.forEach(function (k) { c.appendChild(el("p", "", (noms[k] || k) + " : " + item(tm[k]))); }); } });
    }
    else if (cle === "sources") {
      var ss = (on.sources || []).slice(); meds.forEach(function (m) { (m.sources || []).forEach(function (s) { ss.push(s); }); });
      if (ss.length) { vide = false; var ul = el("ul"); ss.forEach(function (s) { var li = el("li"); if (s.url) { var a = el("a", "", (s.type ? s.type.toUpperCase() + " " : "") + (s.ref || s.url)); a.href = s.url; a.target = "_blank"; a.rel = "noopener"; li.appendChild(a); } else li.textContent = item(s); ul.appendChild(li); }); c.appendChild(ul); }
    }
    else { /* a_savoir, a_eviter, associations_utiles : pathologie puis un bloc par DCI */
      var ordre = cle === "a_eviter" ? ["avec", "pourquoi", "consequence"] : ["avec", "quand", "contexte", "pourquoi"];
      var propres = on[cle] || [];
      if (propres.length) { vide = false; c.appendChild(el("h3", "", patho.nom)); propres.forEach(function (x) { if (typeof x === "string") c.appendChild(el("div", "bloc " + cls, x)); else c.appendChild(ligneBloc(x, ordre, cls)); }); }
      meds.forEach(function (m) {
        var arr = m[cle] || []; if (!arr.length) return;
        vide = false; c.appendChild(el("h3", "", m.dci + (m.marque_ch ? " (" + m.marque_ch + ")" : "")));
        arr.forEach(function (x) { if (typeof x === "string") c.appendChild(el("div", "bloc " + cls, x)); else c.appendChild(ligneBloc(x, ordre, cls)); });
      });
    }
    if (vide) return el("p", "vide-onglet", VIDE);
    return c;
  }
  function ouvrirFenetre(pid, onglet, oid, lettre) {
    var n = Math.min(7, Math.max(1, parseInt(onglet, 10) || 1));
    if (fenetreCourante && fenetreCourante.pid === pid) { fenetreCourante.n = n; peindre(); return Promise.resolve(); }
    return charger("pathologies/" + pid + ".json").then(function (patho) {
      var dcis = ((patho.onglets || {}).medicaments || []).map(function (m) { return m.dci; }).filter(Boolean);
      return Promise.all(dcis.map(function (d) { return essayer("medicaments/" + d + ".json").then(function (m) { return m || { dci: d }; }); })).then(function (meds) {
        fenetreCourante = { pid: pid, n: n, patho: patho, meds: meds, oid: oid, lettre: lettre };
        $("fen-titre").textContent = patho.nom;
        var st = $("fen-statut"); st.className = "pastille st-" + (patho.statut || "squelette"); st.textContent = STATUTS[patho.statut] || "Squelette";
        if (!fen.open) fen.showModal();
        peindre();
      });
    }).catch(function (e) { fermerFenetre(); page.appendChild(el("div", "erreur", "La fiche n'a pas pu être chargée : " + e.message)); });
  }
  function peindre() {
    var f = fenetreCourante; if (!f) return;
    var bar = $("fen-onglets"); bar.textContent = "";
    ONGLETS.forEach(function (o, i) {
      var b = el("button", o[2], o[1]); b.type = "button"; b.setAttribute("role", "tab"); b.setAttribute("aria-selected", String(i + 1 === f.n));
      b.addEventListener("click", function () { aller({ organe: f.oid, lettre: f.lettre, patho: f.pid, onglet: String(i + 1) }); });
      bar.appendChild(b);
    });
    var corps = $("fen-corps"); corps.textContent = ""; corps.scrollTop = 0;
    corps.appendChild(contenuOnglet(ONGLETS[f.n - 1][0], f.patho, f.meds));
  }
  $("fen-ferme").addEventListener("click", function () { var f = fenetreCourante; if (f) aller({ organe: f.oid, lettre: f.lettre }); else fermerFenetre(); });
  fen.addEventListener("cancel", function (e) { e.preventDefault(); var f = fenetreCourante; if (f) aller({ organe: f.oid, lettre: f.lettre }); });
  $("retour").addEventListener("click", function () { if (parentRoute != null) aller(parentRoute); });

  /* ---------- Routeur ---------- */
  function rendre() {
    var r = route();
    charger("carte.json").then(function (carte) {
      if (!r.organe) fermerFenetre();
      if (r.organe) return pageOrgane(carte, r.organe, r.lettre, r.patho, r.onglet);
      if (r.region) return pageRegion(carte, r.region, r.systeme);
      pageAccueil(carte);
    }).catch(erreur);
  }
  window.addEventListener("hashchange", function () {
    var r = route();
    if (fenetreCourante && r.patho === fenetreCourante.pid && r.organe) { ouvrirFenetre(r.patho, r.onglet, r.organe, r.lettre); return; }
    rendre();
  });
  rendre();
})();
