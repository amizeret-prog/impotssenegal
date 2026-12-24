/* Mesure d'audience Google Analytics 4, chargée uniquement après accord du visiteur.
 * Sans accord : aucun script Google, aucun cookie de mesure.
 * Choix conservé 6 mois dans le navigateur (localStorage), puis redemandé.
 * Le lien « Gérer les cookies » (attribut data-cookies) rouvre le choix.
 *
 * Événements envoyés (après accord seulement) :
 *   clic_yoon_rh, clic_keur_jang, clic_studio, clic_groupe_whatsapp, clic_whatsapp_direct
 *     paramètres : page_origine, emplacement
 *   calcul_effectue
 *     paramètres : calculateur, page_origine
 */
(function () {
  "use strict";

  /* ---- Réglages propres au site ---- */
  var GA_ID = "G-ZZWF1C7FSX"; /* Balise Google du site (GTM-... ou G-...). Vide : rien ne s'affiche, rien n'est chargé. */
  var PAGE_CONFIDENTIALITE = "/mentions-legales/#confidentialite";
  var DOMAINES = ["droitdutravailsenegal.com", "securitesocialesenegal.com", "impotssenegal.com", "keur-jang.com", "yoonrh.com"];
  var COULEURS = { fond: "#4A1220", texte: "#FFFFFF", bouton: "#F5B800", texteBouton: "#0F1724" };

  var CLE = "consentement-mesure";
  var DUREE = 182 * 24 * 3600 * 1000;
  var charge = false;

  function lireChoix() {
    try {
      var s = JSON.parse(localStorage.getItem(CLE) || "null");
      if (s && (s.c === "oui" || s.c === "non") && Date.now() - s.t < DUREE) return s.c;
    } catch (e) {}
    return null;
  }
  function ecrireChoix(c) {
    try { localStorage.setItem(CLE, JSON.stringify({ c: c, t: Date.now() })); } catch (e) {}
  }

  function gtag() { window.dataLayer = window.dataLayer || []; window.dataLayer.push(arguments); }

  function chargerGA() {
    if (charge || !GA_ID) return;
    charge = true;
    window.gtag = gtag;
    gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
    gtag("set", { cookie_expires: 34128000, allow_google_signals: false, allow_ad_personalization_signals: false });
    gtag("js", new Date());
    gtag("config", GA_ID, {
      cookie_expires: 34128000, /* 13 mois */
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      linker: { domains: DOMAINES }
    });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/" + (/^GTM-/.test(GA_ID) ? "gtm.js" : "gtag/js") + "?id=" + encodeURIComponent(GA_ID);
    document.head.appendChild(s);
  }

  function effacerCookies() {
    var hote = location.hostname.replace(/^www\./, "");
    document.cookie.split(";").forEach(function (c) {
      var nom = c.split("=")[0].trim();
      if (nom === "_ga" || nom.indexOf("_ga_") === 0 || nom === "_gid") {
        ["", "; domain=" + hote, "; domain=." + hote].forEach(function (d) {
          document.cookie = nom + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + d;
        });
      }
    });
  }

  function accepter() { ecrireChoix("oui"); fermer(); chargerGA(); }
  function refuser() {
    ecrireChoix("non"); fermer();
    if (charge) gtag("consent", "update", { analytics_storage: "denied" });
    effacerCookies();
  }

  /* ---- Bandeau ---- */
  var bandeau = null;
  function fermer() { if (!bandeau) return;
    bandeau.remove();
    bandeau = null;
    window.removeEventListener("scroll", replacer);
    window.removeEventListener("resize", replacer); }
  function ouvrir() {
    if (!GA_ID || bandeau) return;
    if (!document.getElementById("mesure-style")) {
      var st = document.createElement("style");
      st.id = "mesure-style";
      st.textContent =
        ".mesure-bandeau{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:680px;margin:0 auto;" +
        "background:" + COULEURS.fond + ";color:" + COULEURS.texte + ";border-radius:14px;padding:16px 18px;" +
        "box-shadow:0 10px 30px rgba(0,0,0,.25);font-size:.92rem;line-height:1.45;font-weight:500;font-family:inherit}" +
        ".mesure-bandeau p{margin:0 0 12px}.mesure-bandeau a{color:inherit;text-decoration:underline}" +
        ".mesure-actions{display:flex;gap:10px;flex-wrap:wrap}" +
        ".mesure-actions button{flex:1 1 140px;min-height:44px;border-radius:10px;font-size:.95rem;font-weight:700;font-family:inherit;cursor:pointer;" +
        "background:" + COULEURS.bouton + ";color:" + COULEURS.texteBouton + ";border:2px solid " + COULEURS.bouton + "}" +
        /* Téléphone : une seule ligne, posée au-dessus de la barre d'action du site. */
        ".mesure-bandeau .mesure-court{display:none}" +
        "@media (max-width:700px){.mesure-bandeau{left:8px;right:8px;bottom:calc(8px + var(--mesure-bas,0px));display:flex;align-items:center;gap:8px;padding:7px 8px 7px 12px;font-size:.8rem;line-height:1.25;border-radius:12px}" +
        ".mesure-bandeau .mesure-long{display:none}.mesure-bandeau .mesure-court{display:block;flex:1 1 auto;min-width:0;margin:0}" +
        ".mesure-actions{flex:0 0 auto;flex-wrap:nowrap;gap:6px}.mesure-actions button{flex:0 0 auto;width:78px;min-height:40px;padding:0;font-size:.82rem}}";
      document.head.appendChild(st);
    }
    bandeau = document.createElement("div");
    bandeau.className = "mesure-bandeau";
    bandeau.setAttribute("role", "dialog");
    bandeau.setAttribute("aria-label", "Mesure d'audience");
    bandeau.innerHTML =
      "<p class='mesure-long'>Nous aimerions mesurer l'audience du site avec Google Analytics, qui dépose des cookies. " +
      "Cela nous dit quelles pages sont utiles, sans publicité. Vous pouvez refuser : le site fonctionne de la même façon. " +
      "<a href='" + PAGE_CONFIDENTIALITE + "'>En savoir plus</a></p>" +
      "<p class='mesure-court'>Cookies de mesure Google. <a href='" + PAGE_CONFIDENTIALITE + "'>Détails</a></p>" +
      "<div class='mesure-actions'><button type='button' data-choix='non'>Refuser</button>" +
      "<button type='button' data-choix='oui'>Accepter</button></div>";
    bandeau.addEventListener("click", function (ev) {
      var b = ev.target.closest && ev.target.closest("[data-choix]");
      if (!b) return;
      if (b.getAttribute("data-choix") === "oui") accepter(); else refuser();
    });
    placer();
    document.body.appendChild(bandeau);
    window.addEventListener("scroll", replacer, { passive: true });
    window.addEventListener("resize", replacer);
    [50, 300, 800, 1600, 3000, 6000].forEach(function (d) { setTimeout(placer, d); }); /* la barre peut arriver après le bandeau */
  }

  /* Hauteur de la barre fixe du bas, s'il y en a une, pour ne jamais la recouvrir. */
  var attente = null;
  function placer() {
    if (!bandeau) return;
    var bas = 0;
    [0.25, 0.92].forEach(function (x) {
      (document.elementsFromPoint ? document.elementsFromPoint(window.innerWidth * x, window.innerHeight - 24) : []).forEach(function (el) {
        for (var n = el; n && n !== document.body; n = n.parentElement) {
          if (n === bandeau) return;
          if (getComputedStyle(n).position !== "fixed") continue;
          var r = n.getBoundingClientRect();
          if (r.height < 140) bas = Math.max(bas, window.innerHeight - r.top);
          return;
        }
      });
    });
    bandeau.style.setProperty("--mesure-bas", Math.round(bas) + "px");
  }
  function replacer() {
    if (attente || !bandeau) return;
    attente = setTimeout(function () { attente = null; placer(); }, 150);
  }

  /* ---- Événements ---- */
  function envoyer(nom, params) {
    if (!charge) return;
    params = params || {};
    params.page_origine = location.pathname;
    gtag("event", nom, params);
  }
  window.mesure = envoyer;

  function typeDeLien(url) {
    var h = url.hostname.replace(/^www\./, "");
    if (h === "yoonrh.com") return "clic_yoon_rh";
    if (h === "keur-jang.com") return /^\/studio/.test(url.pathname) ? "clic_studio" : "clic_keur_jang";
    if (h === "chat.whatsapp.com") return "clic_groupe_whatsapp";
    if (h === "wa.me" || h === "api.whatsapp.com") return "clic_whatsapp_direct";
    return null;
  }

  document.addEventListener("click", function (ev) {
    var g = ev.target.closest && ev.target.closest("[data-cookies]");
    if (g) { ev.preventDefault(); fermer(); ouvrir(); return; }
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var url;
    try { url = new URL(a.href, location.href); } catch (e) { return; }
    var nom = typeDeLien(url);
    if (!nom) return;
    var ici = location.hostname.replace(/^www\./, "");
    if (url.hostname.replace(/^www\./, "") === ici && (nom !== "clic_studio" || /^\/studio/.test(location.pathname))) return;
    envoyer(nom, {
      emplacement: a.getAttribute("data-emplacement") || url.searchParams.get("utm_campaign") || "",
      lien: url.hostname + url.pathname
    });
  }, true);

  document.addEventListener("submit", function (ev) {
    var f = ev.target;
    if (f && f.matches && f.matches("form[data-calc]")) envoyer("calcul_effectue", { calculateur: f.getAttribute("data-calc") });
  }, true);

  /* ---- Démarrage ---- */
  function demarrer() {
    var c = lireChoix();
    if (c === "oui") chargerGA();
    else if (c === null) ouvrir();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", demarrer); else demarrer();
})();
