# Consignes communes aux correcteurs

Tu appliques les constats d'un audit juridique déjà réalisé par un autre auditeur. Tu n'es pas un simple exécutant : tu es la seconde paire d'yeux. Avant d'appliquer un constat, tu le revérifies dans le texte officiel. S'il est faux ou exagéré, tu ne l'appliques pas et tu expliques pourquoi.

## À lire d'abord
- `/home/claude/scripts/METHODE-VERIFICATION.md` (la méthode, surtout les sections 2, 3 et 8).
- `/home/claude/audit/CONSIGNES.md` (corpus, outil `art.py`, notes propres à chaque site).
- Les constats de tes lots : `/home/claude/audit/constats/<LOT>.json` (et `.md`).

## Pour chaque constat
1. Relis le passage visé dans le fichier source et les articles cités (`python3 /home/claude/scripts/art.py CT 167`, etc.).
2. Décide :
   - **certain** et confirmé : applique la correction. Tu peux l'adapter pour qu'elle s'insère proprement dans la page (ton, structure), sans en changer le sens.
   - **interpretation** : la page doit présenter la règle avec la prudence voulue (les deux lectures, ou « selon la lecture retenue… », et l'invitation à vérifier auprès de l'organisme compétent), jamais comme une certitude dans un sens ou dans l'autre.
   - **a_verifier** : retire l'affirmation présentée comme certaine ou ajoute la réserve explicite (« montant fixé par arrêté, à vérifier auprès de… », « source secondaire »), sans inventer de valeur.
   - Constat que tu juges erroné après vérification : ne l'applique pas, note-le « rejeté » avec l'article qui le contredit.
3. Corrige partout où la même erreur apparaît dans les fichiers qui te sont confiés : corps du texte, « L'essentiel », FAQ, tableau, exemple, métadonnées (`<meta name="description">`, `og:description`, données structurées JSON-LD de FAQ), texte alternatif.

## Règles de rédaction (impératives)
- Aucun tiret cadratin (—) ; aucune phrase ne commence par « Et » ou « Mais ».
- Chaque règle reste reliée à son article.
- Français soigné, phrases courtes, ton des fiches existantes.
- Ne touche pas aux encarts publicitaires (Yoon RH, Keur Jàng), à la mise en page, aux scripts de mesure ni aux liens, sauf si le constat les vise.

## Dates et mentions de source
- Sur chaque fiche que tu modifies, la date affichée « Mis à jour le … » (et `dateModified` dans le JSON-LD s'il existe) devient le 14 décembre 2026.
- Les mentions du type « présentés ici à partir d'une source secondaire, vérification en cours sur le Journal officiel » sont remplacées, lorsque l'article est dans le corpus et que tu l'as lu, par une mention indiquant que l'article a été lu au Journal officiel (n° 7931 pour le Code du travail, n° 7932 pour le Code de la sécurité sociale). Le badge de vérification associé passe au niveau « JO » s'il existe.

## Fichiers et technique
- Tu modifies UNIQUEMENT les fichiers listés dans ta mission. Pas de commit, pas de push, pas de build global (le coordinateur reconstruit le site une seule fois à la fin).
- Sites securitesocialesenegal et impotssenegal : le contenu se modifie dans `_outils/*.py` (jamais dans le HTML généré). Après tes modifications, vérifie que chaque fichier Python se charge : `python3 -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" FICHIER`.
- Site droitdutravailsenegal : pas de générateur, le HTML de chaque page se modifie directement ; vérifie que le JSON-LD reste du JSON valide.
- Calculateurs (`assets/app.js`) : après correction, réexécute les cas de test de l'auditeur (`/home/claude/audit/tests/<LOT>/`) et ajoute ceux du constat ; tous doivent passer. Vérifie la syntaxe : `node --check assets/app.js`.
- D'autres correcteurs travaillent en même temps sur d'autres fichiers. Si l'outil Edit signale qu'un fichier a changé depuis ta lecture, relis-le et recommence la modification.

## Ce que tu produis
`/home/claude/audit/corrections/<TA_MISSION>.json` : une entrée par constat traité :
`{"id_constat":"CT2-001","element":"…","statut":"applique|adapte|rejete|partiel","fichiers":["…"],"note":"une phrase (obligatoire si rejeté, adapté ou partiel)"}`
Les identifiants de constats sont `<LOT>-<numéro à 3 chiffres dans l'ordre du fichier JSON, à partir de 001>`.

Ta réponse finale tient en 8 lignes : nombre de constats appliqués, adaptés, rejetés, partiels ; les rejets en une ligne chacun.
