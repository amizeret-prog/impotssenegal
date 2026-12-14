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
  var CALCS = {
    ir: function (form) {
      var brut = val(form, "brut"), parts = txt(form, "parts") || "1";
      if (!brut) return sortie(form, "<p class='note'>Indiquez le salaire brut imposable mensuel.</p>");
      var an = brut * 12, ab = Math.min(an * 0.30, 900000), rev = Math.floor((an - ab) / 1000) * 1000;
      var b = impotBareme(rev), rd = REDUC[parts] || REDUC["1"];
      var red = rd[0] ? Math.min(Math.max(b.imp * rd[0], rd[1]), rd[2]) : 0;
      red = Math.min(red, b.imp);
      var net = Math.max(0, b.imp - red);
      net = Math.min(net, rev * 0.43);
      var rows = b.lignes.map(function (l) { return "<tr><td>" + f(l[0]) + " à " + (l[1] === Infinity ? "plus" : f(l[1])) + "</td><td>" + d(l[2] * 100) + " %</td><td>" + f(l[3]) + "</td></tr>"; }).join("");
      var html = "<p class='note'>Impôt sur le revenu retenu chaque mois (estimation)</p><p class='montant'>" + f(net / 12) + "</p>";
      html += "<ul class='detail'><li>Salaire brut annuel : " + f(an) + "</li><li>Abattement de 30 % plafonné : " + f(ab) + (an * 0.30 > 900000 ? " (plafond de 900 000 atteint)" : "") + " (art. 168 et 182)</li><li>Revenu imposable arrondi : " + f(rev) + "</li></ul>";
      if (rows) html += "<div class='table-defile'><table><thead><tr><th>Tranche</th><th>Taux</th><th>Impôt</th></tr></thead><tbody>" + rows + "<tr><td><strong>Impôt brut</strong></td><td></td><td><strong>" + f(b.imp) + "</strong></td></tr></tbody></table></div>";
      html += "<ul class='detail'><li>Réduction pour " + parts.replace(".", ",") + " part" + (parts !== "1" ? "s" : "") + " : " + f(red) + (rd[0] ? " (" + d(rd[0] * 100) + " %, entre " + f(rd[1]) + " et " + f(rd[2]) + ", art. 174)" : "") + "</li><li><strong>Impôt annuel : " + f(net) + "</strong></li><li>Salaire net d'impôt sur le revenu : environ " + f(brut - net / 12) + " par mois, avant cotisations sociales et taxe du minimum fiscal</li></ul>";
      html += "<p class='note'>CGI en vigueur (édition DGID de janvier 2025). Le projet de nouveau CGI n'annonce pas de changement du barème.</p>";
      sortie(form, html);
    },
    cfce: function (form) {
      var m = val(form, "masse"), j = Math.min(val(form, "jeunes"), m);
      if (!m) return sortie(form, "<p class='note'>Indiquez la masse salariale brute mensuelle.</p>");
      var auj = m * 0.03, html = "<p class='note'>CFCE du mois, règle en vigueur</p><p class='montant'>" + f(auj) + "</p><ul class='detail'><li>" + f(m) + " × 3 % (art. 267)</li><li>Sur douze mois : " + f(auj * 12) + "</li><li>À verser dans les quinze premiers jours du mois suivant, avec la retenue sur salaires (art. 268)</li></ul>";
      if (j > 0) {
        var proj = (m - j) * 0.03;
        html += "<p><strong>Simulation de la mesure annoncée (salaires des moins de 30 ans exclus) : " + f(proj) + " par mois</strong>, soit " + f(auj - proj) + " d'économie mensuelle et " + f((auj - proj) * 12) + " par an.</p><p class='note'>Mesure du projet de nouveau CGI, pas encore en vigueur. Les conditions exactes seront connues avec le texte.</p>";
      }
      sortie(form, html);
    },
    cgu: function (form) {
      var ca = val(form, "ca"), act = txt(form, "activite");
      if (!ca) return sortie(form, "<p class='note'>Indiquez le chiffre d'affaires de l'année précédente.</p>");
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
      var imp = val(form, "impot"), l = dt(txt(form, "limite")), p = dt(txt(form, "paye")) || new Date(), local = txt(form, "nature") === "local", decl = txt(form, "decl");
      if (!imp || !l) return sortie(form, "<p class='note'>Indiquez l'impôt dû et la date limite de paiement.</p>");
      if (p <= l) return sortie(form, "<p class='note'>Paiement dans les délais : pas d'intérêt de retard.</p>");
      var k = 0; while (plusMois(l, k) < p && k < 600) k++;
      var taux = local ? 0.10 : 0.05 + 0.005 * Math.max(0, k - 1), it = imp * taux, pen = decl === "non" ? imp * 0.25 : 0;
      var html = "<p class='note'>Intérêts de retard (estimation)</p><p class='montant'>" + f(it) + "</p><ul class='detail'><li>Retard : " + k + " mois ou fraction de mois</li><li>Taux : " + (local ? "10 % pour un impôt local" : "5 % + " + Math.max(0, k - 1) + " × 0,5 % = " + d(taux * 100) + " %") + " (art. 665)</li>";
      if (pen) html += "<li>Pénalité pour défaut de déclaration ou de paiement : " + f(pen) + " (25 %, art. 671)</li>";
      html += "<li><strong>Total à régler : " + f(imp + it + pen) + "</strong></li></ul><p class='note'>Le mode de décompte exact des mois est à confirmer auprès de votre centre des services fiscaux. En cas de mauvaise foi ou de retenue non reversée, la pénalité est de 50 %.</p>";
      sortie(form, html);
    },
    enreg: function (form) {
      var prix = val(form, "prix"), nat = txt(form, "nature"), achat = val(form, "achat"), nu = txt(form, "terrain") === "nu";
      if (!prix) return sortie(form, "<p class='note'>Indiquez le prix de vente.</p>");
      var t = nat === "social" ? 0.01 : nat === "meuble" ? 0.03 : 0.05, dr = prix * t;
      var html = "<p class='note'>Droits d'enregistrement à la charge de l'acheteur</p><p class='montant'>" + f(dr) + "</p><ul class='detail'><li>" + f(prix) + " × " + d(t * 100) + " % (art. 472)</li><li>Hors frais de publicité foncière et honoraires du notaire</li></ul>";
      if (achat && nat !== "meuble") {
        var base = achat * 1.2, pv = Math.max(0, prix - base), tp = nu ? 0.15 : 0.10;
        html += "<p><strong>Plus-value du vendeur : " + f(pv) + ", taxe de " + d(tp * 100) + " % : " + f(pv * tp) + "</strong></p><ul class='detail'><li>Prix d'achat majoré de 20 % de frais forfaitaires : " + f(base) + " (art. 557)</li><li>Taux de " + (nu ? "15 % pour un terrain non bâti ou insuffisamment bâti" : "10 %") + " (art. 556), payée à l'enregistrement</li></ul>";
      }
      sortie(form, html);
    },
    delais: function (form) {
      var n = dt(txt(form, "notif")), t = dt(txt(form, "titre"));
      if (!n && !t) return sortie(form, "<p class='note'>Indiquez au moins une date.</p>");
      var html = "<ul class='detail'>";
      if (n) html += "<li><strong>Réponse à la notification de redressement : avant le " + fd(plusJours(n, 30), true) + "</strong>. Sans réponse, le redressement est réputé accepté (art. 611).</li>";
      if (t) {
        var rh = plusMois(t, 2), rep = plusMois(rh, 3), trib = plusMois(rep, 2);
        html += "<li><strong>Recours hiérarchique : avant le " + fd(rh, true) + "</strong> (deux mois, art. 707)</li><li>Si vous le déposez le dernier jour, l'administration a jusqu'au " + fd(rep) + " pour répondre ; son silence vaut rejet (art. 708)</li><li>Saisine du tribunal : au plus tard deux mois après le rejet, soit le " + fd(trib) + " au plus tard dans ce cas (art. 709)</li>";
      }
      html += "</ul><p class='note'>Dates indicatives. Les délais du CGI sont des délais francs (art. 717) ; agissez avant la date affichée et gardez la preuve de dépôt.</p>";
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
})();
