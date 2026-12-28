# -*- coding: utf-8 -*-
"""Sources citées par les fiches, avec leur niveau de vérification."""

CGI = lambda a: ("Code général des impôts (loi n° 2012-31 du 31 décembre 2012), édition annotée de la DGID mise à jour en janvier 2025, " + a, "cgi")
L2025 = ("Loi n° 2025-17 du 27 septembre 2025 modifiant certaines dispositions du Code général des impôts, Journal officiel n° 7853 du 2 octobre 2025 (texte lu)", "jo")
MEFP = ("Note du ministère des Finances « Nouveau Code général des impôts (CGI) : ce qu'il faut retenir », décembre 2026, rapportée par Le Soleil le 11 décembre 2026", "projet")
CM = ("Communiqué du Conseil des ministres du 10 décembre 2026 : adoption du projet de loi portant Code général des impôts", "officiel")
TN = ("Déclarations de Talla Niang (DGID) sur RFM, rapportées par Senego le 12 décembre 2026", "declaration")
SENEWEB = ("Seneweb, « Ce que change le nouveau Code des impôts… », 12 décembre 2026 (mesures présentées sans source précise)", "presse")
LFR26 = ("Loi de finances rectificative pour 2026 : texte du projet déposé le 18 septembre 2026, lu en entier (PDF de 122 pages publié sur vie-publique.sn, art. 27 à 41), rejeté par l'Assemblée nationale le 3 novembre 2026 et mis en vigueur dans sa version initiale par le décret n° 2026-2416 du 19 novembre 2026", "lfr")
SENEGO_LFR = ("Senego, 8 décembre 2026 : rejet de la LFR 2026 le 3 novembre, décret n° 2026-2416 du 19 novembre, résolution de l'Assemblée du 25 novembre", "presse")
CI2025 = ("Loi n° 2025-16 du 27 septembre 2025 portant Code des investissements, d'après Deloitte Société d'Avocats", "l2025")

PL45 = ("Projet de loi n° 45/2026 portant Code général des impôts, PDF de 338 pages et 850 articles publié sur vie-publique.sn le 21 décembre 2026 (articles cités lus)", "projet")
CAL45 = ("Parcours à l'Assemblée nationale : rejet en commission des finances le 26 décembre 2026 (Le Soleil, Seneweb, Wannel TV) ; renvoi en commission demandé par le ministre des Finances en séance plénière le 28 décembre 2026, sur le fondement de l'article 84 du règlement intérieur (Seneweb, Leral, Senego, PressAfrik)", "presse")
SENEGO_PJ = ("Senego, 26 décembre 2026 : rendement attendu de 216,4 milliards de FCFA par an", "presse")

STATUT_SRC = {
    "cgi": ("ok", "CGI en vigueur, article relevé"),
    "officiel": ("ok", "Source officielle"),
    "lfr": ("ok", "En vigueur par décret ; texte du projet lu"),
    "jo": ("ok", "Texte publié au Journal officiel, lu"),
    "l2025": ("attente", "Loi publiée, lue à travers des sources concordantes"),
    "projet": ("attente", "Projet : pas encore en vigueur"),
    "declaration": ("attente", "Déclaration d'un responsable, pas un texte"),
    "presse": ("attente", "Presse, à confirmer sur le texte"),
}
