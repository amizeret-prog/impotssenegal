# -*- coding: utf-8 -*-
"""Fiches : réforme 2026, particuliers et salariés, employeurs."""
from sources_def import CGI, L2025, MEFP, CM, TN, SENEWEB, LFR26, SENEGO_LFR


def projet(html):
    return '<div class="encart-projet"><p class="encart-projet-sur">Projet de nouveau CGI · pas encore en vigueur</p>%s</div>' % html


STATUT_LFR = ("<p>L'Assemblée nationale a rejeté le projet de loi de finances rectificative pour 2026 le 3 novembre 2026. "
              "Le président de la République l'a mis en vigueur dans sa version initiale par le décret n° 2026-2416 du 19 novembre 2026, "
              "et l'Assemblée a adopté le 25 novembre une résolution relative à ce décret. Le texte que nous avons lu est celui du projet déposé : "
              "il ne fixe pas de date d'application propre à chaque mesure fiscale, et nous n'avons pas lu le décret lui-même, dont la portée nous est connue par la presse. "
              "Nous suivons ce dossier sur la <a href=\"/veille-fiscale/\">page de veille</a>.</p>")


FICHES = [
# ------------------------------------------------------------------ RÉFORME
dict(
slug="nouveau-cgi-quand-entre-en-vigueur", theme="reforme-2026",
court="Quand le nouveau CGI s'appliquera",
h1="Nouveau Code général des impôts : quand s'appliquera-t-il ?",
title="Nouveau CGI Sénégal 2026 : date d'entrée en vigueur et étapes du vote",
desc="Le projet de nouveau Code général des impôts a été adopté en Conseil des ministres le 10 décembre 2026. Il n'est pas en vigueur : voici les étapes qui restent et ce qui s'applique en attendant.",
arts="Projet de loi portant Code général des impôts (Conseil des ministres du 10 décembre 2026)", statut="projet",
essentiel="Le Conseil des ministres a adopté le projet de loi portant Code général des impôts le 10 décembre 2026. Ce n'est qu'une étape : le texte doit encore être examiné et voté par l'Assemblée nationale, puis promulgué et publié au Journal officiel. Aucune date d'entrée en vigueur n'a été annoncée. Jusque-là, c'est le Code de 2012, avec ses modifications successives, qui s'applique. Une loi de finances ou une autre loi peut toutefois modifier certains taux ou délais avant l'entrée en vigueur du nouveau Code : nous vérifions chaque texte publié au Journal officiel et datons nos mises à jour.",
corps="""
<h2 id="ou-en-est-le-texte">Où en est le texte</h2>
<p>Le communiqué du Conseil des ministres du 10 décembre 2026 tient en une phrase : le Conseil « a examiné et adopté le projet de loi portant Code général des Impôts ». Le ministère des Finances a ensuite diffusé une note de présentation, « Nouveau Code général des impôts (CGI) : ce qu'il faut retenir », qui décrit les grandes orientations sans publier les articles.</p>
<p>Le projet est l'aboutissement d'un chantier lancé par un comité de pilotage à la Primature en mai 2025. Selon le ministère, il a demandé près de vingt mois de travail et la consultation de près de quatre-vingts structures.</p>

<h2 id="les-etapes">Les étapes qui restent</h2>
<div class="table-defile"><table>
<thead><tr><th>Étape</th><th>Ce qui se passe</th><th>État au %(maj)s</th></tr></thead>
<tbody>
<tr><td>1. Conseil des ministres</td><td>Le gouvernement adopte le projet de loi</td><td><span class="etiquette etiquette-ok">Fait le 10 décembre 2026</span></td></tr>
<tr><td>2. Dépôt à l'Assemblée nationale</td><td>Le texte devient public, en général avec l'exposé des motifs</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
<tr><td>3. Examen en commission</td><td>La commission des finances l'étudie, l'amende et publie un rapport</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
<tr><td>4. Vote en séance plénière</td><td>Les députés adoptent le texte, avec ses amendements</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
<tr><td>5. Promulgation</td><td>Le Président de la République signe la loi, qui reçoit son numéro</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
<tr><td>6. Journal officiel</td><td>La publication fixe le texte qui fait foi ; la loi peut prévoir sa date d'application, des dates différentes selon les mesures ou des dispositions transitoires</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
</tbody></table></div>
<p>Pour donner un ordre de grandeur, le Code du travail de 2026 a été adopté par l'Assemblée le 18 août 2026, promulgué le 3 septembre et publié au Journal officiel le 17 septembre. Chaque texte suit toutefois son propre calendrier : nous ne pouvons pas prédire celui du CGI.</p>

<h2 id="en-attendant">Ce qui s'applique en attendant</h2>
<p>Tant que la nouvelle loi n'est pas publiée, le Code général des impôts issu de la loi n° 2012-31 du 31 décembre 2012 reste la référence, avec ses modifications successives, dont la loi n° 2025-17 du 27 septembre 2025 (jeux de hasard, timbre, taxe sur les transferts d'argent, cette dernière abrogée depuis par la loi de finances rectificative pour 2026) et cette loi de finances rectificative, mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026. Toutes les fiches de ce site présentent d'abord ce droit en vigueur, puis, dans un encadré distinct, ce que le projet annonce. Une loi de finances ou une autre loi peut toutefois modifier certains taux ou délais avant l'entrée en vigueur du nouveau Code : chaque fiche porte sa date de mise à jour.</p>

<h2 id="ce-que-nous-ferons">Ce que ce site fera à chaque étape</h2>
<ul>
<li>Au dépôt du texte : lecture du projet article par article et mise à jour de chaque fiche.</li>
<li>Après le vote : signalement des amendements qui changent les mesures annoncées.</li>
<li>À la publication au Journal officiel : bascule de toutes les fiches sur le nouveau Code, avec les articles.</li>
</ul>
<p>Suivez l'avancement sur la page <a href="/suivi-du-projet-de-loi/">suivi du projet de loi</a>.</p>
""",
faq=[
("Le nouveau Code général des impôts est-il déjà en vigueur ?", "Non. Il a été adopté en Conseil des ministres le 10 décembre 2026 sous forme de projet de loi. Il doit encore être voté par l'Assemblée nationale, promulgué et publié au Journal officiel."),
("Quelle date d'entrée en vigueur a été annoncée ?", "Aucune, à notre connaissance au 14 décembre 2026. La loi publiée au Journal officiel pourra prévoir sa date d'application, des dates différentes selon les mesures ou des dispositions transitoires : nous les indiquerons dès la publication."),
("Dois-je continuer à appliquer les règles actuelles ?", "Oui. Jusqu'à l'entrée en vigueur de la nouvelle loi, le Code général des impôts de 2012 modifié reste applicable, y compris les mesures de la loi n° 2025-17. Une loi de finances ou une autre loi peut toutefois modifier certains taux ou délais d'ici là : vérifiez la date de mise à jour de chaque fiche."),
("Où lire le texte du projet ?", "Le texte n'a pas encore été rendu public. Seule la note de présentation du ministère des Finances circule. Nous l'analyserons dès son dépôt à l'Assemblée nationale."),
],
sources=[CM, MEFP, L2025],
voir=["nouveau-cgi-ce-qui-change-pour-vous", "salaires-moins-de-30-ans-contribution-forfaitaire", "timbre-quittances-paiement-especes"],
),

dict(
slug="nouveau-cgi-ce-qui-change-pour-vous", theme="reforme-2026",
court="Ce qui change pour vous",
h1="Nouveau CGI : ce qui changerait pour vous, selon votre situation",
title="Nouveau Code des impôts Sénégal : ce qui change pour les salariés, PME, indépendants",
desc="Salarié, employeur, commerçant, profession libérale, propriétaire : les mesures annoncées par le ministère des Finances pour le nouveau CGI, classées par profil, avec ce qui reste à confirmer.",
arts="Note du ministère des Finances, décembre 2026", statut="projet",
essentiel="Le ministère des Finances présente le nouveau CGI comme un moyen d'élargir le nombre de contribuables plutôt que d'augmenter les taux, pour faire passer la pression fiscale d'environ 18 % vers la norme communautaire de 20 %. Les mesures annoncées touchent surtout l'économie numérique, le mobile money, les jeux, les professions libérales, l'agriculture et le foncier. Les employeurs de jeunes de moins de 30 ans et les petits paiements en espèces bénéficieraient d'allègements. Aucun taux détaillé n'est encore publié.",
corps="""
<h2 id="la-logique">La logique de la réforme</h2>
<p>Selon le ministère des Finances, le taux de pression fiscale du Sénégal se situe autour de 18 %, alors que la norme communautaire de l'UEMOA est de 20 %. La réforme vise à combler cet écart en élargissant l'assiette, c'est-à-dire en faisant contribuer des activités et des revenus aujourd'hui peu ou pas imposés, plutôt qu'en relevant les taux existants.</p>
<p>Le futur Code réunirait les dispositions fiscales de onze textes en un seul code de cinq livres, dont un nouveau livre consacré aux taxes parafiscales et aux régimes spécifiques. Toute disposition fiscale prise en dehors du Code serait nulle.</p>

<h2 id="par-profil">Les mesures annoncées, par profil</h2>
<div class="table-defile"><table>
<thead><tr><th>Vous êtes</th><th>Ce qui est annoncé</th><th>Fiche</th></tr></thead>
<tbody>
<tr><td>Employeur de jeunes</td><td>Les salaires des travailleurs de moins de 30 ans sortiraient de l'assiette de la contribution forfaitaire à la charge des employeurs (aujourd'hui 3 %)</td><td><a href="/fiches/salaires-moins-de-30-ans-contribution-forfaitaire/">Lire</a></td></tr>
<tr><td>Particulier ou commerçant payant en espèces</td><td>Dispense de droit de timbre pour les quittances jusqu'à 100 000 FCFA, déjà rétablie par la LFR 2026</td><td><a href="/fiches/timbre-quittances-paiement-especes/">Lire</a></td></tr>
<tr><td>Commerçant payé par mobile money</td><td>Prélèvement sur les paiements marchands supprimé et remplacé par une contribution des opérateurs : c'est fait depuis la LFR 2026</td><td><a href="/fiches/mobile-money-code-marchand-transferts-impots/">Lire</a></td></tr>
<tr><td>Médecin, profession libérale</td><td>Déjà en vigueur : retenue libératoire de 10 % sur les sommes versées par les établissements de soins privés aux professions médicales et paramédicales non salariées (CGI, art. 212 ter). Annoncé : davantage de retenues à la source et les professions libérales et réglementées dans l'élargissement de l'assiette (note du ministère) ; selon un responsable de la DGID interrogé à la radio, retenue de 10 % sur certains revenus des médecins exerçant dans plusieurs cliniques, déclaration annuelle maintenue (déclaration, pas un texte)</td><td><a href="/fiches/professions-liberales-retenue-a-la-source/">Lire</a></td></tr>
<tr><td>Acteur de l'informel</td><td>Formalisation encouragée (note du ministère) ; paiement de l'impôt par téléphone évoqué par un responsable de la DGID (déclaration, pas un texte)</td><td><a href="/fiches/secteur-informel-nouveau-cgi/">Lire</a></td></tr>
<tr><td>Entreprise numérique étrangère</td><td>Imposition au Sénégal en cas de présence significative (presse, à confirmer)</td><td><a href="/fiches/economie-numerique-plateformes-etrangeres/">Lire</a></td></tr>
<tr><td>Propriétaire, promoteur</td><td>Mesures en faveur de la résidence principale et de la promotion immobilière ; patrimoine foncier dans l'élargissement de l'assiette</td><td><a href="/fiches/contribution-fonciere-impot-sur-les-proprietes/">Lire</a></td></tr>
<tr><td>Automobiliste</td><td>Taxe sur la pollution automobile ; exonération des véhicules électriques</td><td><a href="/fiches/vehicules-vignette-taxe-importation/">Lire</a></td></tr>
<tr><td>Investisseur, industriel</td><td>Avantages pour les secteurs stratégiques et l'industrie pharmaceutique, crédit d'impôt recherche et développement, régime de recyclage d'actifs</td><td><a href="/fiches/investissement-avantages-fiscaux/">Lire</a></td></tr>
<tr><td>Agriculteur, éleveur</td><td>Contribution globale agricole ; neutralité de la TVA sur les aliments du bétail</td><td><a href="/fiches/secteur-informel-nouveau-cgi/">Lire</a></td></tr>
<tr><td>Lutteur, artiste, opérateur de jeux</td><td>Lutte professionnelle, droits d'auteur et jeux (y compris en ligne) dans l'assiette</td><td><a href="/fiches/jeux-de-hasard-lutte-droits-d-auteur/">Lire</a></td></tr>
<tr><td>Toute entreprise</td><td>Incitations aux dépenses de responsabilité sociétale (santé, éducation, eau, assainissement) ; actes dématérialisés, signature électronique, moyens de paiement diversifiés</td><td><a href="/fiches/controle-fiscal-verification-delais/">Lire</a></td></tr>
</tbody></table></div>

<h2 id="les-outils-de-collecte">Comment l'État compte collecter</h2>
<p>La note du ministère cite trois mécanismes : davantage de retenues à la source, un précompte de TVA et de nouvelles obligations de communication d'informations à l'administration. Concrètement, une partie de l'impôt serait prélevée par celui qui paie, avant que le bénéficiaire ne déclare ses revenus. C'est déjà le cas aujourd'hui pour les salaires (CGI, art. 182 à 185), les loyers (art. 201) et certaines prestations (art. 200).</p>

<h2 id="ce-qu-on-ne-sait-pas">Ce que nous ne savons pas encore</h2>
<ul>
<li>Les taux, seuils et montants de presque toutes les nouvelles taxes.</li>
<li>Les numéros d'articles du nouveau Code.</li>
<li>La date d'entrée en vigueur et les éventuelles mesures transitoires.</li>
<li>Les amendements que l'Assemblée nationale apportera.</li>
</ul>
<p>Ces points seront ajoutés dès que le texte sera public. En attendant, chaque fiche présente le droit en vigueur.</p>
""",
faq=[
("Le nouveau CGI augmente-t-il les impôts ?", "Le ministère des Finances présente la réforme comme un élargissement du nombre de contribuables sans hausse générale des taux. L'effet réel dépendra des taux et seuils fixés dans le texte, qui ne sont pas encore publiés."),
("Les salariés paieront-ils plus d'impôt sur le revenu ?", "La note du ministère n'annonce pas de changement du barème de l'impôt sur le revenu. Le barème actuel (art. 173) reste applicable jusqu'à nouvel ordre."),
("Combien de textes le nouveau Code regroupera-t-il ?", "Selon le ministère, les dispositions fiscales de onze textes, en cinq livres. Toute disposition fiscale prise hors du Code serait nulle."),
],
sources=[MEFP, CM, SENEWEB, TN],
voir=["nouveau-cgi-quand-entre-en-vigueur", "salaires-moins-de-30-ans-contribution-forfaitaire", "professions-liberales-retenue-a-la-source"],
),

dict(
slug="secteur-informel-nouveau-cgi", theme="reforme-2026",
court="Informel, agriculture et nouveau CGI",
h1="Secteur informel, agriculture : ce que le nouveau CGI prévoit et ce qui s'applique déjà",
title="Secteur informel et impôts au Sénégal : CGU, nouveau CGI 2026, mobile money",
desc="Commerçants, artisans, transporteurs, agriculteurs : le régime de la contribution globale unique aujourd'hui, et ce que le projet de nouveau CGI annonce pour faire entrer l'informel dans l'impôt.",
arts="CGI, art. 134 à 147, 200 et 633 ; projet de nouveau CGI", statut="projet",
essentiel="Aujourd'hui, un commerçant ou un prestataire, personne physique, dont le chiffre d'affaires ne dépasse pas 50 millions de FCFA relève de la contribution globale unique (CGU) : 2 % du chiffre d'affaires pour les commerçants, 5 % pour les prestataires, avec un minimum (art. 135 et 141). Selon la note du ministère des Finances, le projet de nouveau CGI, qui n'est pas encore voté, vise à faire contribuer davantage d'acteurs de l'informel en simplifiant la déclaration et le paiement, et créerait une contribution globale agricole. Le paiement par téléphone est évoqué par un responsable de la DGID (déclaration, pas un texte).",
corps="""
<h2 id="aujourd-hui">Ce qui s'applique aujourd'hui : la CGU</h2>
<p>La contribution globale unique est un impôt synthétique : un seul paiement remplace l'impôt sur le revenu assis sur les bénéfices industriels et commerciaux, l'impôt du minimum fiscal, la contribution économique locale, la TVA, la contribution forfaitaire à la charge des employeurs et la licence des débits de boissons (art. 134). Les retenues à la source du chapitre IV du Code restent dues. Celles que le contribuable subit sur ses achats, ses importations ou son chiffre d'affaires sont définitivement acquises au Trésor et ne se déduisent pas de la CGU (art. 137).</p>
<ul>
<li><strong>Qui</strong> : les personnes physiques qui vendent des biens ou rendent des services, dont le chiffre d'affaires annuel, toutes taxes comprises, ne dépasse pas 50 millions de FCFA (art. 135).</li>
<li><strong>Exclus</strong> : les professions non commerciales (professions libérales), les associés de certaines sociétés transparentes et les activités de vente, lotissement, location ou gestion d'immeubles (art. 136).</li>
<li><strong>Taux</strong> : 2 % du chiffre d'affaires pour les commerçants et producteurs, avec un minimum de 25 000 FCFA ; 5 % pour les prestataires de services, avec un minimum de 30 000 FCFA (art. 141).</li>
<li><strong>Calendrier</strong> : déclaration avant le 1er mars (art. 147) ; paiement en deux acomptes d'un tiers dans les quinze premiers jours de mars et de mai, ou en une fois avant le 1er mars si l'impôt ne dépasse pas 100 000 FCFA (art. 144 et 145).</li>
</ul>
<p>Calculez votre CGU avec le <a href="/outils/calcul-cgu-contribution-globale-unique/">calculateur</a>.</p>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("""<ul>
<li>Faire contribuer davantage d'acteurs économiques, notamment dans l'informel, par la formalisation, la tenue d'une comptabilité et les obligations déclaratives (déclarations de Talla Niang, DGID).</li>
<li>Faciliter le paiement des impôts par mobile money, avec un calcul et un paiement depuis le téléphone, en particulier pour les transporteurs (déclarations de Talla Niang, DGID).</li>
<li>Instaurer une contribution globale agricole et intégrer certaines activités agricoles dans l'assiette (note du ministère des Finances).</li>
<li>Rendre la TVA neutre sur les aliments du bétail (note du ministère des Finances).</li>
</ul>
<p>Ni les taux de la contribution globale agricole ni les seuils ne sont publiés. Nous ignorons aussi si le régime de la CGU sera modifié.</p>""") + """

<h2 id="commencer">Se mettre en règle dès maintenant</h2>
<p>Toute personne qui commence une activité imposable doit souscrire une déclaration d'existence dans les vingt jours qui suivent le début de l'activité (art. 633). Être déclaré permet d'obtenir un NINEA, obligatoire avant toute activité (art. 633, IV) et qui doit figurer sur les factures de prestations de services. Les entreprises clientes retiennent 5 % du montant hors taxes des prestations facturées 25 000 FCFA ou plus (art. 200) : cette retenue ne vise pas les ventes de marchandises. Être déclaré ouvre aussi, à terme, l'accès aux marchés et au crédit.</p>

<h2 id="exemple">Exemple</h2>
<p>Awa tient une boutique d'alimentation à Kaolack : 18 millions de FCFA de chiffre d'affaires en 2026. Sa CGU de 2027 est établie sur ce chiffre d'affaires (art. 143), tel que l'administration l'évalue et le lui notifie (art. 139). Elle relève de la CGU au taux de 2 % : 18 000 000 × 2 % = <strong>360 000 FCFA</strong>. L'impôt dépassant 100 000 FCFA, elle verse deux acomptes de 120 000 FCFA dans les quinze premiers jours de mars et de mai 2027, puis le solde à sa mise en recouvrement (art. 144).</p>
""",
faq=[
("Un commerçant de l'informel doit-il payer la TVA ?", "Non, s'il relève de la contribution globale unique : la CGU remplace notamment la TVA (CGI, art. 134). Elle concerne les personnes physiques dont le chiffre d'affaires ne dépasse pas 50 millions de FCFA."),
("Pourra-t-on payer ses impôts par Wave ou Orange Money ?", "Le responsable de la DGID interrogé sur le nouveau Code l'évoque comme une piste de simplification. Les modalités ne sont pas encore publiées."),
("Qu'est-ce que la contribution globale agricole ?", "Une contribution annoncée par le ministère des Finances dans le projet de nouveau CGI. Son assiette, son taux et ses redevables ne sont pas encore connus."),
],
sources=[CGI("art. 134 à 147, 200 et 633"), MEFP, TN],
voir=["contribution-globale-unique-cgu", "regimes-imposition-entreprises-reel", "mobile-money-code-marchand-transferts-impots"],
outil="calcul-cgu-contribution-globale-unique",
),

dict(
slug="professions-liberales-retenue-a-la-source", theme="reforme-2026",
court="Médecins en clinique et professions libérales",
h1="Médecins en clinique : la retenue de 10 % (art. 212 ter) ; professions libérales : ce que le projet de nouveau CGI pourrait changer",
title="Retenue à la source 10 % médecins en clinique Sénégal (art. 212 ter) et professions libérales : nouveau CGI",
desc="Depuis 2025, les cliniques privées retiennent 10 % sur les honoraires des médecins non salariés. Le projet de nouveau CGI viserait davantage les professions libérales : ce qui s'applique, ce qui est annoncé, ce qui reste à confirmer.",
arts="CGI, art. 200 et 212 ter ; projet de nouveau CGI", statut="projet",
essentiel="Depuis la loi de finances pour 2025, les établissements de soins privés retiennent 10 % du montant hors taxes des sommes versées aux médecins et paramédicaux qui ne sont pas leurs salariés ; cette retenue est libératoire de l'impôt sur le revenu (art. 212 ter). Les prestations versées aux exploitants individuels non imposés au réel supportent une retenue de 5 % dès 25 000 FCFA (art. 200). Le projet de nouveau CGI viserait davantage les professions libérales et réglementées ; selon Talla Niang (DGID), propos rapportés par Senego, le projet prévoirait une retenue de 10 % notamment sur les revenus des médecins exerçant dans plusieurs cliniques, et la déclaration annuelle resterait obligatoire. Le texte du projet n'est pas public.",
corps="""
<h2 id="aujourd-hui">Ce qui s'applique aujourd'hui</h2>
<h3>Professions médicales et paramédicales</h3>
<p>Les établissements de soins privés retiennent <strong>10 %</strong> du montant brut hors taxes des sommes versées aux membres des professions médicales et paramédicales qui ne font pas partie de leur personnel salarié (art. 212 ter, issu de la loi de finances pour 2025). La retenue est libératoire de l'impôt sur le revenu pour ces sommes. Elle est reversée dans les quinze premiers jours du mois suivant, dans les conditions de l'article 185, qui permet un versement trimestriel dans certains cas (art. 212 ter, 4 et 185).</p>
<h3>Autres prestataires personnes physiques</h3>
<p>La retenue de <strong>5 %</strong> du montant brut hors taxes s'applique aux exploitants individuels résidents non effectivement soumis à un régime d'imposition d'après les bénéfices réels, pour les factures d'au moins 25 000 FCFA (art. 200, 3 et 6). Elle est opérée par l'entreprise, l'administration ou l'organisme établi au Sénégal qui les paie. Un exploitant soumis au régime réel n'y est soumis que s'il a opté, de façon définitive et irrévocable, pour cette retenue. Les prestations des hôteliers et restaurateurs sont exclues. La facture doit porter le NINEA du prestataire.</p>
<p>Pour un avocat ou un autre professionnel libéral à la déclaration contrôlée, l'application de la retenue dépend de la lecture de cette condition, que le Code ne tranche pas expressément : en cas de doute, interrogez la DGID.</p>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("""<ul>
<li>Les professions libérales et réglementées font partie des secteurs dont l'imposition doit être élargie (note du ministère des Finances).</li>
<li>Selon Talla Niang (DGID), propos rapportés par Senego le 12 décembre 2026, le projet prévoirait une retenue de 10 % notamment sur les revenus des médecins exerçant dans plusieurs cliniques privées ou hors de leur activité principale. Le texte du projet n'est pas public : les professions visées et le taux ne pourront être confirmés qu'à sa publication.</li>
<li>Le professionnel resterait tenu de déposer sa déclaration annuelle d'impôt sur le revenu.</li>
</ul>
<p>À confirmer sur le texte : la liste exacte des professions, le taux, le caractère libératoire ou non de la retenue, et le traitement des sommes déjà soumises à la retenue de 5 %. Aucune source identifiée ne vise à ce jour les avocats ni les huissiers.</p>""") + """

<h2 id="exemple">Exemple</h2>
<p>Une clinique de Dakar verse 1 200 000 FCFA hors taxes d'honoraires à un chirurgien non salarié pour le mois de mars. Elle retient 1 200 000 × 10 % = <strong>120 000 FCFA</strong>, verse 1 080 000 FCFA au chirurgien et reverse la retenue au Trésor dans les quinze premiers jours d'avril, soit au plus tard le 15 avril (art. 212 ter, 4 et 185).</p>

<h2 id="conseils">Ce qu'un professionnel libéral peut faire dès maintenant</h2>
<ul>
<li>Conserver les attestations de retenue de chaque payeur : elles justifient l'impôt déjà acquitté.</li>
<li>Vérifier que son NINEA figure sur chaque facture.</li>
<li>Tenir une comptabilité de ses recettes et dépenses professionnelles, base de la déclaration annuelle.</li>
</ul>
""",
faq=[
("Un médecin vacataire en clinique paie-t-il déjà une retenue ?", "Oui. Depuis la loi de finances pour 2025, la clinique retient 10 % du montant hors taxes des sommes versées aux médecins non salariés, et cette retenue est libératoire de l'impôt sur le revenu pour ces sommes (CGI, art. 212 ter)."),
("Un avocat subit-il une retenue sur ses honoraires ?", "La retenue de 5 % de l'article 200 vise les exploitants individuels non effectivement soumis à un régime d'imposition d'après les bénéfices réels, pour les factures d'au moins 25 000 FCFA. Pour un avocat à la déclaration contrôlée, son application dépend de la lecture de cette condition, que le Code ne tranche pas expressément : interrogez la DGID. Le projet de nouveau CGI ne permet pas, à ce jour, de dire que les avocats seraient visés : son texte n'est pas public."),
("La retenue dispense-t-elle de déclarer ses revenus ?", "La retenue de l'article 212 ter est libératoire pour les sommes concernées. Selon la DGID, sous le nouveau Code, le professionnel resterait tenu de faire sa déclaration annuelle."),
],
sources=[CGI("art. 185, 200 et 212 ter"), MEFP, TN],
voir=["retenues-a-la-source-prestataires-loyers", "impot-sur-le-revenu-bareme-parts", "nouveau-cgi-ce-qui-change-pour-vous"],
),

dict(
slug="mobile-money-code-marchand-transferts-impots", theme="reforme-2026",
court="Mobile money : la taxe de 0,5 % supprimée",
h1="Mobile money : la taxe de 0,5 % sur les transferts et le prélèvement code marchand sont supprimés",
title="Taxe mobile money Sénégal supprimée : fin des 0,5 %, contribution des opérateurs de 8 à 10 % (LFR 2026)",
desc="La loi de finances rectificative 2026 abroge la taxe de 0,5 % sur les transferts d'argent et remplace le prélèvement de 0,5 % sur les paiements par code marchand par une contribution de 8 à 10 % du chiffre d'affaires des opérateurs. Historique et réserves.",
arts="LFR 2026, art. 27 et 29 ; CGI, art. 220 ter et 395 à 399 ter", statut="ok",
essentiel="La loi de finances rectificative pour 2026 (LFR 2026), mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026, abroge les articles 395 à 399 ter du CGI, c'est-à-dire la taxe de 0,5 % sur les transferts d'argent (art. 27). Elle réécrit l'article 220 ter : le prélèvement de 0,5 % sur les paiements par code marchand n'y figure plus, et une contribution de solidarité économique des opérateurs de monnaie électronique le remplace, à 8 %, 9 % puis 10 % de leur chiffre d'affaires, non déductible de l'impôt sur les sociétés (art. 29). L'usager n'est plus taxé directement sur chaque opération. Le texte lu ne fixe pas de date d'application propre à ces articles : la date exacte à partir de laquelle la taxe cesse de s'appliquer est à confirmer auprès de la DGID.",
corps="""
<h2 id="ce-qui-change">Ce qui change pour vous</h2>
<ul>
<li><strong>Transferts d'argent</strong> : la taxe de 0,5 % plafonnée à 2 000 FCFA par transaction, créée par la loi n° 2025-17, est abrogée. Les articles 395, 396, 397, 398, 399, 399 bis et 399 ter du CGI disparaissent (LFR 2026, art. 27).</li>
<li><strong>Paiements par code marchand</strong> : l'article 220 ter est réécrit (LFR 2026, art. 29). Le prélèvement de 0,5 % sur les sommes reçues par les commerçants ne figure plus dans la nouvelle rédaction, qui institue à la place une contribution à la charge des opérateurs.</li>
<li><strong>Frais de service</strong> : la suppression de la taxe ne baisse pas automatiquement les commissions des opérateurs. Le texte ne dit rien sur la répercussion de la contribution sur les tarifs.</li>
</ul>

<h2 id="historique">L'historique en trois temps</h2>
<ul>
<li><strong>Avant octobre 2025</strong> : pas de taxe sur les transferts d'argent ni de prélèvement sur les paiements par code marchand.</li>
<li><strong>Depuis la loi n° 2025-17 (Journal officiel du 2 octobre 2025)</strong> : taxe de 0,5 % sur chaque transfert, plafonnée à 2 000 FCFA, avec des exonérations (dépôts d'espèces, retraits ne dépassant pas 20 000 FCFA en vingt-quatre heures, virements bancaires, transferts de salaires et de bourses), et prélèvement de 0,5 % sur les paiements reçus par code marchand (art. 395 à 399 ter et 220 ter, dans leur rédaction de 2025).</li>
<li><strong>LFR 2026, mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026</strong> : abrogation de la taxe sur les transferts (art. 27) et contribution des opérateurs à la place du prélèvement code marchand (art. 29).</li>
</ul>
<p>Le texte abrogé reste consultable dans <a href="/code-general-des-impots/livre-2-titre-1-chapitre-2-taxe-sur-les-transferts-d-argent/">notre CGI article par article</a>, avec la mention de son abrogation.</p>

<h2 id="contribution">La contribution de solidarité économique des opérateurs (art. 220 ter)</h2>
<ul>
<li><strong>Qui paie</strong> : tout opérateur de transfert d'argent ou de monnaie électronique qui effectue des opérations de transfert ou de paiement en monnaie électronique à partir ou à destination du Sénégal.</li>
<li><strong>Base</strong> : la valeur ou le revenu dû sur toute prestation liée à l'activité de transfert d'argent ou de paiement en monnaie électronique. Le texte présente la contribution comme assise sur le chiffre d'affaires de l'opérateur.</li>
<li><strong>Barème progressif par tranches</strong> : 8 % jusqu'à 150 000 000 000 FCFA, 9 % de 150 000 000 001 à 300 000 000 000 FCFA, 10 % au-delà. Le texte parle d'un barème progressif tenant compte de ces tranches, ce qui suggère un taux marginal par tranche, sans le préciser davantage.</li>
<li><strong>Déduction</strong> : la contribution n'est pas déductible de l'impôt sur les sociétés.</li>
<li><strong>Paiement</strong> : trois acomptes, chacun égal au quart du montant global dû au titre des opérations de l'année précédente, dans les quinze premiers jours de juin, de septembre et de décembre, puis le solde dans les quinze premiers jours de mars, sur la base des opérations du dernier exercice clos.</li>
<li><strong>Contrôle et contentieux</strong> : mêmes conditions et mêmes garanties qu'en matière de taxes indirectes.</li>
</ul>

<h2 id="pour-un-commercant">Pour un commerçant payé par code marchand</h2>
<p>La nouvelle rédaction de l'article 220 ter ne prévoit plus de retenue de 0,5 % sur les paiements que vous recevez : l'assujetti est l'opérateur. Vérifiez sur vos relevés à partir de quelle date l'opérateur a cessé de prélever, puisque le texte lu ne la fixe pas. Si un prélèvement a été opéré après l'entrée en application de l'abrogation, demandez des explications à l'opérateur et, au besoin, à la DGID. Les commissions commerciales de l'opérateur ne sont pas concernées par cette suppression.</p>

<h2 id="statut">Le statut du texte et ce que nous ne savons pas</h2>
""" + STATUT_LFR + """
<ul>
<li><strong>Date d'effet</strong> : les articles 27 et 29 que nous avons lus ne contiennent pas de date d'application. Nous ne pouvons donc pas affirmer que la taxe a cessé de s'appliquer le 19 novembre 2026 plutôt qu'à une autre date.</li>
<li><strong>Portée du décret</strong> : le décret n° 2026-2416 n'a pas été lu par nous. Qu'il mette en vigueur le texte dans sa version initiale, avec les articles 27 et 29 inclus, nous est connu par la presse (Senego).</li>
<li><strong>Première échéance de la contribution</strong> : le texte indique les dates des acomptes et du solde, mais pas comment s'applique le premier exercice, puisque les acomptes se calculent sur les opérations de l'année précédente.</li>
</ul>
""" + projet("<p>La note du ministère des Finances sur le nouveau Code général des impôts cite aussi la monnaie électronique et le paiement des impôts par mobile money. Le texte du nouveau Code n'est pas public : nous ne savons pas s'il reprendra tel quel le régime de la LFR 2026.</p>"),
faq=[
("La taxe de 0,5 % sur les transferts par Wave ou Orange Money existe-t-elle encore ?", "Non, selon la LFR 2026, dont l'article 27 abroge les articles 395 à 399 ter du CGI, et que le décret n° 2026-2416 du 19 novembre 2026 met en vigueur. La date précise à partir de laquelle la taxe n'est plus prélevée ne figure pas dans le texte lu : vérifiez auprès de la DGID ou de votre opérateur."),
("Le prélèvement de 0,5 % sur les paiements par code marchand existe-t-il encore ?", "La nouvelle rédaction de l'article 220 ter, issue de l'article 29 de la LFR 2026, ne le reprend pas : elle institue une contribution à la charge des opérateurs de monnaie électronique."),
("Qui paie à la place, et combien ?", "Les opérateurs de transfert d'argent ou de monnaie électronique, par une contribution progressive de 8 % jusqu'à 150 milliards de FCFA, 9 % de 150 à 300 milliards et 10 % au-delà, assise sur leur chiffre d'affaires et non déductible de l'impôt sur les sociétés (art. 220 ter)."),
("Qu'est-ce qui s'appliquait avant ?", "D'octobre 2025 à novembre 2026, la loi n° 2025-17 taxait chaque transfert à 0,5 %, plafonné à 2 000 FCFA, et prélevait 0,5 % sur les paiements par code marchand."),
("Mes frais de transfert vont-ils baisser ?", "Pas forcément : la taxe supprimée est distincte des commissions des opérateurs, qui fixent leurs tarifs. Le texte ne dit pas si la contribution sera répercutée."),
],
sources=[LFR26, SENEGO_LFR, L2025, MEFP],
voir=["timbre-quittances-paiement-especes", "diaspora-senegalais-de-l-exterieur-impots", "nouveau-cgi-ce-qui-change-pour-vous"],
),

dict(
slug="economie-numerique-plateformes-etrangeres", theme="reforme-2026",
court="Économie numérique et plateformes",
h1="Économie numérique : TVA sur les services en ligne et imposition des plateformes étrangères",
title="Impôts économie numérique Sénégal : TVA 18 % services en ligne, présence significative",
desc="Les prestations numériques vendues au Sénégal supportent déjà la TVA de 18 %. Le nouveau CGI veut imposer localement les entreprises numériques étrangères ayant une présence significative. Le point.",
arts="CGI, art. 355, 355 bis, 363, 369 et 691 bis ; arrêté n° 034269 ; projet de nouveau CGI", statut="projet",
essentiel="Le taux normal de TVA est de 18 % (art. 369) et s'applique aussi aux prestations de services numériques, la TVA étant collectée par la plateforme ou le fournisseur (CGI, art. 355 bis). Le rythme de déclaration est incertain : la loi prévoit une déclaration trimestrielle, l'arrêté n° 034269 une déclaration mensuelle. Le nouveau CGI fait de l'économie numérique un axe de l'élargissement de l'assiette : selon la presse, les entreprises numériques non résidentes seraient imposées au Sénégal dès lors qu'elles y ont une « présence significative ». Le seuil n'est pas publié.",
corps="""
<h2 id="aujourd-hui">Ce qui s'applique aujourd'hui</h2>
<ul>
<li>La TVA au taux normal de <strong>18 %</strong> (art. 369) s'applique aux prestations numériques fournies à des clients au Sénégal. Elle est collectée et reversée par la plateforme intermédiaire ou par le fournisseur qui dispose de sa propre technologie (art. 355 bis). Le rythme de déclaration est incertain : la loi prévoit une déclaration trimestrielle au plus tard le 15 janvier, avril, juillet et octobre (art. 363, 4), alors que l'arrêté n° 034269 du 8 novembre 2023 prévoit une déclaration dans les quinze premiers jours de chaque mois (art. 6). Interrogez la DGID avant de choisir.</li>
<li>Si vous êtes une entreprise assujettie et que la plateforme étrangère n'est pas immatriculée au Sénégal, c'est à vous de liquider et verser la TVA (art. 355, 3 ; arrêté n° 034269, art. 4). Une plateforme qui ne déclare pas ou ne paie pas s'expose à la suspension de son accès au Sénégal (art. 691 bis). L'immatriculation à la TVA d'une plateforme étrangère ne crée pas d'établissement stable (arrêté, art. 5).</li>
<li>Une entreprise numérique établie au Sénégal relève des règles de droit commun : impôt sur les sociétés à 30 % (art. 36), TVA, retenues sur salaires.</li>
</ul>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("""<ul>
<li>L'économie numérique et le commerce en ligne figurent en tête des secteurs dont l'imposition doit être élargie (note du ministère des Finances).</li>
<li>Selon Seneweb, les entreprises numériques non résidentes seraient imposées localement si elles ont une « présence significative au Sénégal ». Aucun critère chiffré n'est publié.</li>
<li>Le Soleil évoque un meilleur encadrement des entreprises numériques étrangères qui réalisent des opérations au Sénégal.</li>
</ul>""") + """

<h2 id="pour-qui">Qui est concerné</h2>
<p>Les plateformes de vente en ligne, de streaming, de publicité, de réservation et les éditeurs de logiciels vendus en abonnement à des clients sénégalais. Pour les créateurs de contenu et vendeurs en ligne établis au Sénégal, rien de nouveau n'est annoncé à ce stade : leurs revenus relèvent déjà de l'impôt sur le revenu ou de la CGU selon leur activité.</p>
""",
faq=[
("Mon abonnement à un service étranger est-il soumis à la TVA ?", "Oui, en principe : les prestations numériques fournies au Sénégal relèvent de la TVA à 18 %, collectée et reversée par la plateforme intermédiaire ou par le fournisseur étranger (CGI, art. 355 bis). Si la plateforme n'est pas immatriculée au Sénégal, l'entreprise cliente assujettie doit liquider et verser elle-même la taxe (art. 355, 3 ; arrêté n° 034269, art. 4)."),
("Qu'est-ce que la présence significative ?", "Une notion annoncée par la presse pour le nouveau CGI, permettant d'imposer une entreprise étrangère sans établissement physique au Sénégal. Ses critères ne sont pas encore publiés."),
],
sources=[CGI("art. 36, 355, 355 bis, 363, 369 et 691 bis ; arrêté n° 034269 du 8 novembre 2023 reproduit dans l'édition annotée"), MEFP, SENEWEB],
voir=["tva-taux-declaration-facture-electronique", "nouveau-cgi-ce-qui-change-pour-vous", "impot-sur-les-societes-imf-acomptes"],
),

dict(
slug="jeux-de-hasard-lutte-droits-d-auteur", theme="reforme-2026",
court="Jeux, lutte et droits d'auteur",
h1="Jeux de hasard, lutte, droits d'auteur : ce qui est taxé aujourd'hui et ce que le projet de nouveau CGI prévoit",
title="Impôt sur les gains de jeux Sénégal 20 %, lutte, droits d'auteur : CGI et réforme 2026",
desc="Depuis octobre 2025, les gains versés aux joueurs supportent un prélèvement de 20 %. Le projet de nouveau CGI viserait aussi la lutte professionnelle, les droits d'auteur et les jeux en ligne. Le point.",
arts="CGI, art. 200, 212 quater et 212 quinquies (loi n° 2025-17) ; projet de nouveau CGI", statut="projet",
essentiel="La loi n° 2025-17 a institué une taxe de 20 % sur les revenus des opérateurs de jeux de hasard et un prélèvement de 20 % sur les gains versés aux joueurs, retenus par la structure détentrice du monopole des jeux de hasard au Sénégal (le texte ne la nomme pas). Le nouveau CGI élargirait l'assiette aux jeux en ligne, à la lutte professionnelle (avec, selon la presse, une retenue à la source sur les cachets des lutteurs) et aux droits d'auteur et droits voisins.",
corps="""
<h2 id="aujourd-hui">Ce qui s'applique aujourd'hui</h2>
<ul>
<li><strong>Gains des joueurs</strong> : prélèvement de <strong>20 %</strong> sur les gains versés, retenu par la structure détentrice du monopole des jeux de hasard et reversé dans les quinze premiers jours du mois suivant (CGI, art. 212 quinquies, loi n° 2025-17, art. 3). Cet article vise les opérateurs « visés par les dispositions de l'article 212 ter », qui concerne les professions médicales : il s'agit d'une erreur matérielle apparente de renvoi, l'opérateur de jeux étant défini à l'article 212 quater.</li>
<li><strong>Opérateurs de jeux</strong> : taxe de 20 % sur les sommes revenant aux opérateurs, retenue par la structure détentrice du monopole des jeux de hasard (CGI, art. 212 quater, loi n° 2025-17, art. 2).</li>
<li><strong>Cachets, droits d'auteur</strong> : ils relèvent aujourd'hui de l'impôt sur le revenu selon les règles de droit commun ; lorsqu'un débiteur établi au Sénégal rémunère une prestation fournie par une personne physique résidente non soumise à un régime réel d'imposition, il retient 5 % dans les conditions de l'article 200. L'application de cette retenue aux droits d'auteur proprement dits n'est pas expressément prévue par le texte : à confirmer auprès de la DGID.</li>
</ul>
<p>Exemple : un joueur gagne 500 000 FCFA à un pari ; il reçoit 400 000 FCFA, le prélèvement de 100 000 FCFA étant retenu à la source.</p>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("""<ul>
<li>Les jeux de hasard, y compris les paris et jeux en ligne, la lutte professionnelle et les droits d'auteur et droits voisins entrent dans l'élargissement de l'assiette (note du ministère des Finances).</li>
<li>La presse évoque une retenue à la source sur les cachets des lutteurs. Son taux n'est pas publié.</li>
</ul>""") + """
""",
faq=[
("Les gains au PMU ou aux paris sont-ils imposés ?", "Oui. Depuis la loi n° 2025-17, un prélèvement de 20 % est retenu sur les gains versés aux joueurs."),
("Les lutteurs paient-ils des impôts sur leurs cachets ?", "Leurs revenus relèvent de l'impôt sur le revenu. Le nouveau CGI prévoirait une retenue à la source sur les cachets, dont le taux n'est pas encore connu."),
],
sources=[L2025, CGI("art. 200"), MEFP, SENEWEB],
voir=["nouveau-cgi-ce-qui-change-pour-vous", "retenues-a-la-source-prestataires-loyers", "impot-sur-le-revenu-bareme-parts"],
),

# ------------------------------------------------------------------ PARTICULIERS
dict(
slug="impot-sur-le-revenu-bareme-parts", theme="particuliers-et-salaries",
court="Barème de l'impôt sur le revenu",
h1="Impôt sur le revenu au Sénégal : barème, parts et réduction pour charges de famille",
title="Barème impôt sur le revenu Sénégal 2026 : tranches, parts, réduction famille (CGI art. 173)",
desc="Le barème de l'impôt sur le revenu au Sénégal, tranche par tranche (0 % à 43 %), le nombre de parts selon la situation de famille et la réduction d'impôt correspondante, article par article.",
arts="CGI, art. 52, 173 à 179 et 191", statut="ok",
essentiel="Le revenu imposable est soumis à un barème progressif de 0 % jusqu'à 630 000 FCFA, puis 20 %, 30 %, 35 %, 37 %, 40 % et 43 % au-delà de 50 millions (art. 173). La situation de famille ne divise pas le revenu : elle donne droit à une réduction d'impôt, de 10 % à 45 % selon le nombre de parts, encadrée par un minimum et un maximum (art. 174). La note du ministère des Finances sur le projet de nouveau CGI, connue par la presse, ne mentionne pas de changement de ce barème ; le texte du projet n'est pas public.",
corps="""
<h2 id="bareme">Le barème (art. 173)</h2>
<p>Le revenu imposable, arrondi au millier de francs inférieur, est taxé par tranches :</p>
<div class="table-defile"><table>
<thead><tr><th>Tranche de revenu annuel imposable</th><th>Taux</th></tr></thead>
<tbody>
<tr><td>Jusqu'à 630 000 FCFA</td><td>0 %</td></tr>
<tr><td>De 630 001 à 1 500 000 FCFA</td><td>20 %</td></tr>
<tr><td>De 1 500 001 à 4 000 000 FCFA</td><td>30 %</td></tr>
<tr><td>De 4 000 001 à 8 000 000 FCFA</td><td>35 %</td></tr>
<tr><td>De 8 000 001 à 13 500 000 FCFA</td><td>37 %</td></tr>
<tr><td>De 13 500 001 à 50 000 000 FCFA</td><td>40 %</td></tr>
<tr><td>Au-delà de 50 000 000 FCFA</td><td>43 %</td></tr>
</tbody></table></div>
<p>Chaque taux ne s'applique qu'à la fraction du revenu comprise dans la tranche. Les personnes dont le revenu net imposable ne dépasse pas 630 000 FCFA sont exonérées (art. 52).</p>

<h2 id="parts">Le nombre de parts (art. 174 à 179)</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation</th><th>Sans enfant</th><th>1 enfant</th><th>2 enfants</th><th>3 enfants</th></tr></thead>
<tbody>
<tr><td>Célibataire ou divorcé</td><td>1</td><td>1,5</td><td>2</td><td>2,5</td></tr>
<tr><td>Marié</td><td>1,5</td><td>2</td><td>2,5</td><td>3</td></tr>
<tr><td>Veuf</td><td>1</td><td>2</td><td>2,5</td><td>3</td></tr>
</tbody></table></div>
<ul>
<li>Chaque enfant supplémentaire ajoute une demi-part ; le nombre de parts ne peut jamais dépasser <strong>5</strong> (art. 174).</li>
<li>Chaque enfant à charge donne droit, « de façon égale », à une demi-part « au profit de chacun des parents disposant de revenus » (art. 174, 2). Le texte peut se lire de deux manières : une demi-part pour chacun des parents, ou une demi-part répartie également entre eux. La pratique de l'administration sur ce point est à confirmer auprès du centre des services fiscaux.</li>
<li>Lorsqu'un seul des conjoints dispose de revenus imposables, il bénéficie d'une demi-part supplémentaire (art. 174, 3). Pour que l'employeur l'applique, le salarié marié doit lui communiquer l'état civil de son conjoint et, le cas échéant, le nom et l'adresse de l'employeur de celui-ci ; à défaut, la demi-part supplémentaire ne lui est pas attribuée (art. 191, 8).</li>
<li>Est à charge l'enfant sans revenus distincts, mineur, infirme ou âgé de moins de 25 ans et poursuivant des études (art. 177). Sont également à charge, aux mêmes conditions, les enfants orphelins ou abandonnés recueillis et les enfants dont la puissance paternelle vous est déléguée selon le Code de la famille (art. 177). En cas de divorce ou de séparation de corps, le parent qui verse une pension alimentaire fixée par décision de justice ne peut pas cumuler sa déduction avec les parts attribuées pour les enfants (art. 179).</li>
<li>La situation de famille retenue est celle au 1er janvier de l'année d'imposition, ou celle au 1er janvier de l'année de réalisation des revenus si elle est plus favorable au contribuable (art. 178).</li>
<li>Un contribuable célibataire, divorcé ou veuf sans enfant à charge bénéficie de 1,5 part s'il a eu un ou plusieurs enfants décédés, s'il est titulaire d'une pension d'invalidité de guerre ou d'accident du travail d'au moins 40 %, ou d'une pension de guerre du chef de son conjoint, ou s'il a adopté un enfant (art. 175). Les non-résidents sont limités à 1,5 part (art. 176).</li>
</ul>

<h2 id="reduction">La réduction pour charges de famille (art. 174)</h2>
<p>L'impôt calculé avec le barème est diminué d'un pourcentage, qui ne peut être ni inférieur à un minimum ni supérieur à un maximum :</p>
<div class="table-defile"><table>
<thead><tr><th>Parts</th><th>Réduction</th><th>Minimum</th><th>Maximum</th></tr></thead>
<tbody>
<tr><td>1</td><td>0 %</td><td>0</td><td>0</td></tr>
<tr><td>1,5</td><td>10 %</td><td>100 000</td><td>300 000</td></tr>
<tr><td>2</td><td>15 %</td><td>200 000</td><td>650 000</td></tr>
<tr><td>2,5</td><td>20 %</td><td>300 000</td><td>1 100 000</td></tr>
<tr><td>3</td><td>25 %</td><td>400 000</td><td>1 650 000</td></tr>
<tr><td>3,5</td><td>30 %</td><td>500 000</td><td>2 030 000</td></tr>
<tr><td>4</td><td>35 %</td><td>600 000</td><td>2 490 000</td></tr>
<tr><td>4,5</td><td>40 %</td><td>700 000</td><td>2 755 000</td></tr>
<tr><td>5</td><td>45 %</td><td>800 000</td><td>3 180 000</td></tr>
</tbody></table></div>
<p>La réduction ne peut évidemment pas rendre l'impôt négatif. L'impôt ne peut pas dépasser 43 % du revenu imposable.</p>

<h2 id="exemple">Exemple</h2>
<p>Revenu imposable annuel de 5 100 000 FCFA (par exemple un salaire brut de 500 000 FCFA par mois après l'abattement de 30 % plafonné). Impôt brut : 20 % de 870 000 (174 000) + 30 % de 2 500 000 (750 000) + 35 % de 1 100 000 (385 000) = <strong>1 309 000 FCFA</strong>.</p>
<ul>
<li>Avec 1 part : pas de réduction, impôt de 1 309 000 FCFA, soit environ 109 083 FCFA par mois.</li>
<li>Avec 2 parts : 15 % donnerait 196 350 FCFA, inférieur au minimum : la réduction est de 200 000 FCFA, impôt de <strong>1 109 000 FCFA</strong>.</li>
<li>Avec 3 parts : 25 % donne 327 250 FCFA, inférieur au minimum de 400 000 : impôt de <strong>909 000 FCFA</strong>.</li>
</ul>
<p>Faites votre propre calcul avec le <a href="/outils/calcul-impot-sur-le-revenu-salaire/">calculateur d'impôt sur le salaire</a>.</p>
""" + projet("<p>La note du ministère des Finances sur le projet de nouveau CGI, connue par la presse, ne mentionne pas de modification du barème de l'impôt sur le revenu ni de la réduction pour charges de famille. Le texte du projet n'est pas public : nous vérifierons ce point dès sa publication.</p>"),
faq=[
("Quel est le taux maximum de l'impôt sur le revenu au Sénégal ?", "43 %, sur la fraction du revenu imposable qui dépasse 50 millions de FCFA (CGI, art. 173)."),
("À partir de quel revenu paie-t-on l'impôt ?", "Au-delà de 630 000 FCFA de revenu net imposable par an ; en dessous, on est exonéré (art. 52 et 173)."),
("Combien de parts pour un couple marié avec deux enfants ?", "2,5 parts selon le tableau de l'article 174. Une demi-part supplémentaire est prévue lorsqu'un seul conjoint dispose de revenus imposables (art. 174, 3), sous réserve que le salarié marié communique à son employeur l'état civil de son conjoint (art. 191, 8) ; le plafond est de 5 parts."),
("Les parts divisent-elles le revenu comme en France ?", "Non. Au Sénégal, les parts ouvrent droit à une réduction d'impôt en pourcentage, encadrée par un minimum et un maximum (art. 174)."),
],
sources=[CGI("art. 52, 173 à 179 et 191 ; barème concordant avec le tableau publié par la DGID sur dgid.sn")],
voir=["salaire-retenue-a-la-source-abattement-30", "revenus-fonciers-loyers-cgf", "nouveau-cgi-ce-qui-change-pour-vous"],
outil="calcul-impot-sur-le-revenu-salaire",
),

dict(
slug="salaire-retenue-a-la-source-abattement-30", theme="particuliers-et-salaries",
court="Impôt sur le salaire : retenue et abattement",
h1="Impôt sur le salaire : la retenue à la source et l'abattement de 30 %",
title="Retenue à la source sur salaire Sénégal : abattement 30 % plafonné 900 000 (CGI)",
desc="Comment l'employeur calcule l'impôt retenu sur votre salaire : abattement forfaitaire de 30 % plafonné à 900 000 FCFA par an, barème, parts, reversement avant le 15 du mois suivant.",
arts="CGI, art. 134, 167, 168, 173, 174, 182, 185, 263, 267 et 268", statut="ok",
essentiel="L'impôt sur le salaire est retenu chaque mois par l'employeur. Le salaire brut imposable est diminué d'un abattement forfaitaire de 30 %, plafonné à 900 000 FCFA par an, qui tient lieu de cotisations de retraite obligatoires et de frais professionnels (art. 168 et 182). On applique ensuite le barème et la réduction pour charges de famille. L'employeur reverse les retenues dans les quinze premiers jours du mois suivant, ou chaque trimestre dans certains cas (art. 185).",
corps="""
<h2 id="etapes">Les étapes du calcul</h2>
<ol>
<li><strong>Salaire brut imposable</strong> : salaire, primes, indemnités et avantages en nature, à l'exclusion notamment des remboursements de frais justifiés, des allocations familiales, des indemnités légales de licenciement, de départ à la retraite et de décès, et des cotisations d'assurance maladie dans la limite de 10 % du revenu brut salarial (art. 167). L'indemnité kilométrique pour usage du véhicule personnel est exclue dans la limite de 50 000 FCFA par mois, 100 000 FCFA pour les représentants commerciaux parcourant au moins 500 km par semaine (art. 168, c et arrêté n° 12911 du 31 juillet 2013).</li>
<li><strong>Abattement de 30 %</strong>, plafonné à <strong>900 000 FCFA par an</strong> (soit 75 000 FCFA par mois). Il représente forfaitairement les cotisations de retraite obligatoires et les frais liés à la fonction. Il ne s'applique pas aux pensions et rentes viagères (art. 168 b et 182).</li>
<li><strong>Barème progressif</strong> de l'article 173 sur le revenu annuel ainsi obtenu.</li>
<li><strong>Réduction pour charges de famille</strong> selon le nombre de parts (art. 174).</li>
<li>Le résultat annuel est réparti sur les douze mois.</li>
</ol>
<p>Le plafond est vite atteint : 30 % de 3 000 000 FCFA font 900 000 FCFA. Au-delà de 250 000 FCFA de salaire brut mensuel, l'abattement ne progresse plus.</p>

<h2 id="employeur">Les obligations de l'employeur</h2>
<ul>
<li>Retenir l'impôt sur chaque paie et le reverser dans les <strong>quinze premiers jours du mois suivant</strong>. Les employeurs soumis au régime du réel simplifié ou de la contribution globale unique le versent dans les quinze premiers jours de janvier, avril, juillet et octobre pour le trimestre écoulé. Lorsque les retenues mensuelles ne dépassent pas 20 000 FCFA, le versement peut aussi être trimestriel ; si un mois dépasse ce montant, toutes les retenues du trimestre en cours sont versées dans les quinze jours du mois suivant (art. 185).</li>
<li>Verser en même temps la contribution forfaitaire à la charge des employeurs de 3 % (art. 267 et 268), sauf si l'entreprise relève de la contribution globale unique, qui tient lieu de cette contribution (art. 134), ou d'une exonération de l'article 263. Cette contribution est une charge de l'employeur et ne se retient pas sur le salaire.</li>
<li>Une retenue non reversée expose à une pénalité de 50 % (art. 671).</li>
</ul>

<h2 id="pensions">Le cas des retraités</h2>
<p>Les pensions ne bénéficient pas de l'abattement de 30 %. Elles ont leur propre abattement de 40 %, qui ne peut être inférieur à 1 800 000 FCFA par an (art. 164).</p>

<h2 id="exemple">Exemple</h2>
<p>Fatou, célibataire sans enfant (1 part), perçoit 500 000 FCFA brut imposable par mois, soit 6 000 000 FCFA par an. Abattement : 30 % donnerait 1 800 000, plafonné à 900 000. Revenu imposable : 5 100 000 FCFA. Impôt annuel : 1 309 000 FCFA, soit environ <strong>109 083 FCFA</strong> retenus par mois. Mariée avec deux enfants et un conjoint sans revenus, elle aurait davantage de parts, donc une réduction plus forte.</p>
<p>Simulez votre retenue avec le <a href="/outils/calcul-impot-sur-le-revenu-salaire/">calculateur</a>.</p>
<p class="encart">La paie comporte aussi une taxe représentative de l'impôt du minimum fiscal (art. 282), forfaitaire, de 900 à 36 000 FCFA par an selon le revenu brut annuel, retenue par l'employeur. Le calculateur l'ajoute au résultat.</p>
""",
faq=[
("Quel est le plafond de l'abattement de 30 % ?", "900 000 FCFA par an, soit 75 000 FCFA par mois (CGI, art. 168 b et 182)."),
("Quand l'employeur doit-il reverser l'impôt retenu ?", "Dans les quinze premiers jours du mois suivant la paie. Le versement est trimestriel (15 premiers jours de janvier, avril, juillet et octobre) pour les employeurs au réel simplifié ou à la contribution globale unique, et peut l'être si les retenues mensuelles ne dépassent pas 20 000 FCFA (art. 185)."),
("Le nouveau CGI change-t-il l'impôt sur les salaires ?", "La note du ministère des Finances n'annonce pas de changement de l'impôt retenu sur les salaires. Elle annonce en revanche que les salaires des moins de 30 ans sortiraient de l'assiette de la contribution forfaitaire à la charge des employeurs."),
],
sources=[CGI("art. 134, 164, 167, 168, 173, 174, 182, 185, 263, 267, 268, 282 et 671"), MEFP],
voir=["impot-sur-le-revenu-bareme-parts", "salaires-moins-de-30-ans-contribution-forfaitaire", "penalites-interets-de-retard"],
outil="calcul-impot-sur-le-revenu-salaire",
),

dict(
slug="revenus-fonciers-loyers-cgf", theme="particuliers-et-salaries",
court="Loyers perçus : revenus fonciers et CGF",
h1="Vous louez un logement : comment vos loyers sont imposés",
title="Impôt sur les loyers au Sénégal : revenus fonciers, CGF, retenue 5 % (CGI)",
desc="Propriétaire bailleur au Sénégal : contribution globale foncière jusqu'à 30 millions de loyers, déduction forfaitaire de 30 %, retenue de 5 % sur les loyers dans les cas prévus par l'article 201. Les règles du CGI.",
arts="CGI, art. 68, 69, 74 à 79 et 201", statut="ok",
essentiel="Les loyers perçus sont des revenus fonciers. Le revenu net est calculé après les charges de l'article 68, dont une déduction forfaitaire de 30 % des revenus bruts. Le propriétaire personne physique dont les loyers bruts annuels ne dépassent pas 30 millions de FCFA peut opter pour la contribution globale foncière (CGF), avec un minimum de 30 000 FCFA (art. 75 à 78). La retenue de 5 % du loyer hors taxes s'applique aux loyers payés par les entreprises, l'État et les organismes, par les locataires individuels et, pour le compte des propriétaires, par les agences, gérants et SCI, sauf si le loyer mensuel d'un même local est inférieur à 150 000 FCFA (art. 201).",
corps="""
<h2 id="revenu-net">Le revenu foncier net</h2>
<p>Le revenu net foncier est égal aux loyers bruts diminués des frais de gérance et de rémunération des gardiens effectivement supportés, des intérêts des emprunts contractés pour acquérir, construire, conserver ou réparer le bien, d'une <strong>déduction forfaitaire de 30 %</strong> des revenus bruts (entretien, gestion, assurance, amortissement) et de la contribution foncière (art. 68). Le calcul se fait propriété par propriété ; un déficit global se reporte jusqu'à la troisième année suivante (art. 69).</p>

<h2 id="cgf">La contribution globale foncière (CGF)</h2>
<ul>
<li>C'est un régime sur option, ouvert aux personnes physiques et aux associés personnes physiques des sociétés civiles immobilières dont le loyer brut annuel n'excède pas <strong>30 millions de FCFA</strong> ; il ne s'applique pas aux personnes morales (art. 75, 1 et 2). Le seuil se calcule sur les loyers prévisionnels de tous les immeubles loués, y compris exonérés ; s'il est dépassé en cours d'année, le revenu net foncier est déterminé selon les règles des articles 66 à 68 (art. 75, 3 à 5). La CGF tient lieu d'impôt sur les revenus fonciers, d'impôt du minimum fiscal, de contribution foncière des propriétés bâties et de contribution forfaitaire à la charge des employeurs (art. 74).</li>
<li>L'impôt est égal à une fraction du loyer brut annuel prévisionnel (art. 78) : <strong>1/12</strong> jusqu'à 12 000 000 FCFA (un mois de loyer), <strong>1,5/12</strong> de 12 000 001 à 18 000 000 FCFA (un mois et demi), <strong>2/12</strong> à partir de 18 000 001 FCFA (deux mois). Il ne peut être inférieur à <strong>30 000 FCFA</strong>.</li>
<li>La déclaration se fait avant le 1er février ; l'impôt se paie en trois versements, fin février, fin avril et fin juin, ou en un seul paiement au plus tard fin février pour qui le souhaite (art. 79).</li>
<li>Le propriétaire qui a opté pour la CGF ne peut y renoncer, pour revenir au régime réel de droit commun, qu'après une période d'au moins trois ans ; selon le texte, le changement de régime court à compter du 1er janvier de l'année de l'option (art. 77).</li>
</ul>
<p class="encart">Notre lecture : le texte parle d'une fraction « du loyer brut annuel » et l'exprime en mois de loyer. La fraction s'applique donc à l'ensemble du loyer de l'année, et non tranche par tranche. Un loyer annuel de 15 000 000 FCFA donne ainsi 1 875 000 FCFA (un mois et demi). En cas de doute sur votre situation, faites confirmer le calcul par votre centre des services fiscaux.</p>

<h2 id="retenue">La retenue de 5 % par le locataire</h2>
<p>La retenue de <strong>5 %</strong> du loyer brut hors taxes s'applique aux loyers payés par les entreprises et organismes visés à l'article 200, aux loyers payés par un locataire individuel et aux loyers encaissés pour des propriétaires personnes physiques par les agences, gérants et SCI (art. 201, 1). Elle est reversée dans les quinze premiers jours du mois suivant. Le locataire particulier qui paie par une agence, un gérant ou une SCI n'a pas à retenir : l'intermédiaire le fait (art. 201, 2). La retenue n'est pas obligatoire si le loyer mensuel d'un même local est inférieur à <strong>150 000 FCFA</strong> (art. 201, 3). Elle ne s'applique pas aux loyers perçus pour une personne morale passible de l'impôt sur les sociétés (art. 201, 2). La portée pour un particulier qui paie directement son bailleur n'est pas précisée par le Code : à confirmer auprès de la DGID.</p>

<h2 id="exemple">Exemple</h2>
<p>Moussa loue un appartement 400 000 FCFA par mois à une société. Chaque mois, la société lui verse 380 000 FCFA et reverse 20 000 FCFA au Trésor. Sur l'année, ses loyers bruts sont de 4 800 000 FCFA, sous le seuil de la CGF. S'il en relève, sa contribution est de 1/12 de ce montant, soit 400 000 FCFA, l'équivalent d'un mois de loyer (art. 78). Sous la CGF, les 240 000 FCFA retenus dans l'année (20 000 FCFA × 12) restent acquis au Trésor et ne se déduisent pas de la contribution (art. 76). Moussa supporte donc au total 640 000 FCFA.</p>
""" + projet("<p>Le patrimoine foncier figure parmi les secteurs dont l'imposition doit être élargie, et le projet annonce des mesures en faveur de la résidence principale et de la promotion immobilière. Aucun détail n'est publié sur la CGF ni sur la retenue sur les loyers.</p>"),
faq=[
("Un particulier qui loue à un autre particulier subit-il une retenue ?", "L'article 201 étend l'obligation de retenue aux loyers payés par un locataire individuel, avec le seuil de 150 000 FCFA par mois et par local. Le locataire particulier qui paie par une agence, un gérant ou une SCI en est dispensé : l'intermédiaire retient. La portée pour un paiement direct entre particuliers n'est pas précisée par le Code : confirmez auprès de la DGID."),
("Quel est le seuil de la contribution globale foncière ?", "30 millions de FCFA de loyer brut annuel (art. 75), avec un impôt minimum de 30 000 FCFA (art. 78)."),
],
sources=[CGI("art. 68, 69, 75 à 79 et 201"), MEFP],
voir=["contribution-fonciere-impot-sur-les-proprietes", "retenues-a-la-source-prestataires-loyers", "impot-sur-le-revenu-bareme-parts"],
),

dict(
slug="timbre-quittances-paiement-especes", theme="particuliers-et-salaries",
court="Timbre de 1 % sur les paiements en espèces",
h1="Droit de timbre sur les quittances : 1 % sur les paiements en espèces, et ce que le nouveau CGI changerait",
title="Timbre 1 % paiement en espèces Sénégal : quittances, seuil 100 000 FCFA, nouveau CGI",
desc="Depuis la loi n° 2025-17, le droit de timbre de 1 % s'applique aux quittances de paiement en espèces sans seuil, sauf produits exclus par arrêté. Le nouveau CGI rétablirait une dispense jusqu'à 100 000 FCFA. Explications.",
arts="CGI, art. 516 et 520 ; loi n° 2025-17 ; projet de nouveau CGI", statut="projet",
essentiel="Le droit de timbre frappe les quittances et reçus délivrés pour un paiement en espèces. Il est à la charge du débiteur ; le créancier qui donne quittance en contravention à l'article 517 en est personnellement tenu (art. 520). Avant octobre 2025, les quittances jusqu'à 100 000 FCFA en étaient dispensées et le taux de 1 % ne s'appliquait qu'au-delà (art. 516). La loi n° 2025-17 a supprimé ce seuil : le 1 % s'applique désormais au montant total du paiement en espèces, sauf pour des achats de produits limitativement énumérés par arrêté du ministre des Finances. Le nouveau CGI rétablirait la dispense pour les quittances jusqu'à 100 000 FCFA.",
corps="""
<h2 id="avant">La règle d'avant octobre 2025</h2>
<p>L'article 516 du CGI dispensait de timbre les quittances jusqu'à 100 000 FCFA et fixait le droit à 1 % au-delà. Les reçus de dépôts d'espèces supportaient un droit fixe de 200 FCFA.</p>

<h2 id="aujourd-hui">Ce qui s'applique aujourd'hui</h2>
<p>La loi n° 2025-17, publiée au Journal officiel le 2 octobre 2025, a supprimé le seuil de 100 000 FCFA : le droit de timbre des quittances est de <strong>1 %</strong> du montant total du paiement en espèces, sauf pour des achats de produits limitativement énumérés par arrêté du ministre des Finances (CGI, art. 516, rédaction de la loi n° 2025-17). Auparavant, le droit visait toutes les quittances au-delà de 100 000 FCFA, quel que soit le mode de paiement. Le timbre est à la charge du débiteur ; le créancier qui donne quittance en contravention à l'article 517 en est personnellement tenu (art. 520). La liste des produits exclus relève d'un arrêté que nous n'avons pas lu. Les reçus de dépôts bancaires restent au forfait de 200 FCFA.</p>
<p>Exemple : un paiement en espèces de 50 000 FCFA, hors produits exclus par arrêté, donnant lieu à une quittance supporte 500 FCFA de timbre, alors qu'il en était dispensé avant la réforme.</p>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("<p>La note du ministère des Finances annonce la <strong>dispense de droit de timbre pour les quittances jusqu'à 100 000 FCFA</strong>, au titre des mesures en faveur des populations. Ce serait un retour au seuil supprimé en 2025. Le traitement des paiements au-delà de 100 000 FCFA n'est pas précisé.</p>") + """

<h2 id="eviter">Comment éviter le timbre</h2>
<p>Le droit porte sur les paiements en espèces. Un règlement par virement, chèque ou mobile money n'est pas un paiement en espèces, mais d'autres impôts peuvent alors s'appliquer. La taxe de 0,5 % sur les transferts d'argent, créée en 2025, a été abrogée par la loi de finances rectificative pour 2026 (art. 27).</p>
""",
faq=[
("Le timbre s'applique-t-il aux petits paiements en espèces ?", "Oui, depuis la loi n° 2025-17 : le seuil de 100 000 FCFA a été supprimé et le taux de 1 % s'applique au montant total du paiement en espèces, sauf pour des achats de produits limitativement énumérés par arrêté."),
("Le nouveau CGI supprime-t-il ce timbre ?", "Il rétablirait une dispense pour les quittances jusqu'à 100 000 FCFA, selon la note du ministère des Finances. Tant que le nouveau Code n'est pas en vigueur, la règle de 2025 s'applique."),
],
sources=[CGI("art. 516 (rédaction antérieure à la loi n° 2025-17)"), L2025, MEFP],
voir=["mobile-money-code-marchand-transferts-impots", "nouveau-cgi-ce-qui-change-pour-vous", "nouveau-cgi-quand-entre-en-vigueur"],
),

dict(
slug="vehicules-vignette-taxe-importation", theme="particuliers-et-salaries",
court="Véhicules : vignette et taxe d'importation",
h1="Voitures : vignette annuelle, taxe de 10 % à l'importation et taxe pollution annoncée",
title="Vignette auto Sénégal : taxe sur les véhicules, taxe 10 % importation, véhicules électriques",
desc="Taxe annuelle sur les véhicules perçue à travers la taxe sur les produits pétroliers, taxe spéciale des sociétés de 50 000 à 200 000 FCFA, taxe de 10 % sur les véhicules importés depuis 2025, taxe pollution et exonération des électriques annoncées par le nouveau CGI.",
arts="CGI, art. 408, 409, 439, 440, 444, 549 à 555 ; loi n° 2025-17 ; projet de nouveau CGI", statut="projet",
essentiel="La taxe annuelle sur les véhicules et engins à moteur frappe les véhicules immatriculés ou utilisés au Sénégal ; son montant est défini selon les modalités de l'article 444, c'est-à-dire à travers la taxe sur les produits pétroliers, dont 1 000 FCFA par hectolitre la représentent (art. 549 et 444). Le barème de 50 000, 100 000 et 200 000 FCFA par an concerne la taxe spéciale sur les voitures particulières des personnes morales (art. 550 et 551). Depuis la loi n° 2025-17, la taxe de 10 % s'applique à tous les véhicules importés. Le nouveau CGI créerait une taxe sur la pollution automobile et exonérerait les véhicules électriques.",
corps="""
<h2 id="taxe-annuelle">La taxe annuelle sur les véhicules et engins à moteur</h2>
<p>Elle frappe les véhicules terrestres à moteur immatriculés au Sénégal et les engins à moteur utilisés au Sénégal (CGI, art. 549). Son montant est perçu à travers la taxe sur les produits pétroliers : 1 000 FCFA par hectolitre de carburant, hors essence pirogue, représentent cette taxe (art. 549, II, et 444). Elle est recouvrée dans les mêmes conditions que la taxe spécifique sur les produits pétroliers (art. 549, III).</p>
<h2 id="taxe-speciale">La taxe spéciale sur les voitures particulières des personnes morales</h2>
<p>Le barème ci-dessous ne concerne que les voitures particulières détenues ou utilisées par les sociétés et établissements publics industriels et commerciaux (art. 550 et 551). Voir la <a href="/fiches/taxe-vehicules-de-societes-tvs/">fiche dédiée</a>.</p>
<div class="table-defile"><table>
<thead><tr><th>Puissance fiscale</th><th>Taxe annuelle</th></tr></thead>
<tbody><tr><td>4 CV et moins</td><td>50 000 FCFA</td></tr><tr><td>De 5 à 11 CV</td><td>100 000 FCFA</td></tr><tr><td>Plus de 11 CV</td><td>200 000 FCFA</td></tr></tbody></table></div>
<p>Elle est acquittée avant le 1er février de chaque année, lors du dépôt de la déclaration (art. 554). L'action en recouvrement se prescrit par cinq ans (art. 555).</p>

<h2 id="importation">La taxe de 10 % sur les véhicules importés</h2>
<p>La loi n° 2025-17 a réécrit l'article 439 : la taxe spécifique, jusque-là réservée aux véhicules de tourisme (le chapitre vise ceux d'au moins 13 CV), s'applique désormais à <strong>tous les véhicules importés</strong> au Sénégal. Le taux reste de 10 % (art. 440). Il s'applique à la valeur en douane majorée des droits et taxes liquidés par la douane, hors TVA et hors taxe elle-même (art. 408), lors de la mise à la consommation (art. 409).</p>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("<ul><li>Une <strong>taxe sur la pollution automobile</strong>.</li><li>L'<strong>exonération des véhicules électriques</strong>.</li></ul><p>Ni le taux de la taxe pollution, ni ses critères (âge, cylindrée, émissions), ni le périmètre de l'exonération ne sont publiés.</p>") + """
""",
faq=[
("La taxe de 100 000 FCFA concerne-t-elle ma voiture personnelle de 7 CV ?", "Non, en principe : le barème de l'article 551 vise la taxe spéciale sur les voitures particulières des personnes morales. La taxe annuelle sur les véhicules des particuliers est perçue à travers la taxe sur les produits pétroliers (art. 549 et 444)."),
("Quand payer la taxe spéciale des sociétés ?", "Avant le 1er février de chaque année, lors du dépôt de la déclaration (CGI, art. 554)."),
("Les voitures électriques seront-elles exonérées ?", "C'est annoncé pour le nouveau CGI par le ministère des Finances. Le périmètre exact sera connu avec le texte."),
],
sources=[CGI("art. 408, 409, 439, 440, 444, 549 à 555"), L2025, MEFP],
voir=["nouveau-cgi-ce-qui-change-pour-vous", "timbre-quittances-paiement-especes", "investissement-avantages-fiscaux"],
),

# ------------------------------------------------------------------ EMPLOYEURS
dict(
slug="salaires-moins-de-30-ans-contribution-forfaitaire", theme="employeurs",
court="CFCE de 3 % et jeunes de moins de 30 ans",
h1="Contribution forfaitaire à la charge des employeurs (CFCE) : 3 %, et l'allègement annoncé pour les moins de 30 ans",
title="CFCE Sénégal 3 % : calcul, exonérations, salaires des moins de 30 ans (nouveau CGI)",
desc="La contribution forfaitaire à la charge des employeurs est de 3 % de la masse salariale. Le nouveau CGI en sortirait les salaires des moins de 30 ans. Calcul, exonérations, délais, simulation.",
arts="CGI, art. 263 à 269 ; projet de nouveau CGI", statut="projet",
essentiel="Les employeurs qui versent des salaires paient une contribution forfaitaire de 3 % sur le total des salaires, primes, indemnités et avantages, hors remboursements de frais et prestations familiales (art. 263, 266 et 267), sauf exonération ou si l'entreprise relève de la contribution globale unique, qui en tient lieu (art. 134). Elle se verse dans les mêmes délais que l'impôt retenu sur les salaires (art. 268). Le nouveau CGI exclurait de son assiette les salaires des travailleurs de moins de 30 ans, ce qui baisserait le coût de leur embauche.",
corps="""
<h2 id="aujourd-hui">Ce qui s'applique aujourd'hui</h2>
<ul>
<li><strong>Qui paie</strong> : les personnes physiques et morales et les organismes qui versent des traitements et salaires (art. 263, 1). En sont exclus l'État, les collectivités locales, les organismes publics ou parapublics étrangers ou internationaux (art. 263, 1) et les contribuables relevant de la contribution globale unique, qui en tient lieu (art. 134).</li>
<li><strong>Assiette</strong> : le total des traitements et salaires, y compris congés payés, gratifications, primes, indemnités de toute nature et avantages en argent ou en nature. Sont exclus les remboursements de frais et les prestations familiales (art. 266).</li>
<li><strong>Taux</strong> : <strong>3 %</strong> (art. 267).</li>
<li><strong>Paiement</strong> : au Trésor, dans les mêmes conditions et délais que les retenues d'impôt sur les salaires (art. 268), soit en principe dans les quinze premiers jours du mois suivant, ou dans les quinze premiers jours de janvier, avril, juillet et octobre pour les employeurs au réel simplifié et dans les cas de versement trimestriel prévus à l'article 185.</li>
</ul>
<p>La CFCE est une charge de l'employeur : elle ne se retient pas sur le salaire.</p>

<h2 id="exonerations">Les exonérations actuelles (art. 263 et 264)</h2>
<ul>
<li>Les entreprises exportatrices visées à l'article 253.</li>
<li>Pendant trois ans, les entreprises qui créent au moins cinquante emplois nouveaux et stables en CDI, sans cumul avec d'autres exonérations.</li>
<li>Pendant cinq ans, les entreprises nouvelles ou ayant réalisé un programme d'extension, éligibles au régime des articles 249 à 252 ; la durée passe à huit ans si les emplois créés dépassent 200 (entreprise nouvelle) ou 100 (extension), ou si au moins 90 % des emplois créés sont situés hors de la région de Dakar (art. 263, 2, c).</li>
<li>Pendant trois ans à compter de leur création, les entreprises nouvelles qui ne relèvent pas du service des grandes entreprises (art. 263, 4).</li>
<li>Les entreprises titulaires d'une autorisation de prospection ou d'exploration d'hydrocarbures ou d'un permis de recherche minière, pendant ces phases et la phase de développement, dans la limite des durées prévues par les textes sectoriels, ainsi que les titulaires de concessions minières pendant trois ans à compter de la première production (art. 264).</li>
</ul>
<p>Pour bénéficier des exonérations du 2 de l'article 263, l'employeur dépose, avec l'état annuel des salaires de janvier, un dossier complet comprenant l'état des effectifs, la description des postes nouvellement pourvus et un exemplaire de chaque contrat (art. 263, 3).</p>

<h2 id="ce-que-le-projet-annonce">Ce que le projet annonce</h2>
""" + projet("<p>Selon la note du ministère des Finances, <strong>les salaires des travailleurs âgés de moins de 30 ans seront exclus de la base de calcul de la contribution forfaitaire à la charge des employeurs</strong>. L'objectif affiché est l'emploi des jeunes.</p><p>À confirmer sur le texte : l'âge s'apprécie-t-il à l'embauche ou à chaque paie ? La mesure vise-t-elle tous les contrats ou seulement certains ? Est-elle limitée dans le temps ?</p>") + """

<h2 id="exemple">Exemple</h2>
<p>Une PME de Thiès verse 4 000 000 FCFA de salaires bruts par mois, dont 1 500 000 FCFA à des salariés de moins de 30 ans.</p>
<ul>
<li>Aujourd'hui : 4 000 000 × 3 % = <strong>120 000 FCFA</strong> par mois.</li>
<li>Si la mesure annoncée était adoptée telle quelle : (4 000 000 − 1 500 000) × 3 % = <strong>75 000 FCFA</strong> par mois, soit 45 000 FCFA d'économie, 540 000 FCFA par an.</li>
</ul>
<p>Faites votre simulation avec le <a href="/outils/calcul-cfce-contribution-forfaitaire-employeurs/">calculateur CFCE</a>.</p>
""",
faq=[
("Quel est le taux de la CFCE au Sénégal ?", "3 % du total des salaires et avantages versés (CGI, art. 267)."),
("La CFCE se retient-elle sur le salaire ?", "Non. C'est une contribution à la charge de l'employeur, calculée sur la masse salariale."),
("Les salaires des moins de 30 ans sont-ils déjà exonérés ?", "Non. C'est une mesure annoncée pour le nouveau CGI, qui doit encore être voté et publié. D'ici là, la CFCE de 3 % s'applique à tous les salaires."),
("Une entreprise nouvelle paie-t-elle la CFCE ?", "Les entreprises nouvelles qui ne relèvent pas du service des grandes entreprises en sont exonérées pendant trois ans à compter de leur création (art. 263, 4)."),
("Un commerçant à la CGU paie-t-il la CFCE ?", "Non : la contribution globale unique est représentative de la contribution forfaitaire à la charge des employeurs et en tient lieu (CGI, art. 134)."),
],
sources=[CGI("art. 134, 185, 249 à 253, 263 à 269"), MEFP],
voir=["salaire-retenue-a-la-source-abattement-30", "nouveau-cgi-ce-qui-change-pour-vous", "retenues-a-la-source-prestataires-loyers"],
outil="calcul-cfce-contribution-forfaitaire-employeurs",
),

dict(
slug="retenues-a-la-source-prestataires-loyers", theme="employeurs",
court="Retenues de 5 % sur prestataires et loyers",
h1="Retenues à la source de 5 % : prestataires personnes physiques et loyers",
title="Retenue à la source 5 % Sénégal : prestations de services, loyers, seuils (CGI art. 200, 201)",
desc="Entreprise ou administration : quand retenir 5 % sur une facture de prestataire (dès 25 000 FCFA) ou sur un loyer (dès 150 000 FCFA par mois), comment reverser, quelles sanctions.",
arts="CGI, art. 137, 185, 188, 190, 200, 201, 212 ter, 665 et 671", statut="ok",
essentiel="Tout débiteur établi au Sénégal retient 5 % du montant hors taxes des prestations de services payées à un exploitant individuel résidant au Sénégal qui n'est pas effectivement imposé d'après son bénéfice réel (CGU notamment), lorsque la facture atteint 25 000 FCFA (art. 200). La retenue de 5 % s'applique aussi aux loyers, notamment ceux des locaux pris à bail par les entreprises, l'État et les organismes, sauf si le loyer mensuel d'un même local est inférieur à 150 000 FCFA (art. 201). Les retenues se reversent dans les quinze premiers jours du mois suivant, ou chaque trimestre dans certains cas (art. 185) ; une retenue non reversée coûte une pénalité de 50 % (art. 671).",
corps="""
<h2 id="prestations">Les prestations de services (art. 200)</h2>
<ul>
<li><strong>Qui retient</strong> : toute personne physique ou morale ayant son domicile fiscal ou un établissement stable au Sénégal, l'État, les collectivités, les établissements publics, les représentations diplomatiques et les organismes internationaux.</li>
<li><strong>Sur quoi</strong> : les sommes versées pour des prestations de toute nature (toute opération autre qu'une vente) à des personnes physiques résidant au Sénégal. Le Code désigne ainsi l'exploitant individuel non effectivement soumis à un régime d'imposition d'après les bénéfices réels (c'est le cas de la CGU). L'exploitant imposé au réel n'y est soumis que s'il a opté, de façon définitive et irrévocable, pour la retenue. Les sociétés et groupements n'ayant pas opté pour l'impôt sur les sociétés sont assimilés à des personnes physiques (art. 200, 3). Les prestations des hôteliers et restaurateurs sont exclues.</li>
<li><strong>Taux et seuil</strong> : 5 % du montant brut hors taxes, lorsque la facture atteint au moins 25 000 FCFA.</li>
<li><strong>Obligations</strong> : reverser les retenues d'un mois dans les quinze premiers jours du mois suivant ; les payeurs au réel simplifié ou à la CGU, et ceux dont les retenues mensuelles ne dépassent pas 20 000 FCFA, reversent dans les quinze premiers jours de janvier, avril, juillet et octobre pour le trimestre écoulé (art. 200, 7 et 185). Déposer aussi un état trimestriel des versements et exiger le NINEA sur la facture.</li>
</ul>
<p>Pour les médecins et paramédicaux payés par une clinique privée, la retenue spécifique est de 10 % (art. 212 ter) : voir la <a href="/fiches/professions-liberales-retenue-a-la-source/">fiche professions libérales</a>.</p>

<h2 id="loyers">Les loyers (art. 201)</h2>
<ul>
<li>La retenue de 5 % du loyer brut hors taxes s'applique aux loyers payés par un débiteur établi au Sénégal (entreprise, administration, organisme), aux loyers payés par un locataire individuel et aux loyers encaissés pour le compte de personnes physiques par les agences immobilières, gérants de biens et SCI (art. 201, 1). La portée de l'obligation pour un particulier qui paie directement son bailleur n'est pas précisée par le Code : à confirmer auprès de la DGID.</li>
<li>Pas de retenue si le loyer mensuel d'un même local est inférieur à 150 000 FCFA ; ce seuil peut être modifié par arrêté.</li>
<li>Pas de retenue sur les loyers versés à une société soumise à l'impôt sur les sociétés.</li>
<li>Le locataire individuel qui paie son loyer à une agence immobilière, un gérant de biens ou une SCI est dispensé de la retenue, effectuée par l'intermédiaire (art. 201, 2). Pour une entreprise locataire passant par un intermédiaire, le Code ne prévoit pas expressément cette dispense.</li>
</ul>

<h2 id="sanction">Le risque en cas d'oubli</h2>
<p>Ne pas reverser une retenue opérée est sanctionné d'une pénalité de 50 % (art. 671), à laquelle s'ajoutent les intérêts de retard de 5 % puis 0,5 % par mois (art. 665). Le payeur qui n'opère pas la retenue, ou une retenue insuffisante, devient personnellement redevable de son montant et encourt la pénalité de 25 % (art. 200, 10, 188 et 671, I). S'il a retenu sans reverser, la pénalité est de 50 % (art. 190 et 671, III), outre les intérêts de retard (art. 665).</p>

<h2 id="beneficiaire">Pour le bénéficiaire de la retenue</h2>
<p>Pour le prestataire ou le bailleur, la retenue s'impute sur l'impôt sur le revenu de l'année s'il ne relève pas de la CGU ; l'excédent est restitué sur réclamation déposée avant le 1er avril de l'année suivante (art. 200, 9, et 201, 3). S'il relève de la CGU, la retenue est définitivement acquise au Trésor (art. 137).</p>

<h2 id="exemple">Exemple</h2>
<p>Une société paie 300 000 FCFA hors taxes à un artisan indépendant relevant de la CGU pour des travaux. Elle retient 300 000 × 5 % = <strong>15 000 FCFA</strong>, lui verse le solde et reverse la retenue au Trésor dans les quinze premiers jours du mois suivant, soit au plus tard le 15 (art. 200, 7).</p>
""" + projet("<p>Le nouveau CGI annonce davantage de retenues à la source et de nouvelles obligations de communication d'informations à l'administration. Les taux et seuils des retenues existantes pourraient donc évoluer : nous les vérifierons sur le texte.</p>"),
faq=[
("À partir de quel montant faut-il retenir 5 % sur une facture ?", "Dès que le montant de la prestation figurant sur la facture atteint 25 000 FCFA, si le prestataire est un exploitant individuel résidant au Sénégal non effectivement imposé au réel (CGI, art. 200)."),
("Faut-il retenir 5 % sur une facture de restaurant ?", "Non, les prestations des hôteliers et restaurateurs sont exclues (art. 200)."),
("Un loyer de 120 000 FCFA par mois est-il soumis à la retenue ?", "Non : la retenue n'est pas obligatoire lorsque le loyer mensuel d'un même local est inférieur à 150 000 FCFA (art. 201)."),
],
sources=[CGI("art. 137, 185, 188, 190, 200, 201, 212 ter, 665 et 671"), MEFP],
voir=["professions-liberales-retenue-a-la-source", "revenus-fonciers-loyers-cgf", "penalites-interets-de-retard"],
),
]
