/* Droit du travail Sénégal : transmission du code partenaire vers Keur Jàng
 * Un lien du type droitdutravailsenegal.com/?code=MAMADOU enregistre le code
 * pendant 90 jours et l'ajoute à tous les liens vers keur-jang.com,
 * pour que l'inscription ou la commande soit rattachée au partenaire.
 */
(function () {
  var CLE = "kj_code_partenaire";
  var DUREE = 90 * 24 * 3600 * 1000;
  function norm(c) { return String(c || "").toUpperCase().replace(/[^A-Z0-9_-]/g, "").slice(0, 30); }

  var params = new URLSearchParams(location.search);
  var code = norm(params.get("code") || params.get("ref") || params.get("partenaire"));
  try {
    if (code) localStorage.setItem(CLE, JSON.stringify({ c: code, t: Date.now() }));
    else {
      var s = JSON.parse(localStorage.getItem(CLE) || "null");
      if (s && s.c && Date.now() - s.t < DUREE) code = norm(s.c);
    }
  } catch (e) {}
  if (!code) return;

  function liens() {
    var a = document.querySelectorAll('a[href*="keur-jang.com"]');
    Array.prototype.forEach.call(a, function (lien) {
      try {
        var u = new URL(lien.href);
        if (u.searchParams.get("code") !== code) { u.searchParams.set("code", code); lien.href = u.toString(); }
      } catch (e) {}
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", liens); else liens();
  /* Liens ajoutés plus tard (résultats de recherche, etc.) */
  document.addEventListener("click", function (ev) {
    var lien = ev.target.closest && ev.target.closest('a[href*="keur-jang.com"]');
    if (!lien) return;
    try { var u = new URL(lien.href); u.searchParams.set("code", code); lien.href = u.toString(); } catch (e) {}
  }, true);
})();
