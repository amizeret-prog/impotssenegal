# -*- coding: utf-8 -*-
"""Fiches : petites entreprises, entreprises et TVA, immobilier, contrôle et recours."""
from sources_def import LFR26, CGI, L2025, MEFP, TN, CI2025
DGCAF = ("Senegal7, 12 décembre 2026 : décret du 4 décembre 2026 portant création de la Direction générale des Domaines, du Cadastre et des Affaires foncières", "presse")
from fiches_a import projet

FICHES = [
# ------------------------------------------------------------------ PETITES ENTREPRISES
dict(
slug="contribution-globale-unique-cgu", theme="petites-entreprises-et-independants",
court="La contribution globale unique (CGU)",
h1="Contribution globale unique (CGU) : qui en relève, combien, quand payer",
title="CGU Sénégal : taux 2 % et 5 %, seuil 50 millions, minimum, échéances (CGI art. 134 à 147)",
desc="La contribution globale unique remplace six impôts pour les commerçants et prestataires personnes physiques jusqu'à 50 millions de FCFA de chiffre d'affaires. Taux, minimum, déclaration, paiement, option pour le réel.",
arts="CGI, art. 134 à 147", statut="ok",
essentiel="La CGU est un impôt unique pour les personnes physiques dont le chiffre d'affaires annuel ne dépasse pas 50 millions de FCFA (art. 135). Elle est de 2 % du chiffre d'affaires pour les commerçants et producteurs (minimum 25 000 FCFA) et de 5 % pour les prestataires de services (minimum 30 000 FCFA) (art. 141). On déclare avant le 1er mars et on paie en deux acomptes en mars et en mai, ou en une fois avant le 1er mars si l'impôt ne dépasse pas 100 000 FCFA.",
corps="""
<h2 id="ce-qu-elle-remplace">Ce qu'elle remplace</h2>
<p>Un seul paiement tient lieu d'impôt sur le revenu des bénéfices industriels et commerciaux, d'impôt minimum forfaitaire, de contribution économique locale, de TVA, de contribution forfaitaire à la charge des employeurs et de licence (art. 134). Les retenues à la source du chapitre IV, par exemple sur les salaires versés, restent dues.</p>

<h2 id="qui">Qui en relève</h2>
<ul>
<li>Les personnes physiques qui vendent des biens ou rendent des services, dont le chiffre d'affaires annuel toutes taxes comprises ne dépasse pas <strong>50 millions de FCFA</strong>, tous établissements confondus (art. 135).</li>
<li>Sont exclus les professions libérales (bénéfices non commerciaux), les associés des sociétés transparentes de l'article 51 et les activités de vente, lotissement, location ou gestion d'immeubles (art. 136).</li>
</ul>

<h2 id="combien">Combien</h2>
<div class="table-defile"><table>
<thead><tr><th>Activité</th><th>Taux sur le chiffre d'affaires</th><th>Minimum annuel</th></tr></thead>
<tbody><tr><td>Commerçants et producteurs</td><td>2 %</td><td>25 000 FCFA</td></tr><tr><td>Prestataires de services</td><td>5 %</td><td>30 000 FCFA</td></tr></tbody></table></div>
<p>La base est le chiffre d'affaires du 1er janvier au 31 décembre de l'année précédente. L'administration le fixe à partir de votre déclaration ; vous avez vingt jours pour l'accepter ou le contester, et le désaccord est porté devant une commission régionale (art. 139 et 143).</p>

<h2 id="quand">Quand déclarer et payer</h2>
<ul>
<li>Déclaration annuelle avant le <strong>1er mars</strong> : achats, stocks, chiffre d'affaires, loyers, véhicules, surface agricole (art. 147).</li>
<li>Paiement en deux acomptes égaux au tiers de l'impôt, dans les quinze premiers jours de <strong>mars</strong> et de <strong>mai</strong> (art. 144).</li>
<li>Si l'impôt ne dépasse pas 100 000 FCFA, paiement en une fois avant le 1er mars (art. 145).</li>
</ul>

<h2 id="sortir">Opter pour le réel ou en sortir</h2>
<p>Un contribuable de la CGU peut opter pour le régime du réel simplifié ou normal en le notifiant avant le 31 janvier ; l'option est totale et irrévocable (art. 138). À l'inverse, un contribuable du réel simplifié dont le chiffre d'affaires passe sous 50 millions ne revient à la CGU qu'après trois années consécutives sous ce seuil (art. 130).</p>

<h2 id="exemple">Exemple</h2>
<p>Ibrahima, couturier à Ziguinchor, réalise 4 millions de FCFA de chiffre d'affaires. Prestataire de services : 4 000 000 × 5 % = <strong>200 000 FCFA</strong>. L'impôt dépassant 100 000 FCFA, il paie deux acomptes de 66 667 FCFA environ en mars et en mai, puis le solde.</p>
<p>Faites votre calcul avec le <a href="/outils/calcul-cgu-contribution-globale-unique/">calculateur CGU</a>.</p>
""" + projet("<p>Le projet de nouveau CGI veut faire entrer davantage d'acteurs de l'informel dans l'impôt et faciliter le paiement par mobile money. La note du ministère ne dit pas si le régime de la CGU, son seuil ou ses taux changent. Voir la <a href=\"/fiches/secteur-informel-nouveau-cgi/\">fiche informel et nouveau CGI</a>.</p>"),
faq=[
("Quel est le seuil de la CGU ?", "50 millions de FCFA de chiffre d'affaires annuel toutes taxes comprises (CGI, art. 135)."),
("Un médecin ou un avocat peut-il relever de la CGU ?", "Non. Les personnes exerçant une profession non commerciale en sont exclues (art. 136)."),
("Quel est le minimum de CGU à payer ?", "25 000 FCFA par an pour un commerçant, 30 000 FCFA pour un prestataire de services (art. 141)."),
("Peut-on quitter la CGU ?", "Oui, en optant pour le réel avant le 31 janvier ; l'option est totale et irrévocable (art. 138)."),
],
sources=[CGI("art. 51, 130, 134 à 147"), MEFP],
voir=["regimes-imposition-entreprises-reel", "secteur-informel-nouveau-cgi", "tva-taux-declaration-facture-electronique"],
outil="calcul-cgu-contribution-globale-unique",
),

dict(
slug="regimes-imposition-entreprises-reel", theme="petites-entreprises-et-independants",
court="Choisir son régime d'imposition",
h1="CGU, réel simplifié, réel normal : quel régime d'imposition pour votre entreprise",
title="Régimes d'imposition Sénégal : CGU, réel simplifié, réel normal, seuils 50 et 100 millions",
desc="Quel régime pour une entreprise individuelle au Sénégal : CGU jusqu'à 50 millions, réel simplifié de 50 à 100 millions, réel normal au-delà. Seuils, options, déclaration d'existence en 20 jours.",
arts="CGI, art. 126 à 138 et 633", statut="ok",
essentiel="Pour une personne physique, le chiffre d'affaires toutes taxes comprises détermine le régime : CGU jusqu'à 50 millions de FCFA (art. 135), réel simplifié de 50 à 100 millions (art. 130), réel normal au-delà de 100 millions (art. 126). Les activités immobilières relèvent du réel normal sans condition de seuil. Toute nouvelle activité doit être déclarée dans les vingt jours (art. 633).",
corps="""
<h2 id="tableau">Les trois régimes</h2>
<div class="table-defile"><table>
<thead><tr><th>Chiffre d'affaires annuel TTC</th><th>Régime</th><th>Ce que cela implique</th></tr></thead>
<tbody>
<tr><td>Jusqu'à 50 millions</td><td>Contribution globale unique</td><td>Un impôt unique sur le chiffre d'affaires (2 % ou 5 %), sans TVA à collecter</td></tr>
<tr><td>De 50 à 100 millions</td><td>Réel simplifié</td><td>Bénéfice réel, comptabilité simplifiée, déclaration avant le 30 avril (art. 133)</td></tr>
<tr><td>Plus de 100 millions</td><td>Réel normal</td><td>Bénéfice réel, comptabilité complète, TVA</td></tr>
</tbody></table></div>
<ul>
<li>Les marchands de biens, lotisseurs et personnes qui vendent, louent ou gèrent des immeubles relèvent obligatoirement du réel normal, quel que soit leur chiffre d'affaires (art. 126).</li>
<li>Le retour à un régime inférieur n'intervient qu'après trois années consécutives sous le seuil (art. 126 et 130).</li>
<li>L'option pour un régime supérieur se notifie avant le 30 avril pour le réel (art. 127) et avant le 31 janvier depuis la CGU (art. 138).</li>
</ul>

<h2 id="societes">Le cas des sociétés</h2>
<p>Les sociétés par actions et les SARL relèvent de l'impôt sur les sociétés, au taux de 30 % (art. 4 et 36), quel que soit leur chiffre d'affaires. L'EURL dont l'associé unique est une personne physique n'y est pas soumise de plein droit. Voir la <a href="/fiches/impot-sur-les-societes-imf-acomptes/">fiche impôt sur les sociétés</a>.</p>

<h2 id="demarrer">Démarrer : la déclaration d'existence</h2>
<p>Toute personne qui commence une activité imposable souscrit une déclaration d'existence dans les <strong>vingt jours</strong> qui suivent (art. 633). Elle permet d'être immatriculé et de facturer avec un NINEA.</p>
""" + projet("<p>Le nouveau CGI annonce des démarches simplifiées et dématérialisées et le paiement par mobile money. Les seuils des régimes ne figurent pas dans la note du ministère : nous les vérifierons sur le texte.</p>"),
faq=[
("À partir de quel chiffre d'affaires passe-t-on au réel normal ?", "Au-delà de 100 millions de FCFA TTC pour une personne physique (CGI, art. 126)."),
("Combien de temps pour déclarer une nouvelle activité ?", "Vingt jours à compter du début de l'activité (art. 633)."),
],
sources=[CGI("art. 4, 36, 126, 127, 130, 133, 135, 138 et 633"), MEFP],
voir=["contribution-globale-unique-cgu", "impot-sur-les-societes-imf-acomptes", "tva-taux-declaration-facture-electronique"],
),

# ------------------------------------------------------------------ ENTREPRISES
dict(
slug="impot-sur-les-societes-imf-acomptes", theme="entreprises-et-tva",
court="IS, minimum forfaitaire et acomptes",
h1="Impôt sur les sociétés : taux de 30 %, impôt minimum forfaitaire et acomptes",
title="Impôt sur les sociétés Sénégal : 30 %, IMF 0,5 % avec minimum et plafond (LFR 2026), acomptes, solde 15 juin",
desc="L'impôt sur les sociétés au Sénégal : 30 % du bénéfice, impôt minimum forfaitaire de 0,5 % du chiffre d'affaires avec un minimum et un plafond selon la taille (LFR 2026), acomptes et solde, report des déficits sur trois exercices.",
arts="CGI, art. 16, 36, 39, 40 et 214", statut="ok",
essentiel="Le bénéfice des sociétés est imposé à 30 % (art. 36). Même en perte, la société paie un impôt minimum forfaitaire de 0,5 % du chiffre d'affaires hors taxes de l'année précédente, compris depuis la LFR 2026 entre un minimum et un plafond qui dépendent de sa taille (de 250 000 à 10 000 000 FCFA), dont les entreprises nouvelles hors grandes entreprises sont exonérées trois ans (art. 39 et 40). L'impôt se paie en deux acomptes d'un tiers, en février et au plus tard le 30 avril, puis le solde au plus tard le 15 juin (art. 214).",
corps="""
<h2 id="taux">Le taux et le bénéfice</h2>
<ul>
<li>Impôt sur les sociétés : <strong>30 %</strong> du bénéfice imposable ; la fraction inférieure à 1 000 FCFA est négligée (art. 36).</li>
<li>Un déficit s'impute sur les bénéfices des exercices suivants, jusqu'au troisième exercice qui suit, sauf la part correspondant aux amortissements comptabilisés en période déficitaire (art. 16).</li>
<li>Les comptes sont arrêtés au 31 décembre (art. 7).</li>
</ul>

<h2 id="imf">L'impôt minimum forfaitaire (IMF)</h2>
<ul>
<li><strong>0,5 %</strong> du chiffre d'affaires hors taxes de l'année précédente (art. 40).</li>
<li>Depuis la loi de finances rectificative pour 2026 (mise en vigueur par décret le 19 novembre 2026), le montant est encadré selon le service fiscal dont relève l'entreprise : entre <strong>1 000 000 et 10 000 000 FCFA</strong> pour les grandes entreprises, entre <strong>500 000 et 5 000 000 FCFA</strong> pour les moyennes entreprises, entre <strong>250 000 et 5 000 000 FCFA</strong> pour les autres services fiscaux (art. 40, réécrit par l'article 28 de la LFR 2026). Auparavant, l'IMF était seulement plafonné à 5 000 000 FCFA, sans minimum.</li>
<li>Les entreprises nouvelles qui ne relèvent pas du service des grandes entreprises en sont exonérées pendant trois ans (art. 39).</li>
</ul>

<h2 id="calendrier">Le calendrier de paiement (art. 214)</h2>
<div class="table-defile"><table>
<thead><tr><th>Échéance</th><th>Montant</th></tr></thead>
<tbody>
<tr><td>Dans les quinze premiers jours de février</td><td>Premier acompte : un tiers de l'impôt du dernier exercice</td></tr>
<tr><td>Au plus tard le 30 avril</td><td>Second acompte : un tiers</td></tr>
<tr><td>Au plus tard le 15 juin</td><td>Solde de l'impôt sur le résultat déclaré</td></tr>
</tbody></table></div>

<h2 id="dividendes">Les dividendes</h2>
<p>Les produits d'actions distribués par une société soumise à l'impôt sur les sociétés supportent une retenue de 10 % (art. 173 et 203).</p>

<h2 id="exemple">Exemple</h2>
<p>Une SARL réalise 40 millions de FCFA de bénéfice imposable : impôt de 12 millions. L'an prochain, elle versera deux acomptes de 4 millions (février et avril), puis le solde selon le résultat déclaré, au plus tard le 15 juin.</p>
""" + projet("<p>La note du ministère des Finances n'annonce pas de changement du taux de l'impôt sur les sociétés. Elle annonce des avantages pour les secteurs stratégiques et l'industrie pharmaceutique, un crédit d'impôt recherche et développement et un régime de recyclage d'actifs. Voir la <a href=\"/fiches/investissement-avantages-fiscaux/\">fiche investissement</a>.</p>"),
faq=[
("Quel est le taux de l'impôt sur les sociétés au Sénégal ?", "30 % du bénéfice imposable (CGI, art. 36)."),
("Une société en perte paie-t-elle un impôt ?", "Oui, l'impôt minimum forfaitaire : 0,5 % du chiffre d'affaires hors taxes de l'année précédente, avec depuis la LFR 2026 un minimum de 250 000 à 1 000 000 FCFA et un plafond de 5 000 000 ou 10 000 000 FCFA selon la taille de l'entreprise (art. 40), sauf exonération de trois ans pour les entreprises nouvelles hors grandes entreprises (art. 39)."),
("Quand payer le solde de l'impôt sur les sociétés ?", "Au plus tard le 15 juin (art. 214)."),
],
sources=[CGI("art. 7, 16, 36, 39, 40, 173, 203 et 214"), LFR26, MEFP],
voir=["tva-taux-declaration-facture-electronique", "investissement-avantages-fiscaux", "penalites-interets-de-retard"],
),

dict(
slug="tva-taux-declaration-facture-electronique", theme="entreprises-et-tva",
court="TVA : taux, déclaration, facture électronique",
h1="TVA au Sénégal : taux de 18 %, déclaration avant le 15, facture électronique et précompte annoncé",
title="TVA Sénégal 18 % : déclaration, remboursement, facture électronique, précompte nouveau CGI",
desc="La TVA au Sénégal : taux normal de 18 %, taux réduit de 10 % pour l'hébergement touristique agréé, déclaration et paiement avant le 15 du mois suivant, amende facture électronique, crédit de TVA, précompte annoncé.",
arts="CGI, art. 363, 369, 381, 390 à 393 et 667 ; projet de nouveau CGI", statut="ok",
essentiel="Le taux normal de la TVA est de 18 % ; un taux réduit de 10 % s'applique aux établissements d'hébergement touristique agréés (art. 369). La TVA est exigible le mois suivant l'opération et se reverse au plus tard le 15 (art. 363). Depuis la loi de finances pour 2025, un manquement à la facturation électronique est puni d'une amende de 25 % de la TVA facturée, plafonnée à 5 millions par facture (art. 667). Le nouveau CGI annonce un précompte de TVA.",
corps="""
<h2 id="taux">Les taux (art. 369)</h2>
<ul><li>Taux normal : <strong>18 %</strong>.</li><li>Taux réduit : <strong>10 %</strong> pour les établissements d'hébergement touristique agréés.</li><li>Les prestations numériques fournies au Sénégal relèvent aussi du taux de 18 %.</li></ul>
<p>Convertissez un prix hors taxes en prix TTC avec le <a href="/outils/calcul-tva-ht-ttc/">calculateur de TVA</a>.</p>

<h2 id="declaration">Déclaration et paiement</h2>
<ul>
<li>La TVA est exigible le mois qui suit le fait générateur, au plus tard le <strong>15</strong> de ce mois (art. 363).</li>
<li>La TVA d'un bien dont l'usage privé dépasse 80 % n'est pas déductible (art. 381).</li>
<li>Le droit à déduction non exercé peut être reporté, sans dépasser deux ans (art. 375 et 379).</li>
</ul>

<h2 id="credit">Le remboursement d'un crédit de TVA</h2>
<ul>
<li>La demande porte sur un crédit d'au moins <strong>500 000 FCFA</strong> (art. 390).</li>
<li>Elle se dépose par trimestre, dans un délai de deux ans ; les exportateurs réalisant au moins 80 % de leur chiffre d'affaires à l'export peuvent la déposer chaque mois (art. 391).</li>
<li>L'administration instruit en trente jours et rembourse dans les quinze jours suivant l'approbation (art. 393).</li>
</ul>

<h2 id="facture-electronique">La facture électronique</h2>
<p>Depuis la loi de finances pour 2025, le non-respect des obligations de facturation électronique est sanctionné d'une amende égale à <strong>25 % de la TVA facturée</strong>, plafonnée à <strong>5 000 000 FCFA par facture</strong> (art. 667, IV).</p>
""" + projet("<ul><li>Le nouveau CGI prévoit un <strong>précompte de TVA</strong>, c'est-à-dire une TVA retenue par le client ou l'intermédiaire avant reversement. Ses redevables et son taux ne sont pas publiés.</li><li>La TVA sur les aliments du bétail deviendrait neutre.</li><li>La signature électronique et la dématérialisation des actes de procédure seraient généralisées.</li></ul>") + """
""",
faq=[
("Quel est le taux de TVA au Sénégal ?", "18 %, avec un taux réduit de 10 % pour les établissements d'hébergement touristique agréés (CGI, art. 369)."),
("Quelle est la date limite de déclaration de la TVA ?", "Le 15 du mois qui suit celui de l'opération (art. 363)."),
("Quelle amende pour une facture électronique non conforme ?", "25 % de la TVA facturée, dans la limite de 5 millions de FCFA par facture (art. 667, IV)."),
],
sources=[CGI("art. 363, 369, 375, 379, 381, 390 à 393 et 667"), MEFP],
voir=["impot-sur-les-societes-imf-acomptes", "economie-numerique-plateformes-etrangeres", "penalites-interets-de-retard"],
outil="calcul-tva-ht-ttc",
),

dict(
slug="investissement-avantages-fiscaux", theme="entreprises-et-tva",
court="Investir : avantages fiscaux",
h1="Investir au Sénégal : crédit d'impôt, exonérations, et les nouveaux avantages annoncés",
title="Avantages fiscaux investissement Sénégal : crédit d'impôt 40 %, Code des investissements 2025, nouveau CGI",
desc="Crédit d'impôt pour investissement de 30 à 40 %, déduction pour les exportateurs, exonérations de CFCE, Code des investissements 2025, crédit d'impôt R&D annoncé : les avantages fiscaux pour investir au Sénégal.",
arts="CGI, art. 249 à 253 et 263 ; loi n° 2025-16 ; projet de nouveau CGI", statut="projet",
essentiel="Le CGI accorde un crédit d'impôt pour investissement de 40 % pour une entreprise nouvelle et 30 % pour une extension, limité à 50 % du bénéfice imposable, ou 70 % hors de Dakar (art. 252), pour des investissements d'au moins 100 millions, ou 15 millions pour certaines PME (art. 249 et 250). Le Code des investissements de 2025 a remplacé celui de 2004. Le nouveau CGI annonce un crédit d'impôt recherche et développement, des avantages pour la pharmacie et les secteurs stratégiques, et un régime de recyclage d'actifs.",
corps="""
<h2 id="credit-impot">Le crédit d'impôt pour investissement (art. 249 à 252)</h2>
<ul>
<li><strong>Taux</strong> : 40 % du montant de l'investissement pour une entreprise nouvelle, 30 % pour une extension (art. 252).</li>
<li><strong>Limite annuelle</strong> : 50 % du bénéfice imposable, portée à 70 % pour les investissements réalisés hors de la région de Dakar (art. 252).</li>
<li><strong>Seuil</strong> : investissement d'au moins 100 millions de FCFA (art. 249). Pour les PME (chiffre d'affaires inférieur à 250 millions, de 3 à 50 emplois permanents), le seuil d'extension est de 15 millions (art. 250).</li>
<li>Le programme se dépose avant le début des opérations ; l'administration répond en trois mois (art. 238).</li>
</ul>

<h2 id="exportateurs">Les exportateurs</h2>
<p>Une entreprise qui exporte au moins 80 % de sa production déduit 50 % de son bénéfice imposable (art. 253) et est exonérée de la contribution forfaitaire à la charge des employeurs (art. 263). Les investissements dans les énergies renouvelables ouvrent une déduction de 30 % du bénéfice (art. 253 bis). Le cumul des avantages est limité à 50 % du bénéfice imposable (art. 254).</p>

<h2 id="code-investissements">Le Code des investissements de 2025</h2>
<p>La loi n° 2025-16 du 27 septembre 2025 a remplacé le Code des investissements de 2004. Elle prévoit l'enregistrement des investissements à partir de 15 millions de FCFA, des durées d'avantages variables selon les régions, et deux régimes spécifiques, pour les investissements stratégiques et socialement responsables, qui permettent sous conditions de cumuler des avantages.</p>
""" + projet("<ul><li>Avantages pour les secteurs stratégiques et l'industrie pharmaceutique.</li><li>Crédit d'impôt pour la recherche et le développement.</li><li>Régime spécifique pour le recyclage d'actifs.</li><li>Incitations fiscales pour les dépenses de responsabilité sociétale en santé, éducation, eau et assainissement.</li><li>Selon Seneweb, un crédit d'impôt pour la formation des journalistes.</li></ul><p>Aucun taux ni plafond n'est encore publié.</p>") + """
""",
faq=[
("Quel est le taux du crédit d'impôt pour investissement ?", "40 % pour une entreprise nouvelle, 30 % pour une extension, dans la limite de 50 % du bénéfice imposable, 70 % hors de Dakar (CGI, art. 252)."),
("Le crédit d'impôt recherche existe-t-il déjà ?", "Non, il est annoncé pour le nouveau CGI par le ministère des Finances. Ses conditions ne sont pas publiées."),
],
sources=[CGI("art. 238, 249 à 254 et 263"), CI2025, MEFP],
voir=["impot-sur-les-societes-imf-acomptes", "salaires-moins-de-30-ans-contribution-forfaitaire", "nouveau-cgi-ce-qui-change-pour-vous"],
),

# ------------------------------------------------------------------ IMMOBILIER
dict(
slug="droits-enregistrement-vente-immeuble", theme="immobilier-et-patrimoine",
court="Acheter un bien : droits d'enregistrement",
h1="Achat d'un terrain ou d'une maison : droits d'enregistrement et délais",
title="Droits d'enregistrement Sénégal : vente immeuble 5 %, délais, publicité foncière (CGI art. 472)",
desc="Acheter un bien immobilier au Sénégal : droits d'enregistrement de 5 % du prix, 1 % pour les logements sociaux, délai de 10 jours pour l'acte notarié, publicité foncière. Les règles du CGI.",
arts="CGI, art. 464, 472, 536 et 537", statut="ok",
essentiel="La vente d'un immeuble supporte un droit d'enregistrement de 5 % (art. 472, II). Les ventes de logements sociaux sont taxées à 1 % (art. 472, V). Un acte notarié de vente d'immeuble s'enregistre dans les dix jours de sa date, une convention sous seing privé dans le mois (art. 464). La publicité foncière s'accomplit ensuite dans les deux mois (art. 536). Le nouveau CGI annonce la digitalisation de l'enregistrement.",
corps="""
<h2 id="taux">Les taux (art. 472)</h2>
<div class="table-defile"><table>
<thead><tr><th>Opération</th><th>Droit</th></tr></thead>
<tbody>
<tr><td>Vente d'immeuble, de fonds de commerce</td><td>5 %</td></tr>
<tr><td>Vente de meubles, échange d'immeubles</td><td>3 %</td></tr>
<tr><td>Vente de logement social</td><td>1 %</td></tr>
</tbody></table></div>
<p>Simulez les droits avec le <a href="/outils/calcul-droits-enregistrement-vente-immeuble/">calculateur</a>.</p>

<h2 id="delais">Les délais (art. 464)</h2>
<ul><li>Acte notarié portant mutation d'immeuble : dix jours à compter de sa date.</li><li>Convention de mutation sous seing privé : un mois.</li></ul>

<h2 id="publicite">La publicité foncière (art. 536 et 537)</h2>
<p>La formalité se fait dans les deux mois suivant l'enregistrement, un mois pour la formalité fusionnée. Depuis la loi de finances rectificative pour 2026, elle donne lieu à des droits fixes (30 000 FCFA par duplicata de titre, 20 000 FCFA par titre fusionné ou créé, 5 000 FCFA pour une autre inscription) et à un droit proportionnel de 0,80 % pour tous les actes de l'article 536. Lors de l'aliénation d'un immeuble immatriculé, d'une concession du droit de superficie par l'État ou d'un bail emphytéotique consenti par une collectivité publique, le bénéficiaire rembourse aussi les frais d'immatriculation, à 1 % de la valeur vénale, une seule fois pour un même immeuble (art. 537 modifié).</p>

<h2 id="plus-value">Le vendeur et la plus-value</h2>
<p>Le vendeur peut devoir une taxe sur la plus-value immobilière, payée lors de l'enregistrement : voir la <a href="/fiches/plus-value-immobiliere/">fiche plus-value</a>.</p>

<h2 id="exemple">Exemple</h2>
<p>Achat d'une maison à 40 000 000 FCFA : droit d'enregistrement de 5 %, soit <strong>2 000 000 FCFA</strong>, auxquels s'ajoutent les frais de publicité foncière et les honoraires du notaire.</p>
""" + projet("<p>Le nouveau CGI annonce la digitalisation de l'enregistrement, des mesures en faveur de la résidence principale et de la promotion immobilière, et l'élargissement de l'assiette au patrimoine foncier. Les taux ne sont pas publiés.</p>"),
faq=[
("Combien de droits d'enregistrement pour l'achat d'un terrain ?", "5 % du prix pour une vente d'immeuble (CGI, art. 472, II), hors frais de publicité foncière et de notaire."),
("Dans quel délai enregistrer l'acte de vente ?", "Dix jours pour un acte notarié, un mois pour une convention sous seing privé (art. 464)."),
],
sources=[CGI("art. 464, 472, 536 et 537"), LFR26, MEFP],
voir=["plus-value-immobiliere", "succession-donation-droits", "contribution-fonciere-impot-sur-les-proprietes"],
outil="calcul-droits-enregistrement-vente-immeuble",
),

dict(
slug="succession-donation-droits", theme="immobilier-et-patrimoine",
court="Succession et donation",
h1="Succession et donation au Sénégal : délais, abattement, taux",
title="Droits de succession et donation Sénégal : abattement 200 millions, délai 1 an, taux (CGI)",
desc="Hériter ou donner au Sénégal : déclaration de succession dans l'année du décès, abattement de 200 millions, droits de 2 % en ligne directe, 10 % pour les donations, exonération des petites successions mobilières.",
arts="CGI, art. 464, 466, 468 et 472", statut="ok",
essentiel="La déclaration de succession se dépose dans l'année du décès (art. 464). Un abattement de 200 millions de FCFA s'applique (art. 468) et les successions mobilières dont l'actif brut ne dépasse pas 1 million sont exonérées (art. 466). Les mutations entre époux et en ligne directe sont taxées à 2 %, les mutations par décès à 5 %, les donations entre vifs à 10 % (art. 472).",
corps="""
<h2 id="delai">Le délai</h2>
<p>Les héritiers déposent la déclaration de succession dans un délai d'<strong>un an</strong> à compter du jour du décès (art. 464).</p>

<h2 id="exonerations">Abattement et exonérations</h2>
<ul><li>Abattement de <strong>200 millions de FCFA</strong> sur la succession (art. 468).</li><li>Exonération des successions dont l'actif brut en meubles ne dépasse pas 1 000 000 FCFA (art. 466).</li></ul>

<h2 id="taux">Les taux (art. 472)</h2>
<div class="table-defile"><table>
<thead><tr><th>Mutation</th><th>Droit</th></tr></thead>
<tbody><tr><td>Entre époux et en ligne directe</td><td>2 %</td></tr><tr><td>Par décès (autres cas)</td><td>5 %</td></tr><tr><td>Donation entre vifs (cas général)</td><td>10 %</td></tr></tbody></table></div>
<p class="encart">L'article 472 distingue plusieurs catégories dont nous n'avons relevé que les taux principaux. Avant tout acte, faites confirmer le taux applicable à votre lien de parenté par le notaire ou le bureau de l'enregistrement.</p>
""" + projet("<p>La note du ministère des Finances ne mentionne pas de changement des droits de succession ou de donation. Le patrimoine foncier fait toutefois partie de l'élargissement de l'assiette annoncé.</p>"),
faq=[
("Dans quel délai déclarer une succession au Sénégal ?", "Un an à compter du décès (CGI, art. 464)."),
("Quel est l'abattement sur une succession ?", "200 millions de FCFA (art. 468)."),
],
sources=[CGI("art. 464, 466, 468 et 472"), MEFP],
voir=["droits-enregistrement-vente-immeuble", "contribution-fonciere-impot-sur-les-proprietes", "plus-value-immobiliere"],
),

dict(
slug="contribution-fonciere-impot-sur-les-proprietes", theme="immobilier-et-patrimoine",
court="Impôt foncier (CFPB et CFPNB)",
h1="Impôt foncier au Sénégal : contribution foncière des propriétés bâties et non bâties",
title="Impôt foncier Sénégal : CFPB 5 %, exonération résidence principale, constructions neuves (CGI)",
desc="Contribution foncière des propriétés bâties : 5 % de la valeur locative ; exonération de la résidence principale jusqu'à 1 500 000 FCFA de valeur locative ; constructions neuves exonérées ; terrains non bâtis.",
arts="CGI, art. 285, 287, 291, 294, 302, 307 et 314", statut="ok",
essentiel="La contribution foncière des propriétés bâties est de 5 % de la valeur locative (art. 294) ; celle des propriétés non bâties, de 5 % de la valeur vénale (art. 302). La résidence principale est exonérée lorsque sa valeur locative ne dépasse pas 1 500 000 FCFA (art. 285), et les constructions neuves jusqu'à la sixième année suivant leur achèvement, sauf usage industriel ou commercial (art. 287). Les déclarations se déposent au plus tard le 31 janvier (art. 314).",
corps="""
<h2 id="bati">Propriétés bâties</h2>
<ul>
<li>Taux : <strong>5 %</strong> de la valeur locative (art. 294). Pour les locaux industriels ou commerciaux, la valeur locative est fixée à 7 % du prix de revient (art. 291).</li>
<li>Exonération de la résidence principale dont la valeur locative ne dépasse pas <strong>1 500 000 FCFA</strong>, et de celle des pensionnés dont les revenus ne dépassent pas 1 800 000 FCFA (art. 285).</li>
<li>Constructions neuves exonérées jusqu'à la sixième année suivant l'achèvement, sauf usage industriel ou commercial (art. 287).</li>
<li>Les changements de consistance (agrandissement, démolition) se signalent dans les 90 jours (art. 297).</li>
</ul>

<h2 id="non-bati">Terrains non bâtis</h2>
<p>La contribution est de 5 % de la valeur vénale (art. 302). Une surtaxe de 1 %, 2 % ou 3 % selon la valeur et la localité frappe les terrains non bâtis ou insuffisamment bâtis (art. 307).</p>

<h2 id="calendrier">Le calendrier</h2>
<p>Les déclarations foncières se déposent au plus tard le <strong>31 janvier</strong> (art. 314). Les impôts locaux payés en retard supportent un intérêt de 10 % (art. 665).</p>
""" + projet("<ul><li>Renforcement de la fiscalité locale.</li><li>Élargissement de l'assiette au patrimoine foncier.</li><li>Mesures ciblées en faveur de la résidence principale et de la promotion immobilière.</li></ul><p>La création de la Direction générale des Domaines, du Cadastre et des Affaires foncières, décidée en décembre 2026, accompagne ce volet. Aucun taux nouveau n'est publié.</p>"),
faq=[
("Quel est le taux de l'impôt foncier au Sénégal ?", "5 % de la valeur locative pour les propriétés bâties (CGI, art. 294) et 5 % de la valeur vénale pour les terrains non bâtis (art. 302)."),
("Ma maison est-elle exonérée d'impôt foncier ?", "Votre résidence principale l'est si sa valeur locative ne dépasse pas 1 500 000 FCFA (art. 285). Une construction neuve est exonérée jusqu'à la sixième année suivant son achèvement, hors usage industriel ou commercial (art. 287)."),
],
sources=[CGI("art. 285, 287, 291, 294, 297, 302, 307, 314 et 665"), MEFP, DGCAF],
voir=["revenus-fonciers-loyers-cgf", "droits-enregistrement-vente-immeuble", "plus-value-immobiliere"],
),

dict(
slug="plus-value-immobiliere", theme="immobilier-et-patrimoine",
court="Plus-value immobilière",
h1="Vendre un bien : la taxe sur la plus-value immobilière",
title="Plus-value immobilière Sénégal : taux 15 % terrains, 10 % autres, frais forfaitaires 20 % (CGI)",
desc="Taxe sur la plus-value immobilière au Sénégal : 15 % pour les terrains non bâtis ou insuffisamment bâtis, 10 % dans les autres cas, frais d'acquisition forfaitaires de 20 %, payée à l'enregistrement.",
arts="CGI, art. 556 à 566", statut="ok",
essentiel="La plus-value réalisée sur la cession d'un immeuble est taxée à 15 % pour les terrains non bâtis ou insuffisamment bâtis et à 10 % dans les autres cas (art. 556). Le prix d'acquisition est majoré forfaitairement de 20 % pour frais (art. 557). La taxe est liquidée et payée lors de l'enregistrement de l'acte (art. 559).",
corps="""
<h2 id="taux">Les taux</h2>
<ul><li><strong>15 %</strong> sur les cessions de terrains non bâtis ou insuffisamment bâtis.</li><li><strong>10 %</strong> dans les autres cas (art. 556).</li></ul>

<h2 id="calcul">Le calcul</h2>
<p>La plus-value est la différence entre le prix de cession et le prix d'acquisition, ce dernier étant augmenté de frais d'acquisition forfaitaires de <strong>20 %</strong> (art. 557). La taxe se paie au moment de l'enregistrement de l'acte de vente (art. 559).</p>

<h2 id="sanctions">Les sanctions</h2>
<p>L'omission de l'origine de propriété dans l'acte est punie d'une amende de 25 % de la taxe exigible ; une valeur d'acquisition reconnue fausse entraîne une pénalité de 50 % (art. 566).</p>

<h2 id="exemple">Exemple</h2>
<p>Une maison achetée 20 000 000 FCFA est revendue 35 000 000 FCFA. Prix d'acquisition retenu : 20 000 000 + 20 % = 24 000 000. Plus-value : 11 000 000. Taxe à 10 % : <strong>1 100 000 FCFA</strong>. S'il s'agissait d'un terrain nu, la taxe serait de 15 %, soit 1 650 000 FCFA.</p>
<p class="encart">Les articles 556 à 566 contiennent des cas particuliers que nous n'avons pas encore relevés un par un. Faites confirmer votre calcul par le notaire avant la vente.</p>
""",
faq=[
("Quel est le taux de la taxe sur la plus-value immobilière ?", "15 % pour un terrain non bâti ou insuffisamment bâti, 10 % dans les autres cas (CGI, art. 556)."),
("Quand la taxe sur la plus-value est-elle payée ?", "Lors de l'enregistrement de l'acte de vente (art. 559)."),
],
sources=[CGI("art. 556 à 566")],
voir=["droits-enregistrement-vente-immeuble", "contribution-fonciere-impot-sur-les-proprietes", "succession-donation-droits"],
),

# ------------------------------------------------------------------ CONTRÔLE
dict(
slug="controle-fiscal-verification-delais", theme="controle-et-recours",
court="Contrôle fiscal : délais et droits",
h1="Contrôle fiscal au Sénégal : avis, durée de la vérification, délai de réponse, prescription",
title="Contrôle fiscal Sénégal : vérification 4 ou 12 mois, 30 jours pour répondre, reprise 4 ans (CGI)",
desc="Vous recevez un avis de vérification : délai de 5 jours, durée maximale de 4 ou 12 mois, 30 jours pour répondre à la notification, silence qui vaut acceptation, délai de reprise de 4 ans, conservation 10 ans.",
arts="CGI, art. 569, 586, 589, 592, 607 à 612, 627, 629 et 637", statut="ok",
essentiel="L'administration doit envoyer l'avis de vérification au moins cinq jours avant la première intervention (art. 586). La vérification sur place ne peut dépasser douze mois, et quatre mois pour une entreprise dont le chiffre d'affaires est inférieur à un milliard de FCFA (art. 589). Vous avez trente jours pour répondre à la notification de redressement : le silence vaut acceptation (art. 611). L'administration peut remonter quatre ans en arrière, dix en cas d'activité occulte (art. 627 et 629).",
corps="""
<h2 id="avant">Avant le contrôle</h2>
<ul><li>Avis de vérification envoyé au moins <strong>cinq jours</strong> avant la première intervention (art. 586).</li><li>Une demande écrite de renseignements appelle une réponse dans les <strong>vingt jours</strong> (art. 569).</li></ul>

<h2 id="duree">La durée de la vérification (art. 589)</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation</th><th>Durée maximale sur place</th></tr></thead>
<tbody><tr><td>Cas général</td><td>12 mois</td></tr><tr><td>Chiffre d'affaires inférieur à 1 milliard de FCFA HT</td><td>4 mois</td></tr><tr><td>Activité occulte</td><td>Prolongation de 6 mois</td></tr><tr><td>Examen de la situation fiscale personnelle</td><td>1 an</td></tr></tbody></table></div>
<p>Le contrôle sur place peut être suspendu trois mois au plus (art. 592).</p>

<h2 id="redressement">La notification de redressement</h2>
<ul>
<li>Vous disposez de <strong>trente jours</strong> pour présenter vos observations (art. 607 et 611).</li>
<li>Sans réponse dans ce délai, le redressement est réputé accepté (art. 611).</li>
<li>L'administration confirme ou abandonne dans les deux mois de votre réponse (art. 612).</li>
</ul>
<p>Calculez vos dates limites avec le <a href="/outils/calcul-delais-controle-et-recours/">calculateur de délais</a>.</p>

<h2 id="prescription">Jusqu'où l'administration peut remonter</h2>
<ul><li>Délai de reprise de <strong>quatre ans</strong> (art. 627).</li><li>Jusqu'à la dixième année en cas d'activité occulte (art. 629).</li><li>Les documents comptables se conservent <strong>dix ans</strong> (art. 637).</li></ul>
""" + projet("<p>Le nouveau CGI annonce la dématérialisation des actes de procédure et la signature électronique, et de nouvelles obligations de communication d'informations. Les délais de procédure ne figurent pas dans la note du ministère.</p>"),
faq=[
("Combien de temps pour répondre à une notification de redressement ?", "Trente jours ; sans réponse, le redressement est réputé accepté (CGI, art. 607 et 611)."),
("Combien de temps peut durer une vérification de comptabilité ?", "Douze mois au plus, quatre mois si le chiffre d'affaires est inférieur à un milliard de FCFA hors taxes (art. 589)."),
("Combien d'années le fisc peut-il contrôler ?", "Quatre ans, dix en cas d'activité occulte (art. 627 et 629)."),
],
sources=[CGI("art. 569, 586, 589, 592, 607, 611, 612, 627, 629 et 637"), MEFP],
voir=["penalites-interets-de-retard", "recours-reclamation-remise-gracieuse", "regimes-imposition-entreprises-reel"],
outil="calcul-delais-controle-et-recours",
),

dict(
slug="penalites-interets-de-retard", theme="controle-et-recours",
court="Pénalités et intérêts de retard",
h1="Pénalités fiscales et intérêts de retard : combien coûte un retard ou un oubli",
title="Pénalités fiscales Sénégal : intérêts de retard 5 % puis 0,5 % par mois, pénalités 25 %, 50 %, 100 %",
desc="Payer ses impôts en retard au Sénégal : intérêt de 5 % puis 0,5 % par mois, pénalités de 25 % à 100 % selon le manquement, doublement en cas de récidive. Les articles 665 et 671 du CGI.",
arts="CGI, art. 665, 667 et 671", statut="ok",
essentiel="Un impôt payé en retard supporte un intérêt de 5 %, augmenté de 0,5 % par mois ou fraction de mois supplémentaire (art. 665) ; 10 % pour les impôts locaux. S'y ajoute une pénalité de 25 % en cas de défaut de déclaration ou de paiement, de 50 % pour une retenue non reversée, une dissimulation ou la mauvaise foi, et de 100 % en cas de récidive ou d'activité non déclarée (art. 671).",
corps="""
<h2 id="interets">Les intérêts de retard (art. 665)</h2>
<ul><li><strong>5 %</strong> du solde impayé dès le retard.</li><li>Plus <strong>0,5 %</strong> par mois ou fraction de mois supplémentaire.</li><li><strong>10 %</strong> pour les impôts locaux émis par rôle ou payés sur déclaration.</li></ul>
<p>Le texte que nous avons lu ne mentionne pas de plafond.</p>

<h2 id="penalites">Les pénalités (art. 671)</h2>
<div class="table-defile"><table>
<thead><tr><th>Manquement</th><th>Pénalité</th></tr></thead>
<tbody><tr><td>Défaut de déclaration de la base d'imposition, défaut de paiement de tout ou partie de l'impôt</td><td>25 %</td></tr><tr><td>Retenue ou taxe collectée non reversée, dissimulation, abus de droit, manœuvres, mauvaise foi, taxation d'office</td><td>50 %</td></tr><tr><td>Récidive, activité non déclarée, manquements constatés par procès-verbal</td><td>100 %</td></tr></tbody></table></div>
<p>Pénalités et amendes sont doublées en cas de récidive. Des amendes fixes s'ajoutent pour certains manquements, par exemple 200 000 FCFA pour un défaut de production de document (art. 667).</p>

<h2 id="exemple">Exemple</h2>
<p>Un impôt de 1 000 000 FCFA payé avec quatre mois de retard : 5 % + 3 × 0,5 % = 6,5 % d'intérêts, soit 65 000 FCFA, auxquels s'ajoute la pénalité de 25 % (250 000 FCFA) si la déclaration n'a pas été déposée. Le mode de décompte exact des mois est à confirmer auprès de votre centre des services fiscaux.</p>
<p>Faites le calcul avec le <a href="/outils/calcul-interets-de-retard-impots/">calculateur</a>.</p>
""",
faq=[
("Quel est le taux des intérêts de retard en matière fiscale au Sénégal ?", "5 %, puis 0,5 % par mois ou fraction de mois supplémentaire ; 10 % pour les impôts locaux (CGI, art. 665)."),
("Quelle pénalité pour une retenue à la source non reversée ?", "50 % (art. 671, III)."),
],
sources=[CGI("art. 665, 667 et 671")],
voir=["controle-fiscal-verification-delais", "recours-reclamation-remise-gracieuse", "retenues-a-la-source-prestataires-loyers"],
outil="calcul-interets-de-retard-impots",
),

dict(
slug="recours-reclamation-remise-gracieuse", theme="controle-et-recours",
court="Recours et remise gracieuse",
h1="Contester un impôt ou demander une remise : recours hiérarchique, tribunal, remise gracieuse",
title="Recours fiscal Sénégal : recours hiérarchique 2 mois, silence 3 mois, tribunal, remise gracieuse (CGI)",
desc="Contester un impôt après contrôle : recours hiérarchique dans les 2 mois, réponse en 3 mois, puis tribunal dans les 2 mois. Demander une remise gracieuse en cas de difficulté : conditions et effort fiscal minimum.",
arts="CGI, art. 706 à 709 et 714", statut="ok",
essentiel="Après un contrôle, vous pouvez former un recours hiérarchique auprès du ministre des Finances ou de la DGID dans les deux mois de la notification du titre de perception (art. 707). Sans réponse dans les trois mois, la demande est rejetée (art. 708). Vous avez alors deux mois pour saisir le tribunal (art. 709). En cas de difficultés, une remise gracieuse peut être demandée si vous reconnaissez devoir l'impôt et faites un effort de paiement (art. 706).",
corps="""
<h2 id="hierarchique">Le recours hiérarchique (art. 707 et 708)</h2>
<ul>
<li><strong>Qui</strong> : le contribuable qui conteste un impôt établi après un contrôle.</li>
<li><strong>Auprès de qui</strong> : le ministre chargé des Finances ou le directeur général des impôts et des domaines.</li>
<li><strong>Délai</strong> : deux mois à compter de la notification du titre de perception.</li>
<li><strong>Contenu</strong> : uniquement des questions de droit, avec les pièces justificatives.</li>
<li><strong>Irrecevable</strong> si vous avez accepté les montants pendant la procédure ou déjà saisi le juge.</li>
<li>L'administration a trois mois pour répondre ; son silence vaut rejet.</li>
</ul>

<h2 id="tribunal">Le recours devant le tribunal (art. 709)</h2>
<p>Dans les deux mois qui suivent le rejet explicite ou l'expiration du délai de trois mois, vous pouvez saisir la juridiction compétente. Le sursis de paiement suppose en principe une garantie, par exemple le dépôt de 25 % des droits simples (art. 714).</p>

<h2 id="remise">La remise ou modération gracieuse (art. 706)</h2>
<ul>
<li>Pour le contribuable en situation économique ou financière difficile, qui reconnaît que l'impôt est dû.</li>
<li>Une demande par dette, adressée au ministre par l'intermédiaire du service, avec justificatifs.</li>
<li>Un effort fiscal préalable est obligatoire : par exemple 15 % d'une dette inférieure à 100 000 FCFA pour une personne physique (minimum 5 000 FCFA), 20 % d'une dette inférieure à 10 millions pour une société (minimum 500 000 FCFA), selon l'arrêté du 26 novembre 2018.</li>
<li>La demande ne suspend pas le recouvrement. Elle est exclue pour les impôts retenus ou collectés, en cas de fraude ou de récidive.</li>
</ul>
<p>Calculez vos dates limites avec le <a href="/outils/calcul-delais-controle-et-recours/">calculateur de délais</a>.</p>
""",
faq=[
("Dans quel délai faire un recours hiérarchique ?", "Deux mois à compter de la notification du titre de perception (CGI, art. 707)."),
("Que signifie le silence de l'administration ?", "Sans réponse dans les trois mois, le recours hiérarchique est rejeté ; vous avez alors deux mois pour saisir le tribunal (art. 708 et 709)."),
("Peut-on obtenir une remise d'impôt ?", "Oui, en cas de situation difficile, si l'impôt est reconnu dû et qu'un effort de paiement minimum est fait (art. 706). Les impôts retenus ou collectés en sont exclus."),
],
sources=[CGI("art. 706 à 709 et 714 ; arrêté n° 025903 du 26 novembre 2018")],
voir=["controle-fiscal-verification-delais", "penalites-interets-de-retard", "nouveau-cgi-quand-entre-en-vigueur"],
outil="calcul-delais-controle-et-recours",
),
]
