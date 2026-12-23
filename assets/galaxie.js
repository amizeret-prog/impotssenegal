/* Galaxie : capture des contacts commune à droitdutravailsenegal.com, keur-jang.com et yoonrh.com.
 * Une seule base (Supabase, fonction capter_contact). Chaque contact laissé est relié à l'outil utilisé,
 * ce qui donne son profil (salarié, RH, dirigeant) et l'offre à lui proposer.
 *
 * Sur ce site :
 *  - calculateurs : résultat toujours gratuit à l'écran ; le détail imprimable (PDF) contre un contact ;
 *  - quiz et jeux : attestation imprimable contre un contact ;
 *  - [data-gx-alertes] : inscription aux alertes (décrets d'application) par WhatsApp ou e-mail ;
 *  - formulaire « Poser une question » : la question est aussi rangée dans la base (sans bloquer l'envoi).
 * Les montants saisis dans les calculateurs ne sont jamais envoyés : le PDF est fabriqué dans le navigateur.
 */
(function () {
  "use strict";
  var SCRIPT = document.currentScript;
  var SITE = (SCRIPT && SCRIPT.getAttribute("data-site")) || "droitdutravailsenegal";
  var URL_API = "https://kydhlkvyhujrhpmzupwc.supabase.co/rest/v1/rpc/capter_contact";
  var CLE_API = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imt5ZGhsa3Z5aHVqcmhwbXp1cHdjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTQ5MTE5NjgsImV4cCI6MjExMDQ4Nzk2OH0.NGStVHclWklRtYgaS9gEwwU4u0jYUx__ZP9m9UJE5-I";
  var NOMS = { droitdutravailsenegal: "Droit du travail Sénégal", securitesociale: "Sécurité sociale Sénégal", impots: "Impôts Sénégal", "keur-jang": "Keur Jàng", yoonrh: "Yoon RH" };
  var CONFIDENTIALITE = { droitdutravailsenegal: "/mentions-legales/#confidentialite", securitesociale: "/mentions-legales/#confidentialite", impots: "/mentions-legales/#confidentialite", "keur-jang": "/mentions-legales#donnees", yoonrh: "/confidentialite" };
  var ACCORD = SITE === "impots" ? "J'accepte d'être recontacté(e) par WhatsApp ou e-mail au sujet du Code général des impôts et des services de impotssenegal.com, droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng. Désinscription à tout moment." : "J'accepte d'être recontacté(e) par WhatsApp ou e-mail au sujet des Codes du travail et de la sécurité sociale 2026 et des services de droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng. Désinscription à tout moment.";

  /* ---------- Mémoire locale (le visiteur n'a pas à se répéter) ---------- */
  function lire(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function ecrire(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  /* Provenance : premier passage (source, campagne) gardé 90 jours, page d'arrivée, site précédent. */
  (function () {
    var p = new URLSearchParams(location.search), src = p.get("utm_source") || p.get("src");
    var deja = lire("gx_prov");
    if (src || !deja || Date.now() - deja.t > 90 * 864e5) {
      var ref = ""; try { ref = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
      if (src || !deja) ecrire("gx_prov", { t: Date.now(), source: src || (ref && ref.indexOf(location.hostname) < 0 ? ref : "directe"),
        campagne: p.get("utm_campaign") || "", medium: p.get("utm_medium") || "", arrivee: location.pathname });
    }
  })();
  function codePartenaire() { var s = lire("kj_code_partenaire"); return s && s.c ? s.c : ""; }

  /* ---------- Envoi vers la base commune ---------- */
  function envoyer(donnees, garder) {
    var corps = { site: SITE, page: location.pathname, provenance: lire("gx_prov") || {}, code_partenaire: codePartenaire() };
    for (var k in donnees) corps[k] = donnees[k];
    return fetch(URL_API, {
      method: "POST", keepalive: !!garder,
      headers: { "Content-Type": "application/json", apikey: CLE_API, Authorization: "Bearer " + CLE_API },
      body: JSON.stringify({ p: corps })
    }).then(function (r) {
      if (r.ok) return r.json();
      return r.json().then(function (e) { throw new Error((e && e.message) || "Envoi impossible."); }, function () { throw new Error("Envoi impossible."); });
    }).then(function (id) {
      try { if (window.mesure) window.mesure("contact_capte", { outil: donnees.outil || "", profil: donnees.profil || "" }); } catch (e) {}
      return id;
    });
  }

  /* ---------- Styles (couleurs du site via variables, valeurs par défaut sinon) ---------- */
  var css = "" +
    ".gx{margin:1.4rem 0;padding:1.25rem 1.3rem;border-radius:16px;background:var(--gx-fond,#EEF7F2);border:1px solid var(--gx-trait,#D7EEE3);color:var(--gx-texte,#0F1B17);font-size:.98rem;line-height:1.55}" +
    ".gx-sur{margin:0 0 .25rem;font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--gx-accent,#0E6B4F)}" +
    ".gx-titre{margin:0 0 .3rem;font-size:1.15rem;font-weight:800;line-height:1.25;color:var(--gx-encre,#0F1B17)}" +
    ".gx-sous{margin:0 0 .9rem;color:var(--gx-doux,#5E6E68)}" +
    ".gx form{display:grid;grid-template-columns:1fr 1fr;gap:.6rem .8rem}" +
    ".gx label{display:flex;flex-direction:column;gap:.2rem;font-size:.85rem;font-weight:700;color:var(--gx-encre,#0F1B17)}" +
    ".gx input[type=text],.gx input[type=tel],.gx input[type=email],.gx select{font:inherit;font-weight:500;font-size:1rem;padding:.6rem .7rem;border:1px solid #C9D6D0;border-radius:10px;background:#fff;color:#0F1B17;min-width:0}" +
    ".gx .gx-large{grid-column:1/-1}" +
    ".gx fieldset{grid-column:1/-1;border:0;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.4rem}" +
    ".gx legend{font-size:.85rem;font-weight:700;margin-bottom:.3rem;padding:0}" +
    ".gx fieldset label{flex-direction:row;align-items:center;gap:.35rem;font-weight:600;background:#fff;border:1px solid #C9D6D0;border-radius:999px;padding:.35rem .75rem;cursor:pointer}" +
    ".gx fieldset label:has(input:checked){border-color:var(--gx-accent,#0E6B4F);box-shadow:inset 0 0 0 1px var(--gx-accent,#0E6B4F)}" +
    ".gx .gx-accord{grid-column:1/-1;flex-direction:row;align-items:flex-start;gap:.5rem;font-weight:500;font-size:.82rem;color:var(--gx-doux,#5E6E68)}" +
    ".gx .gx-accord input{margin-top:.2rem;flex:none}" +
    ".gx button{grid-column:1/-1;justify-self:start;font:inherit;font-weight:800;border:0;border-radius:999px;padding:.75rem 1.3rem;cursor:pointer;background:var(--gx-bouton,#0E6B4F);color:var(--gx-bouton-texte,#fff)}" +
    ".gx button[disabled]{opacity:.6;cursor:wait}" +
    ".gx-erreur{grid-column:1/-1;margin:0;color:#B42318;font-weight:700;font-size:.9rem}" +
    ".gx-ok{margin:0;font-weight:700;color:var(--gx-accent,#0E6B4F)}" +
    ".gx-ok a{font-weight:800}" +
    ".gx-suite{display:block;margin-top:12px;padding:12px 14px;border-radius:10px;background:#FFFBD6;border:1px solid #F2E27A;font-weight:500;color:#1D1B04;line-height:1.5}" +
    ".gx-suite strong{font-weight:800}.gx-suite a{display:inline-block;margin-top:6px}" +
    ".gx-pro{display:none}.gx[data-pro] .gx-pro{display:flex}" +
    ".gx label{margin:0;width:auto;max-width:100%;box-sizing:border-box}.gx input,.gx select{box-sizing:border-box;width:100%}" +
    ".gx input[type=checkbox],.gx input[type=radio]{width:auto!important;min-width:0;margin:0;flex:none;padding:0;height:auto}" +
    ".gx fieldset label{width:auto!important;display:inline-flex!important}.gx .gx-accord{display:flex!important;width:100%!important}.gx .gx-accord span{flex:1;min-width:0}" +
    "@media (max-width:560px){.gx form{grid-template-columns:1fr}}" +
    "#gx-impression{display:none}" +
    "@media print{body.gx-imprime>*:not(#gx-impression){display:none!important}body.gx-imprime #gx-impression{display:block!important}body.gx-imprime{padding:0!important;background:#fff!important}}" +
    "#gx-impression{font-family:Georgia,'Times New Roman',serif;color:#111;font-size:12pt;line-height:1.5;max-width:180mm;margin:0 auto}" +
    "#gx-impression .gx-p-tete{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #0B4A2C;padding-bottom:6pt;margin-bottom:12pt}" +
    "#gx-impression .gx-p-site{font:700 14pt Arial,sans-serif;color:#0B4A2C}#gx-impression .gx-p-date{font:10pt Arial,sans-serif;color:#555}" +
    "#gx-impression h1{font:700 18pt Arial,sans-serif;margin:0 0 4pt}#gx-impression h2{font:700 12pt Arial,sans-serif;margin:14pt 0 4pt;color:#0B4A2C}" +
    "#gx-impression table{border-collapse:collapse;width:100%}#gx-impression td{border-bottom:1px solid #ddd;padding:3pt 4pt;vertical-align:top}" +
    "#gx-impression .gx-p-pied{margin-top:18pt;padding-top:8pt;border-top:1px solid #ccc;font:9.5pt Arial,sans-serif;color:#444}" +
    "#gx-impression .gx-att{border:6px double #0B4A2C;padding:28pt;text-align:center;margin-top:20pt}" +
    "#gx-impression .gx-att-nom{font:700 26pt Georgia,serif;margin:14pt 0}#gx-impression .gx-att-score{font:700 20pt Arial,sans-serif;color:#0B4A2C}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  /* ---------- Formulaire de capture ---------- */
  var PROFILS = [["salarie", "Salarié(e)"], ["rh", "RH"], ["dirigeant", "Dirigeant(e), gérant(e)"], ["autre", "Autre"]];
  function formulaire(o) {
    var c = lire("gx_contact") || {};
    var bloc = document.createElement("aside");
    bloc.className = "gx"; bloc.setAttribute("aria-label", o.titre);
    var radios = PROFILS.map(function (p) {
      return '<label><input type="radio" name="profil" value="' + p[0] + '"' + ((c.profil || o.profil) === p[0] ? " checked" : "") + "> " + p[1] + "</label>";
    }).join("");
    bloc.innerHTML =
      (o.sur ? '<p class="gx-sur">' + esc(o.sur) + "</p>" : "") +
      '<p class="gx-titre">' + esc(o.titre) + "</p>" +
      (o.sous ? '<p class="gx-sous">' + esc(o.sous) + "</p>" : "") +
      '<form novalidate>' +
      '<label>Prénom<input type="text" name="prenom" autocomplete="given-name" maxlength="60" required value="' + esc(c.prenom || "") + '"></label>' +
      '<label>WhatsApp<input type="tel" name="whatsapp" autocomplete="tel" maxlength="25" placeholder="+221 77 123 45 67" value="' + esc(c.whatsapp || "") + '"></label>' +
      '<label class="gx-large">E-mail <small>(facultatif si WhatsApp indiqué)</small><input type="email" name="email" autocomplete="email" maxlength="120" value="' + esc(c.email || "") + '"></label>' +
      '<fieldset><legend>Vous êtes</legend>' + radios + "</fieldset>" +
      '<label class="gx-pro">Entreprise<input type="text" name="entreprise" autocomplete="organization" maxlength="120" value="' + esc(c.entreprise || "") + '"></label>' +
      '<label class="gx-pro">Nombre de salariés<input type="text" name="effectif" inputmode="numeric" maxlength="7" value="' + esc(c.effectif || "") + '"></label>' +
      '<label class="gx-accord"><input type="checkbox" name="accord"' + (c.accord ? " checked" : "") + "> <span>" + esc(ACCORD) + ' <a href="' + CONFIDENTIALITE[SITE] + '">Confidentialité</a></span></label>' +
      '<p class="gx-erreur" hidden></p>' +
      '<button type="submit">' + esc(o.bouton) + "</button>" +
      "</form>";
    var f = bloc.querySelector("form"), err = bloc.querySelector(".gx-erreur"), bt = bloc.querySelector("button");
    function pro() { var v = (f.querySelector("input[name=profil]:checked") || {}).value; if (v === "rh" || v === "dirigeant") bloc.setAttribute("data-pro", ""); else bloc.removeAttribute("data-pro"); }
    f.addEventListener("change", pro); pro();
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = {
        prenom: f.prenom.value.trim(), whatsapp: f.whatsapp.value.trim(), email: f.email.value.trim(),
        profil: (f.querySelector("input[name=profil]:checked") || {}).value || "inconnu",
        entreprise: f.entreprise.value.trim(), effectif: f.effectif.value.trim(), accord: f.accord.checked
      };
      if (v.profil !== "rh" && v.profil !== "dirigeant") { v.entreprise = ""; v.effectif = ""; }
      var msg = !v.prenom ? "Indiquez votre prénom." : !v.whatsapp && !v.email ? "Indiquez un numéro WhatsApp ou une adresse e-mail." : !v.accord ? "Cochez la case d'accord pour recevoir votre document." : "";
      if (msg) { err.textContent = msg; err.hidden = false; return; }
      err.hidden = true; bt.disabled = true; var lib = bt.textContent; bt.textContent = "Un instant…";
      envoyer({ outil: o.outil, prenom: v.prenom, whatsapp: v.whatsapp, email: v.email, profil: v.profil, entreprise: v.entreprise,
        effectif: v.effectif, consentement: true, consentement_texte: ACCORD, details: o.details ? o.details() : {} })
        .then(function () {
          ecrire("gx_contact", v);
          var fin = document.createElement("p"); fin.className = "gx-ok";
          fin.innerHTML = o.merci ? o.merci(v) : "C'est noté, merci " + esc(v.prenom) + ".";
          if (!/yoonrh\.com|keur-jang\.com/.test(fin.innerHTML)) fin.innerHTML += suite(v, o.outil);
          f.replaceWith(fin);
          if (o.apres) o.apres(v);
        })
        .catch(function (e) { err.textContent = e.message || "Envoi impossible. Réessayez."; err.hidden = false; bt.disabled = false; bt.textContent = lib; });
    });
    return bloc;
  }

  /* ---------- Impression (PDF) fabriquée dans le navigateur ---------- */
  function imprimer(html) {
    var z = document.getElementById("gx-impression");
    if (!z) { z = document.createElement("div"); z.id = "gx-impression"; document.body.appendChild(z); }
    z.innerHTML = html;
    document.body.classList.add("gx-imprime");
    var fini = function () { document.body.classList.remove("gx-imprime"); window.removeEventListener("afterprint", fini); };
    window.addEventListener("afterprint", fini);
    setTimeout(function () { window.print(); setTimeout(fini, 1500); }, 60);
  }
  /* Après chaque contact capté : l'offre qui correspond au profil déclaré (employeur : Yoon RH ; salarié : Keur Jàng). */
  var SRC = { droitdutravailsenegal: "ddts", securitesociale: "ssn", impots: "imp", "keur-jang": "keurjang", yoonrh: "yoon" };
  function prixYoon(n) { n = Math.max(10, Math.ceil(n)); return 15000 + (Math.min(n, 100) - 10) * 1500 + Math.max(0, n - 100) * 1200; }
  function milliers(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
  function suite(v, outil) {
    if (SITE === "yoonrh") return "";
    var q = "src=" + SRC[SITE] + "&utm_source=" + (SITE === "securitesociale" ? "securitesocialesenegal" : SITE === "impots" ? "impotssenegal" : SITE) + "&utm_medium=site&utm_campaign=merci-" + encodeURIComponent(outil || "contact");
    if (v.profil === "rh" || v.profil === "dirigeant") {
      var n = parseInt(String(v.effectif || "").replace(/\D/g, ""), 10), prix = "";
      if (n > 0) prix = n <= 5 ? " Avec " + n + " salarié" + (n > 1 ? "s" : "") + ", Yoon RH reste gratuit à vie." : " Pour " + n + " salariés, l'offre complète coûte " + milliers(prixYoon(n)) + " FCFA par mois après l'essai.";
      return '<span class="gx-suite"><strong>Vos salariés, au quotidien :</strong> Yoon RH tient vos dossiers à jour et vous alerte avant chaque échéance du Code, article à l\'appui. Essai complet de 30 jours, sans carte.' + esc(prix) +
        ' <a href="https://yoonrh.com/gestion?espace=reel&' + q + '" rel="noopener" target="_blank">Ouvrir mon espace Yoon RH</a></span>';
    }
    return SITE === "droitdutravailsenegal"
      ? '<span class="gx-suite"><strong>Envie d\'en faire votre métier ?</strong> La certification Code du travail 2026 de Keur Jàng attestera votre maîtrise du nouveau Code, en ligne et à votre rythme. Elle ouvre prochainement. <a href="https://keur-jang.com/certification-code-du-travail-2026.html?' + q + '" rel="noopener" target="_blank">Être prévenu de la date</a></span>'
      : '<span class="gx-suite"><strong>Pour aller plus loin :</strong> les formations à distance de Keur Jàng, dès 15 000 FCFA, en FCFA et en direct. <a href="https://keur-jang.com/?' + q + '" rel="noopener" target="_blank">Voir les formations</a></span>';
  }
  function aujourdhui() { return new Date().toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric" }); }
  function pied(v) {
    var pro = v.profil === "rh" || v.profil === "dirigeant";
    return '<div class="gx-p-pied"><b>' + esc(NOMS[SITE]) + "</b> · " + esc(location.hostname) + "<br>" +
      (pro ? (SITE === "impots" ? "Yoon RH tient à jour vos salariés, leurs contrats et leurs dates, base de la retenue sur salaire et de la contribution forfaitaire : yoonrh.com (gratuit jusqu'à 5 salariés)." : SITE === "securitesociale" ? "Yoon RH tient à jour embauches, contrats, absences et sorties, dont dépendent vos déclarations sociales : yoonrh.com (gratuit jusqu'à 5 salariés)." : "Yoon RH suit automatiquement ces échéances pour tous vos salariés, avec l'article du Code à chaque alerte : yoonrh.com (gratuit jusqu'à 5 salariés).")
           : "Pour aller plus loin : les formations Keur Jàng, en direct et à distance : keur-jang.com") +
      "<br>Document d'information générale, établi à partir " + (SITE === "impots" ? "du Code général des impôts en vigueur (édition DGID de janvier 2025) et du projet de nouveau CGI annoncé en décembre 2026" : SITE === "securitesociale" ? "du Code de la sécurité sociale 2026 (loi n° 2026-19)" : "du Code du travail 2026 (loi n° 2026-18) et de la CCNI") + ". Il ne remplace pas un conseil juridique adapté à votre situation.</div>";
  }
  function tete() { return '<div class="gx-p-tete"><span class="gx-p-site">' + esc(NOMS[SITE]) + '</span><span class="gx-p-date">' + aujourdhui() + "</span></div>"; }
  window.GX = { envoyer: envoyer, formulaire: formulaire, imprimer: imprimer, esc: esc };

  /* ---------- Branchements propres au site droit du travail ---------- */
  function pret(fn) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn); else fn(); }

  /* Offres en test (certification, programme managers) : réservation sans paiement, sur tous les sites */
  pret(function () {
    document.querySelectorAll("[data-gx-pilote]").forEach(function (place) {
      var outil = place.getAttribute("data-gx-pilote");
      place.appendChild(formulaire({
        outil: outil, profil: "rh",
        titre: place.getAttribute("data-titre") || "Réserver ma place",
        bouton: place.getAttribute("data-bouton") || "Envoyer",
        details: function () { return { offre: outil }; },
        merci: function (v) { return "C'est noté, " + esc(v.prenom) + ". Aurélien vous écrit personnellement, par WhatsApp ou par e-mail, sous 48 heures ouvrées."; }
      }));
    });
  });
  pret(function () {
    if (SITE !== "droitdutravailsenegal" && SITE !== "securitesociale" && SITE !== "impots") return;
    var titre = (document.querySelector("h1") || {}).textContent || document.title;

    /* Calculateurs */
    document.querySelectorAll("form[data-calc]").forEach(function (form) {
      var res = form.querySelector(".resultat"); if (!res) return;
      var nom = form.getAttribute("data-calc"), pose = false;
      var profilProbable = { ir: "salarie", cfce: "rh", cgu: "dirigeant", tva: "dirigeant", retard: "dirigeant", delais: "dirigeant", delegues: "rh", provision: "rh", paie: "rh", cotisations: "rh", majorations: "rh", echeances: "rh" }[nom];
      new MutationObserver(function () {
        if (pose || !res.textContent.trim()) return;
        pose = true;
        var bloc = formulaire({
          outil: "calc-" + nom, profil: profilProbable,
          sur: "Gratuit", titre: "Recevez ce calcul détaillé en PDF",
          sous: "Vos saisies, le détail du calcul et les articles du Code, sur une page à imprimer ou à garder. Le résultat ci-dessus reste affiché.",
          bouton: "Obtenir mon PDF",
          details: function () { return { calcul: nom }; },
          merci: function (v) { return "C'est prêt, " + esc(v.prenom) + ". Choisissez « Enregistrer en PDF » dans la fenêtre d'impression. <a href=\"#\" data-gx-reimprimer>Rouvrir le PDF</a>"; },
          apres: function (v) {
            function faire() {
              var lignes = "";
              Array.prototype.forEach.call(form.elements, function (el) {
                if (!el.name || el.type === "hidden" || el.type === "submit" || el.type === "button") return;
                if ((el.type === "radio" || el.type === "checkbox") && !el.checked) return;
                var lab = form.querySelector('label[for="' + el.id + '"]');
                var t = lab && lab.childNodes[0] ? lab.childNodes[0].textContent.trim() : el.name;
                var val = el.tagName === "SELECT" ? (el.options[el.selectedIndex] || {}).text : el.value;
                if (val !== "") lignes += "<tr><td>" + esc(t) + "</td><td><b>" + esc(val) + "</b></td></tr>";
              });
              imprimer(tete() + "<h1>" + esc(titre) + "</h1><p>Préparé pour " + esc(v.prenom) + "</p>" +
                (lignes ? "<h2>Vos saisies</h2><table>" + lignes + "</table>" : "") +
                "<h2>Résultat et détail</h2>" + res.innerHTML + pied(v));
            }
            faire();
            bloc.addEventListener("click", function (ev) { if (ev.target.closest("[data-gx-reimprimer]")) { ev.preventDefault(); faire(); } });
          }
        });
        form.parentNode.insertBefore(bloc, form.nextSibling);
      }).observe(res, { childList: true, subtree: true, characterData: true });
    });

    /* Lettres disciplinaires : la lettre seule, prête à imprimer */
    document.querySelectorAll("form[data-lettre]").forEach(function (form) {
      var res = form.querySelector(".resultat"); if (!res) return;
      var pose = false;
      new MutationObserver(function () {
        if (pose || !res.querySelector(".lettre-feuille")) return;
        pose = true;
        var bloc = formulaire({
          outil: "lettre-disciplinaire", profil: "rh",
          sur: "Gratuit", titre: "Recevez la lettre prête à imprimer",
          sous: "La lettre seule, mise en page sur une feuille A4, sans aucune publicité. Le contenu de la lettre n'est jamais transmis : seules vos coordonnées le sont.",
          bouton: "Imprimer ma lettre",
          details: function () { return { lettre: (form.elements.type || {}).value || "" }; },
          merci: function (v) { return "C'est prêt, " + esc(v.prenom) + ". Choisissez « Enregistrer en PDF » ou imprimez. <a href=\"#\" data-gx-reimprimer>Rouvrir la lettre</a><br><br><strong>La prochaine fois, sans tout ressaisir :</strong> Yoon RH garde la procédure dans le dossier du salarié et vous alerte sur les délais légaux, comme celui de l'entretien préalable. Gratuit jusqu'à 5 salariés, essai complet de 30 jours : <a href=\"https://yoonrh.com/gestion?espace=reel&src=ddts&utm_source=droitdutravailsenegal&utm_medium=site&utm_campaign=lettre-merci\" rel=\"noopener\" target=\"_blank\">ouvrir mon espace Yoon RH</a>."; },
          apres: function () {
            function faire() { var f = res.querySelector(".lettre-feuille"); if (f) imprimer(f.outerHTML); }
            faire();
            bloc.addEventListener("click", function (ev) { if (ev.target.closest("[data-gx-reimprimer]")) { ev.preventDefault(); faire(); } });
          }
        });
        form.parentNode.insertBefore(bloc, form.nextSibling);
      }).observe(res, { childList: true, subtree: true });
    });

    /* Quiz classiques : attestation à la fin */
    document.querySelectorAll("[data-quiz]").forEach(function (quiz) {
      var aff = quiz.querySelector(".score"); if (!aff) return;
      var pose = false;
      new MutationObserver(function () {
        var m = /Résultat final : (\d+) \/ (\d+)/.exec(aff.textContent);
        if (pose || !m) return;
        pose = true;
        quiz.parentNode.insertBefore(attestation("quiz-" + location.pathname.split("/").filter(Boolean).pop(), titre, m[1] + " / " + m[2]), quiz.nextSibling);
      }).observe(aff, { childList: true, characterData: true, subtree: true });
    });

    /* Jeux (« Droit ou mythe ? », « La Roue des dossiers RH ») : attestation sous l'écran de fin */
    if (/\/quiz\/(droit-ou-mythe|roue-des-dossiers-rh)\//.test(location.pathname)) {
      new MutationObserver(function () {
        var fin = document.querySelector(".dom-fin:not([data-gx]), .rq-fin:not([data-gx])");
        if (!fin) return;
        fin.setAttribute("data-gx", "");
        var sc = fin.querySelector(".dom-fin-score, .rq-fin-score");
        var score = sc ? sc.textContent.replace(/\s+/g, " ").trim() : "";
        var outil = fin.classList.contains("dom-fin") ? "jeu-droit-ou-mythe" : "jeu-roue-dossiers-rh";
        var a = attestation(outil, titre, score);
        var part = fin.querySelector(".dom-partage, .rq-partage");
        if (part) part.parentNode.insertBefore(a, part.nextSibling); else fin.appendChild(a);
      }).observe(document.body, { childList: true, subtree: true });
    }

    function attestation(outil, nomQuiz, score) {
      return formulaire({
        outil: outil, sur: "Attestation", titre: "Recevez votre attestation à votre nom",
        sous: "Une attestation de participation imprimable, avec votre score, à garder ou à montrer à votre responsable.",
        bouton: "Obtenir mon attestation",
        details: function () { return { score: score }; },
        merci: function (v) { return "Bravo, " + esc(v.prenom) + ". Choisissez « Enregistrer en PDF » dans la fenêtre d'impression."; },
        apres: function (v) {
          imprimer(tete() + '<div class="gx-att"><p style="font:700 11pt Arial,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#0B4A2C">Attestation de participation</p>' +
            "<p>Nous attestons que</p><p class=\"gx-att-nom\">" + esc(v.prenom) + "</p><p>a complété le quiz</p><p><b>" + esc(nomQuiz) + "</b></p>" +
            '<p class="gx-att-score">Score : ' + esc(score) + "</p><p>le " + aujourdhui() + " sur " + esc(location.hostname) + "</p></div>" +
            '<div class="gx-p-pied">Quiz d\'information fondé sur le ' + (SITE === "impots" ? "Code général des impôts et le projet de nouveau CGI" : SITE === "securitesociale" ? "Code de la sécurité sociale 2026 (loi n° 2026-19)" : "Code du travail 2026 (loi n° 2026-18)") + '. Cette attestation constate une participation ; elle n\'est pas un diplôme ni une certification.</div>');
        }
      });
    }

    /* Alertes des décrets */
    document.querySelectorAll("[data-gx-alertes]").forEach(function (place) {
      place.appendChild(formulaire({
        outil: "alertes", sur: SITE === "impots" ? "Alertes nouveau CGI" : "Alertes Code 2026",
        titre: place.getAttribute("data-titre") || "Soyez prévenu le jour où un décret d'application paraît",
        sous: SITE === "impots" ? "Dépôt à l'Assemblée, vote, promulgation, Journal officiel : à chaque étape du nouveau Code général des impôts, ce qui change, pour qui, à partir de quand. Par WhatsApp ou par e-mail." : "Plus de cinquante textes d'application sont annoncés. Pour chacun : ce qui change, pour qui, à partir de quand. Par WhatsApp ou par e-mail.",
        bouton: "Recevoir les alertes",
        merci: function (v) { return SITE === "impots" ? "C'est noté, " + esc(v.prenom) + " : vous serez prévenu à chaque étape du nouveau Code général des impôts, expliquée. <a href=\"https://chat.whatsapp.com/ELXidrSUxG1DkA7SbmtqsB\" rel=\"noopener\" target=\"_blank\">Rejoindre aussi le groupe WhatsApp</a>." : "C'est noté, " + esc(v.prenom) + " : vous recevrez chaque nouveau texte, expliqué. <a href=\"https://chat.whatsapp.com/H7GpmYaBnXi3at58sfj9HP\" rel=\"noopener\" target=\"_blank\">Rejoindre aussi le groupe WhatsApp</a>"; }
      }));
    });

    /* Question posée : rangée aussi dans la base, sans retarder l'envoi Netlify */
    var fq = document.querySelector('form[name="question"]');
    if (fq) {
      var accord = document.createElement("label");
      accord.className = "gx-question-accord";
      accord.style.cssText = "display:flex;gap:.5rem;align-items:flex-start;font-weight:500;font-size:.88rem;margin:.4rem 0 .8rem";
      accord.innerHTML = '<input type="checkbox" name="alertes" value="oui" style="margin-top:.25rem"> <span>' + (SITE === "impots" ? "Je veux aussi recevoir les alertes sur le nouveau Code général des impôts. " : "Je veux aussi recevoir les alertes sur les décrets d'application. ") + esc(ACCORD) + "</span>";
      fq.insertBefore(accord, fq.querySelector('button[type="submit"]'));
      fq.addEventListener("submit", function () {
        var contact = (fq.contact && fq.contact.value || "").trim();
        if (!contact) return;
        var mail = /@/.test(contact);
        var prof = (fq.profil && fq.profil.value || "").toLowerCase();
        var profil = /salari/.test(prof) ? "salarie" : /rh|consultant/.test(prof) ? "rh" : /dirigeant/.test(prof) ? "dirigeant" : prof ? "autre" : "inconnu";
        try {
          envoyer({ outil: "question", prenom: (fq.prenom && fq.prenom.value || "").trim(), whatsapp: mail ? "" : contact, email: mail ? contact : "",
            profil: profil, consentement: !!(fq.alertes && fq.alertes.checked), consentement_texte: ACCORD,
            details: { question: (fq.question && fq.question.value || "").slice(0, 1500) } }, true).catch(function () {});
        } catch (e) {}
      });
    }
  });
})();
