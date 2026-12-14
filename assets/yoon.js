/* Yoon RH : retire l'offre de lancement une fois sa date passée et réaffiche alors l'annonce habituelle. */
(function () {
  var j = new Date(), jour = j.getFullYear() + "-" + ("0" + (j.getMonth() + 1)).slice(-2) + "-" + ("0" + j.getDate()).slice(-2);
  function retirer() {
    document.querySelectorAll("[data-jusquau]").forEach(function (el) { if (jour > el.getAttribute("data-jusquau")) el.remove(); });
    document.querySelectorAll("[data-apres]").forEach(function (el) { if (jour > el.getAttribute("data-apres")) el.hidden = false; });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", retirer); else retirer();
})();
