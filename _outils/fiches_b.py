# -*- coding: utf-8 -*-
"""Fiches : petites entreprises, entreprises et TVA, immobilier, contrôle et recours."""
from sources_def import LFR26, CGI, L2025, MEFP, TN, CI2025
CI2025B = ("Loi n° 2025-16 du 27 septembre 2025 portant Code des investissements : source secondaire unique (Deloitte Société d'Avocats), texte officiel non vérifié, en attente de vérification sur le Journal officiel", "presse")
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
arts="CGI, art. 134 à 148", statut="ok",
essentiel="La CGU est un impôt unique pour les personnes physiques dont le chiffre d'affaires annuel ne dépasse pas 50 millions de FCFA (art. 135). Elle est de 2 % du chiffre d'affaires pour les commerçants et producteurs (minimum 25 000 FCFA) et de 5 % pour les prestataires de services (minimum 30 000 FCFA) (art. 141). On déclare avant le 1er mars. L'impôt est établi par voie de rôle : deux acomptes, chacun égal au tiers de l'impôt, se versent dans les quinze premiers jours de mars et de mai, et le dernier tiers se paie ensuite sur avis d'imposition (art. 144). Si l'impôt ne dépasse pas 100 000 FCFA, il se paie en une fois avant le 1er mars (art. 145).",
corps="""
<h2 id="ce-qu-elle-remplace">Ce qu'elle remplace</h2>
<p>Un seul paiement tient lieu d'impôt sur le revenu assis sur les bénéfices industriels et commerciaux, d'impôt du minimum fiscal, de contribution économique locale, de TVA, de contribution forfaitaire à la charge des employeurs et de licence des débits de boissons (art. 134). L'impôt minimum forfaitaire, lui, ne frappe que les sociétés (art. 38). Les retenues à la source du chapitre IV, par exemple sur les salaires versés, restent dues.</p>
<p>Les retenues et précomptes que d'autres opèrent sur vos achats, vos importations ou votre chiffre d'affaires, par exemple la retenue de 5 % sur vos prestations, sont définitivement acquis au Trésor : ils ne s'imputent pas sur la CGU et ne sont pas remboursables (art. 137 et 200, 9).</p>

<h2 id="qui">Qui en relève</h2>
<ul>
<li>Les personnes physiques qui vendent des biens ou rendent des services, dont le chiffre d'affaires annuel toutes taxes comprises ne dépasse pas <strong>50 millions de FCFA</strong>, tous établissements confondus (art. 135).</li>
<li>Sont exclus les professions libérales (bénéfices non commerciaux), les associés des sociétés transparentes de l'article 51 et les activités de vente, lotissement, location ou gestion d'immeubles (art. 136).</li>
</ul>

<h2 id="combien">Combien</h2>
<div class="table-defile"><table>
<thead><tr><th>Activité</th><th>Taux sur le chiffre d'affaires</th><th>Minimum annuel</th></tr></thead>
<tbody><tr><td>Commerçants et producteurs</td><td>2 %</td><td>25 000 FCFA</td></tr><tr><td>Prestataires de services</td><td>5 %</td><td>30 000 FCFA</td></tr></tbody></table></div>
<p>La base est le chiffre d'affaires du 1er janvier au 31 décembre de l'année précédente. L'administration le fixe à partir de votre déclaration. Vous avez vingt jours à compter de la notification pour accepter le chiffre d'affaires proposé ou faire vos observations ; sans réponse, il est réputé accepté. En cas de désaccord, une commission régionale tranche (art. 139 et 143). Le chiffre arrêté ne peut ensuite être contesté que par la voie contentieuse, en prouvant son exagération (art. 140).</p>

<h2 id="quand">Quand déclarer et payer</h2>
<ul>
<li>Déclaration annuelle avant le <strong>1er mars</strong> : achats, stocks, chiffre d'affaires, loyers, véhicules, surface agricole (art. 147). À défaut de déclaration dans le délai, vous êtes taxé d'office (art. 148).</li>
<li>Tenue d'un registre récapitulé par année du détail des achats, appuyé des factures, et d'un livre journal des recettes professionnelles tenu au jour le jour (art. 147).</li>
<li>Impôt établi par voie de rôle. Deux acomptes, chacun égal au tiers de l'impôt, se versent spontanément dans les quinze premiers jours de <strong>mars</strong> et de <strong>mai</strong> ; le dernier tiers se paie à réception de l'avis d'imposition, le CGI ne fixant pas de date pour ce solde (art. 144).</li>
<li>Si l'impôt ne dépasse pas 100 000 FCFA, paiement en une fois avant le 1er mars (art. 145).</li>
</ul>

<h2 id="sortir">Opter pour le réel ou en sortir</h2>
<p>Un contribuable de la CGU peut opter pour le régime du réel simplifié ou normal en le notifiant au plus tard le 31 janvier de l'année d'imposition ; l'option est totale et irrévocable (art. 138). À l'inverse, un contribuable du réel simplifié dont le chiffre d'affaires passe sous 50 millions ne revient à la CGU qu'après trois années consécutives sous ce seuil (art. 130).</p>

<h2 id="exemple">Exemple</h2>
<p>Ibrahima, couturier à Ziguinchor, réalise 4 millions de FCFA de chiffre d'affaires. Il coud à façon les tissus apportés par ses clients : il est prestataire de services, donc 4 000 000 × 5 % = <strong>200 000 FCFA</strong>. L'impôt dépassant 100 000 FCFA, il paie deux acomptes de 66 667 FCFA environ en mars et en mai, puis le dernier tiers sur avis d'imposition.</p>
<p>S'il vendait des vêtements qu'il confectionne, il relèverait du taux de 2 % réservé aux commerçants et producteurs : 80 000 FCFA, payés en une fois avant le 1er mars (art. 141 et 145). Le classement dépend de la nature de l'activité réellement exercée ; en cas de doute, interrogez votre centre des services fiscaux.</p>
<p>Faites votre calcul avec le <a href="/outils/calcul-cgu-contribution-globale-unique/">calculateur CGU</a>.</p>
""" + projet("<p>Le projet de nouveau CGI veut faire entrer davantage d'acteurs de l'informel dans l'impôt et faciliter le paiement par mobile money. La note du ministère ne dit pas si le régime de la CGU, son seuil ou ses taux changent. Voir la <a href=\"/fiches/secteur-informel-nouveau-cgi/\">fiche informel et nouveau CGI</a>.</p>"),
faq=[
("Quel est le seuil de la CGU ?", "50 millions de FCFA de chiffre d'affaires annuel toutes taxes comprises (CGI, art. 135)."),
("Un médecin ou un avocat peut-il relever de la CGU ?", "Non. Les personnes exerçant une profession non commerciale en sont exclues (art. 136)."),
("Quel est le minimum de CGU à payer ?", "25 000 FCFA par an pour un commerçant, 30 000 FCFA pour un prestataire de services (art. 141)."),
("Peut-on quitter la CGU ?", "Oui, en optant pour le réel au plus tard le 31 janvier de l'année d'imposition ; l'option est totale et irrévocable (art. 138)."),
],
sources=[CGI("art. 38, 51, 130, 134 à 148 et 200"), MEFP],
voir=["regimes-imposition-entreprises-reel", "secteur-informel-nouveau-cgi", "tva-taux-declaration-facture-electronique"],
outil="calcul-cgu-contribution-globale-unique",
),

dict(
slug="regimes-imposition-entreprises-reel", theme="petites-entreprises-et-independants",
court="Choisir son régime d'imposition",
h1="CGU, réel simplifié, réel normal : quel régime d'imposition pour votre entreprise",
title="Régimes d'imposition Sénégal : CGU, réel simplifié, réel normal, seuils 50 et 100 millions",
desc="Quel régime pour une entreprise individuelle au Sénégal : CGU jusqu'à 50 millions, réel simplifié de 50 à 100 millions, réel normal au-delà. Seuils, options, déclaration d'existence en 20 jours.",
arts="CGI, art. 4, 126 à 138, 354 et 633", statut="ok",
essentiel="Pour une personne physique, le chiffre d'affaires toutes taxes comprises détermine le régime : CGU jusqu'à 50 millions de FCFA (art. 135), réel simplifié de 50 à 100 millions (art. 130), réel normal au-delà de 100 millions (art. 126). Les activités immobilières relèvent du réel normal sans condition de seuil. Un NINEA est exigé avant toute activité imposable et la déclaration d'existence se souscrit dans les vingt jours (art. 633).",
corps="""
<h2 id="tableau">Les trois régimes</h2>
<div class="table-defile"><table>
<thead><tr><th>Chiffre d'affaires annuel TTC</th><th>Régime</th><th>Ce que cela implique</th></tr></thead>
<tbody>
<tr><td>Jusqu'à 50 millions</td><td>Contribution globale unique</td><td>Un impôt unique sur le chiffre d'affaires (2 % ou 5 %), qui tient lieu de TVA (art. 134)</td></tr>
<tr><td>De 50 à 100 millions</td><td>Réel simplifié</td><td>Bénéfice réel, comptabilité simplifiée, déclaration avant le 30 avril (art. 133), TVA à collecter et à déclarer</td></tr>
<tr><td>Plus de 100 millions</td><td>Réel normal</td><td>Bénéfice réel, comptabilité complète, TVA</td></tr>
</tbody></table></div>
<p>La contribution globale unique est le seul régime qui tient lieu de TVA (art. 134). Hors CGU, toute personne qui exerce de manière indépendante une activité économique est assujettie à la TVA (art. 354).</p>
<ul>
<li>Les marchands de biens, lotisseurs et personnes qui vendent, louent ou gèrent des immeubles relèvent obligatoirement du réel normal, quel que soit leur chiffre d'affaires (art. 126).</li>
<li>Le retour à un régime inférieur n'intervient qu'après trois années consécutives sous le seuil (art. 126 et 130).</li>
<li>L'option pour le réel se notifie au plus tard le 31 janvier de l'année d'imposition depuis la CGU (art. 138) et avant le 30 avril depuis le réel simplifié vers le réel normal (art. 127).</li>
</ul>

<h2 id="societes">Le cas des sociétés</h2>
<p>Les sociétés par actions et les SARL relèvent de l'impôt sur les sociétés, au taux de 30 % (art. 4 et 36), quel que soit leur chiffre d'affaires. La SARL unipersonnelle (EURL) dont l'associé unique est une personne physique n'y est pas soumise de plein droit, mais elle peut y opter avant la fin du quatrième mois de l'exercice concerné ; l'option est définitive et irrévocable (art. 4, I et III). Voir la <a href="/fiches/impot-sur-les-societes-imf-acomptes/">fiche impôt sur les sociétés</a>.</p>

<h2 id="demarrer">Démarrer : la déclaration d'existence</h2>
<p>Tout contribuable doit disposer d'un NINEA valide avant d'exercer une activité soumise à une obligation de déclaration fiscale, même exonérée (art. 633, IV). La déclaration d'existence est ensuite souscrite dans les <strong>vingt jours</strong> qui suivent l'ouverture de l'établissement ou le début de l'exploitation (art. 633, I).</p>
""" + projet("<p>Le nouveau CGI annonce des démarches simplifiées et dématérialisées et le paiement par mobile money. Les seuils des régimes ne figurent pas dans la note du ministère : nous les vérifierons sur le texte.</p>"),
faq=[
("À partir de quel chiffre d'affaires passe-t-on au réel normal ?", "Au-delà de 100 millions de FCFA TTC pour une personne physique (CGI, art. 126)."),
("Combien de temps pour déclarer une nouvelle activité ?", "Vingt jours à compter de l'ouverture de l'établissement ou du début de l'exploitation, après avoir obtenu un NINEA (art. 633)."),
],
sources=[CGI("art. 4, 36, 126, 127, 130, 133, 134, 135, 138, 354 et 633"), MEFP],
voir=["contribution-globale-unique-cgu", "impot-sur-les-societes-imf-acomptes", "tva-taux-declaration-facture-electronique"],
),

# ------------------------------------------------------------------ ENTREPRISES
dict(
slug="impot-sur-les-societes-imf-acomptes", theme="entreprises-et-tva",
court="IS, minimum forfaitaire et acomptes",
h1="Impôt sur les sociétés : taux de 30 %, impôt minimum forfaitaire et acomptes",
title="Impôt sur les sociétés Sénégal : 30 %, IMF 0,5 % avec minimum et plafond (LFR 2026), acomptes, solde 15 juin",
desc="L'impôt sur les sociétés au Sénégal : 30 % du bénéfice, impôt minimum forfaitaire de 0,5 % du chiffre d'affaires avec un minimum et un plafond selon la taille (LFR 2026), acomptes et solde, report des déficits sur trois exercices.",
arts="CGI, art. 16, 36, 38, 39, 40 et 214 à 217", statut="ok",
essentiel="Le bénéfice des sociétés est imposé à 30 % (art. 36). L'impôt minimum forfaitaire est dû par les sociétés déficitaires et par celles dont le résultat fiscal ne produit pas un impôt sur les sociétés supérieur à son montant : 0,5 % du chiffre d'affaires hors taxes de l'année précédente, compris depuis la loi de finances rectificative pour 2026 entre un minimum et un plafond qui dépendent de la taille de l'entreprise (de 250 000 à 10 000 000 FCFA) (art. 38 et 40). Certaines sociétés en sont exonérées, par exemple les entreprises nouvelles hors grandes entreprises pendant trois ans (art. 39). L'impôt se paie en deux acomptes d'un tiers, en février et au plus tard le 30 avril, puis le solde au plus tard le 15 juin (art. 214). Le premier acompte ne peut être inférieur à l'impôt minimum forfaitaire et se confond avec lui (art. 215).",
corps="""
<h2 id="taux">Le taux et le bénéfice</h2>
<ul>
<li>Impôt sur les sociétés : <strong>30 %</strong> du bénéfice imposable ; la fraction inférieure à 1 000 FCFA est négligée (art. 36).</li>
<li>Un déficit s'impute sur les bénéfices des exercices suivants jusqu'au troisième exercice qui suit l'exercice déficitaire. La part du déficit qui correspond aux amortissements comptabilisés en période déficitaire (amortissements réputés différés) n'est pas soumise à cette limite de durée (art. 16 et 10).</li>
<li>Les comptes sont arrêtés au 31 décembre (art. 7).</li>
</ul>

<h2 id="imf">L'impôt minimum forfaitaire (IMF)</h2>
<ul>
<li>L'impôt minimum forfaitaire est dû par les sociétés déficitaires et par celles dont le résultat fiscal ne permet pas de générer un impôt sur les sociétés supérieur à son montant (art. 38).</li>
<li><strong>0,5 %</strong> du chiffre d'affaires hors taxes de l'année précédente (art. 40).</li>
<li>Depuis la loi de finances rectificative pour 2026 (mise en vigueur par décret le 19 novembre 2026), le montant est encadré selon le service fiscal dont relève l'entreprise : entre <strong>1 000 000 et 10 000 000 FCFA</strong> pour les grandes entreprises, entre <strong>500 000 et 5 000 000 FCFA</strong> pour les moyennes entreprises, entre <strong>250 000 et 5 000 000 FCFA</strong> pour les autres services fiscaux (art. 40, réécrit par l'article 28 de la LFR 2026). Auparavant, l'IMF était seulement plafonné à 5 000 000 FCFA, sans minimum.</li>
<li>Sont notamment exonérées : les entreprises ayant commencé leurs premières opérations l'année précédant l'imposition, les entreprises nouvelles hors service des grandes entreprises pendant trois ans à compter de leur création, les entreprises d'édition, d'impression ou de vente de publications périodiques, les entreprises ayant cessé toute activité avant le 1er janvier de l'année d'imposition, et les titulaires de permis de recherche minière ou pétrolière (art. 39).</li>
</ul>

<h2 id="calendrier">Le calendrier de paiement (art. 214)</h2>
<div class="table-defile"><table>
<thead><tr><th>Échéance</th><th>Montant</th></tr></thead>
<tbody>
<tr><td>Dans les quinze premiers jours de février</td><td>Premier acompte : un tiers de l'impôt du dernier exercice</td></tr>
<tr><td>Au plus tard le 30 avril</td><td>Second acompte : un tiers</td></tr>
<tr><td>Au plus tard le 15 juin</td><td>Solde de l'impôt sur le résultat déclaré</td></tr>
</tbody></table></div>
<p>Pour une société, le premier acompte de février ne peut être inférieur à l'impôt minimum forfaitaire et se confond avec lui à concurrence de son montant, sauf pour les sociétés exonérées de cet impôt. Le second acompte est égal au tiers de l'impôt de l'année précédente si le premier atteignait au moins l'impôt minimum forfaitaire (art. 215). Un duplicata de la quittance du premier acompte est annexé à la déclaration annuelle des résultats (art. 216).</p>

<h2 id="dividendes">Les dividendes</h2>
<p>Les produits d'actions distribués par une société soumise à l'impôt sur les sociétés supportent une retenue de 10 % (art. 173 et 203).</p>

<h2 id="exemple">Exemple</h2>
<p>Une SARL déclare en 2027 un bénéfice imposable de 40 millions de FCFA pour l'exercice 2026 : impôt de 12 millions, dont le solde (12 millions moins les acomptes versés en 2027) est payé au plus tard le 15 juin 2027. En 2028, ses deux acomptes seront chacun de 4 millions, en février et au plus tard le 30 avril, car ils se calculent sur l'impôt du dernier exercice déjà imposé (art. 214). Si elle estime que le premier acompte couvre déjà l'impôt final, elle peut se dispenser du second par une lettre datée et signée remise au comptable public au plus tard le 30 avril (art. 217).</p>
""" + projet("<p>La note du ministère des Finances n'annonce pas de changement du taux de l'impôt sur les sociétés. Elle annonce des avantages pour les secteurs stratégiques et l'industrie pharmaceutique, un crédit d'impôt recherche et développement et un régime de recyclage d'actifs. Voir la <a href=\"/fiches/investissement-avantages-fiscaux/\">fiche investissement</a>.</p>"),
faq=[
("Quel est le taux de l'impôt sur les sociétés au Sénégal ?", "30 % du bénéfice imposable (CGI, art. 36)."),
("Une société en perte paie-t-elle un impôt ?", "Oui, sauf exonération : l'impôt minimum forfaitaire est dû par les sociétés déficitaires et par celles dont l'impôt sur les sociétés calculé reste inférieur à son montant (art. 38). Il est de 0,5 % du chiffre d'affaires hors taxes de l'année précédente, avec, depuis la loi de finances rectificative pour 2026, un minimum de 250 000 à 1 000 000 FCFA et un plafond de 5 000 000 ou 10 000 000 FCFA selon la taille de l'entreprise (art. 40). Parmi les exonérations, les entreprises nouvelles hors grandes entreprises pendant trois ans (art. 39)."),
("Quand payer le solde de l'impôt sur les sociétés ?", "Au plus tard le 15 juin (art. 214)."),
],
sources=[CGI("art. 7, 10, 16, 36, 38, 39, 40, 173, 203 et 214 à 217"), LFR26, MEFP],
voir=["tva-taux-declaration-facture-electronique", "investissement-avantages-fiscaux", "penalites-interets-de-retard"],
),

dict(
slug="tva-taux-declaration-facture-electronique", theme="entreprises-et-tva",
court="TVA : taux, déclaration, facture électronique",
h1="TVA au Sénégal : taux de 18 %, déclaration avant le 15, facture électronique et précompte",
title="TVA Sénégal 18 % : déclaration, remboursement, facture électronique, précompte (CGI)",
desc="La TVA au Sénégal : taux normal de 18 %, taux réduit de 10 % pour l'hébergement touristique agréé, déclaration et paiement avant le 15 du mois suivant, amende facture électronique, crédit de TVA, précompte.",
arts="CGI, art. 134, 355 bis, 363, 369, 372, 381, 390 à 393, 447, 449 et 667 ; projet de nouveau CGI", statut="ok",
essentiel="Le taux normal de la TVA est de 18 % ; un taux réduit de 10 % s'applique aux établissements d'hébergement touristique agréés (art. 369). La TVA est exigible le mois suivant l'opération et se reverse au plus tard le 15 (art. 363) : chaque mois au réel normal, chaque trimestre au réel simplifié, et jamais par déclaration pour la CGU (art. 449 et 134). Depuis la loi de finances pour 2025, un manquement à la facturation électronique est puni d'une amende de 25 % de la TVA facturée, plafonnée à 5 millions par facture (art. 667) ; les modalités de l'obligation sont fixées par arrêté, à vérifier auprès de la DGID (art. 447). Le précompte de TVA existe déjà pour les contrats payés par l'État et d'autres redevables (art. 372).",
corps="""
<h2 id="taux">Les taux (art. 369)</h2>
<ul><li>Taux normal : <strong>18 %</strong>.</li><li>Taux réduit : <strong>10 %</strong> pour les établissements d'hébergement touristique agréés.</li><li>Les prestations de services numériques rendues à des clients au Sénégal par des fournisseurs étrangers relèvent aussi du taux de 18 %. La TVA est collectée par la plateforme intermédiaire ou par le fournisseur lui-même (art. 355 bis et 369). L'article 363, 4 prévoit pour ces opérations une déclaration en ligne au plus tard le 15 janvier, avril, juillet et octobre ; l'arrêté d'application du 8 novembre 2023 peut prévoir un rythme différent, à vérifier auprès de la DGID.</li></ul>
<p>Convertissez un prix hors taxes en prix TTC avec le <a href="/outils/calcul-tva-ht-ttc/">calculateur de TVA</a>.</p>

<h2 id="declaration">Déclaration et paiement</h2>
<ul>
<li>La TVA est exigible le mois qui suit le fait générateur, au plus tard le <strong>15</strong> de ce mois (art. 363). À l'importation, elle est exigible au fait générateur (art. 363, 2).</li>
<li>Les assujettis au réel normal déclarent et paient chaque mois, même s'ils n'ont réalisé aucune opération (art. 449, 1).</li>
<li>Ceux du réel simplifié déposent une déclaration trimestrielle, au plus tard le 15 avril, le 15 juillet, le 15 octobre et le 15 janvier (art. 449, 3).</li>
<li>Les contribuables à la CGU ne déclarent pas la TVA, comprise dans la contribution (art. 134).</li>
<li>La TVA d'un bien dont l'usage privé dépasse 80 % n'est pas déductible (art. 381).</li>
<li>Le droit à déduction non exercé peut être reporté, sans dépasser deux ans (art. 375 et 379).</li>
</ul>

<h2 id="credit">Le remboursement d'un crédit de TVA</h2>
<ul>
<li>La demande porte sur un crédit d'au moins <strong>500 000 FCFA</strong> (art. 390).</li>
<li>Elle se dépose par trimestre, dans un délai de deux ans ; les entreprises d'exportation (au moins 80 % du chiffre d'affaires à l'export) et celles qui exécutent des marchés publics financés sur aides ou prêts extérieurs peuvent déposer leur demande dès le mois suivant celui où le crédit a été constaté (art. 391, 2).</li>
<li>L'administration instruit en trente jours et rembourse dans les quinze jours suivant l'approbation (art. 393).</li>
</ul>

<h2 id="facture-electronique">La facture électronique</h2>
<p>Depuis la loi de finances pour 2025, les assujettis doivent émettre, transmettre et recevoir leurs factures sous forme électronique, par une plateforme de l'administration ; les conditions et modalités sont fixées par arrêté du ministre des Finances (art. 447, II). Tout manquement est puni d'une amende égale à <strong>25 % de la TVA facturée ou qui aurait dû être facturée</strong>, plafonnée à <strong>5 000 000 FCFA par facture</strong> (art. 667, IV).</p>
<p>Nous n'avons pas relevé l'arrêté d'application ni le calendrier de mise en œuvre : vérifiez auprès de la DGID la date à partir de laquelle l'obligation s'applique à votre entreprise.</p>

<h2 id="precompte">Le précompte de TVA (art. 372)</h2>
<p>Le précompte existe déjà. Lorsque le client est l'État, une collectivité publique, un établissement public, une société nationale ou un autre redevable énuméré par l'article 372, c'est lui qui retient l'intégralité de la TVA facturée et la reverse. Les entreprises de bâtiment et de travaux publics du service des grandes entreprises, les producteurs ou importateurs de ciment et les distributeurs de produits pétroliers (pour le transport) sont aussi concernés. Voir la <a href="/fiches/quitus-fiscal-marches-publics-precompte-tva/">fiche quitus fiscal et précompte</a>.</p>
""" + projet("<ul><li>Selon la note du ministère des Finances, le projet de nouveau CGI ferait du <strong>précompte de TVA</strong> l'un de ses mécanismes de collecte, c'est-à-dire une TVA retenue par le client ou l'intermédiaire avant reversement. Son futur champ n'est pas publié.</li><li>La TVA sur les aliments du bétail deviendrait neutre.</li><li>La signature électronique et la dématérialisation des actes de procédure seraient généralisées.</li></ul>") + """
""",
faq=[
("Quel est le taux de TVA au Sénégal ?", "18 %, avec un taux réduit de 10 % pour les établissements d'hébergement touristique agréés (CGI, art. 369)."),
("Quelle est la date limite de déclaration de la TVA ?", "Le 15 du mois qui suit celui de l'opération au réel normal ; au réel simplifié, la déclaration est trimestrielle (15 avril, juillet, octobre et janvier) ; la CGU ne donne pas lieu à déclaration de TVA (art. 363, 449 et 134)."),
("Quelle amende pour une facture électronique non conforme ?", "25 % de la TVA facturée ou qui aurait dû être facturée, dans la limite de 5 millions de FCFA par facture (art. 667, IV). Les modalités de l'obligation sont fixées par arrêté : vérifiez auprès de la DGID la date d'application à votre entreprise (art. 447, II)."),
],
sources=[CGI("art. 134, 355 bis, 363, 369, 372, 375, 379, 381, 390 à 393, 447, 449 et 667"), MEFP],
voir=["impot-sur-les-societes-imf-acomptes", "economie-numerique-plateformes-etrangeres", "quitus-fiscal-marches-publics-precompte-tva", "penalites-interets-de-retard"],
outil="calcul-tva-ht-ttc",
),

dict(
slug="investissement-avantages-fiscaux", theme="entreprises-et-tva",
court="Investir : avantages fiscaux",
h1="Investir au Sénégal : crédit d'impôt, exonérations, et les nouveaux avantages annoncés",
title="Avantages fiscaux investissement Sénégal : crédit d'impôt 40 %, exportateurs, nouveau CGI (projet)",
desc="Crédit d'impôt pour investissement de 30 à 40 %, déduction pour les exportateurs, exonérations de CFCE, Code des investissements (loi 2025-16, à vérifier), crédit d'impôt R&D annoncé : les avantages fiscaux pour investir au Sénégal.",
arts="CGI, art. 249 à 253 et 263 ; loi n° 2025-16 ; projet de nouveau CGI", statut="projet",
essentiel="Le CGI accorde un crédit d'impôt pour investissement de 40 % pour une entreprise nouvelle et 30 % pour une extension, limité à 50 % du bénéfice imposable, ou 70 % hors de Dakar (art. 252), pour des investissements d'au moins 100 millions, ou 15 millions pour l'extension de certaines PME (art. 249 et 250). Un nouveau Code des investissements (loi n° 2025-16) aurait remplacé celui de 2004, selon une source secondaire ; son texte n'a pas encore été vérifié. Le projet de nouveau CGI annonce un crédit d'impôt recherche et développement, des avantages pour la pharmacie et les secteurs stratégiques, et un régime de recyclage d'actifs.",
corps="""
<h2 id="credit-impot">Le crédit d'impôt pour investissement (art. 249 à 252)</h2>
<ul>
<li><strong>Taux</strong> : 40 % du montant de l'investissement pour une entreprise nouvelle, 30 % pour une extension (art. 252).</li>
<li><strong>Limite annuelle</strong> : 50 % du bénéfice imposable, portée à 70 % pour les investissements réalisés hors de la région de Dakar (art. 252).</li>
<li><strong>Seuil</strong> : investissement d'au moins 100 millions de FCFA (art. 249).</li>
<li><strong>Investissements éligibles</strong> : création ou extension d'établissements dans les secteurs de l'article 250 (agriculture, pêche, élevage, industrie manufacturière, transformation, tourisme, éducation, santé, téléservices, transports, infrastructures, etc.), sous forme de terrains professionnels, de biens mobiliers ou matériels neufs ou de biens immatériels. Les opérations minières et pétrolières et les reventes en l'état sont exclues (art. 250).</li>
<li><strong>Extension</strong> : tout programme d'une entreprise existante qui accroît d'au moins 50 % la capacité de production ou la valeur des immobilisations, ou qui porte sur au moins 100 millions de matériels de production. Ce montant est ramené à 15 millions pour les PME (chiffre d'affaires inférieur à 250 millions, 3 à 50 emplois permanents, engagement de tenir une comptabilité SYSCOHADA) dans le secteur primaire et l'agro-industrie, la santé, l'éducation, la formation, la maintenance industrielle et les téléservices (art. 250).</li>
<li><strong>Imputation</strong> : le crédit s'étale sur cinq exercices à compter de l'année suivant la clôture du programme, dix au-delà de 250 milliards d'investissement ; le reliquat non imputé est perdu (art. 252).</li>
<li><strong>Démarche</strong> : l'entreprise fait valoir son droit, sur justifications, dans l'année qui suit la réalisation du programme d'investissement (art. 251). La procédure d'agrément préalable de l'article 238 (dépôt avant le début des opérations, silence de trois mois valant admission) concerne la réduction d'impôt des personnes physiques qui réinvestissent leurs bénéfices (art. 232 et 239), non ce crédit.</li>
<li><strong>Contribution forfaitaire</strong> : les entreprises éligibles au crédit d'impôt sont exonérées de la contribution forfaitaire à la charge des employeurs pendant cinq ans, prolongés jusqu'à huit ans au-delà de 200 emplois créés (création) ou de 100 emplois additionnels (extension), ou si au moins 90 % des emplois sont hors de la région de Dakar. Une exonération de trois ans, non cumulable, vise les entreprises créant au moins 50 emplois nouveaux stables en CDI (art. 263, 2 et 3).</li>
</ul>

<h2 id="exportateurs">Les exportateurs</h2>
<p>Les entreprises industrielles, agricoles et de téléservices qui exportent au moins 80 % de leur production déduisent 50 % de leur bénéfice imposable, à condition de justifier l'exportation effective et le rapatriement des devises. Les exportations indirectes ne comptent pas et les entreprises minières et pétrolières sont exclues (art. 253). Ces entreprises sont exonérées de la contribution forfaitaire à la charge des employeurs (art. 263, 2, a) et de la contribution économique locale, sur justification des exportations (art. 324).</p>
<p>Les entreprises qui fabriquent localement et exclusivement des biens destinés à la production d'énergies renouvelables (liste fixée par arrêté), ou qui produisent de telles énergies, déduisent 30 % de leur bénéfice imposable pour le calcul de l'impôt sur les sociétés, à condition que la totalité de leur chiffre d'affaires provienne de ces activités (art. 253 bis). Le cumul des avantages des articles 229, 232, 241, 249 et 253 est limité à 50 % du bénéfice imposable (art. 254).</p>

<h2 id="autres-avantages">Les autres avantages des personnes physiques</h2>
<p>Les entrepreneurs individuels (bénéfices industriels et commerciaux, non commerciaux ou agricoles) qui réinvestissent leurs bénéfices au Sénégal peuvent, sur programme agréé, déduire de leur bénéfice la moitié des investissements, dans la limite de 50 % du bénéfice, pendant huit ans (art. 232, 238 et 239). Les investissements dans des installations solaires ou éoliennes ouvrent une réduction d'impôt de 30 % des sommes payées, limitée à 25 % de l'impôt de l'année (art. 241 à 243).</p>

<h2 id="code-investissements">Le Code des investissements de 2025</h2>
<p>Selon Deloitte Société d'Avocats (source secondaire, texte officiel non vérifié par nos soins), la loi n° 2025-16 du 27 septembre 2025 portant Code des investissements aurait remplacé le Code de 2004. Elle prévoirait l'enregistrement des investissements à partir de 15 millions de FCFA, des durées d'avantages variables selon les régions et deux régimes spécifiques, pour les investissements stratégiques et socialement responsables. Ces points sont en attente de vérification sur le Journal officiel. L'articulation de ce code avec les avantages du CGI (cumul ou substitution) n'est pas établie.</p>
""" + projet("<ul><li>Avantages pour les secteurs stratégiques et l'industrie pharmaceutique.</li><li>Crédit d'impôt pour la recherche et le développement.</li><li>Régime spécifique pour le recyclage d'actifs.</li><li>Incitations fiscales pour les dépenses de responsabilité sociétale en santé, éducation, eau et assainissement.</li><li>Selon Seneweb, un crédit d'impôt pour la formation des journalistes.</li></ul><p>Aucun taux ni plafond n'est encore publié.</p>") + """
""",
faq=[
("Quel est le taux du crédit d'impôt pour investissement ?", "40 % pour une entreprise nouvelle, 30 % pour une extension, dans la limite de 50 % du bénéfice imposable, 70 % hors de Dakar (CGI, art. 252)."),
("Le crédit d'impôt recherche existe-t-il déjà ?", "Non, il est annoncé pour le nouveau CGI par le ministère des Finances. Ses conditions ne sont pas publiées."),
],
sources=[CGI("art. 232, 238, 239, 241 à 243, 249 à 254, 263 et 324"), CI2025B, MEFP],
voir=["impot-sur-les-societes-imf-acomptes", "salaires-moins-de-30-ans-contribution-forfaitaire", "nouveau-cgi-ce-qui-change-pour-vous"],
),

# ------------------------------------------------------------------ IMMOBILIER
dict(
slug="droits-enregistrement-vente-immeuble", theme="immobilier-et-patrimoine",
court="Acheter un bien : droits d'enregistrement",
h1="Achat d'un terrain ou d'une maison : droits d'enregistrement et délais",
title="Droits d'enregistrement Sénégal : vente immeuble 5 %, délais, publicité foncière (CGI art. 472)",
desc="Acheter un bien immobilier au Sénégal : droits d'enregistrement de 5 % du prix, 1 % pour les logements sociaux vendus par un promoteur agréé, délai de 10 jours pour l'acte notarié, publicité foncière. Les règles du CGI.",
arts="CGI, art. 464, 468, 472, 536 et 537", statut="ok",
essentiel="La vente d'un immeuble supporte un droit d'enregistrement de 5 % (art. 472, II). Le taux de 1 % est réservé aux ventes de logements par des promoteurs agréés pour l'habitat social (art. 472, V) ; certains terrains domaniaux et immeubles situés hors du Sénégal relèvent de taux réduits. Un acte notarié de vente d'immeuble s'enregistre dans les dix jours de sa date, une convention sous seing privé dans le mois (art. 464). La publicité foncière s'accomplit ensuite dans les deux mois (art. 536). Le nouveau CGI annonce la digitalisation de l'enregistrement.",
corps="""
<h2 id="taux">Les taux (art. 472)</h2>
<div class="table-defile"><table>
<thead><tr><th>Opération</th><th>Droit</th></tr></thead>
<tbody>
<tr><td>Vente d'immeuble, de fonds de commerce</td><td>5 %</td></tr>
<tr><td>Vente de meubles, échange d'immeubles</td><td>3 %</td></tr>
<tr><td>Cession d'un terrain domanial à usage d'habitation (art. 472, III, 4)</td><td>3 %</td></tr>
<tr><td>Acte translatif portant sur un immeuble situé hors du Sénégal, sous réserve des conventions internationales (art. 472, IV, 3)</td><td>2 %</td></tr>
<tr><td>Vente de logement social par un promoteur agréé (art. 472, V, 1)</td><td>1 %</td></tr>
</tbody></table></div>
<p>Le taux de 1 % s'applique aux ventes de logements réalisées par des personnes qui se consacrent, avec l'agrément et sous le contrôle de l'État, au développement de l'habitat social. Le décret n° 2016-448 du 14 avril 2016 précise les conditions : acquéreur primo-accédant dont le revenu net mensuel est inférieur à 450 000 FCFA, prix de vente TTC au comptant au plus égal à 20 millions de FCFA, surfaces plafonnées. Une vente entre particuliers d'un logement modeste reste taxée à 5 %.</p>
<p>Le droit se calcule sur le prix exprimé, augmenté des charges en capital et des indemnités stipulées au profit du vendeur. Cette valeur ne peut être inférieure à la valeur d'acquisition réévaluée augmentée des dépenses d'amélioration (art. 468, 1) : un prix minoré peut donc être corrigé.</p>
<p>Simulez les droits avec le <a href="/outils/calcul-droits-enregistrement-vente-immeuble/">calculateur</a>.</p>

<h2 id="delais">Les délais (art. 464)</h2>
<ul><li>Acte notarié portant mutation d'immeuble : dix jours à compter de sa date.</li><li>Convention de mutation sous seing privé : un mois.</li></ul>

<h2 id="publicite">La publicité foncière (art. 536 et 537)</h2>
<p>La formalité se fait dans les deux mois suivant l'enregistrement, un mois pour la formalité fusionnée. Depuis la loi de finances rectificative pour 2026, elle donne lieu à des droits fixes (30 000 FCFA par duplicata de titre, 20 000 FCFA par titre fusionné ou créé, 5 000 FCFA pour une autre inscription) et à un droit proportionnel de 0,80 % pour tous les actes de l'article 536. Lors de l'aliénation d'un immeuble immatriculé, d'une concession du droit de superficie par l'État ou d'un bail emphytéotique consenti par une collectivité publique, le bénéficiaire rembourse aussi les frais d'immatriculation, à 1 % de la valeur vénale, une seule fois pour un même immeuble (art. 537 modifié).</p>

<h2 id="plus-value">Le vendeur et la plus-value</h2>
<p>Le vendeur peut devoir une taxe sur la plus-value immobilière, payée lors de l'enregistrement : voir la <a href="/fiches/plus-value-immobiliere/">fiche plus-value</a>.</p>

<h2 id="exemple">Exemple</h2>
<p>Achat d'une maison à 40 000 000 FCFA entre particuliers, sans charges ni indemnités : droit d'enregistrement de 5 %, soit <strong>2 000 000 FCFA</strong>, auxquels s'ajoutent les frais de publicité foncière et les honoraires du notaire.</p>
""" + projet("<p>Le nouveau CGI annonce la digitalisation de l'enregistrement, des mesures en faveur de la résidence principale et de la promotion immobilière, et l'élargissement de l'assiette au patrimoine foncier. Les taux ne sont pas publiés.</p>"),
faq=[
("Combien de droits d'enregistrement pour l'achat d'un terrain ?", "5 % du prix pour une vente d'immeuble entre particuliers ou par une société (CGI, art. 472, II). Le taux est de 3 % pour un terrain domanial cédé à usage d'habitation (art. 472, III, 4) et de 1 % pour un logement social vendu par un promoteur agréé (art. 472, V). Frais de publicité foncière et de notaire en plus."),
("Dans quel délai enregistrer l'acte de vente ?", "Dix jours pour un acte notarié, un mois pour une convention sous seing privé (art. 464)."),
],
sources=[CGI("art. 464, 468, 472, 536 et 537"), LFR26, MEFP],
voir=["plus-value-immobiliere", "succession-donation-droits", "contribution-fonciere-impot-sur-les-proprietes"],
outil="calcul-droits-enregistrement-vente-immeuble",
),

dict(
slug="succession-donation-droits", theme="immobilier-et-patrimoine",
court="Succession et donation",
h1="Succession et donation au Sénégal : délais, abattement, taux",
title="Droits de succession et donation Sénégal : abattement 200 millions, délai 1 an, taux (CGI)",
desc="Hériter ou donner au Sénégal : déclaration de succession dans l'année du décès, abattement de 200 millions sur l'actif net, droits de 2 % en ligne directe, 10 % pour les donations, exonération des petites successions composées de meubles.",
arts="CGI, art. 464, 466, 468, 471 et 472", statut="ok",
essentiel="La déclaration de succession se dépose dans l'année du décès ou de l'envoi en possession provisoire (art. 464). Un abattement de 200 millions de FCFA s'applique sur l'actif successoral net (art. 468) et les successions composées uniquement de biens meubles, dont l'actif brut ne dépasse pas 1 million, sont exonérées (art. 466). Les mutations entre époux et en ligne directe sont taxées à 2 %, les mutations par décès à 5 %, les donations entre vifs à 10 % (art. 472).",
corps="""
<h2 id="delai">Le délai</h2>
<p>Les héritiers déposent la déclaration de succession dans un délai d'<strong>un an</strong> à compter du jour du décès ou de l'envoi en possession provisoire (art. 464, I, D). Le délai court de la prise de possession pour certaines successions, par exemple celle d'un militaire ou d'un agent civil décédé en service hors du Sénégal.</p>

<h2 id="exonerations">Abattement et exonérations</h2>
<ul><li>Abattement de <strong>200 millions de FCFA</strong> sur l'actif successoral net, c'est-à-dire après déduction des dettes du défunt justifiées (art. 468, 19).</li><li>Pour les donations entre époux et en ligne directe, l'actif transmis est réduit de 50 % (art. 468, 19).</li><li>Sous engagement de conservation ou de poursuite de l'exploitation, ne sont pas retenus dans l'actif les immeubles agricoles maintenus en indivision cinq ans, les biens d'une entreprise poursuivie trois ans et les parts du dirigeant qui détenait plus de 50 % du capital (art. 468, 19, b à d).</li><li>Exonération des successions dont l'actif brut n'excède pas 1 000 000 FCFA et se compose uniquement de biens meubles autres que les fonds de commerce (art. 466, 18).</li><li>Une déclaration qui ne donne lieu à aucun droit proportionnel, ou à moins de 10 000 FCFA, supporte un droit fixe de 10 000 FCFA (art. 471, II, 2).</li></ul>

<h2 id="taux">Les taux (art. 472)</h2>
<div class="table-defile"><table>
<thead><tr><th>Mutation</th><th>Droit</th></tr></thead>
<tbody><tr><td>Entre époux et en ligne directe</td><td>2 %</td></tr><tr><td>Par décès (autres cas)</td><td>5 %</td></tr><tr><td>Donation entre vifs (cas général)</td><td>10 %</td></tr></tbody></table></div>
<p>Entre époux et en ligne directe (enfants, petits-enfants, parents), le taux est de 2 %, qu'il s'agisse d'une donation ou d'une succession (art. 472, IV, 5). Les autres successions (frères et sœurs, neveux, tiers) sont taxées à 5 % (art. 472, II, 7) et les autres donations à 10 % (art. 472, I).</p>
""" + projet("<p>La note du ministère des Finances ne mentionne pas de changement des droits de succession ou de donation. Le patrimoine foncier fait toutefois partie de l'élargissement de l'assiette annoncé.</p>"),
faq=[
("Dans quel délai déclarer une succession au Sénégal ?", "Un an à compter du décès ou de l'envoi en possession provisoire (CGI, art. 464, I, D)."),
("Quel est l'abattement sur une succession ?", "200 millions de FCFA sur l'actif successoral net, après déduction des dettes justifiées (art. 468, 19)."),
],
sources=[CGI("art. 464, 466, 468, 471 et 472"), MEFP],
voir=["droits-enregistrement-vente-immeuble", "contribution-fonciere-impot-sur-les-proprietes", "plus-value-immobiliere"],
),

dict(
slug="contribution-fonciere-impot-sur-les-proprietes", theme="immobilier-et-patrimoine",
court="Impôt foncier (CFPB et CFPNB)",
h1="Impôt foncier au Sénégal : contribution foncière des propriétés bâties et non bâties",
title="Impôt foncier Sénégal : CFPB 5 %, résidence principale, constructions neuves (CGI)",
desc="Contribution foncière des propriétés bâties : 5 % de la valeur locative ; exonération de la résidence principale pour la part de valeur locative jusqu'à 1 500 000 FCFA ; constructions neuves imposées à partir de la sixième année ; terrains non bâtis.",
arts="CGI, art. 285 à 289, 291, 294, 295, 297, 298, 302, 303, 304, 307 et 314", statut="ok",
essentiel="La contribution foncière des propriétés bâties est de 5 % de la valeur locative (art. 294) ; celle des propriétés non bâties, de 5 % de la valeur vénale (art. 302). La résidence principale est exonérée pour la partie de sa valeur locative qui ne dépasse pas 1 500 000 FCFA, pour un seul immeuble (art. 285). Les constructions neuves ne sont imposées qu'à compter de la sixième année suivant celle de leur achèvement, sous conditions de déclaration, et sauf usage industriel ou commercial (art. 287 à 289). Les déclarations se déposent au plus tard le 31 janvier (art. 314).",
corps="""
<h2 id="bati">Propriétés bâties</h2>
<ul>
<li>Taux : <strong>5 %</strong> de la valeur locative (art. 294).</li>
<li>La valeur locative des locaux et installations commerciaux ou industriels inscrits à l'actif du bilan d'une entreprise est égale à 7 % de leur prix de revient, terrain, agencements et installations compris (art. 291). Ces biens sont toutefois exonérés de contribution foncière lorsque l'entreprise est effectivement soumise à la contribution économique locale sur ces mêmes biens (art. 285, 11°, et 298, 2).</li>
<li>La résidence principale occupée par le propriétaire est exonérée pour la partie de sa valeur locative qui ne dépasse pas <strong>1 500 000 FCFA</strong>, et pour un seul immeuble (art. 285, 9°). Au-delà, seule la fraction excédentaire est imposée à 5 % : pour une valeur locative de 2 000 000 FCFA, l'impôt est de 5 % × 500 000 = 25 000 FCFA.</li>
<li>Le pensionné dont les revenus nets globaux de l'année précédente n'excèdent pas 1 800 000 FCFA est exonéré en totalité pour sa résidence principale au 1er janvier (art. 285, 10°).</li>
<li>Les constructions nouvelles ne sont imposées qu'à compter de la sixième année suivant celle de leur achèvement (art. 287). Cette exonération suppose une déclaration au service des impôts dans les quatre mois de l'ouverture des travaux, une déclaration dans les 90 jours de l'achèvement et la remise d'un certificat d'habitabilité au plus tard avant le 1er janvier suivant l'achèvement. À défaut, l'immeuble est imposé dès le 1er janvier suivant l'achèvement et la première cotisation est multipliée par le nombre d'années non prescrites (art. 288 et 289).</li>
<li>Les bâtiments industriels ou commerciaux sont imposables dès le 1er janvier suivant leur affectation ; pour un usage mixte, seule la partie habitation est exonérée ; un changement d'affectation se déclare dans le mois (art. 287).</li>
<li>Une vacance involontaire d'au moins six mois consécutifs ou une destruction permettent de demander un dégrèvement (art. 295).</li>
</ul>

<h2 id="non-bati">Terrains non bâtis</h2>
<p>La contribution est de 5 % de la valeur vénale (art. 302). Les changements de consistance ou d'affectation des propriétés non bâties se déclarent dans les 90 jours (art. 297).</p>
<p>Dans les communes de la région de Dakar et les communes chefs-lieux de département, une surtaxe frappe les terrains non bâtis ou insuffisamment bâtis, c'est-à-dire ceux dont les constructions valent moins que le terrain (art. 303 et 304). Le taux s'applique par tranches au total des valeurs vénales détenues dans la localité : à Dakar, 1 % entre 1 et 10 millions, 2 % entre 10 et 20 millions, 3 % au-delà ; des tranches plus basses s'appliquent dans les autres villes (art. 307).</p>

<h2 id="calendrier">Le calendrier</h2>
<p>Les déclarations foncières se déposent au plus tard le <strong>31 janvier</strong> (art. 314) ; elles restent obligatoires même pour un bien exonéré, sous peine des sanctions des articles 667 et 671 (art. 314, 5). Pour une construction achevée, la déclaration se fait dans les 90 jours de l'achèvement (art. 288). Les impôts locaux payés en retard supportent un intérêt de 10 % (art. 665).</p>
""" + projet("<ul><li>Renforcement de la fiscalité locale.</li><li>Élargissement de l'assiette au patrimoine foncier.</li><li>Mesures ciblées en faveur de la résidence principale et de la promotion immobilière.</li></ul><p>La création de la Direction générale des Domaines, du Cadastre et des Affaires foncières, décidée en décembre 2026, accompagne ce volet. Aucun taux nouveau n'est publié.</p>"),
faq=[
("Quel est le taux de l'impôt foncier au Sénégal ?", "5 % de la valeur locative pour les propriétés bâties (CGI, art. 294) et 5 % de la valeur vénale pour les terrains non bâtis (art. 302)."),
("Ma maison est-elle exonérée d'impôt foncier ?", "Votre résidence principale est exonérée pour la partie de sa valeur locative qui ne dépasse pas 1 500 000 FCFA, pour un seul immeuble : au-delà, la fraction excédentaire est imposée (art. 285). Une construction neuve n'est imposée qu'à compter de la sixième année suivant son achèvement, si les déclarations requises ont été faites, hors usage industriel ou commercial (art. 287 à 289)."),
],
sources=[CGI("art. 285 à 289, 291, 294, 295, 297, 298, 302 à 304, 307, 314 et 665"), MEFP, DGCAF],
voir=["revenus-fonciers-loyers-cgf", "droits-enregistrement-vente-immeuble", "plus-value-immobiliere"],
),

dict(
slug="plus-value-immobiliere", theme="immobilier-et-patrimoine",
court="Plus-value immobilière",
h1="Vendre un bien : la taxe sur la plus-value immobilière",
title="Plus-value immobilière Sénégal : taux 15 % terrains, 10 % autres, frais forfaitaires 20 % (CGI)",
desc="Taxe sur la plus-value immobilière au Sénégal : 15 % pour les terrains non bâtis ou insuffisamment bâtis, 10 % dans les autres cas, frais d'acquisition forfaitaires de 20 %, payée à l'enregistrement.",
arts="CGI, art. 156, 556 à 566", statut="ok",
essentiel="La plus-value réalisée sur la cession d'un immeuble est taxée à 15 % pour les terrains non bâtis ou insuffisamment bâtis et à 10 % dans les autres cas (art. 556). Le prix d'acquisition est majoré forfaitairement de 20 % pour frais (art. 557). La taxe est liquidée et payée lors de l'enregistrement de l'acte (art. 559).",
corps="""
<h2 id="taux">Les taux</h2>
<ul><li><strong>15 %</strong> sur les cessions de terrains non bâtis ou insuffisamment bâtis.</li><li><strong>10 %</strong> dans les autres cas (art. 556).</li></ul>

<h2 id="calcul">Le calcul</h2>
<p>La plus-value est égale au prix de cession, moins la valeur d'acquisition majorée de frais forfaitaires de <strong>20 %</strong> (art. 557), moins les dépenses d'amélioration permanente payées par le vendeur et les commissions versées aux intermédiaires de la vente (art. 558). La valeur d'acquisition et les améliorations sont réévaluées par des coefficients fixés par arrêté du ministre des Finances (art. 558). Les améliorations sont justifiées par factures ou, à défaut, par une expertise annexée à l'acte (art. 561).</p>
<p>La taxe se paie au moment de l'enregistrement de l'acte de vente (art. 559).</p>

<h2 id="sanctions">Les sanctions</h2>
<p>L'omission de l'origine de propriété dans l'acte est punie d'une amende de 25 % de la taxe exigible ; une valeur d'acquisition reconnue fausse entraîne une pénalité de 50 % (art. 566).</p>

<h2 id="exemple">Exemple</h2>
<p>Une maison achetée 20 000 000 FCFA est revendue 35 000 000 FCFA. Prix d'acquisition retenu : 20 000 000 + 20 % = 24 000 000. Plus-value : 11 000 000. Taxe à 10 % : <strong>1 100 000 FCFA</strong>. S'il s'agissait d'un terrain nu, la taxe serait de 15 %, soit 1 650 000 FCFA. Cet exemple ignore la réévaluation de la valeur d'acquisition et les travaux : leur prise en compte diminue la plus-value.</p>

<h2 id="regles-particulieres">Autres règles à connaître</h2>
<ul>
<li>La taxe est due par le vendeur, nonobstant toute clause contraire ; si elle n'est pas payée avec les droits de mutation, l'enregistrement est refusé (art. 559).</li>
<li>Sont exonérées les cessions d'immeubles de l'État, des établissements publics administratifs, des sociétés nationales et à participation publique majoritaire de promotion de l'habitat, et des collectivités et organismes exonérés de droits d'enregistrement (art. 562).</li>
<li>La taxe s'applique aussi aux cessions indirectes de biens immeubles situés au Sénégal (art. 556, 1).</li>
<li>Pour une entreprise, la taxe payée sur un immeuble inscrit à l'actif du bilan s'impute sur l'impôt sur les bénéfices (art. 556, 4).</li>
<li>Une personne physique qui réalise occasionnellement une opération immobilière spéculative est en outre imposable à l'impôt sur le revenu, la taxe venant en déduction (art. 156, 1, b).</li>
<li>L'amende de 25 % pour omission de l'origine de propriété est personnelle à l'officier ministériel rédacteur de l'acte ou au déclarant (art. 566).</li>
</ul>
<p class="encart">Faites confirmer votre calcul par le notaire avant la vente.</p>
""",
faq=[
("Quel est le taux de la taxe sur la plus-value immobilière ?", "15 % pour un terrain non bâti ou insuffisamment bâti, 10 % dans les autres cas (CGI, art. 556)."),
("Quand la taxe sur la plus-value est-elle payée ?", "Lors de l'enregistrement de l'acte de vente (art. 559)."),
],
sources=[CGI("art. 156, 556 à 566")],
voir=["droits-enregistrement-vente-immeuble", "contribution-fonciere-impot-sur-les-proprietes", "succession-donation-droits"],
),

# ------------------------------------------------------------------ CONTRÔLE
dict(
slug="controle-fiscal-verification-delais", theme="controle-et-recours",
court="Contrôle fiscal : délais et droits",
h1="Contrôle fiscal au Sénégal : avis, durée de la vérification, délai de réponse, prescription",
title="Contrôle fiscal Sénégal : vérification 4 ou 12 mois, 30 jours pour répondre, reprise 4 ans (CGI)",
desc="Vous recevez un avis de vérification : délai de 5 jours, durée maximale de 4 ou 12 mois, 30 jours pour répondre à la notification, silence qui vaut acceptation, délai de reprise de 4 ans, conservation 10 ans.",
arts="CGI, art. 569, 586, 589, 590, 592, 603, 607 à 612, 614, 617 à 619, 627 à 631, 637 et 717", statut="ok",
essentiel="L'avis de vérification, accompagné de la charte du contribuable vérifié, doit vous parvenir au moins cinq jours avant la première intervention (art. 586). La vérification sur place ne peut dépasser douze mois, et quatre mois pour une entreprise dont le chiffre d'affaires est inférieur à un milliard de FCFA (art. 589). Vous avez trente jours pour répondre à la notification de redressement : le silence vaut acceptation (art. 611). L'administration dispose de quatre ans à compter de l'infraction, dix en cas d'activité occulte (art. 627 et 629).",
corps="""
<h2 id="avant">Avant le contrôle</h2>
<ul><li>L'avis de vérification, accompagné de la charte des droits et obligations du contribuable vérifié, doit vous parvenir au moins <strong>cinq jours</strong> avant la première intervention : le délai se compte à partir de sa réception (art. 586). Le défaut d'avis, l'absence de charte ou le non-respect de ce délai entraînent la nullité de la procédure (art. 603, II, a et c).</li><li>Une demande écrite de renseignements vous laisse <strong>vingt jours</strong> à compter de sa réception pour répondre (art. 569, I). Ce délai tombe à <strong>huit jours</strong> lorsque la demande est faite au cours d'une vérification de comptabilité ou d'un examen de situation fiscale personnelle, et aucun délai n'est accordé pour les documents déjà demandés dans l'avis (art. 569, II). Ne pas répondre dans le délai expose à une taxation d'office (art. 617, I, 8).</li></ul>

<h2 id="duree">La durée de la vérification (art. 589)</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation</th><th>Durée maximale sur place</th></tr></thead>
<tbody><tr><td>Cas général</td><td>12 mois à compter de la première intervention</td></tr><tr><td>Chiffre d'affaires ou dépenses engagées inférieurs à 1 milliard de FCFA HT pour chacune des années vérifiées</td><td>4 mois</td></tr><tr><td>Activité occulte découverte en cours de contrôle</td><td>Prolongation de 6 mois</td></tr><tr><td>Examen de la situation fiscale personnelle</td><td>1 an, prolongé d'un an en cas d'activité occulte ou d'instance judiciaire</td></tr></tbody></table></div>
<p>Ces durées sont aussi prolongées du temps nécessaire pour obtenir vos relevés de compte si vous ne les avez pas produits, et du délai de réponse des autorités étrangères (art. 589). La limitation ne s'applique pas dans les cas énumérés à l'article 590.</p>
<p>Le contrôle sur place peut être suspendu trois mois au plus (art. 592).</p>

<h2 id="redressement">La notification de redressement</h2>
<ul>
<li>Vous disposez de <strong>trente jours</strong> à compter de la réception pour accepter ou présenter vos observations par courrier au service, avec l'aide d'un ou de deux conseils (art. 607, III et 611).</li>
<li>Sans réponse dans ce délai, le redressement est réputé accepté (art. 611).</li>
<li>L'administration doit confirmer par écrit les redressements maintenus, ou vous notifier leur annulation, dans les deux mois de la réception de vos observations. À défaut de confirmation dans ce délai, vos observations sont réputées acceptées (art. 612).</li>
<li>Si la notification ne mentionne pas le délai de réponse ou la faculté d'être assisté, les pénalités sont annulées (art. 603, I).</li>
</ul>
<p>Les délais du CGI sont des délais francs : le jour de réception et le dernier jour ne sont pas comptés, et un délai qui expire un jour non ouvrable est prorogé au premier jour ouvrable suivant (art. 717, I). Par prudence, agissez avant l'échéance.</p>
<p>En cas de taxation d'office (absence de déclaration ou de comptabilité, opposition au contrôle, défaut de réponse : art. 617), vous avez aussi trente jours, mais c'est à vous de prouver l'exagération des bases ; le silence vaut acceptation (art. 618 et 619). Un procès-verbal laisse trente jours, ou huit jours dans certains cas, pour apporter la preuve contraire (art. 614, 7).</p>
<p>Calculez vos dates limites avec le <a href="/outils/calcul-delais-controle-et-recours/">calculateur de délais</a>.</p>

<h2 id="prescription">Jusqu'où l'administration peut remonter</h2>
<ul><li>En règle générale, l'administration dispose de <strong>quatre ans</strong> à compter de la date de l'infraction (art. 627, I). Ce délai est interrompu par une notification de redressement ou de taxation d'office, un procès-verbal, le versement d'un acompte ou tout acte de reconnaissance (art. 627, II).</li><li>Il est porté à la fin de la dixième année en cas d'activité occulte (art. 629, II).</li><li>En matière d'enregistrement, les délais sont de quatre, cinq ou dix ans selon les droits, dix ans notamment pour les successions et donations (art. 631).</li><li>Certaines erreurs ou omissions révélées par une instance ou par une demande d'information à l'étranger peuvent être réparées au-delà (art. 629, I et III, et 630).</li><li>Les documents comptables se conservent <strong>dix ans</strong> (art. 637).</li></ul>
""" + projet("<p>Le nouveau CGI annonce la dématérialisation des actes de procédure et la signature électronique, et de nouvelles obligations de communication d'informations. Les délais de procédure ne figurent pas dans la note du ministère.</p>"),
faq=[
("Combien de temps pour répondre à une notification de redressement ?", "Trente jours à compter de la réception ; sans réponse, le redressement est réputé accepté (CGI, art. 607 et 611). Les délais sont francs et se prorogent au premier jour ouvrable (art. 717)."),
("Combien de temps peut durer une vérification de comptabilité ?", "Douze mois au plus, quatre mois si le chiffre d'affaires ou les dépenses engagées sont inférieurs à un milliard de FCFA hors taxes pour chacune des années vérifiées, avec des prorogations prévues par la loi (art. 589 et 590)."),
("Combien d'années le fisc peut-il contrôler ?", "Quatre ans à compter de la date de l'infraction, dix en cas d'activité occulte ; le délai est interrompu par une notification ou un procès-verbal, et l'enregistrement a ses propres délais (art. 627, 629 et 631)."),
],
sources=[CGI("art. 569, 586, 589, 590, 592, 603, 607, 611, 612, 614, 617 à 619, 627 à 631, 637 et 717"), MEFP],
voir=["penalites-interets-de-retard", "recours-reclamation-remise-gracieuse", "regimes-imposition-entreprises-reel"],
outil="calcul-delais-controle-et-recours",
),

dict(
slug="penalites-interets-de-retard", theme="controle-et-recours",
court="Pénalités et intérêts de retard",
h1="Pénalités fiscales et intérêts de retard : combien coûte un retard ou un oubli",
title="Pénalités fiscales Sénégal : intérêts de retard 5 % puis 0,5 % par mois, pénalités 25 %, 50 %, 100 %",
desc="Payer ses impôts en retard au Sénégal : intérêt de 5 % puis 0,5 % par mois, pénalités de 25 % à 100 % selon le manquement, doublement en cas de récidive. Les articles 665 et 671 du CGI.",
arts="CGI, art. 626, 665 à 669 et 671", statut="ok",
essentiel="Un impôt payé en retard supporte un intérêt de 5 %, augmenté de 0,5 % par mois ou fraction de mois supplémentaire (art. 665) ; 10 % pour les impôts locaux. S'y ajoute une pénalité de 25 % en cas de défaut de déclaration ou de paiement, de 50 % pour une retenue non reversée, une dissimulation ou la mauvaise foi, et de 100 % en cas de récidive ou d'activité non déclarée (art. 671).",
corps="""
<h2 id="interets">Les intérêts de retard (art. 665)</h2>
<ul><li><strong>5 %</strong> du solde impayé dès le retard. L'intérêt s'applique aussi aux impôts versés après une déclaration rectificative ou complémentaire déposée spontanément, et aux actes soumis à l'enregistrement (art. 665, I, et 626).</li><li>Plus <strong>0,5 %</strong> par mois ou fraction de mois supplémentaire.</li><li><strong>10 %</strong> pour les impôts locaux émis par rôle ou payés sur déclaration.</li></ul>
<p>Le texte que nous avons lu ne mentionne pas de plafond.</p>

<h2 id="penalites">Les pénalités (art. 671)</h2>
<div class="table-defile"><table>
<thead><tr><th>Manquement</th><th>Pénalité</th></tr></thead>
<tbody><tr><td>Défaut de déclaration de la base d'imposition, défaut de paiement de tout ou partie de l'impôt</td><td>25 %</td></tr><tr><td>Retenue ou taxe collectée non reversée, dissimulation, abus de droit, manœuvres, mauvaise foi, taxation d'office</td><td>50 %</td></tr><tr><td>Récidive, activité non déclarée, manquements constatés par procès-verbal</td><td>100 %</td></tr></tbody></table></div>
<p>Pénalités et amendes sont doublées en cas de récidive. Pour un acte soumis à un droit fixe d'enregistrement, la pénalité est égale au montant de ce droit (art. 671, V).</p>
<p>Des amendes s'ajoutent, constatées par procès-verbal (art. 666). L'amende générale est de 200 000 FCFA pour un manquement sans amende spécifique ; l'article 667 prévoit 500 000 FCFA pour les procès-verbaux établis selon l'article 614, et l'articulation de ces deux montants est à confirmer auprès de l'administration. Quand des documents ou renseignements ne sont pas produits, l'amende est due pour chacun, dans la limite de 1 000 000 FCFA par procès-verbal (art. 667, II). L'opposition à contrôle et l'absence de comptabilité coûtent 5 000 000 FCFA (art. 668). Le défaut de dépôt des états de salaires ou de sommes versées à des tiers est puni d'une amende de 5 % des sommes non déclarées (art. 669, II).</p>

<h2 id="exemple">Exemple</h2>
<p>Un impôt de 1 000 000 FCFA payé avec quatre mois de retard : 5 % + 3 × 0,5 % = 6,5 % d'intérêts, soit 65 000 FCFA, auxquels s'ajoute la pénalité de 25 % (250 000 FCFA), que la déclaration ait été déposée ou non, car elle sanctionne aussi le défaut de paiement de tout ou partie de l'impôt (art. 671, I). Total : 315 000 FCFA en plus de l'impôt. Le mode de décompte exact des mois est à confirmer auprès de votre centre des services fiscaux.</p>
<p>Faites le calcul avec le <a href="/outils/calcul-interets-de-retard-impots/">calculateur</a>.</p>
""",
faq=[
("Quel est le taux des intérêts de retard en matière fiscale au Sénégal ?", "5 %, puis 0,5 % par mois ou fraction de mois supplémentaire ; 10 % pour les impôts locaux (CGI, art. 665)."),
("Quelle pénalité pour une retenue à la source non reversée ?", "50 % (art. 671, III)."),
],
sources=[CGI("art. 626, 665 à 669 et 671")],
voir=["controle-fiscal-verification-delais", "recours-reclamation-remise-gracieuse", "retenues-a-la-source-prestataires-loyers"],
outil="calcul-interets-de-retard-impots",
),

dict(
slug="recours-reclamation-remise-gracieuse", theme="controle-et-recours",
court="Recours et remise gracieuse",
h1="Contester un impôt ou demander une remise : recours hiérarchique, tribunal, remise gracieuse",
title="Recours fiscal Sénégal : recours hiérarchique 2 mois, silence 3 mois, tribunal, remise gracieuse (CGI)",
desc="Contester un impôt après contrôle : recours hiérarchique dans les 2 mois, réponse en 3 mois, puis tribunal dans les 2 mois. Demander une remise gracieuse en cas de difficulté : conditions et effort fiscal minimum.",
arts="CGI, art. 692, 693 et 706 à 714", statut="ok",
essentiel="Après un contrôle, vous formez un recours hiérarchique auprès du ministre des Finances ou de la DGID dans les deux mois de la notification du titre de perception (art. 707). Sans réponse dans les trois mois, la demande est rejetée (art. 708). Vous avez alors deux mois pour saisir le tribunal, qui n'est recevable qu'avec la décision de rejet ou le justificatif de dépôt du recours hiérarchique (art. 709). En cas de difficultés, une remise gracieuse peut être demandée si vous reconnaissez devoir l'impôt et faites un effort de paiement (art. 706).",
corps="""
<h2 id="hierarchique">Le recours hiérarchique (art. 707 et 708)</h2>
<ul>
<li><strong>Qui</strong> : le contribuable qui conteste un impôt établi après un contrôle.</li>
<li><strong>Auprès de qui</strong> : le ministre chargé des Finances ou le directeur général des impôts et des domaines.</li>
<li><strong>Délai</strong> : deux mois à compter de la notification du titre de perception.</li>
<li><strong>Contenu</strong> : uniquement des questions de droit, avec les pièces justificatives.</li>
<li><strong>Irrecevable</strong> si vous avez accepté les montants pendant la procédure ou déjà saisi le juge (art. 707, III). Attention : ne pas répondre dans les trente jours à la notification de redressement vaut acceptation (art. 611, II), ce qui risque de vous fermer ce recours. Répondez toujours à la notification si vous contestez.</li>
<li>L'administration a trois mois pour répondre ; son silence vaut rejet.</li>
</ul>

<h2 id="tribunal">Le recours devant le tribunal (art. 709)</h2>
<p>Le recours hiérarchique est un préalable obligatoire : le tribunal ne peut être saisi qu'avec la décision de rejet ou le justificatif de dépôt de ce recours (art. 709, II, 1). Vous avez deux mois à compter du rejet explicite ou de l'expiration du délai de trois mois pour saisir la juridiction, sauf en matière de remboursement de TVA (art. 709, I). Le recours est irrecevable si vous aviez reconnu le bien-fondé des droits réclamés (art. 709, II, 2).</p>
<p>Le recours devant le tribunal ne suspend pas le paiement (art. 710, I). Le juge peut accorder un sursis si vous avez contesté l'assiette devant le tribunal et offert des garanties jugées suffisantes par le comptable public (art. 711). Ces garanties doivent couvrir l'intégralité de la créance fiscale (art. 712) : consignation au Trésor, obligations cautionnées, dépôt de valeurs mobilières, hypothèque, ou dépôt de 25 % des droits simples à la Caisse des dépôts et consignations assorti d'une caution bancaire pour le reste (art. 714).</p>

<h2 id="remise">La remise ou modération gracieuse (art. 706)</h2>
<ul>
<li>Pour le contribuable en situation économique ou financière difficile, qui reconnaît le bien-fondé de l'imposition. Une seule demande est possible par dette.</li>
<li>Une demande par dette, adressée au ministre par l'intermédiaire du service, avec justificatifs.</li>
<li>Un effort fiscal préalable est obligatoire : par exemple 15 % d'une dette inférieure à 100 000 FCFA pour une personne physique (minimum 5 000 FCFA), 20 % d'une dette inférieure à 10 millions pour une société (minimum 500 000 FCFA), selon l'arrêté du 26 novembre 2018.</li>
<li>La demande ne suspend pas le recouvrement (art. 706, 4). Elle est exclue pour les impôts collectés ou retenus et les pénalités qui s'y rapportent, pour les impôts régularisés pour manœuvres frauduleuses, pour les difficultés dues à des manœuvres frauduleuses, pour l'entreprise en procédure collective, en cas de récidive et en cas de seconde demande pour la même dette (art. 706, 5 ; arrêté du 26 novembre 2018, art. 8).</li>
<li>À peine d'irrecevabilité, joignez la copie du titre exécutoire, la preuve des paiements déjà effectués au titre de l'effort fiscal et les justificatifs de votre situation (arrêté, art. 3).</li>
</ul>

<h2 id="restitution">Récupérer un impôt payé à tort</h2>
<p>La restitution se demande par réclamation, dans les formes et délais propres à chaque impôt, avec les pièces qui établissent l'erreur (art. 692). Sauf disposition contraire, le délai est de deux ans à compter du paiement, ou de la date de l'événement pour certains motifs (art. 693). Des délais propres existent : par exemple, l'excédent de retenues sur prestations se réclame avant le 1er avril de l'année suivante (art. 200, 9).</p>
<p>Calculez vos dates limites avec le <a href="/outils/calcul-delais-controle-et-recours/">calculateur de délais</a>.</p>
""",
faq=[
("Dans quel délai faire un recours hiérarchique ?", "Deux mois à compter de la notification du titre de perception (CGI, art. 707)."),
("Que signifie le silence de l'administration ?", "Sans réponse dans les trois mois, le recours hiérarchique est réputé rejeté ; vous avez alors deux mois pour saisir le tribunal, sauf en matière de remboursement de TVA (art. 708 et 709)."),
("Le recours hiérarchique est-il obligatoire avant le tribunal ?", "Oui : le tribunal ne peut être saisi qu'avec la décision de rejet ou le justificatif de dépôt du recours hiérarchique (art. 709, II)."),
("Comment récupérer un impôt payé en trop ?", "Par une réclamation, en principe dans les deux ans du paiement, sauf délai propre à l'impôt (CGI, art. 692 et 693)."),
("Peut-on obtenir une remise d'impôt ?", "Oui, en cas de situation difficile, si l'imposition est reconnue fondée et qu'un effort de paiement minimum est fait (art. 706). Les impôts retenus ou collectés et les pénalités qui s'y rapportent en sont exclus."),
],
sources=[CGI("art. 200, 611, 692, 693 et 706 à 714 ; arrêté n° 025903 du 26 novembre 2018")],
voir=["controle-fiscal-verification-delais", "penalites-interets-de-retard", "nouveau-cgi-quand-entre-en-vigueur"],
outil="calcul-delais-controle-et-recours",
),
]
