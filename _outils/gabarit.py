# -*- coding: utf-8 -*-
"""Gabarits communs de impotssenegal.com (même famille que droitdutravailsenegal.com)."""
import html, json, os, re, urllib.parse

DOMAINE = "https://impotssenegal.com"
WA_GROUPE = "https://chat.whatsapp.com/ELXidrSUxG1DkA7SbmtqsB"
NOM = "Impôts Sénégal"
SOUS = "Le nouveau CGI expliqué"
MAJ = "28 décembre 2026"
MAJ_ISO = "2026-12-28"
SORTIE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "2026-12-27b"
SRC = "impotssenegal"

def e(s):
    return html.escape(s, quote=True)

ICONES = {
    "calc": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h8"/></svg>',
    "eclair": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    "fleche": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "chapeau": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg>',
    "cal": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    "livre": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6a3 3 0 0 1 3 3v14a2 2 0 0 0-2-2H4z"/><path d="M20 4h-6a3 3 0 0 0-3 3v14a2 2 0 0 1 2-2h7z"/></svg>',
    "alerte": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/></svg>',
    "ok": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>',
    "cloche": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/></svg>',
    "wa": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 0 1-13.5 7.8L3 21l1.2-4.5A9 9 0 1 1 21 12z"/></svg>',
    "question": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/></svg>',
    "partage": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "ecran": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="M7 9h6M7 12h10"/></svg>',
    "bouclier": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    "blesse": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/><rect x="3" y="3" width="18" height="18" rx="4"/></svg>',
    "famille": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2"/><path d="M2 21a6 6 0 0 1 12 0M14 21a4 4 0 0 1 8 0"/></svg>',
    "retraite": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
    "sante": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/></svg>',
    "balance": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/></svg>',
    "argent": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 12h.01M18 12h.01"/></svg>',
    "loupe": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>',
}

YOON_LOGO = '<svg class="yoon-logo" viewBox="0 0 512 512" aria-hidden="true"><rect width="512" height="512" rx="112" fill="#0B4A2C"/><path d="M150 120 L256 268 L362 120" fill="none" stroke="#FDEF42" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/><path d="M256 268 V400" fill="none" stroke="#FFFFFF" stroke-width="54" stroke-linecap="round"/><circle cx="256" cy="400" r="14" fill="#E31B23"/></svg>'


def utm(url, campagne, page, medium="site"):
    sep = "&" if "?" in url else "?"
    extra = "src=imp&" if ("yoonrh.com" in url) else ""
    return url + sep + extra + "utm_source=" + SRC + "&utm_medium=" + medium + "&utm_campaign=" + campagne + "&utm_content=" + urllib.parse.quote(page.strip("/") or "accueil", safe="/-")


def a_ext(url, campagne, page, texte, cls=None):
    c = ' class="%s"' % cls if cls else ""
    return '<a%s href="%s" rel="noopener">%s</a>' % (c, e(utm(url, campagne, page)), texte)


def head(titre, desc, chemin, og="og.png", jsonld=None, type_og="website", index=True):
    url = DOMAINE + chemin
    lignes = [
        "<!doctype html>", '<html lang="fr-SN">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        "<title>%s</title>" % e(titre),
        '<meta name="description" content="%s">' % e(desc),
        '<link rel="canonical" href="%s">' % e(url),
        '<meta name="robots" content="%s">' % ("index, follow, max-image-preview:large" if index else "noindex, follow"),
        '<meta property="og:type" content="%s">' % type_og,
        '<meta property="og:locale" content="fr_SN">',
        '<meta property="og:site_name" content="%s">' % NOM,
        '<meta property="og:title" content="%s">' % e(titre),
        '<meta property="og:description" content="%s">' % e(desc),
        '<meta property="og:url" content="%s">' % e(url),
        '<meta property="og:image" content="%s/%s">' % (DOMAINE, og),
        '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#4A1220">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">',
        '<link rel="stylesheet" href="/assets/style.css?v=%s">' % V,
    ]
    for j in (jsonld or []):
        lignes.append('<script type="application/ld+json">%s</script>' % json.dumps(j, ensure_ascii=False))
    lignes.append("</head>")
    return "\n".join(lignes)


ICONES.update({
    "maison": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
    "boutique": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9l2-5h14l2 5"/><path d="M4 9v11h16V9"/><path d="M3 9h18M9 20v-6h6v6"/></svg>',
    "facture": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h12v20l-3-2-3 2-3-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/></svg>',
    "nouveau": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l2.4 6.9H22l-6 4.4 2.3 7L12 16l-6.3 4.3 2.3-7-6-4.4h7.6z"/></svg>',
    "employeur": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/></svg>',
})

NAV = [
    ("/fiches/", "Fiches"),
    ("/nouveau-code-general-des-impots-2026/", "Nouveau CGI"),
    ("/outils/", "Calculateurs"),
    ("/quiz/", "Quiz"),
    ("/chiffres-cles-cgi/", "Chiffres clés"),
    ("/annuaire-centres-des-impots/", "Annuaire"),
]


def entete(chemin):
    nav = "".join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if chemin.startswith(u) else "", t) for u, t in NAV)
    nav += '<a class="nav-yoon" href="%s" rel="noopener">Logiciel RH <span class="gratuit">30 j offerts</span></a>' % e(utm("https://yoonrh.com/", "menu", chemin))
    nav += '<a class="nav-studio" href="%s" rel="noopener">Droit du travail <span class="nouveau">Site frère</span></a>' % e(utm("https://droitdutravailsenegal.com/", "menu", chemin))
    nav += '<a class="btn-kj" href="%s" rel="noopener">%s Formations Keur Jàng</a>' % (e(utm("https://keur-jang.com/", "menu", chemin)), ICONES["chapeau"])
    return (
        '<a class="saut" href="#contenu">Aller au contenu</a>\n'
        '<div class="annonce"><div class="conteneur"><span>Nouveau Code général des impôts : rejeté en commission, le projet a été renvoyé en commission le 28 décembre 2026 pour un nouvel examen. Il n\'est pas en vigueur.</span>'
        '<a class="annonce-yoon" href="/nouveau-code-general-des-impots-2026/">Ce que prévoit le texte, mesure par mesure</a></div></div>\n'
        '<header class="entete"><div class="conteneur">\n'
        '<a class="marque" href="/"><span class="marque-signe" aria-hidden="true">F</span><span>%s<small>%s</small></span></a>\n'
        '<nav id="nav" class="nav" aria-label="Navigation principale">%s</nav>\n'
        '<a class="btn-kj" href="%s" rel="noopener">%s Formations</a>\n'
        '<button class="btn-menu" aria-expanded="false" aria-controls="nav">Menu</button>\n'
        "</div></header>" % (NOM, SOUS, nav, e(utm("https://keur-jang.com/", "entete", chemin)), ICONES["chapeau"])
    )


THEMES = [
    ("reforme-2026", "Le nouveau CGI 2026", "nouveau", "Ce que prévoit le projet de loi n° 45/2026, pour qui, avec ses articles, et ce qui s'applique en attendant."),
    ("particuliers-et-salaries", "Particuliers et salariés", "famille", "Impôt sur le revenu, retenue sur salaire, loyers perçus, timbre, transferts d'argent, véhicules."),
    ("employeurs", "Employeurs", "employeur", "Retenue à la source sur les salaires, contribution forfaitaire de 3 %, retenues sur prestataires et loyers."),
    ("petites-entreprises-et-independants", "Petites entreprises et indépendants", "boutique", "Contribution globale unique, choix du régime, déclaration d'existence, professions libérales."),
    ("entreprises-et-tva", "Entreprises et TVA", "facture", "Impôt sur les sociétés, minimum forfaitaire, acomptes, TVA, facture électronique, avantages à l'investissement."),
    ("immobilier-et-patrimoine", "Immobilier et patrimoine", "maison", "Achat et vente d'un bien, succession, donation, impôt foncier, plus-value immobilière."),
    ("controle-et-recours", "Contrôle, pénalités et recours", "balance", "Vérification de comptabilité, délais de réponse, intérêts de retard, pénalités, recours et remise gracieuse."),
]
THEME_NOM = {t[0]: t[1] for t in THEMES}


def pied(chemin):
    themes = "".join('<li><a href="/themes/%s/">%s</a></li>' % (s, n) for s, n, _, _ in THEMES)
    return (
        '<footer class="pied"><div class="conteneur">\n'
        '<div><a class="marque" href="/"><span class="marque-signe" aria-hidden="true">F</span><span>%s<small>%s</small></span></a>\n'
        "<p>Information fiscale gratuite sur le Sénégal : le Code général des impôts en vigueur et le projet de nouveau CGI, publiée par <a href=\"/qui-sommes-nous/\">Aurélien Mizeret</a>. Pour un cas précis, adressez-vous à votre centre des services fiscaux, à un expert-comptable ou à un conseil fiscal.</p>\n"
        '<div class="pied-actions"><a class="bouton bouton-wa" href="' + WA_GROUPE + '" rel="noopener" target="_blank">%s Groupe WhatsApp des alertes</a><a class="bouton bouton-soleil" href="/poser-une-question/">%s Poser une question</a></div></div>\n'
        "<div><h2>Thèmes</h2><ul>%s</ul></div>\n"
        '<div><h2>Outils</h2><ul><li><a href="/sama-kaye/">Sama Kaye, carnet de caisse</a></li><li><a href="/outils/">Calculateurs</a></li><!--sk:pied--><li><a href="/cabinets/">Trouver un cabinet</a></li><!--/sk:pied--><li><a href="/quiz/">Quiz</a></li><li><a href="/nouveau-code-general-des-impots-2026/">Nouveau CGI 2026</a></li><li><a href="/suivi-du-projet-de-loi/">Suivi du projet de loi</a></li><li><a href="/chiffres-cles-cgi/">Chiffres clés du CGI en vigueur</a></li><li><a href="/code-general-des-impots/">Le CGI article par article</a></li><li><a href="/modeles-de-lettres/">Modèles de lettres</a></li><li><a href="/jeu-droit-ou-mythe/">Jeu « Droit ou mythe ? »</a></li><li><a href="/veille-fiscale/">Veille fiscale</a></li><li><a href="/annuaire-centres-des-impots/">Annuaire des centres des impôts</a></li><li><a href="/fiches/">Toutes les fiches</a></li></ul></div>\n'
        "<div><h2>La même équipe</h2><ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li><a href=\"/qui-sommes-nous/\">Qui sommes-nous</a></li><li><a href=\"/methode-et-sources/\">Méthode et sources</a></li><li><a href=\"/mises-a-jour/\">Mises à jour</a></li><li><a href=\"/mentions-legales/\">Mentions légales</a></li></ul></div>\n"
        '</div><div class="pied-bas"><div class="conteneur">Éditeur et directeur de la publication : Aurélien Mizeret, consultant et formateur (Tournai, Belgique), avec un relais à Dakar. Contact : <a href="mailto:hello@aurelienmizeret.com">hello@aurelienmizeret.com</a>. Dernière mise à jour : %s. Mesure d\'audience Google Analytics, uniquement avec votre accord. <a href="#" data-cookies>Gérer les cookies</a>. Site indépendant : il n\'est ni la DGID, ni le ministère des Finances.</div></div></footer>\n'
        '<div class="barre-mobile"><a class="bouton bouton-soleil" href="/outils/">%s Calculateurs</a></div>\n'
        '<script src="/assets/index.js?v=%s" defer></script>\n'
        '<script src="/assets/app.js?v=%s" defer></script>\n'
        '<script src="/assets/affiliation.js?v=%s" defer></script>\n'
        '<script src="/assets/galaxie.js?v=2026-12-23b" data-site="impots" defer></script>\n'
        '<script src="/assets/mesure.js?v=2026-12-24b" defer></script>\n'
        '<script src="/assets/carnet.js?v=2026-12-27b" defer></script>\n'
        "</body>\n</html>\n"
    ) % (
        NOM, SOUS, ICONES["cloche"], ICONES["question"], themes,
        a_ext("https://droitdutravailsenegal.com/", "pied", chemin, "Droit du travail Sénégal"),
        a_ext("https://securitesocialesenegal.com/", "pied", chemin, "Sécurité sociale Sénégal"),
        a_ext("https://yoonrh.com/", "pied", chemin, "Yoon RH, logiciel RH"),
        a_ext("https://keur-jang.com/", "pied", chemin, "Formations Keur Jàng"),
        a_ext("https://keur-jang.com/studio/", "pied", chemin, "Keur Jàng Studio RH"),
        MAJ, ICONES["calc"], V, V, V,
    )


def bandeau(fil, h1, etiquettes="", chapo=""):
    f = '<a href="/">Accueil</a>'
    for u, t in fil[:-1]:
        f += ' › <a href="%s">%s</a>' % (u, t)
    f += ' › <span aria-current="page">%s</span>' % fil[-1][1]
    return '<section class="bandeau"><div class="conteneur"><nav class="fil" aria-label="Fil d\'Ariane">%s</nav><h1>%s</h1>%s%s</div></section>' % (
        f, h1, ('<div class="etiquettes">%s</div>' % etiquettes) if etiquettes else "", ('<p class="chapo">%s</p>' % chapo) if chapo else "")


def etiquette(texte, genre=""):
    ic = {"ok": ICONES["ok"] + " ", "attente": ICONES["alerte"] + " ", "art": "", "cal": ICONES["cal"] + " ", "livre": ICONES["livre"] + " "}.get(genre, "")
    cls = {"ok": " etiquette-ok", "attente": " etiquette-attente", "art": " etiquette-art"}.get(genre, "")
    return '<span class="etiquette%s">%s%s</span>' % (cls, ic, texte)


KAYE_LOGO = '<svg class="kaye-logo" viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="12" fill="#F5B800"/><g fill="none" stroke="#4A1220" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M24 15.5c-2.2-1.9-5.5-2.9-10-2.9v20.8c4.5 0 7.8 1 10 2.9 2.2-1.9 5.5-2.9 10-2.9V12.6c-4.5 0-7.8 1-10 2.9Z"/><path d="M24 15.5v20.8"/></g></svg>'
KAYE_URL = "/carnet/"


def kaye_lien(chemin, emplacement):
    return "%s?src=%s-%s" % (KAYE_URL, emplacement, (chemin.strip("/").split("/")[-1] or "accueil")[:40])


def kaye_aside(chemin, titre="Votre caisse dans votre téléphone, et votre CGU déjà calculée."):
    return (
        '<aside class="kaye" aria-label="Sama Kaye, carnet de caisse"><div class="kaye-texte"><p class="kaye-sur">%sSama Kaye · carnet de caisse gratuit, en français et en wolof</p>'
        '<p class="kaye-titre">%s</p>'
        "<p class=\"kaye-sous\">Notez l'argent qui entre et qui sort, gardez la photo de vos tickets, faites une facture conforme en une minute. Sama Kaye calcule votre contribution globale unique et vous rappelle les dates.</p>"
        '<ul class="kaye-points"><li>Fonctionne sans connexion, sur tous les téléphones</li><li>Registres de l\'article 147 tenus pour vous</li><li>Factures avec NINEA, sans TVA à la CGU (art. 447 et 448)</li></ul>'
        '<div class="kaye-actions"><a class="kaye-btn" href="%s">Ouvrir mon carnet %s</a><span class="kaye-mention">Gratuit, sans inscription pour commencer · <a href="/sama-kaye/">Comment ça marche</a></span></div></div>'
        '<div class="kaye-tel" aria-hidden="true"><div class="kaye-ecran"><span class="kaye-l">En caisse</span><b>247 500 F</b><span class="kaye-m"><i>Entré ce mois</i><i>Sorti ce mois</i></span><span class="kaye-m kaye-n"><i>+ 380 000 F</i><i>− 132 500 F</i></span>'
        '<span class="kaye-row"><i>Facture n° 12</i><em class="plus">+ 95 000 F</em></span><span class="kaye-row"><i>Marchandise</i><em>− 35 000 F</em></span><span class="kaye-row"><i>Transport</i><em>− 2 000 F</em></span>'
        '<span class="kaye-cgu">À mettre de côté pour la CGU <b>19 000 F</b></span></div><span class="kaye-ex">Exemple</span></div></aside>'
    ) % (KAYE_LOGO, titre, e(kaye_lien(chemin, "bloc")), ICONES["fleche"])


def kaye_cote(chemin):
    return '<div class="kaye-cote"><p class="kaye-sur">%sSama Kaye</p><strong>Votre carnet de caisse, votre CGU et vos factures sur le téléphone</strong><p class="kaye-cote-prix">Gratuit, en français et en wolof</p><a class="kaye-btn" href="%s">Ouvrir le carnet %s</a></div>' % (KAYE_LOGO, e(kaye_lien(chemin, "cote")), ICONES["fleche"])


def yoon_aside(chemin):
    return (
        '<aside class="yoon" id="yoon-rh" aria-label="Yoon RH"><div class="yoon-texte"><p class="yoon-sur">%sYoon RH · SIRH à IA intégrée, pensé pour le Sénégal</p>'
        "<p class=\"yoon-titre\">Vos salariés, leurs contrats et leurs dates, au même endroit.</p>"
        "<p class=\"yoon-sous\">Retenue sur salaire, contribution forfaitaire et, si le projet de nouveau CGI est adopté, l'allègement prévu pour les 30 ans au plus : tout part d'un registre du personnel exact. Yoon RH le tient à jour.</p>"
        "<ul class=\"yoon-points\"><li>Xam xam, l'IA de Yoon RH, rédige annonce, grille d'entretien et onboarding à partir d'une phrase</li><li>Contrat et date d'embauche dans chaque dossier</li><li>Absences et congés validés, soldes à jour</li><li>Registre du personnel tenu à l'écran</li></ul>"
        '<div class="yoon-actions"><a class="yoon-btn" href="%s" rel="noopener">Essayer 30 jours gratuitement %s</a><a class="yoon-lien" href="%s" rel="noopener">Faire le diagnostic de conformité gratuit %s</a></div>'
        "<p class=\"yoon-mention\">Essai complet de 30 jours, sans carte ni engagement. Ensuite, gratuit jusqu'à 5 salariés, ou offre complète à 1 500 FCFA par salarié et par mois (15 000 FCFA minimum), Xam xam compris.</p></div></aside>"
    ) % (YOON_LOGO, e(utm("https://yoonrh.com/gestion?espace=reel", "yoon-contenu", chemin)), ICONES["fleche"], e(utm("https://yoonrh.com/diagnostic", "yoon-outil", chemin)), ICONES["fleche"])


def yoon_bande(chemin, titre="Employeur : un registre du personnel exact avant chaque déclaration"):
    return '<a class="yoon-bande" href="#yoon-rh">%s<span><b>%s</b>Yoon RH, le SIRH à IA intégrée, garde à jour embauches, contrats, absences et sorties. Essai complet de 30 jours, sans carte.</span></a>' % (YOON_LOGO, titre)


def studio_aside(chemin):
    return (
        '<aside class="studio" aria-label="Keur Jàng Studio"><div class="studio-texte"><p class="studio-sur">%s Keur Jàng Studio · pour les RH et les directions</p>'
        "<p class=\"studio-titre\">Présentez la réforme à votre direction en dix slides.</p>"
        "<p class=\"studio-sous\">Vos chiffres de masse salariale et de charges transformés en présentation claire pour le CODIR, une idée forte par slide.</p>"
        '<a class="studio-carte-lien" href="%s" rel="noopener">Voir toute la carte du Studio %s</a></div>'
        '<div class="studio-offre"><span class="studio-offre-nom">Présentation CODIR ou bilan social</span><span class="studio-offre-prix">120 000 FCFA</span><span class="studio-offre-delai">5 jours ouvrés · devis sous 48 h</span><a class="studio-btn" href="%s" rel="noopener">Commander %s</a></div></aside>'
    ) % (ICONES["ecran"], e(utm("https://keur-jang.com/studio/", "carte", chemin)), ICONES["fleche"], e(utm("https://keur-jang.com/studio/?offre=codir", "contenu", chemin)), ICONES["fleche"])


def kj_aside(chemin):
    return (
        '<aside class="kj" aria-label="Formations Keur Jàng"><div class="rond">%s</div>'
        "<div><p class=\"kj-sur\">Keur Jàng, formations à distance</p><p class=\"kj-titre\">Faites monter vos équipes en compétence</p><p class=\"kj-sous\">Codes 2026 pour les managers, certification pour les RH, formations courtes en IA, management et prise de parole, en FCFA.</p></div>"
        '<a class="bouton bouton-sombre" href="%s" rel="noopener">Voir les formations %s</a></aside>'
    ) % (ICONES["chapeau"], e(utm("https://keur-jang.com/", "contenu", chemin)), ICONES["fleche"])


def alertes(depuis, titre="Le nouveau CGI est à l'Assemblée : soyez prévenu du vote."):
    return (
        '<aside class="alertes" aria-label="Alertes et questions"><div><p class="alertes-sur">%s Restez à jour</p><p class="alertes-titre">%s</p>'
        "<p class=\"alertes-sous\">Vote, promulgation, Journal officiel : chaque étape changera ce site. Rejoignez le groupe WhatsApp des alertes ou inscrivez-vous. Une question que ce site ne traite pas ? Posez-la : les plus fréquentes deviennent de nouvelles fiches.</p></div>"
        '<div class="alertes-actions"><a class="bouton bouton-wa" href="%s" rel="noopener" target="_blank">%s Rejoindre le groupe WhatsApp</a><a class="bouton bouton-clair" href="/suivi-du-projet-de-loi/#alertes">%s Alertes par e-mail</a><a class="bouton bouton-clair" href="/poser-une-question/?depuis=%s">%s Poser une question</a></div></aside>'
    ) % (ICONES["cloche"], titre, WA_GROUPE, ICONES["wa"], ICONES["cloche"], e(depuis), ICONES["question"])


def partage(titre, chemin, depuis):
    txt = urllib.parse.quote(titre + " " + DOMAINE + chemin, safe="")
    return '<div class="partage"><a class="bouton bouton-wa" href="https://wa.me/?text=%s" rel="noopener">%s Partager sur WhatsApp</a><a class="bouton bouton-clair" href="/poser-une-question/?depuis=%s">%s Poser une question</a></div>' % (txt, ICONES["partage"], e(depuis), ICONES["question"])


def avertissement():
    return "<p class=\"avertissement\">Information fiscale générale, à jour au %s. Elle ne remplace ni la réponse de l'administration fiscale ni l'analyse d'un expert-comptable ou d'un conseil fiscal sur votre situation. <a href=\"/methode-et-sources/\">Notre méthode de vérification</a>.</p>" % MAJ


def ecrire(chemin, contenu):
    dossier = os.path.join(SORTIE, chemin.strip("/"))
    os.makedirs(dossier, exist_ok=True)
    with open(os.path.join(dossier, "index.html"), "w", encoding="utf-8") as f:
        f.write(contenu)


def page(chemin, titre, desc, main, og="og.png", jsonld=None, type_og="website", index=True):
    contenu = head(titre, desc, chemin, og, jsonld, type_og, index) + "\n<body>\n" + entete(chemin) + '\n<main id="contenu">\n' + main + "\n</main>\n" + pied(chemin)
    ecrire(chemin, contenu)


ORG = {"@type": "Organization", "name": NOM, "url": DOMAINE}


def fil_jsonld(fil):
    items = [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOMAINE + "/"}]
    for i, (u, t) in enumerate(fil, start=2):
        items.append({"@type": "ListItem", "position": i, "name": re.sub("<[^>]+>", "", t), "item": DOMAINE + u})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
