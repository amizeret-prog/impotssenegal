/* Achats sans compte sur les sites de la galaxie (documents, rapports, vitrines, licences de groupe).
   Paiement Orange Money avec un numéro de commande SK-0000, vérification par le registre, PDF généré sur le téléphone.
   Les achats sont gardés sur ce téléphone (localStorage) avec leur clé ; le lien de reprise permet de les rouvrir ailleurs. */
(function () {
  'use strict'
  var API = 'https://kydhlkvyhujrhpmzupwc.supabase.co/functions/v1/carnet'
  var JSPDF = 'https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js'
  var moi = document.currentScript
  var SITE = (moi && moi.getAttribute('data-site')) || ''
  var COUL = (moi && moi.getAttribute('data-couleur')) || '#00853F'
  var CLE_LS = 'sk-achats', TEL_LS = 'sk-achats-tel'

  function lire(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d } catch (e) { return d } }
  function ecrire(k, v) { try { localStorage.setItem(k, JSON.stringify(v)) } catch (e) {} }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c] }) }
  function F(n) { return Math.round(Number(n) || 0).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' F' }
  function appel(a, corps) {
    return fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(Object.assign({ a: a }, corps)) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) { var e = new Error(j.erreur || 'serveur'); e.code = j.erreur || 'serveur'; throw e } return j }) })
  }
  var CHAMPS = {
    plancher: 'L\'indemnité prévue est inférieure à l\'indemnité de licenciement minimale calculée sur le salaire et l\'ancienneté indiqués (art. 128). Augmentez-la, ou vérifiez le salaire moyen.',
    effet: 'Vérifiez les dates : la date de fin doit être postérieure à la date d\'entrée.',
    date_entretien: 'Indiquez la date de la demande d\'explication ou de l\'entretien préalable : toute sanction doit être précédée de l\'une ou de l\'autre (art. 236).',
    lignes: 'Indiquez au moins une somme versée, avec son montant.',
    specialites: 'Cochez au moins une spécialité.',
    resultat: 'Faites d\'abord le calcul.',
  }
  function message(e) {
    var c = (e && e.code) || ''
    if (c.indexOf('champ:') === 0) { var k = c.slice(6); return CHAMPS[k] || 'Un champ obligatoire manque ou n\'est pas valable (' + k + ').' }
    return ({ code: 'Ce code d\'invitation n\'est pas valable, ou toutes ses places ont déjà été prises.', tel: 'Numéro de téléphone non valable. Au Sénégal : 9 chiffres, par exemple 77 123 45 67.', tel_payeur: 'Numéro qui a payé non valable.', ref: 'Référence non valable : recopiez-la depuis le SMS, sans espace.', ref_deja: 'Cette référence de paiement a déjà été utilisée pour une autre commande.', commande: 'Commande introuvable sur ce téléphone.', trop_long: 'Texte trop long : raccourcissez les champs.', produit: 'Ce produit n\'est plus proposé.' })[c] || 'La connexion a échoué. Vérifiez votre réseau et réessayez.'
  }

  /* ---------------- styles ---------------- */
  var css = '.skf{position:fixed;inset:0;background:rgba(10,20,15,.55);z-index:9999;display:flex;align-items:flex-end;justify-content:center}' +
    '@media(min-width:640px){.skf{align-items:center}}' +
    '.skp{background:#fff;color:#14241b;width:100%;max-width:480px;max-height:92vh;overflow:auto;border-radius:18px 18px 0 0;padding:22px 20px 26px;font:15px/1.5 "Plus Jakarta Sans",system-ui,sans-serif;box-shadow:0 -8px 30px rgba(0,0,0,.2)}' +
    '@media(min-width:640px){.skp{border-radius:18px}}' +
    '.skp h3{margin:0 34px 6px 0;font-size:19px;line-height:1.25}.skp .skx{float:right;border:0;background:#eef2ee;border-radius:50%;width:34px;height:34px;font-size:18px;cursor:pointer;color:#333}' +
    '.skp .skprix{font-size:28px;font-weight:800;color:' + COUL + ';margin:6px 0 2px}.skp .skm{color:#55665c;font-size:13.5px;margin:4px 0 12px}' +
    '.skp label{display:block;font-weight:600;font-size:14px;margin:12px 0 4px}.skp input{width:100%;box-sizing:border-box;padding:12px;border:1.5px solid #cdd8d0;border-radius:10px;font:inherit}' +
    '.skp .skb{display:block;width:100%;margin-top:16px;padding:14px;border:0;border-radius:12px;background:' + COUL + ';color:#fff;font:700 16px/1.2 inherit;font-family:inherit;cursor:pointer;text-align:center;text-decoration:none}' +
    '.skp .skb2{background:#fff;color:' + COUL + ';border:1.5px solid ' + COUL + '}.skp .skb[disabled]{opacity:.6}' +
    '.skp .skn{background:#f3f7f3;border:1.5px dashed ' + COUL + ';border-radius:12px;padding:12px;text-align:center;margin:12px 0}.skp .skn b{font-size:24px;letter-spacing:1px;display:block}' +
    '.skp ol{padding-left:20px;margin:10px 0}.skp li{margin:6px 0}.skp .skcopie{border:0;background:#e6efe8;border-radius:8px;padding:4px 10px;margin-left:6px;cursor:pointer;font:600 13px inherit;font-family:inherit}' +
    '.skp .skerr{color:#b3261e;font-weight:600;margin-top:10px}.skp .skok{color:#0b6b35;font-weight:700}.skp .skatt{color:#8a5a00;font-weight:600}' +
    '.skp .skliste{list-style:none;padding:0}.skp .skliste li{border:1px solid #dfe7e1;border-radius:10px;padding:10px 12px;display:flex;justify-content:space-between;gap:8px;align-items:center}' +
    '.skp .skliste button{border:0;background:' + COUL + ';color:#fff;border-radius:8px;padding:8px 10px;font:600 13px inherit;font-family:inherit;cursor:pointer}' +
    '.sk-offre[hidden]{display:none!important}.sk-offre{margin:14px 0 4px;padding:14px 16px;border:1.5px solid ' + COUL + ';border-radius:14px;background:#f6faf6;display:flex;gap:12px;align-items:center;flex-wrap:wrap}' +
    '.sk-cabs{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));margin:14px 0}.sk-cab{border:1px solid #dfe7e1;border-radius:14px;padding:14px 16px;background:#fff}.sk-cab h3{margin:0 0 2px;font-size:17px}.sk-cab p{margin:6px 0;font-size:14.5px}.sk-cab-v{color:#5e6e68}.sk-cab-s span{display:inline-block;background:#eef3ef;border-radius:999px;padding:2px 9px;margin:0 4px 4px 0;font-size:12.5px}.sk-cab-l a{display:inline-block;margin:6px 8px 0 0;padding:7px 12px;border-radius:9px;background:' + COUL + ';color:#fff;text-decoration:none;font-weight:600;font-size:13.5px}.sk-vide{color:#5e6e68}' +
    '.sk-err{color:#b3261e;font-weight:600;margin:10px 0}.sk-prix{font-weight:800;color:' + COUL + '}' +
    '.sk-offre p{margin:0;flex:1 1 220px;font-size:14.5px}.sk-offre button{border:0;background:' + COUL + ';color:#fff;border-radius:10px;padding:11px 14px;font:700 14.5px inherit;font-family:inherit;cursor:pointer}'
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st)

  /* ---------------- fenêtre ---------------- */
  var fond = null, minuteur = null
  function fermer() { if (fond) { fond.remove(); fond = null } clearTimeout(minuteur); document.documentElement.style.overflow = '' }
  function fenetre(html) {
    if (!fond) {
      fond = document.createElement('div'); fond.className = 'skf'
      fond.addEventListener('click', function (e) { if (e.target === fond) fermer() })
      document.body.appendChild(fond); document.documentElement.style.overflow = 'hidden'
    }
    fond.innerHTML = '<div class="skp" role="dialog" aria-modal="true"><button class="skx" type="button" aria-label="Fermer">×</button>' + html + '</div>'
    fond.querySelector('.skx').onclick = fermer
    return fond.querySelector('.skp')
  }
  function memoriser(c) {
    var l = lire(CLE_LS, []).filter(function (x) { return x.numero !== c.numero })
    l.unshift({ numero: c.numero, cle: c.cle, nom: c.nom, montant: c.montant, type: c.type, le: c.le || new Date().toISOString().slice(0, 10), statut: c.statut || 'demande' })
    ecrire(CLE_LS, l.slice(0, 40))
  }
  function majStatut(numero, statut) { var l = lire(CLE_LS, []); l.forEach(function (x) { if (x.numero === numero) x.statut = statut }); ecrire(CLE_LS, l) }
  function lien(c) { return location.origin + location.pathname + '?commande=' + encodeURIComponent(c.numero) + '&cle=' + encodeURIComponent(c.cle) }

  /* Étape 1 : confirmer et obtenir le numéro de commande */
  function acheter(o) {
    var p = fenetre('<h3>' + esc(o.code ? 'Publier ma fiche' : o.titre) + '</h3><div class="skprix">' + (o.code ? 'Offert' : F(o.prix)) + '</div><p class="skm">' + esc(o.code ? 'Avec votre code d\'invitation ' + o.code + ', votre fiche est publiée tout de suite, sans paiement.' : (o.detail || 'Paiement unique par Orange Money. Votre document est prêt dès que le paiement est vérifié.')) + '</p>' +
      '<label for="sktel">Votre numéro de téléphone</label><input id="sktel" type="tel" inputmode="tel" autocomplete="tel" placeholder="77 123 45 67" value="' + esc(lire(TEL_LS, '')) + '">' +
      '<p class="skm">' + (o.code ? 'Il sert à retrouver votre fiche.' : 'Il sert à retrouver votre paiement.') + ' Hors du Sénégal, mettez l\'indicatif (+33..., +32...).</p>' +
      '<button class="skb" type="button">' + (o.code ? 'Publier ma fiche' : 'Obtenir mon numéro de commande') + '</button><div class="skerr" role="alert"></div>')
    var b = p.querySelector('.skb'), err = p.querySelector('.skerr')
    b.onclick = function () {
      var t = p.querySelector('#sktel').value.trim()
      if (!t) { err.textContent = 'Indiquez votre numéro.'; return }
      b.disabled = true; err.textContent = ''
      appel('cmd_creer', { produit: o.produit, code: o.code || '', d: o.donnees || {}, tel: t, nom: o.nom || '', site: SITE }).then(function (r) {
        ecrire(TEL_LS, t)
        var c = { numero: r.numero, cle: r.cle, nom: r.nom, montant: r.montant, type: r.type, statut: r.statut || 'demande' }
        memoriser(c)
        if (r.statut === 'active') return fenetre('<h3>Votre fiche est en ligne</h3><p class="skok">Elle apparaît sur les trois sites jusqu\'au ' + esc(new Date(r.fin_le + 'T12:00:00Z').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })) + '.</p><p class="skm">Pour la modifier ou la retirer, écrivez-nous depuis la page Poser une question avec le numéro ' + esc(r.numero) + '.</p><a class="skb" href="/cabinets/">Voir ma fiche</a>')
        payer(c, r.paiement)
      }).catch(function (e) { b.disabled = false; err.textContent = message(e) })
    }
  }

  /* Étape 2 : payer et déclarer le paiement */
  function payer(c, pay) {
    pay = pay || {}
    var om = pay.om || '78 991 47 76'
    var p = fenetre('<h3>' + esc(c.nom) + '</h3><div class="skn">Votre numéro de commande<b>' + esc(c.numero) + '</b></div>' +
      '<ol><li>Envoyez <strong>' + F(c.montant) + '</strong> par Orange Money au <strong>' + esc(om) + '</strong><button class="skcopie" type="button" data-copie="' + esc(om.replace(/\s/g, '')) + '">Copier</button>' + (pay.nom ? '<br><span class="skm">Au nom de ' + esc(pay.nom) + '</span>' : '') + '</li>' +
      '<li>Si l\'application le propose, écrivez <strong>' + esc(c.numero) + '</strong> dans le motif.</li>' +
      '<li>Gardez le SMS de confirmation, puis remplissez ci-dessous.</li></ol>' +
      '<a class="skb skb2" href="tel:%23144%23">Ouvrir Orange Money (#144#)</a>' +
      '<label for="skpt">Numéro qui a payé</label><input id="skpt" type="tel" inputmode="tel" value="' + esc(lire(TEL_LS, '')) + '">' +
      '<label for="skref">Référence de la transaction (dans le SMS, facultatif)</label><input id="skref" autocapitalize="characters" placeholder="Par exemple PP2701...">' +
      '<button class="skb" type="button" id="skpaye">J\'ai payé</button><div class="skerr" role="alert"></div>' +
      '<p class="skm">Lien pour retrouver cet achat sur un autre téléphone : <button class="skcopie" type="button" data-copie="' + esc(lien(c)) + '">Copier le lien</button></p>')
    copies(p)
    var b = p.querySelector('#skpaye'), err = p.querySelector('.skerr')
    b.onclick = function () {
      b.disabled = true; err.textContent = ''
      appel('cmd_payer', { numero: c.numero, cle: c.cle, tel_payeur: p.querySelector('#skpt').value, ref: p.querySelector('#skref').value }).then(function (r) {
        majStatut(c.numero, r.statut); suivre(c)
      }).catch(function (e) { b.disabled = false; err.textContent = message(e) })
    }
  }
  function copies(p) {
    p.querySelectorAll('[data-copie]').forEach(function (x) {
      x.onclick = function () { var v = x.getAttribute('data-copie'); (navigator.clipboard ? navigator.clipboard.writeText(v) : Promise.reject()).then(function () { x.textContent = 'Copié' }, function () { window.prompt('Copiez :', v) }) }
    })
  }

  /* Étape 3 : attendre la vérification, puis livrer */
  function suivre(c, essais) {
    essais = essais || 0
    appel('cmd_etat', { numero: c.numero, cle: c.cle }).then(function (r) {
      majStatut(c.numero, r.statut)
      if (r.statut === 'active') return livrer(c, r)
      if (r.statut === 'demande') return payer(c, r.paiement)
      if (r.statut === 'refuse') return fenetre('<h3>' + esc(r.nom) + '</h3><p class="skerr">Paiement non retrouvé pour la commande ' + esc(c.numero) + '.</p><p class="skm">Si vous avez bien payé, écrivez-nous depuis la page <a href="/poser-une-question/">Poser une question</a> avec le SMS de confirmation et ce numéro de commande.</p>')
      fenetre('<h3>' + esc(r.nom) + '</h3><div class="skn">Commande<b>' + esc(c.numero) + '</b></div><p class="skatt">Paiement en cours de vérification.</p><p class="skm">En général quelques minutes, au plus tard dans la journée. Vous pouvez fermer cette fenêtre : l\'achat reste dans « Mes achats » sur ce téléphone.</p><button class="skb skb2" type="button">Vérifier maintenant</button>')
        .querySelector('.skb').onclick = function () { suivre(c, essais) }
      if (essais < 150) minuteur = setTimeout(function () { if (fond) suivre(c, essais + 1) }, 12000)
    }).catch(function (e) { fenetre('<h3>Commande ' + esc(c.numero) + '</h3><p class="skerr">' + esc(message(e)) + '</p>') })
  }
  function livrer(c, r) {
    if (r.type === 'pdf' && r.expire) {
      fenetre('<h3>' + esc(r.nom) + '</h3><p class="skm">Commande ' + esc(c.numero) + '. Les informations de ce document ont été effacées six mois après la commande, comme l\'annoncent nos mentions légales : il ne peut plus être retéléchargé.</p>')
      return
    }
    if (r.type === 'pdf' && r.doc) {
      var p = fenetre('<h3>' + esc(r.nom) + '</h3><p class="skok">Paiement vérifié. Merci.</p><p class="skm">Commande ' + esc(c.numero) + '. Vous pouvez retélécharger ce document depuis « Mes achats » sur ce téléphone.</p><button class="skb" type="button">Télécharger le PDF</button><div class="skerr"></div>')
      p.querySelector('.skb').onclick = function () { pdf(r.doc, c.numero).catch(function () { p.querySelector('.skerr').textContent = 'Le PDF n\'a pas pu être créé. Vérifiez votre connexion et réessayez.' }) }
      return
    }
    var txt = r.type === 'vitrine' ? (r.publie ? 'Votre vitrine est en ligne jusqu\'au ' + esc(r.fin_le) + '.' : 'Paiement vérifié. Votre vitrine sera mise en ligne après relecture, dans les 24 heures.') :
      r.type === 'groupe' ? 'Paiement vérifié. Les numéros de membres que vous avez indiqués reçoivent Sama Kaye Pro pendant un an, dès l\'activation, même s\'ils créent leur compte plus tard. Pour en ajouter, écrivez-nous depuis la page Poser une question avec votre numéro de commande.' : 'Paiement vérifié.'
    fenetre('<h3>' + esc(r.nom) + '</h3><p class="skok">' + txt + '</p><p class="skm">Commande ' + esc(c.numero) + '.</p>')
  }
  function mesAchats() {
    var l = lire(CLE_LS, [])
    var p = fenetre('<h3>Mes achats sur ce téléphone</h3>' + (l.length ? '<ul class="skliste">' + l.map(function (x, i) {
      return '<li><span><strong>' + esc(x.nom) + '</strong><br><span class="skm">' + esc(x.numero) + ' · ' + F(x.montant) + ' · ' + (x.statut === 'active' ? 'payé' : x.statut === 'refuse' ? 'refusé' : 'en attente') + '</span></span><button type="button" data-i="' + i + '">Ouvrir</button></li>'
    }).join('') + '</ul>' : '<p class="skm">Aucun achat sur ce téléphone. Si vous avez acheté ailleurs, ouvrez le lien de reprise qui vous a été donné.</p>'))
    p.querySelectorAll('[data-i]').forEach(function (b) { b.onclick = function () { suivre(l[+b.getAttribute('data-i')]) } })
  }

  /* ---------------- PDF ---------------- */
  var chargement = null
  function jspdf() {
    if (window.jspdf) return Promise.resolve(window.jspdf.jsPDF)
    chargement = chargement || new Promise(function (ok, ko) { var s = document.createElement('script'); s.src = JSPDF; s.onload = function () { ok(window.jspdf.jsPDF) }; s.onerror = function () { chargement = null; ko(new Error('jspdf')) }; document.head.appendChild(s) })
    return chargement
  }
  function net(t) { return String(t == null ? '' : t).replace(/[\u2019\u2018]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/[\u202f\u00a0]/g, ' ').replace(/\u2013|\u2014/g, '-').replace(/\u0153/g, 'oe').replace(/\u0152/g, 'OE') }
  function pdf(doc, numero) {
    return jspdf().then(function (J) {
      var P = new J({ unit: 'mm', format: 'a4' }), W = 210, H = 297, M = 18, L = W - 2 * M, y = M
      var rgb = COUL.replace('#', '').match(/../g).map(function (h) { return parseInt(h, 16) })
      function place(h) { if (y + h > H - 20) { P.addPage(); y = M } }
      function texte(t, taille, style, opts) {
        opts = opts || {}
        P.setFont('helvetica', style || 'normal'); P.setFontSize(taille)
        P.setTextColor.apply(P, opts.c || [20, 36, 27])
        var lignes = P.splitTextToSize(net(t), opts.w || L), lh = taille * 0.42
        lignes.forEach(function (li) { place(lh); P.text(li, opts.x != null ? opts.x : (opts.centre ? W / 2 : M), y + lh * 0.8, { align: opts.centre ? 'center' : 'left' }); y += lh })
      }
      doc.blocs.forEach(function (b) {
        switch (b.t) {
          case 'titre': place(14); y += 2; texte(b.x, 15, 'bold', { centre: true }); y += 1.5; P.setDrawColor.apply(P, rgb); P.setLineWidth(0.6); P.line(W / 2 - 18, y, W / 2 + 18, y); y += 4; break
          case 'sous': texte(b.x, 9.5, 'normal', { centre: true, c: [85, 102, 92] }); y += 3; break
          case 'h': place(12); y += 3.5; texte(b.x, 11, 'bold', { c: rgb }); y += 1.5; break
          case 'p': texte(b.x, 10, b.b ? 'bold' : 'normal'); y += 2.2; break
          case 'note': y += 1; texte(b.x, 8.5, 'normal', { c: [95, 110, 100] }); y += 2; break
          case 'petit': texte(b.x, 8.5, 'italic', { c: [95, 110, 100] }); y += 2; break
          case 'espace': y += 4; break
          case 'saut': P.addPage(); y = M; break
          case 'li': b.items.forEach(function (it) { P.setFont('helvetica', 'normal'); P.setFontSize(10); var n = P.splitTextToSize(net(it), L - 6).length; place(Math.min(n, 3) * 4.2); P.setTextColor.apply(P, rgb); P.text('•', M + 1, y + 3.4); var y0 = y; texte(it, 10, 'normal', { x: M + 6, w: L - 6 }); y += 1.6; if (y < y0) y = y0 }); y += 1; break
          case 'kv': b.lignes.forEach(function (kv) {
            P.setFontSize(9.5); var gk = P.splitTextToSize(net(kv[0]), L * 0.42), gv = P.splitTextToSize(net(kv[1]), L * 0.55), h = Math.max(gk.length, gv.length) * 4.1 + 2.4
            place(h); P.setFont('helvetica', 'normal'); P.setTextColor(85, 102, 92); P.text(gk, M, y + 3.6); P.setFont('helvetica', 'bold'); P.setTextColor(20, 36, 27); P.text(gv, M + L * 0.45, y + 3.6)
            y += h; P.setDrawColor(222, 230, 224); P.setLineWidth(0.2); P.line(M, y - 0.8, M + L, y - 0.8)
          }); y += 2; break
          case 'table': {
            var n = b.entetes.length, u = L / (n + 1), ws = b.entetes.map(function (_, i) { return i === 0 ? 2 * u : u })
            var rangee = function (cells, gras, fondR) {
              P.setFontSize(8.8); P.setFont('helvetica', gras ? 'bold' : 'normal')
              var gs = cells.map(function (c, i) { return P.splitTextToSize(net(c), ws[i] - 2.4) }), h = Math.max.apply(null, gs.map(function (g) { return g.length })) * 3.8 + 3
              place(h); if (fondR) { P.setFillColor.apply(P, fondR); P.rect(M, y, L, h, 'F') }
              var x = M; gs.forEach(function (g, i) { P.setTextColor(20, 36, 27); P.text(g, x + 1.2, y + 4); x += ws[i] })
              y += h; P.setDrawColor(210, 220, 213); P.setLineWidth(0.2); P.line(M, y, M + L, y)
            }
            rangee(b.entetes, true, [234, 242, 236]); b.lignes.forEach(function (r) { rangee(r, false) }); if (b.total) rangee(b.total, true, [246, 250, 246]); y += 3; break
          }
          case 'adresse': { var y0 = y; P.setFontSize(10); P.setFont('helvetica', 'bold'); P.setTextColor(20, 36, 27); var g = P.splitTextToSize(b.gauche.map(net).join('\n'), L / 2 - 4); P.text(g, M, y + 4); P.setFont('helvetica', 'normal'); var d = P.splitTextToSize(b.droite.map(net).join('\n'), L / 2 - 4); P.text(d, M + L / 2 + 4, y + 4 + 14); y = y0 + Math.max(g.length * 4.4, d.length * 4.4 + 14) + 4; break }
          case 'sign': { place(34); y += 3; var w = (L - 8) / b.cases.length; b.cases.forEach(function (c, i) { var x = M + i * (w + 8); P.setDrawColor(190, 200, 193); P.setLineWidth(0.3); P.rect(x, y, w, 28); P.setFont('helvetica', 'bold'); P.setFontSize(9.5); P.setTextColor(20, 36, 27); P.text(P.splitTextToSize(net(c.titre), w - 4), x + 2, y + 5); if (c.mention) { P.setFont('helvetica', 'italic'); P.setFontSize(8); P.setTextColor(95, 110, 100); P.text(P.splitTextToSize(net(c.mention), w - 4), x + 2, y + 24) } }); y += 32; break }
        }
      })
      var nb = P.getNumberOfPages()
      for (var i = 1; i <= nb; i++) {
        P.setPage(i); P.setFont('helvetica', 'normal'); P.setFontSize(7.2); P.setTextColor(120, 132, 125)
        P.text(P.splitTextToSize(net(doc.pied), L - 30), M, H - 12); P.text('Page ' + i + '/' + nb + (numero ? ' · ' + numero : ''), W - M, H - 12, { align: 'right' })
      }
      P.save((doc.fichier || 'document') + (numero ? '-' + numero : '') + '.pdf')
    })
  }

  /* ---------------- branchements dans les pages ---------------- */
  function valeurs(form) {
    var d = {}
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.disabled || el.type === 'submit' || el.type === 'button') return
      var m = el.name.match(/^(\w+)\.(\d+)\.(\w+)$/)
      var v = el.type === 'checkbox' ? el.checked : el.value.trim()
      if (el.type === 'checkbox' && el.getAttribute('data-liste')) { if (!el.checked) return; (d[el.name] = d[el.name] || []).push(el.value); return }
      if (el.type === 'radio') { if (el.checked) d[el.name] = el.value; return }
      if (m) { var a = d[m[1]] = d[m[1]] || []; a[+m[2]] = a[+m[2]] || {}; a[+m[2]][m[3]] = v; return }
      d[el.name] = v
    })
    Object.keys(d).forEach(function (k) { if (Array.isArray(d[k])) d[k] = d[k].filter(Boolean) })
    return d
  }
  document.addEventListener('submit', function (e) {
    var f = e.target.closest && e.target.closest('form[data-achat]')
    if (!f) return
    e.preventDefault()
    var chk = f.getAttribute('data-verifier'), msg = chk && window[chk] ? window[chk](f) : ''
    var zone = f.querySelector('.sk-form-err')
    if (msg) { if (zone) { zone.textContent = msg; zone.scrollIntoView({ block: 'center' }) } return }
    if (zone) zone.textContent = ''
    var sel = f.querySelector('[name="produit_choix"]:checked')
    var cd = f.elements.code_invitation ? f.elements.code_invitation.value.trim().toUpperCase().replace(/\s+/g, '') : ''
    var dv = valeurs(f); delete dv.code_invitation; delete dv.produit_choix
    acheter({ code: cd, produit: sel ? sel.value : f.getAttribute('data-achat'), titre: sel ? sel.getAttribute('data-titre') : f.getAttribute('data-titre'), prix: +(sel ? sel.getAttribute('data-prix') : f.getAttribute('data-prix')), detail: f.getAttribute('data-detail'), donnees: dv, nom: (f.elements.employeur || f.elements.nom || f.elements.responsable || {}).value || '' })
  })
  /* Rapport payant à côté d'un calculateur gratuit */
  document.querySelectorAll('[data-rapport]').forEach(function (bloc) {
    var form = document.querySelector('form[data-calc="' + bloc.getAttribute('data-calc-form') + '"]')
    var res = form && form.querySelector('.resultat')
    if (!res) return
    bloc.hidden = true
    var voir = function () { bloc.hidden = !res.querySelector('.montant') }
    new MutationObserver(voir).observe(res, { childList: true, subtree: true }); voir()
    var b = bloc.querySelector('button')
    if (b) b.onclick = function () {
      var champs = []
      Array.prototype.forEach.call(form.querySelectorAll('input,select'), function (el) {
        if (!el.name || (el.type !== 'checkbox' && !el.value)) return
        var lab = form.querySelector('label[for="' + el.id + '"]') || el.closest('label'), t = el.name
        if (lab) { var cl = lab.cloneNode(true); Array.prototype.forEach.call(cl.querySelectorAll('.aide,input,select'), function (x) { x.remove() }); t = cl.textContent }
        var v = el.tagName === 'SELECT' ? el.options[el.selectedIndex].text : el.type === 'checkbox' ? (el.checked ? 'Oui' : '') : el.value
        if (v) champs.push([t.replace(/\s+/g, ' ').trim().slice(0, 120), String(v).slice(0, 200)])
      })
      var lignes = []
      Array.prototype.forEach.call(res.querySelectorAll('p,li'), function (x) { var t = x.textContent.replace(/\s+/g, ' ').trim(); if (t && lignes.indexOf(t) < 0) lignes.push(t) })
      acheter({ produit: bloc.getAttribute('data-rapport'), titre: bloc.getAttribute('data-titre'), prix: +bloc.getAttribute('data-prix'), detail: bloc.getAttribute('data-detail'), donnees: { champs: champs, resultat: lignes } })
    }
  })
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('[data-mes-achats]'); if (a) { e.preventDefault(); mesAchats() } })
  /* Lien de reprise : ?commande=SK-0042&cle=... */
  var q = new URLSearchParams(location.search)
  if (q.get('commande') && q.get('cle')) {
    var c = { numero: q.get('commande'), cle: q.get('cle'), nom: 'Votre achat', montant: 0 }
    appel('cmd_etat', c).then(function (r) { c.nom = r.nom; c.montant = r.montant; c.type = r.type; c.statut = r.statut; memoriser(c); history.replaceState(null, '', location.pathname); suivre(c) }).catch(function (e) { fenetre('<p class="skerr">' + esc(message(e)) + '</p>') })
  }
  /* Vitrines des cabinets : [data-vitrines="travail"] liste les cabinets publiés, la spécialité donnée en premier */
  var VLIB = { travail: 'Droit du travail, RH', secu: 'Sécurité sociale', fiscal: 'Fiscalité', compta: 'Comptabilité', paie: 'Paie', formation: 'Formation' }
  document.querySelectorAll('[data-vitrines]').forEach(function (z) {
    var pref = z.getAttribute('data-vitrines')
    appel('vitrines', {}).then(function (r) {
      var V = (r.vitrines || []).sort(function (a, b) { return (b.specialites.indexOf(pref) > -1) - (a.specialites.indexOf(pref) > -1) })
      if (!V.length) { z.innerHTML = '<p class="sk-vide">Aucun cabinet référencé pour l\'instant. Le vôtre peut être le premier : voir ci-dessous.</p>'; return }
      z.innerHTML = V.map(function (v) {
        var wa = String(v.whatsapp || v.tel).replace(/\D/g, ''); if (/^[37]\d{8}$/.test(wa)) wa = '221' + wa
        return '<article class="sk-cab"><h3>' + esc(v.nom) + '</h3><p class="sk-cab-v">' + esc(v.ville) + '</p><p class="sk-cab-s">' + v.specialites.map(function (x) { return '<span>' + esc(VLIB[x] || x) + '</span>' }).join('') + '</p>' + (v.description ? '<p>' + esc(v.description) + '</p>' : '') +
          '<p class="sk-cab-l">' + (v.tel ? '<a href="tel:' + esc(v.tel.replace(/\s/g, '')) + '">Appeler</a>' : '') + (wa ? '<a href="https://wa.me/' + esc(wa) + '" rel="noopener">WhatsApp</a>' : '') + (v.email ? '<a href="mailto:' + esc(v.email) + '">E-mail</a>' : '') + (v.site ? '<a href="' + esc(v.site) + '" rel="noopener nofollow">Site</a>' : '') + '</p></article>'
      }).join('')
    }).catch(function () { z.innerHTML = '<p class="sk-vide">La liste n\'a pas pu être chargée. Rechargez la page.</p>' })
  })
  window.SKAchat = { acheter: acheter, mesAchats: mesAchats, pdf: pdf }
})()
