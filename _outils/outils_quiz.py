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


def case(nom, legende, texte):
    return '<fieldset class="champ"><legend>%s</legend><label><input type="checkbox" name="%s"> %s</label></fieldset>' % (legende, nom, texte)


PARTS = [("1", "1 part"), ("1.5", "1,5 part"), ("2", "2 parts"), ("2.5", "2,5 parts"), ("3", "3 parts"), ("3.5", "3,5 parts"), ("4", "4 parts"), ("4.5", "4,5 parts"), ("5", "5 parts")]

OUTILS = [
dict(slug="calcul-impot-sur-le-revenu-salaire", court="Impôt sur le salaire", h1="Calculer l'impôt sur le revenu retenu sur un salaire",
 title="Calcul impôt sur le salaire Sénégal : barème, abattement 30 %, parts, TRIMF (CGI 2026)",
 desc="Estimez l'impôt sur le revenu retenu sur un salaire au Sénégal : abattement de 30 % plafonné à 900 000 FCFA, barème de 0 % à 43 %, réduction pour charges de famille selon les parts.",
 icone="calc", calc="ir",
 chapo="Indiquez le salaire brut imposable mensuel et votre nombre de parts. Le calcul applique les articles 168, 173 et 174 du Code général des impôts en vigueur.",
 champs=champ("brut", "Salaire brut imposable mensuel (FCFA)", aide="Salaire, primes et avantages imposables, hors remboursements de frais. Ne retranchez pas vous-même la cotisation IPM : utilisez le champ ci-dessous")
  + champ("ipm_sal", "Cotisation IPM à votre charge, par mois (FCFA, facultatif)", aide="Part salariale de l'assurance maladie (IPM), exonérée dans la limite de 10 % du revenu brut salarial (CGI, art. 167, 15°). Laissez vide si vous ne la connaissez pas : l'impôt affiché est alors un maximum")
  + select("parts", "Nombre de parts", PARTS, "Nombre de parts (CGI, art. 174 à 178) : 1 pour une personne seule sans enfant à charge, 1,5 pour une personne mariée sans enfant ; une demi-part par enfant à charge, attribuée à chacun des parents qui ont des revenus (art. 174-2) ; une demi-part de plus si un seul conjoint a des revenus imposables (art. 174-3) ; 1,5 part pour un célibataire, divorcé ou veuf sans enfant à charge qui a perdu un enfant, est titulaire d'une pension d'invalidité de 40 % au moins ou a adopté un enfant (art. 175) ; 5 parts au maximum (art. 174-4) ; 1,5 part au maximum pour une personne qui ne réside pas au Sénégal (art. 176). La situation retenue est celle du 1er janvier (art. 178). Faites confirmer votre nombre de parts auprès de votre employeur ou de votre centre des services fiscaux en cas de doute.")
  + case("conjoint", "Conjoint sans revenus (option)", "Mon conjoint ne dispose pas de revenus : retenir aussi sa TRIMF (art. 276)"),
 savoir="<p>Le salaire annuel est diminué d'un abattement de 30 %, plafonné à 900 000 FCFA (art. 168 et 182). Le revenu obtenu, arrondi au millier inférieur, est soumis au barème progressif (art. 173). L'impôt est ensuite réduit selon le nombre de parts, dans la limite d'un minimum et d'un maximum (art. 174). Le résultat ajoute la taxe représentative de l'impôt du minimum fiscal, forfaitaire selon le revenu brut annuel (art. 282). Lue à la lettre, la règle de l'article 276 rend le salarié imposable pour lui-même et pour son conjoint qui ne dispose pas de revenus : une option permet d'ajouter la seconde TRIMF, à confirmer auprès de votre employeur ou de votre centre des services fiscaux.</p>",
 fiche="salaire-retenue-a-la-source-abattement-30",
 base="CGI, art. 167 (15°), 168, 173 à 178, 182, 276 et 282 (édition DGID de janvier 2025). Estimation pour un salaire régulier sur l'année ; elle ne tient pas compte des autres revenus du foyer. Seule la part salariale de l'IPM, si vous l'indiquez, est exonérée (art. 167, 15°)."),

dict(slug="calcul-cfce-contribution-forfaitaire-employeurs", court="Contribution forfaitaire (CFCE)", h1="Calculer la contribution forfaitaire à la charge des employeurs (CFCE)",
 title="Calcul CFCE Sénégal 3 % : simulation avec l'allègement 30 ans au plus (nouveau CGI)",
 desc="Calculez la CFCE de 3 % sur votre masse salariale, et simulez l'économie si le projet de nouveau CGI, qui exclut les salaires des travailleurs de 30 ans au plus, est adopté.",
 icone="calc", calc="cfce",
 chapo="Indiquez la masse salariale brute mensuelle et, pour la simulation, la part versée à des salariés de 30 ans au plus.",
 champs=champ("masse", "Masse salariale brute mensuelle (FCFA)", aide="Salaires, primes, indemnités et avantages ; hors remboursements de frais et prestations familiales")
  + champ("jeunes", "Dont salaires des travailleurs de 30 ans au plus (FCFA)", aide="Facultatif : pour simuler le projet de nouveau CGI")
  + select("statut", "Votre situation", [("general", "Cas général : employeur au réel"), ("cgu", "Contribuable à la CGU ou à la CGF (CFCE non due séparément)"), ("nouvelle", "Entreprise nouvelle hors service des grandes entreprises, depuis moins de trois ans (non due)"), ("exoneree", "État, collectivité ou entreprise exonérée (art. 253 et 263)")]),
 savoir="<p>La CFCE est de 3 % des salaires versés (art. 266 et 267). Elle n'est pas due par l'État et les collectivités, par les contribuables à la CGU ou à la CGF, par les entreprises nouvelles qui ne relèvent pas du service des grandes entreprises pendant trois ans, ni par les entreprises exonérées au titre des articles 253 et 263 (art. 74, 134 et 263). Elle est versée avec les retenues sur salaires, dans les quinze premiers jours du mois suivant, ou chaque trimestre pour le réel simplifié et lorsque les retenues mensuelles ne dépassent pas 20 000 FCFA (art. 185 et 268). Le projet de nouveau CGI exclurait de l'assiette les salaires des travailleurs âgés de trente ans au plus (projet, article 294) : cette mesure n'est pas en vigueur. La simulation montre son effet si elle était adoptée telle quelle.</p>",
 fiche="salaires-moins-de-30-ans-contribution-forfaitaire",
 base="CGI, art. 74, 134, 185 et 263 à 268 ; projet de loi n° 45/2026, article 294, pour la simulation."),

dict(slug="calcul-cgu-contribution-globale-unique", court="Contribution globale unique (CGU)", h1="Calculer la contribution globale unique (CGU)",
 title="Calcul CGU Sénégal : 2 % commerçants, 5 % prestataires, minimum, échéances",
 desc="Calculez votre contribution globale unique : 2 % du chiffre d'affaires pour un commerçant, 5 % pour un prestataire, avec le minimum annuel et les échéances de paiement.",
 icone="calc", calc="cgu",
 chapo="Indiquez le chiffre d'affaires de l'année précédente et votre type d'activité.",
 champs=champ("ca", "Chiffre d'affaires annuel TTC de l'année précédente (FCFA)")
  + select("activite", "Activité", [("commerce", "Commerçant ou producteur (2 %)"), ("service", "Prestataire de services (5 %)")])
  + select("exclusion", "Votre activité relève-t-elle d'un cas exclu ?", [("aucune", "Non, aucun des cas ci-dessous"), ("bnc", "Profession libérale ou autre activité non commerciale (art. 136)"), ("associe", "Associé d'une société de personnes visé à l'article 51 (art. 136)"), ("immo", "Vente, lotissement, location ou gestion d'immeubles (art. 136)")], "La CGU ne s'applique pas à ces activités : aucun montant n'est alors calculé")
  + select("retour", "Votre régime les années précédentes", [("non", "CGU, ou début d'activité"), ("oui", "Réel simplifié ou normal, chiffre d'affaires redescendu sous 50 millions depuis moins de trois exercices (art. 130)")]),
 savoir="<p>La CGU s'adresse aux personnes physiques dont le chiffre d'affaires ne dépasse pas 50 millions de FCFA (art. 135). Elle est de 2 % pour les commerçants et producteurs (minimum 25 000 FCFA) et de 5 % pour les prestataires (minimum 30 000 FCFA) (art. 141). Elle ne s'applique pas aux professions libérales et autres activités non commerciales, aux associés des sociétés de personnes de l'article 51, ni aux activités de vente, lotissement, location ou gestion d'immeubles (art. 136). Un contribuable dont le chiffre d'affaires est redescendu sous 50 millions ne revient à la CGU qu'après trois exercices consécutifs sous ce seuil, sauf option pour le régime simplifié (art. 130).</p><p>Le projet de nouveau CGI, pas encore en vigueur, remplacerait ce pourcentage par un montant fixe pour les détaillants, les artisans et les transporteurs (projet, article 141) : <a href=\"/fiches/secteur-informel-nouveau-cgi/\">voir les montants</a>.</p>",
 fiche="contribution-globale-unique-cgu",
 base="CGI, art. 130, 135, 136, 141, 144 et 145."),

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
 desc="Estimez les intérêts de retard d'un impôt payé en retard : 5 % puis 0,5 % par mois supplémentaire, 10 % pour les impôts locaux, et la pénalité de l'article 671 (25 %, 50 % ou 100 % selon la situation).",
 icone="calc", calc="retard",
 chapo="Indiquez l'impôt dû, sa date limite et la date de paiement.",
 champs=champ("impot", "Impôt dû (FCFA)") + champ("limite", "Date limite de paiement", "date") + champ("paye", "Date de paiement", "date")
  + select("nature", "Nature de l'impôt", [("etat", "Impôt d'État (IR, IS, TVA, retenues…)"), ("local", "Impôt local (foncier, CEL…)")])
  + select("penalite", "Situation", [("paiement", "Retard de paiement (25 %)"), ("retenue", "Retenue ou taxe collectée non reversée, ou mauvaise foi (50 %)"), ("recidive", "Récidive ou activité non déclarée (100 %)")], "Pénalité de l'article 671, qui s'ajoute aux intérêts de retard de l'article 665"),
 savoir="<p>L'intérêt de retard est de 5 % du solde impayé, augmenté de 0,5 % par mois ou fraction de mois supplémentaire ; il est de 10 % pour les impôts locaux (art. 665). Le défaut de déclaration ou de paiement entraîne en outre une pénalité de 25 % des droits éludés, déclaration déposée ou non (art. 671, I) ; elle est portée à 50 % en cas de défaut de reversement d'impôts collectés ou retenus ou de mauvaise foi (art. 671, III), et à 100 % en cas de récidive ou d'activité non déclarée (art. 671, IV). Les amendes et pénalités sont doublées en cas de récidive (art. 671, VII). Le décompte exact des mois est à confirmer auprès de votre centre des services fiscaux.</p>",
 fiche="penalites-interets-de-retard",
 base="CGI, art. 665 et 671. Estimation : nous comptons chaque mois ou fraction de mois au-delà du premier."),

dict(slug="calcul-droits-enregistrement-vente-immeuble", court="Droits sur l'achat d'un bien", h1="Calculer les droits d'enregistrement sur l'achat d'un bien immobilier",
 title="Calcul droits d'enregistrement Sénégal : vente immeuble 5 %, logement social 1 %",
 desc="Estimez les droits d'enregistrement dus sur l'achat d'un terrain, d'une maison ou d'un fonds de commerce au Sénégal, et la taxe de plus-value immobilière du vendeur pour un immeuble.",
 icone="calc", calc="enreg",
 chapo="Indiquez le prix de vente et la nature du bien. Pour estimer la plus-value du vendeur, ajoutez son prix d'achat.",
 champs=champ("prix", "Prix de vente (FCFA)")
  + select("nature", "Nature de l'opération", [("immeuble", "Immeuble (5 %, art. 472-II-1)"), ("fonds", "Fonds de commerce ou clientèle (5 %, art. 472-II-5)"), ("social", "Logement social vendu par un promoteur agréé de l'habitat social, dans les conditions du décret n° 2016-448 (1 %, art. 472-V-1)"), ("meuble", "Vente de meubles, hors véhicules (3 %, art. 472-III-1)"), ("occasion", "Véhicule d'occasion cédé de gré à gré (2 %, art. 472-IV-4)"), ("neuf", "Véhicule neuf cédé de gré à gré (1 %, art. 472-V-10)")])
  + champ("achat", "Prix d'achat initial du vendeur (FCFA)", aide="Facultatif : pour estimer la plus-value, pour un immeuble seulement")
  + champ("amelio", "Dépenses d'amélioration et commissions d'intermédiaire justifiées (FCFA)", aide="Facultatif : déduites de la plus-value (art. 558)")
  + select("terrain", "Le bien vendu est", [("bati", "Bâti"), ("nu", "Un terrain non bâti ou insuffisamment bâti")]),
 savoir="<p>La vente d'un immeuble supporte un droit d'enregistrement de 5 %, 1 % pour un logement social et 3 % pour une vente de meubles (art. 472). La plus-value du vendeur est taxée à 10 %, ou 15 % pour un terrain non bâti, après majoration forfaitaire de 20 % du prix d'achat (art. 556 et 557) ; elle vise les terrains, bâtis ou non, et les droits réels immobiliers, et non la cession directe d'un fonds de commerce. Les dépenses d'amélioration permanente et les commissions d'intermédiaires sont déductibles, et le prix d'acquisition est réévalué par des coefficients fixés par arrêté (art. 558) : ce calcul ne les applique pas et surestime donc souvent la plus-value.</p>",
 fiche="droits-enregistrement-vente-immeuble",
 base="CGI, art. 472, 556 à 558 et 562 ; décret n° 2016-448. Hors frais de publicité foncière et honoraires du notaire."),

dict(slug="calcul-delais-controle-et-recours", court="Délais de réponse et de recours", h1="Calculer vos délais après un contrôle fiscal",
 title="Délais contrôle fiscal Sénégal : réponse 30 jours, recours hiérarchique 2 mois, tribunal",
 desc="À partir de la date de notification, calculez la date limite pour répondre à un redressement, former un recours hiérarchique et saisir le tribunal.",
 icone="cal", calc="delais",
 chapo="Indiquez la date de réception de la notification de redressement et, si vous l'avez reçu, du titre de perception.",
 champs=champ("notif", "Date de réception de la notification de redressement", "date") + champ("titre", "Date de notification du titre de perception", "date", aide="Facultatif"),
 savoir="<p>Trente jours pour répondre à la notification de redressement, faute de quoi il est réputé accepté (art. 611). Deux mois pour former un recours hiérarchique à compter du titre de perception (art. 707). Trois mois pour la réponse de l'administration, puis deux mois pour saisir le tribunal (art. 708 et 709). Les délais du CGI sont des délais francs (art. 717) : le jour de la notification n'est pas compté, un délai de trente jours expire le trente et unième jour, un délai en mois expire le jour de même quantième, et un délai qui expire un jour non ouvrable est prorogé au premier jour ouvrable suivant. Par prudence, déposez avant la date affichée.</p>",
 fiche="controle-fiscal-verification-delais",
 base="CGI, art. 611, 707, 708, 709 et 717. Dates indicatives : en cas de doute, agissez plus tôt."),

dict(slug="calcul-tva-a-reverser-credit", court="TVA à reverser ou crédit", h1="Calculer la TVA à reverser ce mois-ci, ou votre crédit de TVA",
 title="Calcul TVA à payer Sénégal : TVA collectée moins TVA déductible, crédit, remboursement (CGI)",
 desc="Calculez la TVA à reverser au Trésor pour le mois : TVA facturée à vos clients moins TVA déductible sur vos achats et crédit reporté. Avec les règles de déduction et de remboursement du CGI.",
 icone="calc", calc="tvar",
 chapo="Indiquez la TVA facturée à vos clients et la TVA payée sur vos achats du mois.",
 champs=champ("collectee", "TVA facturée sur vos ventes du mois (FCFA)")
  + champ("deductible", "TVA payée sur vos achats du mois (FCFA)", aide="Factures reçues ce mois-ci, ou TVA acquittée à la douane")
  + champ("precompte", "Dont TVA précomptée par vos clients (FCFA)", aide="Facultatif : TVA de vos factures que vos clients soumis au précompte retiennent et versent eux-mêmes (art. 372)")
  + champ("report", "Crédit de TVA reporté du mois précédent (FCFA)", aide="Facultatif"),
 savoir="<p>La TVA due est la différence entre la TVA facturée et la TVA déductible. La TVA d'une facture se déduit au titre du mois de sa réception, ou plus tard dans un délai de deux ans (art. 379). Un crédit non imputé peut être remboursé sous conditions, à partir de 500 000 FCFA (art. 390 et 391) : les revendeurs en l'état sont en principe exclus, sauf pour le crédit provenant du précompte ou d'exonérations ouvrant droit à déduction, et les établissements touristiques agréés et les loueurs ne peuvent obtenir aucun remboursement (art. 390).</p>",
 fiche="credit-de-tva-remboursement",
 base="CGI, art. 369, 372, 379, 390 et 391."),

dict(slug="calcul-contribution-globale-fonciere-loyers", court="Contribution globale foncière", h1="Calculer la contribution globale foncière sur vos loyers",
 title="Calcul CGF Sénégal : impôt sur les loyers, 1/12, 1,5/12 ou 2/12, minimum 30 000 FCFA (CGI art. 78)",
 desc="Vous louez un logement ou un local au Sénégal : calculez votre contribution globale foncière, égale à un mois, un mois et demi ou deux mois de loyer selon le montant annuel, avec le minimum de 30 000 FCFA.",
 icone="calc", calc="cgf",
 chapo="Indiquez le loyer brut annuel prévisionnel, par mois ou par an. Le calcul applique le tarif de l'article 78 du CGI.",
 champs=champ("loyer", "Loyer brut annuel prévisionnel (FCFA)", aide="Total des loyers que vous prévoyez de percevoir dans l'année, tous biens confondus (art. 75-4)")
  + select("periode", "Ce montant est", [("mois", "par mois"), ("an", "par an")]),
 savoir="<p>La contribution globale foncière est un régime sur option, ouvert aux personnes physiques et aux associés personnes physiques de sociétés civiles immobilières dont le loyer brut annuel prévisionnel ne dépasse pas 30 millions de FCFA ; elle ne s'applique pas aux sociétés (art. 75). Sans option, vos loyers relèvent de l'impôt sur le revenu (art. 66 à 68). Les retenues opérées par vos locataires sur les loyers restent acquises au Trésor et ne se déduisent pas de la contribution (art. 76). Elle est égale à 1/12 du loyer annuel jusqu'à 12 millions, 1,5/12 de 12 000 001 à 18 millions, 2/12 au-delà, avec un minimum de 30 000 FCFA (art. 78).</p>",
 fiche="revenus-fonciers-loyers-cgf",
 base="CGI, art. 75 à 79. Notre lecture : la fraction s'applique à l'ensemble du loyer annuel."),

dict(slug="calcul-contribution-economique-locale-cel", court="Contribution économique locale (CEL)", h1="Calculer la contribution économique locale de votre entreprise",
 title="Calcul CEL Sénégal : valeur locative 15 % ou 20 %, valeur ajoutée 1 %, minimum 0,15 % (CGI art. 330, 337)",
 desc="Estimez la contribution économique locale due à la commune : 15 % ou 20 % de la valeur locative de vos locaux, plus 1 % de la valeur ajoutée avec un minimum de 0,15 % du chiffre d'affaires.",
 icone="calc", calc="cel",
 chapo="Indiquez la valeur locative annuelle de vos locaux professionnels et, pour la seconde part, votre valeur ajoutée et votre chiffre d'affaires de l'année précédente.",
 champs=champ("loyer", "Valeur locative annuelle des locaux professionnels (FCFA)", aide="Local loué : loyer facturé sur l'année, hors habitation. Local inscrit à votre bilan : 7 % de son prix de revient, terrain et agencements compris (CGI, art. 291 et 329). Hôtels et hébergements touristiques agréés : la moitié de la valeur locative (art. 329-3). L'année de création, la contribution est calculée au prorata (art. 332)")
  + select("local", "Vos locaux sont", [("loue", "loués ou occupés gratuitement (15 %)"), ("bilan", "inscrits à votre bilan (20 %)")])
  + select("regime", "Votre régime d'imposition", [("normal", "Réel normal"), ("simplifie", "Réel simplifié (contribution sur la valeur ajoutée limitée au minimum, art. 337-7)")])
  + champ("va", "Valeur ajoutée de l'année précédente (FCFA)", aide="Produits moins charges admises, art. 336 ; retenue dans la limite de 70 % du chiffre d'affaires (art. 336-4)")
  + champ("ca", "Chiffre d'affaires de l'année précédente (FCFA)")
  + select("secteur", "Secteur", [("normal", "Cas général (minimum 0,15 %)"), ("faible", "Secteur à faible marge ou à prix réglementés (minimum 0,075 %)")]),
 savoir="<p>La contribution économique locale est due par les entreprises soumises à un régime du bénéfice réel (art. 320). Elle comprend une contribution sur la valeur locative des locaux, de 15 % ou 20 % (art. 330), et une contribution de 1 % sur la valeur ajoutée, retenue dans la limite de 70 % du chiffre d'affaires (art. 336, 4), au minimum 0,15 % du chiffre d'affaires (art. 337). Au réel simplifié, la contribution sur la valeur ajoutée est limitée à ce minimum (art. 337, 7). Les opérateurs de télécommunications (0,30 % du chiffre d'affaires) et les exploitants d'installations portuaires (1,5 %) relèvent de régimes particuliers (art. 337, 8 et 340).</p>",
 fiche="contribution-economique-locale-cel",
 base="CGI, art. 291, 320 à 342. Estimation : la valeur locative retenue par l'administration peut différer du loyer facturé (art. 329)."),

dict(slug="calcul-impot-pension-retraite", court="Impôt sur une pension de retraite", h1="Calculer l'impôt sur une pension de retraite",
 title="Calcul impôt pension retraite Sénégal : abattement 40 %, minimum 1,8 million, décote 80 % (CGI)",
 desc="Estimez l'impôt sur le revenu d'une pension de retraite au Sénégal : abattement de 40 % avec un minimum de 1 800 000 FCFA, barème, parts, décote de 80 % pour les pensions de source étrangère.",
 icone="calc", calc="pension",
 chapo="Indiquez la pension mensuelle brute, votre nombre de parts et l'origine de la pension.",
 champs=champ("pension", "Pension mensuelle brute (FCFA)")
  + select("parts", "Nombre de parts", PARTS)
  + select("source", "La pension est versée par", [("senegal", "une caisse établie au Sénégal"), ("etrangere", "une caisse étrangère, versée sur un compte en francs CFA ouvert au Sénégal, et vous n'avez pas d'autres revenus (décote de 80 %, art. 60-5 et 180-1 ; attestations du débirentier et de la banque à joindre à la déclaration)"), ("autre", "une caisse étrangère, sans la condition de compte")], "Si vous avez d'autres revenus imposables au Sénégal, l'impôt sur ces revenus est calculé à part (art. 180-2)")
  + case("conjoint", "Conjoint sans revenus (option)", "Mon conjoint ne dispose pas de revenus : retenir aussi sa TRIMF (art. 276, pension versée par une caisse établie au Sénégal)"),
 savoir="<p>Les pensions bénéficient d'un abattement de 40 %, au minimum 1 800 000 FCFA par an (art. 164), au lieu de l'abattement de 30 % des salaires (art. 168). Le barème et la réduction pour charges de famille s'appliquent ensuite. Les pensions de source étrangère versées sur un compte en francs CFA au Sénégal ouvrent droit à une décote de 80 % (art. 60, 5 et 180, 1), à condition d'être exclusivement titulaire de pensions de source étrangère, d'être imposé d'après sa déclaration et de joindre les attestations prévues ; avec d'autres revenus, l'impôt sur ces revenus est calculé à part (art. 180, 2). La TRIMF est due aussi pour le conjoint sans revenus, lue à la lettre (art. 276), sauf pension versée par une caisse domiciliée hors du Sénégal (art. 277, 2).</p>",
 fiche="pension-retraite-impot-sur-le-revenu",
 base="CGI, art. 60, 164, 168, 173, 174, 180, 276, 277 et 282. Estimation pour un retraité sans autres revenus ; elle ne tient pas compte d'une convention fiscale."),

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
  + champ("nourriture", "Nourriture fournie par l'employeur (valeur réelle, FCFA par mois)", aide="Nourriture : valeur réelle (arrêté n° 012914 du 31 juillet 2013, art. 1er)")
  + '<fieldset class="champ"><legend>Charges payées par l\'employeur</legend><label><input type="checkbox" name="eau"> Eau (10 500 FCFA)</label> <label><input type="checkbox" name="elec"> Électricité (30 200 FCFA)</label> <label><input type="checkbox" name="tel"> Téléphone (67 000 FCFA)</label></fieldset>'
  + champ("retenue", "Participation retenue chaque mois sur votre salaire (FCFA)", aide="Facultatif : elle vient en déduction"),
 savoir="<p>Les avantages en nature font partie du salaire imposable (art. 164). Leur valeur mensuelle est fixée par l'arrêté n° 012914 du 31 juillet 2013 pris pour l'article 166. Ce que l'employeur retient sur le salaire en contrepartie vient en déduction.</p>",
 fiche="avantages-en-nature-logement-voiture-salaire",
 base="CGI, art. 164 à 166 ; arrêté n° 012914 du 31 juillet 2013, reproduit dans l'édition annotée du CGI de la DGID."),
]


QUIZ = [
dict(slug="nouveau-cgi-vrai-ou-faux", court="Nouveau CGI : vrai ou faux", h1="Nouveau Code général des impôts : vrai ou faux ?",
 desc="Dix affirmations sur le projet de nouveau CGI n° 45/2026, renvoyé en commission le 28 décembre 2026 : démêlez le vrai du faux.",
 chapo="Dix affirmations qui circulent sur le nouveau CGI. Les réponses viennent du texte du projet de loi n° 45/2026, tel que transmis à l'Assemblée nationale (état au 28 décembre 2026 : texte renvoyé en commission, des amendements sont possibles). Chaque réponse cite l'article du projet et renvoie à la fiche.",
 q=[
 ("Le nouveau CGI est en vigueur depuis le 10 décembre 2026.", ["Vrai", "Faux"], 1, "Le 10 décembre 2026, le Conseil des ministres a adopté le projet de loi. Il doit encore être voté, promulgué et publié au Journal officiel. Rejeté en commission, il y a été renvoyé le 28 décembre 2026 pour un nouvel examen.", "nouveau-cgi-quand-entre-en-vigueur"),
 ("Le projet augmente le taux maximal de l'impôt sur le revenu.", ["Vrai", "Faux"], 1, "Le barème est repris à l'identique, de 0 % à 43 % (projet, article 177).", "impot-sur-le-revenu-bareme-parts"),
 ("Selon le projet, un marchand ambulant paierait 10 000 FCFA par an.", ["Vrai", "Faux"], 0, "C'est le montant fixe prévu pour les marchands ambulants à la contribution globale unique (projet, article 141). Aujourd'hui, le minimum est de 25 000 FCFA pour un commerçant.", "secteur-informel-nouveau-cgi"),
 ("Les salaires d'un travailleur de 28 ans sortiraient de l'assiette de la contribution forfaitaire à la charge des employeurs.", ["Vrai", "Faux"], 0, "Le projet exclut les salaires et avantages des travailleurs âgés de trente ans au plus (projet, article 294). La mesure n'est pas encore en vigueur.", "salaires-moins-de-30-ans-contribution-forfaitaire"),
 ("Aujourd'hui, un paiement en espèces de 50 000 FCFA avec quittance est dispensé de timbre.", ["Vrai", "Faux"], 0, "La loi de finances rectificative pour 2026, mise en vigueur par décret le 19 novembre 2026, a rétabli la dispense jusqu'à 100 000 FCFA (art. 516), que la loi n° 2025-17 avait supprimée.", "timbre-quittances-paiement-especes"),
 ("Le projet exonère totalement la résidence principale d'impôt foncier.", ["Vrai", "Faux"], 1, "Il crée au contraire un impôt minimum foncier de 5 % de la valeur locative annuelle pour la résidence principale, et de 10 % pour les autres immeubles (projet, article 344).", "contribution-fonciere-impot-sur-les-proprietes"),
 ("Les voitures électriques seraient exemptées de la nouvelle taxe sur la pollution automobile.", ["Vrai", "Faux"], 0, "La taxe serait de 7 % de la prime d'assurance pour les véhicules de plus de dix ans et de 5 % pour les autres, voitures électriques exemptées (projet, articles 602 et 603).", "vehicules-vignette-taxe-importation"),
 ("Les cliniques privées ne retiennent encore rien sur les honoraires des médecins non salariés.", ["Vrai", "Faux"], 1, "Depuis la loi de finances pour 2025, elles retiennent 10 % (CGI, art. 212 ter). Le projet garde ce taux, mais la retenue deviendrait un acompte sur l'impôt sur le revenu (projet, article 229).", "professions-liberales-retenue-a-la-source"),
 ("Le texte intégral du projet de loi est public, article par article.", ["Vrai", "Faux"], 0, "Le projet de 850 articles est en ligne sur vie-publique.sn depuis le 21 décembre 2026. Seul le texte publié au Journal officiel fera foi.", "nouveau-cgi-quand-entre-en-vigueur"),
 ("Selon le projet, un gain de 2 millions de FCFA aux paris sportifs serait taxé à 20 %.", ["Vrai", "Faux"], 1, "Les gains nets jusqu'à 5 millions de FCFA seraient exonérés, puis taxés à 10 % sur la partie supérieure (projet, article 232). Aujourd'hui, le prélèvement est de 20 % sur les gains.", "jeux-de-hasard-lutte-droits-d-auteur"),
 ]),
dict(slug="impots-droit-ou-mythe", court="Impôts : droit ou mythe ?", h1="Impôts au Sénégal : droit ou mythe ?",
 desc="Dix idées reçues sur les impôts au Sénégal, confrontées au Code général des impôts en vigueur.",
 chapo="Dix idées reçues sur l'impôt sur le revenu, la TVA, la CGU, le foncier et le contrôle fiscal. Chaque réponse cite l'article.",
 q=[
 ("Les parts de famille divisent le revenu imposable, comme en France.", ["Droit", "Mythe"], 1, "Au Sénégal, les parts donnent droit à une réduction d'impôt en pourcentage, avec un minimum et un maximum (CGI, art. 174).", "impot-sur-le-revenu-bareme-parts"),
 ("En dessous de 630 000 FCFA de revenu net imposable par an, on ne paie pas d'impôt sur le revenu calculé au barème.", ["Droit", "Mythe"], 0, "Une personne dont le revenu net imposable ne dépasse pas 630 000 FCFA par an en est exonérée (CGI, art. 52 ; tranche à 0 % de l'art. 173). Les retenues libératoires sur les dividendes et les intérêts restent dues (art. 173, 2 et 203).", "impot-sur-le-revenu-bareme-parts"),
 ("L'abattement de 30 % sur les salaires n'a pas de plafond.", ["Droit", "Mythe"], 1, "Il est plafonné à 900 000 FCFA par an (art. 168 et 182).", "salaire-retenue-a-la-source-abattement-30"),
 ("Un commerçant à la CGU doit facturer la TVA.", ["Droit", "Mythe"], 1, "La CGU remplace notamment la TVA (art. 134).", "contribution-globale-unique-cgu"),
 ("Une société en perte ne paie aucun impôt.", ["Droit", "Mythe"], 1, "Elle doit l'impôt minimum forfaitaire : 0,5 % du chiffre d'affaires hors taxes de l'année précédente, sans pouvoir être inférieur à 250 000 FCFA ni supérieur à 5 000 000 FCFA pour une entreprise relevant des services fiscaux ordinaires (500 000 à 5 000 000 FCFA pour les moyennes entreprises, 1 000 000 à 10 000 000 FCFA pour les grandes entreprises), selon l'article 40 réécrit par l'article 28 de la loi de finances rectificative pour 2026, sauf pendant ses trois premières années si elle ne relève pas du service des grandes entreprises (art. 39, 5°).", "impot-sur-les-societes-imf-acomptes"),
 ("Sans réponse dans les 30 jours, un redressement fiscal est réputé accepté.", ["Droit", "Mythe"], 0, "Le silence au-delà de trente jours vaut acceptation (art. 611).", "controle-fiscal-verification-delais"),
 ("Le fisc peut contrôler les dix dernières années de n'importe quelle entreprise.", ["Droit", "Mythe"], 1, "Le délai de reprise est de quatre ans ; il ne passe à dix ans qu'en cas d'activité occulte (art. 627 et 629).", "controle-fiscal-verification-delais"),
 ("Une résidence principale modeste peut être exonérée d'impôt foncier.", ["Droit", "Mythe"], 0, "Le propriétaire qui occupe lui-même sa résidence principale est exonéré de contribution foncière sur la partie de la valeur locative qui ne dépasse pas 1 500 000 FCFA, pour un seul immeuble (CGI, art. 285, 9°). Un pensionné dont les revenus nets de l'année précédente n'excèdent pas 1 800 000 FCFA est exonéré pour sa résidence principale (art. 285, 10°).", "contribution-fonciere-impot-sur-les-proprietes"),
 ("Un transfert mobile money supporte encore une taxe de 0,5 % payée par l'usager.", ["Droit", "Mythe"], 1, "La loi de finances rectificative pour 2026 a abrogé la taxe sur les transferts d'argent (art. 395 à 399 ter). Les opérateurs paient à la place une contribution sur leur chiffre d'affaires.", "mobile-money-code-marchand-transferts-impots"),
 ("Une retenue à la source non reversée coûte une pénalité de 50 %.", ["Droit", "Mythe"], 0, "C'est la pénalité prévue par l'article 671, en plus des intérêts de retard.", "penalites-interets-de-retard"),
 ]),
]
