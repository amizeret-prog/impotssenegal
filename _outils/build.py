# -*- coding: utf-8 -*-
"""Construit impotssenegal.com."""
import json, os, re, html as H
from gabarit import *  # noqa
import fiches_a, fiches_b
from sources_def import STATUT_SRC
from outils_quiz import OUTILS, QUIZ

FICHES = fiches_a.FICHES + fiches_b.FICHES
PAR_SLUG = {f["slug"]: f for f in FICHES}
OUTIL_SLUG = {o["slug"]: o for o in OUTILS}
INDEX, SITEMAP = [], []


def plain(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def mots(s):
    return len(plain(s).split())


def sm(chemin, prio="0.7"):
    SITEMAP.append((chemin, prio))


# ----------------------------------------------------------------- chiffres clés du CGI en vigueur
# (article, groupe, objet, règle, fiche)
REPERES = [
 (52, "Impôt sur le revenu", "Seuil d'exonération", "Revenu net imposable jusqu'à 630 000 FCFA : exonéré", "impot-sur-le-revenu-bareme-parts"),
 (173, "Impôt sur le revenu", "Barème", "0 %, 20 %, 30 %, 35 %, 37 %, 40 % puis 43 % au-delà de 50 millions", "impot-sur-le-revenu-bareme-parts"),
 (174, "Impôt sur le revenu", "Parts et réduction pour charges de famille", "De 10 % (1,5 part) à 45 % (5 parts), avec minimum et maximum ; 5 parts au plus", "impot-sur-le-revenu-bareme-parts"),
 (168, "Impôt sur le revenu", "Abattement sur salaires", "30 %, plafonné à 900 000 FCFA par an", "salaire-retenue-a-la-source-abattement-30"),
 (164, "Impôt sur le revenu", "Abattement sur pensions", "40 %, au moins 1 800 000 FCFA", "salaire-retenue-a-la-source-abattement-30"),
 (185, "Impôt sur le revenu", "Reversement des retenues sur salaires", "Dans les 15 premiers jours du mois suivant", "salaire-retenue-a-la-source-abattement-30"),
 (68, "Revenus fonciers", "Déduction forfaitaire", "30 % des loyers bruts", "revenus-fonciers-loyers-cgf"),
 (75, "Revenus fonciers", "Contribution globale foncière", "Loyers bruts annuels jusqu'à 30 millions ; minimum 30 000 FCFA (art. 78)", "revenus-fonciers-loyers-cgf"),
 (201, "Retenues à la source", "Retenue sur loyers", "5 % HT ; pas de retenue sous 150 000 FCFA de loyer mensuel", "retenues-a-la-source-prestataires-loyers"),
 (200, "Retenues à la source", "Retenue sur prestations de services", "5 % HT dès 25 000 FCFA par facture, versée à une personne physique", "retenues-a-la-source-prestataires-loyers"),
 (212, "Retenues à la source", "Professions médicales en clinique privée (art. 212 ter)", "10 % HT, libératoire", "professions-liberales-retenue-a-la-source"),
 (267, "Employeurs", "Contribution forfaitaire à la charge des employeurs", "3 % de la masse salariale", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 (263, "Employeurs", "Exonérations de CFCE", "Entreprises nouvelles hors grandes entreprises : 3 ans ; 50 emplois CDI créés : 3 ans", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 (135, "Petites entreprises", "Seuil de la CGU", "Chiffre d'affaires TTC jusqu'à 50 millions", "contribution-globale-unique-cgu"),
 (141, "Petites entreprises", "Taux de la CGU", "2 % (commerce, minimum 25 000) ; 5 % (services, minimum 30 000)", "contribution-globale-unique-cgu"),
 (130, "Petites entreprises", "Réel simplifié", "De 50 à 100 millions de chiffre d'affaires", "regimes-imposition-entreprises-reel"),
 (126, "Petites entreprises", "Réel normal", "Au-delà de 100 millions ; activités immobilières sans seuil", "regimes-imposition-entreprises-reel"),
 (633, "Petites entreprises", "Déclaration d'existence", "Dans les 20 jours du début d'activité", "regimes-imposition-entreprises-reel"),
 (36, "Sociétés", "Impôt sur les sociétés", "30 % du bénéfice imposable", "impot-sur-les-societes-imf-acomptes"),
 (40, "Sociétés", "Impôt minimum forfaitaire", "0,5 % du chiffre d'affaires HT, plafonné à 5 millions", "impot-sur-les-societes-imf-acomptes"),
 (16, "Sociétés", "Report des déficits", "Jusqu'au 3e exercice suivant", "impot-sur-les-societes-imf-acomptes"),
 (214, "Sociétés", "Acomptes et solde", "15 premiers jours de février, 30 avril, solde au 15 juin", "impot-sur-les-societes-imf-acomptes"),
 (252, "Sociétés", "Crédit d'impôt pour investissement", "40 % (création) ou 30 % (extension), dans la limite de 50 % du bénéfice, 70 % hors Dakar", "investissement-avantages-fiscaux"),
 (369, "TVA", "Taux", "18 % ; 10 % pour l'hébergement touristique agréé", "tva-taux-declaration-facture-electronique"),
 (363, "TVA", "Exigibilité", "Au plus tard le 15 du mois suivant", "tva-taux-declaration-facture-electronique"),
 (390, "TVA", "Remboursement de crédit", "Crédit d'au moins 500 000 FCFA", "tva-taux-declaration-facture-electronique"),
 (472, "Enregistrement", "Ventes et mutations", "5 % immeubles ; 3 % meubles ; 2 % ligne directe ; 1 % logement social ; 10 % donations", "droits-enregistrement-vente-immeuble"),
 (464, "Enregistrement", "Délais", "Acte notarié d'immeuble : 10 jours ; succession : 1 an", "droits-enregistrement-vente-immeuble"),
 (468, "Enregistrement", "Abattement sur succession", "200 millions de FCFA", "succession-donation-droits"),
 (516, "Enregistrement", "Timbre des quittances", "1 % ; seuil de 100 000 FCFA supprimé par la loi n° 2025-17", "timbre-quittances-paiement-especes"),
 (294, "Foncier", "Contribution foncière des propriétés bâties", "5 % de la valeur locative", "contribution-fonciere-impot-sur-les-proprietes"),
 (285, "Foncier", "Exonération de la résidence principale", "Valeur locative jusqu'à 1 500 000 FCFA", "contribution-fonciere-impot-sur-les-proprietes"),
 (556, "Foncier", "Plus-value immobilière", "15 % (terrain non bâti) ou 10 %", "plus-value-immobiliere"),
 (551, "Véhicules", "Taxe annuelle sur les véhicules", "50 000, 100 000 ou 200 000 FCFA selon la puissance", "vehicules-vignette-taxe-importation"),
 (589, "Contrôle et recours", "Durée de la vérification", "12 mois ; 4 mois sous 1 milliard de chiffre d'affaires", "controle-fiscal-verification-delais"),
 (611, "Contrôle et recours", "Réponse au redressement", "30 jours ; le silence vaut acceptation", "controle-fiscal-verification-delais"),
 (627, "Contrôle et recours", "Délai de reprise", "4 ans ; 10 ans en cas d'activité occulte (art. 629)", "controle-fiscal-verification-delais"),
 (637, "Contrôle et recours", "Conservation des documents", "10 ans", "controle-fiscal-verification-delais"),
 (665, "Contrôle et recours", "Intérêts de retard", "5 % puis 0,5 % par mois ; 10 % pour les impôts locaux", "penalites-interets-de-retard"),
 (671, "Contrôle et recours", "Pénalités", "25 %, 50 % ou 100 % selon le manquement ; doublées en récidive", "penalites-interets-de-retard"),
 (707, "Contrôle et recours", "Recours hiérarchique", "2 mois ; réponse en 3 mois, silence vaut rejet (art. 708)", "recours-reclamation-remise-gracieuse"),
 (709, "Contrôle et recours", "Recours au tribunal", "2 mois après le rejet", "recours-reclamation-remise-gracieuse"),
]
REP_ARTS = {r[0] for r in REPERES}


def autoliens(html):
    """Relie « art. N » au tableau des chiffres clés lorsque l'article y figure."""
    morceaux = re.split(r"(<[^>]+>)", html)
    dans_a = 0
    for i, m in enumerate(morceaux):
        if m.startswith("<"):
            if re.match(r"<a[\s>]", m):
                dans_a += 1
            elif m.startswith("</a"):
                dans_a = max(0, dans_a - 1)
            continue
        if dans_a or re.search(r"<h[1-3]", morceaux[i - 1] if i else ""):
            continue
        morceaux[i] = re.sub(r"\bart\. (\d+)(?! (?:bis|ter|quater))", lambda x: '<a href="/chiffres-cles-cgi/#art-%s">art. %s</a>' % (x.group(1), x.group(1)) if int(x.group(1)) in REP_ARTS else x.group(0), m)
    return "".join(morceaux)


# ----------------------------------------------------------------- fiches
def carte_fiche(f):
    return '<a href="/fiches/%s/"><small>%s</small>%s</a>' % (f["slug"], THEME_NOM[f["theme"]], e(f["court"]))


def fiche_page(f):
    chemin = "/fiches/%s/" % f["slug"]
    corps = autoliens(f["corps"].replace("%(maj)s", MAJ))
    h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', corps)
    minutes = max(2, round((mots(f["corps"]) + mots(f["essentiel"])) / 200))
    etq = etiquette(e(f["arts"]), "art")
    etq += etiquette("CGI en vigueur, articles relevés", "ok") if f["statut"] == "ok" else etiquette("Contient des mesures du projet, pas encore en vigueur", "attente")
    etq += etiquette("Mis à jour le " + MAJ, "cal") + etiquette("%d min de lecture" % minutes, "livre")
    fil = [("/themes/%s/" % f["theme"], THEME_NOM[f["theme"]]), (chemin, e(f["court"]))]
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), autoliens(e(r))) for q, r in f["faq"])
    sources = "".join('<li><span>%s</span><span class="etiquette etiquette-%s">%s</span></li>' % (e(t), STATUT_SRC[s][0], STATUT_SRC[s][1]) for t, s in f["sources"])
    voir = "".join(carte_fiche(PAR_SLUG[v]) for v in f["voir"] if v in PAR_SLUG)
    outil = OUTIL_SLUG.get(f.get("outil"))
    outil_bloc = ('<div class="outil-lien"><p>%s %s</p><a class="bouton" href="/outils/%s/">Ouvrir le calculateur</a></div>' % (ICONES["calc"], e(outil["h1"]), outil["slug"])) if outil else ""
    mini = ('<a class="mini-outil" href="/outils/%s/"><span class="rond">%s</span>%s</a>' % (outil["slug"], ICONES["calc"], e(outil["court"]))) if outil else ""
    sommaire = "".join('<li><a href="#%s">%s</a></li>' % (i, t) for i, t in h2s) + '<li><a href="#faq">Questions fréquentes</a></li><li><a href="#sources">Sources</a></li>'
    depuis = "fiche-" + f["slug"]
    employeur = f["theme"] in ("employeurs", "entreprises-et-tva", "petites-entreprises-et-independants", "controle-et-recours")
    main = bandeau(fil, e(f["h1"]), etq)
    main += '\n<div class="conteneur grille-fiche">\n<article class="article">\n'
    main += '<section class="essentiel"><b>%s L\'essentiel en 30 secondes</b><p>%s</p></section>\n' % (ICONES["eclair"], autoliens(e(f["essentiel"])))
    if f["theme"] == "employeurs":
        main += yoon_bande(chemin) + "\n"
    main += corps + "\n" + outil_bloc + "\n"
    main += (yoon_aside(chemin) if employeur else kj_aside(chemin)) + "\n"
    if f["theme"] in ("employeurs", "reforme-2026"):
        main += studio_aside(chemin) + "\n"
    main += '<section class="faq"><h2 id="faq">Questions fréquentes</h2>%s</section>\n' % faq
    main += alertes(depuis) + "\n"
    main += '<section><h2 id="sources">Sources</h2><ul class="sources">%s</ul></section>\n' % sources
    main += '<section><h2>Voir aussi</h2><div class="voir">%s</div></section>\n' % voir
    main += partage(f["h1"], chemin, depuis) + "\n" + avertissement() + "\n</article>\n"
    main += '<aside class="cote"><div class="cote-colle"><nav class="sommaire" aria-label="Sommaire"><b>Dans cette fiche</b><ol>%s</ol></nav>%s' % (sommaire, mini)
    main += '<div class="yoon-cote"><p class="yoon-sur">%sYoon RH</p><strong>Un registre du personnel exact avant chaque déclaration</strong><p class="yoon-cote-prix">30 jours d\'essai complet, sans carte</p><a class="yoon-btn" href="%s" rel="noopener">Créer mon espace %s</a></div>' % (YOON_LOGO, e(utm("https://yoonrh.com/gestion?espace=reel", "yoon-cote", chemin)), ICONES["fleche"])
    main += "</div></aside>\n</div>"
    jsonld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": f["h1"], "description": f["desc"], "dateModified": MAJ_ISO, "datePublished": MAJ_ISO,
         "inLanguage": "fr-SN", "mainEntityOfPage": DOMAINE + chemin, "image": DOMAINE + "/og/%s.png" % f["slug"], "author": ORG, "publisher": ORG,
         "about": {"@type": "Legislation", "name": "Code général des impôts du Sénégal (loi n° 2012-31 du 31 décembre 2012, modifiée)", "legislationIdentifier": "Loi n° 2012-31"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in f["faq"]]},
        fil_jsonld(fil),
    ]
    page(chemin, f["title"], f["desc"], main, og="og/%s.png" % f["slug"], jsonld=jsonld, type_og="article")
    INDEX.append({"t": f["court"] if len(f["court"]) > 30 else f["h1"], "u": chemin, "y": "fiche", "l": THEME_NOM[f["theme"]],
                  "k": f["title"] + " " + f["arts"] + " " + " ".join(q for q, _ in f["faq"]), "r": plain(f["essentiel"])[:260]})
    sm(chemin, "0.8")


def theme_pages():
    for slug, nom, ic, intro in THEMES:
        chemin = "/themes/%s/" % slug
        fs = [f for f in FICHES if f["theme"] == slug]
        cartes = "".join('<a class="carte" href="/fiches/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Lire la fiche</span></a>' % (f["slug"], ICONES[ic], e(f["h1"]), e(plain(f["essentiel"])[:150] + "…")) for f in fs)
        vus = []
        for f in fs:
            o = OUTIL_SLUG.get(f.get("outil"))
            if o and o not in vus:
                vus.append(o)
        o_html = "".join('<a class="carte carte-outil" href="/outils/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (o["slug"], ICONES["calc"], e(o["court"]), e(o["desc"][:140] + "…")) for o in vus)
        main = bandeau([(chemin, nom)], nom, etiquette("%d fiches" % len(fs), "livre"), e(intro))
        main += '<div class="conteneur page-simple"><div class="cartes">%s</div>' % cartes
        if o_html:
            main += "<h2>Les calculateurs de ce thème</h2><div class=\"cartes\">%s</div>" % o_html
        main += (yoon_aside(chemin) if slug in ("employeurs", "entreprises-et-tva", "petites-entreprises-et-independants") else kj_aside(chemin)) + alertes("theme-" + slug) + "</div>"
        page(chemin, nom + " : impôts au Sénégal, CGI en vigueur et nouveau CGI 2026", intro, main, jsonld=[fil_jsonld([(chemin, nom)])])
        INDEX.append({"t": nom, "u": chemin, "y": "theme", "l": "Thème", "k": intro, "r": intro})
        sm(chemin, "0.6")


def fiches_index():
    chemin = "/fiches/"
    blocs = ""
    for slug, nom, ic, intro in THEMES:
        fs = [f for f in FICHES if f["theme"] == slug]
        blocs += '<h2 id="%s">%s</h2><p>%s</p><div class="voir">%s</div>' % (slug, nom, e(intro), "".join(carte_fiche(f) for f in fs))
    main = bandeau([(chemin, "Fiches")], "Toutes les fiches pratiques", etiquette("%d fiches" % len(FICHES), "livre") + etiquette("Chaque règle reliée à son article", "ok"),
                   "Chaque fiche présente d'abord le Code général des impôts en vigueur, article par article, puis, dans un encadré distinct, ce que le projet de nouveau CGI annonce.")
    main += '<div class="conteneur page-simple"><div class="prose">%s</div>%s</div>' % (blocs, kj_aside(chemin))
    page(chemin, "Fiches impôts Sénégal : impôt sur le revenu, CGU, TVA, CFCE, foncier, contrôle", "Toutes les fiches pratiques sur les impôts au Sénégal et le nouveau CGI 2026, classées par thème.", main)
    sm(chemin, "0.8")


def chiffres_page():
    chemin = "/chiffres-cles-cgi/"
    groupes, html = [], ""
    for r in REPERES:
        if r[1] not in groupes:
            groupes.append(r[1])
    vus = set()
    for g in groupes:
        rows = ""
        for a, gg, objet, regle, fiche in REPERES:
            if gg != g:
                continue
            ident = ' id="art-%d"' % a if a not in vus else ""
            vus.add(a)
            rows += '<tr%s><td><b>Art. %d</b></td><td>%s</td><td>%s</td><td><a href="/fiches/%s/">Fiche</a></td></tr>' % (ident, a, e(objet), e(regle), fiche)
        html += '<h2 id="%s">%s</h2><div class="table-defile"><table><thead><tr><th>Article</th><th>Objet</th><th>Règle en vigueur</th><th></th></tr></thead><tbody>%s</tbody></table></div>' % (
            re.sub(r"[^a-z]+", "-", plain(g).lower().encode("ascii", "ignore").decode()).strip("-"), g, rows)
    main = bandeau([(chemin, "Chiffres clés")], "Les chiffres clés du Code général des impôts en vigueur",
                   etiquette("%d repères" % len(REPERES), "livre") + etiquette("CGI, édition DGID de janvier 2025", "ok") + etiquette("Mis à jour le " + MAJ, "cal"),
                   "Taux, seuils et délais du Code général des impôts actuellement applicable, avec l'article qui les fixe et la fiche qui les explique. Ils restent valables tant que le nouveau CGI n'est pas publié et entré en vigueur.")
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<p class="encart">Ces chiffres viennent de l\'édition annotée du CGI publiée par la DGID (mise à jour de janvier 2025), complétée des changements de la loi n° 2025-17 quand nous les avons identifiés. Seul le texte publié au Journal officiel fait foi. Une erreur ? <a href="/poser-une-question/?depuis=chiffres-cles">Signalez-la</a>.</p>'
    main += html + alertes("chiffres-cles") + "</div></div>"
    page(chemin, "Chiffres clés du Code général des impôts du Sénégal : taux, seuils, délais (CGI 2026)", "Tous les taux, seuils et délais du CGI sénégalais en vigueur : impôt sur le revenu, CGU, IS, TVA, CFCE, enregistrement, foncier, contrôle, avec l'article de référence.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Legislation", "name": "Code général des impôts du Sénégal", "legislationIdentifier": "Loi n° 2012-31", "legislationDate": "2012-12-31", "legislationJurisdiction": "SN", "inLanguage": "fr"}])
    sm(chemin, "0.9")
    INDEX.append({"t": "Chiffres clés du CGI en vigueur", "u": chemin, "y": "page", "l": "Repères", "k": "taux seuils delais articles cgi chiffres bareme", "r": "Taux, seuils et délais du CGI, article par article."})
    for a, g, objet, regle, fiche in REPERES:
        INDEX.append({"t": "Art. %d : %s" % (a, objet), "u": "%s#art-%d" % (chemin, a), "y": "article", "n": a, "l": "CGI, " + g, "k": objet, "r": regle})


# ----------------------------------------------------------------- outils
def outils_pages():
    racine = "/outils/"
    cartes = "".join('<a class="carte carte-outil" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (racine, o["slug"], ICONES.get(o["icone"], ICONES["calc"]), e(o["court"]), e(o["desc"][:150] + "…")) for o in OUTILS)
    main = bandeau([(racine, "Calculateurs")], "Calculateurs d'impôts", etiquette("%d calculateurs gratuits" % len(OUTILS), "ok") + etiquette("Aucune donnée enregistrée", "ok"),
                   "Impôt sur le salaire, contribution forfaitaire, CGU, TVA, intérêts de retard, droits d'enregistrement, délais de recours : chaque calcul cite l'article qu'il applique.")
    main += '<div class="conteneur page-simple"><div class="cartes">%s</div>%s%s</div>' % (cartes, yoon_aside(racine), alertes("outils"))
    page(racine, "Calculateurs impôts Sénégal : impôt sur le salaire, CGU, TVA, CFCE, droits d'enregistrement", "Calculateurs gratuits à jour du CGI en vigueur : impôt sur le revenu, CFCE, CGU, TVA, intérêts de retard, droits d'enregistrement, délais de recours.", main)
    sm(racine, "0.8")
    for o in OUTILS:
        chemin = racine + o["slug"] + "/"
        fil = [(racine, "Calculateurs"), (chemin, e(o["court"]))]
        form = ('<form class="calc" data-calc="%s" novalidate><div class="calc-champs">%s<button class="bouton" type="submit">%s Calculer</button></div>'
                '<div class="calc-res"><div class="resultat" aria-live="polite"><div class="attente">%s<span>Remplissez les champs puis cliquez sur « Calculer ». Le résultat se met ensuite à jour en direct.</span></div></div></div></form>') % (o["calc"], o["champs"], ICONES["calc"], ICONES["calc"])
        autres = "".join('<a class="carte carte-outil" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (racine, x["slug"], ICONES.get(x["icone"], ICONES["calc"]), e(x["court"]), e(x["desc"][:110] + "…")) for x in OUTILS if x is not o)
        fiche = PAR_SLUG[o["fiche"]]
        main = bandeau(fil, e(o["h1"]), etiquette("Gratuit, aucune donnée enregistrée", "ok"), e(o["chapo"]))
        main += '<div class="conteneur page-simple">' + form
        main += (yoon_aside(chemin) if o["calc"] in ("ir", "cfce") else kj_aside(chemin))
        main += '<div class="prose"><h2>Ce qu\'il faut savoir</h2>%s<p><a class="lien-fleche" href="/fiches/%s/">Lire la fiche complète : %s %s</a></p><p class="avertissement">Base juridique : %s Estimation indicative, à jour au %s.</p></div>' % (autoliens(o["savoir"]), fiche["slug"], e(fiche["court"]), ICONES["fleche"], autoliens(e(o["base"])), MAJ)
        main += "<h2>Les autres calculateurs</h2><div class=\"cartes\">%s</div></div>" % autres
        jsonld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": o["h1"], "applicationCategory": "FinanceApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "XOF"}, "description": o["desc"]}, fil_jsonld(fil)]
        page(chemin, o["title"], o["desc"], main, jsonld=jsonld)
        sm(chemin, "0.8")
        INDEX.append({"t": o["h1"], "u": chemin, "y": "outil", "l": "Calculateur", "k": o["title"] + " calcul calculer simulateur", "r": o["desc"]})


def quiz_pages():
    racine = "/quiz/"
    cartes = "".join('<a class="carte" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Jouer</span></a>' % (racine, q["slug"], ICONES["question"], e(q["h1"]), "%d questions. %s" % (len(q["q"]), e(q["chapo"]))) for q in QUIZ)
    main = bandeau([(racine, "Quiz")], "Quiz sur les impôts au Sénégal", etiquette("%d quiz" % len(QUIZ), "livre") + etiquette("Réponses expliquées", "ok"), "Testez vos connaissances sur le CGI en vigueur et sur le nouveau CGI annoncé. Chaque réponse cite sa source.")
    main += '<div class="conteneur page-simple"><div class="cartes">%s</div>%s</div>' % (cartes, kj_aside(racine))
    page(racine, "Quiz impôts Sénégal : nouveau CGI, impôt sur le revenu, TVA, CGU", "Quiz gratuits sur les impôts au Sénégal et le nouveau Code général des impôts 2026, réponses expliquées.", main)
    sm(racine, "0.6")
    for q in QUIZ:
        chemin = racine + q["slug"] + "/"
        fil = [(racine, "Quiz"), (chemin, e(q["court"]))]
        qs = ""
        for i, (question, choix, bonne, expl, fiche) in enumerate(q["q"], 1):
            qs += '<section class="quiz-q" data-bonne="%d"><h2><span>%d</span>%s</h2><ol>%s</ol>\n<p class="explication" hidden><strong>Réponse : %s.</strong> %s <a href="/fiches/%s/">Lire la fiche</a></p></section>' % (
                bonne, i, e(question), "".join('<li><button type="button">%s</button></li>' % e(c) for c in choix), e(choix[bonne]), autoliens(e(expl)), fiche)
        main = bandeau(fil, e(q["h1"]), etiquette("%d questions" % len(q["q"]), "livre") + etiquette("Réponses expliquées"), e(q["chapo"]))
        main += '<div class="conteneur page-simple"><div class="prose"><div data-quiz><div class="quiz-prog"><div class="rail"><i></i></div><p class="score" aria-live="polite"></p></div>%s</div>' % qs
        main += kj_aside(chemin) + alertes("quiz-" + q["slug"]) + partage(q["h1"], chemin, "quiz-" + q["slug"]) + "</div></div>"
        page(chemin, q["h1"], q["desc"], main, jsonld=[fil_jsonld(fil)])
        sm(chemin, "0.6")
        INDEX.append({"t": q["h1"], "u": chemin, "y": "quiz", "l": "Quiz", "k": q["desc"], "r": q["chapo"]})


# ----------------------------------------------------------------- nouveau CGI
# (titre, texte, source, fiche)
MESURES = [
 ("Un Code unique, cinq livres", "Les dispositions fiscales de onze textes réunies dans un seul Code de cinq livres, dont un livre V consacré aux taxes parafiscales et aux régimes spécifiques. Toute disposition fiscale prise hors du Code serait nulle.", "Note du ministère des Finances", "nouveau-cgi-ce-qui-change-pour-vous"),
 ("Les salaires des moins de 30 ans hors de la CFCE", "Les rémunérations des travailleurs de moins de 30 ans seraient exclues de l'assiette de la contribution forfaitaire à la charge des employeurs, aujourd'hui de 3 %.", "Note du ministère des Finances", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 ("Retour de la dispense de timbre jusqu'à 100 000 FCFA", "Les quittances jusqu'à 100 000 FCFA seraient dispensées de droit de timbre, alors que la loi n° 2025-17 avait étendu le 1 % à tous les paiements en espèces.", "Note du ministère des Finances", "timbre-quittances-paiement-especes"),
 ("Économie numérique et plateformes étrangères", "L'économie numérique et le commerce en ligne entrent dans l'élargissement de l'assiette ; selon la presse, les entreprises numériques non résidentes seraient imposées en cas de présence significative.", "Note du ministère des Finances ; Seneweb", "economie-numerique-plateformes-etrangeres"),
 ("Mobile money", "La monnaie électronique est visée ; selon la presse, le prélèvement sur les paiements marchands serait remplacé par une contribution sur le chiffre d'affaires des opérateurs. Paiement des impôts par mobile money facilité.", "Note du ministère des Finances ; Seneweb ; DGID", "mobile-money-code-marchand-transferts-impots"),
 ("Professions libérales et réglementées", "Davantage de retenues à la source ; selon la DGID, 10 % pour certains revenus des médecins exerçant dans plusieurs cliniques, avec déclaration annuelle maintenue.", "Note du ministère des Finances ; DGID", "professions-liberales-retenue-a-la-source"),
 ("Informel, agriculture, élevage", "Formalisation de l'informel, contribution globale agricole, neutralité de la TVA sur les aliments du bétail.", "Note du ministère des Finances ; DGID", "secteur-informel-nouveau-cgi"),
 ("Jeux, lutte, droits d'auteur", "Jeux de hasard y compris en ligne, lutte professionnelle, droits d'auteur et droits voisins dans l'assiette.", "Note du ministère des Finances", "jeux-de-hasard-lutte-droits-d-auteur"),
 ("Investissement et recherche", "Avantages pour les secteurs stratégiques et l'industrie pharmaceutique, crédit d'impôt recherche et développement, régime de recyclage d'actifs, incitations aux dépenses de responsabilité sociétale.", "Note du ministère des Finances", "investissement-avantages-fiscaux"),
 ("Automobile et environnement", "Taxe sur la pollution automobile, exonération des véhicules électriques.", "Note du ministère des Finances", "vehicules-vignette-taxe-importation"),
 ("Foncier et fiscalité locale", "Patrimoine foncier dans l'assiette, renforcement de la fiscalité locale, mesures pour la résidence principale et la promotion immobilière.", "Note du ministère des Finances", "contribution-fonciere-impot-sur-les-proprietes"),
 ("Collecte et administration", "Retenues à la source, précompte de TVA, obligations de communication d'informations ; actes dématérialisés, signature électronique, enregistrement digitalisé, moyens de paiement diversifiés.", "Note du ministère des Finances", "tva-taux-declaration-facture-electronique"),
]


def nouveau_cgi_page():
    chemin = "/nouveau-code-general-des-impots-2026/"
    blocs = "".join('<h2 id="m%d">%d. %s</h2><p>%s</p><p class="note-source"><span class="etiquette etiquette-attente">Projet : pas encore en vigueur</span> Source : %s.</p><p><a class="lien-fleche" href="/fiches/%s/">Ce qui s\'applique aujourd\'hui et ce qui reste à confirmer %s</a></p>' % (i, i, e(t), e(x), e(s), f, ICONES["fleche"]) for i, (t, x, s, f) in enumerate(MESURES, 1))
    main = bandeau([(chemin, "Nouveau CGI 2026")], "Nouveau Code général des impôts 2026 : ce qui est annoncé",
                   etiquette("Projet adopté en Conseil des ministres le 10 décembre 2026", "attente") + etiquette("Pas encore en vigueur", "attente") + etiquette("Mis à jour le " + MAJ, "cal"),
                   "Les douze grandes orientations du projet, telles que le ministère des Finances les présente, chacune reliée à la fiche qui compare avec le droit en vigueur.")
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<section class="essentiel"><b>%s L\'essentiel</b><p>Le Conseil des ministres a adopté le projet de loi portant Code général des impôts le 10 décembre 2026. Selon le ministère des Finances, il est le fruit de près de vingt mois de travail et de la consultation de près de quatre-vingts structures, et vise à faire passer la pression fiscale d\'environ 18 %% vers la norme communautaire de 20 %% en élargissant le nombre de contribuables plutôt qu\'en relevant les taux. Le texte doit encore être voté par l\'Assemblée nationale. Aucun article, aucun taux détaillé ni aucune date d\'entrée en vigueur ne sont publiés à ce jour. <a href="/suivi-du-projet-de-loi/">Suivre les étapes</a>.</p></section>' % ICONES["eclair"]
    main += blocs
    main += '<h2 id="ce-qui-ne-change-pas">Ce qui ne change pas en attendant</h2><p>Tant que la nouvelle loi n\'est pas publiée au Journal officiel et entrée en vigueur, le Code général des impôts de 2012, modifié notamment par la loi n° 2025-17, s\'applique. Retrouvez ses <a href="/chiffres-cles-cgi/">chiffres clés article par article</a>.</p>'
    main += studio_aside(chemin) + alertes("nouveau-cgi") + partage("Nouveau Code général des impôts 2026 : ce qui est annoncé", chemin, "nouveau-cgi")
    main += '<section><h2 id="sources">Sources</h2><ul class="sources"><li><span>Communiqué du Conseil des ministres du 10 décembre 2026</span><span class="etiquette etiquette-ok">Source officielle</span></li><li><span>Note du ministère de l\'Économie, des Finances et du Plan « Nouveau Code général des impôts (CGI) : ce qu\'il faut retenir », rapportée par Le Soleil le 11 décembre 2026</span><span class="etiquette etiquette-attente">Projet : pas encore en vigueur</span></li><li><span>Déclarations de Talla Niang (DGID) sur RFM, rapportées par Senego le 12 décembre 2026</span><span class="etiquette etiquette-attente">Déclaration d\'un responsable</span></li><li><span>Seneweb, 12 décembre 2026</span><span class="etiquette etiquette-attente">Presse, à confirmer</span></li></ul></section>'
    main += avertissement() + "</div></div>"
    page(chemin, "Nouveau Code général des impôts Sénégal 2026 : ce qui change, mesure par mesure", "Projet de nouveau CGI adopté le 10 décembre 2026 : salaires des moins de 30 ans, timbre, mobile money, numérique, professions libérales, informel, foncier. Les mesures annoncées et leur statut.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Article", "headline": "Nouveau Code général des impôts 2026 : ce qui est annoncé", "dateModified": MAJ_ISO, "author": ORG, "publisher": ORG, "inLanguage": "fr-SN"}])
    sm(chemin, "1.0")
    INDEX.append({"t": "Nouveau Code général des impôts 2026 : ce qui est annoncé", "u": chemin, "y": "page", "l": "Synthèse", "k": "nouveau cgi 2026 code general des impots reforme projet de loi changements", "r": "Les douze orientations annoncées, avec leur statut."})


ETAPES = [
 ("10 décembre 2026", "Adoption du projet de loi en Conseil des ministres", "ok", "Fait"),
 ("11 décembre 2026", "Diffusion de la note du ministère des Finances « ce qu'il faut retenir »", "ok", "Fait"),
 ("À venir", "Dépôt du projet de loi à l'Assemblée nationale : le texte devient public", "attente", "Attendu"),
 ("À venir", "Examen et rapport de la commission des finances", "attente", "Attendu"),
 ("À venir", "Vote en séance plénière", "attente", "Attendu"),
 ("À venir", "Promulgation par le Président de la République", "attente", "Attendu"),
 ("À venir", "Publication au Journal officiel et date d'application", "attente", "Attendu"),
]


def suivi_page():
    chemin = "/suivi-du-projet-de-loi/"
    rows = "".join('<tr><td>%s</td><td>%s</td><td><span class="etiquette etiquette-%s">%s</span></td></tr>' % (d, e(t), s, x) for d, t, s, x in ETAPES)
    main = bandeau([(chemin, "Suivi du projet de loi")], "Nouveau CGI : où en est le projet de loi ?", etiquette("Mis à jour le " + MAJ, "cal"),
                   "Chaque étape du parcours du nouveau Code général des impôts, de son adoption en Conseil des ministres à sa publication au Journal officiel.")
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<div class="table-defile"><table><thead><tr><th>Date</th><th>Étape</th><th>État</th></tr></thead><tbody>%s</tbody></table></div>' % rows
    main += "<p>Aucune date n'a été annoncée pour les étapes suivantes. À titre de repère, le Code du travail de 2026 a été voté le 18 août, promulgué le 3 septembre et publié au Journal officiel le 17 septembre 2026. Chaque texte a toutefois son propre calendrier.</p>"
    main += '<h2 id="alertes">Être prévenu à chaque étape</h2><p>Laissez votre numéro WhatsApp ou votre e-mail : vous recevrez, à chaque étape, ce qui change et pour qui.</p>'
    main += '<div data-gx-alertes data-titre="Soyez prévenu à chaque étape du nouveau Code général des impôts"></div>'
    main += '<h2 id="en-attendant">En attendant</h2><p>Le CGI en vigueur continue de s\'appliquer. Consultez les <a href="/chiffres-cles-cgi/">chiffres clés</a> et les <a href="/nouveau-code-general-des-impots-2026/">mesures annoncées</a>.</p>'
    main += "</div></div>"
    page(chemin, "Nouveau CGI Sénégal : suivi du projet de loi, vote, promulgation, Journal officiel", "Où en est le nouveau Code général des impôts du Sénégal ? Adoption en Conseil des ministres le 10 décembre 2026, dépôt à l'Assemblée, vote, promulgation : le suivi étape par étape.", main)
    sm(chemin, "0.9")
    INDEX.append({"t": "Suivi du projet de loi portant nouveau CGI", "u": chemin, "y": "page", "l": "Veille", "k": "suivi projet de loi assemblee vote promulgation journal officiel date entree en vigueur", "r": "Les étapes du nouveau CGI."})


# ----------------------------------------------------------------- accueil
def accueil():
    chemin = "/"
    profils = (
        '<div class="profils">'
        '<div class="profil profil-salarie"><div class="profil-tete"><span class="rond">%s</span><div><h3>Je suis salarié ou particulier</h3><p class="sous">Comprendre ce que je paie</p></div></div><ul>'
        '<li><a href="/outils/calcul-impot-sur-le-revenu-salaire/">Combien d\'impôt sur mon salaire ?</a></li>'
        '<li><a href="/fiches/impot-sur-le-revenu-bareme-parts/">Le barème et mes parts</a></li>'
        '<li><a href="/fiches/timbre-quittances-paiement-especes/">Le timbre de 1 %% sur les paiements en espèces</a></li>'
        '<li><a href="/fiches/revenus-fonciers-loyers-cgf/">Je loue un logement : mes impôts</a></li>'
        '<li><a href="/outils/calcul-droits-enregistrement-vente-immeuble/">J\'achète un terrain : les droits à payer</a></li></ul></div>'
        '<div class="profil profil-rh"><div class="profil-tete"><span class="rond">%s</span><div><h3>Je suis employeur ou entrepreneur</h3><p class="sous">Être en règle et anticiper la réforme</p></div></div><ul>'
        '<li><a href="/fiches/salaires-moins-de-30-ans-contribution-forfaitaire/"><b>CFCE : l\'allègement annoncé pour les moins de 30 ans</b></a></li>'
        '<li><a href="/outils/calcul-cgu-contribution-globale-unique/">Calculer ma CGU</a></li>'
        '<li><a href="/fiches/retenues-a-la-source-prestataires-loyers/">Retenues de 5 %% sur prestataires et loyers</a></li>'
        '<li><a href="/fiches/tva-taux-declaration-facture-electronique/">TVA et facture électronique</a></li>'
        '<li><a href="/fiches/controle-fiscal-verification-delais/">J\'ai reçu un avis de vérification</a></li></ul></div></div>'
    ) % (ICONES["famille"], ICONES["employeur"])
    themes = "".join('<a class="carte" href="/themes/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">%d fiches</span></a>' % (s, ICONES[ic], n, e(i), len([f for f in FICHES if f["theme"] == s])) for s, n, ic, i in THEMES)
    outils = "".join('<a class="carte carte-outil" href="/outils/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (o["slug"], ICONES.get(o["icone"], ICONES["calc"]), e(o["court"]), e(o["desc"][:110] + "…")) for o in OUTILS[:6])
    mesures = "".join('<li><a href="/fiches/%s/">%s</a></li>' % (f, e(t)) for t, x, s, f in MESURES[1:7])
    main = (
        '<section class="hero"><div class="conteneur"><div><span class="pastille"><i></i>Nouveau CGI adopté en Conseil des ministres le 10 décembre 2026</span>'
        '<h1>Les impôts au Sénégal, <em>enfin clairs.</em></h1>'
        '<p class="chapo">Le Code général des impôts en vigueur expliqué article par article, et le projet de nouveau CGI décrypté mesure par mesure : ce qui s\'applique aujourd\'hui, ce qui est annoncé, ce qui reste à confirmer.</p>'
        '<form class="cherche" action="/recherche/" method="get" role="search" data-recherche="r-accueil"><label for="q-r-accueil">Posez votre question</label><div class="cherche-ligne"><input id="q-r-accueil" name="q" type="search" autocomplete="off" placeholder="Ex. : taux de TVA, impôt sur mon salaire, CGU"><button type="submit">Chercher</button></div><ul class="resultats" id="r-accueil" aria-live="polite"></ul></form>'
        '<ul class="pistes" aria-label="Recherches fréquentes"><li><a href="/nouveau-code-general-des-impots-2026/">Nouveau CGI 2026</a></li><li><a href="/fiches/impot-sur-le-revenu-bareme-parts/">Barème IR</a></li><li><a href="/fiches/contribution-globale-unique-cgu/">CGU</a></li><li><a href="/fiches/tva-taux-declaration-facture-electronique/">TVA 18 %%</a></li><li><a href="/chiffres-cles-cgi/">Chiffres clés</a></li></ul></div>'
        '<div class="demo" aria-hidden="true"><div class="demo-tete"><span class="rond"></span>Impôt sur un salaire</div>'
        '<div class="demo-ligne"><span>Salaire brut mensuel</span><b>500 000 FCFA</b></div><div class="demo-ligne"><span>Abattement annuel</span><b>900 000 FCFA</b></div>'
        '<div class="demo-ligne"><span>Impôt annuel (1 part)</span><b>1 309 000 FCFA</b></div><div class="demo-total"><small>Retenue mensuelle</small><strong>109 083 FCFA</strong></div>'
        '<a href="/outils/calcul-impot-sur-le-revenu-salaire/" tabindex="-1">Faire mon calcul</a></div></div></section>'
        '<div class="conteneur"><div class="chiffres">'
        '<div class="chiffre"><b>18 %%</b><span>Taux normal de la TVA, déclarée et payée avant le 15 du mois suivant</span><small>Art. 363 et 369</small></div>'
        '<div class="chiffre"><b>3 %%</b><span>Contribution forfaitaire des employeurs ; le projet en sortirait les salaires des moins de 30 ans</span><small>Art. 267 et projet de CGI</small></div>'
        '<div class="chiffre"><b>50 millions</b><span>Seuil de chiffre d\'affaires de la contribution globale unique, 2 %% ou 5 %%</span><small>Art. 135 et 141</small></div>'
        '</div></div>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Le nouveau CGI en six mesures</h2><p>Annoncées par le ministère des Finances, pas encore en vigueur.</p></div><a class="lien-fleche" href="/nouveau-code-general-des-impots-2026/">Toutes les mesures %s</a></div><div class="prose"><ul>%s</ul></div></div></section>'
        '<div class="accueil-alertes"><div class="conteneur">%s<div data-gx-alertes data-titre="Soyez prévenu à chaque étape du nouveau Code général des impôts"></div></div></div>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Par où commencer ?</h2><p>Choisissez votre situation.</p></div></div>%s</div></section>'
        '<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Calculer en deux minutes</h2><p>%d calculateurs gratuits. Aucune donnée n\'est enregistrée.</p></div><a class="lien-fleche" href="/outils/">Tous les calculateurs %s</a></div><div class="cartes cartes-3">%s</div></div></section>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Les sept grands thèmes</h2><p>%d fiches pratiques, chaque règle reliée à son article.</p></div><a class="lien-fleche" href="/fiches/">Toutes les fiches %s</a></div><div class="cartes cartes-3">%s</div></div></section>'
        '<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Suivre la réforme</h2><p>Le droit en vigueur, la réforme annoncée, les étapes du vote.</p></div></div>'
        '<div class="cartes cartes-3"><a class="carte" href="/chiffres-cles-cgi/"><span class="rond">%s</span><strong>Les chiffres clés du CGI</strong><span>Taux, seuils et délais en vigueur, article par article.</span><span class="plus">Consulter</span></a>'
        '<a class="carte" href="/suivi-du-projet-de-loi/"><span class="rond">%s</span><strong>Le suivi du projet de loi</strong><span>Assemblée, vote, promulgation, Journal officiel.</span><span class="plus">Suivre</span></a>'
        '<a class="carte" href="/quiz/"><span class="rond">%s</span><strong>Les quiz</strong><span>Nouveau CGI : vrai ou faux ? Impôts : droit ou mythe ?</span><span class="plus">Jouer</span></a></div></div></section>'
        '<div class="conteneur">%s%s</div>'
    ) % (ICONES["fleche"], mesures, alertes("accueil"), profils, len(OUTILS), ICONES["fleche"], outils, len(FICHES), ICONES["fleche"], themes, ICONES["livre"], ICONES["cloche"], ICONES["question"], yoon_aside("/"), kj_aside("/"))
    jsonld = [{"@context": "https://schema.org", "@type": "WebSite", "name": NOM, "url": DOMAINE + "/", "inLanguage": "fr-SN", "potentialAction": {"@type": "SearchAction", "target": DOMAINE + "/recherche/?q={q}", "query-input": "required name=q"}},
              {"@context": "https://schema.org", "@type": "Organization", "name": NOM, "url": DOMAINE, "logo": DOMAINE + "/icon-512.png", "founder": {"@type": "Person", "name": "Aurélien Mizeret"}}]
    page(chemin, "Impôts Sénégal : le nouveau Code général des impôts 2026 expliqué, CGI en vigueur", "Le CGI du Sénégal expliqué : impôt sur le revenu, CGU, TVA, CFCE, foncier, contrôle fiscal. Le projet de nouveau CGI 2026, mesure par mesure. Fiches, calculateurs, chiffres clés.", main, jsonld=jsonld)
    sm(chemin, "1.0")


# ----------------------------------------------------------------- pages simples
def simple(chemin, titre, h1, desc, contenu, fil=None, index=True, prio="0.4"):
    fil = fil or [(chemin, h1)]
    main = bandeau(fil, h1) + '<div class="conteneur page-simple"><div class="prose article">%s</div></div>' % contenu
    page(chemin, titre, desc, main, index=index)
    if index:
        sm(chemin, prio)


def pages_simples():
    simple("/recherche/", "Rechercher : impôts au Sénégal", "Rechercher", "Recherchez une fiche, un calculateur ou un article du Code général des impôts.",
           '<form class="cherche" action="/recherche/" method="get" role="search" data-recherche="r-page"><label for="q-r-page">Votre question, un mot ou un numéro d\'article</label><div class="cherche-ligne"><input id="q-r-page" name="q" type="search" autocomplete="off" placeholder="Ex. : article 369, CGU, timbre"><button type="submit">Chercher</button></div><ul class="resultats" id="r-page" aria-live="polite"></ul></form>', index=False)
    simple("/poser-une-question/", "Poser une question sur les impôts au Sénégal", "Poser une question sur les impôts", "Posez votre question sur le Code général des impôts ou le nouveau CGI : les plus fréquentes deviennent des fiches.",
           "<p>Une question sur les impôts que nos fiches ne traitent pas encore ? Écrivez-la ci-dessous. Nous lisons chaque question : les plus fréquentes deviennent de nouvelles fiches, sourcées article par article.</p>"
           "<p class=\"note-question\">Nous ne donnons pas de consultation sur un cas personnel et nous ne sommes pas l'administration fiscale. Pour un dossier, adressez-vous à votre centre des services fiscaux, à un expert-comptable ou à un conseil fiscal.</p>"
           '<form class="formulaire" name="question" method="POST" action="/poser-une-question/merci/" data-netlify="true" netlify-honeypot="adresse-web">'
           '<input type="hidden" name="form-name" value="question"><input type="hidden" name="depuis" id="q-depuis" value="">'
           '<p class="piege"><label>Ne pas remplir <input name="adresse-web"></label></p>'
           '<label for="q-profil">Vous êtes</label><select id="q-profil" name="profil" required><option value="">Choisir…</option><option>Salarié ou salariée</option><option>Particulier, propriétaire</option><option>Commerçant, artisan, transporteur</option><option>Profession libérale</option><option>Dirigeant ou dirigeante d\'entreprise</option><option>RH ou responsable de la paie</option><option>Comptable ou consultant</option><option>Autre</option></select>'
           '<label for="q-question">Votre question<small>Restez général : pas de nom d\'entreprise ni de personne.</small></label><textarea id="q-question" name="question" required maxlength="1500" placeholder="Ex. : Un auto-entrepreneur doit-il facturer la TVA ?"></textarea>'
           '<label for="q-prenom">Prénom<small>Facultatif.</small></label><input type="text" id="q-prenom" name="prenom" autocomplete="given-name" maxlength="60">'
           '<label for="q-contact">WhatsApp ou e-mail<small>Facultatif : pour être prévenu quand la réponse est publiée.</small></label><input type="text" id="q-contact" name="contact" autocomplete="email" maxlength="120" placeholder="+221 … ou vous@exemple.com">'
           '<button class="bouton" type="submit">%s Envoyer ma question</button></form>'
           "<p class=\"note-question\">Vos coordonnées servent uniquement à vous prévenir de la publication de la réponse, ou aux alertes si vous cochez la case prévue. <a href=\"/mentions-legales/#confidentialite\">Confidentialité</a>.</p>"
           "<script>(function(){var d=new URLSearchParams(location.search).get('depuis');if(d){document.getElementById('q-depuis').value=d.slice(0,80)}})();</script>" % ICONES["question"])
    simple("/poser-une-question/merci/", "Question envoyée", "Merci, votre question est bien arrivée", "", "<p>Nous la lisons. Si elle revient souvent, elle deviendra une fiche. En attendant, <a href=\"/fiches/\">parcourez les fiches</a> ou les <a href=\"/chiffres-cles-cgi/\">chiffres clés</a>.</p>" + alertes("merci"), fil=[("/poser-une-question/", "Poser une question"), ("/poser-une-question/merci/", "Merci")], index=False)
    simple("/methode-et-sources/", "Méthode et sources : comment nous vérifions chaque règle", "Méthode et sources", "Comment impotssenegal.com vérifie chaque règle fiscale : CGI en vigueur, loi n° 2025-17, note du ministère sur le nouveau CGI, niveaux de vérification.",
           "<p>Chaque règle publiée sur ce site renvoie à sa source. Nous distinguons toujours ce qui s'applique aujourd'hui de ce qui est seulement annoncé.</p>"
           "<h2>Nos sources</h2><ul><li><strong>Le Code général des impôts en vigueur</strong> : loi n° 2012-31 du 31 décembre 2012, dans l'édition annotée publiée par la DGID et mise à jour en janvier 2025. Nous en avons relevé les taux, seuils et délais article par article.</li>"
           "<li><strong>La loi n° 2025-17 du 27 septembre 2025</strong> (JO n° 7853 du 2 octobre 2025), qui a modifié le CGI après cette édition : taxe sur les transferts d'argent, jeux de hasard, timbre, véhicules. Nous la connaissons par le tableau de la DGID et des analyses concordantes de cabinets ; elle est signalée comme telle.</li>"
           "<li><strong>Le projet de nouveau CGI</strong> : communiqué du Conseil des ministres du 10 décembre 2026 et note du ministère des Finances « Nouveau Code général des impôts (CGI) : ce qu'il faut retenir ». Le texte du projet n'est pas encore public.</li>"
           "<li><strong>Les déclarations de responsables</strong> de l'administration fiscale rapportées par la presse, toujours signalées comme telles.</li></ul>"
           "<h2>Les niveaux de vérification</h2><ul class=\"sources\"><li><span>Règle relevée dans le CGI en vigueur</span><span class=\"etiquette etiquette-ok\">CGI en vigueur, article relevé</span></li><li><span>Règle d'une loi publiée lue à travers des sources concordantes</span><span class=\"etiquette etiquette-attente\">Loi publiée, sources concordantes</span></li><li><span>Mesure annoncée, pas encore votée</span><span class=\"etiquette etiquette-attente\">Projet : pas encore en vigueur</span></li><li><span>Information de presse sans source officielle</span><span class=\"etiquette etiquette-attente\">Presse, à confirmer</span></li></ul>"
           "<h2>Nos limites, dites clairement</h2><ul><li>L'édition du CGI que nous avons lue date de janvier 2025 : une loi de finances postérieure peut avoir modifié un taux sans que nous l'ayons encore relevé. Nous corrigeons dès qu'on nous le signale.</li><li>Les mesures du nouveau CGI sont reprises de la présentation du ministère : leurs conditions exactes ne seront connues qu'avec le texte.</li><li>Les calculateurs donnent des estimations, pas des avis d'imposition.</li></ul>"
           "<h2>Ce que nous ne faisons pas</h2><p>Nous ne donnons pas de consultation fiscale individuelle et nous ne représentons pas l'administration. Pour un dossier précis, adressez-vous à votre centre des services fiscaux, à un expert-comptable ou à un conseil fiscal.</p>"
           "<p>Une erreur ? Signalez-la : elle sera vérifiée et corrigée en priorité. <a href=\"/poser-une-question/?depuis=signalement\">Écrire</a> ou <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>.</p>")
    simple("/qui-sommes-nous/", "Qui sommes-nous : Impôts Sénégal", "Qui sommes-nous", "Impôts Sénégal est édité par Aurélien Mizeret, éditeur de droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng.",
           "<p>Impôts Sénégal est le site frère de <a href=\"%s\" rel=\"noopener\">droitdutravailsenegal.com</a> et de <a href=\"%s\" rel=\"noopener\">securitesocialesenegal.com</a>. Après les nouveaux Codes du travail et de la sécurité sociale, le Code général des impôts est la troisième grande réforme qui touche toutes les entreprises et tous les salariés du pays.</p>"
           "<p>Il est édité par <strong>Aurélien Mizeret</strong>, consultant et formateur, qui accompagne depuis plus de dix ans les professionnels des ressources humaines, en France, en Belgique et en Afrique de l'Ouest. Il dirige aussi <a href=\"%s\" rel=\"noopener\">Keur Jàng</a>, plateforme de formations à distance pour le Sénégal et l'Afrique de l'Ouest, et <a href=\"%s\" rel=\"noopener\">Yoon RH</a>, logiciel RH pensé pour le Code du travail 2026.</p>"
           "<h2>Notre engagement</h2><ul><li>Une information gratuite, accessible sans inscription.</li><li>Chaque règle reliée à son article et à sa source.</li><li>Ce qui s'applique séparé de ce qui est seulement annoncé.</li><li>Une indépendance totale vis-à-vis de l'administration fiscale.</li></ul>" % (e(utm("https://droitdutravailsenegal.com/", "qui", "qui")), e(utm("https://securitesocialesenegal.com/", "qui", "qui")), e(utm("https://keur-jang.com/", "qui", "qui")), e(utm("https://yoonrh.com/", "qui", "qui"))))
    simple("/mises-a-jour/", "Mises à jour du site", "Mises à jour", "Journal des mises à jour de impotssenegal.com.",
           "<h2>14 décembre 2026</h2><ul><li>Ouverture du site : %d fiches pratiques, %d calculateurs, %d quiz.</li><li>Publication des %d chiffres clés du CGI en vigueur, article par article.</li><li>Synthèse des mesures annoncées du nouveau CGI et page de suivi du projet de loi.</li></ul>" % (len(FICHES), len(OUTILS), len(QUIZ), len(REPERES)))
    simple("/mentions-legales/", "Mentions légales et confidentialité", "Mentions légales et confidentialité", "Mentions légales, données personnelles et cookies de impotssenegal.com.",
           "<h2>Éditeur</h2><p>Aurélien Mizeret, consultant et formateur, Rue du Nord 25 boîte E, 7500 Tournai (Belgique), numéro d'entreprise 1004.769.352. Contact : <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>. Directeur de la publication : Aurélien Mizeret.</p>"
           "<h2>Hébergement</h2><p>Netlify, Inc., 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis.</p>"
           "<h2>Nature des informations</h2><p>Les contenus sont des informations fiscales générales. Ils ne constituent pas une consultation et n'engagent ni la Direction générale des impôts et des domaines, ni le ministère des Finances, dont ce site est indépendant. Seuls les textes publiés au Journal officiel font foi.</p>"
           "<h2 id=\"confidentialite\">Données personnelles</h2><p>Le site ne dépose aucun cookie de mesure d'audience. Les montants saisis dans les calculateurs restent dans votre navigateur.</p>"
           "<p><strong>Questions</strong> : le formulaire « Poser une question » est traité par Netlify Forms. Vos coordonnées, facultatives, servent uniquement à vous prévenir de la réponse.</p>"
           "<p><strong>Contacts laissés pour un document, une attestation ou des alertes</strong> : quand vous demandez un calcul en PDF, une attestation de quiz ou les alertes, et que vous cochez la case d'accord, votre prénom, votre numéro WhatsApp ou votre e-mail, votre profil et, si vous les indiquez, votre entreprise et son effectif sont enregistrés dans une base commune à impotssenegal.com, droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng, hébergée par Supabase dans l'Union européenne (Paris). Ils servent à vous envoyer ce que vous avez demandé et à vous recontacter au sujet de ces services. Ils sont conservés trois ans après votre dernier contact. Les montants de vos calculs ne sont jamais transmis.</p>"
           "<p>Vous pouvez à tout moment demander l'accès, la rectification ou la suppression de vos données, ou vous désinscrire, en écrivant à <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>. Vous pouvez aussi saisir la Commission de protection des données personnelles (CDP) du Sénégal.</p>")


def page_404():
    contenu = head("Page introuvable", "Cette page n'existe pas.", "/404.html", index=False) + "\n<body>\n" + entete("/404") + '\n<main id="contenu">' + bandeau([("/404", "Page introuvable")], "Cette page n'existe pas ou a changé d'adresse") + '<div class="conteneur page-simple"><div class="prose"><form class="cherche" action="/recherche/" method="get" role="search"><label for="q404">Chercher une fiche</label><div class="cherche-ligne"><input id="q404" name="q" type="search"><button type="submit">Chercher</button></div></form><p><a href="/">Retour à l\'accueil</a> · <a href="/fiches/">Toutes les fiches</a> · <a href="/chiffres-cles-cgi/">Chiffres clés</a></p></div></div></main>\n' + pied("/404")
    open(os.path.join(SORTIE, "404.html"), "w", encoding="utf-8").write(contenu)


def fichiers_racine():
    open(os.path.join(SORTIE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n" % (DOMAINE, c, MAJ_ISO, p) for c, p in SITEMAP) + "</urlset>\n")
    open(os.path.join(SORTIE, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /recherche/\n\nSitemap: %s/sitemap.xml\n" % DOMAINE)
    json.dump({"name": NOM, "short_name": "Impôts SN", "description": "Le Code général des impôts du Sénégal et le nouveau CGI 2026 expliqués : fiches, calculateurs, chiffres clés.", "lang": "fr-SN", "start_url": "/", "display": "standalone", "background_color": "#4A1220", "theme_color": "#4A1220",
               "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
              open(os.path.join(SORTIE, "site.webmanifest"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(SORTIE, "traffic-advice.json"), "w").write('[{\n  "user_agent": "prefetch-proxy",\n  "google_prefetch_proxy_eap": {\n    "fraction": 1.0\n  }\n}]\n')
    open(os.path.join(SORTIE, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#4A1220"/><text x="32" y="46" font-family="Arial,Helvetica,sans-serif" font-size="40" font-weight="700" text-anchor="middle" fill="#F5B800">F</text></svg>\n')
    with open(os.path.join(SORTIE, "assets", "index.js"), "w", encoding="utf-8") as fh:
        fh.write("window.SSN_INDEX=" + json.dumps(INDEX, ensure_ascii=False, separators=(",", ":")) + ";")


if __name__ == "__main__":
    for f in FICHES:
        fiche_page(f)
    theme_pages(); fiches_index(); chiffres_page(); outils_pages(); quiz_pages(); nouveau_cgi_page(); suivi_page(); accueil(); pages_simples(); page_404(); fichiers_racine()
    print("fiches", len(FICHES), "outils", len(OUTILS), "quiz", len(QUIZ), "reperes", len(REPERES), "pages", len(SITEMAP))
