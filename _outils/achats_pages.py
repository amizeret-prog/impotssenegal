#!/usr/bin/env python3
"""Pages de vente des trois sites (documents, employé de maison, cabinets, rapports).
Idempotent : chaque injection est repérée par un commentaire <!--sk:...-->, on peut relancer après chaque build.
Usage : python3 pages.py /home/claude"""
import re, sys, html, json, shutil, os

RACINE = sys.argv[1] if len(sys.argv) > 1 else '/home/claude'
V = '2026-12-28a'
E = lambda s: html.escape(str(s), quote=True)
SITES = {
    'dts': dict(dir='droitdutravailsenegal', dom='droitdutravailsenegal.com', coul='#0B6B3A', modele='outils/lettres-disciplinaires/index.html', nom='Droit du travail Sénégal'),
    'sss': dict(dir='securitesocialesenegal', dom='securitesocialesenegal.com', coul='#1B4F7A', modele='outils/droit-pension-retraite/index.html', nom='Sécurité sociale Sénégal'),
    'impots': dict(dir='impotssenegal', dom='impotssenegal.com', coul='#7A1F33', modele='mentions-legales/index.html', nom='Impôts Sénégal'),
}
SCRIPT = lambda k: '<script src="/assets/achat.js?v=%s" data-site="%s" data-couleur="%s" defer></script>' % (V, k, SITES[k]['coul'])

# ------------------------------------------------------------------ champs de formulaire
def champ(nom, label, type_='text', aide='', req=False, val='', large=False, opts=None, maxl=None, ph=''):
    a = '<span class="aide">%s</span>' % E(aide) if aide else ''
    r = ' required' if req else ''
    cls = 'champ champ-large' if large or type_ == 'textarea' else 'champ'
    if opts is not None:
        o = ''.join('<option value="%s"%s>%s</option>' % (E(v), ' selected' if v == val else '', E(t)) for v, t in opts)
        w = '<select id="%s" name="%s"%s>%s</select>' % (nom, nom, r, o)
    elif type_ == 'textarea':
        w = '<textarea id="%s" name="%s" rows="4"%s%s placeholder="%s">%s</textarea>' % (nom, nom, r, ' maxlength="%d"' % maxl if maxl else '', E(ph), E(val))
    elif type_ == 'checkbox':
        return '<div class="champ champ-large"><label class="case"><input type="checkbox" name="%s" value="oui"> %s</label>%s</div>' % (nom, E(label), a)
    else:
        extra = ' inputmode="numeric" min="0" step="1"' if type_ == 'number' else ''
        w = '<input id="%s" name="%s" type="%s"%s%s%s value="%s" placeholder="%s">' % (nom, nom, type_, extra, r, ' maxlength="%d"' % maxl if maxl else '', E(val), E(ph))
    return '<div class="%s"><label for="%s">%s%s%s</label>%s</div>' % (cls, nom, E(label), ' *' if req else '', a, w)

def formulaire(produit, titre, prix, champs, bouton, verifier='', detail=''):
    champs = [re.sub(r'\b(id|for)="([^"]+)"', lambda m: '%s="%s-%s"' % (m.group(1), produit, m.group(2)), c) for c in champs]
    return ('<form class="calc sk-form" data-achat="%s" data-titre="%s" data-prix="%d"%s%s><div class="calc-champs">%s</div>'
            '<p class="sk-form-err sk-err" role="alert"></p><p><button class="bouton bouton-soleil" type="submit">%s, %s</button></p>'
            '<p class="aide">* champs obligatoires. Paiement unique par Orange Money ; le PDF est prêt dès que le paiement est vérifié.</p>'
            '<p class="aide">Vos informations servent uniquement à établir ce document. Elles sont effacées six mois après la commande ; le PDF ne peut plus être retéléchargé ensuite. <a href="/mentions-legales/#achats">Données personnelles</a></p></form>') % (
        produit, E(titre), prix, ' data-verifier="%s"' % verifier if verifier else '', ' data-detail="%s"' % E(detail) if detail else '', ''.join(champs), E(bouton), f(prix))

def f(n): return '{:,}'.format(n).replace(',', ' ') + ' F'

LIEU = [champ('lieu', 'Fait à (ville)', req=True, ph='Dakar'), champ('date', 'Date du document', 'date', 'Laissez vide pour la date du jour')]
PREAVIS = [('1 mois', '1 mois (ouvriers et employés)'), ('2 mois', '2 mois (agents de maîtrise)'), ('3 mois', '3 mois (cadres)')]

# ------------------------------------------------------------------ gabarit : on reprend une page du site
def gabarit(k, chemin, titre, desc, main, ld=None, retirer=('lettres.js',)):
    S = SITES[k]
    src = open(os.path.join(RACINE, S['dir'], S['modele']), encoding='utf-8').read()
    tete, reste = src.split('<main id="contenu">', 1)
    _, pied = reste.split('</main>', 1)
    url = 'https://%s%s' % (S['dom'], chemin)
    tete = re.sub(r'<title>.*?</title>', '<title>%s</title>' % E(titre), tete, flags=re.S)
    tete = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % E(desc), tete)
    tete = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, tete)
    tete = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % E(titre), tete)
    tete = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % E(desc), tete)
    tete = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, tete)
    tete = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', tete, flags=re.S)
    if ld: tete = tete.replace('</head>', '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ld, ensure_ascii=False).replace('</', '<\\/'))
    for r in retirer: pied = re.sub(r'<script src="/assets/%s[^"]*" defer></script>\n?' % re.escape(r), '', pied)
    pied = re.sub(r'<script src="/assets/achat\.js[^"]*"[^>]*></script>\n?', '', pied)
    pied = pied.replace('</body>', SCRIPT(k) + '\n</body>', 1)
    dest = os.path.join(RACINE, S['dir'], chemin.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf-8').write(tete + '<main id="contenu">\n' + main + '\n</main>' + pied)
    return dest

def bandeau(fil, h1, chapo, etiquettes=()):
    et = ''.join('<span class="etiquette %s">%s</span>' % (c, E(t)) for c, t in etiquettes)
    return ('<section class="bandeau"><div class="conteneur"><nav class="fil" aria-label="Fil d\'Ariane"><a href="/">Accueil</a> › <span aria-current="page">%s</span></nav>'
            '<h1>%s</h1>%s<p class="chapo">%s</p></div></section>') % (E(fil), E(h1), '<div class="etiquettes">%s</div>' % et if et else '', chapo)

CSS_LOCAL = ('<style>.sk-sommaire{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));margin:18px 0 8px}.sk-sommaire a{display:block;border:1px solid var(--trait);border-radius:14px;padding:14px;background:#fff;text-decoration:none;color:inherit}'
             '.sk-sommaire strong{display:block;font-size:16px}.sk-sommaire span{display:block;color:var(--doux);font-size:14px;margin-top:4px}.sk-sommaire b{display:block;margin-top:8px;font-size:18px}'
             '.sk-doc{margin:34px 0;padding-top:8px;border-top:1px solid var(--trait)}.sk-doc h2{margin-bottom:4px}.sk-doc .sk-prix{font-size:18px}.sk-form{margin-top:12px}.sk-form .case{display:flex;gap:8px;align-items:flex-start;font-weight:500}'
             '.sk-form .case input{width:auto;margin-top:4px}.sk-coches{display:flex;flex-wrap:wrap;gap:8px 16px}.sk-coches label{display:flex;gap:6px;align-items:center;font-weight:500}.sk-coches input{width:auto}'
             '.sk-choix{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}.sk-choix label{border:1.5px solid var(--trait);border-radius:12px;padding:12px;display:flex;gap:10px;align-items:flex-start;font-weight:600;cursor:pointer}'
             '.sk-choix input{width:auto;margin-top:4px}.sk-choix small{display:block;font-weight:400;color:var(--doux)}.sk-note{background:var(--surface);border-radius:12px;padding:12px 14px;font-size:14.5px}.sk-form input:not([type=checkbox]):not([type=radio]),.sk-form select,.sk-form textarea{width:100%;box-sizing:border-box;min-height:48px;padding:11px 12px;border:1.5px solid var(--trait);border-radius:12px;background:var(--surface);font:inherit;color:inherit}.sk-form input:focus,.sk-form select:focus,.sk-form textarea:focus{outline:2px solid currentColor;outline-offset:1px;background:#fff}.sk-prix{white-space:nowrap}.sk-form .label{display:block;font-weight:700;margin-bottom:6px}</style>')

MES_ACHATS = '<p><button class="bouton bouton-clair" type="button" data-mes-achats>Mes achats sur ce téléphone</button></p>'
COMMENT = ('<h2>Comment ça marche</h2><ol><li>Remplissez le formulaire : le document est contrôlé tout de suite (dates, montants, conditions du Code).</li>'
           '<li>Vous obtenez un numéro de commande (SK-0000) et vous payez par Orange Money au 78 991 47 76.</li>'
           '<li>Dès que le paiement est vérifié, en général en quelques minutes, vous téléchargez le PDF prêt à imprimer et à signer.</li></ol>'
           '<p class="sk-note">Vos réponses servent uniquement à établir le document et à vous permettre de le retélécharger. Elles ne sont ni vendues ni partagées. Le document est un modèle établi d\'après le Code : il ne remplace pas l\'analyse d\'une situation particulière.</p>')

# ------------------------------------------------------------------ droitdutravailsenegal.com/documents/
def dts_documents():
    docs = [
        ('demission', 'doc-demission', 'Lettre de démission', 500, 'Pour le salarié en CDI : préavis selon la catégorie, cas de départ sans préavis (grossesse, vingt mois après la maternité, chômage technique).', [
            champ('salarie', 'Vos prénom et nom', req=True), champ('salarie_adresse', 'Votre adresse'),
            champ('employeur', 'Employeur', req=True), champ('employeur_adresse', 'Adresse de l\'employeur'),
            champ('poste', 'Votre poste', req=True), champ('embauche', 'Date d\'entrée', 'date'),
            champ('cas', 'Votre situation', opts=[('', 'CDI, je fais mon préavis'), ('enceinte', 'Je suis enceinte (départ sans préavis, art. 278)'), ('mere', 'Moins de 20 mois après mon congé de maternité (art. 280)'), ('chomage', 'Je suis en chômage technique (art. 126)')]),
            champ('preavis_duree', 'Durée du préavis', opts=PREAVIS, aide='Selon la CCNI 2019 (art. 75), sauf convention plus favorable'),
            champ('depart', 'Date de fin prévue', 'date'), champ('dispense', 'Je souhaite pouvoir convenir d\'un départ anticipé', 'checkbox')] + LIEU, ''),
        ('rupture-amiable', 'doc-rupture-amiable', 'Convention de rupture amiable', 2000, 'Pour l\'employeur et le salarié en CDI : mentions de l\'article 127, contrôle automatique du plancher de l\'article 128, dépôt en quatre exemplaires (art. 129).', [
            champ('employeur', 'Employeur (raison sociale)', req=True), champ('employeur_adresse', 'Adresse de l\'employeur'), champ('employeur_rep', 'Représenté par (nom et fonction)'),
            champ('salarie', 'Salarié : prénom et nom', req=True), champ('salarie_adresse', 'Adresse du salarié'),
            champ('emploi', 'Emploi occupé', req=True), champ('categorie', 'Catégorie professionnelle', ph='Employé, 5e catégorie'),
            champ('embauche', 'Date d\'entrée', 'date', req=True), champ('effet', 'Date de fin du contrat', 'date', req=True),
            champ('salaire', 'Salaire mensuel moyen (FCFA)', 'number', 'Moyenne des 12 derniers mois : sert à vérifier le minimum légal', req=True),
            champ('indemnite', 'Indemnité de rupture amiable (FCFA)', 'number', 'Au moins l\'indemnité de licenciement (art. 128)', req=True),
            champ('indemnite_lettres', 'Montant en lettres', ph='un million deux cent mille francs CFA'),
            champ('assistant', 'Le salarié était assisté de', aide='Laissez vide s\'il n\'était pas assisté'),
            champ('autres', 'Autres points convenus (facultatif)', 'textarea', maxl=800)] + LIEU, 'skVerifRupture'),
        ('licenciement', 'doc-licenciement', 'Lettre de licenciement pour motif personnel', 2000, 'Pour l\'employeur : motif, date d\'effet et préavis (art. 149), rappel de la procédure préalable (art. 150 et 236) et, en cas de faute, contrôle du délai de deux mois (art. 235), avec une page de vérification avant envoi.', [
            champ('employeur', 'Employeur', req=True), champ('employeur_adresse', 'Adresse de l\'employeur'),
            champ('salarie', 'Salarié : prénom et nom', req=True), champ('salarie_adresse', 'Adresse du salarié'),
            champ('civilite', 'Formule d\'appel', opts=[('Madame, Monsieur,', 'Madame, Monsieur,'), ('Madame,', 'Madame,'), ('Monsieur,', 'Monsieur,')]),
            champ('date_explication', 'Date de la demande d\'explication écrite', 'date', 'Au moins l\'une des deux dates est obligatoire (art. 150 et 236)'),
            champ('date_entretien', 'Date de l\'entretien préalable', 'date'),
            champ('connaissance', 'Date à laquelle vous avez connu les faits', 'date', 'En cas de faute, pour vérifier le délai de deux mois (art. 235)'),
            champ('motifs', 'Motif du licenciement', 'textarea', 'Faits précis et datés : c\'est à vous de prouver la cause réelle et sérieuse (art. 137 et 148)', req=True, maxl=2500),
            champ('faute', 'Nature du motif', opts=[('', 'Motif personnel sans faute lourde'), ('lourde', 'Faute lourde : sans préavis ni indemnité de licenciement')]),
            champ('preavis', 'Préavis', opts=[('execute', 'Le salarié exécute son préavis'), ('dispense', 'Préavis non exécuté, payé')]),
            champ('preavis_duree', 'Durée du préavis', opts=PREAVIS),
            champ('effet', 'Date de fin du contrat', 'date', 'Fin du préavis, ou date de la notification en cas de faute lourde', req=True),
            champ('signataire', 'Signataire : nom et fonction', req=True)] + LIEU, ''),
        ('recu', 'doc-recu-fin-contrat', 'Reçu des sommes versées à la fin du contrat', 1000, 'Pour l\'employeur : le reçu signé par le salarié, preuve d\'un paiement en espèces (art. 205), sans mention « pour solde de tout compte », qui ne serait pas opposable au salarié (art. 204). Pour un paiement par Orange Money, Wave, virement ou chèque, gardez aussi l\'attestation de l\'opérateur ou de la banque, ou le chèque encaissé avec l\'avis de débit.', [
            champ('employeur', 'Employeur', req=True), champ('salarie', 'Salarié : prénom et nom', req=True),
            champ('fin', 'Date de fin du contrat', 'date'), champ('paiement', 'Date du paiement', 'date', req=True),
            champ('mode', 'Mode de paiement', opts=[('especes', 'Espèces'), ('om', 'Orange Money'), ('wave', 'Wave'), ('virement', 'Virement bancaire'), ('cheque', 'Chèque')]),
            champ('reference', 'Référence du paiement', aide='Pour un paiement électronique ou un chèque')]
            + [x for i, l in enumerate(['Salaire du dernier mois', 'Indemnité compensatrice de congés payés', 'Indemnité de licenciement', 'Indemnité compensatrice de préavis', ''])
               for x in (champ('lignes.%d.libelle' % i, 'Somme %d : nature' % (i + 1), val=l), champ('lignes.%d.montant' % i, 'Somme %d : montant (FCFA)' % (i + 1), 'number'))] + LIEU, ''),
    ]
    somm = '<div class="sk-sommaire">' + ''.join('<a href="#%s"><strong>%s</strong><span>%s</span><b class="sk-prix">%s</b></a>' % (a, E(t), E(d.split(' : ')[0]), f(p)) for a, _, t, p, d, _, _ in docs) + '</div>'
    corps0 = ''.join('<section class="sk-doc" id="%s"><h2>%s <span class="sk-prix">· %s</span></h2><p>%s</p>%s</section>' % (a, E(t), f(p), E(d), formulaire(pid, t, p, ch, 'Obtenir ma ' + t.split(' ')[0].lower() if t.startswith(('Lettre', 'Convention')) else 'Obtenir mon reçu', v)) for a, pid, t, p, d, ch, v in docs)
    corps = corps0 + encart('/cabinets/', 'Votre situation est plus complexe ?', 'Trouvez un consultant RH ou un juriste en droit du travail et contactez-le directement.')
    gratuit = ('<section class="sk-doc"><h2>Gratuit sur ce site et sur Yoon RH</h2><ul><li><a href="/outils/lettres-disciplinaires/">Lettres disciplinaires</a> : demande d\'explication, convocation, procès-verbal, mise en demeure, notification de sanction.</li>'
               '<li><a href="https://yoonrh.com/documents/contrat-travail/?src=ddts&amp;utm_source=droitdutravailsenegal&amp;utm_medium=site&amp;utm_campaign=yoon-modele&amp;utm_content=documents" rel="noopener">Contrat de travail</a> et <a href="https://yoonrh.com/documents/certificat-travail/?src=ddts&amp;utm_source=droitdutravailsenegal&amp;utm_medium=site&amp;utm_campaign=yoon-modele&amp;utm_content=documents" rel="noopener">certificat de travail</a> : modèles gratuits avec un compte Yoon RH.</li>'
               '<li><a href="/outils/calcul-indemnite-licenciement/">Calcul de l\'indemnité de licenciement</a>, avec un rapport PDF détaillé en option (1 500 F).</li></ul></section>')
    verif = ('<script>window.skVerifRupture=function(f){var v=function(n){return parseFloat(String(f.elements[n].value).replace(/\\s/g,"").replace(",","."))||0},a=f.elements.embauche.value,b=f.elements.effet.value;'
             'if(!a||!b||b<=a)return"La date de fin doit être postérieure à la date d\'entrée.";var d1=new Date(a),d2=new Date(b),an=d2.getFullYear()-d1.getFullYear(),mo=d2.getMonth()-d1.getMonth(),jo=d2.getDate()-d1.getDate();'
             'if(jo<0){mo--;jo+=new Date(d2.getFullYear(),d2.getMonth(),0).getDate()}if(mo<0){an--;mo+=12}var x=an+mo/12+jo/365,r=x,p=0,m=0;[[5,.25],[10,.3],[1000,.4]].forEach(function(t){var d=Math.max(0,Math.min(r,t[0]-p));m+=d*t[1];r-=d;p=t[0]});'
             'var pl=Math.round(m*v("salaire"));if(v("indemnite")+0.5<pl)return"L\'indemnité prévue ("+Math.round(v("indemnite")).toLocaleString("fr-FR")+" FCFA) est inférieure à l\'indemnité de licenciement minimale estimée : "+pl.toLocaleString("fr-FR")+" FCFA (art. 128, barème CCNI 2019). Augmentez-la.";return""}</script>')
    main = (bandeau('Documents à signer', 'Documents RH prêts à signer, conformes au Code du travail 2026',
                    'Démission, rupture amiable, licenciement, reçu de fin de contrat : remplissez le formulaire, le document est vérifié selon la loi n° 2026-18, puis téléchargé en PDF après paiement par Orange Money.',
                    [('etiquette-art', 'Code du travail 2026'), ('etiquette-ok', 'À partir de 500 F'), ('etiquette-ok', 'PDF prêt à imprimer')])
            + '<div class="conteneur page-simple">' + CSS_LOCAL + somm + MES_ACHATS + '<div class="prose">' + COMMENT + '</div>' + corps + gratuit + verif + '</div>')
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Documents RH prêts à signer", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Product", "name": t, "description": d, "offers": {"@type": "Offer", "price": str(p), "priceCurrency": "XOF", "availability": "https://schema.org/InStock", "url": "https://droitdutravailsenegal.com/documents/#" + a}}}
        for i, (a, _, t, p, d, _, _) in enumerate(docs)]}
    gabarit('dts', '/documents/', 'Documents RH prêts à signer : démission, rupture amiable, licenciement (Sénégal 2026)',
            'Lettre de démission, convention de rupture amiable, lettre de licenciement, reçu de fin de contrat : modèles conformes au Code du travail 2026, contrôlés et livrés en PDF dès 500 F.', main, ld)

# ------------------------------------------------------------------ cabinets (les trois sites)
SPEC = [('travail', 'Droit du travail, RH'), ('secu', 'Sécurité sociale'), ('fiscal', 'Fiscalité'), ('compta', 'Comptabilité'), ('paie', 'Paie'), ('formation', 'Formation')]
def cabinets(k, pref, fil_txt):
    coches = '<div class="champ champ-large"><span class="label">Spécialités *</span><div class="sk-coches">' + ''.join('<label><input type="checkbox" name="specialites" value="%s" data-liste="1"%s> %s</label>' % (v, ' checked' if v == pref else '', E(t)) for v, t in SPEC) + '</div></div>'
    choix = ('<div class="champ champ-large"><div class="sk-choix">'
             '<label><input type="radio" name="produit_choix" value="vitrine-3" data-titre="Vitrine cabinet, 3 mois" data-prix="25000" checked><span>3 mois · 25 000 F<small>Pour essayer</small></span></label>'
             '<label><input type="radio" name="produit_choix" value="vitrine-12" data-titre="Vitrine cabinet, 12 mois" data-prix="75000"><span>12 mois · 75 000 F<small>Trois mois offerts</small></span></label></div></div>')
    form = ('<form class="calc sk-form" data-achat="vitrine-3" data-titre="Vitrine cabinet" data-prix="25000" data-detail="Paiement unique par Orange Money. Votre fiche est relue puis mise en ligne sur les trois sites, en général sous 24 heures."><div class="calc-champs">'
            + champ('code_invitation', 'Code d\'invitation', aide='Facultatif. Avec un code, votre fiche est publiée tout de suite, sans paiement.', maxl=24, ph='PIONNIER6')
            + choix + champ('nom', 'Nom du cabinet', req=True, maxl=100) + champ('ville', 'Ville', req=True, maxl=60) + coches
            + champ('description', 'Présentation', 'textarea', '400 caractères au plus : ce que vous faites, pour qui', maxl=400)
            + champ('tel', 'Téléphone affiché', 'tel', req=True) + champ('whatsapp', 'Numéro WhatsApp', 'tel') + champ('email', 'E-mail', 'email') + champ('site', 'Site internet', 'url', ph='https://')
            + '</div><p class="sk-form-err sk-err" role="alert"></p><p><button class="bouton bouton-soleil" type="submit">Référencer mon cabinet</button></p></form>')
    main = (bandeau(fil_txt, 'Trouver un cabinet ou un consultant au Sénégal : droit du travail, sécurité sociale, fiscalité',
                    'Consultants RH, juristes, experts-comptables, gestionnaires de paie et formateurs référencés sur droitdutravailsenegal.com, securitesocialesenegal.com et impotssenegal.com. Contactez-les directement, sans intermédiaire.')
            + '<div class="conteneur page-simple">' + CSS_LOCAL + '<div class="sk-cabs" data-vitrines="%s"><p class="sk-vide">Chargement des cabinets…</p></div>' % pref
            + '<div class="prose"><p class="sk-note">Les cabinets présentés ont payé leur vitrine. Ce site ne les recommande pas et ne vérifie pas leurs compétences : renseignez-vous avant de vous engager. Le site ne perçoit aucune commission sur vos échanges avec eux.</p></div>'
            + '<section class="sk-doc" id="referencer"><h2>Référencer votre cabinet</h2><p>Votre fiche apparaît sur les trois sites, consultés chaque mois par des milliers de RH, de dirigeants et de salariés qui cherchent une réponse au nouveau Code du travail, au Code de la sécurité sociale ou au Code des impôts. Les visiteurs vous contactent directement, par téléphone ou par WhatsApp.</p>'
            + form + MES_ACHATS + '</section></div>')
    gabarit(k, '/cabinets/', 'Trouver un consultant ou un cabinet au Sénégal : RH, droit du travail, fiscalité',
            'Cabinets RH, juristes, experts-comptables et gestionnaires de paie au Sénégal : contactez-les directement. Référencez votre cabinet sur les trois sites.', main)

# ------------------------------------------------------------------ securitesocialesenegal.com/employe-de-maison/
def sss_maison():
    ch = [champ('employeur', 'Employeur : vos prénom et nom', req=True), champ('employeur_adresse', 'Votre adresse'), champ('employeur_tel', 'Votre téléphone', 'tel'),
          champ('salarie', 'Employé : prénom et nom', req=True), champ('salarie_naissance', 'Date de naissance de l\'employé', 'date'), champ('salarie_adresse', 'Adresse de l\'employé'),
          champ('emploi', 'Emploi', req=True, opts=[('Employé(e) de maison', 'Employé(e) de maison'), ('Cuisinier(ère)', 'Cuisinier(ère)'), ('Nourrice', 'Nourrice'), ('Gardien', 'Gardien'), ('Chauffeur', 'Chauffeur'), ('Jardinier', 'Jardinier')]),
          champ('embauche', 'Date d\'embauche', 'date', req=True), champ('salaire', 'Salaire mensuel brut (FCFA)', 'number', 'Au moins le salaire minimum en vigueur', req=True),
          champ('loge', 'L\'employé est logé', 'checkbox'), champ('nourri', 'L\'employé est nourri', 'checkbox'),
          champ('essai', 'Période d\'essai', opts=[('', 'Pas de période d\'essai'), ('8 jours', '8 jours'), ('1 mois', '1 mois')]),
          champ('horaires', 'Horaires', ph='Du lundi au samedi, de 8 h à 17 h'), champ('repos', 'Jour de repos', opts=[('dimanche', 'Dimanche'), ('samedi', 'Samedi'), ('vendredi', 'Vendredi'), ('', 'À convenir')]),
          champ('taches', 'Tâches principales', 'textarea', maxl=600, ph='Ménage, repas, linge, garde des enfants...'),
          champ('taux_at', 'Taux accidents du travail de la CSS', opts=[('1', '1 %'), ('3', '3 %'), ('5', '5 %')], aide='Il figure sur votre avis de la CSS')] + LIEU
    main = (bandeau('Employé de maison', 'Employé de maison : déclarer, cotiser et faire le contrat (Code 2026)',
                    'Ménagère, nounou, gardien, chauffeur : vous êtes employeur. Ce qu\'il faut faire auprès de l\'IPRES, de la CSS et de l\'IPM, et un dossier complet prêt à signer.',
                    [('etiquette-art', 'Code de la sécurité sociale 2026, art. 89 à 93, 215, 268, 320 et 324'), ('etiquette-ok', 'Dossier complet : 2 500 F')])
            + '<div class="conteneur page-simple">' + CSS_LOCAL + '<div class="prose">'
            + '<h2>Ce que dit le Code</h2><ul>'
              '<li><strong>Vous êtes employeur</strong> : tout employeur s\'immatricule auprès des institutions de prévoyance sociale (art. 89).</li>'
              '<li><strong>Deux mois pour affilier</strong> votre employé à l\'IPRES et à la CSS, à compter de son embauche (art. 90).</li>'
              '<li><strong>L\'assurance maladie est obligatoire</strong> quel que soit l\'effectif (art. 268). Sans IPM, vous payez vous-même ses frais médicaux et ceux de sa famille.</li>'
              '<li><strong>Un paiement par trimestre</strong> sous vingt salariés, dans les quinze premiers jours du trimestre, avec la déclaration nominative des salaires (art. 92 et 93).</li>'
              '<li><strong>Une retraite plus accessible</strong> : 60 mois d\'affiliation ou 500 points suffisent pour une carrière terminée comme employé de maison, au lieu de 120 mois ou 1 000 points (art. 215).</li>'
              '<li><strong>Les retards coûtent cher</strong> : 10 %% par mois de retard dans la limite de 50 %% par an (art. 320), et 1 %% par jour pour une déclaration manquante (art. 324).</li></ul>'
            + '<p><a class="lien-fleche" href="/outils/calcul-cotisations-sociales/">Calculer les cotisations gratuitement</a> · <a class="lien-fleche" href="/fiches/immatriculation-employeur-affiliation-salaries/">Immatriculation et affiliation</a></p></div>'
            + '<section class="sk-doc" id="dossier"><h2>Le dossier employé de maison <span class="sk-prix">· 2 500 F</span></h2>'
              '<p>Quatre documents remplis avec vos informations, en un PDF :</p><ol><li><strong>Le contrat de travail</strong> à durée indéterminée, à signer en deux exemplaires.</li><li><strong>Le calcul des cotisations</strong> sur le salaire indiqué : part employeur, part salarié, montant à verser chaque trimestre.</li><li><strong>Le calendrier des démarches</strong>, avec la date limite d\'affiliation de votre employé.</li><li><strong>Un modèle de bulletin de paie</strong> pour le premier mois.</li></ol>'
              '<p class="sk-note">Les employés de maison relèvent aussi de textes particuliers sur leurs conditions de travail (horaires, repos, préavis). Le dossier le signale : faites vérifier ces points par l\'inspection du travail de votre ressort.</p>'
            + formulaire('dossier-maison', 'Dossier employé de maison', 2500, ch, 'Obtenir mon dossier') + MES_ACHATS + '</section>'
            + '<div class="prose">' + COMMENT + '</div></div>')
    main = main.replace('%%', '%')
    ld = {"@context": "https://schema.org", "@type": "Product", "name": "Dossier employé de maison", "description": "Contrat de travail, calcul des cotisations IPRES et CSS, calendrier des démarches et modèle de bulletin de paie pour un employé de maison au Sénégal.",
          "offers": {"@type": "Offer", "price": "2500", "priceCurrency": "XOF", "availability": "https://schema.org/InStock", "url": "https://securitesocialesenegal.com/employe-de-maison/"}}
    gabarit('sss', '/employe-de-maison/', 'Employé de maison au Sénégal : IPRES, CSS, IPM et contrat (Code 2026)',
            'Employé de maison, nounou, gardien : affiliation à l\'IPRES et à la CSS dans les deux mois, IPM obligatoire, cotisations trimestrielles. Dossier complet prêt à signer pour 2 500 F.', main, ld, retirer=())

# ------------------------------------------------------------------ injections dans les pages existantes
def injecter(chemin, marque, avant, bloc, script_k=None):
    s = open(chemin, encoding='utf-8').read()
    s = re.sub(r'<!--sk:%s-->.*?<!--/sk:%s-->' % (marque, marque), '', s, flags=re.S)
    if avant not in s: raise SystemExit('Point d\'insertion introuvable : %s dans %s' % (avant[:40], chemin))
    s = s.replace(avant, '<!--sk:%s-->%s<!--/sk:%s-->' % (marque, bloc, marque) + avant, 1)
    if script_k:
        s = re.sub(r'<script src="/assets/achat\.js[^"]*"[^>]*></script>\n?', '', s)
        s = s.replace('</body>', SCRIPT(script_k) + '\n</body>', 1)
    open(chemin, 'w', encoding='utf-8').write(s)

def offre(produit, titre, prix, calc, texte, bouton):
    return ('<div class="sk-offre" data-rapport="%s" data-calc-form="%s" data-titre="%s" data-prix="%d" hidden><p>%s</p><button type="button">%s</button></div>') % (produit, calc, E(titre), prix, texte, E(bouton))

def pied_liens(k, liens):
    """Ajoute des liens dans la colonne « Outils » du pied de page de toutes les pages du site."""
    base = os.path.join(RACINE, SITES[k]['dir'])
    cible = '<li><a href="/outils/">Calculateurs</a></li>'
    ajout = ''.join('<li><a href="%s">%s</a></li>' % (u, E(t)) for u, t in liens)
    n = 0
    for d, _, fs in os.walk(base):
        if '/.git' in d or '/_outils' in d: continue
        for fn in fs:
            if not fn.endswith('.html'): continue
            p = os.path.join(d, fn); s = open(p, encoding='utf-8').read()
            s2 = re.sub(r'<!--sk:pied-->.*?<!--/sk:pied-->', '', s, flags=re.S)
            if cible in s2:
                s2 = s2.replace(cible, cible + '<!--sk:pied-->' + ajout + '<!--/sk:pied-->', 1)
            if s2 != s: open(p, 'w', encoding='utf-8').write(s2); n += 1
    return n

def encart(url, titre, texte):
    return '<aside class="sk-offre"><p><strong>%s</strong> %s</p><a class="bouton bouton-soleil" href="%s">Voir</a></aside>' % (E(titre), texte, url)

MENTION = ('<h2 id="achats">Achats sans compte</h2><p>Sur droitdutravailsenegal.com, securitesocialesenegal.com et impotssenegal.com, un achat (document, rapport, vitrine de cabinet, licence de groupe) enregistre votre numéro de téléphone, les informations saisies dans le formulaire, le numéro de commande, le montant, le numéro Orange Money qui a payé et la référence de la transaction. '
           'Les informations du formulaire servent uniquement à établir le document acheté et à vous permettre de le retélécharger. Pour un document ou un rapport, elles sont effacées six mois après la commande : le PDF ne peut plus être retéléchargé ensuite, la ligne de paiement restant au registre. Aucun numéro de pièce d\'identité n\'est demandé. Celles d\'une vitrine de cabinet sont publiées sur les trois sites après relecture. Ces données sont hébergées par Supabase dans l\'Union européenne (Paris) et ne sont ni vendues ni partagées. '
           'Pour en demander la suppression, écrivez-nous en indiquant votre numéro de commande ; la ligne de paiement reste au registre pour la comptabilité de l\'éditeur.</p>')
def mentions(k):
    p = os.path.join(RACINE, SITES[k]['dir'], 'mentions-legales', 'index.html')
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--sk:mentions-->.*?<!--/sk:mentions-->', '', s, flags=re.S)
    i = s.rfind('</div></div>', 0, s.find('</main>'))
    s = s[:i] + '<!--sk:mentions-->' + MENTION + '<!--/sk:mentions-->' + s[i:]
    open(p, 'w', encoding='utf-8').write(s)

def plan(k, chemins):
    p = os.path.join(RACINE, SITES[k]['dir'], 'sitemap.xml')
    s = open(p, encoding='utf-8').read()
    for c in chemins:
        u = 'https://%s%s' % (SITES[k]['dom'], c)
        if '<loc>%s</loc>' % u not in s:
            s = s.replace('</urlset>', '<url><loc>%s</loc><lastmod>2026-12-27</lastmod><priority>0.7</priority></url>\n</urlset>' % u, 1)
    open(p, 'w', encoding='utf-8').write(s)

IC_DOC = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>'
IC_PRO = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 21h18M5 21V7l7-4 7 4v14M9 21v-6h6v6"/></svg>'
def carte(url, titre, texte, prix, ic=IC_DOC):
    return '<a class="carte carte-outil" href="%s"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">%s</span></a>' % (url, ic, E(titre), E(texte), E(prix))
ACCUEIL = {
    'dts': ('Documents prêts à signer', 'Remplis avec vos informations, vérifiés selon le Code du travail 2026, en PDF après paiement par Orange Money.', '/documents/', 'Tous les documents', [
        carte('/documents/#demission', 'Lettre de démission', 'Préavis selon votre catégorie, ou départ sans préavis quand la loi le permet.', '500 F · Commander'),
        carte('/documents/#rupture-amiable', 'Convention de rupture amiable', 'Mentions de l\'article 127 et contrôle du minimum légal de l\'article 128.', '2 000 F · Commander'),
        carte('/documents/#licenciement', 'Lettre de licenciement', 'Motif, préavis et procédure préalable vérifiés avant l\'envoi ; en cas de faute, délai de deux mois.', '2 000 F · Commander'),
        carte('/documents/#recu', 'Reçu de fin de contrat', 'Le reçu signé du paiement en espèces (art. 205), sans « solde de tout compte ».', '1 000 F · Commander'),
        carte('/outils/calcul-indemnite-licenciement/', 'Rapport d\'indemnité en PDF', 'Le calcul gratuit, puis le rapport détaillé avec les articles cités.', '1 500 F · Calculer'),
        carte('/cabinets/', 'Trouver un cabinet', 'Cabinets RH, juristes et gestionnaires de paie à contacter directement.', 'Voir les cabinets', IC_PRO)]),
    'sss': ('Prêt à l\'emploi, pour pas cher', 'Remplis avec vos informations, vérifiés selon le Code de la sécurité sociale 2026, payés par Orange Money.', '/employe-de-maison/', 'Employé de maison', [
        carte('/employe-de-maison/', 'Dossier employé de maison', 'Contrat, cotisations IPRES et CSS, calendrier des démarches et bulletin de paie.', '2 500 F · Commander'),
        carte('/outils/droit-pension-retraite/', 'Rapport retraite IPRES', 'Vos dates, votre délai de stage et vos démarches, en PDF.', '2 000 F · Simuler'),
        carte('/cabinets/', 'Trouver un cabinet', 'Experts en sécurité sociale, paie et RH à contacter directement.', 'Voir les cabinets', IC_PRO)]),
    'impots': ('Pour aller plus loin', 'Des outils payants à petit prix, réglés par Orange Money.', '/sama-kaye/#groupements', 'Licence de groupe', [
        carte('/sama-kaye/#groupements', 'Sama Kaye pour un groupement', 'GIE, associations, coopératives : Sama Kaye Pro pour tous vos membres pendant un an.', 'Dès 150 000 F pour 25 membres'),
        carte('/cabinets/', 'Trouver un cabinet', 'Experts-comptables et conseils fiscaux à contacter directement.', 'Voir les cabinets', IC_PRO),
        carte('https://securitesocialesenegal.com/employe-de-maison/?utm_source=impotssenegal&amp;utm_medium=site&amp;utm_campaign=accueil', 'Employé de maison', 'Contrat, cotisations et démarches en un dossier prêt à signer.', '2 500 F · Voir')]),
}
NAV = {}  # les menus des en-têtes sont déjà pleins sur ordinateur : pas de lien ajouté
CONSULTANTS = ('<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Besoin d\'un consultant en droit du travail ?</h2>'
    '<p>Licenciement, rupture amiable, contrôle de l\'inspection, mise en conformité avec le Code 2026 : contactez directement un consultant RH, un juriste ou un cabinet référencé, sans intermédiaire.</p></div></div>'
    '<p><a class="bouton bouton-soleil" href="/cabinets/">Trouver un consultant</a> <a class="lien-fleche" href="/cabinets/#referencer">Vous êtes consultant ? Référencez votre cabinet <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></p></div></section>')
def accueil(k):
    p = os.path.join(RACINE, SITES[k]['dir'], 'index.html')
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--sk:accueil-->.*?<!--/sk:accueil-->', '', s, flags=re.S)
    titre, texte, url, lien, cartes = ACCUEIL[k]
    bloc = ('<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>%s</h2><p>%s</p></div><a class="lien-fleche" href="%s">%s <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div><div class="cartes cartes-3">%s</div></div></section>') % (E(titre), E(texte), url, E(lien), ''.join(cartes))
    i = s.find('Calculer en deux minutes')
    a = s.rfind('<section', 0, i)
    if i < 0 or a < 0: raise SystemExit('ancre accueil introuvable : ' + k)
    if k == 'dts': bloc = CONSULTANTS + bloc
    s = s[:a] + '<!--sk:accueil-->' + bloc + '<!--/sk:accueil-->' + s[a:]
    open(p, 'w', encoding='utf-8').write(s)

def menu(k):
    base = os.path.join(RACINE, SITES[k]['dir'])
    if k not in NAV:
        n = 0
        for d, _, fs in os.walk(base):
            if '/.git' in d or '/_' in d: continue
            for fn in fs:
                if fn.endswith('.html'):
                    p = os.path.join(d, fn); x = open(p, encoding='utf-8').read(); y = re.sub(r'<!--sk:nav-->.*?<!--/sk:nav-->', '', x, flags=re.S)
                    if y != x: open(p, 'w', encoding='utf-8').write(y); n += 1
        return -n
    u, t = NAV[k]; base = os.path.join(RACINE, SITES[k]['dir']); n = 0
    cible = '<a href="/outils/">Calculateurs</a>'
    for d, _, fs in os.walk(base):
        if '/.git' in d or '/_' in d: continue
        for fn in fs:
            if not fn.endswith('.html'): continue
            p = os.path.join(d, fn); s = open(p, encoding='utf-8').read()
            s2 = re.sub(r'<!--sk:nav-->.*?<!--/sk:nav-->', '', s, flags=re.S)
            j = s2.find('<nav id="nav"')
            if j >= 0:
                k2 = s2.find(cible, j)
                if 0 <= k2 < s2.find('</nav>', j):
                    k2 += len(cible); s2 = s2[:k2] + '<!--sk:nav--><a href="%s">%s</a><!--/sk:nav-->' % (u, E(t)) + s2[k2:]
            if s2 != s: open(p, 'w', encoding='utf-8').write(s2); n += 1
    return n

def tout():
    src = os.path.join(RACINE, 'achat', 'achat.js')
    if os.path.exists(src):
        for k in SITES: shutil.copy(src, os.path.join(RACINE, SITES[k]['dir'], 'assets', 'achat.js'))
    # droit du travail
    dts_documents(); cabinets('dts', 'travail', 'Cabinets')
    D = os.path.join(RACINE, 'droitdutravailsenegal')
    s = open(D + '/outils/calcul-indemnite-licenciement/index.html', encoding='utf-8').read()
    s = re.sub(r'<!--sk:rapport-->.*?<!--/sk:rapport-->', '', s, flags=re.S)
    s = s.replace('</div></div></form>', '</div></div></form><!--sk:rapport-->' + offre('rapport-indemnite', 'Rapport d\'indemnité de licenciement', 1500, 'licenciement',
        '<strong>Recevez ce calcul en PDF</strong> avec le détail, ce qui s\'ajoute (préavis, congés, certificat), les points à vérifier et les articles cités. <span class="sk-prix">1 500 F</span> par Orange Money.', 'Recevoir le rapport') + '<!--/sk:rapport-->', 1)
    s = re.sub(r'<script src="/assets/achat\.js[^"]*"[^>]*></script>\n?', '', s).replace('</body>', SCRIPT('dts') + '\n</body>', 1)
    open(D + '/outils/calcul-indemnite-licenciement/index.html', 'w', encoding='utf-8').write(s)
    for fiche, ancre, titre in [('rupture-amiable-convention', 'rupture-amiable', 'Convention de rupture amiable prête à signer :'),
                                ('licenciement-motif-personnel', 'licenciement', 'Lettre de licenciement prête à envoyer :'),
                                ('demission-regles', 'demission', 'Lettre de démission prête à remettre :'),
                                ('solde-de-tout-compte', 'recu', 'Reçu de fin de contrat (art. 205) :')]:
        texte = ('rempli avec vos informations, vérifié selon le Code 2026, en PDF. Pour un paiement en espèces ; pour Orange Money, Wave, un virement ou un chèque, gardez aussi la preuve de l\'opérateur ou de la banque.'
                 if ancre == 'recu' else 'remplie avec vos informations, vérifiée selon le Code 2026, en PDF.')
        injecter(D + '/fiches/%s/index.html' % fiche, 'doc', '<a class="yoon-bande"', encart('/documents/#' + ancre, titre, texte), 'dts')
    print('pied dts', pied_liens('dts', [('/documents/', 'Documents à signer'), ('/cabinets/', 'Trouver un cabinet')]))
    # sécurité sociale
    sss_maison(); cabinets('sss', 'secu', 'Cabinets')
    S = os.path.join(RACINE, 'securitesocialesenegal')
    p = S + '/outils/droit-pension-retraite/index.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--sk:rapport-->.*?<!--/sk:rapport-->', '', s, flags=re.S)
    s = s.replace('</div></div></form>', '</div></div></form><!--sk:rapport-->' + offre('rapport-retraite', 'Rapport retraite IPRES', 2000, 'retraite',
        '<strong>Recevez ce résultat en PDF</strong> avec vos dates, votre délai de stage, les démarches et les pièces à préparer, et ce qu\'il faut savoir si vous vivez hors du Sénégal. <span class="sk-prix">2 000 F</span> par Orange Money.', 'Recevoir le rapport') + '<!--/sk:rapport-->', 1)
    s = re.sub(r'<script src="/assets/achat\.js[^"]*"[^>]*></script>\n?', '', s).replace('</body>', SCRIPT('sss') + '\n</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    for fiche in ['immatriculation-employeur-affiliation-salaries', 'taux-cotisations-sociales-ipres-css-ipm']:
        fp = S + '/fiches/%s/index.html' % fiche
        s = open(fp, encoding='utf-8').read()
        if '<a class="yoon-bande"' in s:
            injecter(fp, 'doc', '<a class="yoon-bande"', encart('/employe-de-maison/', 'Vous employez une personne chez vous ?', 'Contrat, cotisations, calendrier et bulletin de paie en un dossier, 2 500 F.'), 'sss')
    print('pied sss', pied_liens('sss', [('/employe-de-maison/', 'Employé de maison'), ('/cabinets/', 'Trouver un cabinet')]))
    mentions('dts'); mentions('sss')
    injecter(D + '/outils/index.html', 'docs', '<div class="cartes cartes-3">', encart('/documents/', 'Documents prêts à signer :', 'démission, rupture amiable, licenciement, reçu de fin de contrat, remplis et vérifiés selon le Code 2026, dès 500 F.'), 'dts')
    injecter(S + '/outils/index.html', 'docs', '<div class="cartes">', encart('/employe-de-maison/', 'Vous employez une personne chez vous ?', 'Contrat, cotisations, calendrier des démarches et bulletin de paie en un dossier, 2 500 F.'), 'sss')
    # impôts : la page Sama Kaye et les mentions sont produites par _outils/build.py ; ici, la page Cabinets et le pied
    cabinets('impots', 'fiscal', 'Cabinets')
    plan('dts', ['/documents/', '/cabinets/']); plan('sss', ['/employe-de-maison/', '/cabinets/']); plan('impots', ['/cabinets/'])
    for k in SITES: accueil(k); print('menu', k, menu(k))
    print('pied impots', pied_liens('impots', [('/cabinets/', 'Trouver un cabinet')]))

if __name__ == '__main__':
    tout()
