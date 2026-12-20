# Annuaire des centres des impôts (DGID), relevé le 20 décembre 2026 sur https://www.dgid.sn/contact
import json
from gabarit import e, bandeau, page, avertissement, fil_jsonld, DOMAINE

CHEMIN = "/annuaire-centres-des-impots/"
FICHES_LIEES = {"controle-fiscal-verification-delais", "recours-reclamation-remise-gracieuse", "declaration-existence-ninea-obligations", "quitus-fiscal-marches-publics-precompte-tva", "declaration-annuelle-revenus-1er-mai", "independant-quel-regime-imposition", "contribution-globale-unique-cgu", "penalites-interets-de-retard", "employeur-obligations-declaration-annuelle-salaires"}
VERIF = "20 décembre 2026"
SRC = ("DGID, page Contact", "https://www.dgid.sn/contact")

# (nom, région, adresse, rôle indiqué par la DGID)
CENTRES = [
    ("Siège de la DGID", "Dakar", "31, Rue de Thiong x Vincens, Dakar-Plateau", "Direction générale"),
    ("CME 1 (Moyennes Entreprises)", "Dakar", "Km 4,5 route de Ouakam, Dakar", "Moyennes entreprises"),
    ("CME 2 (Moyennes Entreprises)", "Dakar", "Km 4,5 route de Ouakam, Dakar", "Moyennes entreprises"),
    ("CPR", "Dakar", "Rue de Thiong, Dakar-Plateau", "Sigle tel qu'affiché par la DGID, sans autre précision"),
    ("CSF Dakar-Liberté", "Dakar", "Sicap-Liberté, Dakar", ""),
    ("CSF Dakar-Plateau", "Dakar", "31, Rue de Thiong, Dakar-Plateau", ""),
    ("CSF Diamniadio", "Dakar", "Pôle urbain de Diamniadio", ""),
    ("CSF Grand-Dakar", "Dakar", "Avenue Bourguiba, Biscuiterie", ""),
    ("CSF Guédiawaye", "Dakar", "Guédiawaye", ""),
    ("CSF Keur Massar", "Dakar", "Keur Massar", ""),
    ("CSF Ngor-Almadies", "Dakar", "Route de Ngor, Almadies", ""),
    ("CSF Parcelles Assainies", "Dakar", "VDN, Parcelles Assainies", ""),
    ("CSF Pikine", "Dakar", "Golf, Site PRESID, Pikine", ""),
    ("CSF Rufisque", "Dakar", "Route des HLM, Rufisque", ""),
    ("CSF Diourbel", "Diourbel", "Quartier Escale, Diourbel", ""),
    ("CSF Fatick", "Fatick", "Quartier Darou Salam, Fatick", ""),
    ("CSF Kaffrine", "Kaffrine", "Kaffrine", ""),
    ("CSF Kaolack", "Kaolack", "Quartier Léona, Kaolack", ""),
    ("CSF Kédougou", "Kédougou", "Quartier Comba, Kédougou", ""),
    ("CSF Kolda", "Kolda", "Quartier Sikolo, Kolda", ""),
    ("CSF Louga", "Louga", "Boulevard de la Gouvernance, Louga", ""),
    ("CSF Matam", "Matam", "Quartier Gourel Serigne, Matam", ""),
    ("CSF Mbour", "Thiès", "Route de Dakar, Château d'Eau Nord, Mbour", ""),
    ("CSF Saint-Louis", "Saint-Louis", "Sor, Corniche, Saint-Louis", ""),
    ("CSF Sédhiou", "Sédhiou", "Cité Primoca, Sédhiou", ""),
    ("CSF Tambacounda", "Tambacounda", "Quartier Liberté, Tambacounda", ""),
    ("CSF Thiès", "Thiès", "Place de France, Thiès", ""),
    ("CSF Tivaouane", "Thiès", "Tivaouane", ""),
    ("CSF Ziguinchor", "Ziguinchor", "Rue Struch, Ziguinchor", ""),
]

STYLE = """<style>
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);border:0}
.ann-outils{display:flex;flex-wrap:wrap;gap:.7rem;margin:1.2rem 0}
.ann-outils input,.ann-outils select{font:inherit;padding:.65rem .9rem;border:1px solid var(--trait);border-radius:var(--r-s);background:var(--blanc);min-width:0;flex:1 1 14rem}
.ann-compte{color:var(--doux);font-size:.95rem;margin:.2rem 0 1rem}
.ann-liste{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(17rem,1fr));padding:0;margin:0;list-style:none}
.ann-carte{border:1px solid var(--trait);border-radius:var(--r);padding:1rem 1.1rem;background:var(--blanc);box-shadow:var(--ombre)}
.ann-carte h3{font-size:1.05rem;margin:0 0 .35rem}
.ann-carte p{margin:.15rem 0;font-size:.97rem}
.ann-region{display:inline-block;font-size:.8rem;font-weight:700;color:var(--v800);background:var(--v50);border-radius:999px;padding:.1rem .6rem;margin-bottom:.4rem}
.ann-src{font-size:.85rem;color:var(--doux)}
.ann-conf{display:inline-block;font-size:.78rem;font-weight:700;color:var(--ambre);background:var(--ambre-50);border-radius:999px;padding:.1rem .6rem;margin-left:.3rem}
.ann-encadre{background:var(--surface);border:1px solid var(--trait);border-radius:var(--r);padding:1rem 1.2rem;margin:1.2rem 0}
</style>"""

SCRIPT = """<script>
(function(){var q=document.getElementById('ann-q'),r=document.getElementById('ann-r'),c=document.getElementById('ann-n');
var items=[].slice.call(document.querySelectorAll('.ann-carte'));
function n(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
function f(){var t=n(q.value),g=r.value,k=0;items.forEach(function(i){var ok=(!g||i.dataset.region===g)&&(!t||n(i.textContent).indexOf(t)>-1);i.hidden=!ok;if(ok)k++;});c.textContent=k+(k>1?' centres affichés':' centre affiché');}
q.addEventListener('input',f);r.addEventListener('change',f);f();})();
</script>"""


def lien_fiche():
    return '<div class="outil-lien"><p>Où déposer, payer ou réclamer ?</p><a class="bouton" href="%s">Trouver mon centre des impôts</a></div>' % CHEMIN


def page_annuaire(sm):
    regions = sorted({c[1] for c in CENTRES}, key=lambda x: (x != "Dakar", x))
    opts = '<option value="">Toutes les régions</option>' + "".join('<option>%s</option>' % e(x) for x in regions)
    cartes = ""
    for nom, reg, adr, role in CENTRES:
        cartes += ('<li class="ann-carte" data-region="%s"><span class="ann-region">%s</span><h3>%s</h3><p>%s</p>%s'
                   '<p class="ann-src">Source : <a href="%s" rel="noopener">%s</a>, vérifié le %s</p></li>') % (
            e(reg), e(reg), e(nom), e(adr), ('<p><em>%s</em></p>' % e(role)) if role else "", SRC[1], SRC[0], VERIF)
    corps = (
        STYLE +
        '<p class="chapo">Les %d adresses de la Direction générale des Impôts et des Domaines (DGID), telles que la DGID les publie : le siège, les deux centres des moyennes entreprises et les centres des services fiscaux (CSF) de Dakar et des régions.</p>' % len(CENTRES) +
        '<div class="ann-encadre"><p><strong>Quel centre est le mien ?</strong> Selon la DGID, un particulier dépend du centre de son domicile fiscal, une entreprise du centre de son siège social. En cas de doute, appelez le standard de la DGID au <a href="tel:+221338892002">+221 33 889 20 02</a> ou Allo DGID au <a href="tel:+221788311111">78 831 11 11</a> / <a href="tel:+221788511111">78 851 11 11</a>, ou écrivez à <a href="mailto:contact@dgid.sn">contact@dgid.sn</a>. Horaires indiqués par la DGID : du lundi au vendredi, de 8 h à 17 h.</p></div>' +
        '<div class="ann-outils" role="search"><label class="sr-only" for="ann-q">Rechercher</label><input id="ann-q" type="search" placeholder="Ville, quartier ou nom du centre (ex : Pikine, Thiès)" autocomplete="off">'
        '<label class="sr-only" for="ann-r">Région</label><select id="ann-r">%s</select></div>' % opts +
        '<p class="ann-compte" id="ann-n" aria-live="polite"></p><ul class="ann-liste">%s</ul>' % cartes +
        '<h2>Ce que cet annuaire ne contient pas</h2><ul>'
        '<li>La DGID ne publie pas de téléphone ni d\'e-mail par centre sur sa page de contact : seuls les numéros généraux ci-dessus sont donnés.</li>'
        '<li>Le ressort précis de chaque centre (quartiers, communes rattachés) n\'est pas publié par la DGID. Nous ne l\'avons pas reconstitué.</li>'
        '<li>La page de la DGID annonce « 28 centres » et en affiche 29 en comptant le siège. La Direction des grandes entreprises n\'y figure pas : nous ne l\'avons pas ajoutée sans source officielle.</li>'
        '<li>Plusieurs démarches se font en ligne, sans déplacement : déclaration et paiement sur <a href="https://sentax.dgid.sn" rel="noopener">SENTAX</a>, espace des particuliers et petites entreprises sur <a href="https://monespaceperso.dgid.sn" rel="noopener">Mon Espace Perso</a>, quitus et inscription sur <a href="https://eservices2.dgid.sn" rel="noopener">E-Services</a>.</li></ul>'
        '<p>Vous voyez une adresse qui a changé ? <a href="/poser-une-question/?depuis=annuaire">Signalez-la</a> : nous corrigeons après vérification auprès de la DGID.</p>'
        '<p><a href="/modeles-de-lettres/">Écrire à votre centre : les modèles de lettres</a> · <a href="/outils/">Les calculateurs</a></p>' +
        avertissement() + SCRIPT
    )
    fil = [(CHEMIN, "Annuaire des centres des impôts")]
    main = bandeau(fil, "Annuaire des centres des impôts au Sénégal") + '<div class="conteneur page-simple"><div class="prose article">%s</div></div>' % corps
    liste = {"@context": "https://schema.org", "@type": "ItemList", "name": "Centres des services fiscaux de la DGID", "numberOfItems": len(CENTRES),
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "GovernmentOffice", "name": c[0], "parentOrganization": {"@type": "GovernmentOrganization", "name": "Direction générale des Impôts et des Domaines"},
                                  "address": {"@type": "PostalAddress", "streetAddress": c[2], "addressRegion": c[1], "addressCountry": "SN"}}} for i, c in enumerate(CENTRES)]}
    page(CHEMIN, "Annuaire des centres des impôts au Sénégal : adresses des CSF de la DGID (2026)",
         "Les adresses des 28 centres de la DGID et de son siège, par région : Dakar, Pikine, Rufisque, Thiès, Mbour, Kaolack, Saint-Louis, Ziguinchor... Vérifiées sur dgid.sn.",
         main, jsonld=[fil_jsonld(fil), liste])
    sm(CHEMIN, "0.8")
