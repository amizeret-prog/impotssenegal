# -*- coding: utf-8 -*-
"""Calculateurs et quiz de impotssenegal.com."""


def champ(id_, label, type_="number", aide="", valeur="", attrs=""):
    a = '<span class="aide">%s</span>' % aide if aide else ""
    if type_ == "number":
        inp = '<input id="%s" name="%s" type="number" inputmode="decimal" min="0" step="any" value="%s"%s>' % (id_, id_, valeur, attrs)
    else:
        inp = '<input id="%s" name="%s" type="%s" value="%s"%s>' % (id_, id_, type_, valeur, attrs)
    return '<div class="champ"><label for="%s">%s%s</label>%s</div>' % (id_, label, a, inp)


def select(id_, label, options, aide=""):
    a = '<span class="aide">%s</span>' % aide if aide else ""
    o = "".join('<option value="%s">%s</option>' % (v, t) for v, t in options)
    return '<div class="champ"><label for="%s">%s%s</label><select id="%s" name="%s">%s</select></div>' % (id_, label, a, id_, id_, o)


PARTS = [("1", "1 part"), ("1.5", "1,5 part"), ("2", "2 parts"), ("2.5", "2,5 parts"), ("3", "3 parts"), ("3.5", "3,5 parts"), ("4", "4 parts"), ("4.5", "4,5 parts"), ("5", "5 parts")]

OUTILS = [
dict(slug="calcul-impot-sur-le-revenu-salaire", court="Impôt sur le salaire", h1="Calculer l'impôt sur le revenu retenu sur un salaire",
 title="Calcul impôt sur le salaire Sénégal : barème, abattement 30 %, parts, TRIMF (CGI 2026)",
 desc="Estimez l'impôt sur le revenu retenu sur un salaire au Sénégal : abattement de 30 % plafonné à 900 000 FCFA, barème de 0 % à 43 %, réduction pour charges de famille selon les parts.",
 icone="calc", calc="ir",
 chapo="Indiquez le salaire brut imposable mensuel et votre nombre de parts. Le calcul applique les articles 168, 173 et 174 du Code général des impôts en vigueur.",
 champs=champ("brut", "Salaire brut imposable mensuel (FCFA)", aide="Salaire, primes et avantages imposables, hors remboursements de frais")
  + select("parts", "Nombre de parts", PARTS, "Voir le tableau des parts dans la fiche : 1 pour un célibataire sans enfant, 1,5 pour un couple marié sans enfant, plus une demi-part par enfant"),
 savoir="<p>Le salaire annuel est diminué d'un abattement de 30 %, plafonné à 900 000 FCFA (art. 168 et 182). Le revenu obtenu, arrondi au millier inférieur, est soumis au barème progressif (art. 173). L'impôt est ensuite réduit selon le nombre de parts, dans la limite d'un minimum et d'un maximum (art. 174). Le résultat ajoute la taxe représentative de l'impôt du minimum fiscal, forfaitaire selon le revenu brut annuel (art. 282).</p>",
 fiche="salaire-retenue-a-la-source-abattement-30",
 base="CGI, art. 168, 173, 174, 182 et 282 (édition DGID de janvier 2025). Estimation pour un salaire régulier sur l'année ; elle ne tient pas compte des autres revenus du foyer ni des cotisations sociales."),

dict(slug="calcul-cfce-contribution-forfaitaire-employeurs", court="Contribution forfaitaire (CFCE)", h1="Calculer la contribution forfaitaire à la charge des employeurs (CFCE)",
 title="Calcul CFCE Sénégal 3 % : simulation avec l'allègement moins de 30 ans (nouveau CGI)",
 desc="Calculez la CFCE de 3 % sur votre masse salariale, et simulez l'économie si la mesure annoncée pour les salaires des moins de 30 ans est adoptée dans le nouveau CGI.",
 icone="calc", calc="cfce",
 chapo="Indiquez la masse salariale brute mensuelle et, pour la simulation, la part versée à des salariés de moins de 30 ans.",
 champs=champ("masse", "Masse salariale brute mensuelle (FCFA)", aide="Salaires, primes, indemnités et avantages ; hors remboursements de frais et prestations familiales")
  + champ("jeunes", "Dont salaires des moins de 30 ans (FCFA)", aide="Facultatif : pour simuler la mesure annoncée"),
 savoir="<p>La CFCE est de 3 % des salaires versés (art. 266 et 267). Le projet de nouveau CGI annonce l'exclusion des salaires des moins de 30 ans de son assiette : cette mesure n'est pas en vigueur. La simulation montre son effet si elle était adoptée telle quelle.</p>",
 fiche="salaires-moins-de-30-ans-contribution-forfaitaire",
 base="CGI, art. 263 à 268 ; note du ministère des Finances sur le projet de nouveau CGI (décembre 2026) pour la simulation."),

dict(slug="calcul-cgu-contribution-globale-unique", court="Contribution globale unique (CGU)", h1="Calculer la contribution globale unique (CGU)",
 title="Calcul CGU Sénégal : 2 % commerçants, 5 % prestataires, minimum, échéances",
 desc="Calculez votre contribution globale unique : 2 % du chiffre d'affaires pour un commerçant, 5 % pour un prestataire, avec le minimum annuel et les échéances de paiement.",
 icone="calc", calc="cgu",
 chapo="Indiquez le chiffre d'affaires de l'année précédente et votre type d'activité.",
 champs=champ("ca", "Chiffre d'affaires annuel TTC de l'année précédente (FCFA)")
  + select("activite", "Activité", [("commerce", "Commerçant ou producteur (2 %)"), ("service", "Prestataire de services (5 %)")]),
 savoir="<p>La CGU s'adresse aux personnes physiques dont le chiffre d'affaires ne dépasse pas 50 millions de FCFA (art. 135). Elle est de 2 % pour les commerçants et producteurs (minimum 25 000 FCFA) et de 5 % pour les prestataires (minimum 30 000 FCFA) (art. 141).</p>",
 fiche="contribution-globale-unique-cgu",
 base="CGI, art. 135, 141, 144 et 145."),

dict(slug="calcul-tva-ht-ttc", court="TVA : HT et TTC", h1="Convertir un prix hors taxes en prix TTC, et l'inverse",
 title="Calcul TVA Sénégal 18 % : HT vers TTC et TTC vers HT",
 desc="Calculez la TVA à 18 % (ou 10 % pour l'hébergement touristique agréé) : du hors taxes au TTC et du TTC au hors taxes.",
 icone="calc", calc="tva",
 chapo="Indiquez un montant et choisissez le sens du calcul.",
 champs=champ("montant", "Montant (FCFA)")
  + select("sens", "Le montant saisi est", [("ht", "Hors taxes (HT)"), ("ttc", "Toutes taxes comprises (TTC)")])
  + select("taux", "Taux", [("18", "18 % (taux normal)"), ("10", "10 % (hébergement touristique agréé)")]),
 savoir="<p>Le taux normal de la TVA est de 18 % ; un taux réduit de 10 % s'applique aux établissements d'hébergement touristique agréés (art. 369).</p>",
 fiche="tva-taux-declaration-facture-electronique",
 base="CGI, art. 369."),

dict(slug="calcul-interets-de-retard-impots", court="Intérêts de retard", h1="Calculer les intérêts de retard sur un impôt payé en retard",
 title="Calcul intérêts de retard impôts Sénégal : 5 % puis 0,5 % par mois (CGI art. 665)",
 desc="Estimez les intérêts de retard d'un impôt payé en retard : 5 % puis 0,5 % par mois supplémentaire, 10 % pour les impôts locaux, et la pénalité éventuelle de 25 %.",
 icone="calc", calc="retard",
 chapo="Indiquez l'impôt dû, sa date limite et la date de paiement.",
 champs=champ("impot", "Impôt dû (FCFA)") + champ("limite", "Date limite de paiement", "date") + champ("paye", "Date de paiement", "date")
  + select("nature", "Nature de l'impôt", [("etat", "Impôt d'État (IR, IS, TVA, retenues…)"), ("local", "Impôt local (foncier, CEL…)")])
  + select("decl", "La déclaration a-t-elle été déposée ?", [("oui", "Oui, déclaration déposée"), ("non", "Non, pas de déclaration")]),
 savoir="<p>L'intérêt de retard est de 5 % du solde impayé, augmenté de 0,5 % par mois ou fraction de mois supplémentaire ; il est de 10 % pour les impôts locaux (art. 665). Le défaut de déclaration ou de paiement entraîne en outre une pénalité de 25 % (art. 671). Le décompte exact des mois est à confirmer auprès de votre centre des services fiscaux.</p>",
 fiche="penalites-interets-de-retard",
 base="CGI, art. 665 et 671. Estimation : nous comptons chaque mois ou fraction de mois au-delà du premier."),

dict(slug="calcul-droits-enregistrement-vente-immeuble", court="Droits sur l'achat d'un bien", h1="Calculer les droits d'enregistrement sur l'achat d'un bien immobilier",
 title="Calcul droits d'enregistrement Sénégal : vente immeuble 5 %, logement social 1 %",
 desc="Estimez les droits d'enregistrement dus sur l'achat d'un terrain, d'une maison ou d'un fonds de commerce au Sénégal, et la taxe de plus-value du vendeur.",
 icone="calc", calc="enreg",
 chapo="Indiquez le prix de vente et la nature du bien. Pour estimer la plus-value du vendeur, ajoutez son prix d'achat.",
 champs=champ("prix", "Prix de vente (FCFA)")
  + select("nature", "Nature de l'opération", [("immeuble", "Immeuble ou fonds de commerce (5 %)"), ("social", "Logement social (1 %)"), ("meuble", "Vente de meubles (3 %)")])
  + champ("achat", "Prix d'achat initial du vendeur (FCFA)", aide="Facultatif : pour estimer la plus-value")
  + select("terrain", "Le bien vendu est", [("bati", "Bâti"), ("nu", "Un terrain non bâti ou insuffisamment bâti")]),
 savoir="<p>La vente d'un immeuble supporte un droit d'enregistrement de 5 %, 1 % pour un logement social et 3 % pour une vente de meubles (art. 472). La plus-value du vendeur est taxée à 10 %, ou 15 % pour un terrain non bâti, après majoration forfaitaire de 20 % du prix d'achat (art. 556 et 557).</p>",
 fiche="droits-enregistrement-vente-immeuble",
 base="CGI, art. 472, 556 et 557. Hors frais de publicité foncière et honoraires du notaire."),

dict(slug="calcul-delais-controle-et-recours", court="Délais de réponse et de recours", h1="Calculer vos délais après un contrôle fiscal",
 title="Délais contrôle fiscal Sénégal : réponse 30 jours, recours hiérarchique 2 mois, tribunal",
 desc="À partir de la date de notification, calculez la date limite pour répondre à un redressement, former un recours hiérarchique et saisir le tribunal.",
 icone="cal", calc="delais",
 chapo="Indiquez la date de réception de la notification de redressement et, si vous l'avez reçu, du titre de perception.",
 champs=champ("notif", "Date de réception de la notification de redressement", "date") + champ("titre", "Date de notification du titre de perception", "date", aide="Facultatif"),
 savoir="<p>Trente jours pour répondre à la notification de redressement, faute de quoi il est réputé accepté (art. 611). Deux mois pour former un recours hiérarchique à compter du titre de perception (art. 707). Trois mois pour la réponse de l'administration, puis deux mois pour saisir le tribunal (art. 708 et 709). Les délais du CGI sont des délais francs (art. 717) : par prudence, agissez avant la date affichée.</p>",
 fiche="controle-fiscal-verification-delais",
 base="CGI, art. 611, 707, 708, 709 et 717. Dates indicatives : en cas de doute, agissez plus tôt."),

dict(slug="calcul-tva-a-reverser-credit", court="TVA à reverser ou crédit", h1="Calculer la TVA à reverser ce mois-ci, ou votre crédit de TVA",
 title="Calcul TVA à payer Sénégal : TVA collectée moins TVA déductible, crédit, remboursement (CGI)",
 desc="Calculez la TVA à reverser au Trésor pour le mois : TVA facturée à vos clients moins TVA déductible sur vos achats et crédit reporté. Avec les règles de déduction et de remboursement du CGI.",
 icone="calc", calc="tvar",
 chapo="Indiquez la TVA facturée à vos clients et la TVA payée sur vos achats du mois.",
 champs=champ("collectee", "TVA facturée sur vos ventes du mois (FCFA)")
  + champ("deductible", "TVA payée sur vos achats du mois (FCFA)", aide="Factures reçues ce mois-ci, ou TVA acquittée à la douane")
  + champ("report", "Crédit de TVA reporté du mois précédent (FCFA)", aide="Facultatif"),
 savoir="<p>La TVA due est la différence entre la TVA facturée et la TVA déductible. La TVA d'une facture se déduit au titre du mois de sa réception, ou plus tard dans un délai de deux ans (art. 379). Un crédit non imputé peut être remboursé sous conditions, à partir de 500 000 FCFA (art. 390 et 391).</p>",
 fiche="credit-de-tva-remboursement",
 base="CGI, art. 369, 372, 379, 390 et 391."),

dict(slug="calcul-contribution-globale-fonciere-loyers", court="Contribution globale foncière", h1="Calculer la contribution globale foncière sur vos loyers",
 title="Calcul CGF Sénégal : impôt sur les loyers, 1/12, 1,5/12 ou 2/12, minimum 30 000 FCFA (CGI art. 78)",
 desc="Vous louez un logement ou un local au Sénégal : calculez votre contribution globale foncière, égale à un mois, un mois et demi ou deux mois de loyer selon le montant annuel, avec le minimum de 30 000 FCFA.",
 icone="calc", calc="cgf",
 chapo="Indiquez le loyer brut perçu, par mois ou par an. Le calcul applique le tarif de l'article 78 du CGI.",
 champs=champ("loyer", "Loyer brut perçu (FCFA)", aide="Total de vos loyers, tous biens confondus")
  + select("periode", "Ce montant est", [("mois", "par mois"), ("an", "par an")]),
 savoir="<p>La contribution globale foncière concerne les propriétaires dont le loyer brut annuel ne dépasse pas 30 millions de FCFA (art. 75). Elle est égale à 1/12 du loyer annuel jusqu'à 12 millions, 1,5/12 de 12 000 001 à 18 millions, 2/12 au-delà, avec un minimum de 30 000 FCFA (art. 78).</p>",
 fiche="revenus-fonciers-loyers-cgf",
 base="CGI, art. 75 à 79. Notre lecture : la fraction s'applique à l'ensemble du loyer annuel."),

dict(slug="calcul-contribution-economique-locale-cel", court="Contribution économique locale (CEL)", h1="Calculer la contribution économique locale de votre entreprise",
 title="Calcul CEL Sénégal : valeur locative 15 % ou 20 %, valeur ajoutée 1 %, minimum 0,15 % (CGI art. 330, 337)",
 desc="Estimez la contribution économique locale due à la commune : 15 % ou 20 % de la valeur locative de vos locaux, plus 1 % de la valeur ajoutée avec un minimum de 0,15 % du chiffre d'affaires.",
 icone="calc", calc="cel",
 chapo="Indiquez la valeur locative annuelle de vos locaux professionnels et, pour la seconde part, votre valeur ajoutée et votre chiffre d'affaires de l'année précédente.",
 champs=champ("loyer", "Valeur locative annuelle des locaux professionnels (FCFA)", aide="Pour un local loué : le loyer facturé sur l'année, hors partie habitation")
  + select("local", "Vos locaux sont", [("loue", "loués ou occupés gratuitement (15 %)"), ("bilan", "inscrits à votre bilan (20 %)")])
  + champ("va", "Valeur ajoutée de l'année précédente (FCFA)", aide="Produits moins charges admises, art. 336")
  + champ("ca", "Chiffre d'affaires de l'année précédente (FCFA)")
  + select("secteur", "Secteur", [("normal", "Cas général (minimum 0,15 %)"), ("faible", "Secteur à faible marge ou à prix réglementés (minimum 0,075 %)")]),
 savoir="<p>La contribution économique locale est due par les entreprises soumises à un régime du bénéfice réel (art. 320). Elle comprend une contribution sur la valeur locative des locaux, de 15 % ou 20 % (art. 330), et une contribution de 1 % sur la valeur ajoutée, au minimum 0,15 % du chiffre d'affaires (art. 337).</p>",
 fiche="contribution-economique-locale-cel",
 base="CGI, art. 320 à 342. Estimation : la valeur locative retenue par l'administration peut différer du loyer facturé (art. 329)."),

dict(slug="calcul-impot-pension-retraite", court="Impôt sur une pension de retraite", h1="Calculer l'impôt sur une pension de retraite",
 title="Calcul impôt pension retraite Sénégal : abattement 40 %, minimum 1,8 million, décote 80 % (CGI)",
 desc="Estimez l'impôt sur le revenu d'une pension de retraite au Sénégal : abattement de 40 % avec un minimum de 1 800 000 FCFA, barème, parts, décote de 80 % pour les pensions de source étrangère.",
 icone="calc", calc="pension",
 chapo="Indiquez la pension mensuelle brute, votre nombre de parts et l'origine de la pension.",
 champs=champ("pension", "Pension mensuelle brute (FCFA)")
  + select("parts", "Nombre de parts", PARTS)
  + select("source", "La pension est versée par", [("senegal", "une caisse établie au Sénégal"), ("etrangere", "une caisse étrangère, sur un compte en FCFA au Sénégal (décote de 80 %)"), ("autre", "une caisse étrangère, sans la condition de compte")]),
 savoir="<p>Les pensions bénéficient d'un abattement de 40 %, au minimum 1 800 000 FCFA par an (art. 164), au lieu de l'abattement de 30 % des salaires (art. 168). Le barème et la réduction pour charges de famille s'appliquent ensuite. Les pensions de source étrangère versées sur un compte en francs CFA au Sénégal ouvrent droit à une décote de 80 % (art. 60 et 180).</p>",
 fiche="pension-retraite-impot-sur-le-revenu",
 base="CGI, art. 60, 164, 168, 173, 174, 180 et 282. Estimation pour un retraité sans autres revenus ; elle ne tient pas compte d'une convention fiscale."),

dict(slug="calcul-avantages-en-nature", court="Avantages en nature", h1="Calculer la valeur imposable de vos avantages en nature",
 title="Calcul avantages en nature Sénégal : logement, véhicule, domestiques, eau, électricité (arrêté 012914)",
 desc="Logement de fonction, véhicule, gardien, cuisinier, eau, électricité, téléphone : calculez la valeur mensuelle des avantages en nature à ajouter à votre salaire imposable, selon le barème officiel.",
 icone="calc", calc="avn",
 chapo="Indiquez les avantages fournis par votre employeur. Le calcul applique le barème de l'arrêté n° 012914 du 31 juillet 2013.",
 champs=select("zone", "Logement situé", [("dakar", "dans la région de Dakar (33 500 FCFA par pièce)"), ("region", "dans un chef-lieu de région (20 000 FCFA par pièce)"), ("autre", "dans une autre localité (13 500 FCFA par pièce)")])
  + champ("pieces", "Nombre de pièces principales du logement", aide="0 si pas de logement de fonction")
  + select("vehicule", "Véhicule de fonction", [("aucun", "Aucun"), ("petit", "11 CV ou moins (26 000 FCFA)"), ("grand", "plus de 11 CV (77 500 FCFA)")])
  + champ("gardien", "Nombre de gardiens ou jardiniers")
  + champ("cuisinier", "Nombre de cuisiniers ou maîtres d'hôtel")
  + champ("autres", "Autres gens de maison")
  + '<fieldset class="champ"><legend>Charges payées par l\'employeur</legend><label><input type="checkbox" name="eau"> Eau (10 500 FCFA)</label> <label><input type="checkbox" name="elec"> Électricité (30 200 FCFA)</label> <label><input type="checkbox" name="tel"> Téléphone (67 000 FCFA)</label></fieldset>'
  + champ("retenue", "Participation retenue chaque mois sur votre salaire (FCFA)", aide="Facultatif : elle vient en déduction"),
 savoir="<p>Les avantages en nature font partie du salaire imposable (art. 164). Leur valeur mensuelle est fixée par l'arrêté n° 012914 du 31 juillet 2013 pris pour l'article 166. Ce que l'employeur retient sur le salaire en contrepartie vient en déduction.</p>",
 fiche="avantages-en-nature-logement-voiture-salaire",
 base="CGI, art. 164 à 166 ; arrêté n° 012914 du 31 juillet 2013, reproduit dans l'édition annotée du CGI de la DGID."),
]


QUIZ = [
dict(slug="nouveau-cgi-vrai-ou-faux", court="Nouveau CGI : vrai ou faux", h1="Nouveau Code général des impôts : vrai ou faux ?",
 desc="Dix affirmations sur le projet de nouveau CGI adopté en Conseil des ministres le 10 décembre 2026 : démêlez le vrai du faux.",
 chapo="Dix affirmations qui circulent sur le nouveau CGI. Chaque réponse cite sa source et renvoie à la fiche.",
 q=[
 ("Le nouveau CGI est en vigueur depuis le 10 décembre 2026.", ["Vrai", "Faux"], 1, "Le 10 décembre 2026, le Conseil des ministres a adopté le projet de loi. Il doit encore être voté, promulgué et publié au Journal officiel.", "nouveau-cgi-quand-entre-en-vigueur"),
 ("Le ministère des Finances justifie la réforme par une pression fiscale d'environ 18 %, sous la norme communautaire de 20 %.", ["Vrai", "Faux"], 0, "C'est l'argument central de la note du ministère des Finances.", "nouveau-cgi-ce-qui-change-pour-vous"),
 ("La réforme annonce une hausse générale des taux d'impôt.", ["Vrai", "Faux"], 1, "Le ministère présente la réforme comme un élargissement de l'assiette, c'est-à-dire du nombre de contribuables, pas comme une hausse générale des taux.", "nouveau-cgi-ce-qui-change-pour-vous"),
 ("Les salaires des moins de 30 ans sortiraient de l'assiette de la contribution forfaitaire à la charge des employeurs.", ["Vrai", "Faux"], 0, "C'est l'une des mesures annoncées en faveur des populations. Elle n'est pas encore en vigueur.", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 ("Aujourd'hui, un paiement en espèces de 50 000 FCFA avec quittance est dispensé de timbre.", ["Vrai", "Faux"], 0, "La loi de finances rectificative pour 2026, mise en vigueur par décret le 19 novembre 2026, a rétabli la dispense jusqu'à 100 000 FCFA (art. 516), que la loi n° 2025-17 avait supprimée.", "timbre-quittances-paiement-especes"),
 ("Le nouveau Code regrouperait les dispositions fiscales de onze textes.", ["Vrai", "Faux"], 0, "Selon le ministère, onze textes sont intégrés dans un Code de cinq livres.", "nouveau-cgi-ce-qui-change-pour-vous"),
 ("Les véhicules électriques seraient exonérés.", ["Vrai", "Faux"], 0, "L'exonération des véhicules électriques figure parmi les mesures environnementales annoncées, avec une taxe sur la pollution automobile.", "vehicules-vignette-taxe-importation"),
 ("Les cliniques privées ne retiennent encore rien sur les honoraires des médecins non salariés.", ["Vrai", "Faux"], 1, "Depuis la loi de finances pour 2025, elles retiennent 10 % (CGI, art. 212 ter). Le nouveau CGI viserait davantage de professions libérales.", "professions-liberales-retenue-a-la-source"),
 ("Le texte intégral du projet de loi est déjà publié, article par article.", ["Vrai", "Faux"], 1, "Seule la note de présentation du ministère circule. Le texte devrait devenir public lors de son dépôt à l'Assemblée nationale.", "nouveau-cgi-quand-entre-en-vigueur"),
 ("Le projet prévoit un crédit d'impôt pour la recherche et le développement.", ["Vrai", "Faux"], 0, "Il figure parmi les mesures en faveur de l'investissement, avec des avantages pour la pharmacie et un régime de recyclage d'actifs.", "investissement-avantages-fiscaux"),
 ]),
dict(slug="impots-droit-ou-mythe", court="Impôts : droit ou mythe ?", h1="Impôts au Sénégal : droit ou mythe ?",
 desc="Dix idées reçues sur les impôts au Sénégal, confrontées au Code général des impôts en vigueur.",
 chapo="Dix idées reçues sur l'impôt sur le revenu, la TVA, la CGU, le foncier et le contrôle fiscal. Chaque réponse cite l'article.",
 q=[
 ("Les parts de famille divisent le revenu imposable, comme en France.", ["Droit", "Mythe"], 1, "Au Sénégal, les parts donnent droit à une réduction d'impôt en pourcentage, avec un minimum et un maximum (CGI, art. 174).", "impot-sur-le-revenu-bareme-parts"),
 ("En dessous de 630 000 FCFA de revenu net imposable par an, on ne paie pas d'impôt sur le revenu.", ["Droit", "Mythe"], 0, "Les personnes dont le revenu net imposable ne dépasse pas 630 000 FCFA sont exonérées (art. 52).", "impot-sur-le-revenu-bareme-parts"),
 ("L'abattement de 30 % sur les salaires n'a pas de plafond.", ["Droit", "Mythe"], 1, "Il est plafonné à 900 000 FCFA par an (art. 168 et 182).", "salaire-retenue-a-la-source-abattement-30"),
 ("Un commerçant à la CGU doit facturer la TVA.", ["Droit", "Mythe"], 1, "La CGU remplace notamment la TVA (art. 134).", "contribution-globale-unique-cgu"),
 ("Une société en perte ne paie aucun impôt.", ["Droit", "Mythe"], 1, "Elle doit l'impôt minimum forfaitaire : 0,5 % du chiffre d'affaires, plafonné à 5 millions (art. 40), sauf exonération de trois ans pour les entreprises nouvelles hors grandes entreprises.", "impot-sur-les-societes-imf-acomptes"),
 ("Sans réponse dans les 30 jours, un redressement fiscal est réputé accepté.", ["Droit", "Mythe"], 0, "Le silence au-delà de trente jours vaut acceptation (art. 611).", "controle-fiscal-verification-delais"),
 ("Le fisc peut contrôler les dix dernières années de n'importe quelle entreprise.", ["Droit", "Mythe"], 1, "Le délai de reprise est de quatre ans ; il ne passe à dix ans qu'en cas d'activité occulte (art. 627 et 629).", "controle-fiscal-verification-delais"),
 ("Une résidence principale modeste peut être exonérée d'impôt foncier.", ["Droit", "Mythe"], 0, "Elle l'est si sa valeur locative ne dépasse pas 1 500 000 FCFA (art. 285).", "contribution-fonciere-impot-sur-les-proprietes"),
 ("Un transfert mobile money supporte encore une taxe de 0,5 % payée par l'usager.", ["Droit", "Mythe"], 1, "La loi de finances rectificative pour 2026 a abrogé la taxe sur les transferts d'argent (art. 395 à 399 ter). Les opérateurs paient à la place une contribution sur leur chiffre d'affaires.", "mobile-money-code-marchand-transferts-impots"),
 ("Une retenue à la source non reversée coûte une pénalité de 50 %.", ["Droit", "Mythe"], 0, "C'est la pénalité prévue par l'article 671, en plus des intérêts de retard.", "penalites-interets-de-retard"),
 ]),
]
