# Méthode de vérification des sites juridiques

Version 1, 14 décembre 2026. Elle s'applique à droitdutravailsenegal.com, securitesocialesenegal.com, impotssenegal.com et à tout site jumeau à venir. Aucune fiche, aucun calculateur, aucun quiz n'est publié ni modifié sans avoir franchi toutes les étapes ci-dessous.

Elle a été écrite après l'audit de M. Papa Abdoulaye Ndiaye (14 décembre 2026), qui a trouvé 19 fiches à corriger sur 50. Les erreurs relevées n'étaient presque jamais des contresens sur un article lu ; c'étaient des articles lus seuls, sans les renvois, les exclusions ou les plafonds qui les complètent. La méthode est construite contre ce défaut précis.

## 1. Sources

1. Seul le texte officiel intégral fait foi : Journal officiel pour les codes, édition DGID pour le CGI en vigueur, convention collective signée. Le texte est conservé dans le dépôt (PDF ou extraction datée, avec son empreinte).
2. Toute règle publiée renvoie à un article précis, que l'on peut retrouver dans le corpus.
3. Une source secondaire (presse, cabinet, synthèse) ne sert qu'à repérer un sujet. Si elle est la seule source d'une règle, la fiche le dit explicitement et la règle est inscrite au registre des points en attente.
4. Les textes abrogés (Code du travail de 1997, lois de 1973 et 1975) ne sont jamais cités comme droit en vigueur. On peut les citer pour montrer ce qui a changé, en le disant.

## 2. Lecture d'un article : la règle des quatre lectures

Pour chaque article cité dans une fiche, on lit :

1. l'article entier, tous ses alinéas, y compris le dernier (c'est souvent là que se trouvent les exclusions) ;
2. tous les articles auxquels il renvoie (« visés à l'article… », « points 1 à 7 de l'article… », « dans les proportions prévues à… ») ;
3. tous les articles qui renvoient à lui (recherche inverse dans le corpus) ;
4. les dispositions générales du titre ou du chapitre qui le gouvernent (champ d'application, définitions, dérogations).

L'outil `art.py` affiche automatiquement les deux premières listes et la troisième. Une fiche n'est pas vérifiée tant que ces lectures n'ont pas été faites pour chacun de ses articles.

## 3. Grille des pièges, à passer sur chaque règle

| Piège | Question à se poser |
|---|---|
| Exclusions et exceptions | La règle a-t-elle des cas où elle ne s'applique pas ? Sont-ils tous cités ? |
| Plafonds et planchers | Le montant est-il plafonné (salaire journalier, assiette, indemnité) ? L'exemple en tient-il compte ? |
| Unités | Horaire, journalier, mensuel ou annuel ? Ouvrable, ouvré, franc ou calendaire ? |
| Base de calcul | Somme « due » ou « perçue » ? Quels éléments sont inclus ou exclus (logement, frais, nature) ? |
| Point de départ et délai | À partir de quand court le délai ? Que se passe-t-il à son expiration (silence valant accord, forclusion) ? |
| Débiteur | Qui paie : employeur, salarié, caisse, État ? Y a-t-il remboursement ou subrogation, et le texte le dit-il vraiment ? |
| Conditions | Sont-elles cumulatives ou alternatives ? |
| Ancien régime | La règle vient-elle de l'ancien texte ou de la convention collective alors que le nouveau Code la règle autrement ? |
| Référence | Le numéro d'article est-il exact ? |
| Texte d'application | Le montant dépend-il d'un décret, d'un arrêté ou de la pratique d'une caisse ? Si oui, il est daté et signalé. |

## 4. Exemples chiffrés

1. Chaque exemple est recalculé par un script, jamais de tête.
2. On vérifie que le cas de l'exemple n'entre dans aucune exclusion de la règle.
3. On vérifie l'exemple au plafond : si la plupart des salariés dépassent le plafond, l'exemple courant doit l'appliquer.
4. Les montants affichés dans la fiche et ceux du calculateur correspondant doivent être identiques pour les mêmes données.

## 5. Calculateurs

1. Chaque calculateur a un jeu de cas de test écrit à partir du texte, pas à partir du code : cas courant, cas au plafond, cas sous le plancher, cas d'exclusion, valeurs nulles, ancienneté ou durée fractionnée.
2. Les taux, plafonds et barèmes viennent d'un seul fichier de paramètres par site, relié au registre des sources. Aucun chiffre n'est écrit en dur ailleurs.
3. Un calculateur qui ne sait pas traiter un cas d'exclusion le dit à l'écran au lieu de produire un montant.

## 6. Quiz et jeux

1. Une affirmation présentée comme vraie doit l'être sans exception non mentionnée. Si une exception existe, l'explication la donne ou l'affirmation est reformulée.
2. Une question à choix ne doit avoir qu'une bonne réponse au regard du texte.
3. L'explication cite l'article et ne contredit pas la fiche correspondante.

## 7. Cohérence entre fiches et entre sites

1. Un même chiffre (taux, plafond, SMIG, délai) a la même valeur, la même source et la même date sur toutes les pages des trois sites.
2. Un scan automatique compare, avant chaque publication, les chiffres et les numéros d'articles cités sur l'ensemble des pages.
3. Quand une règle est corrigée sur un site, on cherche la même règle sur les autres sites et dans Yoon RH.

## 8. Niveau de certitude affiché

Chaque règle relève de l'un de ces niveaux, et la fiche le montre :

- **texte explicite** : la règle se lit dans l'article ;
- **interprétation** : le texte est ambigu ou muet ; la fiche présente les lectures possibles sans en choisir une ;
- **en attente** : la règle dépend d'un texte d'application non publié ou de la pratique d'une caisse ; la fiche donne la date de la dernière vérification.

## 9. Relecture indépendante

1. Celui qui vérifie n'est pas celui qui a écrit. Chaque lot de fiches est audité séparément, sans accès au raisonnement de rédaction, avec pour consigne de chercher les erreurs et non de confirmer le texte.
2. Les fiches qui produisent un montant ou une obligation (paie, cotisations, indemnités, impôt, pénalités, délais) sont en plus relues par un expert humain avant publication.
3. Les signalements des lecteurs sont traités en priorité, vérifiés selon la même méthode, et datés dans le journal des mises à jour.

## 10. Format d'un constat d'audit

Pour chaque erreur : élément concerné, passage fautif cité, correction rédigée, fondement (article et citation courte), priorité (prioritaire si un montant ou une obligation est faux ; importante si une règle est omise, mal citée ou présentée comme certaine à tort ; secondaire pour la forme), niveau de certitude.
