/* Impôts Sénégal : menu, recherche, calculateurs, quiz. Les montants saisis restent dans le navigateur. */
(function () {
  "use strict";

  /* Menu mobile */
  var btn = document.querySelector(".btn-menu");
  var nav = document.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var ouvert = nav.classList.toggle("ouvert");
      btn.setAttribute("aria-expanded", ouvert ? "true" : "false");
    });
  }

  /* Recherche */
  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9% ]+/g, " ");
  }
  var VIDES = ["le","la","les","de","des","du","un","une","et","ou","a","au","aux","en","pour","par","sur","est","que","qui","quoi","mon","ma","mes","je","il","elle","on","ce","se","sa","son","ses","d","l","peut","peux","combien","comment","quel","quelle","quels","quelles","dans","avec","sans","faut","article","art"];
  function chercher(q) {
    var idx = (window.SSN_INDEX || []).concat(window.SSN_CODE || []);
    var brut = norm(q);
    var num = brut.match(/\b(\d{1,3})\b/);
    var mots = brut.split(/\s+/).filter(function (m) { return m.length > 1 && VIDES.indexOf(m) === -1; });
    if (!mots.length && !num) return [];
    var res = [];
    idx.forEach(function (e) {
      var t = norm(e.t), k = norm(e.k), r = norm(e.r || ""), s = 0, touches = 0;
      if (num && e.n && String(e.n) === num[1] && /art|article/.test(norm(q))) { s += 40; touches++; }
      mots.forEach(function (m) {
        var racine = m.length > 5 ? m.slice(0, m.length - 1) : m;
        var hit = false;
        if (t.indexOf(racine) > -1) { s += 4; hit = true; }
        if (k.indexOf(racine) > -1) { s += 3; hit = true; }
        if (r.indexOf(racine) > -1) { s += 1; hit = true; }
        if (hit) touches++;
      });
      if (touches) {
        s += touches * touches * 2;
        if (e.y === "outil" && /calcul|combien|montant|date|delai/.test(brut)) s += 3;
        if (e.y === "article") s -= 2;
        res.push({ e: e, s: s });
      }
    });
    res.sort(function (a, b) { return b.s - a.s; });
    return res.slice(0, 10).map(function (x) { return x.e; });
  }
  function afficher(liste, cible, q) {
    cible.innerHTML = "";
    if (!q || norm(q).trim().length < 2) return;
    if (!liste.length) {
      var li = document.createElement("li");
      li.className = "vide";
      li.textContent = "Aucune fiche ne correspond encore. Reformulez, ou envoyez-nous votre question : elle nourrira une prochaine fiche.";
      cible.appendChild(li);
      return;
    }
    liste.forEach(function (e) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = e.u;
      var st = document.createElement("strong");
      st.textContent = e.t;
      var sp = document.createElement("span");
      sp.textContent = e.l;
      a.appendChild(st); a.appendChild(sp); li.appendChild(a); cible.appendChild(li);
    });
  }
  document.querySelectorAll("[data-recherche]").forEach(function (form) {
    var input = form.querySelector("input");
    var cible = document.getElementById(form.getAttribute("data-recherche"));
    if (!input || !cible) return;
    var lancer = function () { afficher(chercher(input.value), cible, input.value); };
    input.addEventListener("input", lancer);
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var r = chercher(input.value);
      if (r.length) { window.location.href = r[0].u; } else { lancer(); }
    });
    var params = new URLSearchParams(window.location.search);
    if (params.get("q")) { input.value = params.get("q"); lancer(); }
  });

  /* Outils */
  var fmt = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 0 });
  function f(n) { return fmt.format(Math.round(n)).replace(/ | /g, " ") + " FCFA"; }
  function d(n) { return (Math.round(n * 100) / 100).toString().replace(".", ","); }
  function val(form, nom) { var el = form.elements[nom]; if (!el) return 0; var v = parseFloat(String(el.value).replace(",", ".")); return isNaN(v) ? 0 : v; }
  function txt(form, nom) { var el = form.elements[nom]; return el ? String(el.value || "") : ""; }
  function coche(form, nom) { var el = form.elements[nom]; return !!(el && el.checked); }
  function sortie(form, html) { form.querySelector(".resultat").innerHTML = html; }
  var MOIS = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"];
  var JOURS = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
  function dt(s) { if (!s) return null; var p = s.split("-"); var x = new Date(+p[0], +p[1] - 1, +(p[2] || 1), 12); return isNaN(x) ? null : x; }
  function fd(x, jour) { return (jour ? JOURS[x.getDay()] + " " : "") + (x.getDate() === 1 ? "1er" : x.getDate()) + " " + MOIS[x.getMonth()] + " " + x.getFullYear(); }
  function plusJours(x, n) { var y = new Date(x.getTime()); y.setDate(y.getDate() + n); return y; }
  function plusMois(x, n) {
    var y = new Date(x.getFullYear(), x.getMonth() + n, 1, 12);
    var der = new Date(y.getFullYear(), y.getMonth() + 1, 0).getDate();
    y.setDate(Math.min(x.getDate(), der));
    return y;
  }
  function ageA(naiss, date) { var a = date.getFullYear() - naiss.getFullYear(); var m = date.getMonth() - naiss.getMonth(); if (m < 0 || (m === 0 && date.getDate() < naiss.getDate())) a--; return a; }

  /* Paramètres chiffrés des calculateurs, relus dans le CGI (édition DGID de janvier 2025 et loi n° 2025-17) le 14 décembre 2026 :
     barème IR art. 173-1 ; réduction pour charges de famille art. 174-1 ; abattements art. 164-1 (pensions) et 168 b (salaires, plafond 900 000) ;
     TRIMF art. 282 (tranches) et art. 276 (conjoint) ; CFCE 3 % art. 267 ; CGU art. 135 et 141 (2 %, 5 %, minimums 25 000 et 30 000) ;
     CGF art. 78 (1/12, 1,5/12, 2/12, minimum 30 000) ; CEL art. 330 (15 %, 20 %), 336-4 (70 %), 337 (1 %, 0,15 %, 0,075 %) ;
     intérêts de retard art. 665 ; pénalités art. 671 (25 %, 50 %, 100 %) ; enregistrement art. 472 ; plus-value art. 556 et 557 (10 %, 15 %, 20 %) ;
     décote de 80 % art. 180 ; avantages en nature : arrêté n° 012914 du 31 juillet 2013 (art. 166). */
  var BAREME = [[630000, 0], [1500000, 0.20], [4000000, 0.30], [8000000, 0.35], [13500000, 0.37], [50000000, 0.40], [Infinity, 0.43]];
  var REDUC = { "1": [0, 0, 0], "1.5": [0.10, 100000, 300000], "2": [0.15, 200000, 650000], "2.5": [0.20, 300000, 1100000], "3": [0.25, 400000, 1650000], "3.5": [0.30, 500000, 2030000], "4": [0.35, 600000, 2490000], "4.5": [0.40, 700000, 2755000], "5": [0.45, 800000, 3180000] };
  function impotBareme(r) {
    var bas = 0, imp = 0, lignes = [];
    BAREME.forEach(function (t) {
      if (r > bas) { var part = Math.min(r, t[0]) - bas; if (t[1] > 0 && part > 0) { imp += part * t[1]; lignes.push([bas, Math.min(r, t[0]), t[1], part * t[1]]); } }
      bas = t[0];
    });
    return { imp: imp, lignes: lignes };
  }
  function trimf(an) {
    var t = [[600000, 900], [1000000, 3600], [2000000, 4800], [7000000, 12000], [12000000, 18000]];
    for (var i = 0; i < t.length; i++) if (an < t[i][0]) return t[i][1];
    return 36000;
  }

  var CALCS = {
    ir: function (form) {
      var brut = val(form, "brut"), parts = txt(form, "parts") || "1", conjoint = coche(form, "conjoint");
      if (!brut) return sortie(form, "<p class='note'>Indiquez le salaire brut imposable mensuel.</p>");
      var an = brut * 12, exoIpm = Math.min(val(form, "ipm_sal") * 12, 0.10 * an), anImp = an - exoIpm;
      var ab = Math.min(anImp * 0.30, 900000), rev = Math.floor((anImp - ab) / 1000) * 1000;
      var b = impotBareme(rev), rd = REDUC[parts] || REDUC["1"];
      var red = rd[0] ? Math.min(Math.max(b.imp * rd[0], rd[1]), rd[2]) : 0;
      red = Math.min(red, b.imp);
      var net = Math.max(0, b.imp - red);
      net = Math.min(net, rev * 0.43);
      var rows = b.lignes.map(function (l) { return "<tr><td>" + f(l[0]) + " à " + (l[1] === Infinity ? "plus" : f(l[1])) + "</td><td>" + d(l[2] * 100) + " %</td><td>" + f(l[3]) + "</td></tr>"; }).join("");
      var html = "<p class='note'>Impôt sur le revenu retenu chaque mois (estimation)</p><p class='montant'>" + f(net / 12) + "</p>";
      html += "<ul class='detail'><li>Salaire brut annuel : " + f(an) + "</li>" + (exoIpm ? "<li>Part salariale de l'IPM exonérée : " + f(exoIpm) + " (dans la limite de 10 % du revenu brut salarial, art. 167, 15°)</li>" : "<li>Part salariale de l'IPM : non déduite. Elle est exonérée dans la limite de 10 % du revenu brut salarial (art. 167, 15°) : indiquez-la pour affiner le calcul</li>") + "<li>Abattement de 30 % plafonné : " + f(ab) + (anImp * 0.30 > 900000 ? " (plafond de 900 000 atteint)" : "") + " (art. 168 et 182)</li><li>Revenu imposable arrondi : " + f(rev) + "</li></ul>";
      if (rows) html += "<div class='table-defile'><table><thead><tr><th>Tranche</th><th>Taux</th><th>Impôt</th></tr></thead><tbody>" + rows + "<tr><td><strong>Impôt brut</strong></td><td></td><td><strong>" + f(b.imp) + "</strong></td></tr></tbody></table></div>";
      var tr1 = trimf(an), tr = tr1 * (conjoint ? 2 : 1);
      html += "<ul class='detail'><li>Réduction pour " + parts.replace(".", ",") + " part" + (parts !== "1" ? "s" : "") + " : " + f(red) + (rd[0] ? " (" + d(rd[0] * 100) + " %, entre " + f(rd[1]) + " et " + f(rd[2]) + ", art. 174)" : "") + "</li><li><strong>Impôt annuel : " + f(net) + "</strong></li><li>Taxe représentative de l'impôt du minimum fiscal (TRIMF)" + (conjoint ? " du salarié et de son conjoint sans revenus (2 × " + f(tr1) + ")" : "") + " : " + f(tr) + " par an, soit " + f(tr / 12) + " par mois (montant forfaitaire selon le revenu brut annuel, art. 282" + (conjoint ? " ; conjoint sans revenus, art. 276" : "") + ")</li><li>Salaire après impôt sur le revenu et TRIMF : environ " + f(brut - net / 12 - tr / 12) + " par mois, avant cotisations sociales</li></ul>";
      html += "<p class='note'>" + (conjoint ? "Option cochée : lue à la lettre, la règle de l'article 276 rend le salarié imposable à la TRIMF pour lui-même et pour son conjoint qui ne dispose pas de revenus. Selon les services de paie, la TRIMF n'est parfois retenue que pour le salarié : faites confirmer la pratique de votre employeur ou de votre centre des services fiscaux. " : "Marié avec un conjoint sans revenus ? Lu à la lettre, l'article 276 rend le salarié imposable à la TRIMF pour lui-même et pour ce conjoint : cochez l'option pour ajouter une seconde TRIMF de " + f(tr1 / 12) + " par mois. ") + "</p><p class='note'>CGI en vigueur (édition DGID de janvier 2025). Le projet de nouveau CGI, à l'Assemblée nationale en décembre 2026, reprend le même barème, le même abattement et la même réduction pour charges de famille.</p>";
      sortie(form, html);
    },
    cfce: function (form) {
      var m = val(form, "masse"), j = Math.min(val(form, "jeunes"), m), st = txt(form, "statut") || "general";
      if (!m) return sortie(form, "<p class='note'>Indiquez la masse salariale brute mensuelle.</p>");
      if (st === "cgu") return sortie(form, "<p class='note'>La CFCE n'est pas due séparément par les contribuables soumis à la contribution globale unique ou à la contribution globale foncière : ces régimes la remplacent (CGI, art. 74 et 134). Ils restent tenus des retenues sur salaires.</p>");
      if (st === "nouvelle") return sortie(form, "<p class='note'>Les entreprises nouvelles qui ne relèvent pas du service en charge des grandes entreprises sont exonérées de CFCE pendant trois ans à compter de leur création (CGI, art. 263, 4).</p>");
      if (st === "exoneree") return sortie(form, "<p class='note'>La CFCE n'est pas due par l'État et les collectivités locales, ni par les entreprises exonérées au titre des articles 253 et 263 : exportatrices visées à l'article 253, création d'au moins 50 emplois stables en CDI pendant trois ans, entreprises éligibles au régime des articles 249 à 252 pendant cinq ans, huit ans sous conditions (CGI, art. 263, 1 et 2). Vérifiez les conditions et la durée de votre exonération.</p>");
      var auj = m * 0.03, html = "<p class='note'>CFCE du mois, règle en vigueur</p><p class='montant'>" + f(auj) + "</p><ul class='detail'><li>" + f(m) + " × 3 % (art. 267)</li><li>Sur douze mois : " + f(auj * 12) + "</li><li>Versement avec les retenues sur salaires, dans les quinze premiers jours du mois suivant, ou chaque trimestre (quinze premiers jours de janvier, avril, juillet et octobre) pour les employeurs au réel simplifié et lorsque les retenues mensuelles ne dépassent pas 20 000 FCFA (art. 185 et 268)</li></ul><p class='note'>La CFCE n'est pas due par l'État et les collectivités, par les contribuables à la CGU ou à la CGF, par les entreprises nouvelles qui ne relèvent pas du service des grandes entreprises pendant trois ans, ni par les entreprises exonérées au titre des articles 253 et 263 (CGI, art. 74, 134 et 263).</p>";
      if (j > 0) {
        var proj = (m - j) * 0.03;
        html += "<p><strong>Simulation avec le projet de nouveau CGI (salaires des 30 ans au plus exclus) : " + f(proj) + " par mois</strong>, soit " + f(auj - proj) + " d'économie mensuelle et " + f((auj - proj) * 12) + " par an.</p><p class='note'>Mesure de l'article 294 du projet de loi n° 45/2026, pas encore en vigueur. Le projet sort aussi de l'assiette les avantages en argent ou en nature de tous les salariés : cette simulation n'en tient pas compte.</p>";
      }
      sortie(form, html);
    },
    cgu: function (form) {
      var ca = val(form, "ca"), act = txt(form, "activite"), excl = txt(form, "exclusion") || "aucune", retour = txt(form, "retour") || "non";
      if (!ca) return sortie(form, "<p class='note'>Indiquez le chiffre d'affaires de l'année précédente.</p>");
      if (excl !== "aucune") return sortie(form, "<p class='note'>La contribution globale unique ne s'applique pas aux professions libérales et autres activités non commerciales (bénéfices non commerciaux), aux associés des sociétés de personnes visés à l'article 51, ni aux activités de vente, lotissement, location ou gestion d'immeubles (CGI, art. 136). Aucun montant de CGU n'est calculé : votre activité relève d'un autre régime (réel simplifié ou réel normal, ou contribution globale foncière sur option pour les loyers).</p>");
      if (retour === "oui") return sortie(form, "<p class='note'>Un contribuable dont le chiffre d'affaires est redescendu sous 50 millions de FCFA ne revient à la CGU qu'après trois exercices consécutifs sous ce seuil, sauf option pour le régime simplifié d'imposition (CGI, art. 130, 2). Tant que ce délai n'est pas écoulé, aucun montant de CGU n'est calculé.</p>");
      if (ca > 50000000) return sortie(form, "<p class='note'>Au-delà de 50 millions de FCFA, une personne physique ne relève plus de la CGU mais du réel simplifié ou normal (art. 130 et 135).</p>");
      var t = act === "service" ? 0.05 : 0.02, min = act === "service" ? 30000 : 25000, imp = Math.max(ca * t, min);
      var html = "<p class='note'>Contribution globale unique annuelle</p><p class='montant'>" + f(imp) + "</p><ul class='detail'><li>" + f(ca) + " × " + d(t * 100) + " %" + (ca * t < min ? ", porté au minimum de " + f(min) : "") + " (art. 141)</li>";
      if (imp <= 100000) html += "<li>Impôt ne dépassant pas 100 000 FCFA : paiement en une fois avant le 1er mars (art. 145)</li>";
      else html += "<li>Deux acomptes d'un tiers, soit " + f(imp / 3) + ", dans les quinze premiers jours de mars et de mai, puis le solde (art. 144)</li>";
      html += "<li>Déclaration annuelle avant le 1er mars (art. 147)</li></ul>";
      sortie(form, html);
    },
    tva: function (form) {
      var m = val(form, "montant"), s = txt(form, "sens"), t = parseFloat(txt(form, "taux")) / 100;
      if (!m) return sortie(form, "<p class='note'>Indiquez un montant.</p>");
      var ht = s === "ttc" ? m / (1 + t) : m, tv = ht * t, ttc = ht + tv;
      sortie(form, "<p class='note'>TVA à " + d(t * 100) + " %</p><p class='montant'>" + f(tv) + "</p><ul class='detail'><li>Hors taxes : " + f(ht) + "</li><li>Toutes taxes comprises : " + f(ttc) + "</li></ul><p class='note'>CGI, art. 369.</p>");
    },
    retard: function (form) {
      var imp = val(form, "impot"), l = dt(txt(form, "limite")), p = dt(txt(form, "paye")) || new Date(), local = txt(form, "nature") === "local", sit = txt(form, "penalite") || "paiement";
      if (!imp || !l) return sortie(form, "<p class='note'>Indiquez l'impôt dû et la date limite de paiement.</p>");
      if (p <= l) return sortie(form, "<p class='note'>Paiement dans les délais : pas d'intérêt de retard.</p>");
      var k = 0; while (plusMois(l, k) < p && k < 600) k++;
      var taux = local ? 0.10 : 0.05 + 0.005 * Math.max(0, k - 1), it = imp * taux, tp = sit === "recidive" ? 1 : sit === "retenue" ? 0.5 : 0.25, pen = imp * tp;
      var html = "<p class='note'>Intérêts de retard (estimation)</p><p class='montant'>" + f(it) + "</p><ul class='detail'><li>Retard : " + k + " mois ou fraction de mois</li><li>Taux : " + (local ? "10 % pour un impôt local" : "5 % + " + Math.max(0, k - 1) + " × 0,5 % = " + d(taux * 100) + " %") + " (art. 665)</li>";
      html += "<li>Pénalité : " + f(pen) + " (" + d(tp * 100) + " %, " + (sit === "recidive" ? "récidive ou activité non déclarée, art. 671-IV" : sit === "retenue" ? "retenue ou taxe collectée non reversée, ou mauvaise foi, art. 671-III" : "retard de paiement, art. 671-I") + ")</li>";
      html += "<li><strong>Total à régler : " + f(imp + it + pen) + "</strong></li></ul><p class='note'>Ces pénalités s'ajoutent aux intérêts de retard de l'article 665. En cas de récidive, les amendes et pénalités sont doublées (art. 671-VII). Le mode de décompte exact des mois et la pénalité applicable à votre situation sont à confirmer auprès de votre centre des services fiscaux.</p>";
      sortie(form, html);
    },
    enreg: function (form) {
      var prix = val(form, "prix"), nat = txt(form, "nature"), achat = val(form, "achat"), amelio = val(form, "amelio"), nu = txt(form, "terrain") === "nu";
      if (!prix) return sortie(form, "<p class='note'>Indiquez le prix de vente.</p>");
      var T = { immeuble: [0.05, "art. 472-II-1"], fonds: [0.05, "art. 472-II-5"], social: [0.01, "art. 472-V-1"], meuble: [0.03, "art. 472-III-1"], occasion: [0.02, "art. 472-IV-4"], neuf: [0.01, "art. 472-V-10"] };
      var tt = T[nat] || T.immeuble, t = tt[0], dr = prix * t;
      var html = "<p class='note'>Droits d'enregistrement à la charge de l'acheteur</p><p class='montant'>" + f(dr) + "</p><ul class='detail'><li>" + f(prix) + " × " + d(t * 100) + " % (" + tt[1] + ")</li><li>Hors frais de publicité foncière et honoraires du notaire</li></ul>";
      if (nat === "social") html += "<p class='note'>Le taux de 1 % est réservé aux ventes de logements par des promoteurs agréés de l'habitat social, dans les conditions du décret n° 2016-448 (notamment un prix TTC au plus égal à 20 millions de FCFA et un acquéreur primo-accédant).</p>";
      if (nat === "fonds") html += "<p class='note'>La taxe de plus-value immobilière vise les terrains, bâtis ou non, et les droits réels immobiliers (CGI, art. 556) : elle n'est pas calculée pour la cession directe d'un fonds de commerce ou d'une clientèle.</p>";
      if (achat && nat === "immeuble") {
        var base = achat * 1.2 + amelio, pv = Math.max(0, prix - base), tp = nu ? 0.15 : 0.10;
        html += "<p><strong>Plus-value du vendeur : " + f(pv) + ", taxe de " + d(tp * 100) + " % : " + f(pv * tp) + "</strong></p><ul class='detail'><li>Prix d'achat majoré de 20 % de frais forfaitaires : " + f(achat * 1.2) + " (art. 557)</li>" + (amelio ? "<li>Dépenses d'amélioration permanente et commissions d'intermédiaires justifiées : " + f(amelio) + " (art. 558)</li>" : "") + "<li>Taux de " + (nu ? "15 % pour un terrain non bâti ou insuffisamment bâti" : "10 %") + " (art. 556), payée à l'enregistrement</li></ul>";
        html += "<p class='note'>Estimation prudente, probablement supérieure à la taxe réellement due : le prix d'acquisition et les améliorations sont réévalués par des coefficients fixés par arrêté (art. 558), que ce calcul n'applique pas. Si le bien a été reçu par donation ou succession, la valeur d'acquisition est sa valeur vénale à cette date (art. 556-3). Certaines cessions sont exonérées, notamment celles des immeubles de l'État, de ses établissements publics administratifs et des sociétés de promotion de l'habitat à participation publique majoritaire (art. 562). Faites confirmer le calcul par le notaire.</p>";
      } else if (nat !== "immeuble" && achat) {
        html += "<p class='note'>Le prix d'achat du vendeur n'est pas utilisé : la plus-value n'est calculée que pour un immeuble ou un droit réel immobilier.</p>";
      }
      sortie(form, html);
    },
    tvar: function (form) {
      var col = val(form, "collectee"), ded = val(form, "deductible"), rep = val(form, "report"), pre = Math.min(val(form, "precompte"), col);
      if (!col && !ded) return sortie(form, "<p class='note'>Indiquez la TVA facturée et la TVA payée sur vos achats.</p>");
      var solde = col - pre - ded - rep, html;
      if (solde >= 0) {
        html = "<p class='note'>TVA à reverser pour le mois</p><p class='montant'>" + f(solde) + "</p>";
      } else {
        html = "<p class='note'>Crédit de TVA à reporter</p><p class='montant'>" + f(-solde) + "</p>";
      }
      html += "<ul class='detail'><li>TVA collectée sur vos ventes : " + f(col) + "</li>" + (pre ? "<li>Moins la TVA précomptée par vos clients, qu'ils versent eux-mêmes au Trésor : " + f(pre) + " (art. 372)</li>" : "") + "<li>TVA déductible sur vos achats du mois : " + f(ded) + " (déduction au titre du mois de réception de la facture, ou dans les deux ans, art. 379)</li>" + (rep ? "<li>Crédit reporté du mois précédent : " + f(rep) + "</li>" : "") + "</ul>";
      if (solde < 0) html += "<p class='note'>Un crédit peut être remboursé à partir de 500 000 FCFA s'il provient du précompte, d'exonérations ouvrant droit à déduction ou de biens d'investissement, sur demande trimestrielle déposée dans les deux ans (art. 390 et 391). Les revendeurs en l'état de biens sont en principe exclus du remboursement, sauf pour le crédit provenant du précompte ou d'exonérations ouvrant droit à déduction (art. 390, 1 et 6). Les établissements touristiques agréés et les loueurs ne peuvent obtenir aucun remboursement (art. 390, 9).</p>";
      html += "<p class='note'>Si votre client est soumis au précompte (art. 372), il retient la TVA de votre facture et la verse lui-même au Trésor : ne la comptez pas dans la TVA à reverser (champ « TVA précomptée par vos clients »). Vos propres achats restent déductibles, et le crédit qui en résulte peut être remboursé dans les conditions de l'article 390. Notre lecture de l'article 372, 2 : faites-la confirmer par votre centre des services fiscaux.</p>";
      sortie(form, html);
    },
    cgf: function (form) {
      var l = val(form, "loyer"), per = txt(form, "periode");
      if (!l) return sortie(form, "<p class='note'>Indiquez le loyer brut annuel prévisionnel.</p>");
      var an = per === "mois" ? l * 12 : l;
      if (an > 30000000) return sortie(form, "<p class='note'>Au-delà de 30 000 000 FCFA de loyer brut annuel, vous ne relevez pas de la contribution globale foncière (art. 75) : vos loyers sont imposés à l'impôt sur le revenu, après la déduction forfaitaire de 30 % (art. 66 à 68 et 75, 5).</p>");
      var fr = an <= 12000000 ? 1 : an <= 18000000 ? 1.5 : 2, imp = Math.max(an * fr / 12, 30000);
      var html = "<p class='note'>Contribution globale foncière annuelle</p><p class='montant'>" + f(imp) + "</p><ul class='detail'><li>Loyer brut annuel prévisionnel : " + f(an) + "</li><li>Fraction applicable : " + d(fr) + "/12, soit " + (fr === 1 ? "un mois" : fr === 1.5 ? "un mois et demi" : "deux mois") + " de loyer (art. 78)</li>" + (an * fr / 12 < 30000 ? "<li>Porté au minimum de 30 000 FCFA (art. 78)</li>" : "") + "<li>Déclaration avant le 1er février, paiement en trois fois : fin février, fin avril et fin juin (art. 79)</li></ul>";
      html += "<p class='note'>La contribution globale foncière est un régime sur option, réservé aux personnes physiques et aux associés personnes physiques de sociétés civiles immobilières ; elle ne s'applique pas aux sociétés (art. 75). Elle se calcule sur le loyer brut annuel prévisionnel, c'est-à-dire les loyers que vous comptez percevoir dans l'année (art. 75, 4 et 78). Les retenues opérées par vos locataires sur les loyers restent acquises au Trésor et ne se déduisent pas de la contribution (art. 76).</p><p class='note'>Notre lecture de l'article 78 : la fraction s'applique à l'ensemble du loyer annuel, selon la tranche où il se situe. Faites confirmer en cas de doute.</p>";
      sortie(form, html);
    },
    cel: function (form) {
      var loyer = val(form, "loyer"), statut = txt(form, "local"), va = val(form, "va"), ca = val(form, "ca"), faible = txt(form, "secteur") === "faible", simplifie = txt(form, "regime") === "simplifie";
      if (!loyer && !va && !ca) return sortie(form, "<p class='note'>Indiquez au moins la valeur locative de vos locaux ou votre valeur ajoutée.</p>");
      var tl = statut === "bilan" ? 0.20 : 0.15, cvl = loyer * tl;
      var tmin = faible ? 0.00075 : 0.0015, vaRet = ca > 0 ? Math.min(va, ca * 0.70) : va, plaf = ca > 0 && va > ca * 0.70;
      var cva = simplifie ? ca * tmin : Math.max(vaRet * 0.01, ca * tmin);
      var html = "<p class='note'>Contribution économique locale de l'année (estimation)</p><p class='montant'>" + f(cvl + cva) + "</p><ul class='detail'>";
      html += "<li>Valeur locative annuelle : " + f(loyer) + " × " + d(tl * 100) + " % = " + f(cvl) + " (art. 330), déclaration avant le 31 janvier (art. 333)</li>";
      if (simplifie) {
        html += "<li>Réel simplifié : la contribution sur la valeur ajoutée est égale au minimum de " + d(tmin * 100) + " % du chiffre d'affaires, soit " + f(cva) + " (art. 337, 7)</li>";
      } else {
        html += "<li>Valeur ajoutée de l'an dernier : " + f(va) + (plaf ? ", retenue dans la limite de 70 % du chiffre d'affaires, soit " + f(vaRet) + " (art. 336, 4)" : "") + " × 1 % = " + f(vaRet * 0.01) + " ; minimum " + d(tmin * 100) + " % du chiffre d'affaires = " + f(ca * tmin) + " ; on retient " + f(cva) + " (art. 337)</li>";
        if (!ca && va) html += "<li>Sans chiffre d'affaires, le plafond de 70 % de la valeur ajoutée (art. 336, 4) et le minimum de l'article 337 ne sont pas appliqués : indiquez-le pour un calcul complet</li>";
      }
      html += "<li>Contribution sur la valeur ajoutée : déclaration avant le 30 avril, paiement avant le 31 juillet (art. 341 et 342) ; non due l'année de création (art. 338)</li></ul><p class='note'>Opérateurs de télécommunications (0,30 % du chiffre d'affaires, art. 337, 8) et exploitants d'installations portuaires (1,5 % du chiffre d'affaires, art. 340) relèvent de régimes particuliers, non calculés ici. L'année de création, la contribution sur la valeur locative est calculée au prorata du temps d'exploitation (art. 332).</p>";
      sortie(form, html);
    },
    pension: function (form) {
      var m = val(form, "pension"), parts = txt(form, "parts") || "1", src = txt(form, "source"), conjoint = coche(form, "conjoint");
      if (!m) return sortie(form, "<p class='note'>Indiquez la pension mensuelle brute.</p>");
      var an = m * 12, ab = Math.min(an, Math.max(an * 0.40, 1800000)), rev = Math.floor((an - ab) / 1000) * 1000;
      var b = impotBareme(rev), rd = REDUC[parts] || REDUC["1"];
      var red = rd[0] ? Math.min(Math.max(b.imp * rd[0], rd[1]), rd[2]) : 0;
      red = Math.min(red, b.imp);
      var net = Math.min(Math.max(0, b.imp - red), rev * 0.43), dec = src === "etrangere" ? net * 0.80 : 0, fin = net - dec;
      var tr1 = src === "senegal" ? trimf(an) : 0, tr = tr1 * (conjoint ? 2 : 1);
      var html = "<p class='note'>Impôt sur le revenu annuel estimé sur la pension</p><p class='montant'>" + f(fin) + "</p><ul class='detail'><li>Pension annuelle : " + f(an) + "</li><li>Abattement de 40 %, au minimum 1 800 000 FCFA : " + f(ab) + " (art. 164)</li><li>Revenu imposable arrondi : " + f(rev) + "</li><li>Impôt au barème après réduction pour " + parts.replace(".", ",") + " part" + (parts !== "1" ? "s" : "") + " : " + f(net) + " (art. 173 et 174)</li>";
      if (dec) html += "<li>Décote de 80 % pour pension de source étrangère versée sur un compte en FCFA au Sénégal : " + f(dec) + " (art. 60, 5 et 180, 1)</li>";
      html += "<li>Soit environ " + f(fin / 12) + " par mois</li>";
      if (tr) html += "<li>TRIMF retenue par la caisse" + (conjoint ? ", pour vous-même et votre conjoint sans revenus (2 × " + f(tr1) + ")" : "") + " : " + f(tr) + " par an (art. 275 et 282" + (conjoint ? " ; conjoint sans revenus, art. 276" : "") + ")</li>";
      html += "</ul><p class='note'>L'abattement de 30 % des salaires ne s'applique pas aux pensions (art. 168). " + (src === "senegal" ? (conjoint ? "Option cochée : lue à la lettre, la règle de l'article 276 rend le titulaire imposable à la TRIMF pour lui-même et pour son conjoint sans revenus ; la pratique de la caisse est à confirmer. " : "Conjoint sans revenus ? Lue à la lettre, la règle de l'article 276 rend le titulaire imposable à la TRIMF pour lui-même et pour son conjoint : cochez l'option pour ajouter une seconde TRIMF. ") : "La TRIMF n'est pas due sur une pension versée par une caisse domiciliée hors du Sénégal (art. 277, 2). ") + (src === "etrangere" ? "Décote de 80 % réservée aux contribuables exclusivement titulaires de pensions de source étrangère, imposés d'après leur déclaration, qui joignent les attestations du débirentier et de la banque (art. 60, 5 et 180, 1) : si vous avez d'autres revenus imposables au Sénégal, l'impôt sur ces revenus est calculé à part (art. 180, 2)." : "") + "</p>";
      sortie(form, html);
    },
    avn: function (form) {
      var zone = txt(form, "zone"), pieces = val(form, "pieces"), veh = txt(form, "vehicule"), gard = val(form, "gardien"), cuis = val(form, "cuisinier"), autres = val(form, "autres"), nourr = val(form, "nourriture"), part = val(form, "retenue");
      var pp = zone === "dakar" ? 33500 : zone === "region" ? 20000 : 13500, L = [], tot = 0;
      function ajoute(lib, v) { if (v > 0) { L.push("<li>" + lib + " : " + f(v) + "</li>"); tot += v; } }
      ajoute("Logement, " + pieces + " pièce" + (pieces > 1 ? "s" : "") + " principale" + (pieces > 1 ? "s" : "") + " × " + f(pp), pieces * pp);
      ajoute("Gardien ou jardinier", gard * 61700);
      ajoute("Cuisinier ou maître d'hôtel", cuis * 92500);
      ajoute("Autres gens de maison", autres * 35600);
      ["eau", "elec", "tel"].forEach(function (k, i) { var el = form.elements[k]; if (el && el.checked) ajoute(["Eau", "Électricité", "Téléphone"][i], [10500, 30200, 67000][i]); });
      ajoute("Nourriture fournie par l'employeur (valeur réelle, art. 1er de l'arrêté)", nourr);
      ajoute("Véhicule de fonction", veh === "petit" ? 26000 : veh === "grand" ? 77500 : 0);
      if (!tot) return sortie(form, "<p class='note'>Indiquez au moins un avantage.</p>");
      var base = Math.max(0, tot - part);
      var html = "<p class='note'>Avantages en nature à ajouter au salaire brut imposable, par mois</p><p class='montant'>" + f(base) + "</p><ul class='detail'>" + L.join("") + (part ? "<li>Moins la participation retenue sur votre salaire : " + f(part) + "</li>" : "") + "<li>Sur l'année : " + f(base * 12) + "</li></ul><p class='note'>Barème de l'arrêté n° 012914 du 31 juillet 2013 (art. 166). Une indemnité en argent remplaçant l'avantage est imposable pour son montant total.</p>";
      sortie(form, html);
    },
    delais: function (form) {
      var n = dt(txt(form, "notif")), t = dt(txt(form, "titre"));
      if (!n && !t) return sortie(form, "<p class='note'>Indiquez au moins une date.</p>");
      /* Délais francs (art. 717) : le délai de 30 jours court du lendemain de la réception et expire le 31e jour ; un délai en mois expire le jour de même quantième. Un samedi ou un dimanche est reporté au lundi ; les jours fériés ne sont pas connus du calcul. */
      function ouvre(x) { var y = new Date(x.getTime()); while (y.getDay() === 0 || y.getDay() === 6) y.setDate(y.getDate() + 1); return y; }
      function limite(x) { var o = ouvre(x); return o.getTime() === x.getTime() ? fd(x, true) : fd(x, true) + ", reporté au " + fd(o, true) + " (jour non ouvrable, art. 717)"; }
      var html = "<ul class='detail'>";
      if (n) html += "<li><strong>Réponse à la notification de redressement : dernier jour le " + limite(plusJours(n, 31)) + "</strong> (trente jours francs, art. 611 et 717). Sans réponse dans ce délai, le redressement est réputé accepté (art. 611, II).</li>";
      if (t) {
        var rh = plusMois(t, 2), rep = plusMois(rh, 3), trib = plusMois(rep, 2);
        html += "<li><strong>Recours hiérarchique : dernier jour le " + limite(rh) + "</strong> (deux mois à compter de la notification du titre de perception, art. 707 et 717)</li><li>Si vous le déposez le dernier jour, l'administration a jusqu'au " + fd(rep) + " pour répondre ; son silence vaut rejet (art. 708)</li><li>Saisine du tribunal : au plus tard deux mois après le rejet, soit le " + fd(trib) + " au plus tard dans ce cas, en joignant la preuve du dépôt du recours hiérarchique (art. 709)</li>";
      }
      html += "</ul><p class='note'>Dates indicatives. Les délais du CGI sont des délais francs (art. 717) : le jour de la notification n'est pas compté, et un délai qui expire un jour non ouvrable est prorogé au premier jour ouvrable suivant. Les jours fériés ne sont pas pris en compte ici. Par prudence, déposez avant la date affichée et gardez la preuve de dépôt.</p>";
      sortie(form, html);
    }
  };

  document.querySelectorAll("form[data-calc]").forEach(function (form) {
    var fn = CALCS[form.getAttribute("data-calc")];
    if (!fn) return;
    form.addEventListener("submit", function (ev) { ev.preventDefault(); fn(form); });
    form.addEventListener("input", function () { if (form.dataset.lance) fn(form); });
    form.addEventListener("change", function () { if (form.dataset.lance) fn(form); });
    form.addEventListener("submit", function () { form.dataset.lance = "1"; });
  });

  /* Quiz */
  document.querySelectorAll("[data-quiz]").forEach(function (quiz) {
    var blocs = quiz.querySelectorAll(".quiz-q"), score = 0, faits = 0, total = blocs.length;
    var aff = quiz.querySelector(".score"), rail = quiz.querySelector(".rail i");
    function maj() {
      if (rail) rail.style.width = (faits / total * 100) + "%";
      aff.textContent = faits < total ? "Score : " + score + " / " + faits + " (" + (total - faits) + " question(s) restante(s))" : "Résultat final : " + score + " / " + total + (score === total ? ". Sans faute." : score >= total * 0.7 ? ". Solide." : ". Les fiches liées vous aideront à combler les écarts.");
    }
    blocs.forEach(function (b) {
      var bonne = parseInt(b.getAttribute("data-bonne"), 10);
      var boutons = b.querySelectorAll("button");
      boutons.forEach(function (bt, i) {
        bt.addEventListener("click", function () {
          boutons.forEach(function (x, k) { x.disabled = true; if (k === bonne) x.classList.add("juste"); });
          if (i === bonne) { score++; } else { bt.classList.add("faux"); }
          faits++;
          var ex = b.querySelector(".explication"); ex.hidden = false;
          maj();
        });
      });
    });
    maj();
  });

  /* ---------- modèles de lettres ---------- */
  document.querySelectorAll("form[data-lettre]").forEach(function (form) {
    var cible = document.getElementById("lettre-texte"), alerte = document.querySelector(".lettre-alerte");
    function v(n) { var el = form.elements[n]; return el ? String(el.value || "").trim() : ""; }
    function h(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function trou(t, lib) { return t ? h(t) : "<mark>[" + lib + "]</mark>"; }
    function mt(n) { return n ? fmt.format(+n).replace(/ | /g, " ") + " FCFA" : ""; }
    function dfr(s) { var x = dt(s); return x ? fd(x) : ""; }
    function paras(t) { return t ? t.split(/\n+/).filter(Boolean).map(function (l) { return "<p>" + h(l) + "</p>"; }).join("") : "<p><mark>[vos motifs]</mark></p>"; }
    function liste(t) { return t ? "<ul>" + t.split(/\n+/).filter(Boolean).map(function (l) { return "<li>" + h(l) + "</li>"; }).join("") + "</ul>" : "<ul><li><mark>[pièces jointes]</mark></li></ul>"; }
    function rendre() {
      var m = (form.querySelector("input[name=modele]:checked") || {}).value || "recours";
      form.querySelectorAll("[data-pour]").forEach(function (el) { el.hidden = el.getAttribute("data-pour") !== m; });
      var civ = v("civ") || "Monsieur", ville = v("ville"), auj = fd(new Date());
      var exp = "<p class='l-exp'>" + trou(v("nom"), "nom et prénom ou raison sociale") + (v("ninea") ? "<br>NINEA : " + h(v("ninea")) : "") + "<br>" + trou(v("adresse"), "adresse") + "</p>";
      var dest, objet, corps, appel, fin = "<p>Je vous prie d'agréer, " + civ + " %s, l'expression de ma haute considération.</p>";
      var mont = trou(mt(v("montant")), "montant"), ref = trou(v("ref"), "référence"), imp = trou(v("impot"), "impôt concerné"), date = trou(dfr(v("date")), "date");
      alerte.innerHTML = "";
      if (m === "recours") {
        dest = civ + " le Directeur général des Impôts et des Domaines";
        appel = civ + " le Directeur général";
        objet = "Recours hiérarchique contre le titre de perception n° " + ref + " (article 707 du Code général des impôts)";
        corps = "<p>Par la présente, je forme un recours hiérarchique, sur le fondement de l'article 707 du Code général des impôts, contre l'imposition mise à ma charge à la suite d'un contrôle fiscal, au titre de " + imp + ", pour un montant de " + mont + ", notifiée par le titre de perception n° " + ref + " reçu le " + date + ".</p>"
          + "<p>Ce recours est déposé dans le délai de deux mois prévu par l'article 707. Je n'ai pas accepté les montants réclamés au cours de la procédure de rappel de droits, et je n'ai saisi aucune juridiction.</p>"
          + "<p>Ma contestation porte sur les questions de droit suivantes :</p>" + paras(v("motifs"))
          + "<p>Vous trouverez ci-joint la copie des éléments de la procédure contestée et les justificatifs de ma demande :</p>" + liste(v("pieces"))
          + "<p>Je vous prie de bien vouloir prononcer le dégrèvement des droits et pénalités contestés. Je prends note qu'à défaut de réponse dans un délai de trois mois, ma demande serait réputée rejetée (article 708).</p>";
        fin = fin.replace("%s", "le Directeur général");
        var dn = dt(v("date"));
        if (dn) { var lim = plusMois(dn, 2); alerte.innerHTML = "<p class='note'>Dernier jour indicatif de dépôt : <strong>" + fd(lim, true) + "</strong> (deux mois à compter de la notification, délai franc, art. 707 et 717). Par prudence, déposez avant. " + (lim < new Date() ? "<strong>Ce délai semble dépassé.</strong>" : "") + "</p>"; }
        alerte.innerHTML += "<p class='note'>Vérifiez que vous avez répondu dans les trente jours à la notification de redressement : à défaut, le redressement est réputé accepté (art. 611, II) et le recours risque d'être irrecevable (art. 707, III). Le recours doit porter sur des questions de droit et être appuyé des copies des éléments de la procédure contestée (art. 707, II). En cas de rejet ou de silence pendant trois mois, vous aurez deux mois pour saisir le tribunal, en joignant la preuve du dépôt de ce recours (art. 708 et 709).</p>";
      } else if (m === "remise") {
        dest = civ + " le Ministre chargé des Finances<br>sous couvert de " + civ + " le Chef du " + trou(v("service"), "centre des services fiscaux");
        appel = civ + " le Ministre";
        objet = "Demande de remise ou de modération de dette fiscale (article 706 du Code général des impôts)";
        corps = "<p>J'ai l'honneur de solliciter, sur le fondement de l'article 706 du Code général des impôts, la remise ou à défaut la modération de ma dette fiscale d'un montant de " + mont + ", au titre de " + imp + " (référence " + ref + ").</p>"
          + "<p>Je reconnais le bien-fondé de cette imposition. Ma situation économique et financière ne me permet cependant pas de m'en acquitter, pour les raisons suivantes :</p>" + paras(v("motifs"))
          + "<p>Conformément à l'article 706, j'ai consenti un effort fiscal auprès du comptable compétent en versant la somme de " + trou(mt(v("effort")), "montant versé") + ", dont la quittance est jointe.</p>"
          + "<p>Je joins la copie du titre exécutoire, la quittance des paiements effectués au titre de l'effort fiscal et les justificatifs de ma situation (arrêté n° 025903 du 26 novembre 2018, art. 3) :</p>" + liste(v("pieces"))
          + "<p>Je sais que cette demande ne suspend pas le recouvrement, et qu'elle ne peut porter sur des impôts que j'aurais collectés ou retenus pour le compte du Trésor.</p>";
        fin = fin.replace("%s", "le Ministre");
        alerte.innerHTML = "<p class='note'>Une seule demande est possible pour une même dette, et elle est irrecevable sans versement préalable au comptable (art. 706). Sans copie du titre exécutoire ni preuve de l'effort fiscal minimum fixé par l'arrêté du 26 novembre 2018, la demande est irrecevable (art. 3 de l'arrêté). L'effort fiscal minimum dépend de la dette : pour une personne physique, par exemple, 15 % (au moins 5 000 FCFA) sous 100 000 FCFA, 10 % (au moins 50 000 FCFA) de 100 000 à 5 000 000 FCFA, 5 % (au moins 500 000 FCFA) jusqu'à 20 000 000 FCFA, 2 % (au moins 1 000 000 FCFA) au-delà ; pour une personne morale, de 20 % à 2 % avec des minimums plus élevés (art. 4 de l'arrêté). La remise est exclue pour les impôts collectés ou retenus et leurs pénalités, en cas de manœuvres frauduleuses, de récidive ou de procédure collective (art. 706 et art. 8 de l'arrêté).</p>";
      } else if (m === "restitution") {
        dest = civ + " le Chef du " + trou(v("service"), "centre des services fiscaux");
        appel = civ + " le Chef de centre";
        objet = "Réclamation en restitution (articles 692 et 693 du Code général des impôts)";
        corps = "<p>J'ai l'honneur de vous demander, sur le fondement des articles 692 et 693 du Code général des impôts, la restitution de la somme de " + mont + ", versée le " + date + " au titre de " + imp + " (référence " + ref + ").</p>"
          + "<p>Cette demande est présentée dans le délai prévu à l'article 693 du Code. Elle est motivée par les éléments suivants :</p>" + paras(v("motifs"))
          + "<p>Je joins les pièces établissant le bien-fondé de ma demande (article 692) :</p>" + liste(v("pieces"))
          + "<p>Je vous remercie de bien vouloir procéder au remboursement de cette somme.</p>";
        fin = fin.replace("%s", "le Chef de centre");
        var dp = dt(v("date"));
        if (dp) { var l2 = plusMois(dp, 24); alerte.innerHTML = "<p class='note'>Date limite indicative en règle générale : <strong>" + fd(l2, true) + "</strong> (deux ans après le paiement, art. 693). " + (l2 < new Date() ? "<strong>Ce délai semble dépassé.</strong>" : "") + "</p>"; }
        alerte.innerHTML += "<p class='note'>Le délai de deux ans court du paiement, sauf disposition contraire : il court de l'événement en cas de destruction, d'exportation ou de décision de justice (art. 693, II), et l'excédent de retenues sur prestations se réclame avant le 1er avril de l'année suivante (art. 200, 9). Certains impôts ont un délai propre. Joignez les pièces qui établissent l'erreur (art. 692).</p>";
      } else {
        dest = civ + " le Chef du " + trou(v("service"), "centre des services fiscaux");
        appel = civ + " le Chef de centre";
        objet = "Demande de délivrance d'un quitus fiscal (article 599 du Code général des impôts)";
        corps = "<p>J'ai l'honneur de solliciter la délivrance d'un quitus fiscal, conformément à l'article 599 du Code général des impôts.</p>"
          + "<p>Ce quitus m'est nécessaire pour les raisons suivantes :</p>" + paras(v("motifs"))
          + "<p>Je joins les pièces justificatives de ma situation fiscale :</p>" + liste(v("pieces"))
          + "<p>Je m'acquitterai du droit de timbre de 2 000 FCFA prévu par l'article 524 du Code.</p>";
        fin = fin.replace("%s", "le Chef de centre");
      }
      cible.innerHTML = exp + "<p class='l-dest'>" + dest + "</p><p class='l-lieu'>" + (ville ? h(ville) : "<mark>[ville]</mark>") + ", le " + auj + "</p><p><strong>Objet :</strong> " + objet + "</p><p>" + appel + ",</p>" + corps + fin + "<p class='l-sign'>" + trou(v("nom"), "signature") + "</p>";
    }
    form.addEventListener("input", rendre);
    form.addEventListener("change", rendre);
    rendre();
    var bc = document.querySelector("[data-copier]"), bi = document.querySelector("[data-imprimer]");
    if (bc) bc.addEventListener("click", function () {
      var t = cible.innerText;
      try { navigator.clipboard.writeText(t).then(function () { bc.textContent = "Texte copié"; }); } catch (e) { bc.textContent = "Sélectionnez le texte pour le copier"; }
    });
    if (bi) bi.addEventListener("click", function () { document.body.classList.add("impression-lettre"); window.print(); setTimeout(function () { document.body.classList.remove("impression-lettre"); }, 500); });
  });

  /* ---------- jeu Droit ou mythe ---------- */
  document.querySelectorAll("[data-jeu]").forEach(function (jeu) {
    var src = document.getElementById("jeu-data"); if (!src) return;
    var TOUT = JSON.parse(src.textContent), N = 12, DUREE = 12000;
    var q = jeu.querySelector.bind(jeu), carte = q(".jeu-texte"), expl = q(".jeu-expl"), go = q(".jeu-go"), bd = q(".jeu-droit"), bm = q(".jeu-mythe"), suiv = q(".jeu-suivant"), fin = q(".jeu-fin"), rail = q(".jeu-chrono i"), num = q(".jeu-num"), sc = q(".jeu-score"), se = q(".jeu-serie");
    var tirage, i, score, serie, bons, t0, timer, fini;
    function melange(a) { a = a.slice(); for (var k = a.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)); var x = a[k]; a[k] = a[j]; a[j] = x; } return a; }
    function maj() { sc.textContent = score + " point" + (score > 1 ? "s" : ""); se.textContent = serie > 1 ? "Série de " + serie : ""; }
    function montrer() {
      fini = false; expl.innerHTML = ""; suiv.hidden = true; bd.hidden = bm.hidden = false; bd.disabled = bm.disabled = false;
      num.textContent = "Affirmation " + (i + 1) + " sur " + N; carte.textContent = tirage[i].a; jeu.classList.remove("jeu-ok", "jeu-ko");
      t0 = Date.now(); clearInterval(timer);
      timer = setInterval(function () { var r = Math.max(0, 1 - (Date.now() - t0) / DUREE); rail.style.width = (r * 100) + "%"; if (r <= 0) repondre(null); }, 100);
    }
    function repondre(choix) {
      if (fini) return; fini = true; clearInterval(timer);
      var it = tirage[i], ok = choix === it.v, reste = Math.max(0, DUREE - (Date.now() - t0));
      if (ok) { serie++; bons++; score += 100 + Math.round(reste / 100) + (serie > 2 ? 20 * (serie - 2) : 0); } else serie = 0;
      maj(); bd.disabled = bm.disabled = true; jeu.classList.add(ok ? "jeu-ok" : "jeu-ko");
      expl.innerHTML = "<p><strong>" + (choix === null ? "Temps écoulé. " : ok ? "Bien vu. " : "Raté. ") + "C'est " + (it.v ? "le droit" : "un mythe") + ".</strong> " + it.x + " <a href='/fiches/" + it.f + "/'>Lire la fiche</a></p>";
      suiv.hidden = false; suiv.textContent = i < N - 1 ? "Suivant" : "Voir mon score"; suiv.focus();
    }
    function terminer() {
      bd.hidden = bm.hidden = true; suiv.hidden = true; expl.innerHTML = ""; rail.style.width = "0";
      var rec = 0; try { rec = +localStorage.getItem("impots-jeu-record") || 0; if (score > rec) localStorage.setItem("impots-jeu-record", score); } catch (e) {}
      carte.textContent = bons + " bonnes réponses sur " + N + ".";
      fin.hidden = false;
      fin.innerHTML = "<p class='montant'>" + score + " points</p><p>" + (score > rec && rec ? "Nouveau record personnel !" : rec ? "Votre record : " + Math.max(rec, score) + " points." : "") + "</p><p>" + (bons >= 10 ? "Vous connaissez le Code mieux que beaucoup de contribuables." : bons >= 7 ? "Belle base. Les fiches vous aideront à combler les trous." : "Les idées reçues ont la vie dure : les fiches sont là pour ça.") + "</p>";
      go.hidden = false; go.textContent = "Rejouer";
    }
    go.addEventListener("click", function () { tirage = melange(TOUT).slice(0, N); i = 0; score = 0; serie = 0; bons = 0; fin.hidden = true; go.hidden = true; maj(); montrer(); });
    bd.addEventListener("click", function () { repondre(true); });
    bm.addEventListener("click", function () { repondre(false); });
    suiv.addEventListener("click", function () { i++; if (i < N) montrer(); else terminer(); });
  });

})();
