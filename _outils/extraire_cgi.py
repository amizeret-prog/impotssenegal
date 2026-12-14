# -*- coding: utf-8 -*-
"""Extrait le CGI article par article depuis le texte de l'édition DGID (janvier 2025),
puis applique la loi n° 2025-17 (JO n° 7853 du 2 octobre 2025). Produit cgi.json."""
import re, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "..", "sources", "cgi-dgid-janvier-2025.txt")
SUFS = ["", "bis", "ter", "quater", "quinquies", "sexies", "septies", "octies", "nonies", "decies"]

raw = open(SRC, encoding="utf-8").read()
lignes = []
for l in raw.split("\n"):
    s = l.replace("\x0c", "").strip()
    if s in ("SENEGAL – CGI annoté", "Janvier 2025") or re.fullmatch(r"\d{1,4}", s):
        continue
    lignes.append(l.replace("\x0c", ""))
txt = "\n".join(lignes)
parts = txt.split("⸨")
code, annots = [], []
for i, p in enumerate(parts):
    if i % 2 == 0:
        code.append(p)
    else:
        annots.append(p.strip())
        code.append("\n[[ANNOT %d]]\n" % (len(annots) - 1))
code = "".join(code)
code = code[code.index("Article premier. La présente loi"):]

SUF = r"(?: (bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies))?"
PAT = re.compile(r"^Article (premier|\d+)" + SUF + r"\s*[\.\-:]", re.M)
HEAD = re.compile(r"^\s*(LIVRE|TITRE|CHAPITRE|Chapitre|SECTION|Section|SOUS-SECTION|Sous-section|PARAGRAPHE|Paragraphe)\b")


def majuscule(s):
    lettres = [c for c in s if c.isalpha()]
    return lettres and sum(c.isupper() for c in lettres) / len(lettres) > 0.8


def couper_titres(texte):
    """Sépare le corps de l'article des intitulés de structure qui le suivent."""
    ls = texte.rstrip().split("\n")
    for i, l in enumerate(ls):
        if HEAD.match(l) and all((not x.strip()) or HEAD.match(x) or majuscule(x) or (len(x.strip()) < 70 and not re.search(r"[\.;:,]$", x.strip()) and not re.search(r"\d", x)) for x in ls[i + 1:]):
            corps = "\n".join(ls[:i])
            titres, cur = [], None
            for x in ls[i:]:
                if not x.strip():
                    continue
                if HEAD.match(x):
                    cur = x.strip(); titres.append(cur)
                elif majuscule(x) and titres and majuscule(titres[-1].split(":")[-1]):
                    titres[-1] = titres[-1] + " " + x.strip()
                else:
                    titres.append(x.strip())
            return peler(corps, titres)
    return peler(texte, [])


def peler(corps, titres):
    """Intitulés courts en fin d'article (« C. Déclaration et recouvrement ») : ils introduisent l'article suivant."""
    ls = corps.rstrip().split("\n")
    pris = []
    while len(ls) > 1:
        x = ls[-1].strip()
        if not x:
            ls.pop(); continue
        if len(x) < 70 and not re.search(r"[\.;:,»\"\)]$", x) and not re.search(r"\d", x) and not x.startswith(("-", "•", "[[")) and not x.lower().startswith(("et ", "ou ")):
            pris.insert(0, x); ls.pop(); continue
        break
    return "\n".join(ls), pris + titres


ms = list(PAT.finditer(code))
arts, titres_suivants = [], []
for k, m in enumerate(ms):
    fin = ms[k + 1].start() if k + 1 < len(ms) else len(code)
    bloc = code[m.start():fin]
    corps, titres = couper_titres(bloc)
    num = 1 if m.group(1) == "premier" else int(m.group(1))
    arts.append({"num": num, "suf": m.group(2) or "", "brut": corps, "avant": list(titres_suivants), "modif": ""})
    titres_suivants = titres

# ---------------------------------------------------------------- loi n° 2025-17
L = "Loi n° 2025-17 du 27 septembre 2025"
def trouver(n, s=""):
    for i, a in enumerate(arts):
        if a["num"] == n and a["suf"] == s:
            return i
    raise KeyError((n, s))

def inserer_apres(n, s, nouveaux):
    i = trouver(n, s)
    for j, a in enumerate(nouveaux, 1):
        arts.insert(i + j, a)

NOUV = lambda n, s, t, avant=None: {"num": n, "suf": s, "brut": t, "avant": avant or [], "modif": L + " (article créé)"}
inserer_apres(212, "ter", [
 NOUV(212, "quater", "Article 212 quater. Taxe sur les revenus des opérateurs de jeux de hasard\nIl est institué, au profit du budget de l'Etat une taxe sur les revenus des opérateurs de jeux de hasard et de divertissements.\n1) On entend par opérateur de jeux de hasard et de divertissements, toute personne physique ou morale qui organise au Sénégal, à titre principal ou accessoire, des jeux d'argent ou de hasard, des paris ou des pronostics sportifs ou hippiques, fondés sur l'espérance d'un gain en nature ou en argent, susceptible d'être acquis par voie du sort ou d'une autre façon ou sont destinés à procurer un simple divertissement, quel que soit le procédé ou le support utilisé.\n2) La taxe s'applique sur le montant versé à l'opérateur de jeux de hasard et de divertissements.\n3) Le fait générateur de la taxe est constitué par la mise à la disposition de l'opérateur de sommes représentant tout ou partie de sa part de gain quel que soit le procédé ou le support de versement.\n4) Le taux de la taxe est fixé à 20%.\n5) La taxe est retenue par la structure détentrice du monopole des jeux de hasard au Sénégal, sous sa propre responsabilité. Elle est reversée dans les 15 premiers jours du mois suivant celui au cours duquel la retenue a été opérée, au niveau du bureau de recouvrement compétent.\n6) La taxe est liquidée, déclarée et recouvrée comme en matière de taxes sur le chiffre d'affaires et sous les mêmes garanties et sanctions."),
 NOUV(212, "quinquies", "Article 212 quinquies. Prélèvement sur les gains des jeux de hasard\n1) Il est institué, au profit du budget de l'Etat un prélèvement sur les gains versés par les opérateurs de jeux de hasard et de divertissements visés par les dispositions de l'article 212 ter du présent Code.\n2) Le taux du prélèvement est de 20%.\n3) Le prélèvement est effectué par la structure détentrice du monopole des jeux de hasard au Sénégal, sous sa propre responsabilité. Le montant est versé dans les 15 premiers jours du mois suivant celui où la retenue a été opérée, au niveau du bureau de recouvrement compétent.\n4) Les dispositions des articles 188 à 190 du présent Code sont applicables à la taxe sur les gains des jeux de hasard."),
])
inserer_apres(220, "bis", [NOUV(220, "ter", "Article 220 ter. Prélèvement sur les paiements reçus par transfert d'argent\n1) Il est institué, au profit du budget de l'Etat un prélèvement sur les sommes reçues par les personnes physiques ou morales disposant de Code de catégorie de commerçant ou Code marchand, auprès des opérateurs de transferts d'argent.\n2) Le prélèvement est effectué par l'opérateur de transfert d'argent sous sa propre responsabilité, sur chaque paiement enregistré dans le compte du redevable.\n3) Le taux est fixé à 0,5%.\n4) Les prélèvements afférents aux paiements effectués pendant un mois déterminé doivent être versés dans les 15 premiers jours du mois suivant par l'opérateur de transfert d'argent, dans les conditions prévues aux articles 185 et 186.\n5) Les dispositions des articles 188 à 190 du présent Code s'appliquent au Prélèvement sur le transfert d'argent.")])
TTA = {
 395: ("Article 395. Il est institué au profit du budget de l'Etat une taxe sur les opérations de transfert d'argent (TTA).\nLa taxe s'applique sur les opérations de transfert d'argent réalisées par tout moyen ou support technique laissant trace, notamment par voie électronique, téléphonie mobile, télégraphique ou par voie de télex ou télécopie y compris le transfert postal et les paiements par cartes bancaires.",
       ["CHAPITRE II : TAXE SUR LES TRANSFERTS D'ARGENT", "Section première. Champ d'application", "Sous-section 1. Opérations imposables"]),
 396: ("Article 396. Sont assujettis à la taxe :\n1) les personnes physiques ou morales qui effectuent, à titre principal ou accessoire, des opérations de transfert d'argent ;\n2) les banques, les établissements financiers et les entreprises du système financier décentralisé.", ["Sous-section 2. Assujettis"]),
 397: ("Article 397. Sont exonérés de la taxe sur les opérations de transfert d'argent :\n1. les dépôts en numéraire ;\n2. les retraits d'espèces dont le montant ne dépasse pas 20.000 francs en vingt-quatre heures ;\n3. les virements bancaires ;\n4. les transferts de fonds au sein du réseau de distribution et de leurs partenaires, par les entreprises prestataires de services de paiement ;\n5. les virements et transferts effectués par l'Etat et les collectivités territoriales ou pour leur compte ;\n6. les transferts pour les paiements de salaires ou de bourses d'études, quelle que soit la qualité de l'émetteur ou du bénéficiaire.", ["Sous-section 3. Exonérations"]),
 398: ("Article 398. L'assiette de la taxe sur les opérations de transfert d'argent est constituée par le montant des sommes transférées à l'exclusion de la taxe sur les activités financières et de la taxe sur le transfert d'argent elle-même. La commission versée lors de l'envoi ou du retrait ne rentre pas dans la base imposable.", ["Section II. Assiette, taux, fait générateur, exigibilité et recouvrement", "Sous-section 1. Base imposable"]),
 399: ("Article 399. Le taux de la taxe sur les opérations de transfert d'argent est fixé à 0.5%.\nDans tous les cas le montant de la taxe ne peut dépasser deux mille (2.000) francs par transaction.", ["Sous-section 2. Taux applicable"]),
}
for n, (t, av) in TTA.items():
    a = arts[trouver(n)]
    a["brut"], a["avant"], a["modif"] = t, av, L + " (article rétabli)"
inserer_apres(399, "", [
 NOUV(399, "bis", "Article 399 bis. Le fait générateur de la taxe est constitué par le débit ou le crédit du compte de l'expéditeur, du donneur d'ordre ou du bénéficiaire.\nLa taxe sur les opérations de transfert d'argent est exigible dans le mois qui suit celui du fait générateur, sous les mêmes conditions et garanties que la TVA.\n[[NOTE Sous-section 4. Obligations du redevable légal : les personnes visées à l'article 396 sont tenues de collecter la taxe sur chaque opération et de la reverser, sous leur propre responsabilité, sans aucune déduction.]]", ["Sous-section 3. Fait générateur et exigibilité"]),
 NOUV(399, "ter", "Article 399 ter. La taxe sur les opérations de transfert d'argent est recouvrée suivant les mêmes conditions et garanties que la TVA.\nLe non-respect des règles susvisées est sanctionné comme en matière de TVA.", ["Sous-section 5. Recouvrement"]),
])
a400 = arts[trouver(400)]
a400["avant"] = [t.replace("CHAPITRE II : TAXE SUR LES ACTIVITES FINANCIERES", "CHAPITRE III : TAXE SUR LES ACTIVITES FINANCIERES") for t in a400["avant"]]

def remplacer(n, s, ancien, nouveau):
    a = arts[trouver(n, s)]
    b = re.sub(r"\s+", " ", a["brut"])
    if ancien not in b:
        raise SystemExit("introuvable dans art. %d %s : %s" % (n, s, ancien[:60]))
    a["brut"] = b.replace(ancien, nouveau)
    a["modif"] = L + " (article modifié)"

remplacer(413, "", "a) 50 % pour les alcools et liquides alcoolisés. Toutefois, pour les boissons alcoolisées produites localement, le taux est de 25 %.", "\na) 65% pour les alcools et liquides alcoolisés. Toutefois, pour les boissons alcoolisées produites localement, le taux de la taxe est de 40%.\n")
remplacer(434, "", "Le taux de la taxe est fixé à 70%.", "Le taux de la taxe est fixé à 100%.")
a = arts[trouver(439)]; a["brut"], a["modif"] = "Article 439. La taxe s'applique à tous les véhicules importés au Sénégal.", L + " (article modifié)"
a = arts[trouver(516)]
b = a["brut"]; i = b.index("Timbre des quittances")
a["brut"] = b[:i] + "Timbre des quittances\nSauf pour des acquisitions de produits limitativement énumérées par arrêté du Ministre en charge des Finances, le droit de timbre des quittances est fixé à 1% sur le montant total du paiement en espèces.\nA l'exception des imprimés utilisés par les systèmes financiers décentralisés, les reçus constatant des dépôts d'espèces effectués chez une banque, un établissement financier, un courtier en valeurs mobilières ou la Caisse des Dépôts et Consignations, sont frappés d'un droit de timbre de 200 francs."
a["modif"] = L + " (dernier tiret modifié)"

# ---------------------------------------------------------------- mise en forme
MARQ = re.compile(r"^(\d+[\.\)°]\s|\d+\)\s?|[a-z]\)\s|[IVX]+[\.\-]\s|[-•]\s|\((Loi|Ordonnance|LF)|[A-Z]\.\s|\[\[)")
def blocs(corps):
    ls = [l.strip() for l in corps.split("\n")]
    out = []
    for l in ls:
        if not l:
            continue
        if l.startswith("[[ANNOT"):
            out.append(["annot", int(re.search(r"\d+", l).group())]); continue
        if l.startswith("[[NOTE"):
            out.append(["note", l[7:-2].strip()]); continue
        if out and out[-1][0] == "p" and not re.search(r"[\.:;»\"!?]$", out[-1][1]) and not MARQ.match(l):
            out[-1][1] += " " + l
        elif out and out[-1][0] == "p" and re.search(r"[,a-zé]$", out[-1][1]) and not MARQ.match(l):
            out[-1][1] += " " + l
        else:
            out.append(["p", l])
    return out

def ident(a):
    return str(a["num"]) + ("-" + a["suf"] if a["suf"] else "")

res = []
for a in arts:
    b = blocs(a["brut"])
    premier = b[0][1] if b and b[0][0] == "p" else ""
    m = re.match(r"Article (premier|\d+)(?: [a-z]+)?\s*[\.\-:]\s*(.*)", premier)
    reste = m.group(2) if m else premier
    refs = []
    while True:
        mm = re.match(r"\(((?:Loi|Ordonnance|LF)[^)]*)\)\s*\.?\s*(.*)", reste)
        if not mm:
            break
        refs.append(mm.group(1)); reste = mm.group(2)
    titre = ""
    mt = re.match(r"([A-ZÉÈÀÇ][^\.;:]{2,90}?)\s*(?:\.\s+|$)(.*)", reste)
    if mt and len(mt.group(1).split()) <= 12 and not re.search(r"\b(est|sont|doit|peut|peuvent|sera|seront|ont|a)\b", mt.group(1)) and len(premier.split()) > 0:
        if mt.group(2) or len(b) > 1:
            titre, reste = mt.group(1).strip(), mt.group(2)
    if b and b[0][0] == "p":
        b[0][1] = reste
        if not reste.strip():
            b = b[1:]
    res.append({"id": ident(a), "num": a["num"], "suf": a["suf"], "titre": titre, "refs": refs, "blocs": b, "avant": a["avant"], "modif": a["modif"]})

TABLES = {
 "78": ("Niveau de revenu brut annuel", "3. En aucun cas", ["Loyer brut annuel", "Fraction du loyer", "Impôt équivalent"], [["De 1 à 12 000 000", "1/12", "1 mois de loyer"], ["De 12 000 001 à 18 000 000", "1,5/12", "1 mois et demi de loyer"], ["À partir de 18 000 001", "2/12", "2 mois de loyer"]]),
 "173": ("Tranche Taux", "2. (Loi", ["Tranche de revenu imposable", "Taux"], [["0 à 630 000", "0 %"], ["630 001 à 1 500 000", "20 %"], ["1 500 001 à 4 000 000", "30 %"], ["4 000 001 à 8 000 000", "35 %"], ["8 000 001 à 13 500 000", "37 %"], ["13 500 001 à 50 000 000", "40 %"], ["Plus de 50 000 000", "43 %"]]),
 "174a": ("Nombre de parts Taux", "(Loi n° 2022-19", ["Nombre de parts", "Taux", "Minimum", "Maximum"], [["1", "0 %", "0", "0"], ["1,5", "10 %", "100 000", "300 000"], ["2", "15 %", "200 000", "650 000"], ["2,5", "20 %", "300 000", "1 100 000"], ["3", "25 %", "400 000", "1 650 000"], ["3,5", "30 %", "500 000", "2 030 000"], ["4", "35 %", "600 000", "2 490 000"], ["4,5", "40 %", "700 000", "2 755 000"], ["5", "45 %", "800 000", "3 180 000"]]),
 "174b": ("Situation de famille", "Chaque enfant", ["Situation de famille", "Nombre de parts"], [["Célibataire, divorcé ou veuf sans enfant en charge", "1"], ["Marié sans enfant à charge", "1,5"], ["Célibataire ou divorcé ayant 1 enfant en charge", "1,5"], ["Marié ou veuf ayant 1 enfant en charge", "2"], ["Célibataire ou divorcé ayant 2 enfants en charge", "2"], ["Marié ou veuf ayant 2 enfants en charge", "2,5"], ["Célibataire ou divorcé ayant 3 enfants en charge", "2,5"], ["Marié ou veuf ayant 3 enfants en charge", "3"], ["Célibataire ou divorcé ayant 4 enfants en charge", "3"], ["Et ainsi de suite, en augmentant d'une demi-part par enfant à la charge du contribuable", ""]]),
 "169": ("Revenu forfaitaire Éléments du train de vie", "", ["Éléments du train de vie", "Revenu forfaitaire annuel correspondant"], [
  ["1. Résidences principales et secondaires, au Sénégal ou hors du Sénégal", "3 fois la valeur locative réelle"],
  ["Majoration par piscine", "500.000 F"],
  ["2. Gardiens, cuisinier, jardinier et autres", "400.000 F par personne"],
  ["3. Voiture de tourisme d'une puissance supérieure à 20 CV", "3.000.000 FCFA par voiture"],
  ["Voiture d'une puissance comprise entre 20 et 15 CV", "2.500.000 F par voiture"],
  ["Voiture d'une puissance inférieure à 15 CV", "2.000.000 F par voiture"],
  ["4. Bateaux de plaisance à voiles, jusqu'à 3 tonneaux", "200.000 F"],
  ["par tonneau au-dessus de 3, jusqu'à 10", "5.000 F"],
  ["au-dessus de 10", "100.000 F"],
  ["5. Bateaux de plaisance à moteur fixe hors-bord, pour les 20 premiers CV", "300.000 F"],
  ["par cheval-vapeur supplémentaire", "20.000 F"],
  ["6. Chevaux de course, par cheval pur-sang", "1.500.000 F"],
  ["par cheval demi-sang", "1.000.000 F"],
  ["par cheval local", "500.000 F"],
  ["7. Vergers", "en fonction du revenu cadastral moyen à l'hectare"],
  ["8. Avions de tourisme", "20.000.000 F"],
  ["9. Voyages à l'étranger : coût du voyage", "coût réel"],
  ["Voyages à l'étranger : frais de séjour", "75.000 F par jour"]],
  ["Toutefois, la base ainsi déterminée est réduite de moitié pour les voitures qui sont affectées à titre principal à usage professionnel, cette réduction étant limitée à un seul véhicule.", "Pour les voyages à l'étranger, le revenu à retenir sera fonction du coût du voyage et de la durée du séjour."]),
 "468": ("Age de l’usufruitier", "L'usufruit constitué", ["Âge de l'usufruitier", "Valeur de l'usufruit", "Valeur de la nue-propriété"], [
  ["Moins de 20 ans révolus", "7/10", "3/10"], ["Moins de 30 ans révolus", "6/10", "4/10"], ["Moins de 40 ans révolus", "5/10", "5/10"], ["Moins de 50 ans révolus", "4/10", "6/10"], ["Moins de 60 ans révolus", "3/10", "7/10"], ["Moins de 70 ans révolus", "2/10", "8/10"], ["Plus de 70 ans révolus", "1/10", "9/10"]],
  ["Pour déterminer la valeur de la nue-propriété, il n’est tenu compte que des usufruits ouverts au jour de la mutation de cette nue-propriété."]),
 "274": ("Catégorie exceptionnelle", None, ["Catégorie", "Tarif"], [["Catégorie exceptionnelle", "24 000 francs"], ["Première catégorie", "8 000 francs"], ["Deuxième catégorie", "4 500 francs"], ["Troisième catégorie", "2 400 francs"], ["Quatrième catégorie", "600 francs"]]),
 "282": ("Tranches de revenus", None, ["Revenu brut annuel", "TRIMF"], [["0 à 599 999", "900"], ["600 000 à 999 999", "3 600"], ["1 000 000 à 1 999 999", "4 800"], ["2 000 000 à 6 999 999", "12 000"], ["7 000 000 à 11 999 999", "18 000"], ["12 000 000 et plus", "36 000"]]),
}
RA = {r["id"]: r for r in res}
for cle, val in TABLES.items():
    debut, fin, tete, lignes_t = val[:4]
    apres = val[4] if len(val) > 4 else []
    r = RA[cle.rstrip("ab")]
    b = r["blocs"]
    i = next(k for k, x in enumerate(b) if x[0] == "p" and x[1].startswith(debut))
    if fin == "":
        j = len(b)
    else:
        j = next((k for k in range(i + 1, len(b)) if b[k][0] != "p" or (fin and b[k][1].startswith(fin))), len(b)) if fin else i + 1
    r["blocs"] = b[:i] + [["table", tete, lignes_t]] + [["p", x] for x in apres] + b[j:]

# ---- annexes : sorties des articles qui les hébergent, tableaux reconstitués d'après le PDF (pdfplumber)
def detacher(hote, debut, ident, label, titre):
    r = RA[hote]
    b = r["blocs"]
    i = next(k for k, x in enumerate(b) if x[0] == "p" and x[1].startswith(debut))
    ann = {"id": ident, "num": r["num"], "suf": "", "label": label, "titre": titre, "refs": [], "blocs": b[i:], "avant": [], "modif": ""}
    r["blocs"] = b[:i]
    res.insert(res.index(r) + 1, ann)
    RA[ident] = ann
    return ann

a3 = detacher("350", "ANNEXE III", "annexe-3", "Annexe III", "Provisions constituées par les entreprises de navigation maritime agréées")
a3["blocs"][0] = ["p", a3["blocs"][0][1].replace("ANNEXE III PROVISIONS CONSTITUEES PAR LES ENTREPRISES DE NAVIGATION MARITIME AGREEES ", "")]
a2 = detacher("350", "ANNEXE II", "annexe-2", "Annexe II", "Tarif des licences")
b2 = a2["blocs"]
b2[0] = ["p", b2[0][1].replace("ANNEXE II TARIF DES LICENCES ", "")]
k = next(n for n, x in enumerate(b2) if x[0] == "p" and "Classes Commune de Dakar" in x[1])
avant_t = b2[k][1].split("Classes Commune de Dakar")[0].strip()
LIC = [["Première classe", "175.000", "130.000", "90.000", "30.000"], ["Deuxième classe", "100.000", "80.000", "50.000", "18.000"], ["Troisième classe", "70.000", "45.000", "35.000", "12.000"], ["Quatrième classe", "50.000", "35.000", "25.000", "9.000"], ["Cinquième classe", "35.000", "25.000", "18.000", "6.000"]]
reste = b2[k][1].split("6.000", 1)[1].strip() if "6.000" in b2[k][1] else ""
b2[k:k + 1] = [["p", avant_t], ["table", ["Classe", "Commune de Dakar", "Autres communes de la région de Dakar", "Chefs-lieux de régions autres que Dakar", "Autres localités"], LIC]] + ([["p", reste]] if reste else [])
a1 = detacher("451", "ANNEXE I", "annexe-1", "Annexe I", "Liste des médicaments, produits pharmaceutiques et matériels spécialisés pour l'activité médicale")
a1["blocs"] = [["note", "Liste à laquelle renvoie l'article 361, 2 (exonération de TVA). Tableau reconstitué d'après le PDF de la DGID, pages 215 à 219."], ["table", ["Code produit", "Libellé produit"], json.load(open(os.path.join(ICI, "annexe1.json"), encoding="utf-8"))]]

json.dump({"articles": res, "annots": annots, "source": "CGI annoté DGID, mis à jour janvier 2025 (SHA-256 dd900a24…64dd) ; loi n° 2025-17, JO n° 7853 du 2 octobre 2025"}, open(os.path.join(ICI, "cgi.json"), "w"), ensure_ascii=False)
print("articles", len(res), "titres", sum(1 for r in res if r["titre"]), "modifiés", sum(1 for r in res if r["modif"]))
