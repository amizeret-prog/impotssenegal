/* Sama Kaye : invite une fois (au plus tous les 14 jours) à ouvrir le carnet de caisse gratuit.
 * S'affiche après 25 secondes de lecture ou à la moitié de la page, jamais par-dessus le bandeau des cookies,
 * jamais sur /carnet/. Aucun cookie : le choix reste dans le navigateur (localStorage). */
(function () {
  "use strict";
  if (/^\/carnet\//.test(location.pathname)) return;
  var CLE = "kaye-invitation", DELAI = 14 * 864e5;
  try { var v = +localStorage.getItem(CLE) || 0; if (Date.now() - v < DELAI) return; } catch (e) { return; }
  var montre = false, minuterie;
  var page = (location.pathname.replace(/\/$/, "").split("/").pop() || "accueil").slice(0, 40);
  var logo = '<svg class="kaye-logo" viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="12" fill="#F5B800"/><g fill="none" stroke="#4A1220" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M24 15.5c-2.2-1.9-5.5-2.9-10-2.9v20.8c4.5 0 7.8 1 10 2.9 2.2-1.9 5.5-2.9 10-2.9V12.6c-4.5 0-7.8 1-10 2.9Z"/><path d="M24 15.5v20.8"/></g></svg>';
  function noter() { try { localStorage.setItem(CLE, String(Date.now())); } catch (e) {} }
  function evt(nom) { if (typeof window.gtag === "function") window.gtag("event", nom, { page_origine: location.pathname, emplacement: "invitation" }); }
  function placer(el) {
    var bas = 0, barre = document.querySelector(".barre-mobile");
    if (barre && getComputedStyle(barre).display !== "none") bas = barre.getBoundingClientRect().height;
    el.style.setProperty("--kaye-bas", Math.round(bas) + "px");
  }
  function afficher() {
    if (montre) return;
    if (document.querySelector(".mesure-bandeau")) { clearTimeout(minuterie); minuterie = setTimeout(afficher, 4000); return; }
    montre = true; noter();
    var el = document.createElement("div");
    el.className = "kaye-pop"; el.setAttribute("role", "dialog"); el.setAttribute("aria-label", "Sama Kaye, carnet de caisse");
    el.innerHTML = '<button class="kaye-pop-x" type="button" aria-label="Fermer">×</button>'
      + '<div class="kaye-pop-tete">' + logo + '<b>Votre caisse et votre CGU dans votre téléphone</b></div>'
      + "<p>Sama Kaye note l'argent qui entre et qui sort, garde la photo de vos tickets et prépare vos factures. Gratuit, en français et en wolof, même sans connexion.</p>"
      + '<a class="kaye-btn" href="/carnet/?src=invitation-' + encodeURIComponent(page) + '">Ouvrir mon carnet</a>'
      + '<button class="kaye-pop-plus" type="button">Plus tard</button>';
    el.addEventListener("click", function (ev) {
      if (ev.target.closest(".kaye-btn")) { evt("clic_carnet"); return; }
      if (ev.target.closest(".kaye-pop-x,.kaye-pop-plus")) { el.remove(); evt("refus_carnet"); }
    });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && el.isConnected) el.remove(); });
    document.body.appendChild(el); placer(el); evt("vue_carnet");
  }
  function auDefilement() {
    var h = document.documentElement.scrollHeight - innerHeight;
    if (h > 0 && scrollY / h > 0.5) { removeEventListener("scroll", auDefilement); afficher(); }
  }
  addEventListener("scroll", auDefilement, { passive: true });
  minuterie = setTimeout(afficher, 25000);
  document.addEventListener("click", function (ev) { var a = ev.target.closest('a[href^="/carnet/"]'); if (a && !a.closest(".kaye-pop")) evt("clic_carnet"); });
})();
