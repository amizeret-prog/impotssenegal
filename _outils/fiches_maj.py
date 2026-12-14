# -*- coding: utf-8 -*-
"""Mises à jour du 14 décembre 2026 : loi de finances rectificative pour 2026 (décret n° 2026-2416
du 19 novembre 2026) et correction de la fiche véhicules. Chaque fiche ici remplace celle de même slug."""
from sources_def import CGI, L2025, MEFP, LFR26, SENEGO_LFR
from fiches_a import projet, STATUT_LFR

FICHES = [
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
slug="timbre-quittances-paiement-especes", theme="particuliers-et-salaries",
court="Timbre des quittances : dispense jusqu'à 100 000 FCFA",
h1="Paiements en espèces : la dispense de timbre jusqu'à 100 000 FCFA est rétablie",
title="Timbre quittance Sénégal : dispense jusqu'à 100 000 FCFA, 1 % au-delà (LFR 2026, CGI art. 516)",
desc="Depuis la loi de finances rectificative 2026, les quittances de paiement en espèces jusqu'à 100 000 FCFA sont de nouveau dispensées de timbre ; au-delà, 1 % du montant total. Historique et exemples.",
arts="CGI, art. 516 ; LFR 2026, art. 30 ; loi n° 2025-17", statut="ok",
essentiel="Les quittances de paiement en espèces de 0 à 100 000 FCFA sont dispensées de droit de timbre ; au-delà, le droit est de 1 % du montant total du paiement. Les reçus de dépôts d'espèces en banque supportent un droit fixe de 200 FCFA, sauf les imprimés des systèmes financiers décentralisés (CGI, art. 516, dans la rédaction de l'article 30 de la LFR 2026, mise en vigueur par décret le 19 novembre 2026). Cette règle remplace celle de la loi n° 2025-17, qui avait étendu le 1 % à tous les paiements en espèces.",
corps="""
<h2 id="aujourd-hui">La règle aujourd'hui</h2>
<div class="table-defile"><table>
<thead><tr><th>Paiement en espèces</th><th>Droit de timbre</th></tr></thead>
<tbody><tr><td>De 0 à 100 000 FCFA</td><td>Dispense</td></tr><tr><td>Plus de 100 000 FCFA</td><td>1 % du montant total du paiement</td></tr><tr><td>Reçu de dépôt d'espèces en banque ou établissement assimilé</td><td>200 FCFA, sauf imprimés des systèmes financiers décentralisés</td></tr></tbody></table></div>
<p class="note-source">CGI, art. 516, dans la rédaction de l'article 30 de la loi de finances rectificative pour 2026.</p>
<p>Exemple : un loyer de 80 000 FCFA payé en espèces contre quittance ne supporte aucun timbre. Un paiement de 250 000 FCFA supporte 2 500 FCFA : le 1 % porte sur le montant total, pas seulement sur la part au-delà de 100 000 FCFA.</p>

<h2 id="historique">Trois règles en un peu plus d'un an</h2>
<ul>
<li>Jusqu'en octobre 2025 : dispense jusqu'à 100 000 FCFA, 1 % au-delà.</li>
<li>Loi n° 2025-17 (JO du 2 octobre 2025) : seuil supprimé, 1 % sur tous les paiements en espèces, sauf exceptions fixées par arrêté.</li>
<li>LFR 2026 (décret du 19 novembre 2026) : retour de la dispense jusqu'à 100 000 FCFA.</li>
</ul>

<h2 id="statut">Le statut du texte</h2>
""" + STATUT_LFR + projet("<p>La note du ministère des Finances sur le nouveau Code général des impôts annonce aussi la dispense de timbre pour les quittances jusqu'à 100 000 FCFA. La LFR 2026 l'a déjà rétablie.</p>"),
faq=[
("Un paiement en espèces de 50 000 FCFA supporte-t-il le timbre ?", "Non, depuis la LFR 2026 : les sommes de 0 à 100 000 FCFA sont dispensées (art. 516)."),
("Pour 150 000 FCFA, le 1 % porte-t-il sur 50 000 ou sur 150 000 FCFA ?", "Sur 150 000 FCFA : le texte fixe le droit à 1 % du montant total du paiement lorsque la somme dépasse 100 000 FCFA, soit 1 500 FCFA."),
],
sources=[LFR26, CGI("art. 516"), L2025, MEFP],
voir=["mobile-money-code-marchand-transferts-impots", "droits-de-timbre-passeport-permis-documents", "nouveau-cgi-ce-qui-change-pour-vous"],
),

dict(
slug="vehicules-vignette-taxe-importation", theme="particuliers-et-salaries",
court="Véhicules : vignette, importation, sociétés",
h1="Voitures : où est passée la vignette, la taxe de 10 % à l'importation et la taxe des sociétés",
title="Vignette auto Sénégal : incluse dans le carburant, taxe 10 % importation, voitures de société (CGI)",
desc="Au Sénégal, la taxe annuelle sur les véhicules est perçue à travers le prix du carburant. Taxe de 10 % sur tous les véhicules importés depuis 2025, taxe spéciale de 50 000 à 200 000 FCFA sur les voitures des sociétés.",
arts="CGI, art. 439, 440, 444, 524, 525 et 549 à 555 ; loi n° 2025-17", statut="ok",
essentiel="La taxe annuelle sur les véhicules et engins à moteur, l'ancienne vignette, est perçue à travers le carburant : la taxe sur les produits pétroliers comprend 1 000 FCFA par hectolitre qui la représentent (art. 444 et 549). Le CGI ne fixe donc pas de montant annuel à payer par voiture pour un particulier. Les sociétés paient en plus une taxe spéciale de 50 000 à 200 000 FCFA par voiture particulière (art. 550 et 551). Depuis la loi n° 2025-17, la taxe de 10 % s'applique à tous les véhicules importés (art. 439 et 440).",
corps="""
<h2 id="vignette">La taxe annuelle sur les véhicules : dans le carburant</h2>
<p>Tous les véhicules terrestres à moteur immatriculés au Sénégal, et ceux qui y circulent, sont soumis à une taxe annuelle (art. 549). Son montant est défini selon les modalités de l'article 444 : la taxe sur les produits pétroliers payée à la pompe est diminuée de 1 000 FCFA par hectolitre « représentatif de la taxe annuelle sur les véhicules ». Concrètement, l'automobiliste la paie en achetant son carburant, sans démarche à part.</p>

<h2 id="societes">Les voitures des sociétés</h2>
<div class="table-defile"><table>
<thead><tr><th>Puissance fiscale</th><th>Taxe spéciale annuelle</th></tr></thead>
<tbody><tr><td>4 CV et moins</td><td>50 000 FCFA</td></tr><tr><td>De 5 à 11 CV</td><td>100 000 FCFA</td></tr><tr><td>Plus de 11 CV</td><td>200 000 FCFA</td></tr></tbody></table></div>
<p>Cette taxe vise seulement les voitures particulières des sociétés et des établissements publics industriels et commerciaux (art. 550 et 551). Elle se paie avant le 1er février pour l'année précédente (art. 554). Voir la <a href="/fiches/taxe-vehicules-de-societes-tvs/">fiche dédiée</a>.</p>

<h2 id="importation">La taxe de 10 % sur les véhicules importés</h2>
<p>La loi n° 2025-17 a réécrit l'article 439 : la taxe, auparavant limitée aux véhicules de tourisme, s'applique à <strong>tous les véhicules importés</strong> au Sénégal, au taux de 10 % (art. 440).</p>

<h2 id="timbres">Les droits de timbre liés au véhicule</h2>
<ul>
<li>Mise en circulation : 2 000 FCFA par cheval-vapeur, 1 000 FCFA pour le transport public (art. 524).</li>
<li>Visite technique : 2 000 FCFA (art. 524).</li>
<li>Renouvellement ou duplicata de carte grise, permis de conduire : 10 000 FCFA (art. 525).</li>
</ul>
""" + projet("<ul><li>Une <strong>taxe sur la pollution automobile</strong>.</li><li>L'<strong>exonération des véhicules électriques</strong>.</li></ul><p>Ni le taux de la taxe pollution, ni ses critères (âge, cylindrée, émissions), ni le périmètre de l'exonération ne sont publiés.</p>"),
faq=[
("Faut-il acheter une vignette pour sa voiture au Sénégal ?", "D'après le CGI, non pour un particulier : la taxe annuelle sur les véhicules est représentée par 1 000 FCFA par hectolitre inclus dans la taxe sur les carburants (art. 444 et 549). Les sociétés paient en plus une taxe spéciale sur leurs voitures particulières (art. 550)."),
("Combien paie une société pour une voiture de 7 CV ?", "100 000 FCFA par an au titre de la taxe spéciale sur les voitures particulières des personnes morales (art. 551)."),
("Les voitures électriques seront-elles exonérées ?", "C'est annoncé pour le nouveau CGI par le ministère des Finances. Le périmètre exact sera connu avec le texte."),
],
sources=[CGI("art. 439, 440, 444, 524, 525 et 549 à 555"), L2025, MEFP],
voir=["taxe-vehicules-de-societes-tvs", "alcool-tabac-taxes-specifiques-2025", "droits-de-timbre-passeport-permis-documents"],
),
]

NOUVELLES = [
dict(
slug="logements-sociaux-avantages-fiscaux-promoteurs", theme="immobilier-et-patrimoine",
court="Logements sociaux : le régime des promoteurs",
h1="Promoteurs de logements sociaux : IS divisé par deux, TVA suspendue, droits réduits",
title="Logements sociaux Sénégal : avantages fiscaux des promoteurs, IS -50 %, TVA suspendue (LFR 2026)",
desc="La loi de finances rectificative 2026 crée un régime dérogatoire pour les promoteurs de logements économiques agréés par l'État : réduction de 50 % de l'IS, suspension de TVA, droits d'enregistrement réduits de moitié sur les terrains.",
arts="LFR 2026, art. 32 ; CGI, art. 472", statut="ok",
essentiel="L'article 32 de la loi de finances rectificative pour 2026 institue un régime fiscal et douanier dérogatoire pour les promoteurs engagés dans un programme de construction de logements économiques agréé par l'État : réduction de 50 % de l'impôt sur les sociétés, suspension de la TVA sur les matériaux, études et travaux du programme, réduction de 50 % des droits d'enregistrement sur l'achat des terrains, exonération de droit de douane sur certains matériels. Il faut un agrément du ministre des Finances, et un arrêté doit fixer les logements éligibles.",
corps="""
<h2 id="avantages">Les avantages</h2>
<ul>
<li>Une réduction de <strong>50 % de l'impôt sur les sociétés</strong>.</li>
<li>Une <strong>suspension de la TVA</strong> sur les matériels et matériaux de construction, les études topographiques, les études et travaux de voiries et réseaux divers, les études d'urbanisme et d'architecture, et les études et travaux des équipements socio-collectifs (écoles, centres de santé) à la charge du promoteur ou de ses sous-traitants dans le cadre du programme.</li>
<li>Une réduction de <strong>50 % des droits d'enregistrement</strong> sur l'acquisition des terrains par le promoteur.</li>
<li>Une exonération du droit de douane sur les matériels importés destinés à séjourner à demeure dans les immeubles.</li>
<li>Une admission temporaire spéciale pour les engins non fixés à demeure, comme les bulldozers, élévateurs, grues et camions.</li>
</ul>
<p>Les importations de matériels produits localement sont exclues. La suspension de TVA devient une exonération définitive s'il est prouvé après coup que les biens et services ont été utilisés conformément à leur objet.</p>

<h2 id="conditions">Les conditions</h2>
<ul>
<li>Un programme de logements économiques agréé par l'État.</li>
<li>Un agrément délivré par le ministre chargé des Finances.</li>
<li>Un arrêté du ministre fixe les catégories de logements éligibles et les conditions. Nous ne l'avons pas trouvé à ce jour.</li>
</ul>

<h2 id="duree">Combien de temps</h2>
<p>Le régime s'applique à compter de l'entrée en vigueur de la loi. Il devient caduc à l'entrée en vigueur du prochain Code général des impôts et du prochain Code des douanes, si ces textes prévoient un régime propre aux programmes de logements économiques.</p>

<h2 id="acheteur">Pour l'acheteur</h2>
<p>Ce régime vise le promoteur. L'acheteur d'un logement social bénéficie déjà, dans le CGI, d'un droit d'enregistrement réduit à 1 % (art. 472). Voir la <a href="/fiches/droits-enregistrement-vente-immeuble/">fiche sur les droits d'enregistrement</a>.</p>

<h2 id="statut">Le statut du texte</h2>
""" + STATUT_LFR,
faq=[
("Le régime s'applique-t-il à tout promoteur immobilier ?", "Non : seulement aux promoteurs engagés dans un programme de logements économiques agréé par l'État, avec un agrément du ministre des Finances (LFR 2026, art. 32)."),
("La TVA est-elle supprimée sur les matériaux ?", "Elle est suspendue. La suspension devient une exonération définitive s'il est prouvé que les biens et services ont servi au programme."),
],
sources=[LFR26, SENEGO_LFR, CGI("art. 472")],
voir=["droits-enregistrement-vente-immeuble", "impot-sur-les-societes-imf-acomptes", "investissement-avantages-fiscaux"],
),

dict(
slug="marquage-fiscal-produits", theme="entreprises-et-tva",
court="Le marquage fiscal des produits",
h1="Marquage fiscal : les produits sans marque peuvent être saisis",
title="Marquage fiscal Sénégal : produits concernés, obligations, amende de 200 000 FCFA et saisie (LFR 2026)",
desc="La loi de finances rectificative 2026 institue un marquage fiscal des marchandises importées ou fabriquées localement : liste fixée par arrêté, états mensuels, amende de 200 000 FCFA, saisie des produits sans marque.",
arts="LFR 2026, art. 33 à 39", statut="ok",
essentiel="Les articles 33 à 39 de la loi de finances rectificative pour 2026 instituent un marquage fiscal des marchandises et produits de consommation importés ou fabriqués localement, et au besoin de ceux destinés à l'exportation. La liste des produits concernés est fixée par arrêté. Détenir ou vendre un produit soumis au marquage sans marque fiscale expose à une amende égale à sa valeur et à la saisie immédiate des produits et des moyens de transport.",
corps="""
<h2 id="quels-produits">Quels produits</h2>
<p>Les marchandises et produits de consommation importés ou fabriqués localement dont la liste est fixée par arrêté du ministre chargé des Finances (art. 33 et 34). Les produits destinés à l'exportation ou à la réexportation peuvent y être soumis en cas de besoin. Nous n'avons pas trouvé l'arrêté fixant la liste à ce jour.</p>

<h2 id="interdits">Ce qui est interdit</h2>
<ul>
<li>Détenir ou vendre des produits soumis au marquage qui ne portent pas de marque fiscale.</li>
<li>Fabriquer, détenir, vendre ou utiliser de fausses marques fiscales.</li>
<li>Tenter de copier ou de contrefaire le système de marquage.</li>
<li>Entraver les opérations de marquage ou le fonctionnement du système (art. 35).</li>
</ul>

<h2 id="obligations">Les obligations des fabricants et importateurs</h2>
<p>Avec leur déclaration mensuelle de taxe spécifique, ils déposent au service des impôts un état des unités : fabriquées, sorties d'usine, livrées et en stock avec leur marque pour les fabricants ; déclarées en douane, marquées, vendues, en stock et sous régime suspensif pour les importateurs. Les importateurs accomplissent aussi les formalités douanières fixées par le directeur général des Douanes (art. 36).</p>

<h2 id="sanctions">Les sanctions</h2>
<ul>
<li>Toute violation : amende de <strong>200 000 FCFA</strong>, sans préjudice des sanctions pénales, fiscales et douanières.</li>
<li>Détention ou vente sans marque : amende égale à <strong>la valeur des produits</strong>, saisie immédiate des produits et des moyens de transport.</li>
<li>Le contrevenant a 30 jours pour récupérer les produits saisis, en les faisant marquer à ses frais et en payant l'amende. Passé ce délai, ils sont confisqués et vendus aux enchères, ou détruits s'ils sont impropres à la consommation.</li>
<li>Le transporteur peut prouver sa bonne foi pour éviter la confiscation de son véhicule (art. 37).</li>
</ul>

<h2 id="controle">Qui contrôle</h2>
<p>Les agents des Douanes et les agents des Impôts et des Domaines ayant au moins le grade de contrôleur, aux frontières et à l'intérieur du territoire. Les services du Commerce poursuivent aussi les infractions dans leur domaine (art. 38).</p>

<h2 id="statut">Le statut du texte</h2>
""" + STATUT_LFR,
faq=[
("Un commerçant qui revend des produits sans marque est-il concerné ?", "Oui. La loi interdit de détenir ou de vendre des produits soumis au marquage sans marque fiscale, et sanctionne cette détention ou cette vente d'une amende égale à la valeur des produits (art. 35 et 37)."),
("Quels produits sont concernés ?", "Ceux d'une liste fixée par arrêté du ministre des Finances (art. 34). Tant que l'arrêté n'est pas publié, la liste n'est pas connue."),
],
sources=[LFR26, SENEGO_LFR],
voir=["alcool-tabac-taxes-specifiques-2025", "tva-a-l-importation-douane", "penalites-interets-de-retard"],
),
]
