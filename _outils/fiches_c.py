# -*- coding: utf-8 -*-
"""Fiches de la phase 2 : chaque règle est lue sur le texte du CGI (édition DGID de janvier 2025)
et, le cas échéant, sur la loi n° 2025-17 (JO n° 7853 du 2 octobre 2025)."""
from sources_def import CGI, L2025, MEFP, SENEWEB, LFR26
from fiches_a import projet

ARR_AN = ("Arrêté n° 012914 du 31 juillet 2013 portant évaluation mensuelle des avantages en nature, reproduit dans l'édition annotée du CGI de la DGID", "officiel")
RUTEL = ("Loi n° 2025-18 du 27 septembre 2025 modifiant la loi n° 2008-46 instituant la RUTEL, Journal officiel n° 7853 du 2 octobre 2025 (texte lu)", "jo")


def attente(sujet):
    return projet("<p>Le projet de nouveau Code général des impôts adopté en Conseil des ministres le 10 décembre 2026 n'est pas public. Les communications officielles que nous avons lues ne détaillent pas %s. Les règles ci-dessus restent celles qui s'appliquent tant que le nouveau Code n'est pas voté, promulgué et entré en vigueur. Nous mettrons cette fiche à jour dès la publication du texte.</p>" % sujet)


FICHES = [
# ------------------------------------------------------------------ PARTICULIERS
dict(
slug="trimf-taxe-representative-minimum-fiscal", theme="particuliers-et-salaries",
court="La TRIMF sur votre bulletin de paie",
h1="TRIMF : la petite taxe retenue sur chaque salaire et chaque pension",
title="TRIMF Sénégal : barème de 900 à 36 000 FCFA, qui la paie, exonérations (CGI art. 275 à 282)",
desc="La taxe représentative de l'impôt du minimum fiscal (TRIMF) est retenue par l'employeur sur les salaires et pensions. Barème officiel par tranche de revenu brut, exonérations, régularisation.",
arts="CGI, art. 270 à 282", statut="ok",
essentiel="La TRIMF est retenue à la source sur les salaires, indemnités, pensions et rentes viagères de toute personne résidant au Sénégal, au profit des collectivités territoriales (art. 275). Son montant est forfaitaire : de 900 FCFA par an pour un revenu brut annuel inférieur à 600 000 FCFA, jusqu'à 36 000 FCFA à partir de 12 millions (art. 282).",
corps="""
<h2 id="qui">Qui la paie</h2>
<p>Toute personne résidant au Sénégal qui perçoit des traitements publics ou privés, indemnités, émoluments, pensions ou rentes viagères (art. 275). L'employeur ou la caisse de retraite la retient au nom du bénéficiaire. Le salarié est imposable au tarif de sa tranche pour lui-même et pour son conjoint qui ne dispose pas de revenus (art. 276). Le texte peut se lire comme imposant un second montant pour ce conjoint ; la pratique de l'administration est à confirmer auprès du centre des services fiscaux. Notre exemple et notre calculateur retiennent un seul montant, pour un salarié sans conjoint à charge. Chaque salarié est imposable personnellement, quel que soit son âge (art. 276).</p>

<h2 id="bareme">Le barème</h2>
<p>Le montant se lit directement dans le tableau, selon le revenu brut annuel, avantages en argent et en nature compris (art. 282) :</p>
<div class="table-defile"><table>
<thead><tr><th>Revenu brut annuel (FCFA)</th><th>TRIMF annuelle (FCFA)</th></tr></thead>
<tbody>
<tr><td>0 à 599 999</td><td>900</td></tr>
<tr><td>600 000 à 999 999</td><td>3 600</td></tr>
<tr><td>1 000 000 à 1 999 999</td><td>4 800</td></tr>
<tr><td>2 000 000 à 6 999 999</td><td>12 000</td></tr>
<tr><td>7 000 000 à 11 999 999</td><td>18 000</td></tr>
<tr><td>12 000 000 et plus</td><td>36 000</td></tr>
</tbody></table></div>
<p>Ce n'est pas un pourcentage : passer d'une tranche à l'autre fait varier la taxe par palier.</p>

<h2 id="hors-champ">Qui n'est pas concerné</h2>
<ul>
<li>Hors champ : les personnes qui travaillent au Sénégal au titre de l'assistance technique d'un État étranger ou d'un organisme international, et les pensionnés dont le débiteur est domicilié hors du Sénégal (art. 277).</li>
<li>Exonérés (art. 278, qui renvoie aux points 1 à 7 de l'article 271) : les indigents ; les hommes de troupe et sous-officiers pendant la durée légale du service ; les enfants scolarisés susceptibles d'être à charge ; les mutilés ou réformés de guerre et les victimes d'accidents du travail invalides à 50 % au moins, avec leur conjoint et leurs enfants à charge ; les personnes à la charge d'un contribuable décédé d'un accident du travail et qui touchent une pension à ce titre ; les personnes atteintes d'infections chroniques graves munies de l'attestation médicale prévue ; les non-voyants.</li>
</ul>

<h2 id="regularisation">Régularisation en fin d'année</h2>
<p>L'employeur régularise lors du dernier versement de l'année, en tenant compte du salaire de l'année entière, avantages en nature compris (art. 281). Si les retenues de l'année dépassent la taxe due, le remboursement peut être demandé avant le 1er avril de l'année suivante (art. 281). Les sanctions applicables aux employeurs pour l'impôt sur les salaires valent aussi pour la TRIMF (art. 199).</p>

<h2 id="exemple">Exemple</h2>
<p>Awa gagne 350 000 FCFA brut par mois, soit 4 200 000 FCFA par an. Elle se situe dans la tranche de 2 000 000 à 6 999 999 FCFA : sa TRIMF est de 12 000 FCFA par an, soit 1 000 FCFA par mois.</p>
""" + attente("le sort de la TRIMF"),
faq=[
("La TRIMF est-elle la même chose que l'impôt sur le revenu ?", "Non. L'impôt sur le revenu est calculé au barème progressif (art. 173). La TRIMF est une taxe forfaitaire distincte, au profit des collectivités territoriales, de 900 à 36 000 FCFA par an (art. 282)."),
("Un retraité paie-t-il la TRIMF ?", "Oui, si sa pension est versée par un débiteur établi au Sénégal (art. 275). Les pensions dont le débiteur est domicilié hors du Sénégal sont hors champ (art. 277)."),
],
sources=[CGI("art. 270 à 282 et 199")],
voir=["salaire-retenue-a-la-source-abattement-30", "impot-sur-le-revenu-bareme-parts", "employeur-obligations-declaration-annuelle-salaires"],
),

dict(
slug="avantages-en-nature-logement-voiture-salaire", theme="particuliers-et-salaries",
court="Avantages en nature : logement, voiture, domestiques",
h1="Logement, voiture de fonction, domestiques : comment vos avantages en nature sont imposés",
title="Avantages en nature Sénégal : barème officiel logement, véhicule, eau, électricité (arrêté 012914, CGI art. 166)",
desc="Logement de fonction, véhicule, gardien, eau, électricité, téléphone : le barème mensuel officiel des avantages en nature ajoutés au salaire imposable au Sénégal, avec un exemple chiffré.",
arts="CGI, art. 164 à 166 ; arrêté n° 012914 du 31 juillet 2013", statut="ok",
essentiel="Les avantages en nature font partie du salaire imposable (art. 164 et 165). Leur valeur est fixée par un barème mensuel forfaitaire (arrêté n° 012914 du 31 juillet 2013, pris pour l'article 166) : par exemple 33 500 FCFA par pièce principale pour un logement à Dakar, 77 500 FCFA pour un véhicule de plus de 11 CV. Une indemnité versée en argent à la place de l'avantage est imposable en totalité.",
corps="""
<h2 id="principe">Le principe</h2>
<p>Sont imposables les traitements, salaires, primes et <strong>avantages en argent ou en nature</strong> (art. 164). L'évaluation des avantages en nature est fixée par arrêté du ministre chargé des Finances (art. 166).</p>

<h2 id="bareme">Le barème mensuel officiel</h2>
<div class="table-defile"><table>
<thead><tr><th>Avantage</th><th>Valeur mensuelle (FCFA)</th></tr></thead>
<tbody>
<tr><td>Logement, par pièce principale, région de Dakar</td><td>33 500</td></tr>
<tr><td>Logement, par pièce principale, chefs-lieux de région</td><td>20 000</td></tr>
<tr><td>Logement, par pièce principale, autres localités</td><td>13 500</td></tr>
<tr><td>Gardien ou jardinier</td><td>61 700</td></tr>
<tr><td>Cuisinier ou maître d'hôtel</td><td>92 500</td></tr>
<tr><td>Autres gens de maison</td><td>35 600</td></tr>
<tr><td>Eau</td><td>10 500</td></tr>
<tr><td>Électricité</td><td>30 200</td></tr>
<tr><td>Téléphone</td><td>67 000</td></tr>
<tr><td>Nourriture</td><td>valeur réelle</td></tr>
<tr><td>Véhicule de fonction, 11 CV ou moins</td><td>26 000</td></tr>
<tr><td>Véhicule de fonction, plus de 11 CV</td><td>77 500</td></tr>
</tbody></table></div>
<p class="note-source">Arrêté n° 012914 du 31 juillet 2013, article premier, tel que reproduit dans l'édition annotée du CGI publiée par la DGID.</p>

<h2 id="retenue">Si l'employeur retient une participation</h2>
<p>Ce que l'employeur retient effectivement sur le salaire en contrepartie de l'avantage vient en déduction de la valeur forfaitaire. Seule la différence s'ajoute au salaire brut (arrêté, art. 2).</p>

<h2 id="indemnite">Indemnité en argent</h2>
<p>Une indemnité de logement ou de véhicule versée en argent n'est pas évaluée au barème : elle est imposable pour son montant total (arrêté, art. 3).</p>

<h2 id="exemple">Exemple</h2>
<p>Ibrahima est logé par son employeur à Dakar dans un appartement de 4 pièces principales et dispose d'un véhicule de 9 CV. Son avantage mensuel est de 4 × 33 500 = 134 000 FCFA pour le logement et 26 000 FCFA pour le véhicule, soit 160 000 FCFA ajoutés chaque mois à son salaire imposable. L'abattement de 30 %, plafonné à 900 000 FCFA par an, s'applique ensuite sur l'ensemble (art. 168). Ces avantages, évalués au même barème, entrent aussi dans l'assiette de la contribution forfaitaire à la charge de l'employeur (CGI, art. 266) et dans le revenu brut qui détermine la TRIMF (art. 282).</p>
""" + attente("l'évaluation des avantages en nature"),
faq=[
("Le barème date de 2013. Est-il toujours applicable ?", "Il figure dans l'édition annotée du CGI publiée par la DGID en janvier 2025. Nous n'avons pas trouvé de texte plus récent qui le remplace. En cas de doute, demandez confirmation au centre des services fiscaux."),
("Une voiture de fonction utilisée seulement pour le travail est-elle un avantage ?", "L'arrêté vise le « véhicule de fonction » sans le définir (CGI, art. 166 ; arrêté n° 012914, art. 1er). Un véhicule réservé aux seuls déplacements professionnels ne constitue pas, selon nous, un avantage en nature, mais aucun texte du CGI ne le précise : gardez une trace de l'usage et faites confirmer votre cas par le centre des services fiscaux."),
],
sources=[CGI("art. 164 à 166, 168, 266 et 282"), ARR_AN],
voir=["salaire-retenue-a-la-source-abattement-30", "impot-sur-le-revenu-bareme-parts", "trimf-taxe-representative-minimum-fiscal"],
),

dict(
slug="pension-retraite-impot-sur-le-revenu", theme="particuliers-et-salaries",
court="Pensions de retraite : abattement de 40 %",
h1="Retraités : comment votre pension est imposée au Sénégal",
title="Impôt sur la pension de retraite au Sénégal : abattement 40 %, minimum 1,8 million, décote 80 % (CGI)",
desc="Pension de retraite au Sénégal : abattement de 40 % avec un minimum de 1 800 000 FCFA, pas d'abattement de 30 %, décote de 80 % pour les pensions de source étrangère versées au Sénégal. Les règles du CGI.",
arts="CGI, art. 60, 164, 168, 180 et 275", statut="ok",
essentiel="Les pensions et rentes viagères sont imposables à l'impôt sur le revenu, après un abattement de 40 % qui ne peut être inférieur à 1 800 000 FCFA par an (art. 164). L'abattement de 30 % des salaires ne s'applique pas aux pensions (art. 168). Les retraités qui ne perçoivent que des pensions de source étrangère, versées sur un compte en francs CFA au Sénégal, bénéficient d'une décote de 80 % de l'impôt (art. 60 et 180).",
corps="""
<h2 id="abattement">L'abattement de 40 %</h2>
<p>Le CGI applique aux pensions et rentes viagères un abattement égal à <strong>40 %</strong> de leur montant, sans pouvoir être inférieur à <strong>1 800 000 FCFA</strong> (art. 164, 1). L'abattement forfaitaire de 30 % prévu pour les salaires n'est pas opéré sur les pensions (art. 168, b).</p>
<p>Conséquence : une pension annuelle de 1 800 000 FCFA ou moins est entièrement couverte par l'abattement minimum, d'après le texte. Le barème progressif (art. 173) s'applique ensuite au reste, avec la réduction pour charges de famille (art. 174).</p>

<h2 id="etrangere">Pensions de source étrangère : décote de 80 %</h2>
<ul>
<li>Le retraité qui ne perçoit que des pensions et rentes de source étrangère bénéficie d'une <strong>décote de 80 %</strong> de l'impôt dû (art. 180, 1).</li>
<li>Condition : verser ces pensions sur un compte en francs CFA ouvert au Sénégal en qualité de résident, et joindre à la déclaration annuelle une attestation du débiteur de la pension et une attestation du montant reçu (art. 60, 5).</li>
<li>S'il a d'autres revenus au Sénégal, l'impôt sur les pensions étrangères est calculé avec la décote, et l'impôt sur les autres revenus selon les règles ordinaires ; les deux s'additionnent (art. 180, 2).</li>
<li>Si votre pension est versée par un organisme établi hors du Sénégal, la déclaration annuelle de revenus est obligatoire et doit être déposée avant le 1er mai (art. 196 et 60, 3) : c'est sur cette déclaration que la décote de 80 % est calculée (art. 180, 1).</li>
<li>Selon la note circulaire n° 679 du 20 décembre 2013, annotée sous l'article 60, une partie de la pension, au plus 25 %, peut rester dans le pays d'origine si elle est utilisée au seul bénéfice du pensionné, de son conjoint, de ses ascendants ou descendants.</li>
</ul>

<h2 id="trimf">TRIMF</h2>
<p>La taxe représentative de l'impôt du minimum fiscal s'applique aussi aux pensions versées par un débiteur établi au Sénégal (art. 275). Elle ne s'applique pas lorsque le débiteur est domicilié hors du Sénégal (art. 277).</p>

<h2 id="exemple">Exemple</h2>
<p>Mariama perçoit une pension de 4 000 000 FCFA par an d'une caisse sénégalaise. L'abattement de 40 % est de 1 600 000 FCFA, inférieur au minimum : on retient donc 1 800 000 FCFA. Son revenu imposable est de 2 200 000 FCFA, soumis ensuite au barème et à la réduction pour charges de famille.</p>
""" + attente("l'imposition des pensions"),
faq=[
("Ma pension française est-elle imposée au Sénégal ?", "Si vous avez votre domicile fiscal au Sénégal, vos revenus de source étrangère y sont en principe imposables (art. 48), sous réserve de la convention fiscale entre la France et le Sénégal. La décote de 80 % (art. 180) s'applique si vous remplissez les conditions de l'article 60. Faites vérifier votre cas au regard de la convention."),
("Les indemnités de départ à la retraite sont-elles imposables ?", "Les indemnités légales de départ à la retraite, déterminées conformément à la législation du travail, sont exonérées (CGI, art. 167, 5). La part qui dépasse le montant légal, prévue par une convention ou le contrat, est en principe imposable : faites-la vérifier par le centre des services fiscaux."),
],
sources=[CGI("art. 48, 60, 164, 167, 168, 180, 196, 275 et 277")],
voir=["impot-sur-le-revenu-bareme-parts", "trimf-taxe-representative-minimum-fiscal", "diaspora-senegalais-de-l-exterieur-impots"],
),

dict(
slug="dividendes-interets-epargne-impot", theme="particuliers-et-salaries",
court="Dividendes, intérêts, épargne : les taux",
h1="Dividendes, intérêts, comptes d'épargne : combien d'impôt est retenu",
title="Impôt sur dividendes et intérêts au Sénégal : 10 %, 8 %, 13 %, 16 %, 20 % (CGI art. 173, 203, 208)",
desc="Dividendes 10 %, intérêts de comptes bancaires 8 %, obligations 13 % ou 6 %, bons de caisse 20 % : les retenues à la source sur les revenus de capitaux mobiliers au Sénégal, et quand elles sont libératoires.",
arts="CGI, art. 83 à 110, 173, 203 à 211", statut="ok",
essentiel="Les revenus de capitaux mobiliers supportent une retenue à la source à des taux fixés par l'article 173 : 10 % sur les dividendes, 8 % sur les intérêts des comptes de dépôt bancaires, 13 % sur les obligations (6 % pour les obligations émises au Sénégal à au moins cinq ans), 15 % sur les lots, 16 % sur les autres revenus de créances et les jetons de présence, 20 % sur les bons de caisse. Pour les particuliers, ces retenues sont libératoires (art. 203 et 209).",
corps="""
<h2 id="taux">Les taux</h2>
<div class="table-defile"><table>
<thead><tr><th>Revenu</th><th>Retenue à la source</th></tr></thead>
<tbody>
<tr><td>Dividendes et produits des parts de sociétés soumises à l'IS</td><td>10 %</td></tr>
<tr><td>Intérêts des comptes de dépôt et comptes courants dans une banque, un SFD, la CDC, chez un agent de change</td><td>8 %</td></tr>
<tr><td>Revenus d'obligations</td><td>13 %</td></tr>
<tr><td>Obligations émises au Sénégal, échéance d'au moins cinq ans</td><td>6 %</td></tr>
<tr><td>Lots</td><td>15 %</td></tr>
<tr><td>Autres revenus de capitaux mobiliers : créances, prêts entre particuliers, jetons de présence</td><td>16 %</td></tr>
<tr><td>Intérêts des bons de caisse</td><td>20 %, libératoire de tous impôts</td></tr>
</tbody></table></div>
<p class="note-source">CGI, art. 173, 2.</p>

<h2 id="liberatoire">Une retenue libératoire</h2>
<ul>
<li>Pour les dividendes, la retenue opérée par la société est libératoire de l'impôt sur le revenu (art. 203, 2).</li>
<li>Pour les intérêts, la retenue est due dès le paiement ou l'inscription en compte, à la charge exclusive du créancier (art. 208). Pour les particuliers, elle est libératoire (art. 209).</li>
<li>Pour un particulier, les dividendes et intérêts ayant subi la retenue n'ont pas à être ajoutés à la déclaration de revenus (art. 203, 2, et 209). Pour les autres bénéficiaires, la retenue sur intérêts s'impute sur l'impôt dû (art. 209). Les plus-values de cession de titres réalisées sans passer par une société de gestion domiciliée au Sénégal restent à déclarer (art. 173, 2).</li>
</ul>

<h2 id="exoneres">Ce qui est exonéré</h2>
<p>Les intérêts des obligations et titres d'emprunt émis par l'État, les communes, la Banque de l'Habitat du Sénégal, la Banque Agricole, l'Agence française de développement et les coopératives sont exonérés d'impôt sur le revenu (art. 91).</p>

<h2 id="plus-values">Plus-values sur titres</h2>
<p>Les plus-values de cession de valeurs mobilières réalisées par l'intermédiaire d'une société de gestion domiciliée au Sénégal supportent une retenue de 25 %. Dans les autres cas, elles doivent être déclarées par le bénéficiaire (art. 173, 2).</p>

<h2 id="exemple">Exemple</h2>
<p>Ousmane reçoit 500 000 FCFA de dividendes d'une société sénégalaise : la société retient 50 000 FCFA et lui verse 450 000 FCFA. Son compte d'épargne bancaire lui rapporte 100 000 FCFA d'intérêts : la banque retient 8 000 FCFA.</p>
""" + attente("l'imposition des revenus de capitaux mobiliers"),
faq=[
("Je prête de l'argent à un ami contre intérêts. Suis-je imposable ?", "Oui. Les intérêts de créances entre particuliers relèvent des revenus de créances (art. 101), au taux de 16 % (art. 173). Lorsque le débiteur est domicilié au Sénégal et paie directement, c'est lui qui déclare et verse l'impôt (art. 109 et 110)."),
("Les gains de la loterie nationale sont-ils imposés comme des lots ?", "Les lots de la loterie nationale et des loteries autorisées sont exclus des bénéfices non commerciaux (art. 156). Les gains des joueurs supportent en revanche le prélèvement de 20 % créé par la loi n° 2025-17 (art. 212 quinquies)."),
],
sources=[CGI("art. 83 à 110, 156, 173, 203 à 211")],
voir=["impot-sur-le-revenu-bareme-parts", "jeux-de-hasard-lutte-droits-d-auteur", "declaration-annuelle-revenus-1er-mai"],
),

dict(
slug="declaration-annuelle-revenus-1er-mai", theme="particuliers-et-salaries",
court="Déclaration annuelle : qui doit la faire",
h1="Déclaration de revenus : qui doit la déposer, et avant quand",
title="Déclaration annuelle de revenus au Sénégal : avant le 1er mai, qui est concerné (CGI art. 59, 60, 196)",
desc="Salarié avec un seul employeur, plusieurs employeurs, revenus fonciers, départ du Sénégal, décès : qui doit déposer la déclaration annuelle de revenus au Sénégal, dans quel délai, et quand c'est facultatif.",
arts="CGI, art. 59 à 63, 196 et 197", statut="ok",
essentiel="La déclaration annuelle des revenus de l'année précédente doit être déposée avant le 1er mai (art. 60). Le salarié qui n'a que son salaire n'a pas à la faire : les retenues de son employeur sont libératoires (art. 59). Elle devient obligatoire en cas de plusieurs employeurs, de revenus non salariaux non soumis à prélèvement libératoire, de pension versée par un débiteur établi hors du Sénégal ou d'omission des retenues par l'employeur (art. 196).",
corps="""
<h2 id="qui">Qui doit déclarer</h2>
<ul>
<li>Tout contribuable passible de l'impôt sur le revenu dépose chaque année une déclaration de ses revenus de l'année précédente, par nature de revenus, avec les éléments du train de vie et les charges de famille (art. 60, 1).</li>
<li>Exception : si vos seuls revenus sont des traitements et salaires, les retenues effectuées sont libératoires (art. 59, 1).</li>
<li>La déclaration est obligatoire lorsque vous avez plusieurs employeurs, installés ou non au Sénégal, des revenus non salariaux non soumis à un prélèvement libératoire, une pension ou une rente versée par un débiteur établi hors du Sénégal, ou lorsque l'employeur n'a pas fait toutes les retenues (art. 196).</li>
<li>Si vous êtes domicilié au Sénégal et payé depuis l'étranger par un employeur établi hors du Sénégal, vous devez en outre calculer et verser vous-même l'impôt chaque mois, dans les délais applicables aux employeurs (art. 183, 2).</li>
</ul>

<h2 id="quand">Quand</h2>
<p>La déclaration, signée, est adressée au chef du service des impôts compétent <strong>avant le 1er mai</strong> de chaque année (art. 60, 3). Une déclaration séparée est produite pour les revenus des enfants mineurs dont vous avez la garde (art. 59).</p>

<h2 id="facultatif">Déclarer volontairement</h2>
<p>Un salarié peut demander à être imposé sur déclaration lorsque les retenues aboutissent à un impôt supérieur à celui du régime général, ou pour bénéficier des réductions d'impôt pour investissement au Sénégal ou dans des installations solaires ou éoliennes (art. 197 et 245 à 248). L'impôt retenu en trop peut être réclamé avant le 1er avril de l'année suivante (art. 187). Le salarié qui reçoit en une année des rappels couvrant plusieurs années peut demander leur répartition sur les quatre années antérieures (art. 171, 4).</p>

<h2 id="cas">Cas particuliers</h2>
<ul>
<li><strong>Départ définitif du Sénégal</strong> : déclaration provisoire dans les 10 jours qui précèdent le départ, complétable jusqu'à la fin du troisième mois de l'année suivante (art. 62).</li>
<li><strong>Décès</strong> : les ayants droit déclarent les revenus de l'année du décès dans les six mois (art. 63).</li>
<li><strong>Non-résidents</strong> imposables au Sénégal : désignation d'un représentant domicilié au Sénégal dans une note annexe (art. 60, 4).</li>
<li><strong>Revenu exceptionnel</strong>, comme la plus-value d'un fonds de commerce : possibilité de demander l'étalement, au plus tard le 30 avril de l'année suivante (art. 171).</li>
</ul>
""" + attente("les obligations déclaratives des particuliers"),
faq=[
("Je suis salarié et je loue un appartement. Dois-je déclarer ?", "Oui, si vos loyers ne sont pas soumis à un prélèvement libératoire : vous avez des revenus non salariaux (art. 196). Le propriétaire qui relève de la contribution globale foncière déclare ses loyers avant le 1er février (art. 79)."),
("Que risque-t-on à déclarer en retard ?", "Les pénalités et intérêts de retard du Livre des procédures s'appliquent (art. 665 et suivants)."),
],
sources=[CGI("art. 59 à 63, 79, 171, 183, 187, 196, 197 et 245 à 248")],
voir=["impot-sur-le-revenu-bareme-parts", "revenus-fonciers-loyers-cgf", "penalites-interets-de-retard"],
),

dict(
slug="diaspora-senegalais-de-l-exterieur-impots", theme="particuliers-et-salaries",
court="Diaspora : envois d'argent, loyers, retour",
h1="Sénégalais de l'extérieur : vos impôts au Sénégal, de l'envoi d'argent au retour",
title="Diaspora sénégalaise et impôts : fin de la taxe sur les transferts, loyers au pays, retour, pension (CGI)",
desc="Vous vivez hors du Sénégal : quels revenus y sont imposables, la fin de la taxe sur les transferts d'argent, vos loyers au pays, l'année de votre retour, votre pension étrangère. Les règles du CGI expliquées.",
arts="CGI, art. 48, 60, 61, 75, 176, 180, 201 et 395 à 399 ter", statut="ok",
essentiel="Si votre domicile fiscal est hors du Sénégal, seuls vos revenus de source sénégalaise y sont imposables, par exemple les loyers d'un bien situé au Sénégal (art. 48), avec au plus 1,5 part (art. 176). L'année de votre retour, seuls les revenus perçus à partir de votre arrivée sont imposés (art. 61). Depuis la loi de finances rectificative pour 2026, les transferts d'argent ne supportent plus la taxe de 0,5 % créée en 2025.",
corps="""
<h2 id="domicile">Où êtes-vous imposé</h2>
<ul>
<li>Avec un domicile fiscal au Sénégal, vous êtes imposable sur l'ensemble de vos revenus, d'où qu'ils viennent. Sans domicile fiscal au Sénégal, vous ne l'êtes que sur vos revenus de source sénégalaise (art. 48, II).</li>
<li>Le domicile fiscal est au Sénégal si vous y avez votre foyer d'habitation permanente ou votre séjour principal, si vous y exercez une activité professionnelle, sauf à prouver qu'elle y est accessoire, ou si vous y avez le centre de vos intérêts économiques (art. 48, III, 1).</li>
<li>Sont aussi considérés comme domiciliés au Sénégal les agents de l'État en poste à l'étranger qui n'y sont pas soumis à un impôt personnel sur l'ensemble de leurs revenus, ainsi que les personnes en congé hors du Sénégal au 1er janvier pour lesquelles le Sénégal demeure la résidence liée à leurs fonctions (art. 48, III, 2).</li>
<li>Ces règles s'appliquent sous réserve des conventions fiscales signées par le Sénégal (art. 48, I).</li>
</ul>

<h2 id="loyers">Vous louez un bien au Sénégal</h2>
<ul>
<li>Les loyers sont des revenus de source sénégalaise. Si les loyers bruts annuels ne dépassent pas 30 millions de FCFA, vous pouvez relever de la contribution globale foncière (art. 75).</li>
<li>Une retenue de 5 % du loyer brut hors taxes s'applique aux loyers payés par une personne qui agit dans le cadre de son activité professionnelle, par l'État, les collectivités, les établissements publics, les représentations diplomatiques et les organismes internationaux, ainsi qu'aux loyers payés par un locataire individuel. Si vous passez par une agence immobilière ou un gérant, c'est lui qui l'opère. Elle n'est pas obligatoire lorsque le loyer mensuel d'un même local est inférieur à 150 000 FCFA (art. 201). Elle n'est pas libératoire : elle vient en déduction de l'impôt dû sur votre déclaration (art. 200, 9, applicable par renvoi de l'art. 201, 3).</li>
<li>Si vous n'avez pas de résidence habituelle au Sénégal, vous joignez à votre déclaration une note annexe désignant un représentant domicilié au Sénégal, habilité à recevoir les communications de l'administration (art. 60, 4). Ce texte vise les personnes rattachées au Sénégal par l'article 48, III, 1 et 2 : pour un non-résident dont le domicile fiscal est à l'étranger, faites confirmer cette exigence par le centre des services fiscaux. Si vous avez opté pour la contribution globale foncière, vous déclarez le loyer brut annuel estimé avant le 1er février (art. 79).</li>
<li>Pour l'impôt sur le revenu, le nombre de parts est limité à 1,5 pour les non-résidents (art. 176).</li>
</ul>

<h2 id="transferts">Vous envoyez de l'argent</h2>
<p>D'octobre 2025 à novembre 2026, la loi n° 2025-17 taxait chaque transfert d'argent à 0,5 %, plafonné à 2 000 FCFA. La loi de finances rectificative pour 2026, mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026, a abrogé cette taxe (art. 395 à 399 ter). Les opérateurs de monnaie électronique paient à la place une contribution sur leur chiffre d'affaires. Vos envois ne supportent donc plus de taxe prélevée par l'État ; les commissions de l'opérateur restent les siennes.</p>

<h2 id="retour">Vous rentrez au Sénégal</h2>
<ul>
<li>L'année de votre installation, vous n'êtes imposé au Sénégal que sur les revenus dont vous avez disposé à partir de votre arrivée (art. 61).</li>
<li>Si vous vivez de pensions de source étrangère versées sur un compte en francs CFA au Sénégal, l'impôt sur ces pensions bénéficie d'une décote de 80 % (art. 60 et 180).</li>
</ul>
""" + attente("la situation des Sénégalais de l'extérieur"),
faq=[
("Mon frère au Sénégal reçoit 100 000 FCFA par Wave ou Orange Money. Y a-t-il une taxe ?", "Plus depuis la loi de finances rectificative pour 2026, qui a abrogé la taxe de 0,5 % sur les transferts. Seules les commissions de l'opérateur s'appliquent."),
("Je suis non-résident : dois-je déclarer mes loyers ?", "Oui. Vos loyers sont des revenus de source sénégalaise (art. 48). Si vous n'avez pas de résidence habituelle au Sénégal, vous joignez à votre déclaration une note annexe désignant un représentant domicilié au Sénégal, habilité à recevoir les communications de l'administration (art. 60, 4), sous réserve de confirmation de cette exigence pour un domicile fiscal étranger. Si vous avez opté pour la contribution globale foncière, vous déclarez le loyer brut annuel estimé avant le 1er février (art. 79)."),
],
sources=[CGI("art. 48, 60, 61, 75, 79, 176, 180, 200 et 201"), LFR26, L2025],
voir=["mobile-money-code-marchand-transferts-impots", "revenus-fonciers-loyers-cgf", "pension-retraite-impot-sur-le-revenu"],
),

dict(
slug="train-de-vie-revenu-minimum-imposable", theme="particuliers-et-salaries",
court="Le train de vie : revenu minimum imposable",
h1="Villa, piscine, voitures : quand le fisc calcule votre revenu d'après votre train de vie",
title="Taxation du train de vie au Sénégal : barème officiel résidence, piscine, voitures (CGI art. 169 et 170)",
desc="Le fisc sénégalais peut fixer un revenu imposable minimum d'après les signes extérieurs de richesse : 3 fois la valeur locative de la résidence, 500 000 FCFA par piscine, 2 à 3 millions par voiture. Barème et parades.",
arts="CGI, art. 60, 169 et 170", statut="ok",
essentiel="Sauf preuve contraire, votre revenu imposable ne peut être inférieur à une somme forfaitaire calculée d'après votre train de vie (art. 169) : trois fois la valeur locative réelle de vos résidences, 500 000 FCFA par piscine, 400 000 FCFA par employé de maison, de 2 à 3 millions de FCFA par voiture de tourisme selon la puissance. Ces éléments doivent figurer sur votre déclaration annuelle (art. 60).",
corps="""
<h2 id="bareme">Le barème</h2>
<div class="table-defile"><table>
<thead><tr><th>Élément du train de vie</th><th>Revenu forfaitaire annuel</th></tr></thead>
<tbody>
<tr><td>Résidence principale ou secondaire, au Sénégal ou ailleurs</td><td>3 fois la valeur locative réelle</td></tr>
<tr><td>Par piscine</td><td>500 000 FCFA</td></tr>
<tr><td>Gardien, cuisinier, jardinier et autres, par personne</td><td>400 000 FCFA</td></tr>
<tr><td>Voiture de tourisme de plus de 20 CV</td><td>3 000 000 FCFA</td></tr>
<tr><td>Voiture de 15 à 20 CV</td><td>2 500 000 FCFA</td></tr>
<tr><td>Voiture de moins de 15 CV</td><td>2 000 000 FCFA</td></tr>
</tbody></table></div>
<p>La base d'une voiture affectée principalement à un usage professionnel est réduite de moitié, pour un seul véhicule (art. 169). Le barème comprend aussi les bateaux de plaisance, les chevaux de course, les vergers, les avions de tourisme (20 000 000 FCFA) et les voyages à l'étranger, retenus pour leur coût réel augmenté de 75 000 FCFA par jour de séjour (art. 169).</p>

<h2 id="qui">Quels éléments comptent</h2>
<p>On retient les éléments dont ont disposé le contribuable, son ou ses conjoints sans revenus et les membres de la famille à charge vivant avec lui (art. 170).</p>

<h2 id="parade">Comment s'en défendre</h2>
<ul>
<li>Le barème s'applique « sauf justifications contraires » (art. 169). Le texte ne dresse pas la liste des preuves admises : en pratique, il s'agit de démontrer l'origine des ressources qui financent le train de vie, par exemple une épargne antérieure, un héritage ou des dons documentés, ce qui reste soumis à l'appréciation de l'administration.</li>
<li>Les revenus exonérés dont vous justifiez avoir disposé dans l'année sont déduits du revenu forfaitaire (art. 170).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Un contribuable occupe une villa dont la valeur locative réelle est de 6 000 000 FCFA par an, avec une piscine, un gardien et une voiture de 17 CV. Son revenu minimum est de 18 000 000 + 500 000 + 400 000 + 2 500 000 = 21 400 000 FCFA. S'il déclare moins, l'administration peut retenir ce montant, sauf preuve contraire.</p>
""" + attente("la taxation du train de vie"),
faq=[
("Le barème s'applique-t-il automatiquement ?", "Il fixe un minimum que l'administration peut opposer lorsque le revenu déclaré est inférieur, sauf justifications contraires du contribuable (art. 169)."),
],
sources=[CGI("art. 60, 169 et 170")],
voir=["declaration-annuelle-revenus-1er-mai", "controle-fiscal-verification-delais", "impot-sur-le-revenu-bareme-parts"],
),

dict(
slug="droits-de-timbre-passeport-permis-documents", theme="particuliers-et-salaries",
court="Timbres : passeport, permis, carte grise",
h1="Passeport, permis de conduire, carte grise : les droits de timbre fixés par le CGI",
title="Prix du timbre fiscal au Sénégal : passeport 20 000, permis 10 000, carte grise, quitus (CGI art. 524 à 535)",
desc="Passeport ordinaire 20 000 FCFA, permis de conduire 10 000 FCFA, attestation de NINEA et quitus fiscal 2 000 FCFA, carte de résident pour étranger 15 000 FCFA : les droits de timbre prévus par le CGI.",
arts="CGI, art. 524 à 535", statut="ok",
essentiel="Le CGI fixe les droits de timbre perçus sur de nombreux documents : 20 000 FCFA pour un passeport ordinaire et 40 000 FCFA pour un duplicata (art. 527), 10 000 FCFA pour le permis de conduire et l'examen (art. 525), 2 000 FCFA pour l'attestation de NINEA, le quitus fiscal ou la visite technique (art. 524). D'autres frais administratifs peuvent s'ajouter : le CGI ne fixe que la part fiscale.",
corps="""
<h2 id="tableau">Les principaux droits</h2>
<div class="table-defile"><table>
<thead><tr><th>Document</th><th>Droit (FCFA)</th><th>Article</th></tr></thead>
<tbody>
<tr><td>Passeport ordinaire, délivrance ou renouvellement</td><td>20 000</td><td>527</td></tr>
<tr><td>Duplicata de passeport ordinaire</td><td>40 000</td><td>527</td></tr>
<tr><td>Passeport spécial pèlerins (duplicata 4 000)</td><td>2 000</td><td>527</td></tr>
<tr><td>Examen du permis de conduire</td><td>10 000</td><td>525</td></tr>
<tr><td>Permis de conduire, extension, duplicata</td><td>10 000</td><td>525</td></tr>
<tr><td>Renouvellement et duplicata de carte grise</td><td>10 000</td><td>525</td></tr>
<tr><td>Permis de construire</td><td>10 000</td><td>525</td></tr>
<tr><td>Mise en circulation d'un véhicule, par cheval-vapeur (transport public : 1 000)</td><td>2 000</td><td>524</td></tr>
<tr><td>Visite technique</td><td>2 000</td><td>524</td></tr>
<tr><td>Attestation de NINEA</td><td>2 000</td><td>524</td></tr>
<tr><td>Quitus fiscal</td><td>2 000</td><td>524</td></tr>
<tr><td>Certificat d'habitabilité, carte consulaire, apostille</td><td>2 000</td><td>524</td></tr>
<tr><td>Carte d'identité d'étranger, original ou duplicata</td><td>15 000</td><td>533</td></tr>
<tr><td>Visa annuel de la carte d'identité d'étranger</td><td>10 000</td><td>533</td></tr>
<tr><td>Autorisation de lotir, agrément en douane</td><td>20 000</td><td>526</td></tr>
<tr><td>Permis de chasse / port d'armes</td><td>100 000 / 50 000</td><td>526 bis</td></tr>
</tbody></table></div>

<h2 id="paiement">Comment ils se paient</h2>
<p>Les modalités de perception des droits de délivrance et de visa sont fixées par arrêté du ministre chargé des Finances (art. 531). Le prix total d'un document peut comprendre d'autres frais que le droit de timbre, fixés par d'autres textes.</p>

<h2 id="especes">Paiement en espèces</h2>
<p>Le droit de timbre sur les paiements en espèces est une autre taxe : voir la fiche consacrée au timbre des quittances.</p>
""" + attente("les droits de timbre sur les documents administratifs"),
faq=[
("Le CGI dit 20 000 FCFA pour un passeport, mais on m'a demandé plus. Pourquoi ?", "Le CGI fixe le droit de timbre (art. 527). Le coût total demandé peut inclure d'autres frais de fabrication ou de service prévus par d'autres textes. Demandez le détail au guichet."),
],
sources=[CGI("art. 524 à 535")],
voir=["timbre-quittances-paiement-especes", "vehicules-vignette-taxe-importation", "quitus-fiscal-marches-publics-precompte-tva"],
),

# ------------------------------------------------------------------ EMPLOYEURS
dict(
slug="employeur-obligations-declaration-annuelle-salaires", theme="employeurs",
court="Employeur : la déclaration de janvier",
h1="Employeur : vos obligations fiscales sur les salaires, du mois au bilan de janvier",
title="Obligations fiscales de l'employeur au Sénégal : retenues, déclaration annuelle de janvier, sanctions (CGI)",
desc="Retenue de l'impôt sur le revenu et de la TRIMF, versement mensuel, état annuel des salaires à déposer en janvier, sanctions en cas de retard ou de défaut de versement : les obligations de l'employeur selon le CGI.",
arts="CGI, art. 181 à 199, 263 à 269, 275 à 282", statut="ok",
essentiel="L'employeur retient chaque mois l'impôt sur le revenu et la TRIMF sur les salaires, et verse en plus la contribution forfaitaire à sa charge (CFCE), sauf s'il relève de la contribution globale unique, qui en tient lieu (art. 134), ou d'une exonération des articles 263 et 264. Chaque année, en janvier, il remet aux services fiscaux un état nominatif des salaires et retenues de l'année précédente (art. 191). Une retenue non reversée l'expose à une pénalité de 50 % (art. 190 et 671).",
corps="""
<h2 id="mois">Chaque mois</h2>
<ul>
<li>Retenir l'impôt sur le revenu sur chaque salaire (art. 181 et suivants) et la TRIMF selon le barème de l'article 282.</li>
<li>Reverser l'impôt retenu, la TRIMF et la contribution forfaitaire à la charge des employeurs de 3 % de la masse salariale brute (art. 267) dans les quinze premiers jours du mois suivant, avec une déclaration datée et signée indiquant la période, les effectifs sénégalais et étrangers, les salaires versés et le total des retenues (art. 185, 186 et 268).</li>
<li>L'employeur qui relève de la contribution globale unique ne verse pas la CFCE séparément, la contribution globale en tient lieu (art. 134). Il en va de même en cas d'exonération des articles 263 et 264.</li>
<li>Les employeurs au réel simplifié ou à la contribution globale unique versent dans les quinze premiers jours de janvier, avril, juillet et octobre pour le trimestre écoulé. La même faculté existe lorsque les retenues mensuelles ne dépassent pas 20 000 FCFA (art. 185).</li>
</ul>

<h2 id="janvier">En janvier : l'état annuel des salaires</h2>
<p>Dans le courant du mois de janvier, tout employeur remet aux services fiscaux un état présentant, pour chaque personne employée l'année précédente (art. 191) :</p>
<ul>
<li>prénoms, nom, emploi, adresse et pièce d'identité ;</li>
<li>salaires bruts et évaluation des avantages en nature ;</li>
<li>période de paiement si elle est inférieure à l'année ;</li>
<li>situation de famille la plus favorable au salarié, au 1er janvier ou au 31 décembre (art. 191, 5) ;</li>
<li>impôts et taxes retenus à la source ;</li>
<li>allocations pour frais professionnels ;</li>
<li>pour les salariés mariés, l'état civil et l'employeur du conjoint.</li>
</ul>
<p>Le salarié marié qui ne communique pas ces renseignements perd la demi-part supplémentaire liée à sa situation (art. 191). Les payeurs de pensions ont la même obligation (art. 192).</p>
<p>Les entreprises d'au moins 300 salariés, celles qui ont plusieurs établissements sur le territoire et celles qui invoquent la force majeure peuvent obtenir, sur demande présentée en janvier, un mois supplémentaire (art. 191). Les retenues sur les salaires de décembre et les régularisations de l'année sont versées dans les délais de cet état (art. 186). L'employeur qui demande une exonération de CFCE joint à cet état le dossier prévu à l'article 263, 3.</p>

<h2 id="cession">Cession, cessation, décès</h2>
<p>En cas de cession ou de cessation, l'état est produit dans les dix jours (art. 194). En cas de décès de l'employeur, les héritiers le produisent dans les trois mois (art. 195).</p>
<p>Départ définitif d'un salarié du Sénégal : l'employeur régularise l'impôt au cours de l'année et remet au salarié une attestation de régularisation visée par l'administration fiscale, faute de quoi il est redevable du complément de droits (art. 187).</p>

<h2 id="sanctions">Sanctions</h2>
<ul>
<li>Retenue non effectuée ou insuffisante : l'employeur devient personnellement redevable des sommes non retenues, qu'il peut récupérer sur ses salariés, et il encourt la pénalité de l'article 671, qu'il ne peut en aucun cas récupérer sur eux (art. 188, 1).</li>
<li>Versement spontané mais tardif : intérêt de retard (art. 189 et 665).</li>
<li>Retenue opérée mais non versée : poursuite personnelle pour la somme retenue et pénalité de l'article 671 (art. 190).</li>
<li>Salaires non déclarés : sanctions des articles 665, 666 et 671, sans empêcher l'imposition des salariés (art. 193).</li>
<li>Ces sanctions valent aussi pour la TRIMF (art. 199).</li>
</ul>
""" + projet("<p>Le projet de nouveau CGI annonce l'exclusion des salaires des moins de 30 ans de l'assiette de la contribution forfaitaire à la charge des employeurs. Le texte n'est pas public : les conditions seront connues à sa publication.</p>"),
faq=[
("Je n'ai qu'une employée de maison. Suis-je concerné ?", "L'article 191 vise tout particulier, toute société ou association qui a occupé des personnes au cours de l'année. Pour un employeur particulier, rapprochez-vous du centre des services fiscaux pour connaître les modalités pratiques."),
("La pénalité pour une retenue non reversée est-elle lourde ?", "Oui : la pénalité de l'article 671 s'ajoute aux sommes retenues que l'employeur doit reverser personnellement (art. 190). Voir la fiche sur les pénalités."),
],
sources=[CGI("art. 134, 181 à 199, 263 à 269 et 275 à 282"), MEFP],
voir=["salaires-moins-de-30-ans-contribution-forfaitaire", "trimf-taxe-representative-minimum-fiscal", "penalites-interets-de-retard"],
),

# ------------------------------------------------------------------ PETITES ENTREPRISES ET INDÉPENDANTS
dict(
slug="independant-quel-regime-imposition", theme="petites-entreprises-et-independants",
court="Indépendant : quel régime d'imposition ?",
h1="Indépendant : CGU, réel simplifié, réel normal ou BNC, quel régime pour vous ?",
title="Régimes d'imposition au Sénégal : CGU jusqu'à 50 M, réel simplifié 50 à 100 M, réel normal, BNC (CGI)",
desc="Commerçant, artisan, prestataire, profession libérale : votre régime d'imposition au Sénégal dépend de votre chiffre d'affaires et de votre activité. Seuils de 50 et 100 millions, exclusions, options, délais.",
arts="CGI, art. 117 à 136 et 156 à 163", statut="ok",
essentiel="Une personne physique qui vend ou rend des services relève de la contribution globale unique jusqu'à 50 millions de FCFA de chiffre d'affaires TTC (art. 135), du réel simplifié entre 50 et 100 millions (art. 130) et du réel normal au-delà (art. 126). Les professions libérales relèvent des bénéfices non commerciaux, toujours au régime de la déclaration contrôlée (art. 160). Les activités immobilières relèvent du réel normal quel que soit le chiffre d'affaires (art. 126).",
corps="""
<h2 id="tableau">Le tableau de décision</h2>
<div class="table-defile"><table>
<thead><tr><th>Votre situation</th><th>Régime</th><th>Article</th></tr></thead>
<tbody>
<tr><td>Commerce, artisanat, services, chiffre d'affaires TTC jusqu'à 50 millions</td><td>Contribution globale unique</td><td>135</td></tr>
<tr><td>Chiffre d'affaires TTC entre 50 et 100 millions</td><td>Bénéfice réel simplifié</td><td>130</td></tr>
<tr><td>Chiffre d'affaires TTC supérieur à 100 millions</td><td>Bénéfice réel normal</td><td>126</td></tr>
<tr><td>Marchand de biens, lotisseur, vente, location ou gestion d'immeubles</td><td>Bénéfice réel normal, sans seuil</td><td>126 et 136</td></tr>
<tr><td>Profession libérale, charges et offices</td><td>Bénéfices non commerciaux, déclaration contrôlée</td><td>156 et 160</td></tr>
</tbody></table></div>

<h2 id="changer">Changer de régime</h2>
<ul>
<li>Le contribuable relevant de la CGU peut opter pour le réel simplifié ou le réel normal en le notifiant au service des impôts au plus tard le 31 janvier ; l'option est totale et irrévocable et prend effet au 1er janvier de l'année (art. 138).</li>
<li>Le contribuable au réel simplifié peut opter pour le réel normal avant le 30 avril ; l'option vaut à partir du 1er janvier de l'année et ne peut être révoquée qu'après trois exercices (art. 127).</li>
<li>Si le chiffre d'affaires baisse, on ne redescend de régime qu'après trois exercices consécutifs sous le seuil (art. 126 et 130).</li>
<li>Les seuils sont ajustés au prorata du temps d'exploitation l'année du début ou de la fin d'activité (art. 130).</li>
</ul>

<h2 id="declaration">Déclarer</h2>
<ul>
<li>Réel normal et réel simplifié : déclaration du résultat au plus tard le 30 avril de l'année suivant la clôture, avec les documents de l'article 31 (art. 129 et 133).</li>
<li>Bénéfices non commerciaux : déclaration avant le 30 avril, avec recettes, dépenses, bilan et compte de résultat (art. 161).</li>
<li>CGU : déclaration avant le 1er mars (art. 147).</li>
</ul>
""" + projet("<p>Selon le ministère des Finances, le projet de nouveau CGI encouragerait la formalisation des activités informelles et le paiement de l'impôt par téléphone, et créerait une contribution globale agricole. Les seuils et taux des régimes ne sont pas publiés. Voir la fiche consacrée au secteur informel.</p>"),
faq=[
("Je suis consultant indépendant. Puis-je être à la CGU ?", "Non, si votre activité relève des bénéfices non commerciaux : la CGU ne s'applique pas aux professions non commerciales (art. 136). Vous relevez de la déclaration contrôlée (art. 160)."),
("Je loue deux appartements meublés. Quel régime ?", "Les personnes physiques réalisant des opérations de location d'immeubles relèvent du réel normal (art. 126, b) et sont exclues de la CGU (art. 136). Les loyers d'immeubles nus relèvent des revenus fonciers : voir la fiche sur les loyers."),
],
sources=[CGI("art. 117 à 138 et 156 à 163"), MEFP],
voir=["contribution-globale-unique-cgu", "regimes-imposition-entreprises-reel", "professions-liberales-bnc-declaration-controlee"],
),

dict(
slug="professions-liberales-bnc-declaration-controlee", theme="petites-entreprises-et-independants",
court="Professions libérales : la déclaration contrôlée",
h1="Professions libérales : comment votre bénéfice est calculé et déclaré",
title="BNC Sénégal : professions libérales, déclaration contrôlée avant le 30 avril, dépenses déductibles (CGI art. 156 à 163)",
desc="Avocat, médecin, consultant, architecte, formateur : vos bénéfices non commerciaux au Sénégal. Recettes, dépenses déductibles, déclaration contrôlée avant le 30 avril, livre journal et conservation 10 ans.",
arts="CGI, art. 156 à 163", statut="ok",
essentiel="Les bénéfices des professions libérales sont des bénéfices non commerciaux (art. 156). Ils sont égaux aux recettes encaissées moins les dépenses nécessitées par la profession (art. 157), toujours au régime de la déclaration contrôlée (art. 160). La déclaration est déposée avant le 30 avril (art. 161), et un livre journal des recettes doit être tenu, avec les pièces conservées dix ans (art. 162).",
corps="""
<h2 id="champ">Qui est concerné</h2>
<p>Les professions libérales, les charges et offices dont les titulaires ne sont pas commerçants, et toutes les sources de profit qui ne relèvent pas d'une autre catégorie (art. 156). Sont aussi concernées les marges réalisées occasionnellement sur des transactions immobilières spéculatives.</p>

<h2 id="calcul">Le bénéfice</h2>
<ul>
<li>Recettes totales moins dépenses nécessitées par l'exercice de la profession (art. 157, 1).</li>
<li>Sont notamment déductibles : le loyer des locaux professionnels, les amortissements, certains dons à des organismes reconnus d'utilité publique dans la limite de 5 ‰ des recettes (art. 157, 2).</li>
<li>Les charges de personnel et les impôts professionnels autres que l'impôt sur le revenu sont aussi déductibles (art. 157, 2, d et e).</li>
<li>Les gains ou pertes sur les éléments d'actif professionnels et les indemnités de cessation d'activité sont pris en compte.</li>
<li>Si les dépenses dépassent les recettes, l'excédent est reporté sur les bénéfices des trois années suivantes (art. 157, 3).</li>
<li>Sur option exercée avant le 1er février, le bénéfice peut être calculé sur les créances acquises plutôt que sur les recettes encaissées (art. 159).</li>
</ul>

<h2 id="declaration">La déclaration contrôlée</h2>
<p>Avant le 30 avril, vous adressez une déclaration indiquant notamment vos recettes brutes, le détail de vos dépenses, le bilan et le compte de résultat, les services rendus à des entreprises, vos employés et leurs salaires, vos véhicules, vos loyers et votre contribution économique locale (art. 161).</p>

<h2 id="registres">Les registres</h2>
<p>Un livre journal détaillant les recettes, un registre des immobilisations et toutes les pièces justificatives, conservés jusqu'à la fin de la dixième année suivant l'encaissement ou le paiement (art. 162).</p>

<h2 id="retenue">La retenue de 5 % sur vos honoraires</h2>
<p>La retenue de 5 % de l'article 200 s'applique, pour les factures d'au moins 25 000 FCFA, aux exploitants individuels qui ne sont pas effectivement imposés d'après leur bénéfice réel ; ceux qui le sont peuvent y opter de façon irrévocable (art. 200, 3 et 6). La question de savoir si la déclaration contrôlée des professions libérales est un régime de bénéfice réel au sens de ce texte n'est pas tranchée par le Code : renseignez-vous auprès de votre centre des impôts. Lorsque la retenue est opérée, elle s'impute sur l'impôt sur le revenu dû en fin d'année, et l'excédent est restituable sur réclamation avant le 1er avril de l'année suivante (art. 200, 9). Voir la fiche dédiée à la retenue sur les professions libérales.</p>
""" + projet("<p>Selon le ministère des Finances, le projet de nouveau CGI élargirait les retenues à la source sur les honoraires des professions libérales, la déclaration annuelle étant maintenue. Les taux et les professions visées ne sont pas publiés.</p>"),
faq=[
("Mes frais de véhicule sont-ils déductibles ?", "Les dépenses nécessitées par l'exercice de la profession sont déductibles (art. 157). La part privée d'un véhicule ne l'est pas. Gardez les justificatifs et une trace de l'usage professionnel."),
],
sources=[CGI("art. 156 à 163 et 200"), MEFP],
voir=["professions-liberales-retenue-a-la-source", "independant-quel-regime-imposition", "contribution-economique-locale-cel"],
),

dict(
slug="declaration-existence-ninea-obligations", theme="petites-entreprises-et-independants",
court="Déclaration d'existence et NINEA",
h1="Vous démarrez une activité : déclaration d'existence, NINEA et premières obligations",
title="Déclaration d'existence et NINEA au Sénégal : délai de 20 jours, comptabilité, conservation 10 ans (CGI)",
desc="Créer une activité au Sénégal : déclaration d'existence dans les 20 jours, NINEA obligatoire sur les factures, comptabilité OHADA, conservation des pièces 10 ans, registre des bénéficiaires effectifs. Ce que dit le CGI.",
arts="CGI, art. 328, 446, 447, 524, 633 à 637", statut="ok",
essentiel="Tout contribuable doit souscrire une déclaration d'existence dans les 20 jours de l'ouverture de son établissement ou du début de son activité (art. 633). Tout assujetti à un impôt indirect doit être identifié par un NINEA (art. 446), qui figure sur ses factures (art. 447). La comptabilité suit le système OHADA, en français (art. 635), et les pièces sont conservées dix ans (art. 637).",
corps="""
<h2 id="existence">La déclaration d'existence</h2>
<ul>
<li>Dans les <strong>20 jours</strong> qui suivent l'ouverture de l'établissement ou le commencement de l'exploitation (art. 633, I).</li>
<li>Adressée au chef du service des impôts par lettre recommandée en double exemplaire.</li>
<li>Elle indique l'identité ou la raison sociale, l'adresse, la profession, les comptes bancaires et l'emplacement des établissements, avec copie des statuts, du registre de commerce et du bail le cas échéant.</li>
<li>Les personnes morales identifient leurs bénéficiaires effectifs (détention de plus de 25 % ou contrôle effectif), tiennent un registre à leur siège et déclarent ces informations à l'administration sur formulaire : lors de la déclaration d'existence, lors de chaque déclaration annuelle de résultat et dans les quinze jours de tout changement (art. 633, I). Tout manquement est puni d'une amende de 10 000 000 FCFA, due autant de fois qu'il manque de renseignements (art. 667, III, e).</li>
<li>Tout changement dans les caractéristiques de l'exploitation et toute modification de la propriété effective d'une personne morale se déclarent dans les mêmes conditions (art. 633, III).</li>
</ul>

<h2 id="ninea">Le NINEA</h2>
<p>Tout contribuable doit disposer d'un NINEA valide avant d'exercer toute activité, même exonérée, soumise à une obligation de déclaration fiscale (art. 633, IV). Les assujettis à un impôt indirect, comme la TVA, sont en outre tenus de s'identifier par ce Numéro d'identification national des entreprises et associations (art. 446). La facture mentionne le nom, l'adresse et le NINEA du fournisseur, un numéro unique chronologique et continu, les taxes exigibles avec leur taux, la taxe spécifique le cas échéant, le prix toutes taxes comprises et, en cas d'exonération, la disposition qui la fonde (art. 447, I). Les assujettis doivent délivrer une facture électronique selon les modalités fixées par arrêté (art. 447, II, issu de la loi de finances pour 2025). L'attestation de NINEA supporte un droit de timbre de 2 000 FCFA (art. 524). Les démarches d'immatriculation elles-mêmes relèvent d'autres textes que le CGI.</p>

<h2 id="cel">Contribution économique locale</h2>
<p>Si votre activité relève de la contribution économique locale, vous la déclarez par écrit dans les 30 jours de l'ouverture (art. 328).</p>

<h2 id="comptabilite">Comptabilité et conservation</h2>
<ul>
<li>Comptabilité conforme au système comptable OHADA, tenue et présentée en français (art. 635).</li>
<li>Livres, registres, déclarations, factures et pièces conservés <strong>dix ans</strong>, y compris sous forme électronique (art. 637).</li>
<li>Toutes les déclarations doivent être déposées dans les délais, même en cas d'exonération (art. 634).</li>
</ul>
""" + attente("les obligations de déclaration d'existence"),
faq=[
("Un faux NINEA sur une facture est-il grave ?", "Oui. La mention délibérée et répétée d'un faux NINEA sur une facture, une déclaration ou un document en tenant lieu est punie d'une amende de 5 000 000 FCFA, de même que le défaut de comptabilité conforme ; ces amendes sont doublées en cas de récidive (art. 668)."),
("Je suis à la CGU : dois-je faire une déclaration d'existence ?", "Oui. L'obligation de l'article 633 vise tout contribuable, quel que soit son régime."),
],
sources=[CGI("art. 328, 446, 447, 524, 633 à 637, 667 et 668")],
voir=["independant-quel-regime-imposition", "creer-une-societe-droits-d-enregistrement-statuts", "quitus-fiscal-marches-publics-precompte-tva"],
),

dict(
slug="contribution-economique-locale-cel", theme="petites-entreprises-et-independants",
court="La contribution économique locale (CEL)",
h1="Contribution économique locale : ce que votre entreprise paie à la commune",
title="CEL Sénégal : valeur locative 15 % ou 20 %, valeur ajoutée 1 %, minimum 0,15 % du CA (CGI art. 320 à 342)",
desc="La contribution économique locale remplace la patente : 15 % ou 20 % de la valeur locative des locaux, 1 % de la valeur ajoutée avec un minimum de 0,15 % du chiffre d'affaires. Qui la paie, déclarations du 31 janvier et du 30 avril.",
arts="CGI, art. 320 à 342", statut="ok",
essentiel="La contribution économique locale est due aux communes par les personnes qui exercent une activité et relèvent d'un régime du bénéfice réel (art. 320). Elle comprend une contribution sur la valeur locative des locaux professionnels, de 15 % pour les locaux loués et 20 % pour ceux inscrits au bilan (art. 330), et une contribution de 1 % sur la valeur ajoutée, au minimum 0,15 % du chiffre d'affaires (art. 337) ; pour les redevables au réel simplifié, elle se limite à ce minimum (art. 337, 7).",
corps="""
<h2 id="qui">Qui la paie</h2>
<ul>
<li>Toute personne exerçant au Sénégal un commerce, une industrie ou une profession et soumise à un régime du bénéfice réel (art. 320).</li>
<li>Les contribuables à la contribution globale unique n'y sont pas soumis : la CGU en tient lieu (art. 134).</li>
<li>Les salariés sont hors champ. Plusieurs exonérations existent : État et collectivités, cultivateurs pour leurs récoltes, coopératives qui ne traitent qu'avec leurs adhérents, écoles privées légalement constituées (art. 322). Les établissements publics exerçant une activité industrielle ou commerciale restent imposables (art. 322, 1).</li>
<li>Sont aussi exonérées les entreprises exportatrices bénéficiant de l'article 253, sur justification des exportations jointe à la déclaration d'ouverture (art. 324), les titulaires de titres de recherche minière ou pétrolière (art. 323) et, pour la seule contribution sur la valeur ajoutée, les systèmes financiers décentralisés (art. 335, 2).</li>
</ul>

<h2 id="valeur-locative">1. La contribution sur la valeur locative</h2>
<ul>
<li>Base : la valeur locative des locaux, installations et terrains professionnels, hors partie servant de logement (art. 329). Pour un local loué, c'est le loyer facturé, sans pouvoir être inférieur à la valeur obtenue par comparaison avec des locaux au loyer connu (art. 329, 2).</li>
<li>Taux : <strong>15 %</strong> pour les locaux loués ou occupés gratuitement, <strong>20 %</strong> pour ceux inscrits au bilan (art. 330).</li>
<li>Déclaration au plus tard le <strong>31 janvier</strong> (art. 333). Elle revient à la commune où sont situés les locaux (art. 331).</li>
<li>En cas de cessation, la contribution n'est pas due pour les mois suivants si une demande de réduction est faite dans le mois. En cas de cession ou de location-gérance en cours d'année, elle reste due pour l'année entière par le cédant ou l'exploitant initial (art. 334).</li>
</ul>

<h2 id="valeur-ajoutee">2. La contribution sur la valeur ajoutée</h2>
<ul>
<li>Base : la valeur ajoutée de l'année précédente, produits moins charges admises (art. 336), plafonnée à 70 % du chiffre d'affaires (art. 336, 4).</li>
<li>Taux : <strong>1 %</strong>, avec un minimum de <strong>0,15 %</strong> du chiffre d'affaires, ramené à 0,075 % pour les secteurs à faible marge ou à prix réglementés (art. 337).</li>
<li>Pour les redevables au réel simplifié, la contribution sur la valeur ajoutée est limitée à la contribution minimale, soit 0,15 % du chiffre d'affaires de l'année précédente, ou 0,075 % dans les secteurs à faible marge ou à prix réglementés (art. 337, 2, 3 et 7).</li>
<li>Pas exigible l'année de création ; due en totalité l'année de cessation (art. 338).</li>
<li>Déclaration au plus tard le <strong>30 avril</strong>, paiement au plus tard le <strong>31 juillet</strong> (art. 341 et 342).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Une SARL loue ses bureaux 600 000 FCFA par mois, soit 7 200 000 FCFA par an : contribution sur la valeur locative de 15 %, soit 1 080 000 FCFA. Sa valeur ajoutée de l'année précédente est de 40 000 000 FCFA pour un chiffre d'affaires de 150 000 000 FCFA : 1 % donne 400 000 FCFA, au-dessus du minimum de 0,15 % (225 000 FCFA). Elle paie donc 400 000 FCFA au titre de la valeur ajoutée.</p>
""" + attente("la contribution économique locale"),
faq=[
("La CEL a-t-elle remplacé la patente ?", "Le CGI en vigueur ne parle plus de patente : la contribution économique locale est perçue au profit des communes sur la valeur locative et la valeur ajoutée (art. 320 et 321)."),
("Je crée mon entreprise en cours d'année. Que dois-je ?", "Déclarer l'activité dans les 30 jours (art. 328). La contribution sur la valeur locative est calculée au prorata (art. 332). Celle sur la valeur ajoutée n'est pas due l'année de création (art. 338)."),
],
sources=[CGI("art. 134 et 320 à 342")],
voir=["independant-quel-regime-imposition", "contribution-globale-unique-cgu", "declaration-existence-ninea-obligations"],
),

dict(
slug="creer-une-societe-droits-d-enregistrement-statuts", theme="petites-entreprises-et-independants",
court="Créer une société : enregistrement des statuts",
h1="Créer une société : combien coûte l'enregistrement des statuts",
title="Enregistrement des statuts au Sénégal : droit fixe 10 000 FCFA jusqu'à 100 M, 1 % au-delà (CGI art. 464, 471, 472)",
desc="Constitution de SARL, SAS ou GIE au Sénégal : droit fixe de 10 000 FCFA si le capital ne dépasse pas 100 millions, 1 % au-delà, délai d'un mois, cas des apports d'immeubles. Les règles du CGI.",
arts="CGI, art. 464, 468, 471 et 472", statut="ok",
essentiel="Les actes de constitution de société ou de GIE doivent être enregistrés dans le mois (art. 464). S'ils ne comportent ni obligation, ni libération, ni transmission de biens entre associés, ils supportent un droit fixe de 10 000 FCFA lorsque le capital est au plus de 100 millions (art. 471, II) et un droit de 1 % au-delà (art. 472, V). Un apport d'immeuble est soumis à des règles particulières.",
corps="""
<h2 id="delai">Le délai</h2>
<p>Les actes de constitution, prorogation et dissolution des sociétés et GIE, et ceux qui constatent les augmentations ou réductions de capital, sont enregistrés dans le délai d'<strong>un mois</strong> à compter de leur date (art. 464, I, B, 3).</p>

<h2 id="tarif">Le tarif</h2>
<div class="table-defile"><table>
<thead><tr><th>Acte</th><th>Droit</th><th>Article</th></tr></thead>
<tbody>
<tr><td>Constitution ou prorogation, capital jusqu'à 100 millions, sans obligation ni libération ni transmission entre associés</td><td>10 000 FCFA (droit fixe)</td><td>471, II</td></tr>
<tr><td>Même acte, capital supérieur à 100 millions ; augmentation qui porte le capital au-delà de 100 millions</td><td>1 %</td><td>472, V, 2</td></tr>
<tr><td>Fusion, scission, apport partiel d'actif, sous conditions</td><td>50 000 FCFA (droit fixe)</td><td>471, III</td></tr>
<tr><td>Apport immobilier qui ne donne pas lieu au droit de mutation</td><td>2 % en plus du droit sur l'apport, ou 1 % avec engagement de conservation dix ans</td><td>472, IV et V</td></tr>
</tbody></table></div>
<p>Pour les actes de formation et de prorogation, le droit proportionnel se calcule sur le montant total des apports mobiliers et immobiliers, déduction faite du passif (art. 468, 12). Les actes de constitution, de prorogation, de dissolution et de modification du capital sont exonérés de droit de timbre (art. 514 bis, 12).</p>
<p>Selon la circulaire n° 0000504 du 15 janvier 2016, une augmentation de capital qui laisse le capital à 100 millions ou moins ne supporte qu'un droit fixe. Le droit proportionnel est liquidé sur la fraction du nouveau capital qui excède 100 millions (exemple de la circulaire : capital porté de 10 à 250 millions, base de 150 millions), primes d'émission ou d'apport comprises. Le montant du droit fixe applicable aujourd'hui est à faire confirmer par le bureau de l'enregistrement.</p>

<h2 id="ensuite">Juste après</h2>
<p>La société souscrit sa déclaration d'existence dans les 20 jours du début de son activité (art. 633) et tient le registre de ses bénéficiaires effectifs.</p>

<h2 id="exemple">Exemple</h2>
<p>Trois associés créent une SARL au capital de 5 000 000 FCFA, apports en numéraire. L'enregistrement des statuts coûte 10 000 FCFA. Avec un capital de 200 000 000 FCFA, le droit serait de 1 %, soit 2 000 000 FCFA.</p>
""" + attente("les droits d'enregistrement des actes de société"),
faq=[
("Les cessions de parts sociales sont-elles taxées ?", "Oui. Les cessions d'actions, de parts sociales et d'obligations sont enregistrées dans le mois (art. 464, I, B, 1) au taux de 1 % (art. 472, V, 8), sur la valeur vénale ou sur le prix stipulé s'il est supérieur (art. 468, 17). Les cessions d'actions ou de parts qui confèrent à leurs possesseurs la propriété ou la jouissance d'immeubles sont taxées comme des ventes de ces immeubles, et les cessions d'actions d'apport pendant la période de non-négociabilité comme des cessions des biens apportés (art. 472, V, 8). Voir la fiche sur les droits d'enregistrement."),
],
sources=[CGI("art. 464, 468, 471, 472, 514 bis et 633")],
voir=["declaration-existence-ninea-obligations", "droits-enregistrement-vente-immeuble", "independant-quel-regime-imposition"],
),

dict(
slug="bail-enregistrement-droit-2-pour-cent", theme="immobilier-et-patrimoine",
court="Bail : l'enregistrement à 2 %",
h1="Bail d'habitation ou commercial : l'enregistrement et son droit de 2 %",
title="Enregistrement d'un bail au Sénégal : droit de 2 %, base, délai d'un mois, cession de droit au bail (CGI)",
desc="Un bail d'immeuble ou de fonds de commerce à durée limitée supporte un droit d'enregistrement de 2 % sur le prix et les charges. Délai, base, bail à vie, résiliation, cession de pas-de-porte : les règles du CGI.",
arts="CGI, art. 464, 468, 471 et 472", statut="ok",
essentiel="Les baux, sous-baux et prorogations de baux d'immeubles et de fonds de commerce à durée limitée sont enregistrés au taux de 2 % (art. 472, IV, 6), calculé sur le prix augmenté des charges imposées au preneur (art. 468, 5), le paiement étant fractionné par périodes triennales (art. 510). Les baux à durée illimitée et les baux à vie ont des règles propres. La résiliation d'un bail supporte un droit fixe (art. 471).",
corps="""
<h2 id="taux">Le taux et la base</h2>
<ul>
<li><strong>2 %</strong> pour les baux, sous-baux et prorogations de baux d'immeubles, de fonds de commerce et d'autres biens meubles, lorsque la durée est limitée (art. 472, IV, 6).</li>
<li>Base : le prix du bail augmenté des charges imposées au preneur (art. 468, 5).</li>
<li>Bail à durée illimitée : base de 20 fois le prix et les charges annuels ; bail à vie : 10 fois (art. 468, 5). Les baux d'immeubles à vie ou à durée illimitée relèvent du taux de 5 % (art. 472, II, 8).</li>
<li>Les baux d'immeubles domaniaux et les concessions sur le domaine public sont aussi à 2 % (art. 472, IV, 7).</li>
</ul>

<h2 id="delai">Le délai</h2>
<p>Un bail écrit s'enregistre dans le mois de sa date ou de l'entrée en possession (art. 464, I, B, 1). À défaut de bail écrit, la location fait l'objet d'une déclaration trimestrielle, dans les vingt premiers jours de janvier, avril, juillet et octobre, déposée par le propriétaire au service de l'enregistrement du lieu de l'immeuble (art. 464, I, C, 3, et 487 à 490). Le texte du B, 1 vise aussi les conventions verbales, ce qui recoupe le C, 3 : nous retenons la lecture ci-dessus, à faire confirmer par le bureau de l'enregistrement. Le déclarant paie les droits, sauf recours contre le locataire (art. 490).</p>

<h2 id="pas-de-porte">Cession de droit au bail ou pas-de-porte</h2>
<p>La cession d'un droit au bail, qu'on l'appelle pas-de-porte ou indemnité de départ, est taxée à 5 % (art. 472, II, 3), sur la somme stipulée ou la valeur vénale du droit cédé (art. 468, 8).</p>

<h2 id="resiliation">Résiliation</h2>
<p>Les résiliations de baux de biens de toute nature sont enregistrées au droit fixe de 5 000 FCFA (art. 471, I, 10).</p>

<h2 id="fractionnement">Un paiement fractionné</h2>
<p>Le droit est fractionné d'office (art. 510, II) : pour un bail à durée fixe, en autant de paiements qu'il y a de périodes triennales ; pour un bail à périodes, en autant de paiements que de périodes. Seul le droit de la première période est acquitté à l'enregistrement. Le suivant est payé dans le mois du commencement de la nouvelle période, par le propriétaire ou le locataire. Une location d'immeuble de moins d'un an non renouvelable est taxée sur sa durée.</p>

<h2 id="exemple">Exemple</h2>
<p>Un bail commercial de trois ans à 300 000 FCFA par mois, sans charges supplémentaires : le prix de la période est de 10 800 000 FCFA. À 2 %, le droit est de 216 000 FCFA, acquitté à l'enregistrement. Pour un bail de neuf ans aux mêmes conditions, ce même montant est payé à l'enregistrement, puis de nouveau au début de la quatrième et de la septième année (art. 510, II).</p>
""" + attente("l'enregistrement des baux"),
faq=[
("Qui paie le droit d'enregistrement du bail ?", "Entre les parties, les droits d'un acte qui ne transmet pas la propriété sont supportés par celles auxquelles l'acte profite (art. 463). Envers l'administration, le bailleur et le locataire sont solidaires du paiement (art. 655, 5) : le Trésor peut réclamer la totalité à l'un ou à l'autre, quelle que soit la clause du bail. Pour une location verbale, le propriétaire déclarant paie, sauf recours contre le locataire (art. 490)."),
],
sources=[CGI("art. 463, 464, 468, 471, 472, 487 à 490, 510 et 655")],
voir=["droits-enregistrement-vente-immeuble", "revenus-fonciers-loyers-cgf", "retenues-a-la-source-prestataires-loyers"],
),

# ------------------------------------------------------------------ ENTREPRISES ET TVA
dict(
slug="tva-a-l-importation-douane", theme="entreprises-et-tva",
court="TVA à l'importation",
h1="Vous importez : comment la TVA et les autres taxes sont calculées à la douane",
title="TVA à l'importation au Sénégal : base, 18 %, acompte de 3 %, téléphones (CGI art. 368, 220, 449)",
desc="TVA à l'importation au Sénégal : base égale à la valeur en douane plus les droits, taux de 18 %, perception par la douane, acompte d'impôt de 3 % sur les produits de consommation, téléphones visés par la loi n° 2025-18.",
arts="CGI, art. 220, 361, 368, 369 et 449 ; loi n° 2025-18", statut="ok",
essentiel="À l'importation, la TVA de 18 % est calculée sur la valeur en douane augmentée des droits et taxes liquidés par la douane, hors droits d'enregistrement et TVA (art. 368 et 369). Elle est liquidée par la douane avec les droits de douane (art. 449). Les importations de produits de consommation supportent en plus un acompte d'impôt sur le revenu ou sur les sociétés de 3 % (art. 220). La loi n° 2025-18 a modifié l'article 7 de la loi RUTEL : les téléphones qu'elle vise sont recherchés en paiement des droits et taxes à l'importation et de la TVA.",
corps="""
<h2 id="base">La base</h2>
<p>La valeur en douane, augmentée des droits et taxes de toute nature liquidés par la douane au profit de l'État, à l'exclusion des droits d'enregistrement et de la TVA elle-même (art. 368). Les services compris dans la valeur en douane sont taxés avec les biens.</p>

<h2 id="perception">Qui la perçoit</h2>
<p>La TVA à l'importation est liquidée par l'administration des Douanes, en même temps que les droits de douane et les taxes spécifiques, au vu de la déclaration de mise à la consommation, qui porte le NINEA de l'importateur assujetti (art. 449). Elle est ensuite déductible pour l'assujetti, au titre du mois de son acquittement (art. 379).</p>

<h2 id="exonerations">Importations exonérées</h2>
<ul>
<li>Les biens dont la livraison est exonérée au Sénégal (art. 361, 12).</li>
<li>Les biens placés sous un régime douanier suspensif et les services liés au transit (art. 361, 13).</li>
</ul>

<h2 id="acompte">L'acompte de 3 %</h2>
<p>Les importations de produits de consommation, dont la liste est fixée par arrêté, supportent un acompte de 3 % de la valeur en douane majorée des droits d'entrée. Cet acompte s'impute sur l'impôt dû. Les entreprises relevant du Centre des grandes entreprises peuvent en être dispensées sur attestation (art. 220).</p>
<p>Les importateurs qui ne souscrivent pas régulièrement leurs déclarations et paiements supportent en outre un prélèvement de conformité fiscale de 12 % de la valeur en douane majorée des droits d'entrée ; contrairement à l'acompte de 3 %, il n'est pas imputable sur l'impôt dû (art. 220 bis).</p>

<h2 id="telephones">Téléphones : fin de la suspension</h2>
<p>La loi n° 2025-18 du 27 septembre 2025 prévoit que les appareils de téléphone fixe et mobile destinés aux personnes visées à l'article 2 de la loi RUTEL (n° 2008-46) sont recherchés en paiement des droits et taxes à l'importation et de la TVA (article 7 modifié). Le texte de cet article 2 n'étant pas dans notre corpus, la portée exacte est à vérifier. Les taux des droits de douane relèvent du tarif des douanes.</p>

<h2 id="exemple">Exemple</h2>
<p>Exemple simplifié : la valeur en douane est de 10 000 000 FCFA et les droits et taxes liquidés par la douane au profit de l'État s'élèvent à 2 000 000 FCFA (hors TVA et droits d'enregistrement). La base de TVA est de 12 000 000 FCFA, et la TVA de 18 % est de 2 160 000 FCFA (art. 368 et 369). Les droits et prélèvements douaniers réels dépendent du Code des douanes et du tarif extérieur commun, que cette fiche ne reprend pas.</p>
""" + attente("la TVA à l'importation"),
faq=[
("La TVA payée à la douane est-elle récupérable ?", "Oui, pour un assujetti qui affecte les biens à des opérations taxables : elle se déduit au titre du mois de l'acquittement (art. 379), dans un délai de deux ans."),
],
sources=[CGI("art. 220, 220 bis, 361, 368, 369, 379 et 449"), RUTEL],
voir=["tva-taux-declaration-facture-electronique", "credit-de-tva-remboursement", "exonerations-de-tva-liste"],
),

dict(
slug="credit-de-tva-remboursement", theme="entreprises-et-tva",
court="Crédit de TVA : se faire rembourser",
h1="Crédit de TVA : quand et comment en obtenir le remboursement",
title="Remboursement du crédit de TVA au Sénégal : 500 000 FCFA minimum, délai 2 ans, instruction 30 jours (CGI art. 390 à 393)",
desc="Qui peut demander la restitution d'un crédit de TVA au Sénégal, à partir de quel montant, dans quel délai, sous quelle forme (certificat de détaxe), et pourquoi les revendeurs en l'état en sont en principe exclus.",
arts="CGI, art. 379 et 390 à 394", statut="ok",
essentiel="Un assujetti peut demander la restitution du crédit de TVA qu'il n'a pas pu imputer, à partir de 500 000 FCFA (art. 390). La demande est trimestrielle, et au plus tard dans les deux ans de l'acquisition ; au-delà, le crédit est perdu (art. 391). L'administration l'instruit en 30 jours et rembourse dans les quinze jours de l'approbation, en principe par certificat de détaxe (art. 393).",
corps="""
<h2 id="qui">Qui peut demander</h2>
<ul>
<li>Tout assujetti, sauf les revendeurs en l'état de biens (art. 390, 1).</li>
<li>Le crédit n'est restituable que s'il provient du régime du précompte ou d'exonérations ouvrant droit à déduction (art. 390, 6), dans la limite de la TVA correspondant à ces opérations (art. 390, 7).</li>
<li>La TVA sur les biens d'investissement est restituable en totalité (art. 390, 8).</li>
<li>Les établissements touristiques agréés et les loueurs ne peuvent jamais obtenir de remboursement (art. 390, 9).</li>
</ul>

<h2 id="quand">Montant et délais</h2>
<ul>
<li>Montant minimum : <strong>500 000 FCFA</strong> (art. 390, 3).</li>
<li>Dépôt trimestriel, au plus tard dans les <strong>deux ans</strong> de l'acquisition des biens ou services (art. 391, 1). Les exportateurs (80 % au moins du chiffre d'affaires à l'export) et les titulaires de marchés publics sur financement extérieur peuvent déposer dès le mois suivant (art. 391, 2).</li>
<li>Un crédit non demandé dans les deux ans est annulé (art. 391, 3).</li>
<li>Une fois la restitution demandée, le crédit ne peut plus être imputé sur les déclarations suivantes (art. 390, 2).</li>
</ul>

<h2 id="instruction">Instruction et paiement</h2>
<ul>
<li>Instruction dans les <strong>30 jours</strong> du dépôt (art. 393, 1).</li>
<li>Remboursement dans les <strong>quinze jours</strong> de l'approbation, par certificat de détaxe utilisable en paiement d'impôts ou cessible par endos ; par chèque ou virement sur décision du ministre (art. 393, 2).</li>
<li>Le remboursement n'intervient qu'après régularisation des dettes fiscales existantes (art. 393, 3).</li>
<li>La demande peut être déposée en ligne (art. 393, 4).</li>
</ul>

<h2 id="dossier">Dossier et contestation</h2>
<ul>
<li>La demande comprend un descriptif de l'activité, un relevé des factures d'achat (NINEA des fournisseurs, dates, montants, TVA) et les états prévus ; une demande sans les documents requis ou ne respectant pas l'ordre chronologique est rejetée en totalité (art. 392).</li>
<li>Un rejet se conteste dans le délai d'un mois, à peine de forclusion, par une nouvelle demande justifiée ou devant le tribunal ; deux demandes complémentaires au plus sont admises (art. 394).</li>
<li>L'administration peut exiger une caution (art. 390, 5). L'assujetti qui perd cette qualité peut demander la restitution de tout son crédit (art. 390, 4).</li>
</ul>
""" + attente("la restitution des crédits de TVA"),
faq=[
("Je suis commerçant revendeur. Puis-je être remboursé ?", "En principe non (art. 390, 1), sauf si votre crédit provient du précompte ou d'exonérations ouvrant droit à déduction (art. 390, 6)."),
],
sources=[CGI("art. 379 et 390 à 394")],
voir=["tva-taux-declaration-facture-electronique", "quitus-fiscal-marches-publics-precompte-tva", "tva-a-l-importation-douane"],
),

dict(
slug="quitus-fiscal-marches-publics-precompte-tva", theme="entreprises-et-tva",
court="Vendre à l'État : quitus et précompte",
h1="Vous travaillez pour l'État ou une grande entreprise : quitus fiscal et précompte de TVA",
title="Quitus fiscal et précompte de TVA au Sénégal : marchés publics, délai 3 mois, 2 000 FCFA (CGI art. 372, 599, 654)",
desc="Fournisseur de l'État, d'une société nationale ou d'une entreprise de BTP : le quitus fiscal de moins de trois mois, son droit de timbre de 2 000 FCFA, et le précompte par lequel le client retient et verse votre TVA.",
arts="CGI, art. 372, 524, 599, 642 bis et 654", statut="ok",
essentiel="Un comptable public ne peut payer un fournisseur sans un quitus fiscal de moins de trois mois (art. 654). Le quitus est délivré sur demande écrite avec les justificatifs de la situation fiscale (art. 599), contre un droit de timbre de 2 000 FCFA (art. 524). Lorsque le client est l'État, un établissement public, une société nationale ou une grande entreprise de BTP, c'est lui qui retient et verse la TVA facturée : c'est le précompte (art. 372).",
corps="""
<h2 id="quitus">Le quitus fiscal</h2>
<ul>
<li>Il atteste que votre situation fiscale est à jour. Vous le demandez par écrit aux services de l'assiette et du recouvrement, avec les pièces justificatives (art. 599).</li>
<li>Droit de timbre : <strong>2 000 FCFA</strong> (art. 524).</li>
<li>Paiement par un comptable public : quitus de moins de <strong>trois mois</strong> à la date du paiement (art. 654, III).</li>
<li>Paiement à une société étrangère ayant des installations permanentes au Sénégal par une entreprise de BTP, de ciment, minière, pétrolière ou un concessionnaire de service public : quitus de moins de <strong>trente jours</strong> (art. 642 bis).</li>
</ul>

<h2 id="precompte">Le précompte de TVA</h2>
<ul>
<li>Clients concernés : l'État, les collectivités, les établissements publics, les sociétés nationales et à participation publique majoritaire, les concessionnaires de services publics (eau, électricité, téléphone), les entreprises de BTP du service des grandes entreprises, et certains acteurs du ciment et des produits pétroliers pour le transport (art. 372, 1).</li>
<li>Le client retient l'intégralité de la TVA facturée et la verse lui-même, avec un état indiquant votre NINEA et vos factures (art. 372, 2).</li>
<li>Pour vous, fournisseur, la TVA précomptée n'est pas à reverser : le client en est le redevable (art. 372, 2). Vous continuez à déduire la TVA payée sur vos achats ; le crédit qui en résulte peut faire l'objet d'une demande de restitution, puisqu'il provient du régime du précompte (art. 390, 6 et 7). Gardez l'état de retenue remis par le client : il justifie votre demande.</li>
<li>Le précompte ne s'applique pas : aux fournisseurs immatriculés au service des grandes entreprises ou au service des moyennes entreprises (art. 372, 3, a et e, ce dernier issu de la loi de finances pour 2025) ; aux livraisons et prestations faites aux agences de l'État (b) ; entre un fournisseur et un client dont l'un détient au moins 20 % du capital de l'autre, sauf si l'État, une collectivité ou un établissement public est bénéficiaire (c) ; aux fournitures d'énergie électrique aux concessionnaires du service public d'électricité (d). Dans ces cas, le fournisseur facture, encaisse et reverse lui-même la TVA.</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Vous facturez une prestation de 1 000 000 FCFA HT à une société nationale, soit 1 180 000 FCFA TTC. La société vous verse 1 000 000 FCFA, moins les autres retenues éventuelles, et reverse elle-même les 180 000 FCFA de TVA au Trésor.</p>
""" + projet("<p>La note du ministère des Finances cite le précompte de TVA parmi les mécanismes de collecte du nouveau Code, avec davantage de retenues à la source. Son futur champ d'application n'est pas publié.</p>"),
faq=[
("Mon client public me paie sans la TVA. Est-ce normal ?", "Oui, s'il relève du précompte (art. 372) : il est le redevable, il retient la TVA et la verse lui-même. Vérifiez qu'il vous remet la preuve de la retenue pour justifier une éventuelle demande de restitution de crédit."),
],
sources=[CGI("art. 372, 390, 524, 599, 642 bis et 654"), MEFP],
voir=["credit-de-tva-remboursement", "retenues-a-la-source-prestataires-loyers", "declaration-existence-ninea-obligations"],
),

dict(
slug="exonerations-de-tva-liste", theme="entreprises-et-tva",
court="Les exonérations de TVA",
h1="Ce qui échappe à la TVA : la liste des exonérations du CGI",
title="Exonérations de TVA au Sénégal : soins, médicaments, produits de base, loyers d'habitation, livres (CGI art. 361)",
desc="Soins médicaux, médicaments, produits alimentaires non transformés de première nécessité, enseignement, eau et électricité en tranche sociale, loyers d'habitation, livres et journaux, exportations : les principales exonérations de TVA au Sénégal.",
arts="CGI, art. 361 et 369", statut="ok",
essentiel="Le taux normal de la TVA est de 18 %, réduit à 10 % pour l'hébergement touristique agréé (art. 369). L'article 361 exonère notamment les soins médicaux, les médicaments, les produits alimentaires non transformés de première nécessité, l'enseignement, l'eau et l'électricité des foyers dont la consommation ne dépasse pas la tranche sociale, les locations d'immeubles nus à usage d'habitation, les livres et journaux, les exportations et le transport international.",
corps="""
<h2 id="taux">Les taux</h2>
<p>18 % en règle générale ; 10 % pour les prestations des établissements d'hébergement touristique agréés (art. 369).</p>

<h2 id="liste">Les principales exonérations</h2>
<ul>
<li>Hospitalisation, soins à la personne et soins du corps médical et paramédical, hors chambres et commodités hôtelières des établissements privés (art. 361, 1).</li>
<li>Médicaments, produits pharmaceutiques et matériels médicaux de la liste annexée (art. 361, 2).</li>
<li>Produits alimentaires non transformés de première nécessité, selon une liste fixée par arrêté (art. 361, 3).</li>
<li>Enseignement scolaire ou universitaire (art. 361, 4).</li>
<li>Eau et électricité fournies à un foyer dont la consommation ne dépasse pas la tranche sociale fixée par arrêté. Si la consommation dépasse cette tranche, l'exonération est perdue et la TVA s'applique à la totalité de la consommation (art. 361, 5 ; circulaire n° 0000504 du 15 janvier 2016).</li>
<li>Opérations financières et d'assurance, soumises à des taxes spécifiques (art. 361, 6).</li>
<li>Ventes d'immeubles et de fonds de commerce soumises aux droits d'enregistrement (art. 361, 7).</li>
<li>Livres, journaux et périodiques d'information, hors publicité (art. 361, 9).</li>
<li>Œuvres d'art originales vendues par leur auteur (art. 361, 10).</li>
<li>Locations d'immeubles nus à usage d'habitation (art. 361, 11).</li>
<li>Exportations, transport international de biens et de voyageurs (art. 361, 14 à 16).</li>
<li>Transport public de voyageurs à tarifs homologués, sauf option (art. 361, 20).</li>
<li>Semences, engrais, produits phytosanitaires, aliments de volaille et de bétail, reproducteurs de race pure, œufs à couver et poussins d'un jour, lorsqu'ils entrent directement dans un cycle de production végétale ou animale (art. 361, 22).</li>
<li>Gaz butane à usage domestique (art. 361, 24).</li>
<li>Matériels agricoles, aménagements et prestations de services agricoles fixés par arrêté, exonérés par le texte jusqu'au 31 décembre 2026 seulement, avec droit à déduction (art. 361, 26, et 380, e).</li>
<li>Matériels de production d'énergies renouvelables fixés par arrêté (art. 361, 27).</li>
</ul>
<p>La liste complète figure à l'article 361 du Code.</p>

<h2 id="consequence">Ce qu'implique une exonération</h2>
<p>Une opération exonérée ne supporte pas de TVA, mais la TVA supportée sur les achats liés à une opération exonérée n'est pas déductible (art. 374, 1), sauf pour les opérations énumérées à l'article 380 : exportations et services directement liés, services rendus à l'étranger, livraisons aux entreprises en régime franc, transport international de biens, matériels et services agricoles du 26 de l'article 361, lait pasteurisé.</p>
""" + projet("<p>Selon le ministère des Finances, le projet de nouveau CGI assurerait la neutralité de la TVA sur les aliments du bétail. Aucune autre modification de la liste des exonérations n'a été publiée, et le texte n'est pas public.</p>"),
faq=[
("Un loyer de bureau est-il soumis à la TVA ?", "L'exonération de l'article 361, 11 ne vise que les locations d'immeubles nus à usage d'habitation. Un loyer professionnel ou une location meublée ne bénéficie pas de cette exonération."),
],
sources=[CGI("art. 361, 369, 374 et 380"), MEFP],
voir=["tva-taux-declaration-facture-electronique", "tva-a-l-importation-douane", "credit-de-tva-remboursement"],
),

dict(
slug="taxe-vehicules-de-societes-tvs", theme="entreprises-et-tva",
court="Voitures de société : la taxe spéciale",
h1="Voitures de société : la taxe spéciale de 50 000 à 200 000 FCFA par an",
title="Taxe spéciale sur les voitures des sociétés au Sénégal : 50 000, 100 000, 200 000 FCFA, avant le 1er février (CGI art. 550 à 555)",
desc="Les sociétés paient une taxe annuelle sur leurs voitures particulières : 50 000 FCFA jusqu'à 4 CV, 100 000 FCFA de 5 à 11 CV, 200 000 FCFA au-delà. Qui paie, calcul par trimestre, déclaration avant le 1er février.",
arts="CGI, art. 550 à 555", statut="ok",
essentiel="Les sociétés ayant leur siège au Sénégal, les établissements publics industriels et commerciaux et les sociétés étrangères passibles de l'IS paient une taxe annuelle sur les voitures particulières qu'elles détiennent, utilisent ou entretiennent (art. 550). Le tarif est de 50 000 FCFA jusqu'à 4 CV, 100 000 FCFA de 5 à 11 CV et 200 000 FCFA au-delà de 11 CV (art. 551), payé avant le 1er février pour l'année précédente (art. 554).",
corps="""
<h2 id="qui">Qui la paie</h2>
<p>Les sociétés ayant leur siège au Sénégal, les établissements publics à caractère industriel et commercial, et les sociétés étrangères passibles de l'impôt sur les sociétés au Sénégal, pour les voitures particulières qu'elles détiennent, utilisent ou entretiennent (art. 550). Tout véhicule immatriculé au Sénégal est réputé y être détenu. Sont aussi imposables les véhicules détenus, utilisés ou entretenus hors du Sénégal dont les frais incombent à l'exploitation sénégalaise de la société (art. 550, b).</p>
<p>Sont exonérés (art. 550) : les véhicules des négociants destinés à la vente, y compris ceux utilisés pour la démonstration pendant trois mois au plus ; les taxis et véhicules des sociétés de transport public ; les véhicules des auto-écoles agréées ; les véhicules réservés aux compétitions sportives ; les véhicules destinés à la location sans chauffeur.</p>

<h2 id="tarif">Le tarif annuel</h2>
<div class="table-defile"><table>
<thead><tr><th>Puissance fiscale</th><th>Taxe annuelle</th></tr></thead>
<tbody>
<tr><td>4 CV ou moins</td><td>50 000 FCFA</td></tr>
<tr><td>5 à 11 CV</td><td>100 000 FCFA</td></tr>
<tr><td>Plus de 11 CV</td><td>200 000 FCFA</td></tr>
</tbody></table></div>
<p class="note-source">CGI, art. 551.</p>

<h2 id="calcul">Calcul et paiement</h2>
<ul>
<li>Période : du 1er janvier au 31 décembre ; la taxe est liquidée par trimestre civil selon les véhicules détenus au cours de chaque trimestre (art. 552).</li>
<li>Paiement avant le <strong>1er février</strong> de l'année suivante, lors du dépôt de la déclaration (art. 554).</li>
<li>Les loueurs de véhicules déclarent avant le 1er février la liste des contrats passés avec des personnes morales (art. 553).</li>
<li>Pour les véhicules pris en location, la taxe est égale au quart du tarif annuel par période de 90 jours de location dans le trimestre, une fraction de plus de 15 jours comptant pour une période (art. 552, 2).</li>
<li>Retard : pénalité de l'article 665 ; possibilité de saisie et de mise en fourrière du véhicule jusqu'au paiement (art. 554). Toute inexactitude ou omission de la déclaration est sanctionnée par l'amende de l'article 667. À défaut de paiement dans les 15 jours de la mise en demeure, le véhicule saisi est vendu par le service des Domaines (art. 554). Prescription de cinq ans (art. 555).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Une SARL a possédé toute l'année une voiture de 9 CV et une voiture de 14 CV : elle doit 100 000 + 200 000 = 300 000 FCFA avant le 1er février suivant.</p>
""" + attente("la taxe spéciale sur les voitures des sociétés"),
faq=[
("Cette taxe remplace-t-elle la vignette ?", "Non, c'est une taxe distincte, propre aux personnes morales (art. 550). La taxe annuelle sur les véhicules à moteur relève de l'article 549 : voir la fiche sur les véhicules."),
],
sources=[CGI("art. 549 à 555")],
voir=["vehicules-vignette-taxe-importation", "impot-sur-les-societes-imf-acomptes", "avantages-en-nature-logement-voiture-salaire"],
),

dict(
slug="taxe-sur-les-conventions-d-assurances", theme="entreprises-et-tva",
court="La taxe sur les contrats d'assurance",
h1="Assurances : la taxe spéciale incluse dans votre prime",
title="Taxe sur les assurances au Sénégal : 14 %, 8 % habitation, 5 % groupe, 6 % navigation (CGI art. 540 à 548)",
desc="La taxe spéciale sur les conventions d'assurance est payée sur chaque prime au Sénégal : 14 % en général, 8 % multirisque habitation, 5 % assurances de groupe, 6 % navigation, 7 % rentes viagères. Qui la collecte, exonérations.",
arts="CGI, art. 540 à 548", statut="ok",
essentiel="Toute convention d'assurance conclue avec un assureur sénégalais ou étranger supporte une taxe spéciale annuelle sur les sommes payées à l'assureur (art. 540 et 541). Le taux général est de 14 %, avec des taux réduits : 8 % pour la multirisque habitation, 5 % pour les assurances de groupe, 6 % pour les risques de navigation maritime, fluviale ou aérienne, 7 % pour les rentes viagères (art. 542). L'assureur la collecte et la verse chaque trimestre (art. 544).",
corps="""
<h2 id="taux">Les taux</h2>
<div class="table-defile"><table>
<thead><tr><th>Type d'assurance</th><th>Taux</th></tr></thead>
<tbody>
<tr><td>Navigation maritime, fluviale ou aérienne</td><td>6 %</td></tr>
<tr><td>Multirisque habitation, incendie des bâtiments d'habitation</td><td>8 %</td></tr>
<tr><td>Assurances de groupe</td><td>5 %</td></tr>
<tr><td>Rentes viagères</td><td>7 %</td></tr>
<tr><td>Crédit à l'exportation</td><td>0,25 %</td></tr>
<tr><td>Toutes autres assurances, dont automobile</td><td>14 %</td></tr>
</tbody></table></div>
<p class="note-source">CGI, art. 542.</p>

<h2 id="base">La base</h2>
<p>Les sommes stipulées au profit de l'assureur et tous les accessoires dont il bénéficie du fait de l'assuré (art. 541).</p>

<h2 id="collecte">Qui la collecte</h2>
<ul>
<li>L'assureur ou son représentant au Sénégal la perçoit et la verse dans les 20 premiers jours de chaque trimestre (art. 544).</li>
<li>Pour un assureur sans établissement au Sénégal, c'est l'intermédiaire résident (art. 546).</li>
<li>Assureurs, intermédiaires et assurés sont solidaires du paiement (art. 543).</li>
</ul>

<h2 id="exoneres">Exonérations</h2>
<p>Sont exonérés notamment (art. 540) : les assurances sur la vie et assimilées ; les réassurances ; les assurances mutuelles agricoles couvrant des risques agricoles ; les contrats vie ou de rente viagère souscrits par des personnes sans domicile ni résidence habituelle au Sénégal ; les contrats dont le risque est situé hors du Sénégal ; les assurances exonérées de timbre et d'enregistrement par des dispositions spéciales.</p>

<h2 id="exemple">Exemple</h2>
<p>Une prime d'assurance automobile hors taxe de 200 000 FCFA supporte 14 %, soit 28 000 FCFA de taxe.</p>
""" + attente("la taxe sur les conventions d'assurance"),
faq=[
("L'assurance est-elle soumise à la TVA ?", "Non : les prestations d'assurance sont exonérées de TVA parce qu'elles supportent cette taxe spécifique (art. 361, 6)."),
],
sources=[CGI("art. 361 et 540 à 548")],
voir=["exonerations-de-tva-liste", "taxe-vehicules-de-societes-tvs", "tva-taux-declaration-facture-electronique"],
),

dict(
slug="alcool-tabac-taxes-specifiques-2025", theme="reforme-2026",
court="Alcool, tabac, véhicules : les hausses de 2025",
h1="Alcool, tabac, véhicules importés, téléphones : ce que les lois de septembre 2025 ont changé",
title="Taxe sur l'alcool 65 %, tabac 100 % au Sénégal : les hausses de la loi 2025-17 (CGI art. 413, 434, 439)",
desc="La loi n° 2025-17 a porté la taxe sur les alcools de 50 % à 65 % (de 25 % à 40 % pour la production locale), la taxe sur les tabacs de 70 % à 100 %, et étendu la taxe de 10 % à tous les véhicules importés. Les textes et ce qu'ils changent.",
arts="CGI, art. 408 à 440 ; lois n° 2025-17 et 2025-18", statut="ok",
essentiel="La loi n° 2025-17 du 27 septembre 2025 a relevé la taxe spécifique sur les alcools de 50 % à 65 %, et de 25 % à 40 % pour les boissons alcoolisées produites localement (art. 413), la taxe sur les tabacs de 70 % à 100 % (art. 434), et étendu la taxe de 10 % des véhicules de tourisme à tous les véhicules importés (art. 439 et 440). La loi n° 2025-18 a modifié l'article 7 de la loi RUTEL : les téléphones qu'elle vise sont recherchés en paiement des droits et taxes à l'importation et de la TVA.",
corps="""
<h2 id="tableau">Avant et après</h2>
<div class="table-defile"><table>
<thead><tr><th>Taxe</th><th>Avant (CGI, janvier 2025)</th><th>Depuis la loi n° 2025-17</th></tr></thead>
<tbody>
<tr><td>Alcools et liquides alcoolisés (taux général)</td><td>50 %</td><td>65 %</td></tr>
<tr><td>Boissons alcoolisées produites localement</td><td>25 %</td><td>40 %</td></tr>
<tr><td>Tabacs</td><td>70 %</td><td>100 %</td></tr>
<tr><td>Taxe de 10 % sur les véhicules</td><td>véhicules de tourisme</td><td>tous les véhicules importés</td></tr>
</tbody></table></div>
<p class="note-source">Loi n° 2025-17, art. 6, 7 et 8, Journal officiel n° 7853 du 2 octobre 2025 ; ancienne rédaction d'après l'édition DGID de janvier 2025.</p>

<h2 id="additionnelle">Ce qui ne change pas</h2>
<ul>
<li>La taxe additionnelle sur les boissons alcoolisées : 800 FCFA par litre au-dessus de 6° et jusqu'à 15°, 3 000 FCFA par litre au-dessus de 15°, liquidée sur la quantité de liquide alcoolisé contenue dans chaque boisson ; elle ne s'applique pas aux vins en vrac destinés à la mise en bouteille, en emballages de 200 litres ou plus (art. 413, a).</li>
<li>Le taux de 5 % sur les boissons non alcoolisées, sodas, eaux gazeuses et jus (art. 411 et 413, b).</li>
<li>La base : prix de vente hors TVA, ou valeur en douane majorée des droits à l'importation (art. 408).</li>
</ul>

<h2 id="tabac">Le tabac au sens large</h2>
<p>La taxe sur les tabacs vise aussi les chichas, pipes à eau, inhalateurs avec ou sans nicotine et cigarettes électroniques (art. 432). Pour les cigarettes, la base ne peut être inférieure à 280 FCFA par paquet de 20 (art. 408 ; arrêté n° 019479 du 17 août 2018).</p>

<h2 id="telephones">Les téléphones</h2>
<p>La loi n° 2025-18 du même jour prévoit que les appareils de téléphone fixe et mobile destinés aux personnes visées à l'article 2 de la loi RUTEL (n° 2008-46) sont recherchés en paiement des droits et taxes à l'importation et de la TVA (article 7 modifié). Le texte de cet article 2 n'étant pas dans notre corpus, la portée exacte est à vérifier.</p>

<h2 id="exemple">Exemple</h2>
<p>Pour une boisson alcoolisée importée dont la base taxable est de 10 000 FCFA, la taxe spécifique passe de 5 000 à 6 500 FCFA, avant taxe additionnelle et TVA.</p>
""" + projet("<p>Selon le ministère des Finances, le projet de nouveau CGI créerait une taxe sur la pollution automobile et exonérerait les véhicules électriques. Rien n'a été annoncé, à notre connaissance, sur les taux de l'alcool et du tabac. Le texte n'est pas public.</p>"),
faq=[
("Où lire le texte de la loi ?", "La loi n° 2025-17 du 27 septembre 2025 est publiée au Journal officiel n° 7853 du 2 octobre 2025. Les articles modifiés sont reproduits dans notre texte du CGI, avec la mention de la loi."),
],
sources=[CGI("art. 408 à 440"), L2025, RUTEL, MEFP],
voir=["vehicules-vignette-taxe-importation", "nouveau-cgi-ce-qui-change-pour-vous", "tva-a-l-importation-douane"],
),
]
