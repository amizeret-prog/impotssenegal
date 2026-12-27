/* Sama Kaye, le carnet de l'indépendant (impotssenegal.com/carnet).
 * Hors ligne d'abord : tout est gardé sur le téléphone (localStorage, photos dans IndexedDB).
 * Avec un compte (numéro + code à 4 chiffres), le carnet est sauvegardé et suit la personne sur un autre téléphone.
 * Règles fiscales : CGI en vigueur, art. 134 à 148 (CGU), 200 (retenue de 5 %), 447 et 448 (factures). */
'use strict';
{
const API = 'https://kydhlkvyhujrhpmzupwc.supabase.co/functions/v1/carnet';
const ANON = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imt5ZGhsa3Z5aHVqcmhwbXp1cHdjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTQ5MTE5NjgsImV4cCI6MjExMDQ4Nzk2OH0.NGStVHclWklRtYgaS9gEwwU4u0jYUx__ZP9m9UJE5-I';
const KEY = 'sama-kaye-v1';
const app = document.getElementById('app');

/* ---------- textes ---------- */
const T = {
fr: {
  nom: 'Sama Kaye', reste: 'En caisse', exT: 'Ceci est un exemple', exS: 'Trois lignes fictives pour vous montrer le carnet. Elles s’effacent dès votre première vraie ligne.', exB: 'Effacer l’exemple', exFin: 'Exemple effacé. Votre carnet commence.', jourT: 'Aujourd’hui', jourIn: 'reçu', jourOut: 'dépensé', jourNet: 'gagné', jourWa: 'Envoyer le bilan sur WhatsApp', jourMsg: (d, a, b, c) => `Mon bilan du ${d} avec Sama Kaye : reçu ${a}, dépensé ${b}, gagné ${c}. Le carnet gratuit des indépendants : impotssenegal.com/carnet/?src=bilan`, rapT: y => `Déclaration de CGU avant le 1er\u00a0mars ${y}`, rapS: y => `Vos deux registres et le total de vos ventes ${y - 1} sont prêts à imprimer.`, rapTx: y => `Déclaration de revenus avant le 30 avril ${y}`, rapSx: y => `Le total de vos recettes et dépenses ${y - 1} est prêt.`, rapB: 'Voir mon dossier', bIn: 'J’ai reçu de l’argent', bInS: 'Une vente, un travail payé', bOut: 'J’ai dépensé', bOutS: 'Un achat, un transport, un loyer', guideT: 'Comment ça marche', guide1: 'Chaque fois qu’un client vous paie, touchez « J’ai reçu de l’argent » et tapez le montant.', guide2: 'Chaque fois que vous payez quelque chose, touchez « J’ai dépensé ». Prenez le ticket en photo si vous en avez un.', guide3: 'Sama Kaye fait les comptes : l’argent en caisse, ce que vous gagnez chaque mois, et l’impôt (CGU) à mettre de côté.', pourQui: 'Pour qui ?', pourQuiS: 'Les commerçants, artisans, prestataires et petits patrons du Sénégal qui veulent savoir où va leur argent, sans cahier ni comptable. Gratuit.', essai: 'Commencez maintenant : notez votre dernière vente.', g1s: 'Combien vous gagnez', g2s: 'Les preuves pour les impôts', g3s: 'Combien payer, et quand', introQui: 'Pour les commerçants, artisans et prestataires du Sénégal.', admin: 'Administration et registre des paiements', adminS: 'Activer les paiements Pro, offrir Pro à un numéro.', entre: 'Entrée', sorti: 'Sortie', entreL: 'Argent entré', sortiL: 'Argent sorti', moisE: 'Entré ce mois', moisS: 'Sorti ce mois',
  n1: 'Carnet', n2: 'Factures', n3: 'Impôts', n4: 'Compte', auj: 'Aujourd’hui', hier: 'Hier', quoi: 'Pour quoi ?', quand: 'Quel jour ?', note: 'Précision (facultatif)', noteP: 'Ex. : client Fatou, 3 boubous',
  ok: 'Enregistrer', eff: 'Effacer', efface: 'Ligne effacée', ann: 'Annuler', ferm: 'Fermer', rien: 'Touchez « Entrée » quand l’argent arrive, « Sortie » quand il part.', ph: 'Photo du ticket ou de la facture', phC: 'Changer la photo', phV: 'Voir la photo', phAuto: 'Gardée sur ce téléphone', phPro: 'Sauvegardée en ligne avec Pro',
  sauve: 'Carnet sauvegardé', nonSauve: 'Pas encore sauvegardé', horsLigne: 'Hors connexion, envoi plus tard', envoi: 'Sauvegarde…',
  inst: 'Mettez Sama Kaye sur votre écran d’accueil.', instB: 'Installer', instIos: 'Dans Safari, touchez Partager, puis « Sur l’écran d’accueil ».',
  intro: 'Le carnet de l’indépendant', introP: 'L’argent qui entre, l’argent qui sort, vos tickets, vos factures et votre impôt. Sur votre téléphone, même sans connexion.', g1: 'Caisse du jour', g2: 'Photo des tickets', g3: 'CGU et dates', quel: 'Quel est votre travail ?', gratuit: 'Gratuit. Sans publicité.',
  j1: 'Je vends ou je fabrique', j1s: 'Boutique, marché, atelier', j2: 'Je rends un service', j2s: 'Coiffure, couture, réparation, transport', j3: 'Je soigne, j’enseigne, je conseille', j3s: 'Ou je travaille sur ordinateur',
  cote: 'À mettre de côté pour la CGU', ventes: 'Ventes de', taux: 'Sur 100 F encaissés', min: 'Le minimum de l’année s’applique.', nov: 'Aucune entrée notée pour cette année.', cap: 'Plus de 50 millions F par an : vous sortez de la CGU. Voyez un comptable.',
  ask: 'Votre impôt dépend de la décision du centre des impôts.', ask2: 'Les professions libérales ne relèvent pas de la CGU (art. 136). Montrez votre carnet au centre des impôts.', chg: 'Changer mon travail', est: 'Estimation selon le Code en vigueur (art. 141 à 145). Seuls les impôts fixent le montant.',
  ech: 'Mes dates', payerEn: 'À payer en', dec: 'Déclarer mes ventes', decB: 'Déclarer mes bénéfices', tout: 'Payer tout', p1: '1re part', p2: '2e part', p3: 'Le reste, à l’avis', jr: 'jours', dem: 'demain', ajd: 'aujourd’hui', pas: 'passé', fait: 'Fait',
  dossier: 'Préparer ma déclaration', dossierS: 'Vos deux registres et le total de l’année, prêts à imprimer', imp: 'Imprimer ou enregistrer en PDF',
  fact: 'Facture', cli: 'Client', cliP: 'Nom du client', trav: 'Travail ou produit', prix: 'Prix', plus: 'Ajouter une ligne', ret: 'Le client garde 5 % (entreprise, à partir de 25 000 F)', voir: 'Voir la facture', paye: 'Le client a payé', payeOk: 'Ajouté au carnet', tot: 'Total', rec: 'Je reçois', env: 'Envoyer', long: 'Gardez le doigt sur l’image pour l’enregistrer ou l’envoyer par WhatsApp.', nin: 'Ajoutez votre NINEA dans Compte : il est obligatoire sur la facture (art. 447).', quota: n => n > 0 ? `${n} facture${n > 1 ? 's' : ''} gratuite${n > 1 ? 's' : ''} restante${n > 1 ? 's' : ''} ce mois` : 'Plus de facture gratuite ce mois', dern: 'Dernières factures',
  compte: 'Mon compte', moi: 'Mes informations pour les factures', mn: 'Nom ou nom commercial', ma: 'Adresse', mt: 'Téléphone', mi: 'NINEA',
  creer: 'Sauvegarder mon carnet', creerS: 'Votre carnet est seulement sur ce téléphone. Avec un compte gratuit, il est sauvegardé et vous le retrouvez sur un autre téléphone.', deja: 'J’ai déjà un compte', tel: 'Numéro de téléphone', telP: '77 123 45 67 ou +33 6…', codeL: 'Code secret à 4 chiffres', codeS: 'Choisissez un code différent de celui d’Orange Money.', code2: 'Répétez le code', creerB: 'Créer mon compte', conn: 'Se connecter', connT: 'Retrouver mon carnet', deco: 'Se déconnecter de ce téléphone', chCode: 'Changer mon code', supp: 'Supprimer mon compte', suppS: 'Votre compte et vos sauvegardes seront effacés. Tapez votre code pour confirmer.', suppB: 'Supprimer définitivement', copier: 'Copier mon carnet (texte)', copie: 'Copié. Vous pouvez le coller dans WhatsApp.', nocop: 'La copie n’a pas marché.',
  ancien: 'Code actuel', nouveau: 'Nouveau code', codeOk: 'Code changé', bienv: 'Carnet sauvegardé', retrouve: 'Carnet retrouvé',
  proT: 'Sama Kaye Pro', proS: 'Pour ceux qui facturent beaucoup et veulent tout garder.', pro1: 'Factures sans limite', pro2: 'Photos des tickets sauvegardées en ligne', pro3: 'Déclaration de CGU préparée : vos deux registres et le total de l’année', proPrix: 'par an', proB: 'Passer à Pro', proActif: d => `Pro jusqu’au ${d}`, gratuitB: 'Version gratuite',
  payT: 'Payer par Orange Money', pay1: m => `Envoyez ${m} au numéro ci-dessous.`, pay2: 'Notez la référence reçue par SMS.', pay3: 'Touchez « J’ai payé ». Votre Pro est activé après vérification, en général dans la journée.', ref: 'Référence de la transaction', refP: 'Dans le SMS d’Orange Money', jaipaye: 'J’ai payé', attente: 'Paiement reçu, vérification en cours', attenteS: 'Vous serez Pro dès que le paiement est vérifié.', numP: 'Votre numéro de paiement', numS: 'Gardez-le : il permet de retrouver votre paiement.', motif: n => `Si Orange Money vous propose un motif, écrivez ${n}.`, payeur: 'Numéro qui a payé', payeurP: 'Le numéro Orange Money utilisé', enCours: 'Préparation…', ussd: 'Par code : #144#', besoinCompte: 'Créez d’abord votre compte gratuit : le Pro y sera rattaché.',
  err: { tel: 'Ce numéro n’est pas valide. Hors du Sénégal, écrivez l’indicatif : +33 6 12 34 56 78.', code: 'Le code doit avoir 4 chiffres.', code_simple: 'Code trop simple. Évitez 1234 ou 1111.', existe: 'Ce numéro a déjà un compte. Touchez « J’ai déjà un compte ».', inconnu: 'Aucun compte avec ce numéro.', mauvais_code: 'Code incorrect.', bloque: 'Trop d’essais. Réessayez dans 15 minutes.', reseau: 'Pas de connexion. Réessayez.', serveur: 'Le service ne répond pas. Réessayez.', diff: 'Les deux codes sont différents.', session: 'Reconnectez-vous pour continuer la sauvegarde.', pro: 'Réservé à Pro.', tel_payeur: 'Le numéro qui a payé n’est pas valide.', ref: 'Recopiez la référence telle qu’elle est dans le SMS.', ref_deja: 'Cette référence a déjà été utilisée. Vérifiez le SMS.', demande: 'Demande introuvable. Fermez et rouvrez.' },
  regE: 'Livre journal des recettes', regA: 'Registre des achats', regS: 'Tenus selon l’article 147 du Code général des impôts. À conserver 10 ans (art. 637).', caAn: 'Chiffre d’affaires de l’année, toutes taxes comprises', cguEst: 'CGU estimée', date: 'Date', objet: 'Objet', montant: 'Montant', retenue: 'Retenue 5 %',
  w: { v: 'Vente', t: 'Travail', f: 'Facture', a: 'Autre', m: 'Marchandise', tr: 'Transport', te: 'Téléphone', l: 'Loyer', o: 'Outils', s: 'Salaires', r: 'Repas' },
},
wo: {
  nom: 'Sama Kaye', reste: 'Li ma dese', exT: 'Lii misaal la', exS: 'Ñetti rëdd yu dëggul ngir won la kaye bi. Dañuy far bu nga bindee sa rëdd bu njëkk.', exB: 'Far misaal bi', exFin: 'Far nañu misaal bi. Sa kaye tàmbali na.', jourT: 'Tey', jourIn: 'dugg', jourOut: 'génn', jourNet: 'gañe', jourWa: 'Yónnee li nga def tey ci WhatsApp', jourMsg: (d, a, b, c) => `Li ma def ci ${d} ak Sama Kaye : dugg ${a}, génn ${b}, gañe ${c}. Kaye bu ñuy jox ci neen : impotssenegal.com/carnet/?src=bilan`, rapT: y => `Waxal sa CGU balaa 1 mars ${y}`, rapS: y => `Sa ñaari regiistar ak li nga jaay ci ${y - 1} pare nañu.`, rapTx: y => `Waxal sa njariñ balaa 30 awril ${y}`, rapSx: y => `Li dugg ak li génn ci ${y - 1} pare na.`, rapB: 'Gis sama dossier', bIn: 'Jot naa xaalis', bInS: 'Njaay, liggéey bu ñu fay', bOut: 'Génne naa xaalis', bOutS: 'Jënd, transpoor, kër', guideT: 'Naka lay doxe', guide1: 'Saa yu kiliyaan fay la, bësal « Jot naa xaalis » te bind ñaata.', guide2: 'Saa yu nga fay dara, bësal « Génne naa xaalis ». Nataalal resi bi su am.', guide3: 'Sama Kaye dina waññi : xaalis bi ci kees bi, li ngay gañe weer wu nekk, ak impo bi (CGU) nga war a denc.', pourQui: 'Ñan la jagool ?', pourQuiS: 'Jaaykat yi, liggéeykat yi ak boroom liggéey yu ndaw ci Senegaal yu bëgg xam fu seen xaalis di dem, te soxlawuñu kayit walla kontaabal. Ñu ngi koy jox ci neen.', essai: 'Tàmbaleel leegi : bindal sa njaay mu mujj.', g1s: 'Ñaata ngay gañe', g2s: 'Firnde yi ngir impo', g3s: 'Ñaata ngay fay, ak kañ', introQui: 'Ngir jaaykat yi, liggéeykat yi ak ñiy jaay seen liggéey ci Senegaal.', admin: 'Administration et registre des paiements', adminS: 'Activer les paiements Pro, offrir Pro à un numéro.', entre: 'Dugg', sorti: 'Génn', entreL: 'Xaalis bi dugg', sortiL: 'Xaalis bi génn', moisE: 'Dugg ci weer wii', moisS: 'Génn ci weer wii',
  n1: 'Kaye', n2: 'Fàktiir', n3: 'Impo', n4: 'Kont', auj: 'Tey', hier: 'Démb', quoi: 'Ci lan ?', quand: 'Ban bés ?', note: 'Leeral (bu la neexee)', noteP: 'Misaal : Faatu, 3 mbubb',
  ok: 'Denc', eff: 'Far', efface: 'Far nañu ko', ann: 'Delloo ko', ferm: 'Tëj', rien: 'Bësal « Dugg » bu xaalis duggee, « Génn » bu génnee.', ph: 'Nataalal resi bi walla fàktiir bi', phC: 'Soppi nataal bi', phV: 'Xool nataal bi', phAuto: 'Dencu na ci telefon bii', phPro: 'Pro dafay denc ko ci internet',
  sauve: 'Kaye bi dencu na', nonSauve: 'Dencagul', horsLigne: 'Amul internet, dinañu ko yónnee ginaaw', envoi: 'Ñu ngi koy denc…',
  inst: 'Def Sama Kaye ci sa telefon.', instB: 'Def ko', instIos: 'Ci Safari, bësal Partager, ba noppi « Sur l’écran d’accueil ».',
  intro: 'Kayeb ku liggéeyal boppam', introP: 'Xaalis biy dugg, xaalis biy génn, say resi, say fàktiir ak sa impo. Ci sa telefon, su amul internet sax.', g1: 'Kees bu bés bi', g2: 'Nataalu resi', g3: 'CGU ak bés yi', quel: 'Ban liggéey ngay def ?', gratuit: 'Amul fay. Amul piblisite.',
  j1: 'Damay jaay walla defar', j1s: 'Bitig, marse, atelie', j2: 'Damay liggéeyal nit ñi', j2s: 'Létt, ñaw, defar, transpoor', j3: 'Damay faj, jàngale, digle', j3s: 'Walla liggéey ci ordinatër',
  cote: 'Berel ngir CGU bi', ventes: 'Njaayum', taux: 'Ci 100 F yu dugg', min: 'Li gëna néew ci at mi lañuy jël.', nov: 'Benn dugg bindul ci at mii.', cap: 'Bu weesoo 50 milyoŋ F ci at mi, génn nga ci CGU. Seetal kontaabal.',
  ask: 'Sa impo, biro impo bi moo koy tënk.', ask2: 'Liggéey yu liberaal bokkuñu ci CGU (art. 136). Wonal sa kaye ci biro impo bi.', chg: 'Soppi sama liggéey', est: 'Xayma kese la, ci yoon wi tey (art. 141 ba 145). Impo yi rekk ñooy tënk njëg li.',
  ech: 'Samay bés', payerEn: 'Lu ñuy fay ci', dec: 'Waxal sa njaay', decB: 'Waxal sa benefis', tout: 'Fayal lépp', p1: 'Xaaj bu njëkk', p2: 'Ñaareelu xaaj', p3: 'Li des, ci këyit bi', jr: 'fan', dem: 'suba', ajd: 'tey', pas: 'weesu na', fait: 'Def nañu ko',
  dossier: 'Waajal sama deklarasiyoŋ', dossierS: 'Sa ñaari kaye ak lépp li nga jaay ci at mi, pare ngir imprime', imp: 'Imprime walla denc ko PDF',
  fact: 'Fàktiir', cli: 'Kiliyaan', cliP: 'Turu kiliyaan bi', trav: 'Liggéey walla marsandiis', prix: 'Njëg', plus: 'Yokk beneen', ret: 'Kiliyaan bi dina téye 5 % (sosiete, 25 000 F walla lu ko ëpp)', voir: 'Xool fàktiir bi', paye: 'Kiliyaan bi fay na', payeOk: 'Dugg na ci kaye bi', tot: 'Lépp', rec: 'Li may jot', env: 'Yónnee', long: 'Bësal nataal bi, bul ko bàyyi, ngir denc ko walla yónnee ko ci WhatsApp.', nin: 'Yokkal sa NINEA ci Kont : fàktiir bi war na ko am (art. 447).', quota: n => n > 0 ? `${n} fàktiir yu amul fay ci weer wii` : 'Fàktiir yu amul fay jeex nañu ci weer wii', dern: 'Fàktiir yu mujj yi',
  compte: 'Sama kont', moi: 'Samay leeral ngir fàktiir yi', mn: 'Sama tur', ma: 'Sama adarees', mt: 'Telefon', mi: 'NINEA',
  creer: 'Denc sama kaye', creerS: 'Sa kaye ci telefon bii rekk la nekk. Ak kont bu amul fay, dinañu ko denc, te dinga ko gis ci beneen telefon.', deja: 'Am naa kont', tel: 'Nimero telefon', telP: '77 123 45 67 walla +33 6…', codeL: 'Kood bu suttura, 4 siifar', codeS: 'Bul jël kood bi nga jëfandikoo ci Orange Money.', code2: 'Bindaatal kood bi', creerB: 'Ubbi sama kont', conn: 'Dugg', connT: 'Gis sama kaye', deco: 'Génn ci telefon bii', chCode: 'Soppi sama kood', supp: 'Far sama kont', suppS: 'Sa kont ak li nga denc dinañu far. Bindal sa kood ngir dëggal ko.', suppB: 'Far ko ba fàww', copier: 'Kopi sama kaye', copie: 'Kopi nañu ko. Mën nga ko taf ci WhatsApp.', nocop: 'Kopi bi doxul.',
  ancien: 'Kood bi nga am', nouveau: 'Kood bu bees', codeOk: 'Kood bi soppiku na', bienv: 'Kaye bi dencu na', retrouve: 'Gis nañu sa kaye',
  proT: 'Sama Kaye Pro', proS: 'Ngir ñiy bind fàktiir yu bari te bëgg denc lépp.', pro1: 'Fàktiir yu amul kem', pro2: 'Nataalu resi yi dencu ci internet', pro3: 'Deklarasiyoŋu CGU pare : sa ñaari kaye ak lépp li nga jaay ci at mi', proPrix: 'ci at mi', proB: 'Jël Pro', proActif: d => `Pro ba ${d}`, gratuitB: 'Wersiyoŋ bu amul fay',
  payT: 'Fayal ak Orange Money', pay1: m => `Yónneel ${m} ci nimero bii.`, pay2: 'Bindal referaas bi ñu la yónnee ci SMS.', pay3: 'Bësal « Fay naa ». Sa Pro dina ubbiku su ñu seetee fay bi, ci bés bi rekk.', ref: 'Referaasu fay bi', refP: 'Ci SMS bu Orange Money', jaipaye: 'Fay naa', attente: 'Jot nañu fay bi, ñu ngi koy seet', attenteS: 'Dinga nekk Pro su ñu seetee fay bi.', numP: 'Sa nimerou fay', numS: 'Denc ko : moo nuy may ñu gis sa fay.', motif: n => `Su Orange Money laajee motif, bindal ${n}.`, payeur: 'Nimero bi fay', payeurP: 'Nimero Orange Money bi nga jëfandikoo', enCours: 'Mu ngi waajal…', ussd: 'Ak kood : #144#', besoinCompte: 'Ubbil sa kont bu amul fay ba noppi : Pro bi ci lay bokk.',
  err: { tel: 'Nimero bii baaxul. Su dul Senegaal, bindal indicatif bi : +33 6 12 34 56 78.', code: 'Kood bi war na am 4 siifar.', code_simple: 'Kood bi dafa yomb lool. Bul jël 1234 walla 1111.', existe: 'Nimero bii am na kont. Bësal « Am naa kont ».', inconnu: 'Amul kont ci nimero bii.', mauvais_code: 'Kood bi baaxul.', bloque: 'Jéem nga lu bari. Jéemaatal ci 15 simili.', reseau: 'Amul internet. Jéemaatal.', serveur: 'Sistem bi tontuwul. Jéemaatal.', diff: 'Ñaari kood yi niroowuñu.', session: 'Duggaatal ngir wéy di denc.', pro: 'Pro rekk.', tel_payeur: 'Nimero bi fay baaxul.', ref: 'Bindal referaas bi ni mu nekke ci SMS bi.', ref_deja: 'Referaas bii jëfandikoo nañu ko ba noppi. Seetal SMS bi.', demande: 'Gisuñu laaj bi. Tëjal te ubbiwaat.' },
  regE: 'Kayeb li dugg', regA: 'Kayeb li nga jënd', regS: 'Bind nañu leen ci yoonu artikal 147 bu Code général des impôts. Dencal leen 10 at (art. 637).', caAn: 'Li nga jaay ci at mi yépp', cguEst: 'CGU bi ci xayma', date: 'Bés', objet: 'Lan', montant: 'Njëg', retenue: '5 % yi ñu téye',
  w: { v: 'Njaay', t: 'Liggéey', f: 'Fàktiir', a: 'Leneen', m: 'Marsandiis', tr: 'Transpoor', te: 'Telefon', l: 'Luyaas', o: 'Jumtukaay', s: 'Peyoor', r: 'Lekk' },
}};
const MO = { fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'], wo: ['samwiyee', 'fewriyee', 'màrs', 'awril', 'me', 'suwe', 'sulet', 'ut', 'sàttumbar', 'oktoobar', 'nowàmbar', 'desàmbar'] };
const DW = { fr: ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'], wo: ['dibéer', 'altine', 'talaata', 'àllarba', 'alxemes', 'àjjuma', 'gaawu'] };
const IN = [['v', 'shopping-basket'], ['t', 'hammer'], ['f', 'receipt'], ['a', 'coins']];
const OUT = [['m', 'package'], ['tr', 'bike'], ['te', 'smartphone'], ['r', 'utensils'], ['l', 'house'], ['o', 'wrench'], ['s', 'users'], ['a', 'banknote']];
const ICO = { v: 'shopping-basket', t: 'hammer', f: 'receipt', a: 'coins', m: 'package', tr: 'bike', te: 'smartphone', r: 'utensils', l: 'house', o: 'wrench', s: 'users' };
const JOB = { v: { p: 2, m: 25000 }, s: { p: 5, m: 30000 } };
const BILLETS = [[10000, '#6B4FA0'], [5000, '#2E7D5B'], [2000, '#2F6FB4'], [1000, '#B4553B'], [500, '#8A6A3B'], [200, ''], [100, ''], [50, ''], [25, '']];

/* ---------- outils ---------- */
const pad = n => String(n).padStart(2, '0');
const iso = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const ago = n => { const d = new Date(); d.setDate(d.getDate() - n); return iso(d); };
const dt = s => { const [a, b, c] = s.split('-').map(Number); return new Date(a, b - 1, c); };
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const NB = '\u00a0', fm = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, NB), F = n => (n < 0 ? '−' + fm(-n) : fm(n)) + NB + 'F';
const ic = (n, s) => `<svg class="i"${s ? ` style="width:${s}px;height:${s}px"` : ''} aria-hidden="true"><use href="#i-${n}"/></svg>`;
const uid = () => (crypto.randomUUID ? crypto.randomUUID().replace(/-/g, '').slice(0, 20) : Date.now().toString(36) + Math.random().toString(36).slice(2, 12));
const num = v => Math.min(999999999, +String(v).replace(/\D/g, '') || 0);
/* sommes dites en wolof, comme au marché : on compte en dërëm (5 F) */
const U = ['', 'benn', 'ñaar', 'ñett', 'ñeent', 'juróom', 'juróom-benn', 'juróom-ñaar', 'juróom-ñett', 'juróom-ñeent'];
const tw = (n, k) => { const o = [], h = Math.floor(n / 100), t = Math.floor(n % 100 / 10), u = n % 10; if (h) o.push((h > 1 ? U[h] + 'i ' : '') + 'téeméer'); if (t) o.push(t === 3 ? 'fanweer' : (t > 1 ? U[t] + '-' : '') + 'fukk'); if (u) o.push(U[u]); const s = o.join(' ak '); return k ? s + 'i' : s; };
const wolof = f => { let d = Math.round(f / 5); const o = [], m = Math.floor(d / 1e6); d %= 1e6; if (m) o.push((m > 1 ? tw(m, 1) + ' ' : '') + 'milyoŋ'); const j = Math.floor(d / 1000); d %= 1000; if (j) o.push((j > 1 ? tw(j, 1) + ' ' : '') + 'junni'); const c = Math.floor(d / 100) * 100; if (c) o.push(tw(c)); if (d - c) o.push(tw(d - c, 1) + ' dërëm'); return o.join(' ak '); };

/* photos : IndexedDB */
const idb = (() => {
  let p;
  const ouvrir = () => p ??= new Promise((res, rej) => { const r = indexedDB.open('sama-kaye', 1); r.onupgradeneeded = () => r.result.createObjectStore('photos'); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
  const tx = async (m, f) => { const d = await ouvrir(); return new Promise((res, rej) => { const t = d.transaction('photos', m), q = f(t.objectStore('photos')); t.oncomplete = () => res(q && q.result); t.onerror = () => rej(t.error); }); };
  return { get: k => tx('readonly', s => s.get(k)).catch(() => null), put: (k, v) => tx('readwrite', s => s.put(v, k)), del: k => tx('readwrite', s => s.delete(k)).catch(() => null) };
})();
async function compresser(fichier) {
  let img = null;
  try { img = await createImageBitmap(fichier, { imageOrientation: 'from-image' }); } catch (e) {
    img = await new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = URL.createObjectURL(fichier); });
  }
  const k = Math.min(1, 1400 / Math.max(img.width, img.height)), c = document.createElement('canvas');
  c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
  c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
  let q = .74, b = await new Promise(r => c.toBlob(r, 'image/jpeg', q));
  while (b && b.size > 900000 && q > .4) { q -= .12; b = await new Promise(r => c.toBlob(r, 'image/jpeg', q)); }
  return b;
}

/* ---------- état ---------- */
const neuf = () => ({ v: 1, lang: 'fr', tab: 'c', job: null, intro: true, prof: { n: '', a: '', t: '', i: '' }, no: 1, list: [], inv: { c: '', r: false, l: [{ w: '', a: 0 }] }, factures: [], done: {}, jeton: null, compte: null, depuis: null, cdirty: false, pay: null });
let S, sheet = null, toast = null, tm, envoiEnCours = false, etatSync = 'ok', installer = null, urls = {};
try { S = JSON.parse(localStorage.getItem(KEY)); } catch (e) { S = null; }
if (!S || !Array.isArray(S.list)) { S = neuf(); if (/^wo/i.test(navigator.language || '')) S.lang = 'wo'; }
S = Object.assign(neuf(), S);
const src = new URLSearchParams(location.search).get('src');
// première origine connue (affiche, fiche, popup…), gardée jusqu'à la création du compte
if (src && !S.src0 && !/^(icone|appli)$/.test(src)) { S.src0 = src.slice(0, 40); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
const t = k => T[S.lang][k], w = k => T[S.lang].w[k] || T.fr.w[k] || '', er = k => T[S.lang].err[k] || T[S.lang].err.serveur;
const dit = n => S.lang === 'wo' && n > 0 ? `<span class="wo">${wolof(n)}</span>` : '';
const sauver = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const vivants = () => S.list.filter(x => !x.x);
const net = x => x.a - (x.r || 0);
const estPro = () => !!(S.compte && S.compte.pro);
const dateLongue = s => { const d = dt(s); return `${d.getDate()} ${MO[S.lang][d.getMonth()]} ${d.getFullYear()}`; };
const jourLib = s => { if (s === ago(0)) return t('auj'); if (s === ago(1)) return t('hier'); const d = dt(s); return `${DW[S.lang][d.getDay()]} ${d.getDate()} ${MO[S.lang][d.getMonth()]}`; };

/* ---------- serveur ---------- */
async function api(corps) {
  let r;
  try { r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) }); } catch (e) { const x = new Error('reseau'); x.code = 'reseau'; throw x; }
  let j = {};
  try { j = await r.json(); } catch (e) {}
  if (!r.ok) { const x = new Error(j.erreur || 'serveur'); x.code = j.erreur || 'serveur'; x.statut = r.status; throw x; }
  return j;
}
function prendreCompte(c) {
  S.compte = c;
  if (c.metier && !S.job) S.job = c.metier;
  if (c.profil && !S.prof.n && c.profil.n) S.prof = Object.assign(S.prof, c.profil);
  if (c.facture_no > S.no) S.no = c.facture_no;
}
async function sync() {
  if (!S.jeton || envoiEnCours) return;
  if (!navigator.onLine) { etatSync = 'hors'; majEtat(); return; }
  envoiEnCours = true; etatSync = 'envoi'; majEtat();
  try {
    if (estPro()) for (const x of S.list.filter(x => x.ph && !x.p && !x.x).slice(0, 5)) await envoyerPhoto(x).catch(() => {});
    const up = S.list.filter(x => !x.s).map(x => ({ id: x.id, d: x.d, k: x.k, a: x.a, r: x.r || 0, w: x.w, n: x.n || '', p: !!x.p, x: !!x.x }));
    const envoyes = new Set(up.map(x => x.id));
    const corps = { a: 'sync', t: S.jeton, up, depuis: S.depuis };
    if (S.cdirty) corps.c = { metier: S.job, langue: S.lang, profil: S.prof, nom: S.prof.n, facture_no: S.no };
    const r = await api(corps);
    S.cdirty = false;
    for (const x of S.list) if (envoyes.has(x.id)) x.s = true;
    for (const l of r.lignes) {
      const i = S.list.findIndex(x => x.id === l.id);
      if (i < 0) S.list.push({ ...l, s: true });
      else if (S.list[i].s) S.list[i] = { ...S.list[i], ...l, s: true };
    }
    S.list = S.list.filter(x => !(x.x && x.s && x.d < ago(400)));
    S.depuis = r.heure;
    prendreCompte(r.compte);
    etatSync = 'ok'; sauver(); draw();
  } catch (e) {
    if (e.code === 'session') { S.jeton = null; etatSync = 'session'; sauver(); draw(); tell(er('session')); }
    else { etatSync = 'hors'; majEtat(); }
  } finally { envoiEnCours = false; }
}
let tSync;
const plusTard = () => { clearTimeout(tSync); tSync = setTimeout(sync, 1500); };
async function envoyerPhoto(x) {
  const blob = await idb.get(x.id);
  if (!blob) return;
  const { url } = await api({ a: 'photo_envoi', t: S.jeton, id: x.id });
  const fd = new FormData(); fd.append('cacheControl', '3600'); fd.append('', blob, x.id + '.jpg');
  const r = await fetch(url, { method: 'PUT', body: fd, headers: { 'x-upsert': 'true', apikey: ANON } });
  if (!r.ok) throw new Error('photo');
  x.p = true; x.s = false;
}
async function urlPhoto(x) {
  if (urls[x.id]) return urls[x.id];
  const b = await idb.get(x.id);
  if (b) return urls[x.id] = URL.createObjectURL(b);
  if (x.p && S.jeton) { try { const r = await api({ a: 'photo_voir', t: S.jeton, id: x.id }); return urls[x.id] = r.url; } catch (e) {} }
  return null;
}

/* ---------- calculs ---------- */
const annees = () => [...new Set([new Date().getFullYear(), ...vivants().filter(x => x.k === 'in').map(x => +x.d.slice(0, 4))])].sort();
const ventesAn = y => vivants().filter(x => x.k === 'in' && x.d.startsWith(y + '-')).reduce((s, x) => s + x.a, 0);
const impot = y => { const v = ventesAn(y), j = JOB[S.job]; if (!j) return { v, x: 0 }; if (!v) return { v, x: 0 }; const p = Math.round(v * j.p / 100); return { v, x: Math.max(p, j.m), min: p < j.m }; };
const ouvre = (y, m, d) => { const q = new Date(y, m, d); while (q.getDay() % 6 === 0) q.setDate(q.getDate() - 1); return iso(q); };
function plan(y, x) {
  if (!x) return [];
  const a = Math.round(x / 3);
  if (x <= 100000) return [{ d: ouvre(y + 1, 1, new Date(y + 1, 2, 0).getDate()), x: t('tout'), n: x }];
  return [{ d: ouvre(y + 1, 2, 15), x: t('p1'), n: a }, { d: ouvre(y + 1, 4, 15), x: t('p2'), n: a }, { d: null, k: y + 'avis', x: t('p3'), n: x - 2 * a }];
}
const facturesCeMois = () => S.factures.filter(f => f.d.slice(0, 7) === ago(0).slice(0, 7)).length;
const gratuitesRestantes = () => Math.max(0, 3 - facturesCeMois());
const retenue = () => { const s = S.inv.l.reduce((q, x) => q + (+x.a || 0), 0); return S.inv.r && S.job !== 'v' && s >= 25000 ? Math.round(s * .05) : 0; };

/* ---------- vues ---------- */
const etatHtml = () => {
  if (!S.jeton) return `<button class="etat non" data-tab="m">${ic('cloud-off')}${t('nonSauve')}</button>`;
  if (etatSync === 'envoi') return `<span class="etat">${ic('refresh-cw')}${t('envoi')}</span>`;
  if (etatSync === 'hors' || S.list.some(x => !x.s)) return `<span class="etat">${ic('cloud-off')}${t('horsLigne')}</span>`;
  return `<span class="etat">${ic('cloud')}${t('sauve')}</span>`;
};
const majEtat = () => { const e = app.querySelector('.etat'); if (e) e.outerHTML = etatHtml(); };
const ecouter = () => S.lang === 'fr' && 'speechSynthesis' in window ? `<button class="ico" id="parler" aria-label="Écouter">${ic('volume-2')}</button>` : '';
const barre = () => `<div class="bar"><span class="marque"><i>${ic('book-open')}</i>${t('nom')}</span>${ecouter()}<div class="lg"><button data-lang="fr" aria-pressed="${S.lang === 'fr'}">FR</button><button data-lang="wo" aria-pressed="${S.lang === 'wo'}">Wolof</button></div></div>`;
const iosSansInstall = () => /iphone|ipad|ipod/i.test(navigator.userAgent) && !navigator.standalone;
const installe = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone;
const blocInstall = () => installe() || S.sansInstall ? '' : installer ? `<div class="inst">${ic('download')}<p>${t('inst')}</p><button id="installer">${t('instB')}</button><button class="ico" style="background:none;color:var(--doux)" id="ninst" aria-label="${t('ferm')}">${ic('x')}</button></div>` : iosSansInstall() ? `<div class="inst">${ic('download')}<p>${t('instIos')}</p><button class="ico" style="background:none;color:var(--doux)" id="ninst" aria-label="${t('ferm')}">${ic('x')}</button></div>` : '';

const EXEMPLES = {
  v: [['in', 25000, 'v', 'Exemple : 5 pagnes vendus', 0], ['out', 12000, 'm', 'Exemple : achat de tissu', 0], ['out', 1500, 'tr', 'Exemple : taxi pour le marché', 1]],
  s: [['in', 15000, 't', 'Exemple : 3 coiffures', 0], ['out', 4000, 'm', 'Exemple : mèches et produits', 0], ['out', 1000, 'tr', 'Exemple : transport', 1]],
  x: [['in', 50000, 't', 'Exemple : une consultation', 0], ['out', 5000, 'te', 'Exemple : crédit internet', 0], ['out', 2500, 'r', 'Exemple : déjeuner client', 1]],
};
function mettreExemple() {
  if (S.exVu || S.list.length) return;
  S.exVu = true;
  for (const [k, a, wc, n, j] of EXEMPLES[S.job] || EXEMPLES.s) S.list.push({ id: 'ex' + uid(), c: Date.now() - j * 864e5, d: ago(j), k, a, w: wc, n, r: 0, s: true, dm: true });
}
const aExemple = () => S.list.some(x => x.dm);
function blocExemple() {
  if (!aExemple()) return '';
  return `<div class="exemple">${ic('info', 20)}<div><b>${t('exT')}</b><p>${t('exS')}</p><button class="btn lien" id="exFar">${t('exB')}</button></div></div>`;
}
function blocJour() {
  const L = vivants().filter(x => x.d === ago(0) && !x.dm);
  if (!L.length) return '';
  const a = L.filter(x => x.k === 'in').reduce((q, x) => q + net(x), 0), b = L.filter(x => x.k === 'out').reduce((q, x) => q + net(x), 0);
  const d = new Date(), jj = `${d.getDate()}/${d.getMonth() + 1}`;
  const msg = t('jourMsg')(jj, F(a), F(b), F(a - b)).replace(/\u00a0/g, ' ');
  return `<div class="jourb"><div class="l"><b>${t('jourT')}</b><span class="n"><i class="in">${a ? '+' + NB : ''}${F(a)}</i> ${t('jourIn')}</span><span class="n"><i class="out">${b ? '−' + NB : ''}${F(b)}</i> ${t('jourOut')}</span><span class="n"><i>${F(a - b)}</i> ${t('jourNet')}</span></div><a class="wa" href="https://wa.me/?text=${encodeURIComponent(msg)}" target="_blank" rel="noopener">${ic('message-circle', 20)}${t('jourWa')}</a></div>`;
}
function blocRappel() {
  const d = new Date(), y = d.getFullYear(), md = (d.getMonth() + 1) * 100 + d.getDate();
  if (S.rappelVu === y || !S.job) return '';
  const x = S.job === 'x';
  if (x ? !(md >= 320 && md <= 430) : !(md >= 110 && md <= 229)) return '';
  if (!vivants().some(q => q.d.startsWith((y - 1) + '-') && !q.dm)) return '';
  return `<div class="rappel">${ic('calendar-clock', 24)}<div><b>${x ? t('rapTx')(y) : t('rapT')(y)}</b><p>${x ? t('rapSx')(y) : t('rapS')(y)}</p><div class="rb"><button class="btn or" id="dossierRappel">${t('rapB')}${estPro() ? '' : ' · Pro'}</button><button class="btn lien" id="rappelNon">${t('ferm')}</button></div></div></div>`;
}

const V = {
  intro() {
    const met = [['v', 'j1', 'j1s', 'store'], ['s', 'j2', 'j2s', 'scissors'], ['x', 'j3', 'j3s', 'stethoscope']];
    return `<div class="accueil"><div class="lg"><button data-lang="fr" aria-pressed="${S.lang === 'fr'}">Français</button><button data-lang="wo" aria-pressed="${S.lang === 'wo'}">Wolof</button></div>
    <div><span class="marque" style="margin-bottom:18px"><i>${ic('book-open')}</i>${t('nom')}</span><h1>${t('intro')}</h1></div><p>${t('introP')}</p>
    <p class="qui-intro">${ic('users', 18)}${t('introQui')}</p><div class="grille"><div>${ic('wallet')}<b>${t('g1')}</b><small>${t('g1s')}</small></div><div>${ic('camera')}<b>${t('g2')}</b><small>${t('g2s')}</small></div><div>${ic('landmark')}<b>${t('g3')}</b><small>${t('g3s')}</small></div></div>
    <h2 style="color:#fff;margin-top:6px">${t('quel')}</h2><div class="met">${met.map(([k, a, b, i]) => `<button data-job="${k}"><i>${ic(i, 26)}</i><span>${t(a)}<small>${t(b)}</small></span></button>`).join('')}</div>
    <p class="xs">${t('gratuit')} impotssenegal.com</p><button class="btn lien" style="color:#fff" data-tab="m" id="dejaIntro">${t('deja')}</button></div>`;
  },
  c() {
    const g = k => vivants().filter(x => x.k === k), som = a => a.reduce((q, x) => q + net(x), 0), m = ago(0).slice(0, 7);
    const r = som(g('in')) - som(g('out')), im = som(g('in').filter(x => x.d.startsWith(m))), om = som(g('out').filter(x => x.d.startsWith(m)));
    let last = '';
    const L = [...vivants()].sort((a, b) => b.d.localeCompare(a.d) || (b.c || 0) - (a.c || 0)).slice(0, S.tout ? 99999 : 40);
    return `<header>${barre()}<div class="solde"><p>${t('reste')}</p><p class="big n">${F(r)}</p>${dit(r)}</div><div class="mois"><div><span>${t('moisE')}</span><b class="n">${F(im)}</b></div><div><span>${t('moisS')}</span><b class="n">${F(om)}</b></div></div>${etatHtml()}</header>
    <div class="actions"><button class="act e" id="add-in"><i>${ic('plus', 28)}</i><span><b>${t('bIn')}</b><small>${t('bInS')}</small></span>${ic('chevron-right', 22)}</button><button class="act s" id="add-out"><i>${ic('minus', 28)}</i><span><b>${t('bOut')}</b><small>${t('bOutS')}</small></span>${ic('chevron-right', 22)}</button></div>
    <div class="pad">${blocRappel()}${blocExemple()}${blocJour()}${blocInstall()}${L.length ? `<div>${L.map(x => { const h = x.d !== last ? `<p class="jour">${jourLib(x.d)}</p>` : ''; last = x.d; return h + `<button class="lig" data-voir="${esc(x.id)}"><span class="pic">${ic(ICO[x.w] || 'coins', 22)}${x.ph || x.p ? `<em>${ic('camera')}</em>` : ''}</span><span><strong>${esc(w(x.w))}</strong>${x.n ? `<small>${esc(x.n)}</small>` : ''}</span><span class="m n ${x.k}">${x.k === 'in' ? '+' : '−'}${NB}${F(net(x))}</span></button>`; }).join('')}</div>${vivants().length > 40 && !S.tout ? `<button class="btn clair" id="tout">${ic('chevron-right')}…</button>` : ''}` : `<div class="guide"><p class="essai">${ic('arrow-up', 18)}${t('essai')}</p><h3>${t('guideT')}</h3><ol>${[['plus', 'guide1', 'e'], ['minus', 'guide2', 's'], ['calculator', 'guide3', '']].map(([i, k, c]) => `<li><i class="${c}">${ic(i, 20)}</i><span>${t(k)}</span></li>`).join('')}</ol><div class="qui"><b>${t('pourQui')}</b><p>${t('pourQuiS')}</p></div></div>`}</div>`;
  },
  i() {
    if (!S.job) return `<header>${barre()}</header><div class="pad">${choixMetier()}</div>`;
    const ys = annees(), y = ys.includes(S.year) ? S.year : (S.year = new Date().getFullYear()), q = impot(y), j = JOB[S.job];
    const yb = ys.length > 1 ? `<div class="dates" style="grid-template-columns:repeat(${Math.min(ys.length, 3)},1fr)">${ys.slice(-3).map(a => `<button data-year="${a}" aria-pressed="${a === y}">${a}</button>`).join('')}</div>` : '';
    const ech = S.job === 'x' ? [{ d: ouvre(y + 1, 3, 30), x: t('decB') }] : [{ d: ouvre(y + 1, 1, new Date(y + 1, 2, 0).getDate()), x: t('dec') }, ...plan(y, q.x)];
    const dossier = `<button class="carte" id="dossier" style="display:flex;gap:14px;align-items:center;text-align:left;width:100%">${ic('file-text', 30)}<span style="flex:1"><b style="color:var(--encre)">${t('dossier')}</b><span class="s" style="display:block">${t('dossierS')}</span></span>${estPro() ? ic('chevron-right') : `<span class="badge">Pro</span>`}</button>`;
    const haut = !j
      ? `<div class="cote"><h3>${t('ask')}</h3><p class="s" style="margin-top:8px">${t('ask2')}</p></div><div class="kv"><span>${t('ventes')} ${y}</span><b class="n">${F(q.v)}</b></div>`
      : `<div class="cote"><p>${t('cote')}</p><p class="big n">${F(q.x)}</p>${dit(q.x)}<div class="jauge"><i style="width:${q.v ? Math.max(4, Math.min(100, q.v / 5e5)) : 0}%"></i></div><p class="xs" style="margin-top:8px">${t('ventes')} ${y} : <b class="n">${F(q.v)}</b></p></div>
         <div class="kv">${ic('coins')}<span>${t('taux')}</span><b class="n">${j.p}${NB}F</b></div>${q.min ? `<p class="s">${t('min')}</p>` : ''}${!q.v ? `<p class="s">${t('nov')}</p>` : ''}${q.v > 5e7 ? `<div class="alerte">${ic('triangle-alert')}<p>${t('cap')}</p></div>` : ''}`;
    return `<header>${barre()}<h2 style="color:#fff;margin-top:12px;font-size:26px">${t('n3')} ${y}</h2></header><div class="pad">${yb}${haut}
      <h3 style="margin-top:6px">${t('ech')} ${y + 1}</h3><div style="display:grid;gap:10px">${ech.map(echeance).join('')}</div>
      ${j ? dossier : ''}<p class="xs">${t('est')}</p><button class="btn clair" id="job">${t('chg')}</button></div>`;
  },
  f() {
    const v = S.inv, s = v.l.reduce((q, x) => q + (+x.a || 0), 0), r = retenue(), rest = gratuitesRestantes();
    return `<header>${barre()}<h2 style="color:#fff;margin-top:12px;font-size:26px">${t('fact')} N° ${S.no}</h2></header><div class="pad">
      <label class="champ">${t('cli')}<input id="cl" value="${esc(v.c)}" placeholder="${t('cliP')}" autocomplete="off"></label>
      <div style="display:grid;gap:8px"><span class="lab">${t('trav')}</span>${v.l.map((x, i) => `<div class="ligne"><input id="w${i}" data-lw="${i}" placeholder="${t('trav')}" aria-label="${t('trav')}" value="${esc(x.w)}" autocomplete="off"><input id="a${i}" data-la="${i}" inputmode="numeric" placeholder="${t('prix')}" aria-label="${t('prix')}" value="${x.a ? fm(x.a) : ''}" autocomplete="off"><button data-rmline="${i}" aria-label="${t('eff')}" ${v.l.length < 2 ? 'disabled style="opacity:.3"' : ''}>${ic('x')}</button></div>`).join('')}
      ${v.l.length < 8 ? `<button class="btn clair" id="more">${ic('plus')}${t('plus')}</button>` : ''}</div>
      ${S.job === 'v' ? '' : `<button class="bascule" id="ret" aria-pressed="${!!v.r}">${ic('landmark')}<span>${t('ret')}</span><i></i></button>`}
      <div><div class="total"><span>${t('tot')}</span><span class="n" id="tt">${F(s)}</span></div><div class="kv" style="border:0"><span>${t('rec')}</span><b class="n in" id="tr">${F(s - r)}</b></div></div>
      ${!S.prof.i ? `<div class="info">${ic('info')}<p>${t('nin')}</p></div>` : ''}
      <button class="btn" id="see">${ic('receipt')}${t('voir')}</button><button class="btn clair" id="paid">${ic('circle-check')}${t('paye')}</button>
      ${estPro() ? '' : `<p class="quota">${t('quota')(rest)}${rest ? '' : ` · <button class="btn lien" style="display:inline;min-height:0;width:auto;padding:0" id="versPro">Pro</button>`}</p>`}
      ${S.factures.length ? `<h3 style="margin-top:8px">${t('dern')}</h3><div>${S.factures.slice(-5).reverse().map(f => `<div class="kv"><span><b>N° ${f.no}</b> · ${esc(f.c || '')}<span class="xs" style="display:block">${dateLongue(f.d)}</span></span><b class="n">${F(f.tot)}</b></div>`).join('')}</div>` : ''}</div>`;
  },
  m() {
    const c = S.compte, p = S.prof;
    const champs = [['n', 'mn'], ['a', 'ma'], ['t', 'mt'], ['i', 'mi']].map(([k, l]) => `<label class="champ">${t(l)}<input id="p${k}" data-p="${k}" value="${esc(p[k])}" autocomplete="off"${k === 't' ? ' inputmode="tel"' : ''}></label>`).join('');
    const compte = S.jeton && c
      ? `<div class="carte" style="display:grid;gap:8px"><div style="display:flex;align-items:center;gap:10px"><b style="flex:1;font-size:18px;color:var(--encre)">${esc(c.tel.startsWith("+") ? c.tel : c.tel.replace(/(\d{2})(\d{3})(\d{2})(\d{2})/, '$1 $2 $3 $4'))}</b>${c.pro ? `<span class="badge">${ic('crown')}${t('proActif')(dateLongue(c.pro_jusqu_au))}</span>` : `<span class="badge g">${t('gratuitB')}</span>`}</div>${etatHtml().replace('class="etat', 'style="color:var(--doux);margin:0" class="etat')}</div>${c.pro ? '' : blocPro()}${c.admin ? `<a class="carte" href="/carnet/admin/" style="display:flex;gap:14px;align-items:center;text-decoration:none;background:var(--b9);color:#fff;border:0">${ic('shield-check', 28)}<span style="flex:1"><b style="display:block;color:#fff">${t('admin')}</b><span style="font-size:14px;color:#F4DCE1">${t('adminS')}</span></span>${ic('chevron-right')}</a>` : ''}`
      : `<div class="carte" style="display:grid;gap:12px">${ic('cloud-off', 30)}<h3>${t('creer')}</h3><p class="s">${t('creerS')}</p><button class="btn" id="vCreer">${t('creerB')}</button><button class="btn clair" id="vConn">${t('deja')}</button></div>${blocPro()}`;
    return `<header>${barre()}<h2 style="color:#fff;margin-top:12px;font-size:26px">${t('compte')}</h2></header><div class="pad">${compte}
      <h3 style="margin-top:6px">${t('moi')}</h3>${champs}
      <div class="menu"><button id="copy">${ic('copy')}<span>${t('copier')}</span></button>${S.jeton ? `<button id="vCode">${ic('key-round')}<span>${t('chCode')}</span></button><button id="deco">${ic('log-out')}<span>${t('deco')}</span></button><button id="vSupp" class="neg">${ic('trash-2')}<span>${t('supp')}</span></button>` : ''}</div>
      <p class="xs">Sama Kaye est édité par impotssenegal.com. Vos données servent uniquement à votre carnet ; elles ne sont ni vendues ni partagées. <a href="/mentions-legales/" style="color:var(--b7)">Mentions légales</a>. Pictogrammes Lucide (licence ISC).</p></div>`;
  },
};
const choixMetier = () => `<h2>${t('quel')}</h2><div class="met">${[['v', 'j1', 'j1s', 'store'], ['s', 'j2', 'j2s', 'scissors'], ['x', 'j3', 'j3s', 'stethoscope']].map(([k, a, b, i]) => `<button data-job="${k}" aria-pressed="${S.job === k}"><i>${ic(i, 26)}</i><span>${t(a)}<small>${t(b)}</small></span></button>`).join('')}</div>`;
function echeance(c) {
  const q = c.d && dt(c.d), n = q ? Math.round((q - dt(ago(0))) / 864e5) : null, id = (c.d || c.k) + (c.n ? 'p' : 'd'), ok = !!S.done[id];
  const quand = q ? (ok ? t('fait') : n < 0 ? t('pas') : n === 0 ? t('ajd') : n === 1 ? t('dem') : `${n} ${t('jr')}`) : '';
  return `<div class="ech ${ok ? 'ok' : ''}">${q ? `<div class="cal"><i>${MO[S.lang][q.getMonth()].slice(0, 4)}</i><b>${q.getDate()}</b><u>${DW[S.lang][q.getDay()].slice(0, 3)}</u></div>` : `<div class="cal" style="padding:12px 0">${ic('file-text', 30)}</div>`}<div><span>${c.x}</span>${c.n ? `<span class="m n">${F(c.n)}</span>${dit(c.n)}` : ''}${quand ? `<span class="xs" style="display:block">${quand}</span>` : ''}</div><button class="coche" data-done="${id}" aria-pressed="${ok}" aria-label="${t('fait')}">${ok ? ic('check') : ''}</button></div>`;
}
function blocPro() {
  const o = (S.reg && S.reg.offres && S.reg.offres[0]) || { prix: 9900 };
  if (S.pay && S.pay.statut === 'en_attente') return `<div class="info">${ic('refresh-cw')}<p><b>${t('attente')}</b><br>${t('attenteS')}${S.pay.numero ? `<br><span class="n" style="font-weight:700">${esc(S.pay.numero)}</span>` : ''}</p></div>`;
  return `<div class="pro"><span class="badge" style="justify-self:start">${ic('crown')}Pro</span><h3>${t('proT')}</h3><p style="color:#F4DCE1;font-size:15.5px">${t('proS')}</p><ul>${['pro1', 'pro2', 'pro3'].map(k => `<li>${ic('check')}<span>${t(k)}</span></li>`).join('')}</ul><p class="prix n">${F(o.prix)} <small>${t('proPrix')}</small></p><button class="btn or" id="versPro">${t('proB')}</button></div>`;
}

/* ---------- feuilles ---------- */
const F_ = {
  saisie() {
    const e = sheet, o = e.k === 'in' ? IN : OUT;
    return `<div class="fh ${e.k === 'in' ? 'e' : 's'}"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t(e.k === 'in' ? 'entreL' : 'sortiL')}</h2><button id="clr">${t('eff')}</button></div><div class="saisie"><input id="amt" inputmode="numeric" placeholder="0" aria-label="${t('montant')}" value="${e.a ? fm(e.a) : ''}" autocomplete="off"><span>F</span></div><p class="wo" id="sayA">${S.lang === 'wo' && e.a ? wolof(e.a) : ''}</p></div>
    <div class="pad" style="flex:1"><div class="billets">${BILLETS.map(([v, c]) => `<button class="bil${c ? '' : ' p'}" style="--c:${c}" data-b="${v}">+${fm(v)}</button>`).join('')}</div>
    <span class="lab">${t('quoi')}</span><div class="cats">${o.map(([k, n]) => `<button data-w="${k}" aria-pressed="${e.w === k}">${ic(n, 26)}${w(k)}</button>`).join('')}</div>
    <span class="lab">${t('quand')}</span><div class="dates"><button data-d="${ago(0)}" aria-pressed="${!e.d || e.d === ago(0)}">${t('auj')}</button><button data-d="${ago(1)}" aria-pressed="${e.d === ago(1)}">${t('hier')}</button><input type="date" id="dd" max="${ago(0)}" value="${e.d || ''}" aria-label="${t('quand')}"></div>
    <label class="champ">${t('note')}<input id="nt" value="${esc(e.n || '')}" placeholder="${t('noteP')}" maxlength="120" autocomplete="off"></label>
    <label class="photo" for="fic">${e.photo ? `<img src="${e.photo}" alt="">` : `<span class="pic">${ic('camera', 26)}</span>`}<span>${t(e.photo ? 'phC' : 'ph')}<span class="xs" style="display:block;font-weight:500">${t(estPro() ? 'phPro' : 'phAuto')}</span></span></label><input type="file" id="fic" accept="image/*" capture="environment" hidden>
    <button class="btn" id="okE" style="min-height:64px;font-size:19px;margin-top:6px" ${e.a ? '' : 'disabled'}>${ic('check')}${t('ok')}</button></div>`;
  },
  voir() {
    const x = S.list.find(q => q.id === sheet.id);
    if (!x) return '';
    return `<div class="fh ${x.k === 'in' ? 'e' : 's'}"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${esc(w(x.w))}</h2></div><p class="big n" style="font-size:40px;font-weight:750;padding:8px 6px 0">${x.k === 'in' ? '+' : '−'} ${F(x.a)}</p>${dit(x.a)}</div>
    <div class="pad"><div class="kv">${ic('calendar-days')}<span>${dateLongue(x.d)}</span></div>${x.n ? `<div class="kv">${ic('pencil')}<span>${esc(x.n)}</span></div>` : ''}${x.r ? `<div class="kv">${ic('landmark')}<span>${t('retenue')}</span><b class="n">${F(x.r)}</b></div>` : ''}
    ${sheet.url ? `<img class="apercu" src="${sheet.url}" alt="${t('phV')}">` : x.ph || x.p ? `<p class="s">…</p>` : ''}
    <button class="btn clair" data-del="${esc(x.id)}" style="color:var(--rouge)">${ic('trash-2')}${t('eff')}</button></div>`;
  },
  facture() {
    return `<div class="fh"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('fact')} N° ${S.no}</h2></div></div><div class="pad"><img class="apercu" src="${sheet.src}" alt="${t('fact')}"><p class="s">${t('long')}</p>${sheet.share ? `<button class="btn" id="share">${ic('share-2')}${t('env')}</button>` : ''}</div>`;
  },
  creer() {
    return `<div class="fh"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('creer')}</h2></div></div><form class="pad" id="fCreer" novalidate>
    <label class="champ">${t('tel')}<input id="ctel" inputmode="tel" autocomplete="tel" placeholder="${t('telP')}" required></label>
    <label class="champ">${t('mn')}<input id="cnom" value="${esc(S.prof.n)}" autocomplete="name"></label>
    <span class="lab">${t('codeL')}</span><input id="ccode" class="champ" inputmode="numeric" maxlength="4" autocomplete="new-password" type="password" style="min-height:60px;font-size:26px;letter-spacing:.5em;text-align:center;border:1.5px solid #C9D3DD;border-radius:12px" aria-label="${t('codeL')}"><p class="xs">${t('codeS')}</p>
    <span class="lab">${t('code2')}</span><input id="ccode2" inputmode="numeric" maxlength="4" autocomplete="new-password" type="password" style="min-height:60px;font-size:26px;letter-spacing:.5em;text-align:center;border:1.5px solid #C9D3DD;border-radius:12px" aria-label="${t('code2')}">
    <p class="erreur" id="cerr" role="alert">${sheet.err || ''}</p><button class="btn" type="submit">${t('creerB')}</button><button class="btn lien" type="button" id="vConn">${t('deja')}</button></form>`;
  },
  conn() {
    return `<div class="fh"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('connT')}</h2></div></div><form class="pad" id="fConn" novalidate>
    <label class="champ">${t('tel')}<input id="ktel" inputmode="tel" autocomplete="tel" placeholder="${t('telP')}"></label>
    <span class="lab">${t('codeL')}</span><input id="kcode" inputmode="numeric" maxlength="4" autocomplete="current-password" type="password" style="min-height:60px;font-size:26px;letter-spacing:.5em;text-align:center;border:1.5px solid #C9D3DD;border-radius:12px" aria-label="${t('codeL')}">
    <p class="erreur" id="kerr" role="alert">${sheet.err || ''}</p><button class="btn" type="submit">${t('conn')}</button><button class="btn lien" type="button" id="vCreer">${t('creerB')}</button></form>`;
  },
  code() {
    return `<div class="fh"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('chCode')}</h2></div></div><form class="pad" id="fCode" novalidate>
    <span class="lab">${t('ancien')}</span><input id="oc" inputmode="numeric" maxlength="4" type="password" autocomplete="current-password" style="min-height:60px;font-size:26px;letter-spacing:.5em;text-align:center;border:1.5px solid #C9D3DD;border-radius:12px" aria-label="${t('ancien')}">
    <span class="lab">${t('nouveau')}</span><input id="nc" inputmode="numeric" maxlength="4" type="password" autocomplete="new-password" style="min-height:60px;font-size:26px;letter-spacing:.5em;text-align:center;border:1.5px solid #C9D3DD;border-radius:12px" aria-label="${t('nouveau')}"><p class="xs">${t('codeS')}</p>
    <p class="erreur" id="oerr" role="alert">${sheet.err || ''}</p><button class="btn" type="submit">${t('ok')}</button></form>`;
  },
  supp() {
    return `<div class="fh s"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('supp')}</h2></div></div><form class="pad" id="fSupp" novalidate><p>${t('suppS')}</p>
    <input id="sc" inputmode="numeric" maxlength="4" type="password" autocomplete="current-password" style="min-height:60px;font-size:26px;letter-spacing:.5em;text-align:center;border:1.5px solid #C9D3DD;border-radius:12px" aria-label="${t('codeL')}">
    <p class="erreur" id="serr" role="alert">${sheet.err || ''}</p><button class="btn" style="background:var(--rouge)" type="submit">${t('suppB')}</button></form>`;
  },
  pro() {
    const o = (S.reg && S.reg.offres && S.reg.offres[0]) || { id: 'an', prix: 9900 }, om = (S.reg && S.reg.paiement) || { om: '78 991 47 76', nom: 'Aurélien Mizeret' };
    if (!S.jeton) return `<div class="fh"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('proT')}</h2></div></div><div class="pad"><p>${t('besoinCompte')}</p><button class="btn" id="vCreer">${t('creerB')}</button><button class="btn clair" id="vConn">${t('deja')}</button></div>`;
    const num = sheet.num, payeur = sheet.payeur ?? (/^\d{9}$/.test((S.compte && S.compte.tel) || '') ? S.compte.tel.replace(/(\d{2})(\d{3})(\d{2})(\d{2})/, '$1 $2 $3 $4') : '');
    return `<div class="fh"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('payT')}</h2></div><p class="big n" style="font-size:38px;font-weight:750;padding:6px">${F(o.prix)}</p>${dit(o.prix)}</div>
    <form class="pad" id="fPay" novalidate>
    <div class="numpay"><span class="xs">${t('numP')}</span><b class="n">${num ? esc(num) : t('enCours')}</b><span class="xs">${t('numS')}</span></div>
    <ol class="etapes"><li>${t('pay1')(F(o.prix))}</li>${num ? `<li>${t('motif')(esc(num))}</li>` : ''}<li>${t('pay2')}</li><li>${t('pay3')}</li></ol>
    <div class="om"><span class="xs">Orange Money · ${esc(om.nom)}</span><span class="num n">${esc(om.om)}</span><button class="btn clair" type="button" id="copyOm">${ic('copy')}${S.lang === 'wo' ? 'Kopi nimero bi' : 'Copier le numéro'}</button><span class="xs">${t('ussd')}</span></div>
    <label class="champ">${t('payeur')}<input id="ptel" inputmode="tel" autocomplete="tel" placeholder="${t('payeurP')}" value="${esc(payeur)}"></label>
    <label class="champ">${t('ref')}<input id="pref" placeholder="${t('refP')}" maxlength="60" autocomplete="off" autocapitalize="characters" spellcheck="false"></label>
    <p class="erreur" id="perr" role="alert">${sheet.err || ''}</p><button class="btn or" type="submit" ${num ? '' : 'disabled'}>${ic('circle-check')}${t('jaipaye')}</button></form>`;
  },
  dossier() {
    const y = sheet.y, L = vivants().filter(x => x.d.startsWith(y + '-')).sort((a, b) => a.d.localeCompare(b.d)), E = L.filter(x => x.k === 'in'), A = L.filter(x => x.k === 'out'), q = impot(y), p = S.prof;
    const tab = (rows, ret) => `<div class="scroll"><table><thead><tr><th>${t('date')}</th><th>${t('objet')}</th>${ret ? `<th class="r">${t('retenue')}</th>` : ''}<th class="r">${t('montant')}</th></tr></thead><tbody>${rows.map(x => `<tr><td class="n">${x.d.split('-').reverse().join('/')}</td><td>${esc(w(x.w))}${x.n ? ' · ' + esc(x.n) : ''}${x.ph || x.p ? ' (pièce)' : ''}</td>${ret ? `<td class="r n">${x.r ? fm(x.r) : ''}</td>` : ''}<td class="r n">${fm(x.a)}</td></tr>`).join('')}</tbody><tfoot><tr><td colspan="${ret ? 3 : 2}">${t('tot')}</td><td class="r n">${fm(rows.reduce((s, x) => s + x.a, 0))}</td></tr></tfoot></table></div>`;
    return `<div class="fh non-imp"><div class="bar"><button id="x" aria-label="${t('ferm')}">${ic('x')}</button><h2>${t('dossier')}</h2></div></div>
    <div class="pad dos"><div class="non-imp dates" style="grid-template-columns:repeat(${Math.min(annees().length, 3)},1fr)">${annees().slice(-3).map(a => `<button data-dy="${a}" aria-pressed="${a === y}">${a}</button>`).join('')}</div>
    <h1>Registres ${y}</h1><p><b>${esc(p.n || '')}</b>${p.a ? '<br>' + esc(p.a) : ''}${p.i ? '<br>NINEA ' + esc(p.i) : ''}</p><p class="xs">${t('regS')}</p>
    <div class="boite"><div class="kv" style="padding-top:0"><span>${t('caAn')}</span><b class="n">${F(q.v)}</b></div>${JOB[S.job] ? `<div class="kv" style="border:0;padding-bottom:0"><span>${t('cguEst')} (${JOB[S.job].p} %, art. 141)</span><b class="n">${F(q.x)}</b></div>` : ''}</div>
    <h2>${t('regE')}</h2>${tab(E, true)}<h2>${t('regA')}</h2>${tab(A, false)}
    <p class="xs">Document préparé avec Sama Kaye à partir de vos notes. Il ne remplace pas la déclaration à déposer au centre des impôts avant le 1er mars (art. 147).</p>
    <button class="btn non-imp" id="imprimer">${ic('printer')}${t('imp')}</button></div>`;
  },
};

/* ---------- dessin ---------- */
function draw() {
  const y = scrollY;
  document.documentElement.lang = S.lang === 'wo' ? 'wo' : 'fr';
  if (S.intro && !S.jeton) { app.innerHTML = `<main style="padding:0">${V.intro()}</main>${sheet ? `<div class="feuille"><div>${F_[sheet.v]()}</div></div>` : ''}`; return; }
  const tabs = [['c', 'n1', 'book-open'], ['f', 'n2', 'receipt'], ['i', 'n3', 'landmark'], ['m', 'n4', 'user-round']];
  app.innerHTML = `<main>${V[S.tab]()}</main><nav><div>${tabs.map(([k, l, n]) => `<button data-tab="${k}" ${S.tab === k ? 'aria-current="page"' : ''}>${ic(n, 26)}${t(l)}</button>`).join('')}</div></nav>${sheet ? `<div class="feuille" role="dialog" aria-modal="true"><div>${F_[sheet.v]()}</div></div>` : ''}${toast ? `<div class="toast" role="status"><span>${toast.m}</span>${toast.u ? `<button id="undo">${t('ann')}</button>` : ''}</div>` : ''}`;
  document.body.style.overflow = sheet ? 'hidden' : '';
  scrollTo(0, y);
  sauver();
}
const tell = (m, u) => { toast = { m, u }; clearTimeout(tm); tm = setTimeout(() => { toast = null; app.querySelector('.toast')?.remove(); }, 6000); draw(); };
function ouvrir(v, extra) {
  sheet = Object.assign({ v }, extra || {}); draw(); app.querySelector('.feuille')?.scrollTo(0, 0);
  if (v === 'pro' && S.jeton) {
    const o = (S.reg && S.reg.offres && S.reg.offres[0]) || { id: 'an' }, moi = sheet;
    api({ a: 'demande', t: S.jeton, offre: o.id }).then(r => { if (sheet === moi) { moi.num = r.numero; draw(); } }).catch(x => { if (sheet === moi) { moi.err = er(x.code); draw(); } });
  }
}

/* facture en image */
async function peindre() {
  try { await document.fonts.load('700 30px Jakarta'); await document.fonts.load('400 30px Jakarta'); } catch (e) {}
  const v = S.inv, p = S.prof, L = v.l.filter(x => x.w || x.a), s = L.reduce((q, x) => q + (+x.a || 0), 0), r = retenue();
  const c = document.createElement('canvas'), H = 920 + L.length * 78 + (r ? 130 : 0);
  c.width = 1080; c.height = H;
  const g = c.getContext('2d');
  const tx = (a, x, y, z, b = 500, al = 'left', co = '#0F1724', mw) => { g.font = `${b} ${z}px Jakarta, sans-serif`; g.textAlign = al; g.fillStyle = co; let q = String(a || ''); if (mw) while (g.measureText(q).width > mw && q.length > 2) q = q.slice(0, -2) + '…'; g.fillText(q, x, y); };
  g.fillStyle = '#fff'; g.fillRect(0, 0, 1080, H);
  g.fillStyle = '#4A1220'; g.fillRect(0, 0, 1080, 14);
  tx('FACTURE', 60, 120, 60, 800); tx('N° ' + S.no, 1020, 116, 44, 700, 'right', '#8A2638');
  tx(p.n || '', 60, 220, 40, 700, 'left', '#0F1724', 560); tx(p.a, 60, 270, 30, 500, 'left', '#2A3646', 560); tx(p.t && 'Tél. ' + p.t, 60, 314, 30, 500, 'left', '#2A3646', 560); tx(p.i && 'NINEA : ' + p.i, 60, 358, 30, 700);
  const d = new Date(); tx(`${d.getDate()} ${MO.fr[d.getMonth()]} ${d.getFullYear()}`, 1020, 220, 30, 500, 'right', '#2A3646');
  tx('Client', 1020, 292, 26, 500, 'right', '#5E6B7A'); tx(v.c, 1020, 336, 36, 700, 'right', '#0F1724', 430);
  g.fillStyle = '#0F1724'; g.fillRect(60, 420, 960, 3);
  tx('Désignation', 60, 476, 26, 600, 'left', '#5E6B7A'); tx('Montant (FCFA)', 1020, 476, 26, 600, 'right', '#5E6B7A');
  let y = 552;
  for (const x of L) { tx(x.w, 60, y, 34, 500, 'left', '#0F1724', 680); tx(fm(+x.a || 0), 1020, y, 34, 700, 'right'); g.fillStyle = '#E1E8EF'; g.fillRect(60, y + 26, 960, 2); y += 78; }
  y += 44; tx('Total toutes taxes comprises', 60, y, 34, 700); tx(fm(s) + ' F', 1020, y, 46, 800, 'right');
  if (r) { y += 66; tx('Retenue à la source 5 % (CGI, art. 200)', 60, y, 28, 500, 'left', '#2A3646'); tx('− ' + fm(r) + ' F', 1020, y, 32, 600, 'right'); y += 62; tx('Net à payer', 60, y, 34, 700); tx(fm(s - r) + ' F', 1020, y, 40, 800, 'right', '#8A2638'); }
  if (JOB[S.job]) { tx('Contribution globale unique : facture établie toutes taxes comprises,', 60, H - 92, 26, 500, 'left', '#5E6B7A'); tx('sans montant de TVA (CGI, art. 448).', 60, H - 56, 26, 500, 'left', '#5E6B7A'); }
  return c;
}

/* lecture à voix haute (français) */
function parler() {
  speechSynthesis.cancel();
  const m = app.querySelector('main').cloneNode(true);
  m.querySelectorAll('.bar,.lig,.jour,svg,.etat,.inst').forEach(e => e.remove());
  const txt = [...m.querySelectorAll('p,h2,h3,button,b,span')].filter(e => !e.querySelector('p,h2,h3,button,b,span')).map(e => e.textContent.trim()).filter(Boolean).join('. ')
    .replace(/(\d)\u00a0(?=\d{3})/g, '$1').replace(/\u00a0F\b/g, ' francs').replace(/−/g, 'moins ');
  const u = new SpeechSynthesisUtterance(txt); u.lang = 'fr-FR'; u.rate = .92; speechSynthesis.speak(u);
}

/* ---------- événements ---------- */
const erreurDans = (id, code) => { sheet.err = er(code); const e = app.querySelector('#' + id); if (e) e.textContent = sheet.err; };
app.addEventListener('click', async e => {
  const b = e.target.closest('button');
  if (!b || b.disabled) return;
  const d = b.dataset, id = b.id;
  if (b.getAttribute('type') === 'submit') return;
  if (d.tab) { S.tab = d.tab; if (S.intro && d.tab === 'm') { S.intro = false; ouvrir('conn'); return; } sheet = null; toast = null; try { speechSynthesis.cancel(); } catch (x) {} draw(); scrollTo(0, 0); return; }
  if (d.lang) { S.lang = d.lang; S.cdirty = true; plusTard(); draw(); return; }
  if (id === 'parler') { try { parler(); } catch (x) {} return; }
  if (d.job) { S.job = d.job; S.cdirty = true; if (S.intro) { S.intro = false; S.tab = 'c'; mettreExemple(); } else S.tab = 'i'; plusTard(); draw(); scrollTo(0, 0); return; }
  if (id === 'installer' && installer) { installer.prompt(); try { await installer.userChoice; } catch (x) {} installer = null; draw(); return; }
  if (id === 'ninst') { S.sansInstall = true; draw(); return; }
  if (id === 'add-in' || id === 'add-out') { const k = id.slice(4); ouvrir('saisie', { k, a: 0, w: k === 'in' ? (S.job === 'v' ? 'v' : 't') : 'm', d: null, n: '' }); setTimeout(() => app.querySelector('#amt')?.focus({ preventScroll: true }), 50); return; }
  if (d.b) { sheet.a = Math.min(999999999, sheet.a + +d.b); app.querySelector('#amt').value = fm(sheet.a); app.querySelector('#okE').disabled = false; if (S.lang === 'wo') app.querySelector('#sayA').textContent = wolof(sheet.a); return; }
  if (id === 'clr') { sheet.a = 0; draw(); return; }
  if (d.w) { sheet.w = d.w; app.querySelectorAll('[data-w]').forEach(x => x.setAttribute('aria-pressed', x.dataset.w === d.w)); return; }
  if (d.d) { sheet.d = d.d === ago(0) ? null : d.d; app.querySelector('#dd').value = ''; app.querySelectorAll('[data-d]').forEach(x => x.setAttribute('aria-pressed', x.dataset.d === d.d)); return; }
  if (id === 'x') { sheet = null; draw(); return; }
  if (id === 'okE') {
    if (!sheet.a) return;
    const x = { id: uid(), c: Date.now(), d: sheet.d || ago(0), k: sheet.k, a: sheet.a, w: sheet.w, n: (app.querySelector('#nt')?.value || '').trim().slice(0, 120), r: 0, s: false };
    if (sheet.blob) { try { await idb.put(x.id, sheet.blob); x.ph = true; } catch (err) {} }
    const avaitEx = aExemple(); if (avaitEx) S.list = S.list.filter(q => !q.dm);
    S.list.push(x); sheet = null; draw(); plusTard(); if (avaitEx) tell(t('exFin')); return;
  }
  if (d.voir) { ouvrir('voir', { id: d.voir }); const x = S.list.find(q => q.id === d.voir); if (x && (x.ph || x.p)) { const u = await urlPhoto(x); if (u && sheet && sheet.id === d.voir) { sheet.url = u; draw(); } } return; }
  if (d.del) { const x = S.list.find(q => q.id === d.del); if (!x) return; if (x.dm) { S.list = S.list.filter(q => q !== x); sheet = null; sauver(); draw(); return; } x.x = true; x.s = false; sheet = null; plusTard(); tell(t('efface'), () => { x.x = false; x.s = false; plusTard(); }); return; }
  if (id === 'undo') { toast.u(); toast = null; draw(); return; }
  if (id === 'tout') { S.tout = 1; draw(); return; }
  if (id === 'copy') { const s = [t('nom'), ...[...vivants()].sort((a, b) => a.d.localeCompare(b.d)).map(x => `${x.d.split('-').reverse().join('/')}  ${x.k === 'in' ? '+' : '-'}${fm(x.a)} F  ${w(x.w)}${x.n ? ' (' + x.n + ')' : ''}`)].join('\n'); try { await navigator.clipboard.writeText(s); tell(t('copie')); } catch (x) { tell(t('nocop')); } return; }
  if (id === 'copyOm') { try { await navigator.clipboard.writeText(((S.reg && S.reg.paiement && S.reg.paiement.om) || '78 991 47 76').replace(/\s/g, '')); b.innerHTML = ic('check') + 'OK'; } catch (x) {} return; }
  if (id === 'job') { S.job = null; draw(); scrollTo(0, 0); return; }
  if (d.year) { S.year = +d.year; draw(); return; }
  if (d.done) { S.done[d.done] = !S.done[d.done]; draw(); return; }
  if (id === 'exFar') { S.list = S.list.filter(q => !q.dm); sauver(); draw(); return; }
  if (id === 'rappelNon') { S.rappelVu = new Date().getFullYear(); sauver(); draw(); return; }
  if (id === 'dossierRappel') { if (!estPro()) { ouvrir('pro'); return; } ouvrir('dossier', { y: new Date().getFullYear() - 1 }); return; }
  if (id === 'dossier') { if (!estPro()) { ouvrir('pro'); return; } ouvrir('dossier', { y: S.year || new Date().getFullYear() }); return; }
  if (d.dy) { sheet.y = +d.dy; draw(); return; }
  if (id === 'imprimer') { window.print(); return; }
  if (id === 'more') { S.inv.l.push({ w: '', a: 0 }); draw(); app.querySelector('#w' + (S.inv.l.length - 1))?.focus(); return; }
  if (d.rmline) { S.inv.l.splice(+d.rmline, 1); draw(); return; }
  if (id === 'ret') { S.inv.r = !S.inv.r; draw(); return; }
  if (id === 'versPro') { ouvrir('pro'); return; }
  if (id === 'see') {
    if (!estPro() && gratuitesRestantes() <= 0) { ouvrir('pro'); return; }
    const c = await peindre(), src = c.toDataURL('image/png');
    let file = null; try { const bl = await new Promise(r => c.toBlob(r)); file = new File([bl], `facture-${S.no}.png`, { type: 'image/png' }); } catch (x) {}
    ouvrir('facture', { src, file, share: !!(file && navigator.canShare && navigator.canShare({ files: [file] })) }); return;
  }
  if (id === 'share') { try { await navigator.share({ files: [sheet.file], title: `Facture ${S.no}` }); } catch (x) {} return; }
  if (id === 'paid') {
    const s = S.inv.l.reduce((q, x) => q + (+x.a || 0), 0); if (!s) return;
    if (!estPro() && gratuitesRestantes() <= 0) { ouvrir('pro'); return; }
    const x = { id: uid(), c: Date.now(), d: ago(0), k: 'in', a: s, w: 'f', r: retenue(), n: [S.inv.c, 'facture ' + S.no].filter(Boolean).join(', '), s: false }, avant = [JSON.parse(JSON.stringify(S.inv)), S.no];
    S.list.push(x); S.factures.push({ no: S.no, d: ago(0), c: S.inv.c, tot: s }); S.factures = S.factures.slice(-60); S.no++; S.cdirty = true; S.inv = { c: '', r: false, l: [{ w: '', a: 0 }] };
    plusTard(); tell(t('payeOk'), () => { S.list = S.list.filter(q => q !== x); S.factures.pop(); [S.inv, S.no] = avant; S.cdirty = true; plusTard(); }); return;
  }
  if (id === 'vCreer') { S.intro = false; ouvrir('creer'); return; }
  if (id === 'vConn') { S.intro = false; ouvrir('conn'); return; }
  if (id === 'vCode') { ouvrir('code'); return; }
  if (id === 'vSupp') { ouvrir('supp'); return; }
  if (id === 'deco') { S.jeton = null; S.compte = null; S.depuis = null; S.pay = null; for (const x of S.list) x.s = false; draw(); return; }
});
const formes = {
  async fCreer() {
    const tel = app.querySelector('#ctel').value, c1 = app.querySelector('#ccode').value, c2 = app.querySelector('#ccode2').value;
    if (!/^\d{4}$/.test(c1)) return erreurDans('cerr', 'code');
    if (c1 !== c2) return erreurDans('cerr', 'diff');
    const nom = app.querySelector('#cnom').value.trim();
    if (nom) S.prof.n = nom;
    const r = await api({ a: 'inscrire', tel, code: c1, nom, langue: S.lang, metier: S.job, profil: S.prof, facture_no: S.no, source: S.src0 || src || 'appli' });
    S.jeton = r.jeton; S.depuis = null; prendreCompte(r.compte); for (const x of S.list) x.s = false;
    sheet = null; S.tab = 'm'; draw(); await sync(); tell(t('bienv'));
  },
  async fConn() {
    const r = await api({ a: 'connecter', tel: app.querySelector('#ktel').value, code: app.querySelector('#kcode').value });
    S.jeton = r.jeton; S.depuis = null; S.intro = false; prendreCompte(r.compte); if (r.compte.langue) S.lang = r.compte.langue; for (const x of S.list) x.s = false;
    sheet = null; S.tab = 'c'; draw(); await sync(); tell(t('retrouve'));
  },
  async fCode() {
    const r = await api({ a: 'changer_code', t: S.jeton, ancien: app.querySelector('#oc').value, nouveau: app.querySelector('#nc').value });
    S.jeton = r.jeton; prendreCompte(r.compte); sheet = null; tell(t('codeOk'));
  },
  async fSupp() {
    await api({ a: 'supprimer', t: S.jeton, code: app.querySelector('#sc').value });
    S.jeton = null; S.compte = null; S.depuis = null; S.pay = null; for (const x of S.list) x.s = false; sheet = null; draw();
  },
  async fPay() {
    const o = (S.reg && S.reg.offres && S.reg.offres[0]) || { id: 'an' };
    const tp = app.querySelector('#ptel').value, ref = app.querySelector('#pref').value;
    sheet.payeur = tp;
    await api({ a: 'payer', t: S.jeton, offre: o.id, tel_payeur: tp, ref });
    S.pay = { statut: 'en_attente', numero: sheet.num, t: Date.now() }; sheet = null; S.tab = 'm'; draw(); scrollTo(0, 0);
  },
};
app.addEventListener('submit', async e => {
  e.preventDefault();
  const f = e.target, fn = formes[f.id];
  if (!fn) return;
  const bouton = f.querySelector('[type=submit]'), err = f.querySelector('.erreur');
  bouton.disabled = true; if (err) err.textContent = '';
  try { await fn(); } catch (x) { sheet && (sheet.err = er(x.code)); if (err && document.contains(err)) err.textContent = er(x.code); }
  finally { if (document.contains(bouton)) bouton.disabled = false; }
});
app.addEventListener('input', e => {
  const x = e.target, d = x.dataset;
  const nb = () => { const v = num(x.value); x.value = v ? fm(v) : ''; return v; };
  if (x.id === 'amt') { sheet.a = nb(); app.querySelector('#okE').disabled = !sheet.a; if (S.lang === 'wo') app.querySelector('#sayA').textContent = sheet.a ? wolof(sheet.a) : ''; return; }
  if (x.id === 'dd') { if (x.value && x.value <= ago(0)) { sheet.d = x.value === ago(0) ? null : x.value; const cur = sheet.d || ago(0); app.querySelectorAll('[data-d]').forEach(q => q.setAttribute('aria-pressed', q.dataset.d === cur)); } return; }
  if (x.id === 'nt') { sheet.n = x.value; return; }
  if (x.id === 'cl') S.inv.c = x.value;
  else if (d.lw) S.inv.l[d.lw].w = x.value;
  else if (d.la) { S.inv.l[d.la].a = nb(); const s = S.inv.l.reduce((q, z) => q + (+z.a || 0), 0); app.querySelector('#tt').textContent = F(s); app.querySelector('#tr').textContent = F(s - retenue()); }
  else if (d.p) { S.prof[d.p] = x.value.slice(0, 120); S.cdirty = true; plusTard(); }
  sauver();
});
app.addEventListener('change', async e => {
  const x = e.target;
  if (x.id !== 'fic' || !x.files || !x.files[0]) return;
  try { const b = await compresser(x.files[0]); if (!b) return; sheet.blob = b; sheet.photo = URL.createObjectURL(b); const n = app.querySelector('#nt')?.value; if (n !== undefined) sheet.n = n; draw(); } catch (err) {}
});
window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); installer = e; if (!sheet) draw(); });
window.addEventListener('online', () => sync());
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') sync(); });

/* ---------- démarrage ---------- */
draw();
api({ a: 'reglages' }).then(r => { S.reg = r; sauver(); }).catch(() => {});
if (S.jeton) { sync(); if (!estPro()) api({ a: 'paiement_en_cours', t: S.jeton }).then(r => { S.pay = r.paiement; prendreCompte(r.compte); draw(); }).catch(() => {}); }
if ('serviceWorker' in navigator) navigator.serviceWorker.register('/carnet/sw.js', { scope: '/carnet/' }).catch(() => {});
}
