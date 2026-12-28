# -*- coding: utf-8 -*-
"""Construit impotssenegal.com."""
import json, os, re, html as H
from gabarit import *  # noqa
from gabarit import WA_GROUPE
import fiches_a, fiches_b, fiches_c, fiches_maj
from sources_def import STATUT_SRC, PL45, CAL45, CM, MEFP
from outils_quiz import OUTILS, QUIZ
import annuaire
import projet45

FICHES = fiches_a.FICHES + fiches_b.FICHES + fiches_c.FICHES
_MAJ = {f["slug"]: f for f in fiches_maj.FICHES}
FICHES = projet45.appliquer([_MAJ.get(f["slug"], f) for f in FICHES] + fiches_maj.NOUVELLES)
CGI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cgi.json"), encoding="utf-8"))
ARTS = CGI["articles"]
ANNOTS = CGI["annots"]
ART_ID = {a["id"]: a for a in ARTS}

# ---- loi de finances rectificative pour 2026 (décret n° 2026-2416 du 19 novembre 2026), d'après le projet publié (art. 27 à 31)
LFR_MENTION = "Loi de finances rectificative pour 2026, mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026"
LFR_NOTE = "Texte de la loi de finances rectificative pour 2026, reproduit d'après le projet publié sur vie-publique.sn (version initiale, mise en vigueur par décret). Seul le Journal officiel fait foi."


def _lfr(aid, art_lfr, blocs, abroge=False):
    a = ART_ID[aid]
    ancien = a["blocs"]
    a["modif"] = "%s (art. %s)%s" % (LFR_MENTION, art_lfr, " : article abrogé" if abroge else "")
    a["blocs"] = blocs + [["note", LFR_NOTE], ["ancien", ancien]]


for _x in ["395", "396", "397", "398", "399", "399-bis", "399-ter"]:
    _lfr(_x, 27, [["note", "Article 27 de la LFR 2026 : « Sont abrogées les dispositions des articles 395, 396, 397, 398, 399, 399 bis et 399 ter du Code général des Impôts. »"]], abroge=True)
ART_ID["220-ter"]["titre"] = "Contribution de solidarité économique des opérateurs de monnaie électronique"
_lfr("220-ter", 29, [["p", x] for x in [
    "8) Il est institué, au profit du budget de l’Etat, une contribution progressive assise sur le chiffre d’affaires des opérateurs de transfert d’argent ou de monnaie électronique, dénommée Contribution de Solidarité économique des Opérateurs de monnaie électronique ;",
    "9) La contribution n’est pas déductible de l’impôt sur les sociétés dû par les assujettis ;",
    "10) Est assujetti tout opérateur de transfert d’argent ou de monnaie électronique effectuant des opérations de transfert ou de paiement en monnaie électronique à partir ou à destination du Sénégal ;",
    "11) La base de la contribution est constituée par la valeur ou le revenu dû sur toute prestation liée à l’activité de transfert d’argent ou de paiement en monnaie électronique effectuée par un opérateur de transfert d’argent ou de monnaie électronique ;",
    "12) Pour la liquidation de la Contribution, il est fait application d’un barème progressif tenant compte des tranches suivantes :"]]
    + [["table", ["Tranche de la base", "Taux"], [["Jusqu’à 150 000 000 000 FCFA", "8 %"], ["De 150 000 000 001 à 300 000 000 000 FCFA", "9 %"], ["Au-delà de 300 000 000 000 FCFA", "10 %"]]]]
    + [["p", x] for x in [
    "13) Le paiement de la Contribution donne lieu, chaque année, au versement de trois acomptes, chacun égal au quart du montant global dû au titre des opérations de l’année précédente et au paiement du solde.",
    "Les acomptes doivent être versés à la caisse du comptable public compétent de l’Administration fiscale.",
    "Ils doivent être acquittés : pour le premier acompte, dans les quinze premiers jours du mois de juin ; pour le deuxième acompte, dans les quinze premiers jours du mois de septembre ; pour le troisième acompte, dans les quinze premiers jours du mois de décembre.",
    "Le solde, après imputation des trois premiers acomptes, est acquitté dans les quinze premiers jours du mois de mars sur une base constituée des opérations réalisées au titre du dernier exercice clos telle que définie au (4) du présent article.",
    "14) Le contrôle et le contentieux de la Contribution de Solidarité économique des opérateurs de monnaie électronique se font dans les mêmes conditions et sous les mêmes garanties qu’en matière de taxes indirectes.",
    ]] + [["note", "La numérotation (8) à (14) et le renvoi au « (4) » sont ceux du texte publié."]])
_lfr("40", 28, [["p", "L'impôt minimum forfaitaire est dû sur le chiffre d’affaires hors taxes réalisé l'année précédant celle de l'imposition, à raison de 0,5%."], ["p", "En aucun cas :"],
    ["p", "- pour les personnes physiques ou morales immatriculées au service en charge des grandes entreprises, le montant dû ne peut être ni inférieur à un million (1 000 000) FCFA ni supérieur à dix millions (10 000 000) FCFA ;"],
    ["p", "- pour les personnes physiques ou morales immatriculées au service en charge des moyennes entreprises, le montant dû ne peut être ni inférieur à cinq cent mille (500 000) FCFA ni supérieur à cinq millions (5 000 000) FCFA ;"],
    ["p", "- pour les personnes physiques ou morales immatriculées aux services de la Direction des Services fiscaux, le montant dû ne peut être ni inférieur à deux cent cinquante mille (250 000) FCFA ni supérieur à cinq millions (5 000 000) FCFA."]])
_lfr("537", 31, [["p", x] for x in [
    "Les tarifs des droits fixes sont les suivants :", "1) duplicata par titre : 30 000 FCFA ;", "2) fusion et morcellement par titre fusionné ou créé : 20 000 FCFA ;", "3) autre inscription par titre : 5 000 FCFA.",
    "Le tarif des droits proportionnels est fixé à 0,80% pour tous les actes prévus à l’article 536 du présent Code.",
    "La radiation d’un droit d’usage à temps est assise sur le montant du loyer ou de la redevance, augmenté des charges afférentes au temps restant à courir.",
    "En cas de concession du droit de superficie par l’Etat ou de bail emphytéotique consenti par une collectivité publique ou d’aliénation d'un immeuble immatriculé, il est dû par le bénéficiaire outre les droits exigibles en vertu de cet acte, le remboursement des frais d’immatriculation liquidé, sur la base de la valeur vénale, au taux de 1%.",
    "Ce remboursement des frais d’immatriculation n’est dû qu’une seule fois pour un même immeuble, à l’occasion de la première mutation de jouissance, de la première concession du droit de superficie ou de l’aliénation de l’immeuble."]])
_a516 = ART_ID["516"]
_a516["modif"] = LFR_MENTION + " (art. 30) : timbre des quittances"
_i = next(n for n, x in enumerate(_a516["blocs"]) if x[0] == "p" and x[1].startswith("Timbre des quittances"))
_a516["blocs"] = _a516["blocs"][:_i] + [["p", "Timbre des quittances"], ["p", "Le droit de timbre des quittances est :"], ["p", "- dispensé pour les sommes comprises entre 0 et 100 000 francs ;"], ["p", "- fixé à 1% sur le montant total du paiement lorsque les sommes sont supérieures à 100 000 francs."],
    ["p", "A l’exception des imprimés utilisés par les systèmes financiers décentralisés, les reçus constatant des dépôts d’espèces effectués chez une banque, un établissement financier, un courtier en valeurs mobilières ou la Caisse des Dépôts et Consignations, sont frappés d’un droit de timbre de 200 francs."],
    ["note", "Paragraphe dans la rédaction de l'article 30 de la loi de finances rectificative pour 2026. " + LFR_NOTE], ["ancien", _a516["blocs"][_i:]]]


RACINE_CODE = "/code-general-des-impots/"


def slugify(t):
    import unicodedata
    t = unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


ROM = {"PREMIER": 1, "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12}


def niveau(h):
    m = re.match(r"(LIVRE|TITRE|CHAPITRE)\s+([A-Z]+)\s*:?\s*(.*)", h.strip(), re.I)
    if not m:
        return None
    return m.group(1).upper(), ROM.get(m.group(2).upper(), 0), m.group(3).strip()


ACC = {"benefices": "bénéfices", "societes": "sociétés", "ajoutee": "ajoutée", "activites": "activités", "foncieres": "foncières", "economique": "économique",
       "impot": "impôt", "representative": "représentative", "regime": "régime", "generales": "générales", "competent": "compétent", "speciales": "spéciales",
       "publicite": "publicité", "fonciere": "foncière", "immobiliere": "immobilière", "controle": "contrôle", "procedures": "procédures", "delais": "délais",
       "executoires": "exécutoires", "exigibilite": "exigibilité", "modalites": "modalités", "suretes": "sûretés", "sûretes": "sûretés", "penales": "pénales",
       "degrevement": "dégrèvement", "nonvaleur": "non-valeur", "alcoolises": "alcoolisés", "cafe": "café", "the": "thé", "petroliers": "pétroliers",
       "vehicules": "véhicules", "particulieres": "particulières", "cosmetiques": "cosmétiques", "a": "à", "ajoutees": "ajoutées", "deliverance": "délivrance",
       "delivrance": "délivrance", "recouvrement": "recouvrement", "assujettis": "assujettis", "proprement": "proprement", "administratifs": "administratifs",
       "juridictionnels": "juridictionnels", "reprise": "reprise", "l’administration": "l’administration", "operations": "opérations", "elements": "éléments",
       "interets": "intérêts", "privilegies": "privilégiés", "etat": "État", "deces": "décès", "mutations": "mutations", "personnes": "personnes", "superieure": "supérieure", "egale": "égale", "recuperables": "récupérables", "charcutiers": "charcutiers", "dispositions": "dispositions"}


def accents(t):
    mots = re.split(r"(\W+)", t)
    out = []
    for m in mots:
        b = ACC.get(m.lower())
        if b:
            out.append(b if m[:1].islower() or not b[:1].isalpha() else b[:1].upper() + b[1:])
        else:
            out.append(m)
    r = "".join(out)
    return r[:1].upper() + r[1:]


def plan_code():
    pages, cur = [], None
    etat = {"LIVRE": None, "TITRE": None, "CHAPITRE": None}
    for a in ARTS:
        nouveau = False
        for h in a["avant"]:
            n = niveau(h)
            if n:
                etat[n[0]] = n
                if n[0] == "LIVRE":
                    etat["TITRE"] = etat["CHAPITRE"] = None
                if n[0] == "TITRE":
                    etat["CHAPITRE"] = None
                nouveau = True
        if cur is None or nouveau:
            cur = {"livre": etat["LIVRE"], "titre": etat["TITRE"], "chapitre": etat["CHAPITRE"], "arts": []}
            pages.append(cur)
        cur["arts"].append(a)
    pages = [p for p in pages if p["arts"]]
    for p in pages:
        lv = p["livre"][1] if p["livre"] else 0
        parts = ["livre-%d" % lv] if lv else ["dispositions-preliminaires"]
        noms = []
        if p["titre"]:
            parts.append("titre-%d" % p["titre"][1]); noms.append(p["titre"][2])
        if p["chapitre"]:
            parts.append("chapitre-%d" % p["chapitre"][1]); noms.append(p["chapitre"][2])
        nom = (noms[-1] if noms else (p["livre"][2] if p["livre"] else "Dispositions préliminaires"))
        nom = accents(re.sub(r"\s+", " ", nom).strip(" .").capitalize())
        p["nom"] = nom
        p["slug"] = "-".join(parts) + "-" + "-".join(slugify(nom).split("-")[:6])
        ref = ["Livre %s" % ["", "I", "II", "III", "IV"][lv]] if lv else []
        if p["titre"]:
            ref.append("titre %s" % ["", "I", "II", "III", "IV", "V", "VI"][p["titre"][1]] if p["titre"][1] < 7 else "titre")
        if p["chapitre"]:
            ref.append("chapitre %d" % p["chapitre"][1])
        p["ref"] = ", ".join(ref) if ref else "Dispositions préliminaires"
        p["premier"], p["dernier"] = p["arts"][0], p["arts"][-1]
    return pages


PAGES_CODE = plan_code()
PAGE_DE = {a["id"]: p["slug"] for p in PAGES_CODE for a in p["arts"]}


def lib(a):
    if a.get("label"):
        return a["label"]
    return "%d%s" % (a["num"], (" " + a["suf"]) if a["suf"] else "")


def lien_art(aid, texte=None):
    if aid not in PAGE_DE:
        return texte or aid
    return '<a href="%s%s/#article-%s">%s</a>' % (RACINE_CODE, PAGE_DE[aid], aid, texte or ("art. " + aid.replace("-", " ")))
PAR_SLUG = {f["slug"]: f for f in FICHES}
OUTIL_SLUG = {o["slug"]: o for o in OUTILS}
INDEX, SITEMAP = [], []


def plain(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def resume_court(html, n):
    """Résumé coupé à la fin d'un mot, avec points de suspension."""
    t = plain(html)
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"


def mots(s):
    return len(plain(s).split())


# Pages modifiées après la dernière mise à jour générale (MAJ_ISO) : leur date exacte part dans le sitemap pour que Google les revisite.
MODIFIEES = {annuaire.CHEMIN: "2026-12-20"}
PUBLIE_ISO = "2026-12-14"  # première mise en ligne


def date_modif(c):
    """Le texte du CGI en vigueur n'a pas changé depuis la mise en ligne : sa date reste celle du 14 décembre."""
    return MODIFIEES.get(c) or (PUBLIE_ISO if c.startswith(RACINE_CODE) else MAJ_ISO)


def sm(chemin, prio="0.7"):
    SITEMAP.append((chemin, prio))


# ----------------------------------------------------------------- chiffres clés du CGI en vigueur
# (article, groupe, objet, règle, fiche)
REPERES = [
 (52, "Impôt sur le revenu", "Seuil d'exonération", "Revenu net imposable jusqu'à 630 000 FCFA : exonéré de l'impôt calculé au barème ; les retenues libératoires sur dividendes et intérêts restent dues", "impot-sur-le-revenu-bareme-parts"),
 (173, "Impôt sur le revenu", "Barème", "0 %, 20 %, 30 %, 35 %, 37 %, 40 % puis 43 % au-delà de 50 millions", "impot-sur-le-revenu-bareme-parts"),
 (174, "Impôt sur le revenu", "Parts et réduction pour charges de famille", "De 10 % (1,5 part) à 45 % (5 parts), avec minimum et maximum ; 5 parts au plus", "impot-sur-le-revenu-bareme-parts"),
 (168, "Impôt sur le revenu", "Abattement sur salaires", "30 %, plafonné à 900 000 FCFA par an", "salaire-retenue-a-la-source-abattement-30"),
 (164, "Impôt sur le revenu", "Abattement sur pensions", "40 %, au moins 1 800 000 FCFA", "salaire-retenue-a-la-source-abattement-30"),
 (185, "Impôt sur le revenu", "Reversement des retenues sur salaires", "Dans les 15 premiers jours du mois suivant ; trimestriellement (15 premiers jours de janvier, avril, juillet et octobre) pour les employeurs au réel simplifié ou à la CGU et lorsque les retenues mensuelles ne dépassent pas 20 000 FCFA", "salaire-retenue-a-la-source-abattement-30"),
 (68, "Revenus fonciers", "Déduction forfaitaire", "30 % des loyers bruts", "revenus-fonciers-loyers-cgf"),
 (75, "Revenus fonciers", "Contribution globale foncière", "Sur option, pour les personnes physiques dont les loyers bruts annuels prévisionnels ne dépassent pas 30 millions ; minimum 30 000 FCFA (art. 78)", "revenus-fonciers-loyers-cgf"),
 (201, "Retenues à la source", "Retenue sur loyers", "5 % HT ; pas de retenue sous 150 000 FCFA de loyer mensuel", "retenues-a-la-source-prestataires-loyers"),
 (200, "Retenues à la source", "Retenue sur prestations de services", "5 % HT dès 25 000 FCFA par facture, sur les prestations payées à des personnes physiques résidentes non imposées au réel (hôteliers et restaurateurs exclus)", "retenues-a-la-source-prestataires-loyers"),
 (212, "Retenues à la source", "Retenue sur les sommes versées par les établissements de soins privés aux professions médicales et paramédicales non salariées", "10 % HT, libératoire de l'impôt sur le revenu", "professions-liberales-retenue-a-la-source"),
 (267, "Employeurs", "Contribution forfaitaire à la charge des employeurs", "3 % de la masse salariale", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 (263, "Employeurs", "Exonérations de CFCE", "Entreprises nouvelles hors grandes entreprises : 3 ans ; 50 emplois CDI créés : 3 ans", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 (135, "Petites entreprises", "Seuil de la CGU", "Chiffre d'affaires TTC jusqu'à 50 millions", "contribution-globale-unique-cgu"),
 (141, "Petites entreprises", "Taux de la CGU", "2 % (commerce, minimum 25 000) ; 5 % (services, minimum 30 000)", "contribution-globale-unique-cgu"),
 (130, "Petites entreprises", "Réel simplifié", "De 50 à 100 millions de chiffre d'affaires", "regimes-imposition-entreprises-reel"),
 (126, "Petites entreprises", "Réel normal", "Au-delà de 100 millions ; activités immobilières sans seuil", "regimes-imposition-entreprises-reel"),
 (633, "Petites entreprises", "Déclaration d'existence", "Dans les 20 jours du début d'activité", "regimes-imposition-entreprises-reel"),
 (36, "Sociétés", "Impôt sur les sociétés", "30 % du bénéfice imposable", "impot-sur-les-societes-imf-acomptes"),
 (40, "Sociétés", "Impôt minimum forfaitaire", "0,5 % du chiffre d'affaires HT ; depuis la LFR 2026, de 1 à 10 millions (grandes entreprises), 500 000 à 5 millions (moyennes), 250 000 à 5 millions (autres)", "impot-sur-les-societes-imf-acomptes"),
 (16, "Sociétés", "Report des déficits", "Jusqu'au 3e exercice suivant", "impot-sur-les-societes-imf-acomptes"),
 (214, "Sociétés", "Acomptes et solde", "15 premiers jours de février, 30 avril, solde au 15 juin", "impot-sur-les-societes-imf-acomptes"),
 (252, "Sociétés", "Crédit d'impôt pour investissement", "40 % (création) ou 30 % (extension), dans la limite de 50 % du bénéfice, 70 % hors Dakar", "investissement-avantages-fiscaux"),
 (369, "TVA", "Taux", "18 % ; 10 % pour l'hébergement touristique agréé", "tva-taux-declaration-facture-electronique"),
 (363, "TVA", "Exigibilité", "Au plus tard le 15 du mois suivant", "tva-taux-declaration-facture-electronique"),
 (390, "TVA", "Remboursement de crédit", "Crédit d'au moins 500 000 FCFA", "tva-taux-declaration-facture-electronique"),
 (472, "Enregistrement", "Ventes et mutations", "Ventes d'immeubles et de fonds de commerce, mutations par décès : 5 % ; ventes de meubles et échanges d'immeubles : 3 % ; mutations à titre gratuit entre époux et en ligne directe : 2 % (donations après abattement de 50 %, art. 468-19) ; autres donations : 10 % ; ventes de logements sociaux par un promoteur agréé : 1 %", "droits-enregistrement-vente-immeuble"),
 (464, "Enregistrement", "Délais", "Acte notarié d'immeuble : 10 jours ; succession : 1 an", "droits-enregistrement-vente-immeuble"),
 (468, "Enregistrement", "Abattement sur succession", "200 millions de FCFA", "succession-donation-droits"),
 (516, "Enregistrement", "Timbre des quittances", "Dispense jusqu'à 100 000 FCFA, 1 % du total au-delà (LFR 2026)", "timbre-quittances-paiement-especes"),
 (220, "Retenues à la source", "Contribution des opérateurs de monnaie électronique (art. 220 ter)", "8 %, 9 % puis 10 % du chiffre d'affaires (LFR 2026) ; taxe de 0,5 % sur les transferts abrogée", "mobile-money-code-marchand-transferts-impots"),
 (285, "Foncier", "Résidence principale", "Exonérée pour la part de la valeur locative qui ne dépasse pas 1 500 000 FCFA, pour un seul immeuble occupé par le propriétaire ; pensionné : exonération si ses revenus nets de l'année précédente n'excèdent pas 1 800 000 FCFA", "contribution-fonciere-impot-sur-les-proprietes"),
 (556, "Foncier", "Plus-value immobilière", "15 % (terrain non bâti ou insuffisamment bâti) ou 10 %, sur les terrains, bâtis ou non, et les droits réels immobiliers ; la cession directe d'un fonds de commerce n'est pas visée", "plus-value-immobiliere"),
 (551, "Véhicules", "Taxe spéciale sur les voitures particulières des sociétés", "50 000 FCFA (4 CV au plus), 100 000 FCFA (5 à 11 CV), 200 000 FCFA (plus de 11 CV) par an, due par les sociétés ayant leur siège au Sénégal, les établissements publics industriels et commerciaux et les sociétés étrangères passibles de l'IS ; les particuliers n'en sont pas redevables (art. 550)", "taxe-vehicules-de-societes-tvs"),
 (537, "Enregistrement", "Publicité foncière", "Droits fixes 30 000 / 20 000 / 5 000 FCFA, 0,80 % proportionnel, remboursement des frais d'immatriculation à 1 % (LFR 2026)", "droits-enregistrement-vente-immeuble"),
 (549, "Véhicules", "Taxe annuelle sur les véhicules et engins à moteur", "Incluse dans le prix du carburant : 1 000 FCFA par hectolitre dans la taxe sur les produits pétroliers (art. 444 et 549)", "vehicules-vignette-taxe-importation"),
 (589, "Contrôle et recours", "Durée de la vérification", "12 mois ; 4 mois si le chiffre d'affaires ou les dépenses sont inférieurs à 1 milliard HT pour chacune des années vérifiées ; prorogations prévues par l'article", "controle-fiscal-verification-delais"),
 (294, "Foncier", "Contribution foncière des propriétés bâties", "5 % de la valeur locative", "contribution-fonciere-impot-sur-les-proprietes"),
 (611, "Contrôle et recours", "Réponse au redressement", "30 jours ; le silence vaut acceptation", "controle-fiscal-verification-delais"),
 (627, "Contrôle et recours", "Délai de reprise", "4 ans ; 10 ans en cas d'activité occulte (art. 629)", "controle-fiscal-verification-delais"),
 (637, "Contrôle et recours", "Conservation des documents", "10 ans", "controle-fiscal-verification-delais"),
 (665, "Contrôle et recours", "Intérêts de retard", "5 % puis 0,5 % par mois ; 10 % pour les impôts locaux", "penalites-interets-de-retard"),
 (671, "Contrôle et recours", "Pénalités", "25 %, 50 % ou 100 % selon le manquement ; doublées en récidive", "penalites-interets-de-retard"),
 (707, "Contrôle et recours", "Recours hiérarchique", "2 mois ; réponse en 3 mois, silence vaut rejet (art. 708)", "recours-reclamation-remise-gracieuse"),
 (709, "Contrôle et recours", "Recours au tribunal", "2 mois après le rejet", "recours-reclamation-remise-gracieuse"),
]
REP_ARTS = {r[0] for r in REPERES}
LIB_REP = {212: "212 ter", 551: "550 et 551"}


def autoliens(html):
    """Relie « art. N » (et « art. N bis ») à l'article du CGI publié sur le site."""
    morceaux = re.split(r"(<[^>]+>)", html)
    dans_a = 0
    for i, m in enumerate(morceaux):
        if m.startswith("<"):
            if re.match(r"<a[\s>]", m):
                dans_a += 1
            elif m.startswith("</a"):
                dans_a = max(0, dans_a - 1)
            continue
        if dans_a:
            continue
        def rep(x):
            aid = x.group(1) + ("-" + x.group(2) if x.group(2) else "")
            return lien_art(aid, x.group(0)) if aid in PAGE_DE else x.group(0)
        morceaux[i] = re.sub(r"\bart\. (\d+)(?: (bis|ter|quater|quinquies|sexies))?\b", rep, m)
    return "".join(morceaux)


def refs_fiche(f):
    t = f["arts"] + " " + f["corps"] + " " + f["essentiel"] + " " + " ".join(r for _, r in f["faq"])
    out = set()
    for m in re.finditer(r"(?:art\.|articles?) ((?:\d+(?: (?:bis|ter|quater|quinquies))?(?:\s?,\s?|\set\s|\sà\s)?)+)", t):
        seg = m.group(1)
        for a, b in re.findall(r"(\d+)\sà\s(\d+)", seg):
            out.update(str(x) for x in range(int(a), int(b) + 1))
        for n, sf in re.findall(r"(\d+)(?: (bis|ter|quater|quinquies))?", seg):
            out.add(n + ("-" + sf if sf else ""))
    return {x for x in out if x in PAGE_DE}


# ----------------------------------------------------------------- liens vers les sites frères, par fiche ou outil
DD, SS, KJ, YO = "https://droitdutravailsenegal.com", "https://securitesocialesenegal.com", "https://keur-jang.com", "https://yoonrh.com"
FRERES = {
 "salaire-retenue-a-la-source-abattement-30": [(DD + "/fiches/calcul-salaire-brut-net/", "Du salaire brut au salaire net", "Droit du travail Sénégal"), (DD + "/outils/simulateur-salaire-net/", "Simulateur de salaire net et coût employeur", "Droit du travail Sénégal"), (SS + "/fiches/taux-cotisations-sociales-ipres-css-ipm/", "Taux des cotisations IPRES, CSS, IPM", "Sécurité sociale Sénégal")],
 "trimf-taxe-representative-minimum-fiscal": [(DD + "/fiches/bulletin-paie-paiement-salaire/", "Le bulletin de paie et le paiement du salaire", "Droit du travail Sénégal"), (DD + "/fiches/calcul-salaire-brut-net/", "Du salaire brut au salaire net", "Droit du travail Sénégal")],
 "impot-sur-le-revenu-bareme-parts": [(DD + "/outils/simulateur-salaire-net/", "Simulateur de salaire net", "Droit du travail Sénégal"), (SS + "/fiches/allocations-familiales-enfants-age/", "Allocations familiales : enfants et âge", "Sécurité sociale Sénégal")],
 "avantages-en-nature-logement-voiture-salaire": [(SS + "/fiches/assiette-cotisations-salaire-soumis/", "Les avantages en nature dans l'assiette des cotisations", "Sécurité sociale Sénégal"), (DD + "/fiches/primes-indemnites-panier-anciennete/", "Primes et indemnités", "Droit du travail Sénégal")],
 "pension-retraite-impot-sur-le-revenu": [(SS + "/fiches/retraite-ipres-age-delai-de-stage/", "Retraite IPRES : âge et délai de stage", "Sécurité sociale Sénégal"), (SS + "/outils/droit-pension-retraite/", "Calculer son droit à pension", "Sécurité sociale Sénégal"), (DD + "/fiches/depart-retraite-indemnite/", "Départ à la retraite : l'indemnité", "Droit du travail Sénégal")],
 "employeur-obligations-declaration-annuelle-salaires": [(DD + "/fiches/obligations-employeur-declarations/", "Toutes les obligations de l'employeur, mois par mois", "Droit du travail Sénégal"), (SS + "/fiches/declaration-nominative-paiement-cotisations/", "Déclaration nominative et paiement des cotisations", "Sécurité sociale Sénégal"), (SS + "/fiches/immatriculation-employeur-affiliation-salaries/", "Immatriculation de l'employeur", "Sécurité sociale Sénégal")],
 "salaires-moins-de-30-ans-contribution-forfaitaire": [(DD + "/fiches/contrat-de-travail-cdi-cdd-formalites/", "Contrat de travail : CDI, CDD, formalités", "Droit du travail Sénégal"), (SS + "/fiches/taux-cotisations-sociales-ipres-css-ipm/", "Taux des cotisations sociales", "Sécurité sociale Sénégal"), (DD + "/fiches/contrat-de-stage/", "Le contrat de stage", "Droit du travail Sénégal")],
 "diaspora-senegalais-de-l-exterieur-impots": [(SS + "/fiches/senegalais-exterieur-etrangers-securite-sociale/", "Sénégalais de l'extérieur et sécurité sociale", "Sécurité sociale Sénégal"), (SS + "/fiches/remboursement-cotisations-retraite/", "Remboursement des cotisations retraite", "Sécurité sociale Sénégal")],
 "independant-quel-regime-imposition": [(SS + "/fiches/travailleurs-independants-securite-sociale/", "Indépendants et sécurité sociale", "Sécurité sociale Sénégal"), (KJ + "/formations/creer-son-site-web-avec-ia", "Formation : créer son site web avec l'IA", "Keur Jàng")],
 "professions-liberales-bnc-declaration-controlee": [(SS + "/fiches/travailleurs-independants-securite-sociale/", "Indépendants et sécurité sociale", "Sécurité sociale Sénégal")],
 "contribution-globale-unique-cgu": [(SS + "/fiches/tres-petites-entreprises-mecanismes-simplifies/", "Très petites entreprises : mécanismes simplifiés", "Sécurité sociale Sénégal"), (SS + "/fiches/travailleurs-independants-securite-sociale/", "Indépendants et sécurité sociale", "Sécurité sociale Sénégal")],
 "declaration-existence-ninea-obligations": [(SS + "/fiches/immatriculation-employeur-affiliation-salaries/", "Immatriculation de l'employeur à la sécurité sociale", "Sécurité sociale Sénégal"), (DD + "/fiches/embauche-travailleur-etranger/", "Embaucher un travailleur étranger", "Droit du travail Sénégal")],
 "creer-une-societe-droits-d-enregistrement-statuts": [(SS + "/fiches/immatriculation-employeur-affiliation-salaries/", "Immatriculer l'entreprise à la sécurité sociale", "Sécurité sociale Sénégal"), (DD + "/fiches/contrat-de-travail-cdi-cdd-formalites/", "Embaucher : contrat et formalités", "Droit du travail Sénégal")],
 "penalites-interets-de-retard": [(SS + "/fiches/majorations-retard-penalites-cotisations/", "Majorations de retard sur les cotisations", "Sécurité sociale Sénégal"), (SS + "/outils/calcul-majorations-de-retard/", "Calculer les majorations de cotisations", "Sécurité sociale Sénégal")],
 "controle-fiscal-verification-delais": [(SS + "/fiches/controles-sanctions-fraude/", "Contrôles et sanctions en sécurité sociale", "Sécurité sociale Sénégal"), (SS + "/fiches/taxation-office-contestation/", "Taxation d'office et contestation", "Sécurité sociale Sénégal")],
 "recours-reclamation-remise-gracieuse": [(SS + "/fiches/mise-en-demeure-contrainte-opposition/", "Mise en demeure, contrainte, opposition", "Sécurité sociale Sénégal"), (DD + "/fiches/conciliation-inspection-tribunal-du-travail/", "Conciliation et tribunal du travail", "Droit du travail Sénégal")],
 "succession-donation-droits": [(DD + "/fiches/deces-salarie-droits-heritiers/", "Décès d'un salarié : droits des héritiers", "Droit du travail Sénégal"), (SS + "/fiches/pension-de-reversion-veuve-veuf/", "Pension de réversion", "Sécurité sociale Sénégal")],
 "dividendes-interets-epargne-impot": [(KJ + "/formations/piloter-ia-organisation", "Formation : piloter l'IA dans son organisation", "Keur Jàng")],
 "taxe-vehicules-de-societes-tvs": [(DD + "/fiches/indemnite-transport/", "L'indemnité de transport", "Droit du travail Sénégal")],
 "economie-numerique-plateformes-etrangeres": [(KJ + "/formations/reseaux-sociaux-linkedin", "Formation : réseaux sociaux et LinkedIn", "Keur Jàng"), (KJ + "/formations/demarrer-avec-ia-generative", "Formation : démarrer avec l'IA générative", "Keur Jàng")],
 "secteur-informel-nouveau-cgi": [(SS + "/fiches/travailleurs-independants-securite-sociale/", "Indépendants et sécurité sociale", "Sécurité sociale Sénégal"), (SS + "/fiches/tres-petites-entreprises-mecanismes-simplifies/", "Très petites entreprises", "Sécurité sociale Sénégal")],
 "nouveau-cgi-ce-qui-change-pour-vous": [(DD + "/nouveau-code-du-travail-2026/", "Le nouveau Code du travail 2026", "Droit du travail Sénégal"), (SS + "/nouveau-code-securite-sociale-2026/", "Le nouveau Code de la sécurité sociale 2026", "Sécurité sociale Sénégal"), (KJ + "/certification-code-du-travail-2026", "Certification Code du travail 2026", "Keur Jàng")],
}
FRERES_OUTILS = {
 "calcul-impot-sur-le-revenu-salaire": [(DD + "/outils/simulateur-salaire-net/", "Salaire net et coût employeur complet", "Droit du travail Sénégal"), (SS + "/outils/calcul-cotisations-sociales/", "Calcul des cotisations sociales", "Sécurité sociale Sénégal")],
 "calcul-cfce-contribution-forfaitaire-employeurs": [(SS + "/outils/calcul-cotisations-sociales/", "Calcul des cotisations sociales", "Sécurité sociale Sénégal"), (DD + "/outils/simulateur-salaire-net/", "Coût employeur d'un salaire", "Droit du travail Sénégal")],
 "calcul-impot-pension-retraite": [(SS + "/outils/droit-pension-retraite/", "Droit à pension de retraite", "Sécurité sociale Sénégal"), (DD + "/outils/calcul-indemnite-retraite/", "Indemnité de départ à la retraite", "Droit du travail Sénégal")],
 "calcul-avantages-en-nature": [(SS + "/fiches/assiette-cotisations-salaire-soumis/", "Avantages en nature et cotisations", "Sécurité sociale Sénégal")],
 "calcul-interets-de-retard-impots": [(SS + "/outils/calcul-majorations-de-retard/", "Majorations de retard sur les cotisations", "Sécurité sociale Sénégal")],
 "calcul-delais-controle-et-recours": [(DD + "/outils/lettres-disciplinaires/", "Générateur de lettres disciplinaires", "Droit du travail Sénégal")],
}


def freres_bloc(liste, chemin):
    if not liste:
        return ""
    li = "".join('<li><a href="%s" rel="noopener"><strong>%s</strong><span>%s</span></a></li>' % (e(utm(u, "contenu", chemin)), e(t), e(site)) for u, t, site in liste)
    return '<section class="freres"><h2>Sur nos sites frères</h2><ul>%s</ul></section>' % li


# ----------------------------------------------------------------- fiches
def carte_fiche(f):
    return '<a href="/fiches/%s/"><small>%s</small>%s</a>' % (f["slug"], THEME_NOM[f["theme"]], e(f["court"]))


# Fiches où le lecteur est un indépendant ou un petit commerçant : Sama Kaye à la place de Yoon RH.
KAYE_FICHES = {
    "contribution-globale-unique-cgu", "independant-quel-regime-imposition", "declaration-existence-ninea-obligations",
    "regimes-imposition-entreprises-reel", "secteur-informel-nouveau-cgi", "retenues-a-la-source-prestataires-loyers",
    "professions-liberales-bnc-declaration-controlee", "professions-liberales-retenue-a-la-source", "mobile-money-code-marchand-transferts-impots",
    "tva-taux-declaration-facture-electronique", "contribution-economique-locale-cel", "timbre-quittances-paiement-especes",
}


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
    if f["slug"] in annuaire.FICHES_LIEES:
        main += annuaire.lien_fiche() + "\n"
    main += (kaye_aside(chemin) if f["slug"] in KAYE_FICHES else yoon_aside(chemin) if employeur else kj_aside(chemin)) + "\n"
    if f["theme"] in ("employeurs", "reforme-2026"):
        main += studio_aside(chemin) + "\n"
    main += '<section class="faq"><h2 id="faq">Questions fréquentes</h2>%s</section>\n' % faq
    main += alertes(depuis) + "\n"
    main += '<section><h2 id="sources">Sources</h2><ul class="sources">%s</ul></section>\n' % sources
    main += '<section><h2>Voir aussi</h2><div class="voir">%s</div></section>\n' % voir
    main += freres_bloc(FRERES.get(f["slug"]), chemin) + "\n"
    main += partage(f["h1"], chemin, depuis) + "\n" + avertissement() + "\n</article>\n"
    main += '<aside class="cote"><div class="cote-colle"><nav class="sommaire" aria-label="Sommaire"><b>Dans cette fiche</b><ol>%s</ol></nav>%s' % (sommaire, mini)
    if f["slug"] in KAYE_FICHES:
        main += kaye_cote(chemin)
    else:
        main += '<div class="yoon-cote"><p class="yoon-sur">%sYoon RH</p><strong>Un registre du personnel exact avant chaque déclaration</strong><p class="yoon-cote-prix">30 jours d\'essai complet, sans carte</p><a class="yoon-btn" href="%s" rel="noopener">Créer mon espace %s</a></div>' % (YOON_LOGO, e(utm("https://yoonrh.com/gestion?espace=reel", "yoon-cote", chemin)), ICONES["fleche"])
    main += "</div></aside>\n</div>"
    jsonld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": f["h1"], "description": f["desc"], "dateModified": MAJ_ISO, "datePublished": PUBLIE_ISO,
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
        cartes = "".join('<a class="carte" href="/fiches/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Lire la fiche</span></a>' % (f["slug"], ICONES[ic], e(f["h1"]), e(resume_court(f["essentiel"], 150))) for f in fs)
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
                   "Chaque fiche présente d'abord le Code général des impôts en vigueur, article par article, puis, dans un encadré distinct, ce que prévoit le projet de nouveau CGI, avec ses propres articles.")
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
            rows += '<tr%s><td><b>Art. %s</b></td><td>%s</td><td>%s</td><td><a href="/fiches/%s/">Fiche</a></td></tr>' % (ident, LIB_REP.get(a, str(a)), e(objet), e(regle), fiche)
        html += '<h2 id="%s">%s</h2><div class="table-defile"><table><thead><tr><th>Article</th><th>Objet</th><th>Règle en vigueur</th><th></th></tr></thead><tbody>%s</tbody></table></div>' % (
            re.sub(r"[^a-z]+", "-", plain(g).lower().encode("ascii", "ignore").decode()).strip("-"), g, rows)
    main = bandeau([(chemin, "Chiffres clés")], "Les chiffres clés du Code général des impôts en vigueur",
                   etiquette("%d repères" % len(REPERES), "livre") + etiquette("CGI, édition DGID de janvier 2025", "ok") + etiquette("Mis à jour le " + MAJ, "cal"),
                   "Taux, seuils et délais du Code général des impôts actuellement applicable, avec l'article qui les fixe et la fiche qui les explique. Ils s'appliquent jusqu'à leur modification par une loi publiée au Journal officiel, qu'il s'agisse du nouveau CGI ou d'une loi de finances. Dernière relecture de ces chiffres : 14 décembre 2026, sur le CGI de janvier 2025 et la loi n° 2025-17.")
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<p class="encart">Ces chiffres viennent de l\'édition annotée du CGI publiée par la DGID (mise à jour de janvier 2025), complétée des changements de la loi n° 2025-17 quand nous les avons identifiés. Une loi de finances postérieure peut avoir modifié l\'un de ces chiffres sans que nous l\'ayons relevé. Seul le texte publié au Journal officiel fait foi. Une erreur ? <a href="/poser-une-question/?depuis=chiffres-cles">Signalez-la</a>.</p>'
    main += html + alertes("chiffres-cles") + "</div></div>"
    page(chemin, "Chiffres clés du Code général des impôts du Sénégal : taux, seuils, délais (CGI 2026)", "Tous les taux, seuils et délais du CGI sénégalais en vigueur : impôt sur le revenu, CGU, IS, TVA, CFCE, enregistrement, foncier, contrôle, avec l'article de référence.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Legislation", "name": "Code général des impôts du Sénégal", "legislationIdentifier": "Loi n° 2012-31", "legislationDate": "2012-12-31", "legislationJurisdiction": "SN", "inLanguage": "fr"}])
    sm(chemin, "0.9")
    INDEX.append({"t": "Chiffres clés du CGI en vigueur", "u": chemin, "y": "page", "l": "Repères", "k": "taux seuils delais articles cgi chiffres bareme", "r": "Taux, seuils et délais du CGI, article par article."})
    for a, g, objet, regle, fiche in REPERES:
        INDEX.append({"t": "Art. %s : %s" % (LIB_REP.get(a, str(a)), objet), "u": "%s#art-%d" % (chemin, a), "y": "article", "n": a, "l": "CGI, " + g, "k": objet, "r": regle})



# ----------------------------------------------------------------- texte du CGI
REFS = {f["slug"]: refs_fiche(f) for f in FICHES}


def renvois(t):
    """« article 173 », « articles 185 et 186 », « l'article 212 ter » : liens internes au Code."""
    def un(n, sf):
        aid = n + ("-" + sf if sf else "")
        return lien_art(aid, n + (" " + sf if sf else "")) if aid in PAGE_DE else n + (" " + sf if sf else "")
    pat = r"\b(articles?) (\d+)(?: (bis|ter|quater|quinquies|sexies))?((?:(?:, | et | à )\d+(?: (?:bis|ter|quater|quinquies|sexies))?)*)(?! de la loi| du Code du travail| de l'Acte| de la Loi| du Code des)"
    def rep(m):
        out = m.group(1) + " " + un(m.group(2), m.group(3))
        for sep, n, sf in re.findall(r"(, | et | à )(\d+)(?: (bis|ter|quater|quinquies|sexies))?", m.group(4)):
            out += sep + un(n, sf)
        return out
    return re.sub(pat, rep, t)


def bloc_html(b):
    if b[0] == "p":
        return "<p>%s</p>" % renvois(e(b[1]))
    if b[0] == "note":
        return '<p class="encart">%s</p>' % e(b[1])
    if b[0] == "table":
        return '<div class="table-defile"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
            "".join("<th>%s</th>" % e(h) for h in b[1]), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % e(c) for c in r) for r in b[2]))
    if b[0] == "ancien":
        return '<details class="annot"><summary>%s Rédaction antérieure, pour mémoire</summary>%s</details>' % (ICONES["livre"], "".join(bloc_html(x) for x in b[1]))
    if b[0] == "annot":
        t = ANNOTS[b[1]]
        ls = [l.strip() for l in t.split("\n") if l.strip()]
        titre = ls.pop(0) if ls else "Texte d'application"
        while ls and ls[0][:1].islower():
            titre += " " + ls.pop(0)
        corps = []
        for l in ls:
            if corps and not corps[-1].startswith(("-", "•")) and not re.search(r"[\.:;»!?]$", corps[-1]) and (l[:1].islower() or (len(corps[-1]) > 70 and not re.match(r"^([-•]|\d|Article|[A-Z]\.|[IVX]+\.)", l))):
                corps[-1] += " " + l
            else:
                corps.append(l)
        return '<details class="annot"><summary>%s Texte d\'application : %s</summary>%s<p class="note-source">Reproduit dans l\'édition annotée du CGI publiée par la DGID. Ce texte n\'a pas valeur de loi.</p></details>' % (
            ICONES["livre"], e(titre[:220]), "".join("<p>%s</p>" % e(x) for x in corps))
    return ""


def article_html(a):
    titre = a["label"] if a.get("label") else ("Article premier" if (a["num"], a["suf"]) == (1, "") else "Article " + lib(a))
    sous = "".join('<p class="code-intertitre">%s</p>' % e(h) for h in a["avant"] if not niveau(h))
    meta = ""
    if a["refs"]:
        meta += '<p class="note-source">Rédaction issue de : %s</p>' % e(" ; ".join(a["refs"]))
    if a["modif"]:
        src_mod = "Voir la page de veille fiscale." if "rectificative" in a["modif"] else "Texte du Journal officiel n° 7853 du 2 octobre 2025."
        meta += '<p class="note-source"><span class="etiquette etiquette-ok">%s</span> %s</p>' % (e(a["modif"]), src_mod)
    lie = sorted([f for f in FICHES if a["id"] in REFS[f["slug"]]], key=lambda f: f["slug"])
    fiches = ('<p class="art-fiches">Expliqué dans : %s</p>' % ", ".join('<a href="/fiches/%s/">%s</a>' % (f["slug"], e(f["court"])) for f in lie[:4])) if lie else ""
    return '%s<section class="article-code" id="article-%s"><h3><a href="#article-%s">%s</a> <span>%s</span></h3>%s%s%s</section>' % (
        sous, a["id"], a["id"], titre, e(a["titre"]), meta, "".join(bloc_html(b) for b in a["blocs"]), fiches)


def code_pages():
    racine = RACINE_CODE
    livres, liste = [], ""
    for p in PAGES_CODE:
        lv = p["livre"][2] if p["livre"] else "Dispositions préliminaires"
        if lv not in livres:
            livres.append(lv)
            liste += "<h2>%s</h2><div class=\"cartes\">" % e(accents(lv.capitalize())) if len(livres) == 1 else "</div><h2>%s</h2><div class=\"cartes\">" % e(accents(lv.capitalize()))
        liste += '<a class="carte" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s. Articles %s à %s.</span><span class="plus">Lire</span></a>' % (racine, p["slug"], ICONES["livre"], e(p["nom"]), e(p["ref"]), lib(p["premier"]), lib(p["dernier"]))
    liste += "</div>"
    main = bandeau([(racine, "Le CGI article par article")], "Le Code général des impôts, article par article",
                   etiquette("Loi n° 2012-31 du 31 décembre 2012", "art") + etiquette("%d articles" % len(ARTS), "livre") + etiquette("À jour de la loi n° 2025-17", "ok"),
                   "Le texte intégral du Code général des impôts en vigueur, tel que publié par la DGID (édition annotée de janvier 2025), complété des modifications de la loi n° 2025-17 du 27 septembre 2025. Chaque article a son lien direct et renvoie aux fiches qui l'expliquent.")
    main += '<div class="conteneur page-simple"><form class="cherche cherche-code" action="/recherche/" method="get" role="search"><label for="q-code">Aller à un article ou chercher un mot</label><div class="cherche-ligne"><input id="q-code" name="q" type="search" placeholder="Ex. : article 173, CGU, timbre"><button type="submit">Chercher</button></div></form>'
    main += '<p class="encart">Texte reproduit d\'après l\'édition annotée du CGI publiée par la Direction générale des impôts et des domaines (mise à jour de janvier 2025), complétée des articles créés ou modifiés par la loi n° 2025-17 (Journal officiel n° 7853 du 2 octobre 2025). Une loi de finances postérieure peut avoir modifié certains articles. Les tableaux sont simplifiés pour la lecture. Seul le texte publié au Journal officiel fait foi. Ce Code sera remplacé par le nouveau CGI dès sa publication : <a href="/suivi-du-projet-de-loi/">suivre le projet de loi</a>.</p>'
    main += '<div class="prose">%s</div>' % liste
    main += alertes("code") + "</div>"
    page(racine, "Code général des impôts du Sénégal : texte intégral article par article (CGI 2026)", "Texte intégral du Code général des impôts du Sénégal (loi n° 2012-31 modifiée), à jour de la loi n° 2025-17 : impôt sur le revenu, IS, TVA, enregistrement, procédures, article par article.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Legislation", "name": "Code général des impôts du Sénégal", "legislationIdentifier": "Loi n° 2012-31", "legislationDate": "2012-12-31", "legislationJurisdiction": "SN", "inLanguage": "fr"}])
    sm(racine, "0.9")
    INDEX.append({"t": "Code général des impôts : texte intégral", "u": racine, "y": "code", "l": "Texte officiel", "k": "code general des impots texte integral articles loi 2012-31 cgi", "r": "Le CGI en vigueur, article par article."})
    code_idx = []
    for i, p in enumerate(PAGES_CODE):
        chemin = racine + p["slug"] + "/"
        arts = "".join(article_html(a) for a in p["arts"])
        nav = '<nav class="code-nav">%s%s</nav>' % (
            ('<a href="%s%s/">‹ %s</a>' % (racine, PAGES_CODE[i - 1]["slug"], e(PAGES_CODE[i - 1]["nom"]))) if i else "<span></span>",
            ('<a href="%s%s/">%s ›</a>' % (racine, PAGES_CODE[i + 1]["slug"], e(PAGES_CODE[i + 1]["nom"]))) if i < len(PAGES_CODE) - 1 else "")
        sommaire = "".join('<li><a href="#article-%s"><b>%s</b> %s</a></li>' % (a["id"], lib(a), e(a["titre"])) for a in p["arts"])
        fil = [(racine, "Le CGI"), (chemin, e(p["nom"]))]
        main = bandeau(fil, e(p["nom"]), etiquette(e(p["ref"]), "art") + etiquette("Articles %s à %s" % (lib(p["premier"]), lib(p["dernier"])), "livre") + etiquette("Texte de la DGID", "ok"))
        main += '<div class="conteneur grille-fiche"><article class="article code-texte">%s%s%s<p class="avertissement">Texte reproduit d\'après l\'édition annotée du CGI publiée par la DGID (janvier 2025) et la loi n° 2025-17. Seul le texte publié au Journal officiel fait foi. Une coquille ? <a href="/poser-une-question/?depuis=code-%s">Signalez-la</a>.</p>%s</article>' % (nav, arts, nav, p["slug"][:40], kj_aside(chemin))
        main += '<aside class="cote"><div class="cote-colle"><nav class="sommaire sommaire-code" aria-label="Articles"><b>Articles de cette partie</b><ol>%s</ol></nav></div></aside></div>' % sommaire
        page(chemin, "CGI Sénégal, %s (art. %s à %s)" % (p["nom"], lib(p["premier"]), lib(p["dernier"])), "Texte intégral des articles %s à %s du Code général des impôts du Sénégal : %s." % (lib(p["premier"]), lib(p["dernier"]), p["nom"]), main, jsonld=[fil_jsonld(fil)])
        sm(chemin, "0.6")
        for a in p["arts"]:
            texte = plain(" ".join(b[1] for b in a["blocs"] if b[0] == "p"))
            code_idx.append({"t": ("%s %s%s" % ("" if a.get("label") else "Article", lib(a), (" : " + a["titre"]) if a["titre"] else "")).strip(), "u": "%s#article-%s" % (chemin, a["id"]), "y": "article", "n": a["num"], "l": "CGI, " + p["nom"], "k": a["titre"] + " " + p["nom"], "r": texte[:400]})
    with open(os.path.join(SORTIE, "assets", "code-index.js"), "w", encoding="utf-8") as fh:
        fh.write("window.SSN_CODE=" + json.dumps(code_idx, ensure_ascii=False, separators=(",", ":")) + ";")


# ----------------------------------------------------------------- modèles de lettres
LETTRES = [
 ("recours", "Recours hiérarchique après un contrôle fiscal", "Vous contestez, sur un point de droit, une imposition établie après un contrôle. À déposer dans les deux mois de la notification du titre de perception, avec les copies de la procédure contestée.", "art. 707 et 708", "recours-reclamation-remise-gracieuse"),
 ("remise", "Demande de remise ou de modération (remise gracieuse)", "Vous reconnaissez devoir l'impôt mais votre situation ne vous permet pas de le payer. Un versement préalable au comptable (effort fiscal) et la copie du titre exécutoire sont obligatoires.", "art. 706", "recours-reclamation-remise-gracieuse"),
 ("restitution", "Réclamation en restitution d'un impôt payé à tort", "Vous avez payé trop ou par erreur. En règle générale, dans les deux ans du paiement ; certains impôts ont un délai propre.", "art. 692 et 693", "recours-reclamation-remise-gracieuse"),
 ("quitus", "Demande de quitus fiscal", "Vous avez besoin d'un quitus pour être payé par l'État ou pour un dossier. Droit de timbre de 2 000 FCFA.", "art. 524 et 599", "quitus-fiscal-marches-publics-precompte-tva"),
]


def lettres_page():
    chemin = "/modeles-de-lettres/"
    choix = "".join('<label class="choix-lettre"><input type="radio" name="modele" value="%s"%s><span><strong>%s</strong><small>%s (CGI, %s)</small></span></label>' % (k, " checked" if i == 0 else "", e(t), e(d), a) for i, (k, t, d, a, _) in enumerate(LETTRES))
    form = ('<form class="lettre-form" data-lettre novalidate><fieldset class="champ"><legend>1. Choisissez le courrier</legend>%s</fieldset>'
            '<fieldset class="champ"><legend>2. Vos informations</legend>'
            '<div class="champ"><label for="l-nom">Nom et prénom, ou raison sociale</label><input id="l-nom" name="nom" type="text"></div>'
            '<div class="champ"><label for="l-ninea">NINEA (si vous en avez un)</label><input id="l-ninea" name="ninea" type="text"></div>'
            '<div class="champ"><label for="l-adresse">Adresse</label><input id="l-adresse" name="adresse" type="text"></div>'
            '<div class="champ"><label for="l-ville">Ville</label><input id="l-ville" name="ville" type="text" value="Dakar"></div>'
            '<div class="champ"><label for="l-service">Centre des services fiscaux compétent</label><input id="l-service" name="service" type="text" placeholder="Ex. : Centre des services fiscaux de Dakar Plateau"></div>'
            '<div class="champ"><label for="l-civ">Formule d\'appel du destinataire</label><select id="l-civ" name="civ"><option value="Monsieur">Monsieur</option><option value="Madame">Madame</option></select></div></fieldset>'
            '<fieldset class="champ"><legend>3. Le dossier</legend>'
            '<div class="champ"><label for="l-impot">Impôt ou taxe concerné</label><input id="l-impot" name="impot" type="text" placeholder="Ex. : impôt sur le revenu 2025, TVA de mars 2026"></div>'
            '<div class="champ"><label for="l-ref">Référence (titre de perception, avis, quittance)</label><input id="l-ref" name="ref" type="text"></div>'
            '<div class="champ"><label for="l-date">Date de notification ou de paiement</label><input id="l-date" name="date" type="date"></div>'
            '<div class="champ"><label for="l-montant">Montant concerné (FCFA)</label><input id="l-montant" name="montant" type="number" min="0" inputmode="numeric"></div>'
            '<div class="champ" data-pour="remise"><label for="l-effort">Versement déjà consenti au comptable (FCFA)</label><input id="l-effort" name="effort" type="number" min="0" inputmode="numeric"></div>'
            '<div class="champ"><label for="l-motifs">Vos motifs</label><textarea id="l-motifs" name="motifs" rows="5" placeholder="Exposez les faits et, pour un recours, les questions de droit que vous soulevez."></textarea></div>'
            '<div class="champ"><label for="l-pieces">Pièces jointes</label><textarea id="l-pieces" name="pieces" rows="3" placeholder="Une pièce par ligne"></textarea></div></fieldset>'
            '<p class="note">Rien n\'est envoyé ni enregistré : la lettre est composée dans votre navigateur.</p></form>') % choix
    sortie = '<div class="lettre-sortie"><div class="lettre-alerte" aria-live="polite"></div><div class="lettre-papier" id="lettre-texte"></div><div class="lettre-actions"><button type="button" class="bouton" data-copier>%s Copier le texte</button><button type="button" class="bouton bouton-clair" data-imprimer>%s Imprimer ou enregistrer en PDF</button></div></div>' % (ICONES["fleche"], ICONES["livre"])
    main = bandeau([(chemin, "Modèles de lettres")], "Modèles de lettres au fisc, prêts à remplir", etiquette("4 modèles", "livre") + etiquette("Chaque lettre cite son article", "ok") + etiquette("Rien n'est enregistré", "ok"),
                   "Recours hiérarchique, remise gracieuse, restitution d'un trop-payé, quitus fiscal : remplissez les champs, la lettre se compose sous vos yeux avec les références du Code général des impôts.")
    main += '<div class="conteneur page-simple"><div class="lettre-grille">%s%s</div>' % (form, sortie)
    regles = "".join('<li><strong>%s</strong> : %s <a href="/fiches/%s/">Lire la fiche</a></li>' % (e(t), autoliens(e(d.replace("CGI, ", ""))), f) for _, t, d, _, f in LETTRES)
    main += '<div class="prose"><h2>Avant d\'envoyer</h2><ul>%s</ul><p>Déposez la lettre contre décharge ou envoyez-la en recommandé, et gardez-en une copie. Pour un dossier important, faites-la relire par un expert-comptable ou un conseil fiscal.</p>%s</div>' % (regles, avertissement())
    main += kj_aside(chemin) + "</div>"
    page(chemin, "Modèles de lettres au fisc Sénégal : recours hiérarchique, remise gracieuse, restitution, quitus", "Générateur gratuit de lettres à l'administration fiscale sénégalaise : recours hiérarchique (art. 707), remise ou modération (art. 706), restitution (art. 692), quitus fiscal (art. 599).", main)
    sm(chemin, "0.8")
    INDEX.append({"t": "Modèles de lettres au fisc", "u": chemin, "y": "outil", "l": "Générateur", "k": "lettre modele courrier recours hierarchique remise gracieuse moderation restitution reclamation quitus fiscal", "r": "Recours hiérarchique, remise gracieuse, restitution, quitus : lettres prêtes à remplir."})


# ----------------------------------------------------------------- jeu
# (affirmation, est_vrai, explication, fiche)
JEU = [
 ("Un salarié qui n'a que son salaire doit déposer une déclaration annuelle de revenus.", False, "Les retenues de l'employeur sont libératoires pour celui qui n'a que des salaires (art. 59).", "declaration-annuelle-revenus-1er-mai"),
 ("Les intérêts d'un compte de dépôt bancaire supportent une retenue de 8 %.", True, "Le taux de 16 % des revenus de créances est ramené à 8 % pour les comptes de dépôts et comptes courants bancaires (art. 173, 2). Les intérêts d'un livret d'épargne de particulier sont exonérés dans la limite fixée par arrêté (art. 105, 3).", "dividendes-interets-epargne-impot"),
 ("La TRIMF est un pourcentage du salaire.", False, "C'est un montant forfaitaire par tranche, de 900 à 36 000 FCFA par an (art. 282).", "trimf-taxe-representative-minimum-fiscal"),
 ("Une pension de retraite bénéficie de l'abattement de 30 % des salaires.", False, "Les pensions ont leur propre abattement de 40 %, au minimum 1 800 000 FCFA ; celui de 30 % ne s'applique pas (art. 164 et 168).", "pension-retraite-impot-sur-le-revenu"),
 ("Le loyer d'un appartement nu à usage d'habitation est soumis à la TVA.", False, "Les locations d'immeubles nus à usage d'habitation sont exonérées (art. 361).", "exonerations-de-tva-liste"),
 ("La taxe de 0,5 % sur les transferts mobile money a été supprimée.", True, "La loi de finances rectificative pour 2026, mise en vigueur par décret le 19 novembre 2026, a abrogé les articles 395 à 399 ter.", "mobile-money-code-marchand-transferts-impots"),
 ("Un particulier doit acheter chaque année une vignette pour sa voiture.", False, "La taxe annuelle sur les véhicules est représentée par 1 000 FCFA par hectolitre inclus dans la taxe sur les carburants (art. 444 et 549).", "vehicules-vignette-taxe-importation"),
 ("Un paiement en espèces de 80 000 FCFA avec quittance est dispensé de timbre.", True, "La LFR 2026 a rétabli la dispense jusqu'à 100 000 FCFA (art. 516).", "timbre-quittances-paiement-especes"),
 ("Un consultant indépendant peut choisir la CGU s'il gagne moins de 50 millions.", False, "Les activités relevant des bénéfices non commerciaux sont exclues de la CGU (art. 136).", "independant-quel-regime-imposition"),
 ("Enregistrer les statuts d'une SARL au capital de 1 million coûte 10 000 FCFA de droit fixe.", True, "Droit fixe de 10 000 FCFA jusqu'à 100 millions de capital, sans apport en nature ni libération (art. 471).", "creer-une-societe-droits-d-enregistrement-statuts"),
 ("La taxe spécifique sur les tabacs est aujourd'hui de 100 %.", True, "La loi n° 2025-17 l'a portée de 70 % à 100 % (art. 434).", "alcool-tabac-taxes-specifiques-2025"),
 ("Un crédit de TVA non réclamé reste utilisable sans limite de temps.", False, "Un crédit dont la restitution n'est pas demandée dans les deux ans est annulé (art. 391).", "credit-de-tva-remboursement"),
 ("Le fisc peut fixer un revenu minimum d'après votre villa, votre piscine et vos voitures.", True, "C'est la taxation d'après le train de vie, sauf justifications contraires (art. 169).", "train-de-vie-revenu-minimum-imposable"),
 ("Une indemnité légale de licenciement est imposable.", False, "Les indemnités de licenciement déterminées conformément au Code du travail sont exonérées (art. 167).", "salaire-retenue-a-la-source-abattement-30"),
 ("Un fournisseur de l'État doit présenter un quitus fiscal de moins de trois mois pour être payé.", True, "Le comptable public ne peut payer sans ce quitus (art. 654).", "quitus-fiscal-marches-publics-precompte-tva"),
 ("Une demande de remise gracieuse suspend le paiement de l'impôt.", False, "La demande de remise ou de modération n'est pas suspensive du recouvrement (art. 706).", "recours-reclamation-remise-gracieuse"),
 ("Le recours hiérarchique après un contrôle se dépose dans les deux mois du titre de perception.", True, "Délai de deux mois à compter de la notification du titre de perception (art. 707).", "recours-reclamation-remise-gracieuse"),
 ("Sans réponse à un recours hiérarchique au bout de trois mois, la demande est acceptée.", False, "Le silence pendant trois mois vaut rejet implicite (art. 708).", "recours-reclamation-remise-gracieuse"),
 ("Les boissons alcoolisées produites au Sénégal sont moins taxées que celles importées.", True, "40 % pour la production locale contre 65 % (art. 413, modifié par la loi n° 2025-17).", "alcool-tabac-taxes-specifiques-2025"),
 ("Le nouveau CGI adopté en Conseil des ministres en décembre 2026 est déjà en vigueur.", False, "C'est un projet de loi, rejeté en commission puis renvoyé en commission le 28 décembre 2026 : il doit encore être voté, promulgué et publié.", "nouveau-cgi-quand-entre-en-vigueur"),
 ("Une voiture de fonction de plus de 11 CV ajoute 77 500 FCFA par mois au salaire imposable.", True, "C'est la valeur fixée par l'arrêté n° 012914 du 31 juillet 2013 pris pour l'article 166.", "avantages-en-nature-logement-voiture-salaire"),
 ("Les pièces comptables doivent être conservées cinq ans.", False, "Le délai de conservation est de dix ans (art. 637).", "declaration-existence-ninea-obligations"),
 ("Un commerçant à la CGU paie aussi la contribution économique locale.", False, "La CGU en tient lieu, et la CEL vise les régimes du bénéfice réel (art. 134 et 320).", "contribution-economique-locale-cel"),
 ("Une société paie 200 000 FCFA par an pour une voiture particulière de 14 CV.", True, "Droit, en principe : la taxe spéciale sur les voitures particulières des personnes morales est de 200 000 FCFA par an au-delà de 11 CV (art. 550 et 551), sauf exonérations (taxis, location sans chauffeur, auto-écoles, véhicules de démonstration des négociants, compétition).", "taxe-vehicules-de-societes-tvs"),
 ("Une assurance automobile supporte une taxe de 14 % sur la prime.", True, "C'est le taux applicable à toutes les assurances qui n'ont pas de taux particulier (art. 542).", "taxe-sur-les-conventions-d-assurances"),
 ("Les dividendes d'une société sénégalaise sont imposés au barème progressif jusqu'à 43 %.", False, "Ils supportent une retenue de 10 %, libératoire pour le particulier (art. 173 et 203).", "dividendes-interets-epargne-impot"),
]


def jeu_page():
    chemin = "/jeu-droit-ou-mythe/"
    data = json.dumps([{"a": a, "v": v, "x": plain(autoliens(e(x))), "f": f} for a, v, x, f in JEU], ensure_ascii=False)
    main = bandeau([(chemin, "Jeu Droit ou mythe ?")], "Droit ou mythe ? Le jeu des impôts au Sénégal", etiquette("%d affirmations" % len(JEU), "question") + etiquette("12 par partie", "livre") + etiquette("Chaque réponse cite son article", "ok"),
                   "Douze affirmations tirées au hasard, douze secondes pour chacune. Droit, si c'est ce que dit le Code. Mythe, si c'est une idée reçue. Les réponses rapides rapportent des points bonus.")
    main += ('<div class="conteneur page-simple"><div class="jeu" data-jeu>'
             '<div class="jeu-haut"><span class="jeu-num">Prêt ?</span><span class="jeu-score">0 point</span><span class="jeu-serie"></span></div>'
             '<div class="jeu-chrono"><i></i></div>'
             '<div class="jeu-carte"><p class="jeu-texte">Cliquez sur « Commencer » pour lancer une partie.</p></div>'
             '<div class="jeu-boutons"><button type="button" class="bouton jeu-go">Commencer</button><button type="button" class="bouton jeu-droit" hidden>Droit</button><button type="button" class="bouton bouton-clair jeu-mythe" hidden>Mythe</button></div>'
             '<div class="jeu-expl" aria-live="polite"></div><button type="button" class="bouton bouton-clair jeu-suivant" hidden>Suivant</button>'
             '<div class="jeu-fin" hidden></div></div>'
             '<script type="application/json" id="jeu-data">%s</script>' % data.replace("</", "<\\/"))
    main += '<div class="prose"><h2>Envie d\'aller plus loin ?</h2><p>Le <a href="/quiz/impots-droit-ou-mythe/">quiz « Droit ou mythe ? »</a> reprend dix questions sans chrono, et chaque <a href="/fiches/">fiche</a> détaille les règles citées.</p></div>'
    main += partage("Droit ou mythe ? Le jeu des impôts au Sénégal", chemin, "jeu") + kj_aside(chemin) + "</div>"
    page(chemin, "Droit ou mythe ? Le jeu des impôts au Sénégal (CGI)", "Jeu gratuit : douze affirmations sur les impôts au Sénégal, douze secondes pour dire si c'est le droit ou un mythe. Chaque réponse cite l'article du CGI.", main)
    sm(chemin, "0.6")
    INDEX.append({"t": "Jeu « Droit ou mythe ? »", "u": chemin, "y": "quiz", "l": "Jeu", "k": "jeu droit mythe idee recue impots quiz chrono", "r": "Douze affirmations, douze secondes chacune."})


# ----------------------------------------------------------------- veille
# (date ISO, date lisible, titre, texte, source, statut, lien interne)
VEILLE = [
 ("2026-12-28", "28 décembre 2026", "Nouveau CGI : pas de vote, le texte retourne en commission", "La commission des finances avait rejeté le projet de loi n° 45/2026 le samedi 26 décembre. En séance plénière ce lundi, le ministre des Finances a demandé son renvoi devant la même commission, en invoquant l'article 84 du règlement intérieur, et la séance a été levée. Le gouvernement se dit prêt à examiner des amendements. D'après la presse, les points discutés portent sur le pouvoir d'achat, la fiscalité des petites activités, l'impôt minimum foncier garanti et les avantages fiscaux accordés par décret. La date du nouvel examen n'est pas annoncée. Le texte n'est pas en vigueur : le Code de 2012 modifié continue de s'appliquer.", "Seneweb ; Leral ; Senego ; PressAfrik, 28 décembre 2026", "presse", "nouveau-cgi-quand-entre-en-vigueur"),
 ("2026-12-26", "26 décembre 2026", "Nouveau CGI : commission le 26 décembre, séance plénière le 28", "Le projet de loi n° 45/2026 portant Code général des impôts est inscrit en priorité à l'ordre du jour de l'Assemblée nationale. Le calendrier prévoit l'examen en commission le samedi 26 décembre et la séance plénière le lundi 28 décembre 2026. Nous mettrons ce site à jour après le vote.", "SenePlus ; vie-publique.sn", "presse", "nouveau-cgi-quand-entre-en-vigueur"),
 ("2026-12-21", "21 décembre 2026", "Le texte complet du nouveau CGI est public", "Le projet compte 850 articles en cinq livres. Nous avons lu les articles qui correspondent aux règles présentées sur ce site et réécrit nos fiches : montants fixes pour les petits commerces, artisans et transporteurs, impôt minimum foncier, retenue de 10 % sur certains honoraires, taxe de 3 % sur les services numériques étrangers, gains de jeux exonérés jusqu'à 5 millions de FCFA.", "Projet de loi n° 45/2026, vie-publique.sn", "projet", "nouveau-cgi-ce-qui-change-pour-vous"),
 ("2026-12-14", "14 décembre 2026", "Loi de finances pour 2027 mise en vigueur par décret", "Après le rejet du 18 novembre, le décret n° 2026-2809 met en vigueur le projet de loi de finances pour 2027. D'après la partie du projet que nous avons consultée, il ne modifie pas de taux du CGI. Il prolonge d'un an le statut d'entreprise franche d'exportation (article 19) et annonce l'entrée en vigueur du marquage fiscal en 2027 pour cinq catégories de produits, dont le tabac et les boissons sucrées. L'Assemblée nationale examine le 30 décembre une résolution sur ce décret.", "Le Soleil ; projet de loi de finances pour 2027, vie-publique.sn", "presse", "marquage-fiscal-produits"),
 ("2026-11-25", "25 novembre 2026", "L'Assemblée nationale adopte une résolution sur le décret de mise en vigueur de la LFR 2026", "Après le rejet du projet le 3 novembre, les députés adoptent une résolution relative au décret du 19 novembre.", "Senego, 8 décembre 2026", "presse", "mobile-money-code-marchand-transferts-impots"),
 ("2026-11-19", "19 novembre 2026", "La LFR 2026 mise en vigueur par décret : fin de la taxe sur les transferts", "Le décret n° 2026-2416 met en vigueur la loi de finances rectificative pour 2026 dans sa version initiale. Elle abroge la taxe de 0,5 % sur les transferts d'argent, remplace le prélèvement sur le code marchand par une contribution des opérateurs de 8 à 10 % de leur chiffre d'affaires, encadre l'impôt minimum forfaitaire entre un minimum et un plafond selon la taille de l'entreprise et rétablit la dispense de timbre des quittances jusqu'à 100 000 FCFA.", "Projet de LFR 2026 (vie-publique.sn) ; Senego", "lfr", "mobile-money-code-marchand-transferts-impots"),
 ("2026-11-19", "19 novembre 2026", "Logements sociaux et marquage fiscal : deux régimes nouveaux", "La même LFR 2026 crée un régime fiscal dérogatoire pour les promoteurs de logements économiques agréés (IS réduit de 50 %, TVA suspendue, droits d'enregistrement réduits de 50 % sur les terrains) et institue un marquage fiscal des produits importés ou fabriqués localement, dont la liste sera fixée par arrêté. Elle modifie aussi les droits de publicité foncière (art. 537).", "Projet de LFR 2026, art. 31 à 39", "lfr", "marquage-fiscal-produits"),
 ("2026-11-03", "3 novembre 2026", "Les députés rejettent le projet de loi de finances rectificative pour 2026", "Le projet déposé le 18 septembre 2026 est rejeté en séance plénière.", "Senego, 8 décembre 2026", "presse", "impot-sur-les-societes-imf-acomptes"),
 ("2026-01-08", "8 janvier 2026", "Loi de finances pour 2026 publiée au Journal officiel", "La loi de finances pour 2026 (JO n° 7873, numéro spécial) reprend dans ses prévisions les mesures de la loi n° 2025-17. Nous n'y avons pas trouvé de nouvelle modification du CGI ; elle institue un droit de sortie sur les noix de cajou, perçu comme en matière de douane.", "Journal officiel n° 7873 du 8 janvier 2026", "jo", "alcool-tabac-taxes-specifiques-2025"),
 ("2026-12-12", "12 décembre 2026", "Création d'une Direction générale des Domaines, du Cadastre et des Affaires foncières", "Un décret du 4 décembre 2026 crée une direction générale distincte pour les domaines, le cadastre et le foncier. Les conséquences pour la contribution foncière et les droits d'enregistrement restent à préciser.", "Senegal7, 12 décembre 2026", "presse", "contribution-fonciere-impot-sur-les-proprietes"),
 ("2026-12-12", "12 décembre 2026", "La DGID détaille quelques mesures à la radio", "Talla Niang (DGID) évoque sur RFM la retenue de 10 % pour certains revenus des médecins et la formalisation de l'informel, avec tenue d'une comptabilité et obligations déclaratives. Ce sont des déclarations, pas un texte.", "Senego, 12 décembre 2026", "declaration", "professions-liberales-retenue-a-la-source"),
 ("2026-12-11", "11 décembre 2026", "Le ministère publie « ce qu'il faut retenir » du nouveau CGI", "Un Code unique de cinq livres, des allègements pour les salaires des moins de 30 ans et les petits paiements en espèces, un élargissement de l'assiette au numérique, au mobile money, aux jeux et aux professions libérales. La note ne donnait aucun taux détaillé.", "Note du ministère des Finances, rapportée par Le Soleil", "projet", "nouveau-cgi-ce-qui-change-pour-vous"),
 ("2026-12-10", "10 décembre 2026", "Adoption du projet de loi portant Code général des impôts", "Le Conseil des ministres adopte le projet. Il doit être voté par l'Assemblée nationale, promulgué et publié avant de s'appliquer.", "Communiqué du Conseil des ministres", "officiel", "nouveau-cgi-quand-entre-en-vigueur"),
 ("2025-10-02", "2 octobre 2025", "Publication des lois n° 2025-17 et 2025-18 au Journal officiel", "Taxe sur les transferts d'argent instituée au taux de 0,5 %, plafonnée à 2 000 FCFA par transaction (art. 395 et 399), prélèvement de 0,5 % sur les paiements marchands, taxes sur les jeux, alcool à 65 %, tabac à 100 %, taxe de 10 % sur tous les véhicules importés, timbre de 1 % sur les paiements en espèces, fin de la suspension des droits sur les téléphones importés.", "Journal officiel n° 7853", "jo", "alcool-tabac-taxes-specifiques-2025"),
 ("2025-09-27", "27 septembre 2025", "Nouveau Code des investissements", "La loi n° 2025-16 réforme le Code des investissements et ses avantages fiscaux.", "Deloitte Société d'Avocats", "l2025", "investissement-avantages-fiscaux"),
 ("2025-01-06", "6 janvier 2025", "Loi de finances pour 2025", "La loi n° 2025-02 modifie notamment le remboursement des crédits de TVA (quinze jours après approbation), impose un quitus de moins de trente jours pour payer certaines sociétés étrangères et crée une retenue libératoire de 10 % sur les sommes versées par les établissements de soins privés aux médecins et paramédicaux non salariés (art. 212 ter).", "CGI, édition annotée de la DGID, janvier 2025", "cgi", "credit-de-tva-remboursement"),
]


def veille_page():
    chemin = "/veille-fiscale/"
    lignes = "".join('<li class="veille-item"><time datetime="%s">%s</time><h2>%s</h2><p>%s</p><p class="note-source">Source : %s <span class="etiquette etiquette-%s">%s</span></p><p><a class="lien-fleche" href="/fiches/%s/">Ce que ça change pour vous %s</a></p></li>' % (
        iso, d, e(t), autoliens(e(x)), e(src), STATUT_SRC[st][0], STATUT_SRC[st][1], f, ICONES["fleche"]) for iso, d, t, x, src, st, f in VEILLE)
    main = bandeau([(chemin, "Veille fiscale")], "Veille fiscale : ce qui a bougé dans les impôts au Sénégal", etiquette("Mis à jour le " + MAJ, "cal") + etiquette("Chaque information sourcée", "ok"),
                   "Les textes, décisions et annonces qui modifient ou vont modifier vos impôts, du plus récent au plus ancien. Nous distinguons ce qui est en vigueur de ce qui est seulement annoncé.")
    main += '<div class="conteneur page-simple"><ol class="veille">%s</ol>%s%s</div>' % (lignes, alertes("veille"), kj_aside(chemin))
    page(chemin, "Veille fiscale Sénégal : actualité des impôts, lois de finances, nouveau CGI 2026", "Actualité fiscale du Sénégal sourcée : nouveau Code général des impôts, lois de 2025, décrets. Ce qui est en vigueur et ce qui est annoncé.", main)
    sm(chemin, "0.8")
    INDEX.append({"t": "Veille fiscale", "u": chemin, "y": "page", "l": "Actualité", "k": "veille actualite fiscale news loi de finances nouveau cgi", "r": "Les textes et annonces qui changent vos impôts."})


# ----------------------------------------------------------------- outils
def outils_pages():
    racine = "/outils/"
    cartes = "".join('<a class="carte carte-outil" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (racine, o["slug"], ICONES.get(o["icone"], ICONES["calc"]), e(o["court"]), e(o["desc"][:150] + "…")) for o in OUTILS)
    main = bandeau([(racine, "Calculateurs")], "Calculateurs d'impôts", etiquette("%d calculateurs gratuits" % len(OUTILS), "ok") + etiquette("Aucune donnée enregistrée", "ok"),
                   "Impôt sur le salaire et sur la pension, avantages en nature, CFCE, CGU, CGF, CEL, TVA, intérêts de retard, droits d'enregistrement, délais de recours : chaque calcul cite l'article qu'il applique.")
    main += '<div class="conteneur page-simple"><div class="cartes">%s</div>%s%s</div>' % (cartes, yoon_aside(racine), alertes("outils"))
    page(racine, "Calculateurs impôts Sénégal : salaire, pension, CGU, CGF, CEL, TVA, CFCE, enregistrement", "Douze calculateurs gratuits à jour du CGI en vigueur : impôt sur le salaire et la pension, avantages en nature, CFCE, CGU, contribution foncière, CEL, TVA, intérêts de retard, droits d'enregistrement, délais de recours.", main)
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
        main += (yoon_aside(chemin) if o["calc"] in ("ir", "cfce") else kaye_aside(chemin, "Votre CGU calculée chaque jour, à partir de votre carnet de caisse.") if o["slug"] == "calcul-cgu-contribution-globale-unique" else kj_aside(chemin))
        main += '<div class="prose"><h2>Ce qu\'il faut savoir</h2>%s<p><a class="lien-fleche" href="/fiches/%s/">Lire la fiche complète : %s %s</a></p><p class="avertissement">Base juridique : %s Estimation indicative, à jour au %s.</p></div>' % (autoliens(o["savoir"]), fiche["slug"], e(fiche["court"]), ICONES["fleche"], autoliens(e(o["base"])), MAJ)
        main += freres_bloc(FRERES_OUTILS.get(o["slug"]), chemin)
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
MESURES = projet45.MESURES


def nouveau_cgi_page():
    chemin = "/nouveau-code-general-des-impots-2026/"
    titre = "Nouveau Code général des impôts 2026 : ce que prévoit le projet de loi"
    blocs = "".join('<h2 id="m%d">%d. %s</h2><p>%s</p><p class="note-source"><span class="etiquette etiquette-attente">Projet : pas encore en vigueur</span> Source : %s.</p><p><a class="lien-fleche" href="/fiches/%s/">Comparer avec ce qui s\'applique aujourd\'hui %s</a></p>' % (i, i, e(t), e(x), e(s), f, ICONES["fleche"]) for i, (t, x, s, f) in enumerate(MESURES, 1))
    main = bandeau([(chemin, "Nouveau CGI 2026")], titre,
                   etiquette("Renvoyé en commission le 28 décembre 2026", "cal") + etiquette("Pas encore en vigueur", "attente") + etiquette("Mis à jour le " + MAJ, "cal"),
                   "%d mesures relevées dans le texte du projet de loi n° 45/2026, avec leurs taux et leurs articles, chacune reliée à la fiche qui la compare au droit en vigueur." % len(MESURES))
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<section class="essentiel"><b>%s L\'essentiel</b><p>Le projet garde les grands taux : barème de l\'impôt sur le revenu, impôt sur les sociétés à 30 %%, TVA à 18 %%. Il élargit surtout le nombre de contribuables, avec des montants fixes pour les petits commerces, artisans et transporteurs, de nouvelles retenues à la source et un impôt minimum foncier. Rejeté en commission le 26 décembre 2026, il a été renvoyé en commission le 28 décembre pour un nouvel examen : des amendements sont possibles. Les règles sur les revenus viseraient ceux réalisés à compter du 1er janvier 2027. <a href="/suivi-du-projet-de-loi/">Suivre les étapes</a>.</p></section>' % ICONES["eclair"]
    main += blocs
    main += '<h2 id="repris">Ce que le projet reprend sans changement</h2>' + projet45.IDENTIQUES
    main += '<h2 id="ce-qui-ne-change-pas">Ce qui s\'applique en attendant</h2><p>Tant que la nouvelle loi n\'est pas publiée au Journal officiel et entrée en vigueur, le Code général des impôts de 2012, modifié notamment par la loi n° 2025-17 et la loi de finances rectificative pour 2026, s\'applique. Retrouvez ses <a href="/chiffres-cles-cgi/">chiffres clés article par article</a>. Les députés peuvent encore amender le projet.</p>'
    main += studio_aside(chemin) + alertes("nouveau-cgi") + partage(titre, chemin, "nouveau-cgi")
    main += '<section><h2 id="sources">Sources</h2><ul class="sources">%s</ul></section>' % "".join('<li><span>%s</span><span class="etiquette etiquette-%s">%s</span></li>' % (e(t), STATUT_SRC[s][0], STATUT_SRC[s][1]) for t, s in (PL45, CAL45, CM, MEFP))
    main += '<p><a href="https://www.vie-publique.sn/documents/14621/projet-loi-45-2026-code-general-impots-senegal" rel="noopener">Consulter le projet complet sur vie-publique.sn</a>. Les numéros d\'articles cités ici sont ceux du projet : ils diffèrent de ceux du Code en vigueur.</p>'
    main += avertissement() + "</div></div>"
    page(chemin, "Nouveau Code des impôts Sénégal 2026 : ce qui change, taux et articles (projet 45/2026)", "Projet de loi n° 45/2026 : ambulants 10 000 FCFA, boutiques 50 000, retenue de 10 % sur les honoraires, impôt minimum foncier, taxe numérique de 3 %, VTC 1 %, jeux. Les mesures article par article.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Article", "headline": titre, "datePublished": PUBLIE_ISO, "dateModified": MAJ_ISO, "author": ORG, "publisher": ORG, "inLanguage": "fr-SN"}])
    sm(chemin, "1.0")
    INDEX.append({"t": titre, "u": chemin, "y": "page", "l": "Réforme", "k": "nouveau cgi projet de loi 45/2026 reforme " + " ".join(m[0] for m in MESURES), "r": "Les mesures du projet de loi n° 45/2026, avec leurs articles."})


ETAPES = [
 ("10 décembre 2026", "Adoption du projet de loi en Conseil des ministres", "ok", "Fait"),
 ("16 décembre 2026", "Inscription en priorité à l'ordre du jour de l'Assemblée nationale, sous le numéro 45/2026", "ok", "Fait"),
 ("21 décembre 2026", "Publication du texte complet, 850 articles, sur vie-publique.sn", "ok", "Fait"),
 ("26 décembre 2026", "Examen en commission des finances : le texte est rejeté", "attente", "Rejeté"),
 ("28 décembre 2026", "Séance plénière : à la demande du ministre des Finances, le texte est renvoyé en commission (article 84 du règlement intérieur), sans vote", "attente", "Renvoyé"),
 ("À venir", "Nouvel examen en commission, avec des amendements possibles", "attente", "Date non annoncée"),
 ("À venir", "Séance plénière et vote", "attente", "Date non annoncée"),
 ("À venir", "Promulgation par le président de la République", "attente", "Attendu"),
 ("À venir", "Publication au Journal officiel", "attente", "Attendu"),
]


def suivi_page():
    chemin = "/suivi-du-projet-de-loi/"
    rows = "".join('<tr><td>%s</td><td>%s</td><td><span class="etiquette etiquette-%s">%s</span></td></tr>' % (d, e(t), s, x) for d, t, s, x in ETAPES)
    main = bandeau([(chemin, "Suivi du projet de loi")], "Nouveau CGI : où en est le projet de loi ?", etiquette("Mis à jour le " + MAJ, "cal"),
                   "Chaque étape du parcours du nouveau Code général des impôts, de son adoption en Conseil des ministres à sa publication au Journal officiel. Rejeté en commission, le texte y a été renvoyé le 28 décembre 2026 pour un nouvel examen.")
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<div class="table-defile"><table><thead><tr><th>Date</th><th>Étape</th><th>État</th></tr></thead><tbody>%s</tbody></table></div>' % rows
    main += "<h2 id=\"renvoi\">Le renvoi en commission du 28 décembre</h2><p>La commission des finances et du contrôle budgétaire a rejeté le projet le samedi 26 décembre 2026. En séance plénière le lundi 28, le ministre des Finances a demandé, sur le fondement de l'article 84 du règlement intérieur, que le texte retourne devant cette commission. La séance a été levée sans vote. Le gouvernement se dit prêt à examiner des amendements et à fournir des évaluations complémentaires.</p><p>D'après la presse, les points discutés portent sur le pouvoir d'achat des ménages, la fiscalité des petites activités, l'impôt minimum foncier garanti pour les propriétaires aux revenus modestes et l'encadrement des avantages fiscaux accordés par décret. Les mesures décrites sur ce site peuvent donc encore changer. La date du nouvel examen n'a pas été annoncée.</p>"
    main += "<p>Si le texte est voté, il devra être promulgué puis publié. Le projet vise, pour les impôts sur les revenus, ceux réalisés à compter du 1er janvier 2027. Il prévoit aussi que des arrêtés précisent plusieurs mesures, comme le barème des valeurs locatives. Le détail est dans la <a href=\"/fiches/nouveau-cgi-quand-entre-en-vigueur/\">fiche sur la date d'application</a>.</p><p>À titre de repère, le Code du travail de 2026 a été voté le 18 août, promulgué le 3 septembre et publié au Journal officiel le 17 septembre 2026. Chaque texte a toutefois son propre calendrier.</p>"
    main += '<h2 id="alertes">Être prévenu à chaque étape</h2><p>Laissez votre numéro WhatsApp ou votre e-mail : vous recevrez, à chaque étape, ce qui change et pour qui.</p>'
    main += '<p><a class="bouton bouton-wa" href="%s" rel="noopener" target="_blank">%s Rejoindre le groupe WhatsApp des alertes</a></p>' % (WA_GROUPE, ICONES["wa"])
    main += '<div data-gx-alertes data-titre="Soyez prévenu à chaque étape du nouveau Code général des impôts"></div>'
    main += '<h2 id="en-attendant">En attendant</h2><p>Le CGI en vigueur continue de s\'appliquer. Consultez les <a href="/chiffres-cles-cgi/">chiffres clés</a> et les <a href="/nouveau-code-general-des-impots-2026/">mesures du projet</a>.</p>'
    main += "</div></div>"
    page(chemin, "Nouveau CGI Sénégal : suivi du projet de loi, vote, promulgation, Journal officiel", "Où en est le nouveau Code général des impôts du Sénégal ? Projet de loi n° 45/2026 rejeté en commission puis renvoyé en commission le 28 décembre 2026, vote, promulgation, Journal officiel : le suivi étape par étape.", main)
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
        '<li><a href="/outils/calcul-droits-enregistrement-vente-immeuble/">J\'achète un terrain : les droits à payer</a></li>'
        '<li><a href="/fiches/pension-retraite-impot-sur-le-revenu/">Je suis retraité : l\'impôt sur ma pension</a></li>'
        '<li><a href="/fiches/diaspora-senegalais-de-l-exterieur-impots/">Je vis à l\'étranger : mes impôts au Sénégal</a></li></ul></div>'
        '<div class="profil profil-rh"><div class="profil-tete"><span class="rond">%s</span><div><h3>Je suis employeur ou entrepreneur</h3><p class="sous">Être en règle et anticiper la réforme</p></div></div><ul>'
        '<li><a href="/fiches/salaires-moins-de-30-ans-contribution-forfaitaire/"><b>CFCE : l\'allègement prévu pour les 30 ans au plus</b></a></li>'
        '<li><a href="/outils/calcul-cgu-contribution-globale-unique/">Calculer ma CGU</a></li>'
        '<li><a href="/fiches/retenues-a-la-source-prestataires-loyers/">Retenues de 5 %% sur prestataires et loyers</a></li>'
        '<li><a href="/fiches/tva-taux-declaration-facture-electronique/">TVA et facture électronique</a></li>'
        '<li><a href="/fiches/controle-fiscal-verification-delais/">J\'ai reçu un avis de vérification</a></li>'
        '<li><a href="/fiches/independant-quel-regime-imposition/">Quel régime d\'imposition pour moi ?</a></li>'
        '<li><a href="/modeles-de-lettres/">Écrire au fisc : modèles de lettres</a></li><li><a href="/annuaire-centres-des-impots/">Trouver mon centre des impôts</a></li></ul></div></div>'
    ) % (ICONES["famille"], ICONES["employeur"])
    themes = "".join('<a class="carte" href="/themes/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">%d fiches</span></a>' % (s, ICONES[ic], n, e(i), len([f for f in FICHES if f["theme"] == s])) for s, n, ic, i in THEMES)
    outils = "".join('<a class="carte carte-outil" href="/outils/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (o["slug"], ICONES.get(o["icone"], ICONES["calc"]), e(o["court"]), e(o["desc"][:110] + "…")) for o in OUTILS[:6])
    mesures = "".join('<li><a href="/fiches/%s/">%s</a></li>' % (f, e(t)) for t, x, s, f in MESURES[:6])
    main = (
        '<section class="hero"><div class="conteneur"><div><span class="pastille"><i></i>Nouveau CGI renvoyé en commission le 28 décembre 2026</span>'
        '<h1>Les impôts au Sénégal, <em>enfin clairs.</em></h1>'
        '<p class="lead">Le Code général des impôts en vigueur expliqué article par article, et le projet de nouveau CGI décrypté mesure par mesure : ce qui s\'applique aujourd\'hui, ce que prévoit le texte, ce que cela changerait pour vous.</p>'
        '<form class="cherche" action="/recherche/" method="get" role="search" data-recherche="r-accueil"><label for="q-r-accueil">Posez votre question</label><div class="cherche-ligne"><input id="q-r-accueil" name="q" type="search" autocomplete="off" placeholder="Ex. : taux de TVA, impôt sur mon salaire, CGU"><button type="submit">Chercher</button></div><ul class="resultats" id="r-accueil" aria-live="polite"></ul></form>'
        '<ul class="pistes" aria-label="Recherches fréquentes"><li><a href="/nouveau-code-general-des-impots-2026/">Nouveau CGI 2026</a></li><li><a href="/fiches/impot-sur-le-revenu-bareme-parts/">Barème IR</a></li><li><a href="/fiches/contribution-globale-unique-cgu/">CGU</a></li><li><a href="/fiches/tva-taux-declaration-facture-electronique/">TVA 18 %%</a></li><li><a href="/chiffres-cles-cgi/">Chiffres clés</a></li></ul></div>'
        '<div class="demo" aria-hidden="true"><div class="demo-tete"><span class="rond"></span>Impôt sur un salaire</div>'
        '<div class="demo-ligne"><span>Salaire brut mensuel</span><b>500 000 FCFA</b></div><div class="demo-ligne"><span>Abattement annuel</span><b>900 000 FCFA</b></div>'
        '<div class="demo-ligne"><span>Impôt annuel (1 part)</span><b>1 309 000 FCFA</b></div><div class="demo-total"><small>Retenue mensuelle</small><strong>109 083 FCFA</strong></div>'
        '<a href="/outils/calcul-impot-sur-le-revenu-salaire/" tabindex="-1">Faire mon calcul</a></div></div></section>'
        '<div class="conteneur"><div class="chiffres">'
        '<div class="chiffre"><b>18 %%</b><span>Taux normal de la TVA, déclarée et payée avant le 15 du mois suivant</span><small>Art. 363 et 369</small></div>'
        '<div class="chiffre"><b>3 %%</b><span>Contribution forfaitaire des employeurs ; le projet en sortirait les salaires des 30 ans au plus</span><small>Art. 267 et projet de CGI</small></div>'
        '<div class="chiffre"><b>50 millions</b><span>Seuil de chiffre d\'affaires de la contribution globale unique, 2 %% ou 5 %%</span><small>Art. 135 et 141</small></div>'
        '</div></div>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Le nouveau CGI en six mesures</h2><p>Relevées dans le projet de loi n° 45/2026, pas encore en vigueur.</p></div><a class="lien-fleche" href="/nouveau-code-general-des-impots-2026/">Toutes les mesures %s</a></div><div class="prose"><ul>%s</ul></div></div></section>'
        '<div class="accueil-alertes"><div class="conteneur">%s<div data-gx-alertes data-titre="Soyez prévenu à chaque étape du nouveau Code général des impôts"></div></div></div>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Par où commencer ?</h2><p>Choisissez votre situation.</p></div></div>%s</div></section>'
        '<div class="conteneur">%s</div>'
        '<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Calculer en deux minutes</h2><p>%d calculateurs gratuits. Aucune donnée n\'est enregistrée.</p></div><a class="lien-fleche" href="/outils/">Tous les calculateurs %s</a></div><div class="cartes cartes-3">%s</div></div></section>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Les sept grands thèmes</h2><p>%d fiches pratiques, chaque règle reliée à son article.</p></div><a class="lien-fleche" href="/fiches/">Toutes les fiches %s</a></div><div class="cartes cartes-3">%s</div></div></section>'
        '<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Suivre la réforme</h2><p>Le droit en vigueur, le projet de loi, les étapes du vote.</p></div></div>'
        '<div class="cartes cartes-3"><a class="carte" href="/chiffres-cles-cgi/"><span class="rond">%s</span><strong>Les chiffres clés du CGI</strong><span>Taux, seuils et délais en vigueur, article par article.</span><span class="plus">Consulter</span></a>'
        '<a class="carte" href="/suivi-du-projet-de-loi/"><span class="rond">%s</span><strong>Le suivi du projet de loi</strong><span>Assemblée, vote, promulgation, Journal officiel.</span><span class="plus">Suivre</span></a>'
        '<a class="carte" href="/quiz/"><span class="rond">%s</span><strong>Les quiz</strong><span>Nouveau CGI : vrai ou faux ? Impôts : droit ou mythe ?</span><span class="plus">Jouer</span></a>'
        '<a class="carte" href="/code-general-des-impots/"><span class="rond">%s</span><strong>Le CGI article par article</strong><span>Le texte intégral en vigueur, à jour de la loi n° 2025-17, avec les textes d\'application.</span><span class="plus">Lire</span></a>'
        '<a class="carte" href="/modeles-de-lettres/"><span class="rond">%s</span><strong>Les modèles de lettres</strong><span>Recours hiérarchique, remise gracieuse, restitution, quitus : prêts à remplir.</span><span class="plus">Rédiger</span></a>'
        '<a class="carte" href="/veille-fiscale/"><span class="rond">%s</span><strong>La veille fiscale</strong><span>Lois, décrets, annonces : ce qui a bougé, sourcé et daté.</span><span class="plus">Consulter</span></a>'
        '<a class="carte" href="/annuaire-centres-des-impots/"><span class="rond">%s</span><strong>L\'annuaire des centres des impôts</strong><span>Les adresses des 28 centres de la DGID, par région, vérifiées sur dgid.sn.</span><span class="plus">Trouver</span></a></div></div></section>'
        '<div class="conteneur">%s%s</div>'
    ) % (ICONES["fleche"], mesures, alertes("accueil"), profils, kaye_aside("/", "Commerçant, artisan, prestataire : votre caisse et votre CGU dans votre téléphone."), len(OUTILS), ICONES["fleche"], outils, len(FICHES), ICONES["fleche"], themes, ICONES["livre"], ICONES["cloche"], ICONES["question"], ICONES["livre"], ICONES["facture"], ICONES["cal"], ICONES["maison"], yoon_aside("/"), kj_aside("/"))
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
           '<form class="cherche" action="/recherche/" method="get" role="search" data-recherche="r-page"><label for="q-r-page">Votre question, un mot ou un numéro d\'article</label><div class="cherche-ligne"><input id="q-r-page" name="q" type="search" autocomplete="off" placeholder="Ex. : article 369, CGU, timbre"><button type="submit">Chercher</button></div><ul class="resultats" id="r-page" aria-live="polite"></ul></form><script src="/assets/code-index.js?v=%s"></script>' % V, index=False)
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
           "<li><strong>La loi n° 2025-17 du 27 septembre 2025</strong> (JO n° 7853 du 2 octobre 2025), qui a modifié le CGI après cette édition : taxe sur les transferts d'argent, jeux de hasard, timbre, alcool, tabac, véhicules. Nous avons lu son texte au Journal officiel.</li><li><strong>La loi de finances rectificative pour 2026</strong>, rejetée par l'Assemblée nationale puis mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026 : suppression de la taxe sur les transferts, contribution des opérateurs de monnaie électronique, impôt minimum forfaitaire, timbre des quittances. Nous avons lu le projet publié sur vie-publique.sn (articles 27 à 31).</li><li><strong>La loi de finances pour 2026</strong> (loi n° 2025-19 du 22 décembre 2025, JO n° 7873 du 8 janvier 2026) : nous n'y avons pas trouvé de modification du CGI ; elle crée un droit de sortie sur les noix de cajou, perçu comme en matière de douane.</li>"
           "<li><strong>Le projet de nouveau CGI</strong> : projet de loi n° 45/2026, 850 articles, publié sur vie-publique.sn le 21 décembre 2026. Nous avons lu les articles qui correspondent à nos fiches et nous citons leur numéro, qui diffère de celui du Code en vigueur.</li>"
           "<li><strong>Les déclarations de responsables</strong> de l'administration fiscale rapportées par la presse, toujours signalées comme telles.</li></ul>"
           "<h2>Les niveaux de vérification</h2><ul class=\"sources\"><li><span>Règle relevée dans le CGI en vigueur</span><span class=\"etiquette etiquette-ok\">CGI en vigueur, article relevé</span></li><li><span>Règle d'une loi publiée lue à travers des sources concordantes</span><span class=\"etiquette etiquette-attente\">Loi publiée, sources concordantes</span></li><li><span>Mesure annoncée, pas encore votée</span><span class=\"etiquette etiquette-attente\">Projet : pas encore en vigueur</span></li><li><span>Information de presse sans source officielle</span><span class=\"etiquette etiquette-attente\">Presse, à confirmer</span></li></ul>"
           "<h2>Nos limites, dites clairement</h2><ul><li>L'édition du CGI que nous avons lue date de janvier 2025 : une loi de finances postérieure peut avoir modifié un taux sans que nous l'ayons encore relevé. Nous corrigeons dès qu'on nous le signale.</li><li>Les mesures du nouveau CGI viennent du projet transmis à l'Assemblée nationale : les députés peuvent l'amender, et plusieurs règles renvoient à des arrêtés qui n'existent pas encore. Quand nous écrivons qu'une règle n'est « pas reprise », c'est que nous ne l'avons pas retrouvée dans le texte.</li><li>Les calculateurs donnent des estimations, pas des avis d'imposition.</li></ul>"
           "<h2>Ce que nous ne faisons pas</h2><p>Nous ne donnons pas de consultation fiscale individuelle et nous ne représentons pas l'administration. Pour un dossier précis, adressez-vous à votre centre des services fiscaux, à un expert-comptable ou à un conseil fiscal.</p>"
           "<p>Une erreur ? Signalez-la : elle sera vérifiée et corrigée en priorité. <a href=\"/poser-une-question/?depuis=signalement\">Écrire</a> ou <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>.</p>")
    simple("/qui-sommes-nous/", "Qui sommes-nous : Impôts Sénégal", "Qui sommes-nous", "Impôts Sénégal est édité par Aurélien Mizeret, éditeur de droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng.",
           "<p>Impôts Sénégal est le site frère de <a href=\"%s\" rel=\"noopener\">droitdutravailsenegal.com</a> et de <a href=\"%s\" rel=\"noopener\">securitesocialesenegal.com</a>. Après les nouveaux Codes du travail et de la sécurité sociale, le Code général des impôts est la troisième grande réforme qui touche toutes les entreprises et tous les salariés du pays.</p>"
           "<p>Il est édité par <strong>Aurélien Mizeret</strong>, consultant et formateur, qui accompagne depuis plus de dix ans les professionnels des ressources humaines, en France, en Belgique et en Afrique de l'Ouest. Il dirige aussi <a href=\"%s\" rel=\"noopener\">Keur Jàng</a>, plateforme de formations à distance pour le Sénégal et l'Afrique de l'Ouest, et <a href=\"%s\" rel=\"noopener\">Yoon RH</a>, logiciel RH pensé pour le Code du travail 2026.</p>"
           "<h2>Notre engagement</h2><ul><li>Une information gratuite, accessible sans inscription.</li><li>Chaque règle reliée à son article et à sa source.</li><li>Ce qui s'applique séparé de ce qui est seulement annoncé.</li><li>Une indépendance totale vis-à-vis de l'administration fiscale.</li></ul>" % (e(utm("https://droitdutravailsenegal.com/", "qui", "qui")), e(utm("https://securitesocialesenegal.com/", "qui", "qui")), e(utm("https://keur-jang.com/", "qui", "qui")), e(utm("https://yoonrh.com/", "qui", "qui"))))
    simple("/mises-a-jour/", "Mises à jour du site", "Mises à jour", "Journal des mises à jour de impotssenegal.com.",
           "<h2>28 décembre 2026</h2><ul><li>Nouveau CGI : le projet de loi n° 45/2026, rejeté en commission le 26 décembre, a été renvoyé en commission en séance plénière. Mise à jour du suivi, de la veille, de la fiche sur la date d'application et du quiz.</li></ul>"
           "<h2>27 décembre 2026</h2><ul><li>Lancement de <a href=\"/sama-kaye/\">Sama Kaye</a>, carnet de caisse gratuit pour les commerçants, artisans et prestataires : entrées et dépenses, photos des tickets, factures avec NINEA et estimation de la contribution globale unique, en français et en wolof.</li></ul><h2>26 décembre 2026</h2><ul><li>Lecture du projet de loi n° 45/2026 portant nouveau Code général des impôts, publié le 21 décembre 2026. Les encadrés « projet » de toutes les fiches donnent désormais les taux et les articles du texte, à la place de la note du ministère et des déclarations de presse.</li><li>Fiches réécrites : date d'application, ce qui change selon votre situation, secteur informel et agriculture, professions libérales, services numériques, jeux, lutte et droits d'auteur.</li><li>Page de suivi, page « Nouveau CGI », veille fiscale, quiz et calculateur de contribution forfaitaire mis à jour.</li><li>Le droit en vigueur présenté sur le site n'a pas changé.</li></ul><h2>14 décembre 2026 (soir)</h2><ul><li>Audit juridique complet : chaque fiche, chaque calculateur et chaque quiz a été confronté au texte du CGI (édition DGID de janvier 2025) et de la loi n° 2025-17, renvois compris. Les mesures du projet de nouveau CGI restent présentées comme un projet.</li><li>Principales corrections : taxe sur les véhicules (le barème de l'article 551 vise les voitures des sociétés ; la taxe des particuliers est incluse dans le prix du carburant), contribution foncière de la résidence principale (abattement, art. 285), retenue de 5 %% sur les loyers payés par un particulier (art. 201), CFCE et contribution globale unique (art. 134), pénalité de 25 %% en cas de défaut de paiement (art. 671), contribution économique locale au réel simplifié (art. 337), plus-value immobilière, sursis de paiement.</li><li>Calculateurs : TRIMF du conjoint sans revenus en option, pénalités, contribution économique locale et plus-value immobilière corrigées.</li></ul><h2>14 décembre 2026</h2><ul><li>Ouverture du site : %d fiches pratiques, %d calculateurs, %d quiz.</li><li>Publication du texte intégral du CGI en vigueur (%d articles), à jour de la loi n° 2025-17, avec les textes d'application reproduits par la DGID.</li><li>Publication des %d chiffres clés du CGI en vigueur.</li><li>Modèles de lettres (recours hiérarchique, remise gracieuse, restitution, quitus), jeu « Droit ou mythe ? » et veille fiscale.</li><li>Synthèse des mesures annoncées du nouveau CGI et page de suivi du projet de loi.</li><li>Prise en compte de la loi de finances rectificative pour 2026 (décret du 19 novembre 2026) : fin de la taxe sur les transferts d'argent et du prélèvement code marchand, contribution des opérateurs de monnaie électronique, impôt minimum forfaitaire, dispense de timbre jusqu'à 100 000 FCFA.</li><li>Tableaux du Code reconstitués d'après le PDF de la DGID (train de vie, usufruit, licences, liste des médicaments exonérés) ; fiche véhicules corrigée : la taxe annuelle sur les véhicules est perçue sur le carburant.</li><li>Liens vers les sites frères : droit du travail, sécurité sociale, Keur Jàng et Yoon RH.</li></ul>" % (len(FICHES), len(OUTILS), len(QUIZ), len(ARTS), len(REPERES)))
    simple("/mentions-legales/", "Mentions légales et confidentialité", "Mentions légales et confidentialité", "Mentions légales, données personnelles et cookies de impotssenegal.com.",
           "<h2>Éditeur</h2><p>Aurélien Mizeret, consultant et formateur, Rue du Nord 25 boîte E, 7500 Tournai (Belgique), numéro d'entreprise 1004.769.352. Contact : <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>. Directeur de la publication : Aurélien Mizeret.</p>"
           "<h2>Hébergement</h2><p>Netlify, Inc., 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis.</p>"
           "<h2>Nature des informations</h2><p>Les contenus sont des informations fiscales générales. Ils ne constituent pas une consultation et n'engagent ni la Direction générale des impôts et des domaines, ni le ministère des Finances, dont ce site est indépendant. Seuls les textes publiés au Journal officiel font foi.</p>"
           "<h2 id=\"confidentialite\">Données personnelles et cookies</h2><p><strong>Mesure d'audience.</strong> Avec votre accord seulement, ce site utilise Google Analytics 4 pour savoir quelles pages sont lues, d'où viennent les visiteurs et quels liens sont utilisés. Sans accord, aucun script Google n'est chargé et aucun cookie de mesure n'est déposé. Vous pouvez changer d'avis à tout moment avec le lien « Gérer les cookies » en bas de chaque page ; en cas de refus, les cookies de mesure sont effacés.</p><p><strong>Cookies déposés après accord.</strong> <code>_ga</code> et <code>_ga_&lt;identifiant&gt;</code>, qui distinguent les visiteurs de façon pseudonyme, pour 13 mois au plus. Les fonctions publicitaires et les « signaux Google » sont désactivés. Le prestataire est Google ; des données peuvent être traitées hors de l'Union européenne, notamment aux États-Unis. Votre choix est mémorisé 6 mois dans votre navigateur, puis redemandé.</p><p>Les montants saisis dans les calculateurs restent dans votre navigateur et ne sont jamais transmis.</p>"
           "<p><strong>Questions</strong> : le formulaire « Poser une question » est traité par Netlify Forms. Vos coordonnées, facultatives, servent uniquement à vous prévenir de la réponse.</p>"
           "<p><strong>Contacts laissés pour un document, une attestation ou des alertes</strong> : quand vous demandez un calcul en PDF, une attestation de quiz ou les alertes, et que vous cochez la case d'accord, votre prénom, votre numéro WhatsApp ou votre e-mail, votre profil et, si vous les indiquez, votre entreprise et son effectif sont enregistrés dans une base commune à impotssenegal.com, droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng, hébergée par Supabase dans l'Union européenne (Paris). Ils servent à vous envoyer ce que vous avez demandé et à vous recontacter au sujet de ces services. Ils sont conservés trois ans après votre dernier contact. Les montants de vos calculs ne sont jamais transmis.</p>"
           "<h3 id=\"sama-kaye\">Sama Kaye, le carnet de caisse</h3><p><strong>Sans compte</strong>, tout ce que vous notez (montants, précisions, photos, factures) reste dans la mémoire de votre téléphone et n'est transmis à personne.</p><p><strong>Avec un compte</strong>, sont enregistrés : votre numéro de téléphone, une empreinte chiffrée de votre code (le code lui-même n'est jamais conservé), le nom et les coordonnées que vous mettez sur vos factures, votre métier, votre langue et les lignes du carnet (date, montant, catégorie, précision). Avec l'offre Pro, les photos des tickets sont aussi sauvegardées. Ces données sont hébergées par Supabase dans l'Union européenne (Paris), dans des tables séparées de la base de contacts décrite plus haut. Elles servent uniquement à sauvegarder votre carnet et à le retrouver sur un autre téléphone. Elles ne sont ni vendues, ni partagées, ni utilisées pour vous démarcher.</p><p><strong>Paiements Pro</strong> : le numéro de paiement, le montant, le numéro Orange Money qui a payé et la référence de la transaction sont gardés dans un registre, pour vérifier le paiement et tenir la comptabilité de l'éditeur, y compris après la suppression du compte.</p><p>Vous pouvez supprimer votre compte depuis l'application (Compte, puis Supprimer mon compte) : le compte, les lignes et les photos sont effacés immédiatement.</p><h3 id=\"achats\">Achats sans compte (documents, rapports, vitrines, licences de groupe)</h3><p>Sur les sites impotssenegal.com, droitdutravailsenegal.com et securitesocialesenegal.com, un achat enregistre votre numéro de téléphone, les informations saisies dans le formulaire, le numéro de commande, le montant, le numéro Orange Money qui a payé et la référence de la transaction. Les informations du formulaire servent uniquement à établir le document acheté et à vous permettre de le retélécharger. Pour un document ou un rapport, elles sont effacées six mois après la commande : le PDF ne peut plus être retéléchargé ensuite, la ligne de paiement restant au registre. Aucun numéro de pièce d'identité n'est demandé. Celles d'une vitrine de cabinet sont publiées sur les trois sites après relecture. Ces données sont hébergées par Supabase dans l'Union européenne (Paris) et ne sont ni vendues ni partagées. Pour en demander la suppression, écrivez-nous depuis la page Poser une question en indiquant votre numéro de commande ; la ligne de paiement reste au registre pour la comptabilité de l'éditeur.</p>"
           "<p>Vous pouvez à tout moment demander l'accès, la rectification ou la suppression de vos données, ou vous désinscrire, en écrivant à <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>. Vous pouvez aussi saisir la Commission de protection des données personnelles (CDP) du Sénégal.</p>")


SAMA_FAQ = [
    ("Sama Kaye est-il vraiment gratuit ?", "Oui. Le carnet, la sauvegarde avec un compte, le calcul de la CGU, les dates et trois factures par mois sont gratuits, sans publicité et sans limite de durée. L'offre Pro, à 9 900 FCFA par an, ajoute les factures sans limite, les photos des tickets sauvegardées en ligne et le dossier de déclaration prêt à imprimer."),
    ("Faut-il internet pour l'utiliser ?", "Non. Une fois ouverte une première fois, l'application fonctionne sans connexion. Vos lignes sont gardées sur le téléphone et envoyées à votre compte dès que la connexion revient."),
    ("Est-ce que Sama Kaye remplace un comptable ?", "Non. Sama Kaye tient le livre des recettes et le registre des achats que l'article 147 du CGI demande aux contribuables de la CGU, et estime l'impôt. Il ne fait ni comptabilité au réel, ni paie, ni TVA. Si votre chiffre d'affaires dépasse 50 millions de FCFA, ou si vous avez opté pour le réel, il vous faut une comptabilité complète."),
    ("Le montant de CGU affiché est-il celui que je paierai ?", "C'est une estimation à partir de vos ventes notées, au taux de 2 % ou 5 % et avec le minimum de l'article 141. Le montant dû est fixé par l'administration à partir de votre déclaration."),
    ("Qui peut voir mes chiffres ?", "Sans compte, personne : tout reste sur votre téléphone. Avec un compte, vos lignes sont sauvegardées sur un serveur situé dans l'Union européenne et ne sont ni vendues ni partagées. Vous pouvez supprimer votre compte et toutes vos données depuis l'application."),
    ("Comment payer l'offre Pro ?", "Par Orange Money. L'application vous donne un numéro de paiement (SK-0042 par exemple), le montant et le numéro à créditer. Après le paiement, vous recopiez la référence reçue par SMS : le Pro est activé après vérification."),
    ("Mon numéro n'est pas sénégalais, puis-je créer un compte ?", "Oui. Écrivez votre numéro avec l'indicatif du pays, par exemple +33 6 12 34 56 78."),
]

GROUPE_HTML = ('<h2 id="groupements">Pour les groupements : GIE, associations, coopératives, chambres de métiers</h2>'
    '<p>Offrez Sama Kaye Pro à tous vos membres pour un an : sauvegarde des photos de tickets et factures sans limite pour chacun. Les membres gardent leur carnet personnel ; le groupement ne voit pas leurs comptes.</p>'
    '<div class="table-defile"><table><thead><tr><th>Licence</th><th>Prix pour un an</th><th>Par membre</th></tr></thead><tbody>'
    '<tr><td>25 membres</td><td>150 000 FCFA</td><td>6 000 FCFA au lieu de 9 900</td></tr><tr><td>50 membres</td><td>250 000 FCFA</td><td>5 000 FCFA au lieu de 9 900</td></tr></tbody></table></div>'
    '<p>Au-delà de 50 membres, écrivez-nous depuis la page <a href="/poser-une-question/">Poser une question</a>.</p>'
    '<ol><li>Remplissez le formulaire et payez par Orange Money avec votre numéro de commande.</li><li>Indiquez les numéros de vos membres, maintenant ou plus tard.</li><li>Chaque membre reçoit Pro pendant un an, dès l\'activation, même s\'il crée son compte après.</li></ol>'
    '<form class="calc sk-form" data-achat="groupe-25" data-titre="Licence de groupe Sama Kaye" data-prix="150000" data-detail="Paiement unique par Orange Money. Les membres indiqués reçoivent Pro pendant un an dès la vérification du paiement."><div class="calc-champs">'
    '<div class="champ champ-large"><div class="sk-choix"><label><input type="radio" name="produit_choix" value="groupe-25" data-titre="Sama Kaye Pro, 25 membres, 1 an" data-prix="150000" checked><span>25 membres · 150 000 F</span></label>'
    '<label><input type="radio" name="produit_choix" value="groupe-50" data-titre="Sama Kaye Pro, 50 membres, 1 an" data-prix="250000"><span>50 membres · 250 000 F</span></label></div></div>'
    '<div class="champ"><label for="groupement">Nom du groupement *</label><input id="groupement" name="groupement" required maxlength="120"></div>'
    '<div class="champ"><label for="gtype">Type</label><select id="gtype" name="type"><option>GIE</option><option>Association</option><option>Coopérative</option><option>Mutuelle ou microfinance</option><option>Chambre de métiers ou de commerce</option><option>Autre</option></select></div>'
    '<div class="champ"><label for="gville">Ville *</label><input id="gville" name="ville" required maxlength="60"></div>'
    '<div class="champ"><label for="gresp">Responsable : prénom et nom *</label><input id="gresp" name="responsable" required maxlength="80"></div>'
    '<div class="champ champ-large"><label for="gmembres">Numéros des membres<span class="aide">Un par ligne ou séparés par des virgules ; vous pourrez en ajouter plus tard</span></label><textarea id="gmembres" name="membres" rows="4" maxlength="3000" placeholder="77 123 45 67"></textarea></div>'
    '<div class="champ champ-large"><label for="gmsg">Message (facultatif)</label><textarea id="gmsg" name="message" rows="2" maxlength="500"></textarea></div>'
    '</div><p class="sk-form-err sk-err" role="alert"></p><p><button class="kaye-btn" type="submit">Commander la licence</button></p></form>'
    '<p><button class="kaye-btn" type="button" data-mes-achats style="background:#fff;color:inherit;border:1.5px solid currentColor">Mes achats sur ce téléphone</button></p>'
    '<style>.sk-form .champ{margin:10px 0}.sk-form label{display:block;font-weight:600}.sk-form input,.sk-form select,.sk-form textarea{width:100%;box-sizing:border-box;padding:10px;border:1.5px solid var(--trait);border-radius:10px;font:inherit}.sk-choix{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}.sk-choix label{border:1.5px solid var(--trait);border-radius:12px;padding:12px;display:flex;gap:10px;cursor:pointer}.sk-choix input{width:auto}.aide{display:block;font-weight:400;color:var(--doux);font-size:.9em}</style>'
    '<script src="/assets/achat.js?v=2026-12-27d" data-site="impots" data-couleur="#7A1F33" defer></script>')

def sama_kaye_page():
    import json as _j
    faq = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(r)) for q, r in SAMA_FAQ)
    ld = _j.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": "Sama Kaye", "applicationCategory": "FinanceApplication", "operatingSystem": "Android, iOS, navigateur web",
         "url": "https://impotssenegal.com/carnet/", "inLanguage": ["fr", "wo"], "description": "Carnet de caisse gratuit pour les commerçants, artisans et prestataires du Sénégal : recettes, dépenses, photos des tickets, factures et estimation de la contribution globale unique.",
         "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "XOF", "name": "Gratuit"}, {"@type": "Offer", "price": "9900", "priceCurrency": "XOF", "name": "Pro, un an"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in SAMA_FAQ]}]}, ensure_ascii=False)
    c = ('<p style="font-size:1.12rem">Sama Kaye (« mon carnet » en wolof) est un carnet de caisse sur téléphone. Il sert à savoir chaque jour combien d\'argent est entré, combien est sorti et ce qui reste, à garder la photo de ses tickets, à faire des factures et à connaître sa contribution globale unique avant de la payer.</p>'
         '<p><a class="kaye-btn" href="/carnet/?src=presentation">Ouvrir Sama Kaye %s</a></p>'
         '<h2>Pour qui ?</h2><ul><li><strong>Les commerçants</strong> : boutique, étal au marché, vente en ligne, grossiste de quartier.</li><li><strong>Les artisans</strong> : couture, menuiserie, soudure, coiffure, mécanique.</li><li><strong>Les prestataires</strong> : transport, réparation, ménage, événementiel, services aux entreprises.</li><li><strong>Les petits patrons</strong> qui emploient quelques personnes et veulent suivre leur caisse sans cahier.</li><li><strong>Les professions libérales</strong> (santé, conseil, enseignement), pour suivre recettes et dépenses ; elles ne relèvent pas de la CGU (<a href="/fiches/professions-liberales-bnc-declaration-controlee/">voir la fiche</a>).</li></ul>'
         '<p>Il est pensé pour ceux qui lisent peu ou qui préfèrent le wolof : les montants se tapent avec des touches en forme de billets, l\'application parle en français et s\'utilise en wolof.</p>'
         '<h2>À quoi ça sert ?</h2><ol><li><strong>Savoir ce que vous gagnez.</strong> Chaque fois qu\'un client paie, touchez « J\'ai reçu de l\'argent » ; chaque fois que vous payez quelque chose, « J\'ai dépensé ». Le carnet affiche l\'argent en caisse, le total du mois et le bilan du jour, que vous pouvez envoyer sur WhatsApp.</li>'
         '<li><strong>Garder les preuves.</strong> Prenez en photo le ticket ou la facture au moment de la dépense. En cas de contrôle ou de désaccord avec l\'administration sur votre chiffre d\'affaires (art. 139 et 140), vous avez vos registres et vos pièces.</li>'
         '<li><strong>Préparer l\'impôt.</strong> Sama Kaye estime votre CGU (2 %% du chiffre d\'affaires pour le commerce, 5 %% pour les services, avec un minimum de 25 000 ou 30 000 FCFA, art. 141), vous dit combien mettre de côté et rappelle les dates : déclaration avant le 1<sup>er</sup> mars (art. 147), puis paiement en une fois avant le 1<sup>er</sup> mars si votre CGU ne dépasse pas 100 000 FCFA (art. 145), ou en acomptes d\'un tiers dans les quinze premiers jours de mars et de mai (art. 144).</li>'
         '<li><strong>Faire des factures propres</strong> avec votre NINEA, sans TVA quand vous êtes à la CGU (art. 447 et 448), et la retenue de 5 %% quand une entreprise ou l\'État vous paie une prestation de services (art. 200).</li></ol>'
         '<h2>Gratuit ou Pro</h2><p>Le carnet est gratuit, sans limite de durée. L\'offre Pro coûte 9 900 FCFA par an, payés par Orange Money.</p><div class="table-defile"><table><thead><tr><th></th><th>Gratuit</th><th>Pro</th></tr></thead><tbody>'
         '<tr><td>Carnet des entrées et sorties, hors connexion</td><td>Oui</td><td>Oui</td></tr><tr><td>Compte et sauvegarde du carnet</td><td>Oui</td><td>Oui</td></tr><tr><td>Estimation de la CGU et dates</td><td>Oui</td><td>Oui</td></tr><tr><td>Photos des tickets</td><td>Sur le téléphone</td><td>Aussi en ligne</td></tr><tr><td>Factures</td><td>3 par mois</td><td>Sans limite</td></tr><tr><td>Dossier de déclaration (deux registres et total de l\'année)</td><td>Non</td><td>Oui</td></tr></tbody></table></div>'
         '<section class="faq"><h2 id="faq">Questions fréquentes</h2>%s</section>'
         '<h2>Ce que Sama Kaye ne fait pas</h2><p>Il ne déclare pas à votre place, ne paie pas l\'impôt et ne remplace ni votre centre des services fiscaux ni un expert-comptable. Les montants affichés sont des estimations établies à partir de ce que vous notez.</p>'
         '<script type="application/ld+json">%s</script>') % (ICONES.get("fleche", ""), faq, ld.replace("</", "<\\/"))
    c = c.replace('<section class="faq">', GROUPE_HTML + '<section class="faq">', 1)
    simple("/sama-kaye/", "Sama Kaye : carnet de caisse gratuit pour les indépendants au Sénégal", "Sama Kaye, le carnet de caisse des indépendants",
           "Carnet de caisse gratuit en français et en wolof : entrées, dépenses, photos des tickets, factures avec NINEA et estimation de la CGU. Pour commerçants, artisans et prestataires.",
           c, prio="0.8")


def page_404():
    contenu = head("Page introuvable", "Cette page n'existe pas.", "/404.html", index=False) + "\n<body>\n" + entete("/404") + '\n<main id="contenu">' + bandeau([("/404", "Page introuvable")], "Cette page n'existe pas ou a changé d'adresse") + '<div class="conteneur page-simple"><div class="prose"><form class="cherche" action="/recherche/" method="get" role="search"><label for="q404">Chercher une fiche</label><div class="cherche-ligne"><input id="q404" name="q" type="search"><button type="submit">Chercher</button></div></form><p><a href="/">Retour à l\'accueil</a> · <a href="/fiches/">Toutes les fiches</a> · <a href="/chiffres-cles-cgi/">Chiffres clés</a></p></div></div></main>\n' + pied("/404")
    open(os.path.join(SORTIE, "404.html"), "w", encoding="utf-8").write(contenu)


def fichiers_racine():
    open(os.path.join(SORTIE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n" % (DOMAINE, c, date_modif(c), p) for c, p in SITEMAP) + "</urlset>\n")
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
    theme_pages(); fiches_index(); chiffres_page(); code_pages(); lettres_page(); jeu_page(); veille_page(); outils_pages(); quiz_pages(); nouveau_cgi_page(); suivi_page(); accueil(); pages_simples(); sama_kaye_page(); annuaire.page_annuaire(sm); page_404(); fichiers_racine()
    print("fiches", len(FICHES), "outils", len(OUTILS), "quiz", len(QUIZ), "reperes", len(REPERES), "pages", len(SITEMAP))
