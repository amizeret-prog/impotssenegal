# -*- coding: utf-8 -*-
"""Projet de loi n° 45/2026 portant Code général des impôts, lu dans le PDF publié sur vie-publique.sn
le 21 décembre 2026 (338 pages, 850 articles). Ce module remplace, dans chaque fiche, l'encadré « projet »
et les phrases devenues fausses depuis la publication du texte.

Convention : {141} devient « (projet, article 141) ». L'espace insécable après « article » empêche les liens
automatiques vers le CGI en vigueur, dont la numérotation est différente."""
import re
from sources_def import CM, MEFP, PL45, CAL45, LFR26, SENEGO_LFR, L2025, CGI, SENEGO_PJ
from fiches_a import projet

NB = "\u00a0"
MENTION = "Projet de loi n° 45/2026, à l'Assemblée nationale · pas encore en vigueur"
RESERVE = "<p>Le texte peut encore être amendé par les députés.</p>"


def p(t):
    """Transforme les repères {141}, {45, 47} ou {220 à 222} en références au projet."""
    def rep(m):
        n = m.group(1)
        mot = "articles" if re.search(r"[,àet]", n) else "article"
        return "(projet, %s%s%s)" % (mot, NB, n.replace(" ", NB))
    return re.sub(r"\{(\d[^{}]*)\}", rep, t)


def encart(html):
    return projet(p(html)).replace("Projet de nouveau CGI · pas encore en vigueur", MENTION)


# ---------------------------------------------------------------- encadrés, par fiche
ENCARTS = {
"mobile-money-code-marchand-transferts-impots": """<p>Le projet reprend la contribution de solidarité économique des opérateurs de monnaie électronique, avec le même barème que la LFR 2026 : 8 % jusqu'à 150 milliards de FCFA, 9 % de 150 à 300 milliards, 10 % au-delà {429 à 433}. Nous n'y avons retrouvé ni la taxe de 0,5 % sur les transferts, ni le prélèvement sur les paiements par code marchand.</p><p>Pour payer ses impôts, le projet admet les paiements « effectués par tout moyen de communication », dans des conditions fixées par arrêté {713}. Il ne cite aucun opérateur.</p>""",

"revenus-fonciers-loyers-cgf": """<ul><li><strong>Contribution globale foncière (CGF)</strong> : nous ne l'avons pas retrouvée dans les 850 articles du projet. Les loyers y relèvent du revenu net foncier, déclaré au plus tard le 30 avril {77}, avec la même déduction forfaitaire de 30 % des revenus bruts {75}.</li><li><strong>Impôt minimum foncier garanti</strong> : un minimum serait dû chaque année au titre de l'impôt sur les loyers et de la contribution foncière. Il serait de 5 % de la valeur locative annuelle pour la résidence principale et de 10 % pour tout autre immeuble {344}. La valeur locative suivrait un barème par zone fixé par arrêté.</li><li><strong>Retenue sur les loyers</strong> : toujours 5 % hors taxes, sauf loyer mensuel inférieur à 150 000 FCFA {207}.</li></ul>""",

"timbre-quittances-paiement-especes": """<p>Le projet reprend la règle de la LFR 2026 : 1 % du montant total du paiement en espèces, avec dispense de 0 à 100 000 FCFA, et un droit de 200 FCFA sur les reçus de dépôts d'espèces en banque {568}.</p><p>Nouveauté pour les entreprises : un paiement en espèces de plus de 1 000 000 FCFA par facture ne serait plus déductible du bénéfice imposable {9}.</p>""",

"vehicules-vignette-taxe-importation": """<ul><li><strong>Taxe sur la pollution automobile</strong>, collectée par les assureurs sur la prime d'assurance automobile : <strong>7 %</strong> pour les véhicules de plus de dix ans, <strong>5 %</strong> pour les véhicules de dix ans au plus. Les voitures électriques en seraient exemptées {602 et 603}.</li><li><strong>Taxe de 10 % sur les véhicules importés</strong> : maintenue, sauf pour les tracteurs agricoles, les véhicules et engins agricoles et les véhicules spéciaux {481 et 482}.</li><li><strong>Taxe annuelle</strong> : toujours perçue à travers le carburant, pour 1 000 FCFA par hectolitre {489 et 601}.</li><li><strong>Visite technique</strong> : le droit de timbre passerait de 2 000 à 5 000 FCFA {570}.</li></ul><p>Exemple : pour une prime d'assurance de 100 000 FCFA, la taxe pollution serait de 7 000 FCFA si la voiture a plus de dix ans, de 5 000 FCFA sinon.</p>""",

"salaires-moins-de-30-ans-contribution-forfaitaire": """<p>Le taux resterait de 3 % {295}. L'assiette exclurait <strong>« les traitements, salaires et autres avantages en argent ou en nature dont bénéficie un travailleur âgé de trente (30) ans au plus »</strong> {294}. La limite est donc de 30 ans inclus, un peu plus large que les « moins de 30 ans » de la note du ministère.</p><ul><li>L'article ne fixe ni durée maximale, ni condition de contrat, ni date à laquelle l'âge s'apprécie.</li><li>Les avantages en argent ou en nature sortiraient aussi de l'assiette pour tous les salariés {294}. Aujourd'hui, ils y sont inclus.</li><li>De nouvelles exonérations de cinq ans viseraient l'industrie pharmaceutique et les investissements stratégiques ou socialement responsables {291}.</li></ul>""",

"retenues-a-la-source-prestataires-loyers": """<ul><li><strong>Prestataires personnes physiques</strong> : toujours 5 % hors taxes dès 25 000 FCFA par facture {206}.</li><li><strong>Loyers</strong> : toujours 5 % hors taxes, sauf loyer mensuel inférieur à 150 000 FCFA {207}.</li><li><strong>Professions libérales ou réglementées</strong> : 10 % sur les sommes versées à une personne physique par les grandes entreprises, les banques et les établissements de crédit, à valoir sur l'impôt sur le revenu {230}.</li><li><strong>Soins privés</strong> : toujours 10 %, mais la retenue deviendrait un acompte et ne serait plus libératoire {229}.</li><li><strong>Chauffeurs VTC indépendants</strong> : 1 % de chaque course ; <strong>livreurs indépendants</strong> : 0,5 %, prélevés par la plateforme {209}.</li><li><strong>Lutte professionnelle, droits d'auteur et droits voisins</strong> : 10 %, libératoire {220 à 227}.</li></ul>""",

"contribution-globale-unique-cgu": """<p>Le seuil de 50 millions de FCFA est maintenu {133}. Ce qui changerait :</p><ul><li><strong>Taux</strong> : 2 % pour le commerce et la production, 5 % pour les services, et un nouveau taux de <strong>4 % pour les activités mixtes</strong> {138}.</li><li><strong>Minimums</strong> : 25 000 FCFA pour le commerce, 30 000 FCFA pour les activités mixtes, <strong>35 000 FCFA</strong> pour les services, contre 30 000 aujourd'hui {139}.</li><li><strong>Montants fixes</strong> pour le transport, le commerce de détail et l'artisanat, à la place du pourcentage {141}. Par exemple 10 000 FCFA pour un marchand ambulant et 50 000 FCFA pour une boutique. Le détail est dans la <a href="/fiches/secteur-informel-nouveau-cgi/">fiche informel et nouveau CGI</a>.</li><li><strong>Grossistes</strong> : exclus de la CGU {134}.</li><li><strong>Déclaration</strong> : au plus tard le 30 avril, au lieu d'avant le 1er mars {145}. Le paiement spontané avant le 1er mars reste prévu pour les impôts ne dépassant pas 100 000 FCFA {143}.</li></ul>""",

"regimes-imposition-entreprises-reel": """<p>Les seuils ne bougent pas : contribution globale unique jusqu'à 50 millions de FCFA de chiffre d'affaires {133}, réel simplifié de 50 à 100 millions {129}. Les commerçants grossistes seraient exclus de la CGU, même sous 50 millions {134}. La déclaration d'existence resterait à souscrire dans les vingt jours {689}. Les démarches électroniques pourraient être rendues obligatoires par arrêté ou décision du ministre {693 et 843}.</p>""",

"impot-sur-les-societes-imf-acomptes": """<ul><li><strong>Taux</strong> : 30 %, sans changement {43}.</li><li><strong>Impôt minimum forfaitaire</strong> : 0,5 % du chiffre d'affaires hors taxes, avec les mêmes minimums et plafonds que la LFR 2026 {47}.</li><li><strong>Acomptes et solde</strong> : mêmes échéances, dans les quinze premiers jours de février, le 30 avril et le 15 juin {234}.</li><li><strong>Charges refusées</strong> : les paiements en espèces de plus de 1 000 000 FCFA par facture, et les achats de plus de 100 000 FCFA auprès d'un fournisseur local sans identifiant fiscal {9}.</li><li><strong>Dépenses de responsabilité sociétale</strong> (éducation, santé, eau, électricité, assainissement, environnement) : déductibles dans la limite de 0,5 % du chiffre d'affaires {9}.</li><li><strong>Sociétés minières</strong> : impôt de 50 % sur les profits excédentaires, lorsque les cours dépassent de plus de 25 % ceux de l'étude de faisabilité {812}.</li></ul><p>Pour les avantages à l'investissement, voir la <a href="/fiches/investissement-avantages-fiscaux/">fiche dédiée</a>.</p>""",

"tva-taux-declaration-facture-electronique": """<ul><li><strong>Taux</strong> : 18 %, et 10 % pour l'hébergement touristique agréé, sans changement {403}.</li><li><strong>Précompte étendu</strong> : les banques, établissements financiers, compagnies d'assurances et titulaires de titres miniers ou d'hydrocarbures retiendraient à leur tour la TVA de leurs fournisseurs. Les grandes entreprises feraient de même pour les entreprises de presse {406}.</li><li><strong>Facture électronique</strong> : l'obligation est reprise, par un portail public ou une plateforme mise en place par l'administration, selon des modalités fixées par arrêté {497}. L'amende reste de 25 % de la TVA, plafonnée à 5 000 000 FCFA par facture {733}.</li><li><strong>Clients de fournisseurs à la CGU</strong> : la facture d'un contribuable à la CGU ne doit pas mentionner la TVA {498}, sauf lorsque le client est soumis au précompte {138}.</li></ul>""",

"investissement-avantages-fiscaux": """<ul><li><strong>Crédit d'impôt pour investissement</strong> : toujours 40 % pour une entreprise nouvelle et 30 % pour une extension, dans la limite de 50 % du bénéfice imposable, 70 % hors de Dakar. Le plafond monterait à <strong>80 %</strong> hors de Dakar pour le régime des investissements stratégiques {272}. Le crédit s'étalerait sur 8 exercices dès 100 milliards de FCFA investis, sur 10 exercices dès 250 milliards.</li><li><strong>Recherche, innovation et développement</strong> : nouveau crédit de 40 % des sommes investies, plafonné à 50 % du bénéfice imposable et étalé sur cinq exercices {273 à 275}.</li><li><strong>Industrie pharmaceutique</strong> : déduction de 50 % du bénéfice imposable jusqu'au 31 décembre 2036, sous réserve de l'agrément au Code des investissements et d'au moins un milliard de FCFA investi {280}.</li><li><strong>Entreprises de presse</strong> : crédit de 50 % des dépenses de formation certifiante des journalistes et techniciens en CDI, plafonné à 50 % du bénéfice imposable {276 à 278}.</li></ul>""",

"droits-enregistrement-vente-immeuble": """<ul><li><strong>Vente d'immeuble</strong> : toujours 5 % {522}. Les droits ne pourraient pas être calculés sur une valeur inférieure à celle fixée par arrêté {518}.</li><li><strong>Vente sur plan (VEFA)</strong>, vente à terme et contrats préliminaires avec un promoteur : enregistrement obligatoire, sur le prix ou les sommes versées {514 et 518}.</li><li><strong>Publicité foncière</strong> : 1 % pour l'immatriculation, 0,80 % pour les autres actes, plus les droits fixes de 30 000, 20 000 ou 5 000 FCFA {588}.</li><li><strong>Impôts fonciers</strong> : les justificatifs de paiement des années non prescrites seraient à présenter avant l'enregistrement {764}.</li><li><strong>Notaires</strong> : ils transmettraient chaque mois à l'administration les informations sur les ventes {35}.</li></ul>""",

"succession-donation-droits": """<p>Les règles sont reprises sans changement de taux : 2 % entre époux et en ligne directe, 5 % pour les autres successions, 10 % pour les autres donations {522}. L'abattement de 200 millions de FCFA sur l'actif successoral net est maintenu, comme celui de 50 % sur les donations entre époux et en ligne directe {518}. Le délai de déclaration reste d'un an {514}.</p>""",

"contribution-fonciere-impot-sur-les-proprietes": """<ul><li><strong>Impôt minimum foncier garanti</strong>, nouveau : <strong>5 %</strong> de la valeur locative annuelle pour l'immeuble servant exclusivement de résidence principale à son propriétaire, <strong>10 %</strong> pour tout autre immeuble. Il serait dû « du seul fait de la détention du bien », et la valeur locative viendrait d'un barème par zone fixé par arrêté {344}.</li><li><strong>Contribution foncière des propriétés bâties</strong> : 7 % pour les titres fonciers, 5 % pour les autres {323}. Aujourd'hui, le taux est de 5 % pour tous.</li><li><strong>Résidence principale</strong> : exonérée pour 50 % de sa valeur locative {313}, au lieu de la part ne dépassant pas 1 500 000 FCFA.</li><li><strong>Retraités</strong> : pour la résidence principale d'un pensionné, base réduite de moitié et contribution plafonnée à 30 000 FCFA {324}.</li><li><strong>Constructions neuves</strong> : trois ans d'exonération à compter de l'autorisation de construire {317}. Aujourd'hui, l'imposition ne commence qu'à la sixième année suivant l'achèvement.</li><li><strong>Terrains non bâtis</strong> : toujours 5 % de la valeur vénale {332}.</li></ul><p>Exemple : pour une résidence principale dont la valeur locative serait fixée à 1 200 000 FCFA par an, l'impôt minimum serait de 1 200 000 × 5 % = <strong>60 000 FCFA</strong>. Elle est aujourd'hui entièrement exonérée de contribution foncière si le propriétaire l'occupe.</p>""",

"plus-value-immobiliere": """<p>Les taux seraient de 15 % sur les cessions de terrains non bâtis et de 10 % dans tous les autres cas {609}. Les terrains « insuffisamment bâtis », aujourd'hui taxés à 15 %, ne sont plus cités dans cet article. Les frais d'acquisition forfaitaires de 20 % et la réévaluation par coefficients sont repris {607}.</p>""",

"controle-fiscal-verification-delais": """<p>Les délais sont repris : douze mois de vérification au plus, quatre mois sous un milliard de FCFA de chiffre d'affaires {640}, trente jours pour répondre {663 et 664}, quatre ans de reprise et dix ans en cas d'activité occulte {682 et 685}. Ce qui serait nouveau :</p><ul><li>L'administration pourrait exploiter les contenus publics des plateformes en ligne, après avoir communiqué par écrit les données au contribuable {627}.</li><li>Une <strong>commission paritaire de conciliation</strong> pourrait être saisie dans les trente jours de la confirmation de redressement. Sa saisine suspendrait la procédure, son avis ne lierait pas les parties {771 à 776}.</li><li>Les actes et réponses pourraient être transmis par voie électronique et signés électroniquement {841}.</li><li>Les délais seraient des délais francs, reportés au premier jour ouvrable {844}.</li></ul>""",

"penalites-interets-de-retard": """<p>Le projet reprend les mêmes niveaux : pénalité de 25 %, 50 % ou 100 % selon le manquement {730}, intérêt de retard de 5 % puis 0,5 % par mois, et 10 % pour les impôts locaux établis par voie de rôle ou liquidés sur déclaration {731}. Les amendes seraient doublées en cas de récidive et, une fois définitivement fixées, les sanctions ne pourraient faire l'objet d'aucune transaction {739}.</p>""",

"recours-reclamation-remise-gracieuse": """<p>Les délais sont repris : deux mois pour le recours hiérarchique {778}, trois mois de silence valant rejet {779}, puis deux mois pour saisir le tribunal {780}, et deux ans pour demander une restitution {763}. La remise gracieuse suppose toujours un effort de paiement et ne suspend pas le recouvrement {777}.</p><p>Le projet rétablit deux commissions supprimées par la loi de finances pour 2025 : une <strong>commission paritaire de conciliation</strong> pour les questions de fait après un contrôle sur place, et une <strong>commission spéciale</strong> pour la valeur retenue en matière d'enregistrement. Délai de saisine : trente jours à compter de la confirmation de redressement {771 à 776}.</p>""",

"trimf-taxe-representative-minimum-fiscal": """<p>Le barème est repris à l'identique, de 900 à 36 000 FCFA par an selon le revenu brut {310}.</p>""",

"avantages-en-nature-logement-voiture-salaire": """<p>Le projet ne contient pas de barème : l'estimation des avantages en nature resterait fixée par arrêté du ministre chargé des Finances {170}. Ces avantages resteraient imposables à l'impôt sur le revenu {168}, mais sortiraient de l'assiette de la contribution forfaitaire à la charge des employeurs {294}.</p>""",

"pension-retraite-impot-sur-le-revenu": """<p>Pas de changement pour les pensions : abattement de 40 %, au moins 1 800 000 FCFA par an {168}, et décote de 80 % de l'impôt pour les pensions de source étrangère versées sur un compte en francs CFA au Sénégal {67 et 184}.</p><p>Propriétaire de votre logement ? Le projet créerait un impôt minimum foncier de 5 % de la valeur locative, y compris pour la résidence principale {344}. Voir la <a href="/fiches/contribution-fonciere-impot-sur-les-proprietes/">fiche impôt foncier</a>.</p>""",

"dividendes-interets-epargne-impot": """<p>Les taux de retenue sont repris : 10 % sur les dividendes, 13 % sur les obligations (6 % pour celles émises au Sénégal à au moins cinq ans), 15 % sur les lots, 16 % sur les autres revenus, 8 % sur les intérêts des comptes de dépôts et 20 % sur les bons de caisse {177}.</p>""",

"declaration-annuelle-revenus-1er-mai": """<p>L'échéance reste la même : avant le 1er mai, pour les revenus de l'année précédente {67}. Le salarié qui n'a que son salaire resterait dispensé, les retenues étant libératoires {66}. Attention pour les soignants payés par des cliniques : la retenue de 10 % deviendrait un acompte, à déduire de l'impôt déclaré {229}.</p>""",

"diaspora-senegalais-de-l-exterieur-impots": """<ul><li><strong>Revenus imposables</strong> : comme aujourd'hui, seuls les revenus de source sénégalaise si votre domicile fiscal est à l'étranger {55}, avec 1,5 part au plus {180}.</li><li><strong>Maison ou terrain au Sénégal</strong> : un impôt minimum foncier serait dû chaque année du seul fait de la détention du bien, à 10 % de la valeur locative s'il n'est pas votre résidence principale {344}.</li><li><strong>Loyers</strong> : la contribution globale foncière n'est pas reprise dans le projet ; les loyers relèveraient de la déclaration de revenus fonciers {77}.</li><li><strong>Achat sur plan</strong> : le contrat avec le promoteur devrait être enregistré {514}.</li></ul>""",

"train-de-vie-revenu-minimum-imposable": """<p>Le barème serait nettement relevé {173} :</p><div class="table-defile"><table><thead><tr><th>Élément du train de vie</th><th>Aujourd'hui</th><th>Projet</th></tr></thead><tbody><tr><td>Résidences</td><td>3 fois la valeur locative</td><td>3 fois la valeur locative</td></tr><tr><td>Piscine</td><td>500 000 FCFA</td><td>1 000 000 FCFA</td></tr><tr><td>Gardien, cuisinier, jardinier, par personne</td><td>400 000 FCFA</td><td>900 000 FCFA</td></tr><tr><td>Voiture de moins de 15 CV</td><td>2 000 000 FCFA</td><td>5 000 000 FCFA</td></tr><tr><td>Voiture de 15 à 20 CV</td><td>2 500 000 FCFA</td><td>8 500 000 FCFA</td></tr><tr><td>Voiture de plus de 20 CV</td><td>3 000 000 FCFA</td><td>12 000 000 FCFA</td></tr><tr><td>Avion de tourisme</td><td>20 000 000 FCFA</td><td>100 000 000 FCFA</td></tr></tbody></table></div><p>Exemple : un gardien et une voiture de moins de 15 CV donnent aujourd'hui un revenu minimum de 2 400 000 FCFA, hors logement. Il passerait à 5 900 000 FCFA. Le contribuable garderait le droit de prouver le contraire.</p>""",

"droits-de-timbre-passeport-permis-documents": """<div class="table-defile"><table><thead><tr><th>Document</th><th>Aujourd'hui</th><th>Projet</th></tr></thead><tbody><tr><td>Passeport ordinaire</td><td>20 000 FCFA</td><td>25 000 FCFA {575}</td></tr><tr><td>Duplicata de passeport</td><td>40 000 FCFA</td><td>40 000 FCFA {575}</td></tr><tr><td>Visite technique</td><td>2 000 FCFA</td><td>5 000 FCFA {570}</td></tr><tr><td>Attestation de NINEA ou de NIF, quitus fiscal</td><td>2 000 FCFA</td><td>5 000 FCFA {570}</td></tr><tr><td>Carte consulaire, certificat d'habitabilité</td><td>2 000 FCFA</td><td>5 000 FCFA {570}</td></tr><tr><td>Permis de conduire, examen, duplicata</td><td>10 000 FCFA</td><td>10 000 FCFA {571}</td></tr></tbody></table></div><p>La première délivrance de la carte nationale d'identité ne serait pas soumise au timbre ; son renouvellement supporterait 2 000 FCFA {569} et son duplicata 10 000 FCFA {571}.</p>""",

"employeur-obligations-declaration-annuelle-salaires": """<ul><li><strong>Contribution forfaitaire</strong> : toujours 3 %, mais les salaires des travailleurs de 30 ans au plus sortiraient de l'assiette {294 et 295}. Voir la <a href="/fiches/salaires-moins-de-30-ans-contribution-forfaitaire/">fiche dédiée</a>.</li><li><strong>Retenues sur salaires</strong> : même reversement, dans les quinze premiers jours du mois suivant ou chaque trimestre {191}.</li><li><strong>État annuel des salaires</strong> : toujours en janvier, avec le numéro et la date de la pièce d'identité de chaque salarié {197}.</li></ul>""",

"independant-quel-regime-imposition": """<p>Les seuils sont maintenus : CGU jusqu'à 50 millions de FCFA {133}, réel simplifié de 50 à 100 millions {129}. Les professions libérales resteraient à la déclaration contrôlée {163}. Les artisans, transporteurs et détaillants à la CGU paieraient un montant fixe au lieu d'un pourcentage : par exemple 50 000 FCFA pour un coiffeur, un plombier ou un tailleur, 100 000 FCFA pour un restaurateur ou un styliste {141}. Les chauffeurs VTC indépendants supporteraient une retenue de 1 % par course {209}.</p>""",

"professions-liberales-bnc-declaration-controlee": """<p>Le régime de la déclaration contrôlée {163} et l'échéance du 30 avril {164} sont repris. La nouveauté est la retenue de <strong>10 %</strong> sur les sommes versées à une personne physique exerçant une profession libérale ou réglementée par les grandes entreprises, les banques et les établissements de crédit. Elle se déduirait de l'impôt sur le revenu de l'année {230}. Voir la <a href="/fiches/professions-liberales-retenue-a-la-source/">fiche sur cette retenue</a>.</p>""",

"declaration-existence-ninea-obligations": """<ul><li><strong>Déclaration d'existence</strong> : toujours dans les vingt jours. Une cessation ou une suspension d'activité serait à signaler dans les trente jours {689}.</li><li><strong>Numéro d'identification fiscal (NIF)</strong> : le projet emploie ce terme pour l'identifiant à avoir avant toute activité {689}, et mentionne encore l'attestation « de NINEA ou de NIF », au timbre de 5 000 FCFA {570}.</li><li><strong>Bénéficiaires effectifs</strong> : toute personne morale devrait tenir un registre des personnes qui détiennent plus de 25 % de ses parts ou droits de vote, et le déclarer {689}.</li><li><strong>Conservation des pièces</strong> : toujours dix ans {696}.</li></ul>""",

"contribution-economique-locale-cel": """<p>Les taux sont repris : 15 % de la valeur locative pour les locaux loués, 20 % pour ceux inscrits au bilan {361}, et 1 % de la valeur ajoutée, au minimum 0,15 % du chiffre d'affaires {368}. Le taux de 20 % serait ramené à 15 % pour les locaux inscrits au bilan d'un contribuable exonéré de contribution foncière {361}.</p>""",

"creer-une-societe-droits-d-enregistrement-statuts": """<p>Les droits sont repris : 10 000 FCFA de droit fixe jusqu'à 100 millions de capital {521}, 1 % au-delà {522}, à enregistrer dans le mois {514}. La société devrait en plus déclarer ses bénéficiaires effectifs en même temps que son existence {689}. Les entreprises nouvelles hors grandes entreprises garderaient trois ans d'exonération d'impôt minimum forfaitaire {46} et de contribution forfaitaire des employeurs {291}.</p>""",

"bail-enregistrement-droit-2-pour-cent": """<p>Le taux de 2 % est repris pour les baux d'immeubles et de fonds de commerce à durée limitée {522}. Les contrats de location de salles, places ou lieux de spectacle gérés par une structure publique seraient enregistrés à 5 %, avant l'événement {514 et 522}.</p>""",

"tva-a-l-importation-douane": """<p>La TVA de 18 % {403}, l'acompte de 3 % sur les produits de consommation {243} et le prélèvement de conformité fiscale de 12 % pour les importateurs qui ne sont pas à jour {244} sont repris. Le déclarant en douane devrait disposer de l'attestation d'imposition de son client avant toute déclaration {706}.</p>""",

"credit-de-tva-remboursement": """<p>Le minimum de 500 000 FCFA {424}, l'instruction en 30 jours et le remboursement dans les quinze jours de l'approbation {427} sont repris, avec l'annulation du crédit non réclamé au bout de deux ans {425}. Le remboursement se ferait en principe par <strong>chèque ou virement</strong>, le certificat de détaxe devenant une option à la demande du contribuable {427}. Aujourd'hui, c'est l'inverse.</p>""",

"quitus-fiscal-marches-publics-precompte-tva": """<p>Le quitus de moins de trois mois resterait exigé avant tout paiement public {719}. Son droit de timbre passerait de 2 000 à 5 000 FCFA {570}. Le précompte de TVA s'étendrait aux contrats payés par les banques, les établissements financiers, les assureurs et les titulaires de titres miniers ou d'hydrocarbures. Il ne s'appliquerait pas aux fournisseurs relevant des grandes et moyennes entreprises, sauf activité relevant d'un ordre professionnel {406}. Les marchés des sociétés nationales seraient enregistrés à 1 % {522}.</p>""",

"exonerations-de-tva-liste": """<p>L'essentiel de la liste est repris {394}. Parmi les ajouts : les aliments de poisson, les huiles d'arachide issues de la production locale, et les achats en suspension de TVA des producteurs d'aliments pour animaux et d'huile végétale, de l'industrie pharmaceutique ou de la transformation de produits locaux. Le matériel et les prestations agricoles listés par arrêté seraient exonérés jusqu'au 31 décembre 2031. Les aliments de volaille et de bétail, déjà exonérés, le resteraient.</p>""",

"taxe-vehicules-de-societes-tvs": """<p>Nous n'avons pas retrouvé cette taxe dans le projet : son titre consacré aux véhicules ne comprend plus que la taxe annuelle perçue sur le carburant et la nouvelle taxe sur la pollution automobile {600 à 604}. Si le texte est adopté ainsi, la taxe sur les voitures particulières des sociétés disparaîtrait, à confirmer après le vote.</p>""",

"taxe-sur-les-conventions-d-assurances": """<p>Les taux sont repris, dont 14 % pour les assurances sans taux particulier {593}. Une taxe sur la pollution automobile s'ajouterait aux primes d'assurance automobile : 7 % pour les véhicules de plus de dix ans, 5 % pour les autres, voitures électriques exemptées {602 et 603}.</p>""",

"alcool-tabac-taxes-specifiques-2025": """<p>Les taux sont repris : 65 % sur les alcools, 40 % sur les boissons alcoolisées produites localement, avec la même taxe additionnelle par litre {453}, et 100 % sur les tabacs {476}. Les nouveaux produits du tabac sans combustion seraient taxés à 40 % {476}. Les charcuteries produites au Sénégal bénéficieraient d'un abattement de 50 % sur la base de leur taxe {448}.</p>""",

"logements-sociaux-avantages-fiscaux-promoteurs": """<p>Le projet intègre ce régime dans le Code, avec les mêmes avantages : impôt sur les sociétés réduit de 50 % pour le programme agréé, TVA suspendue puis définitivement exonérée si les achats ont servi au programme, droits d'enregistrement réduits de 50 % sur les terrains, pour sept ans au plus par programme {837}. La vente de logements par un promoteur agréé pour l'habitat social resterait enregistrée à 1 % {522}.</p>""",

"marquage-fiscal-produits": """<p>Nous n'avons pas retrouvé le marquage fiscal dans le projet de nouveau Code. Il resterait régi par la LFR 2026. Le projet de loi de finances pour 2027, mis en vigueur par le décret n° 2026-2809 du 14 décembre 2026, prévoit qu'il « entrera en vigueur en 2027 », d'abord pour les boissons sucrées, les boissons alcoolisées, les produits du tabac, les cigarettes et les eaux minérales en bouteille ou en sachet.</p>""",

"impot-sur-le-revenu-bareme-parts": """<p>Le projet reprend le même barème, de 0 % à 43 % {177}, et le même tableau de réduction pour charges de famille, avec cinq parts au plus {178}. L'exonération jusqu'à 630 000 FCFA de revenu net imposable est maintenue {59}.</p>""",
}

# ---------------------------------------------------------------- phrases à remplacer : (fiche, champ, avant, après)
REMPLACE = [
("salaires-moins-de-30-ans-contribution-forfaitaire", "court", "CFCE de 3 % et jeunes de moins de 30 ans", "CFCE de 3 % et jeunes de 30 ans au plus"),
("salaires-moins-de-30-ans-contribution-forfaitaire", "h1", "l'allègement annoncé pour les moins de 30 ans", "l'allègement prévu pour les 30 ans au plus"),
("salaires-moins-de-30-ans-contribution-forfaitaire", "desc", "Le nouveau CGI en sortirait les salaires des moins de 30 ans.", "Le projet de nouveau CGI en sortirait les salaires des travailleurs de 30 ans au plus."),
("investissement-avantages-fiscaux", "h1", "les nouveaux avantages annoncés", "les nouveaux avantages du projet de CGI"),
("economie-numerique-plateformes-etrangeres", "corps", "rien de nouveau n'est annoncé à ce stade : leurs revenus", "le projet ne prévoit pas de taxe propre, en dehors du relevé annuel remis par les plateformes {36} : leurs revenus"),
("impot-sur-le-revenu-bareme-parts", "essentiel", "La note du ministère des Finances sur le projet de nouveau CGI, connue par la presse, ne mentionne pas de changement de ce barème ; le texte du projet n'est pas public.",
 "Le projet de nouveau CGI, lu dans le texte transmis à l'Assemblée nationale, reprend ce barème et cette réduction sans changement."),
("salaires-moins-de-30-ans-contribution-forfaitaire", "essentiel", "Le nouveau CGI exclurait de son assiette les salaires des travailleurs de moins de 30 ans, ce qui baisserait le coût de leur embauche.",
 "Le projet de nouveau CGI, en cours d'examen à l'Assemblée nationale, exclurait de son assiette les salaires des travailleurs de 30 ans au plus {294}, ce qui baisserait le coût de leur embauche."),
("salaires-moins-de-30-ans-contribution-forfaitaire", "corps", "Ce que le projet annonce</h2>", "Ce que prévoit le projet de loi</h2>"),
("salaires-moins-de-30-ans-contribution-forfaitaire", "corps", "dont 1 500 000 FCFA à des salariés de moins de 30 ans.", "dont 1 500 000 FCFA à des salariés de 30 ans au plus, sans avantage en nature."),
("salaires-moins-de-30-ans-contribution-forfaitaire", "corps", "Si la mesure annoncée était adoptée telle quelle", "Si le projet était adopté tel quel"),
("investissement-avantages-fiscaux", "essentiel", "Le projet de nouveau CGI annonce un crédit d'impôt recherche et développement, des avantages pour la pharmacie et les secteurs stratégiques, et un régime de recyclage d'actifs.",
 "Le projet de nouveau CGI créerait un crédit d'impôt de 40 % pour la recherche, l'innovation et le développement, une déduction de 50 % du bénéfice pour l'industrie pharmaceutique et un crédit pour la formation des journalistes {273 à 280}."),
("droits-enregistrement-vente-immeuble", "essentiel", "Le nouveau CGI annonce la digitalisation de l'enregistrement.", "Le projet de nouveau CGI maintient le taux de 5 % et rend obligatoire l'enregistrement des ventes sur plan {514 et 522}."),
]

FAQ_REMPLACE = {
("salaire-retenue-a-la-source-abattement-30", "Le nouveau CGI change-t-il l'impôt sur les salaires ?"):
 "Pas pour le calcul : le projet de loi n° 45/2026 reprend l'abattement de 30 % plafonné à 900 000 FCFA {172}, le même barème {177} et la même réduction pour charges de famille {178}. Le changement concerne l'employeur, dont la contribution forfaitaire de 3 % ne porterait plus sur les salaires des travailleurs de 30 ans au plus {294}. Le texte n'est pas encore voté.",
("vehicules-vignette-taxe-importation", "Les voitures électriques seront-elles exonérées ?"):
 "Le projet de nouveau CGI les exempte de la future taxe sur la pollution automobile {602}. Nous n'y avons pas trouvé d'exonération de la taxe de 10 % à l'importation pour les voitures électriques {481}. Le texte n'est pas encore voté.",
("salaires-moins-de-30-ans-contribution-forfaitaire", "Les salaires des moins de 30 ans sont-ils déjà exonérés ?"):
 "Non. C'est une mesure du projet de nouveau CGI, qui vise les travailleurs de 30 ans au plus {294} et doit encore être votée, promulguée et publiée. D'ici là, la CFCE de 3 % s'applique à tous les salaires.",
("investissement-avantages-fiscaux", "Le crédit d'impôt recherche existe-t-il déjà ?"):
 "Non. Le projet de nouveau CGI le crée : 40 % des sommes investies dans la recherche, l'innovation et le développement de nouveaux produits, dans la limite de 50 % du bénéfice imposable, étalés sur cinq exercices {273 à 275}. Les activités éligibles seraient définies par arrêté.",
}

# ---------------------------------------------------------------- fiches réécrites
COMPLET = {}

COMPLET["nouveau-cgi-quand-entre-en-vigueur"] = dict(
desc="Le projet de loi n° 45/2026 portant nouveau Code général des impôts a été rejeté en commission puis renvoyé en commission le 28 décembre 2026. Il n'est pas en vigueur : les étapes qui restent, la date du 1er janvier 2027 et ce qui s'applique en attendant.",
arts="Projet de loi n° 45/2026 portant Code général des impôts",
essentiel="Le projet de loi n° 45/2026 portant Code général des impôts a été adopté en Conseil des ministres le 10 décembre 2026 et transmis à l'Assemblée nationale. La commission des finances l'a rejeté le 26 décembre 2026. En séance plénière le 28 décembre, le ministre des Finances a obtenu son renvoi en commission pour un nouvel examen, sans vote. Le texte peut être amendé. Il devra ensuite être voté, promulgué et publié au Journal officiel. Selon son article 850, les impôts sur le revenu et sur les sociétés, la CGU et les retenues à la source suivraient les nouvelles règles pour les revenus réalisés à compter du 1er janvier 2027. Tant que la loi n'est pas publiée, le Code de 2012 modifié s'applique.".replace("article 850", "article" + NB + "850"),
corps="""
<h2 id="ou-en-est-le-texte">Où en est le texte</h2>
<p>Le texte complet est public depuis le 21 décembre 2026 : 338 pages, 850 articles, cinq livres. Il porte le numéro 45/2026 et remplacerait la loi n° 2012-31 du 31 décembre 2012 {846}. Le président de la République a demandé son examen en priorité. La commission des finances l'a rejeté le samedi 26 décembre 2026. En séance plénière le lundi 28 décembre, le ministre des Finances a demandé son renvoi devant la même commission, sur le fondement de l'article 84 du règlement intérieur de l'Assemblée nationale, et la séance a été levée sans vote. D'après la presse, les discussions portent sur le pouvoir d'achat, la fiscalité des petites activités, l'impôt minimum foncier garanti et les avantages fiscaux accordés par décret.</p>
<p>Nous avons lu les articles du projet qui correspondent aux règles présentées sur ce site. Vous pouvez aussi <a href="https://www.vie-publique.sn/documents/14621/projet-loi-45-2026-code-general-impots-senegal" rel="noopener">consulter le projet sur vie-publique.sn</a>.</p>

<h2 id="les-etapes">Les étapes qui restent</h2>
<div class="table-defile"><table>
<thead><tr><th>Étape</th><th>Ce qui se passe</th><th>État au %(maj)s</th></tr></thead>
<tbody>
<tr><td>1. Conseil des ministres</td><td>Le gouvernement adopte le projet de loi</td><td><span class="etiquette etiquette-ok">Fait le 10 décembre 2026</span></td></tr>
<tr><td>2. Transmission à l'Assemblée nationale</td><td>Le projet n° 45/2026 est inscrit à l'ordre du jour et son texte est public</td><td><span class="etiquette etiquette-ok">Fait</span></td></tr>
<tr><td>3. Examen en commission</td><td>Les députés étudient le texte et peuvent proposer des amendements</td><td><span class="etiquette etiquette-attente">Rejeté le 26 décembre 2026, renvoyé en commission le 28 décembre ; nouvel examen à une date non annoncée</span></td></tr>
<tr><td>4. Vote en séance plénière</td><td>Les députés adoptent, amendent ou rejettent le texte</td><td><span class="etiquette etiquette-attente">Date non annoncée</span></td></tr>
<tr><td>5. Promulgation</td><td>Le président de la République signe la loi, qui reçoit son numéro</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
<tr><td>6. Journal officiel</td><td>La publication fixe le texte qui fait foi</td><td><span class="etiquette etiquette-attente">Attendu</span></td></tr>
</tbody></table></div>
<p>Le vote n'est pas acquis d'avance : la commission des finances a déjà rejeté ce projet une première fois, et l'Assemblée nationale a rejeté la loi de finances rectificative pour 2026 le 3 novembre, puis le projet de loi de finances pour 2027 le 18 novembre 2026.</p>

<h2 id="date">Que dit le projet sur sa date d'application</h2>
<p>Le dernier article tient en une phrase : les dispositions du Titre premier du Livre I s'appliquent aux revenus « acquis perçus ou réalisés à compter du 1er janvier 2027 » {850}. Ce titre couvre l'impôt sur les sociétés, l'impôt sur le revenu, la contribution globale unique, les retenues à la source, les avantages à l'investissement et la contribution forfaitaire des employeurs.</p>
<p>Pour les autres impôts (TVA, droits de timbre et d'enregistrement, contributions foncières, impôt minimum foncier garanti, taxe sur les services numériques, taxe sur la pollution automobile), nous n'avons pas trouvé de date propre dans les dispositions finales. Ils suivraient alors les règles ordinaires d'entrée en vigueur des lois, après publication. Plusieurs mesures attendent aussi un arrêté, comme le barème des valeurs locatives {344}.</p>

<h2 id="en-attendant">Ce qui s'applique en attendant</h2>
<p>Tant que la nouvelle loi n'est pas publiée, le Code général des impôts issu de la loi n° 2012-31 du 31 décembre 2012 reste la référence, avec ses modifications successives, dont la loi n° 2025-17 du 27 septembre 2025 (jeux de hasard, timbre, taxe sur les transferts d'argent, cette dernière abrogée depuis) et la loi de finances rectificative pour 2026, mise en vigueur par le décret n° 2026-2416 du 19 novembre 2026. Toutes les fiches de ce site présentent d'abord ce droit en vigueur, puis, dans un encadré distinct, ce que prévoit le projet.</p>

<h2 id="ce-que-nous-ferons">Ce que ce site fera à chaque étape</h2>
<ul>
<li>Après le vote : signalement des amendements qui changent les mesures décrites ici.</li>
<li>À la publication au Journal officiel : bascule des fiches sur le nouveau Code, avec sa nouvelle numérotation.</li>
</ul>
<p>Suivez l'avancement sur la page <a href="/suivi-du-projet-de-loi/">suivi du projet de loi</a>.</p>
""",
faq=[
("Le nouveau Code général des impôts est-il déjà en vigueur ?", "Non. Le projet de loi n° 45/2026 a été rejeté en commission, puis renvoyé en commission le 28 décembre 2026 pour un nouvel examen. Il doit encore être voté, promulgué et publié au Journal officiel."),
("Le nouveau Code s'appliquera-t-il au 1er janvier 2027 ?", "C'est ce que prévoit le projet pour les impôts sur les revenus : son dernier article vise les revenus acquis, perçus ou réalisés à compter du 1er janvier 2027 {850}. Il faut pour cela que la loi soit votée, promulguée et publiée."),
("Dois-je continuer à appliquer les règles actuelles ?", "Oui. Jusqu'à l'entrée en vigueur de la nouvelle loi, le Code général des impôts de 2012 modifié reste applicable, y compris les mesures de la loi n° 2025-17 et de la loi de finances rectificative pour 2026."),
("Où lire le texte du projet ?", "Sur vie-publique.sn, qui a mis en ligne le projet complet de 850 articles le 21 décembre 2026. Seul le texte publié au Journal officiel fera foi."),
],
sources=[PL45, CAL45, CM, MEFP, L2025])

COMPLET["nouveau-cgi-ce-qui-change-pour-vous"] = dict(
desc="Salarié, employeur, boutiquier, transporteur, profession libérale, propriétaire : ce que prévoit le projet de nouveau CGI n° 45/2026, avec les taux et les articles, comparé à ce que vous payez aujourd'hui.",
arts="Projet de loi n° 45/2026 portant Code général des impôts",
essentiel="Le projet de nouveau CGI garde les grands taux : barème de l'impôt sur le revenu, impôt sur les sociétés à 30 %, TVA à 18 %. Il élargit surtout le nombre de contribuables : montants fixes pour les ambulants, boutiquiers, artisans et transporteurs, retenue de 10 % sur certains honoraires, 1 % sur les courses VTC, impôt minimum foncier de 5 % ou 10 % de la valeur locative, taxe de 3 % sur les services numériques étrangers. Il allège aussi : salaires des travailleurs de 30 ans au plus hors de la contribution forfaitaire, gains de jeux jusqu'à 5 millions exonérés. Rien de tout cela n'est encore en vigueur.",
corps="""
<h2 id="la-logique">La logique de la réforme</h2>
<p>L'exposé des motifs situe la pression fiscale autour de 17,7 % en 2025, sous le seuil de 20 % retenu par l'UEMOA. Le gouvernement dit vouloir « élargir l'assiette » plus qu'augmenter les prélèvements, c'est-à-dire faire contribuer des activités aujourd'hui peu ou pas imposées. Selon la presse, le rendement attendu est de 216,4 milliards de FCFA par an. Ce chiffre ne vient pas des articles que nous avons lus.</p>
<p>Le Code compterait cinq livres, dont un consacré aux taxes parafiscales et aux régimes spécifiques. Une mesure fiscale dérogatoire prise hors du Code serait nulle {840}.</p>

<h2 id="ce-qui-ne-change-pas">Ce qui ne changerait pas</h2>
<ul>
<li>Le barème de l'impôt sur le revenu et la réduction pour charges de famille {177 et 178}.</li>
<li>L'abattement de 30 % sur les salaires, plafonné à 900 000 FCFA {172}, et celui de 40 % sur les pensions {168}.</li>
<li>L'impôt sur les sociétés à 30 % {43} et la TVA à 18 % {403}.</li>
<li>Le seuil de 50 millions de FCFA de la contribution globale unique {133}.</li>
<li>Les droits de 5 % sur les ventes d'immeubles {522} et l'abattement de 200 millions sur les successions {518}.</li>
</ul>

<h2 id="par-profil">Ce qui changerait, par profil</h2>
<div class="table-defile table-cartes"><table>
<thead><tr><th>Vous êtes</th><th>Aujourd'hui</th><th>Projet n° 45/2026</th><th>Fiche</th></tr></thead>
<tbody>
<tr><td>Marchand ambulant, tablier, boutiquier</td><td data-l="Aujourd'hui">2 % du chiffre d'affaires, minimum 25 000 FCFA</td><td data-l="Projet">Montant fixe : 10 000, 15 000 ou 50 000 FCFA par an {141}</td><td><a href="/fiches/secteur-informel-nouveau-cgi/">Lire la fiche</a></td></tr>
<tr><td>Artisan, coiffeur, restaurateur</td><td data-l="Aujourd'hui">2 % ou 5 % du chiffre d'affaires</td><td data-l="Projet">Montant fixe : 50 000 ou 100 000 FCFA par an {141}</td><td><a href="/fiches/secteur-informel-nouveau-cgi/">Lire la fiche</a></td></tr>
<tr><td>Transporteur à la CGU</td><td data-l="Aujourd'hui">5 % du chiffre d'affaires</td><td data-l="Projet">De 100 000 à 415 000 FCFA selon le véhicule {141}</td><td><a href="/fiches/secteur-informel-nouveau-cgi/">Lire la fiche</a></td></tr>
<tr><td>Pêcheur, agriculteur, éleveur</td><td data-l="Aujourd'hui">Pas de forfait dédié</td><td data-l="Projet">Contribution globale agricole de 50 000 à 125 000 FCFA {158}</td><td><a href="/fiches/secteur-informel-nouveau-cgi/">Lire la fiche</a></td></tr>
<tr><td>Chauffeur VTC ou livreur indépendant</td><td data-l="Aujourd'hui">Pas de retenue propre</td><td data-l="Projet">1 % par course, 0,5 % pour un livreur, prélevés par la plateforme {209}</td><td><a href="/fiches/retenues-a-la-source-prestataires-loyers/">Lire la fiche</a></td></tr>
<tr><td>Employeur</td><td data-l="Aujourd'hui">3 % sur toute la masse salariale</td><td data-l="Projet">3 %, hors salaires des travailleurs de 30 ans au plus {294}</td><td><a href="/fiches/salaires-moins-de-30-ans-contribution-forfaitaire/">Lire la fiche</a></td></tr>
<tr><td>Profession libérale</td><td data-l="Aujourd'hui">5 % dans certains cas, 10 % libératoire pour les soins en clinique</td><td data-l="Projet">10 % retenus par les grandes entreprises et les banques, à déduire de l'impôt {230}</td><td><a href="/fiches/professions-liberales-retenue-a-la-source/">Lire la fiche</a></td></tr>
<tr><td>Propriétaire</td><td data-l="Aujourd'hui">Contribution foncière de 5 %, résidence principale largement exonérée</td><td data-l="Projet">Impôt minimum de 5 % ou 10 % de la valeur locative {344}</td><td><a href="/fiches/contribution-fonciere-impot-sur-les-proprietes/">Lire la fiche</a></td></tr>
<tr><td>Bailleur</td><td data-l="Aujourd'hui">Option pour la contribution globale foncière</td><td data-l="Projet">Option non reprise dans le projet</td><td><a href="/fiches/revenus-fonciers-loyers-cgf/">Lire la fiche</a></td></tr>
<tr><td>Joueur</td><td data-l="Aujourd'hui">20 % retenus sur les gains</td><td data-l="Projet">10 %, sur la part du gain net au-delà de 5 millions {232}</td><td><a href="/fiches/jeux-de-hasard-lutte-droits-d-auteur/">Lire la fiche</a></td></tr>
<tr><td>Lutteur, artiste, auteur</td><td data-l="Aujourd'hui">Règles ordinaires de l'impôt sur le revenu</td><td data-l="Projet">Retenue de 10 %, qui solde l'impôt {220 à 227}</td><td><a href="/fiches/jeux-de-hasard-lutte-droits-d-auteur/">Lire la fiche</a></td></tr>
<tr><td>Automobiliste</td><td data-l="Aujourd'hui">Taxe de 14 % sur l'assurance</td><td data-l="Projet">Taxe pollution de 5 % ou 7 % en plus, voitures électriques exemptées {603}</td><td><a href="/fiches/vehicules-vignette-taxe-importation/">Lire la fiche</a></td></tr>
<tr><td>Entreprise numérique étrangère</td><td data-l="Aujourd'hui">TVA de 18 %</td><td data-l="Projet">Taxe de 3 % en plus, au-delà de 50 millions de FCFA facturés ou de 1 000 utilisateurs {446 et 447}</td><td><a href="/fiches/economie-numerique-plateformes-etrangeres/">Lire la fiche</a></td></tr>
<tr><td>Investisseur, industriel</td><td data-l="Aujourd'hui">Crédit d'impôt de 30 % ou 40 %</td><td data-l="Projet">Même crédit, plus recherche et développement, pharmacie et presse {272 à 280}</td><td><a href="/fiches/investissement-avantages-fiscaux/">Lire la fiche</a></td></tr>
<tr><td>Contribuable contrôlé</td><td data-l="Aujourd'hui">Commissions supprimées en 2025</td><td data-l="Projet">Commission paritaire de conciliation {775}</td><td><a href="/fiches/controle-fiscal-verification-delais/">Lire la fiche</a></td></tr>
</tbody></table></div>

<h2 id="a-surveiller">Trois points à surveiller pour une entreprise</h2>
<ul>
<li>Payer plus de 1 000 000 FCFA en espèces sur une facture ferait perdre la déduction de la charge {9}.</li>
<li>Acheter pour plus de 100 000 FCFA à un fournisseur local sans identifiant fiscal aussi {9}.</li>
<li>Le barème du train de vie serait fortement relevé : 5 000 000 FCFA de revenu supposé pour une voiture de moins de 15 CV, contre 2 000 000 aujourd'hui {173}. Voir la <a href="/fiches/train-de-vie-revenu-minimum-imposable/">fiche train de vie</a>.</li>
</ul>

<h2 id="ce-qu-on-ne-sait-pas">Ce que nous ne savons pas encore</h2>
<ul>
<li>Les amendements que l'Assemblée nationale apportera.</li>
<li>Le barème des valeurs locatives par zone, renvoyé à un arrêté {344}.</li>
<li>La date d'application des mesures qui ne portent pas sur les revenus.</li>
</ul>
""",
faq=[
("Le nouveau CGI augmente-t-il les impôts ?", "Les grands taux sont repris sans changement : impôt sur le revenu, impôt sur les sociétés, TVA. Le projet fait en revanche entrer de nouveaux contribuables, crée un impôt minimum foncier et deux taxes nouvelles, sur les services numériques étrangers et sur la pollution automobile. Certains paieraient moins, par exemple beaucoup de boutiquiers et les employeurs de jeunes."),
("Les salariés paieront-ils plus d'impôt sur le revenu ?", "Le projet reprend le même barème, le même abattement et la même réduction pour charges de famille {172, 177 et 178}."),
("Quand ces mesures s'appliqueraient-elles ?", "Pour les impôts sur les revenus, le projet vise ceux réalisés à compter du 1er janvier 2027 {850}, à condition que la loi soit votée, promulguée et publiée."),
],
sources=[PL45, SENEGO_PJ, MEFP, CM])

COMPLET["secteur-informel-nouveau-cgi"] = dict(
desc="Marchand ambulant 10 000 FCFA, boutique 50 000, transporteur dès 100 000 : les montants fixes du projet de nouveau CGI pour le commerce, l'artisanat, le transport, la pêche et l'agriculture, comparés à la CGU d'aujourd'hui.",
arts="CGI, art. 134 à 147, 200 et 633 ; projet de loi n° 45/2026",
essentiel="Aujourd'hui, un commerçant ou un prestataire, personne physique, dont le chiffre d'affaires ne dépasse pas 50 millions de FCFA relève de la contribution globale unique (CGU) : 2 % du chiffre d'affaires pour les commerçants, 5 % pour les prestataires, avec un minimum (art. 135 et 141). Le projet de nouveau CGI, pas encore voté, remplacerait ce pourcentage par des montants fixes pour les détaillants, les artisans et les transporteurs : 10 000 FCFA par an pour un marchand ambulant, 50 000 FCFA pour une boutique, 100 000 FCFA pour un véhicule de 8 places au plus {141}. Il créerait aussi une contribution globale agricole {158}.",
faq=[
("Combien paierait un marchand ambulant ?", "10 000 FCFA par an selon le projet {141}, à payer en une fois avant le 1er mars {143}. Aujourd'hui, la CGU d'un commerçant est de 2 % du chiffre d'affaires, avec un minimum de 25 000 FCFA (CGI, art. 141)."),
("Combien paierait un taxi ou un car rapide ?", "Selon le projet, 100 000 FCFA par an jusqu'à 8 places, 150 000 FCFA de 9 à 16 places et 170 000 FCFA de 17 à 35 places {141}. La quittance serait exigée avant la visite technique {142}."),
("Un commerçant de l'informel doit-il payer la TVA ?", "Non, s'il relève de la contribution globale unique : la CGU remplace notamment la TVA (CGI, art. 134). Le projet maintient cette règle {132}."),
("Pourra-t-on payer ses impôts par Wave ou Orange Money ?", "Le projet admet les paiements « effectués par tout moyen de communication », dans des conditions fixées par arrêté {713}. Il ne cite aucun opérateur."),
("Qu'est-ce que la contribution globale agricole ?", "Un impôt fixe prévu par le projet pour les pêcheurs, planteurs, agriculteurs, exploitants forestiers et éleveurs, personnes physiques, jusqu'à 50 millions de FCFA de chiffre d'affaires : de 50 000 à 125 000 FCFA par an {154 à 158}."),
],
sources=[CGI("art. 134 à 147, 200 et 633"), PL45, MEFP])

SECT_INFORMEL = """<h2 id="ce-que-le-projet-prevoit">Ce que prévoit le projet de loi</h2>
""" + encart("""<p>Le seuil de 50 millions de FCFA est maintenu {133}. Pour les secteurs suivants, la CGU deviendrait un montant fixe par an {141}.</p>
<div class="table-defile"><table><thead><tr><th>Commerce de détail</th><th>Montant annuel</th></tr></thead><tbody>
<tr><td>Marchand ambulant</td><td>10 000 FCFA</td></tr>
<tr><td>Tablier</td><td>15 000 FCFA</td></tr>
<tr><td>Vente par catalogue ou site internet</td><td>25 000 FCFA</td></tr>
<tr><td>Boutique</td><td>50 000 FCFA</td></tr></tbody></table></div>
<div class="table-defile"><table><thead><tr><th>Artisanat</th><th>Montant annuel</th></tr></thead><tbody>
<tr><td>Bâtiment : plombier, électricien, menuisier, maçon, carreleur, peintre</td><td>50 000 FCFA</td></tr>
<tr><td>Service : coiffeur, esthéticien, mécanicien, fleuriste</td><td>50 000 FCFA</td></tr>
<tr><td>Tailleur, potier, horloger, boucher, poissonnier, photographe</td><td>50 000 FCFA</td></tr>
<tr><td>Ébéniste, styliste, bijoutier</td><td>100 000 FCFA</td></tr>
<tr><td>Restaurateur</td><td>100 000 FCFA</td></tr></tbody></table></div>
<div class="table-defile"><table><thead><tr><th>Transport</th><th>Montant annuel</th></tr></thead><tbody>
<tr><td>Personnes, jusqu'à 8 places</td><td>100 000 FCFA</td></tr>
<tr><td>9 à 16 places</td><td>150 000 FCFA</td></tr>
<tr><td>17 à 35 places</td><td>170 000 FCFA</td></tr>
<tr><td>36 à 45 places</td><td>255 000 FCFA</td></tr>
<tr><td>46 places ou plus</td><td>330 000 FCFA</td></tr>
<tr><td>Marchandises, jusqu'à 10 tonnes</td><td>190 000 FCFA</td></tr>
<tr><td>Plus de 10 à 15 tonnes</td><td>245 000 FCFA</td></tr>
<tr><td>Plus de 15 à 24 tonnes</td><td>320 000 FCFA</td></tr>
<tr><td>Plus de 24 tonnes et tracteurs de semi-remorques</td><td>415 000 FCFA</td></tr></tbody></table></div>
<div class="table-defile"><table><thead><tr><th>Contribution globale agricole {158}</th><th>Montant annuel</th></tr></thead><tbody>
<tr><td>Pêcheur, permis A, B ou C</td><td>50 000, 75 000 ou 100 000 FCFA</td></tr>
<tr><td>Planteur, agriculteur, exploitant forestier</td><td>100 000 FCFA</td></tr>
<tr><td>Éleveur</td><td>125 000 FCFA</td></tr></tbody></table></div>
<ul>
<li>Les autres activités resteraient au pourcentage : 2 % pour le commerce et la production, 5 % pour les services, 4 % pour les activités mixtes {138}.</li>
<li>Un impôt de 100 000 FCFA au plus se paierait en une fois, avant le 1er mars {143}. La déclaration serait due au plus tard le 30 avril {145}.</li>
<li>Pour un véhicule de transport public, la quittance serait demandée avant la visite technique {142}.</li>
<li>Les commerçants grossistes seraient exclus de la CGU {134}.</li>
</ul>
<p>Le projet ne dit pas expressément si la CGU due en 2027 sur le chiffre d'affaires de 2026 suivrait l'ancien tarif : à confirmer après le vote. Le montant d'un transporteur est fixé selon « la nature du véhicule », sans préciser le cas de plusieurs véhicules.</p>""")

COMPLET["professions-liberales-retenue-a-la-source"] = dict(
h1="Médecins, avocats, consultants : la retenue de 10 % aujourd'hui et dans le projet de nouveau CGI",
title="Retenue à la source 10 % professions libérales Sénégal : médecins, avocats, nouveau CGI 2026",
desc="Aujourd'hui, les cliniques retiennent 10 % sur les honoraires des soignants non salariés. Le projet de nouveau CGI étendrait une retenue de 10 % aux professions libérales payées par les grandes entreprises et les banques. Ce qui change, avec un exemple.",
arts="CGI, art. 200 et 212 ter ; projet de loi n° 45/2026",
essentiel="Depuis la loi de finances pour 2025, les établissements de soins privés retiennent 10 % du montant hors taxes des sommes versées aux médecins et paramédicaux qui ne sont pas leurs salariés ; cette retenue est libératoire de l'impôt sur le revenu (art. 212 ter). Le projet de nouveau CGI garderait ce taux, mais la retenue deviendrait un acompte à déduire de l'impôt déclaré {229}. Il créerait la même retenue de 10 % sur les honoraires versés aux professions libérales ou réglementées, exercées par une personne physique, lorsque le payeur est une grande entreprise, une banque ou un établissement de crédit {230}. Ce texte n'est pas encore voté.",
sources=[CGI("art. 185, 200 et 212 ter"), PL45, MEFP])

SECT_LIB = """<h2 id="ce-que-le-projet-prevoit">Ce que prévoit le projet de loi</h2>
""" + encart("""<ul>
<li><strong>Professions libérales ou réglementées</strong> : retenue de <strong>10 %</strong> du montant brut hors taxes. Elle serait opérée par les personnes morales suivies par le service des grandes entreprises, les banques et les établissements de crédit, sur les prestations d'une personne physique {230}. Le texte ne donne pas de liste de professions.</li>
<li><strong>Soignants non salariés des établissements de soins privés</strong> : toujours 10 %, mais imputable sur l'impôt sur le revenu, donc plus libératoire {229}. Il faudrait déclarer ces honoraires et payer, le cas échéant, le complément au barème.</li>
<li><strong>Autres clients</strong> : la retenue de 5 % dès 25 000 FCFA est maintenue pour les exploitants individuels non effectivement imposés au réel {206}.</li>
<li><strong>Reversement</strong> : dans les quinze premiers jours du mois suivant.</li>
</ul>
<p>Exemple : une banque règle 2 000 000 FCFA hors taxes à un avocat exerçant à titre individuel. Elle retiendrait 200 000 FCFA et verserait 1 800 000 FCFA. L'avocat déduirait ces 200 000 FCFA de son impôt sur le revenu de l'année.</p>""")

FAQ_LIB = {
"Un avocat subit-il une retenue sur ses honoraires ?":
 "Aujourd'hui, la retenue de 5 % de l'article 200 vise les exploitants individuels non effectivement soumis à un régime d'imposition d'après les bénéfices réels, pour les factures d'au moins 25 000 FCFA. Pour un avocat à la déclaration contrôlée, son application dépend de la lecture de cette condition : interrogez la DGID. Le projet de nouveau CGI prévoit une retenue de 10 % sur les honoraires des professions libérales ou réglementées payés par les grandes entreprises, les banques et les établissements de crédit {230}.",
"La retenue dispense-t-elle de déclarer ses revenus ?":
 "Aujourd'hui, la retenue de l'article 212 ter est libératoire pour les sommes concernées. Dans le projet de nouveau CGI, les retenues de 10 % s'imputeraient sur l'impôt sur le revenu {229 et 230} : la déclaration annuelle serait donc nécessaire.",
}

COMPLET["economie-numerique-plateformes-etrangeres"] = dict(
desc="Les services numériques vendus au Sénégal supportent déjà la TVA de 18 %. Le projet de nouveau CGI ajouterait une taxe de 3 % pour les entreprises étrangères au-delà de 50 millions de FCFA facturés ou de 1 000 utilisateurs. Le point.",
arts="CGI, art. 355, 355 bis, 363, 369 et 691 bis ; arrêté n° 034269 ; projet de loi n° 45/2026",
essentiel="Le taux normal de TVA est de 18 % (art. 369) et s'applique aussi aux prestations de services numériques, la TVA étant collectée par la plateforme ou le fournisseur (CGI, art. 355 bis). Le rythme de déclaration est incertain : la loi prévoit une déclaration trimestrielle, l'arrêté n° 034269 une déclaration mensuelle. Le projet de nouveau CGI, pas encore voté, créerait une taxe de 3 % sur les services numériques des entreprises non résidentes qui facturent plus de 50 millions de FCFA par an au Sénégal ou y comptent plus de 1 000 utilisateurs {446 et 447}.",
faq_maj={"Qu'est-ce que la présence significative ?": "Dans le projet de nouveau CGI, une entreprise étrangère a une « présence numérique significative » si, sur un exercice, elle facture plus de 50 millions de FCFA de services numériques à des clients situés au Sénégal, ou si elle y compte plus de 1 000 utilisateurs, clients ou titulaires de comptes {446}. Un seul des deux seuils suffit."},
faq_plus=[("Mon abonnement va-t-il coûter plus cher ?", "Le projet fait payer la taxe de 3 % à l'entreprise étrangère, pas à l'abonné {446}. Il ne dit pas si elle pourra être répercutée sur les prix."),
 ("Les vendeurs sur une plateforme devront-ils être déclarés ?", "Le projet impose aux plateformes de remettre chaque année à leurs vendeurs et prestataires un relevé de leurs transactions, avant le 31 janvier, et de le transmettre à l'administration fiscale avant le 30 avril {36}.")],
sources=[CGI("art. 36, 355, 355 bis, 363, 369 et 691 bis ; arrêté n° 034269 du 8 novembre 2023 reproduit dans l'édition annotée"), PL45, MEFP])

SECT_NUM = """<h2 id="ce-que-le-projet-prevoit">Ce que prévoit le projet de loi</h2>
""" + encart("""<ul>
<li><strong>Taxe sur les services numériques</strong> de <strong>3 %</strong> du montant brut payé par le client, à la charge des entreprises non résidentes {446 et 447}.</li>
<li><strong>Qui</strong> : celles qui dépassent, sur un exercice, 50 millions de FCFA facturés à des clients situés au Sénégal ou 1 000 utilisateurs, clients ou titulaires de comptes.</li>
<li><strong>Quels services</strong> : streaming, téléchargement, jeux en ligne, abonnements, publicité en ligne, monétisation de données, commissions des places de marché, informatique en nuage et logiciels en ligne.</li>
<li><strong>Déclaration</strong> : chaque trimestre, au plus tard le 15 janvier, avril, juillet et octobre {447}.</li>
<li><strong>TVA</strong> : toujours due à 18 %, collectée par l'intermédiaire ou le fournisseur {388 et 403}.</li>
<li><strong>Relevés des plateformes</strong> : un document annuel par vendeur ou prestataire, transmis aussi à l'administration {36}.</li>
<li><strong>VTC et livraison</strong> : la plateforme retiendrait 1 % sur chaque course d'un chauffeur indépendant et 0,5 % pour un livreur indépendant {209}.</li>
</ul>
<p>Exemple : un service de streaming étranger qui encaisse 200 millions de FCFA par an au Sénégal devrait 6 millions de FCFA de taxe.</p>""")

COMPLET["jeux-de-hasard-lutte-droits-d-auteur"] = dict(
desc="Aujourd'hui, 20 % sont retenus sur les gains de jeux. Le projet de nouveau CGI passerait à 10 % au-delà de 5 millions, et prévoit une retenue de 10 % pour les lutteurs et les droits d'auteur. Exemples chiffrés.",
arts="CGI, art. 200, 212 quater et 212 quinquies (loi n° 2025-17) ; projet de loi n° 45/2026",
essentiel="La loi n° 2025-17 a institué une taxe de 20 % sur les revenus des opérateurs de jeux de hasard et un prélèvement de 20 % sur les gains versés aux joueurs. Le projet de nouveau CGI, pas encore voté, ramènerait le prélèvement sur les gains à 10 %, sur la seule part du gain net qui dépasse 5 millions de FCFA {232}, et celui des opérateurs à 5 % {231}. Il créerait une retenue de 10 %, qui solde l'impôt sur le revenu, sur les cachets de lutte professionnelle {220 à 222} et sur les droits d'auteur et droits voisins {224 à 226}.",
faq=[
("Les gains au PMU ou aux paris sont-ils imposés ?", "Oui. Depuis la loi n° 2025-17, un prélèvement de 20 % est retenu sur les gains versés aux joueurs. Le projet de nouveau CGI exonérerait les gains nets jusqu'à 5 millions de FCFA et prélèverait 10 % sur la partie supérieure {232}."),
("Les lutteurs paient-ils des impôts sur leurs cachets ?", "Leurs revenus relèvent aujourd'hui de l'impôt sur le revenu. Le projet prévoit une retenue de 10 % sur le montant brut du contrat, libératoire de l'impôt sur le revenu {220 à 222}. Le contrat entre le lutteur et le promoteur serait aussi enregistré, avant le combat, au taux de 5 % {514 et 522}."),
("Un artiste devra-t-il encore déclarer ses droits d'auteur ?", "Selon le projet, la retenue de 10 % opérée par l'organe chargé de la gestion des droits d'auteur serait libératoire de l'impôt sur le revenu pour ces sommes {226}. Ses autres revenus, comme les cachets de concert, suivraient les règles ordinaires."),
],
sources=[L2025, CGI("art. 200"), PL45, MEFP])

SECT_JEUX = """<h2 id="ce-que-le-projet-prevoit">Ce que prévoit le projet de loi</h2>
""" + encart("""<ul>
<li><strong>Gains des joueurs</strong> : exonérés jusqu'à <strong>5 000 000 FCFA</strong> de gain net des mises, puis <strong>10 %</strong> sur la partie supérieure. Le prélèvement solderait l'impôt sur le revenu {232}.</li>
<li><strong>Opérateurs, agrégateurs et prestataires techniques</strong> : <strong>5 %</strong>, sur les mises moins les gains pour les opérateurs, sur les commissions ou rémunérations hors taxes pour les autres {231}.</li>
<li><strong>Tickets et bulletins</strong> : droit de timbre de 7 % des sommes engagées {568}.</li>
<li><strong>Lutte professionnelle</strong> : <strong>10 %</strong> du montant brut du contrat, retenus par l'autorité chargée de la lutte et libératoires {220 à 222}.</li>
<li><strong>Droits d'auteur et droits voisins</strong> : <strong>10 %</strong> du montant brut versé, retenus par l'organe de gestion et libératoires {224 à 226}.</li>
</ul>
<div class="table-defile"><table><thead><tr><th>Exemple</th><th>Aujourd'hui</th><th>Projet</th></tr></thead><tbody>
<tr><td>Gain net de 500 000 FCFA</td><td>100 000 FCFA retenus</td><td>0</td></tr>
<tr><td>Gain net de 8 000 000 FCFA</td><td>1 600 000 FCFA retenus</td><td>300 000 FCFA (10 % de 3 000 000)</td></tr>
<tr><td>Cachet de lutte de 10 000 000 FCFA</td><td>Barème de l'impôt sur le revenu</td><td>1 000 000 FCFA, sans autre impôt sur le revenu</td></tr>
</tbody></table></div>""")

SECTIONS = {
"secteur-informel-nouveau-cgi": SECT_INFORMEL,
"professions-liberales-retenue-a-la-source": SECT_LIB,
"economie-numerique-plateformes-etrangeres": SECT_NUM,
"jeux-de-hasard-lutte-droits-d-auteur": SECT_JEUX,
}

EX_AWA = ("puis le solde à sa mise en recouvrement (art. 144).</p>",
 "puis le solde à sa mise en recouvrement (art. 144).</p>\n<p>Avec le projet de nouveau CGI, la même boutique paierait 50 000 FCFA par an {141}.</p>")

VIEUX = re.compile(r'<div class="encart-projet">.*?</div>(?!\s*</table>)', re.S)


def _maj_sources(src):
    """Le texte du projet remplace la note du ministère et les déclarations de presse."""
    out, mis = [], False
    for s in src:
        if s[1] in ("projet", "declaration") or s[0].startswith("Seneweb, «"):
            if not mis:
                out.append(PL45)
                mis = True
        else:
            out.append(s)
    if not mis:
        out.append(PL45)
    return out


def appliquer(fiches):
    out = []
    vus = set()
    for f in fiches:
        f = dict(f)
        s = f["slug"]
        c = COMPLET.get(s)
        if c:
            vus.add(s)
            for k in ("h1", "title", "desc", "arts", "essentiel", "corps", "faq", "sources"):
                if k in c:
                    f[k] = c[k]
            if s in SECTIONS:
                debut = f["corps"].index('<h2 id="ce-que-le-projet-annonce">')
                suite = f["corps"].find("<h2 ", debut + 5)
                suite = len(f["corps"]) if suite < 0 else suite
                f["corps"] = f["corps"][:debut] + SECTIONS[s] + "\n\n" + f["corps"][suite:]
            if s == "secteur-informel-nouveau-cgi":
                assert EX_AWA[0] in f["corps"]
                f["corps"] = f["corps"].replace(EX_AWA[0], EX_AWA[1])
            if s == "professions-liberales-retenue-a-la-source":
                assert set(FAQ_LIB) <= {q for q, _ in f["faq"]}
                f["faq"] = [(q, FAQ_LIB.get(q, r)) for q, r in f["faq"]]
            if "faq_maj" in c:
                assert set(c["faq_maj"]) <= {q for q, _ in f["faq"]}
                f["faq"] = [(q, c["faq_maj"].get(q, r)) for q, r in f["faq"]] + c["faq_plus"]
        elif s in ENCARTS:
            vus.add(s)
            n = len(VIEUX.findall(f["corps"]))
            assert n <= 1, (s, n)
            neuf = encart(ENCARTS[s])
            if n:
                f["corps"] = VIEUX.sub(lambda m: neuf, f["corps"])
            else:
                f["corps"] = f["corps"].rstrip() + '\n<h2 id="projet-cgi">Ce que prévoit le projet de nouveau CGI</h2>\n' + neuf + "\n"
            f["sources"] = _maj_sources(f["sources"])
        elif s == "salaire-retenue-a-la-source-abattement-30":
            vus.add(s)
            f["sources"] = _maj_sources(f["sources"])
        for sl, champ, avant, apres in REMPLACE:
            if sl == s:
                assert avant in f[champ], (s, avant)
                f[champ] = f[champ].replace(avant, apres)
        f["faq"] = [(q, FAQ_REMPLACE.get((s, q), r)) for q, r in f["faq"]]
        for k in ("essentiel", "corps"):
            f[k] = p(f[k])
        f["faq"] = [(q, p(r)) for q, r in f["faq"]]
        out.append(f)
    manque = [f["slug"] for f in fiches if f["slug"] not in vus]
    assert not manque, manque
    for s, q in FAQ_REMPLACE:
        assert any(f["slug"] == s and q in [x for x, _ in f["faq"]] for f in out), (s, q)
    return out


# ---------------------------------------------------------------- page « Nouveau CGI » : (titre, texte, source, fiche)
_A = lambda n: "Projet de loi n° 45/2026, " + ("articles" if re.search(r"[,àet]", n) else "article") + NB + n.replace(" ", NB)
MESURES = [
 ("Commerce, artisanat, transport : un montant fixe par an", "Pour les personnes physiques jusqu'à 50 millions de FCFA de chiffre d'affaires, le pourcentage serait remplacé par un forfait : 10 000 FCFA pour un marchand ambulant, 15 000 pour un tablier, 50 000 pour une boutique, 50 000 ou 100 000 pour un artisan, de 100 000 à 330 000 pour un transporteur de personnes et de 190 000 à 415 000 pour un transporteur de marchandises.", _A("141"), "secteur-informel-nouveau-cgi"),
 ("Les salaires des 30 ans au plus hors de la contribution des employeurs", "La contribution forfaitaire resterait de 3 %, mais les salaires et avantages d'un travailleur âgé de trente ans au plus sortiraient de l'assiette. L'article ne fixe ni durée, ni condition de contrat.", _A("294 et 295"), "salaires-moins-de-30-ans-contribution-forfaitaire"),
 ("Un impôt minimum foncier, même sur la résidence principale", "Impôt minimum foncier garanti de 5 % de la valeur locative annuelle pour la résidence principale et de 10 % pour tout autre immeuble, dû du seul fait de la détention du bien. La valeur locative suivrait un barème par zone fixé par arrêté.", _A("344"), "contribution-fonciere-impot-sur-les-proprietes"),
 ("Professions libérales : 10 % retenus par les grands payeurs", "Les grandes entreprises, les banques et les établissements de crédit retiendraient 10 % des honoraires d'un professionnel exerçant à titre individuel. La somme se déduirait de l'impôt sur le revenu. La retenue de 10 % des cliniques deviendrait elle aussi un acompte.", _A("229 et 230"), "professions-liberales-retenue-a-la-source"),
 ("Services numériques étrangers : une taxe de 3 %", "Elle viserait les entreprises non résidentes qui facturent plus de 50 millions de FCFA par an au Sénégal ou y comptent plus de 1 000 utilisateurs : streaming, publicité en ligne, places de marché, logiciels en ligne.", _A("446 et 447"), "economie-numerique-plateformes-etrangeres"),
 ("Jeux : les gains jusqu'à 5 millions exonérés", "Le prélèvement sur les gains passerait de 20 % à 10 %, et seulement sur la part du gain net au-delà de 5 millions de FCFA. Les opérateurs paieraient 5 % sur les mises diminuées des gains.", _A("231 et 232"), "jeux-de-hasard-lutte-droits-d-auteur"),
 ("Lutteurs et artistes : 10 %, et l'impôt est soldé", "Une retenue de 10 % s'appliquerait au montant brut des contrats de lutte professionnelle et aux droits d'auteur et droits voisins. Elle serait libératoire de l'impôt sur le revenu.", _A("220 à 227"), "jeux-de-hasard-lutte-droits-d-auteur"),
 ("VTC et livraison : 1 % et 0,5 % par course", "La plateforme retiendrait 1 % du montant versé à un chauffeur indépendant et 0,5 % pour un livreur indépendant. Les plateformes transmettraient aussi chaque année un relevé des transactions de leurs utilisateurs.", _A("36 et 209"), "retenues-a-la-source-prestataires-loyers"),
 ("Pêche, agriculture, élevage : une contribution globale agricole", "Un montant fixe de 50 000 à 100 000 FCFA pour les pêcheurs selon leur permis, 100 000 FCFA pour les planteurs, agriculteurs et exploitants forestiers, 125 000 FCFA pour les éleveurs, jusqu'à 50 millions de FCFA de chiffre d'affaires.", _A("154 à 158"), "secteur-informel-nouveau-cgi"),
 ("Une taxe sur la pollution automobile", "Collectée avec l'assurance automobile : 7 % de la prime pour les véhicules de plus de dix ans, 5 % pour les autres. Les voitures électriques en seraient exemptées.", _A("602 et 603"), "vehicules-vignette-taxe-importation"),
 ("Loyers : la contribution globale foncière n'est pas reprise", "Nous n'avons pas retrouvé cette option dans le projet. Les propriétaires déclareraient leur revenu net foncier, après une déduction forfaitaire de 30 %. La retenue de 5 % sur les loyers est maintenue.", _A("71 à 80 et 207"), "revenus-fonciers-loyers-cgf"),
 ("Investissement : recherche, pharmacie, presse", "Nouveau crédit d'impôt de 40 % pour la recherche, l'innovation et le développement, déduction de 50 % du bénéfice pour l'industrie pharmaceutique jusqu'à fin 2036, crédit pour la formation des journalistes. Le crédit d'impôt pour investissement est maintenu à 40 % ou 30 %.", _A("272 à 280"), "investissement-avantages-fiscaux"),
 ("Paiements en espèces et fournisseurs sans identifiant", "Une charge payée en espèces au-delà de 1 000 000 FCFA par facture, ou un achat de plus de 100 000 FCFA à un fournisseur local sans identifiant fiscal, ne serait plus déductible du bénéfice.", _A("9"), "impot-sur-les-societes-imf-acomptes"),
 ("TVA : un précompte étendu aux banques et aux assureurs", "Le taux de 18 % ne change pas. Les banques, établissements financiers, assureurs et titulaires de titres miniers retiendraient la TVA de leurs fournisseurs, comme l'État le fait déjà.", _A("403 et 406"), "tva-taux-declaration-facture-electronique"),
 ("Train de vie : un barème nettement relevé", "Le revenu minimum supposé passerait par exemple de 2 000 000 à 5 000 000 FCFA pour une voiture de moins de 15 CV, et de 400 000 à 900 000 FCFA par employé de maison.", _A("173"), "train-de-vie-revenu-minimum-imposable"),
 ("Contrôle fiscal : retour des commissions, démarches en ligne", "Une commission paritaire de conciliation pourrait être saisie dans les trente jours de la confirmation d'un redressement. Les actes pourraient être transmis et signés électroniquement.", _A("771 à 776 et 841"), "controle-fiscal-verification-delais"),
]
IDENTIQUES = p("<ul><li>Barème de l'impôt sur le revenu, de 0 % à 43 %, et réduction pour charges de famille {177 et 178}.</li><li>Abattement de 30 % sur les salaires {172} et de 40 % sur les pensions {168}.</li><li>Impôt sur les sociétés à 30 % {43}, impôt minimum forfaitaire de 0,5 % avec les plafonds de la LFR 2026 {47}.</li><li>TVA à 18 %, et 10 % pour l'hébergement touristique agréé {403}.</li><li>Seuil de 50 millions de FCFA de la contribution globale unique {133}.</li><li>Dispense de timbre jusqu'à 100 000 FCFA, 1 % au-delà {568}.</li><li>Droits de 5 % sur les ventes d'immeubles {522}, abattement de 200 millions sur les successions {518}.</li><li>Pénalités de 25 %, 50 % et 100 %, intérêts de retard {730 et 731}.</li></ul>")
