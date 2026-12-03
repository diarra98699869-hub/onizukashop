import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def get_cat(slug, fallback_name, parent=None):
    cat, _ = Category.objects.get_or_create(
        slug=slug,
        defaults={'name': fallback_name, 'parent': parent, 'is_active': True},
    )
    return cat


def get_brand(slug, name):
    b, _ = Brand.objects.get_or_create(slug=slug, defaults={'name': name})
    return b


def run():
    electro = get_cat('electromenager-cuisine', 'Électroménager')
    meubles = get_cat('meubles-maison', 'Meubles')

    c_refroid = get_cat('refroidisseur', 'Refroidisseur', electro)
    c_petit = get_cat('petit-electromenager', 'Petit électroménager', electro)
    c_lavelinge = get_cat('lave-linge-seche-linge', 'Lave-linge', electro)

    m_tb_simple = get_cat('table-basse-simple', 'Table basse simple', meubles)
    m_bureau = get_cat('bureaux-salons-attente', 'Bureau & Chaises', meubles)
    m_armoire = get_cat('armoires-dressings', 'Armoire simple', meubles)
    m_fauteuil_imp = get_cat('fauteuil-importe', 'Fauteuil importé', meubles)
    m_fauteuil_cmd = get_cat('fauteuil-sur-commande', 'Fauteuil sur commande', meubles)

    b_onizuka_confort = get_brand('onizuka-confort', 'Onizuka Confort')
    b_onizuka_lux = get_brand('onizuka-luxury-home', 'Onizuka Luxury Home')
    b_mobilier = get_brand('mobilier-onizuka', 'Mobilier Onizuka')
    b_eastpoint = get_brand('east-point', 'East Point')
    b_boma = get_brand('boma', 'Boma')
    b_sonifer = get_brand('sonifer', 'Sonifer')
    b_hoffmans = get_brand('hoffmans', 'Hoffmans')
    b_sharp = get_brand('sharp', 'Sharp')

    footer = (
        "\n\nDisponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). "
        "Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    )

    items = [
        # --- ÉLECTROMÉNAGER & CUISINE ---
        {
            'slug': 'chargeur-humidificateur-rechargeable-20-litres-22k',
            'sku': 'ONZ-CHG-HUM20L-22K',
            'name': 'Chargeur pour Humidificateur / Rafraîchisseur Rechargeable 20 Litres',
            'cat': c_refroid,
            'brand': b_onizuka_confort,
            'price': 22000,
            'short': "Chargeur adaptateur secteur intelligent dédié aux humidificateurs et rafraîchisseurs d'air rechargeables 20 litres avec voyant de charge et ventilation intégrée.",
            'desc': (
                "Remplacez ou complétez facilement l'alimentation de votre humidificateur / rafraîchisseur d'air rechargeable 20 litres "
                "grâce à ce chargeur secteur robuste et sécurisé.\n\n"
                "Points forts :\n"
                "• Compatible avec les humidificateurs et rafraîchisseurs d'air rechargeables grand format 20 litres.\n"
                "• Charge intelligente avec indicateur lumineux d'état et protection contre les surcharges.\n"
                "• Boîtier ventilé haute résistance avec câble secteur inclus."
            ) + footer,
            'specs': {'Compatibilité': 'Humidificateur / Rafraîchisseur rechargeable 20L', 'Type': 'Chargeur secteur intelligent', 'Protection': 'Anti-surcharge & ventilation intégrée'},
            'imgs': [('chargeur-humidificateur-rechargeable-20l-22k.webp', 'Chargeur humidificateur rechargeable 20 litres')],
        },
        {
            'slug': 'friteuse-electrique-double-panier-east-point-epdf4745-4-5l-2200w',
            'sku': 'ONZ-EP-FRIT45L-60K',
            'name': 'Friteuse Électrique Inox Double Panier East Point EPDF4745 — 4,5 Litres (2200W)',
            'cat': c_petit,
            'brand': b_eastpoint,
            'price': 60000,
            'short': "Friteuse électrique East Point EPDF4745 de 4,5 litres (2200W) en acier inoxydable avec 2 paniers, thermostat réglable, cuve amovible et protection anti-surchauffe.",
            'desc': (
                "Préparez frites croustillantes, poulet frit, poissons et beignets rapidement avec la friteuse électrique "
                "East Point EPDF4745 de 4,5 litres et 2200W.\n\n"
                "Points forts :\n"
                "• Grande capacité de 4,5 litres avec 2 paniers en maille métallique pour frire deux aliments en même temps.\n"
                "• Puissance 2200W avec contrôle thermostatique précis et voyants lumineux de chauffe.\n"
                "• Corps en acier inoxydable et cuve intérieure amovible pour un nettoyage facile.\n"
                "• Protection automatique contre la chauffe à sec."
            ) + footer,
            'specs': {'Marque': 'East Point', 'Modèle': 'EPDF4745', 'Capacité': '4,5 Litres', 'Puissance': '2200W', 'Paniers': '2 paniers métalliques', 'Corps': 'Acier inoxydable + cuve amovible'},
            'imgs': [('friteuse-east-point-epdf4745-4-5l-2200w.webp', 'Friteuse East Point 4,5 litres EPDF4745 2200W')],
        },
        {
            'slug': 'friteuse-electrique-inox-east-point-3-litres-2200w',
            'sku': 'ONZ-EP-FRIT3L-49K',
            'name': 'Friteuse Électrique Inox East Point — 3 Litres (2200W)',
            'cat': c_petit,
            'brand': b_eastpoint,
            'price': 49000,
            'short': "Friteuse électrique East Point 3 litres (2200W) en acier inoxydable avec thermostat réglable, panier métal, cuve amovible et sécurité anti-chauffe à sec.",
            'desc': (
                "Idéale pour la cuisine familiale au quotidien, la friteuse électrique East Point 3 litres (2200W) "
                "garantit une friture rapide, dorée et homogène.\n\n"
                "Points forts :\n"
                "• Capacité pratique de 3 litres avec panier en maille inox et poignée isolante.\n"
                "• Haute puissance 2200W avec thermostat réglable et témoins lumineux.\n"
                "• Habillage en acier inoxydable et cuve intérieure amovible facile à nettoyer.\n"
                "• Protection de sécurité contre la chauffe à sec."
            ) + footer,
            'specs': {'Marque': 'East Point', 'Capacité': '3 Litres', 'Puissance': '2200W', 'Thermostat': 'Réglable avec témoins lumineux', 'Cuve': 'Amovible en acier inoxydable'},
            'imgs': [('friteuse-east-point-3l-2200w.webp', 'Friteuse East Point 3 litres 2200W')],
        },
        {
            'slug': 'friteuse-electrique-double-cuve-pro-east-point-epdf4760-6-litres',
            'sku': 'ONZ-EP-FRIT6L-77K',
            'name': 'Friteuse Électrique Double Cuve Pro East Point EPDF4760 — 6 Litres (2200W + 2200W)',
            'cat': c_petit,
            'brand': b_eastpoint,
            'price': 77000,
            'short': "Friteuse électrique double cuve indépendante East Point EPDF4760 de 6 litres (2 x 2200W) en acier inoxydable avec 2 thermostats séparés pour maison, fast-food ou restaurant.",
            'desc': (
                "Doublez votre productivité en cuisine grâce à la friteuse double cuve East Point EPDF4760 de 6 litres "
                "équipée de deux résistances indépendantes de 2200W chacune.\n\n"
                "Points forts :\n"
                "• Double cuve indépendante 6 litres (2 x 2200W) : frire simultanément frites et poulet/poisson sans mélanger les saveurs.\n"
                "• 2 thermostats séparés avec voyants lumineux indépendants.\n"
                "• Structure robuste en acier inoxydable avec cuves amovibles faciles d'entretien.\n"
                "• Protection anti-chauffe à sec intégrée — parfaite pour grandes familles, snacks et restaurants."
            ) + footer,
            'specs': {'Marque': 'East Point', 'Modèle': 'EPDF4760', 'Capacité': '6 Litres (double cuve)', 'Puissance': '2200W + 2200W (double thermostat)', 'Corps': 'Acier inoxydable + cuves amovibles'},
            'imgs': [('friteuse-east-point-epdf4760-6l-4400w.webp', 'Friteuse double cuve East Point 6 litres EPDF4760')],
        },
        {
            'slug': 'air-fryer-friteuse-sans-huile-boma-bm-794-8-litres-2400w',
            'sku': 'ONZ-BOMA-AF8L-62K',
            'name': 'Air Fryer Friteuse Sans Huile BOMA BM-794 — 8 Litres (2400W, Fenêtre Visuelle & Écran Digital)',
            'cat': c_petit,
            'brand': b_boma,
            'price': 62000,
            'short': "Friteuse à air chaud sans huile BOMA BM-794 grand format 8 litres (2400W) avec fenêtre de contrôle vitrée, écran tactile digital et jusqu'à 80% d'huile en moins.",
            'desc': (
                "Cuisinez sainement et rapidement pour toute la famille avec l'Air Fryer BOMA BM-794 grande capacité de 8 litres "
                "et puissance ultra-rapide de 2400W.\n\n"
                "Points forts :\n"
                "• Capacité familiale XXL de 8 litres — idéale pour poulet entier, frites, poissons, gâteaux et grillades.\n"
                "• Puissance 2400W réduisant l'utilisation d'huile jusqu'à 80% tout en gardant un résultat croustillant.\n"
                "• Fenêtre vitrée transparente (Visual Glass) avec éclairage pour surveiller la cuisson sans ouvrir le panier.\n"
                "• Écran tactile digital intuitif avec programmes préenregistrés (température et minuterie précises)."
            ) + footer,
            'specs': {'Marque': 'Boma', 'Modèle': 'BM-794', 'Capacité': '8,0 Litres', 'Puissance': '2400W', 'Écran': 'Digital tactile', 'Fenêtre': 'Vitre de contrôle visuelle'},
            'imgs': [('air-fryer-boma-bm794-8l-2400w.webp', 'Air Fryer BOMA BM-794 8 litres 2400W')],
        },
        {
            'slug': 'air-fryer-double-bac-boma-bm-882-10-litres-2000w',
            'sku': 'ONZ-BOMA-AF10L-75K',
            'name': 'Air Fryer Double Bac BOMA BM-882 — 10 Litres (2000W, Fenêtres Visuelles & Écran Digital)',
            'cat': c_petit,
            'brand': b_boma,
            'price': 75000,
            'short': "Friteuse sans huile Air Fryer double compartiment BOMA BM-882 de 10 litres (2000W) avec double zone de chauffe indépendante, vitres de contrôle et corps inox.",
            'desc': (
                "Préparez un repas complet en une seule fois grâce à l'Air Fryer double bac BOMA BM-882 de 10 litres "
                "à double zone de cuisson indépendante.\n\n"
                "Points forts :\n"
                "• Capacité géante de 10 litres répartie en 2 tiroirs indépendants (Double Heating Pot) pour cuire 2 plats différents simultanément.\n"
                "• Double fenêtre vitrée transparente (Visual Glass) pour surveiller chaque bac d'un coup d'œil.\n"
                "• Écran tactile digital double affichage (température et temps séparés) + finition acier inoxydable.\n"
                "• Puissance 2000W : cuisson homogène avec jusqu'à 80% d'huile en moins."
            ) + footer,
            'specs': {'Marque': 'Boma', 'Modèle': 'BM-882', 'Capacité': '10 Litres (Double Bac)', 'Puissance': '2000W', 'Écran': 'Digital tactile double zone', 'Matériau': 'Corps acier inoxydable + vitres de contrôle'},
            'imgs': [('air-fryer-boma-bm882-10l-double-bac.webp', 'Air Fryer double bac BOMA BM-882 10 litres')],
        },
        {
            'slug': 'mixeur-blender-6-en-1-boma-bm-778-3-litres-1500w',
            'sku': 'ONZ-BOMA-MIX6-49K',
            'name': 'Mixeur Blender Multifonction 6-en-1 BOMA BM-778 — 3 Litres (1500W, 3 Bols)',
            'cat': c_petit,
            'brand': b_boma,
            'price': 49000,
            'short': "Blender mixeur multifonction 6-en-1 BOMA BM-778 puissant de 1500W avec 3 bols incassables (3000ml, 2000ml hachoir et 600ml moulin) et lames en acier inoxydable.",
            'desc': (
                "Un seul appareil ultra-puissant pour toutes vos préparations culinaires : jus, smoothies, sauces, viande hachée, "
                "glace pilée et épices grâce au Mixeur 6-en-1 BOMA BM-778 de 1500W.\n\n"
                "Points forts :\n"
                "• Moteur haute puissance 1500W avec lames en acier inoxydable tranchantes.\n"
                "• 3 bols inclus en polycarbonate incassable : grand bol blender 3,0 Litres (3000 ml), bol hachoir 2,0 Litres (2000 ml) et moulin sec 600 ml.\n"
                "• Commande rotative simple avec contrôle de vitesse précis et finition inox élégante."
            ) + footer,
            'specs': {'Marque': 'Boma', 'Modèle': 'BM-778 (6-en-1)', 'Puissance': '1500W', 'Bols inclus': '3000 ml + 2000 ml + 600 ml (PC incassable)', 'Lames': 'Acier inoxydable haute résistance'},
            'imgs': [('mixeur-blender-6en1-boma-bm778-1500w.webp', 'Mixeur 6 en 1 BOMA BM-778 1500W 3 litres')],
        },
        {
            'slug': 'mixeur-blender-9-en-1-boma-bm-765-1000w-tactile',
            'sku': 'ONZ-BOMA-MIX9-61500',
            'name': 'Mixeur Blender Multifonction 9-en-1 BOMA BM-765 — 1000W Écran Tactile Digital',
            'cat': c_petit,
            'brand': b_boma,
            'price': 61500,
            'short': "Robot mixeur blender multifonction 9-en-1 BOMA BM-765 (1000W) à commande tactile digitale avec 3 bols (2,5L + 2L + 0,8L) et jeu complet d'accessoires hachoir, moulin et pétrin.",
            'desc': (
                "Transformez votre cuisine avec le robot mixeur multifonction 9-en-1 BOMA BM-765 à écran tactile digital : "
                "blender à jus, hachoir à viande, moulin à café/épices et mixeur multifonction.\n\n"
                "Points forts :\n"
                "• Pack ultra-complet 9-en-1 avec 3 bols dédiés : 2,5 Litres (blender) + 2,0 Litres (hachoir/robot) + 0,8 Litre (moulin).\n"
                "• Panneau de commande tactile digital moderne (Touchscreen) avec afficheur LED.\n"
                "• Moteur 1000W haute qualité (7632) avec lames avancées en acier inoxydable et multiples accessoires inclus."
            ) + footer,
            'specs': {'Marque': 'Boma', 'Modèle': 'BM-765 (9-en-1)', 'Puissance': '1000W', 'Capacités bols': '2,5L + 2,0L + 0,8L', 'Commande': 'Écran tactile digital LED'},
            'imgs': [('mixeur-blender-9en1-boma-bm765-1000w.webp', 'Mixeur 9 en 1 BOMA BM-765 1000W tactile')],
        },
        {
            'slug': 'aspirateur-cuve-inox-sonifer-sf-2211-21-litres-2100w',
            'sku': 'ONZ-SNF-ASP21L-85K',
            'name': 'Aspirateur Cuve Métal Sonifer SF-2211 — 21 Litres (2100W)',
            'cat': c_petit,
            'brand': b_sonifer,
            'price': 85000,
            'short': "Aspirateur puissant Sonifer SF-2211 de 2100W à grande cuve métallique 21 litres, filtration multiple, roulettes omnidirectionnelles et accessoires complets (poussière à sec).",
            'desc': (
                "Nettoyez facilement maison, tapis, bureaux, mosquées ou voitures avec l'aspirateur grande capacité "
                "Sonifer SF-2211 de 21 litres et 2100W.\n\n"
                "Points forts :\n"
                "• Puissance d'aspiration élevée de 2100W avec système de filtration multiple.\n"
                "• Grande cuve métallique de 21 litres : moins de vidages, idéal pour les grands espaces.\n"
                "• Roues omnidirectionnelles stables et accessoires inclus (brosse sol, petite brosse ronde, suceur plat pour coins et voitures).\n"
                "• Utilisation à sec (Dry Vacuum Cleaner)."
            ) + footer,
            'specs': {'Marque': 'Sonifer', 'Modèle': 'SF-2211', 'Capacité cuve': '21 Litres', 'Puissance': '2100W', 'Type': 'Aspirateur à sec (poussière)', 'Mobilité': 'Base à roulettes omnidirectionnelles'},
            'imgs': [('aspirateur-sonifer-sf2211-21l-2100w.webp', 'Aspirateur Sonifer SF-2211 21 litres 2100W')],
        },
        {
            'slug': 'machine-a-creme-glacee-granita-hoffmans-hm-9817-300w',
            'sku': 'ONZ-HFM-GLACE-190K',
            'name': 'Machine à Crème Glacée & Granita Hoffmans HM-9817 (Slush Ice Maker 2L — 300W)',
            'cat': c_petit,
            'brand': b_hoffmans,
            'price': 190000,
            'short': "Machine à crème glacée, granita, sorbets et milkshakes glacés Hoffmans HM-9817 de 300W (cuve transparente 2 litres) à refroidissement rapide et panneau tactile — avec vidéo démo.",
            'desc': (
                "Préparez de délicieuses crèmes glacées maison, granitas aux fruits, sorbets et milkshakes glacés en quelques minutes "
                "avec la machine Hoffmans HM-9817 (300W).\n\n"
                "Points forts :\n"
                "• Refroidissement rapide intégré (300W) — aucun besoin de glaçons préalables.\n"
                "• Cuve transparente haute capacité (Max 2 Litres) avec levier distributeur pratique et bac récupérateur.\n"
                "• Panneau de commande tactile digital pour choisir la texture souhaitée (glace, granita, cocktail glacé, milkshake).\n"
                "• Démontage et nettoyage faciles — idéale pour la famille, les fêtes et petits commerces.\n"
                "• Démonstration vidéo réelle disponible sur cette fiche."
            ) + footer,
            'specs': {'Marque': 'Hoffmans', 'Modèle': 'HM-9817 (Slush Ice Maker)', 'Puissance': '300W', 'Capacité': '2 Litres', 'Commande': 'Panneau tactile digital', 'Fonctions': 'Crème glacée, granita, sorbet, milkshake'},
            'imgs': [('machine-creme-glacee-hoffmans-hm9817-300w.webp', 'Machine à crème glacée Hoffmans HM-9817 300W')],
            'video': 'products/videos/machine-creme-glacee-hoffmans-hm9817.mp4',
        },
        {
            'slug': 'machine-a-creme-glacee-professionnelle-soft-ice-cream-3-becs',
            'sku': 'ONZ-PRO-GLACE-1315K',
            'name': 'Machine à Crème Glacée Professionnelle sur Roulettes 3 Becs (2 Parfums + Mix) — Écran Digital',
            'cat': c_petit,
            'brand': b_onizuka_confort,
            'price': 1315000,
            'short': "Machine à crème glacée italienne professionnelle sur roulettes à 3 becs (2 parfums + 1 mix), écran de contrôle digital, fonction nettoyage automatique et carrosserie inox/blanche.",
            'desc': (
                "Lancez ou développez votre activité de glaces à l'italienne (glacier, pâtisserie, restaurant, fast-food, "
                "supermarché ou événementiel) avec cette machine à crème glacée professionnelle sur roulettes.\n\n"
                "Points forts :\n"
                "• Double bac supérieur et 3 becs de distribution : servez 2 parfums distincts + 1 parfum mélangé (mix).\n"
                "• Tableau de commande digital complet : réglage précis de la dureté/température, compteur de glaces et mode nettoyage automatique.\n"
                "• Châssis robuste sur roulettes renforcées avec façade acier inoxydable et bac égouttoir amovible.\n"
                "• Haute rentabilité et production continue adaptée au climat chaud de Bamako.\n"
                "• Vidéo réelle disponible directement sur cette fiche."
            ) + footer,
            'specs': {'Type': "Machine à crème glacée professionnelle (Soft Ice Cream)", 'Distribution': '3 becs (2 parfums + 1 mix)', 'Affichage': 'Panneau digital LED avec nettoyage auto', 'Mobilité': 'Sur roulettes robustes', 'Usage': 'Glaciers, restaurants, fast-foods, hôtels, événements'},
            'imgs': [
                ('machine-creme-glacee-pro-1315k-1.webp', 'Machine à crème glacée professionnelle vue 3/4'),
                ('machine-creme-glacee-pro-1315k-2.webp', 'Machine à crème glacée professionnelle vue de face'),
            ],
            'video': 'products/videos/machine-creme-glacee-pro-1315k.mp4',
        },
        {
            'slug': 'machine-a-laver-semi-automatique-sharp-aerojet-12kg-sechage-6-5kg',
            'sku': 'ONZ-SHP-SA12KG-210K',
            'name': 'Machine à Laver Semi-Automatique Sharp Aerojet 12 Kg (Essorage / Séchage 6,5 Kg)',
            'cat': c_lavelinge,
            'brand': b_sharp,
            'price': 210000,
            'short': "Lave-linge double bac semi-automatique Sharp Aerojet 12 Kg avec essoreuse 6,5 Kg, couvercles bleus translucides, lavage puissant et économie d'eau et d'électricité.",
            'desc': (
                "Faites votre lessive familiale rapidement et économiquement avec la machine à laver semi-automatique "
                "Sharp Aerojet 12 Kg (essorage 6,5 Kg).\n\n"
                "Points forts :\n"
                "• Grande capacité de lavage 12 Kg + cuve d'essorage / séchage dédiée 6,5 Kg.\n"
                "• Technologie Sharp Aerojet : brassage puissant qui élimine les taches tout en préservant le linge.\n"
                "• 4 boutons de commande simples et durables (sélecteur lavage, minuterie lavage, vidange, minuterie essorage).\n"
                "• Carrosserie robuste anticorrosion avec couvercles bleus translucides."
            ) + footer,
            'specs': {'Marque': 'Sharp', 'Gamme': 'Aerojet', 'Type': 'Semi-automatique double bac', 'Capacité lavage': '12 Kg', 'Capacité essorage / séchage': '6,5 Kg'},
            'imgs': [('machine-laver-sharp-semi-auto-12kg-210k.webp', 'Machine à laver Sharp semi-automatique 12 kg')],
        },
        {
            'slug': 'machine-a-laver-semi-automatique-sharp-aerojet-14kg-sechage-7-5kg',
            'sku': 'ONZ-SHP-SA14KG-245K',
            'name': 'Machine à Laver Semi-Automatique Sharp Aerojet 14 Kg (Essorage / Séchage 7,5 Kg)',
            'cat': c_lavelinge,
            'brand': b_sharp,
            'price': 245000,
            'short': "Lave-linge double bac semi-automatique Sharp Aerojet 14 Kg avec essoreuse 7,5 Kg, idéal pour grandes familles, draps et couvertures.",
            'desc': (
                "Conçue pour les grandes familles, la machine à laver semi-automatique Sharp Aerojet 14 Kg "
                "(essorage 7,5 Kg) combine grande capacité, rapidité et robustesse japonaise.\n\n"
                "Points forts :\n"
                "• Capacité XXL de 14 Kg en lavage et 7,5 Kg en essorage / séchage rapide.\n"
                "• Technologie Sharp Aerojet pour un lavage en profondeur des draps, bazins et vêtements quotidiens.\n"
                "• Double cuve indépendante permettant de laver et d'essorer simultanément.\n"
                "• Faible consommation d'eau et d'électricité."
            ) + footer,
            'specs': {'Marque': 'Sharp', 'Gamme': 'Aerojet', 'Type': 'Semi-automatique double bac', 'Capacité lavage': '14 Kg', 'Capacité essorage / séchage': '7,5 Kg'},
            'imgs': [('machine-laver-sharp-semi-auto-14kg-245k.webp', 'Machine à laver Sharp semi-automatique 14 kg')],
        },
        {
            'slug': 'machine-a-laver-semi-automatique-sharp-aerojet-18kg-es-t187apr-x',
            'sku': 'ONZ-SHP-SA18KG-285K',
            'name': 'Machine à Laver Semi-Automatique Sharp Aerojet 18 Kg (ES-T187APR-X)',
            'cat': c_lavelinge,
            'brand': b_sharp,
            'price': 285000,
            'short': "Lave-linge double bac semi-automatique géant Sharp Aerojet 18 Kg (ES-T187APR-X) avec technologie Aerojet, cuve d'essorage haute capacité et couvercles bleus renforcés.",
            'desc': (
                "Le format géant par excellence pour les très grandes familles, résidences et pressings : "
                "la machine à laver semi-automatique Sharp Aerojet 18 Kg (ES-T187APR-X).\n\n"
                "Points forts :\n"
                "• Capacité exceptionnelle de 18 Kg : lave aisément couvertures, couettes, grands draps et grosses lessives familiales.\n"
                "• Technologie Sharp Aerojet avec essorage rapide et efficace.\n"
                "• Commandes mécaniques ultra-fiables conçues pour durer des années.\n"
                "• Carrosserie renforcée anti-rouille et couvercles bleus translucides."
            ) + footer,
            'specs': {'Marque': 'Sharp', 'Modèle': 'ES-T187APR-X (Aerojet)', 'Type': 'Semi-automatique double bac', 'Capacité lavage': '18 Kg'},
            'imgs': [('machine-laver-sharp-semi-auto-18kg-285k.webp', 'Machine à laver Sharp semi-automatique 18 kg ES-T187APR-X')],
        },

        # --- MEUBLES, BUREAUX, CHAISES, TABLES, ARMOIRES & SALONS ---
        {
            'slug': 'table-basse-2-pieces-marbre-solide-blanc-veine-pieds-noir-220k',
            'sku': 'ONZ-TB2P-MRBSOL-220K',
            'name': 'Table Basse 2 Pièces Marbre Solide Blanc Veiné Design Galet & Table Ronde (Pieds Métal Noir)',
            'cat': m_tb_simple,
            'brand': b_onizuka_lux,
            'price': 220000,
            'short': "Ensemble table basse 2 pièces en marbre solide blanc veiné gris composé d'une grande table design galet et d'une table d'appoint ronde sur piètement métal noir mat.",
            'desc': (
                "Sublimez votre salon avec cet ensemble table basse 2 pièces en marbre solide blanc veiné gris au design "
                "contemporain organique.\n\n"
                "Points forts :\n"
                "• Ensemble modulable 2 pièces : 1 grande table basse forme galet aux bords arrondis + 1 table d'appoint ronde assortie.\n"
                "• Plateaux en marbre solide blanc veiné gris, résistants à la chaleur, aux rayures et faciles à nettoyer.\n"
                "• Piètement en métal noir mat fin et ultra-stable."
            ) + footer,
            'specs': {'Composition': '2 pièces (table galet + table ronde)', 'Plateau': 'Marbre solide blanc veiné', 'Piètement': 'Métal noir mat'},
            'imgs': [('table-basse-2p-marbre-solide-galet-noir-220k.webp', 'Table basse 2 pièces marbre solide blanc veiné')],
        },
        {
            'slug': 'bureau-de-direction-luxe-140cm-noyer-pieds-metal-noir-caisson-3-tiroirs',
            'sku': 'ONZ-BUR-LUX140N-125K',
            'name': 'Bureau de Direction Luxe 140 cm Bois Noyer & Pieds Métal Noir avec Caisson Mobile 3 Tiroirs',
            'cat': m_bureau,
            'brand': b_mobilier,
            'price': 125000,
            'short': "Bureau professionnel luxe 140 cm plateau bois noyer brillant avec passe-câble, voile de fond métallique perforé noir et caisson mobile 3 tiroirs à serrure.",
            'desc': (
                "Aménagez un espace de travail élégant et fonctionnel avec ce bureau de direction luxe 140 cm "
                "alliant bois noyer chaleureux et structure métallique noire moderne.\n\n"
                "Points forts :\n"
                "• Large plateau de 140 cm finition bois noyer avec passe-câble intégré pour garder vos fils bien rangés.\n"
                "• Caisson mobile sur roulettes à 3 tiroirs dont serrure à clé sécurisée pour vos dossiers.\n"
                "• Piètement métallique noir robuste avec voile de fond ajouré design."
            ) + footer,
            'specs': {'Longueur': '140 cm', 'Finition': 'Bois noyer & métal noir', 'Rangement': 'Caisson mobile 3 tiroirs avec serrure à clé', 'Équipement': 'Passe-câble intégré'},
            'imgs': [('bureau-luxe-140cm-noyer-pieds-noir-125k.webp', 'Bureau luxe 140cm noyer pieds métal noir caisson 3 tiroirs')],
        },
        {
            'slug': 'bureau-de-direction-luxe-140cm-bicolore-noyer-chene-caisson-3-tiroirs',
            'sku': 'ONZ-BUR-LUX140B-125K',
            'name': 'Bureau de Direction Luxe 140 cm Bicolore Noyer & Chêne Clair avec Caisson 3 Tiroirs & Support UC',
            'cat': m_bureau,
            'brand': b_mobilier,
            'price': 125000,
            'short': "Bureau luxe 140 cm bicolore bois noyer et façades chêne clair avec 2 passe-câbles, tablette clavier coulissante, caisson 3 tiroirs à clé et support unité centrale sur roulettes.",
            'desc': (
                "Travaillez confortablement au bureau comme à la maison avec ce bureau luxe 140 cm au design bicolore "
                "noyer foncé et chêne clair très complet.\n\n"
                "Points forts :\n"
                "• Grand plateau de 140 cm équipé de 2 passe-câbles pour ordinateur, écran et imprimante.\n"
                "• Caisson latéral 3 tiroirs avec serrure à clé + tiroir/tablette clavier coulissante.\n"
                "• Support d'unité centrale assorti sur roulettes inclus."
            ) + footer,
            'specs': {'Longueur': '140 cm', 'Coloris': 'Bicolore noyer & chêne clair', 'Rangement': 'Caisson 3 tiroirs à clé + tablette clavier', 'Accessoire inclus': 'Support unité centrale sur roulettes'},
            'imgs': [('bureau-luxe-140cm-bicolore-chene-125k.webp', 'Bureau luxe 140cm bicolore noyer chêne 3 tiroirs')],
        },
        {
            'slug': 'chaise-de-bureau-direction-matelassee-oc-7033-noir-97500',
            'sku': 'ONZ-CHB-OC7033-97500',
            'name': 'Chaise de Bureau Direction Matelassée OC 7033 Similicuir Noir & Accoudoirs Chromés',
            'cat': m_bureau,
            'brand': b_mobilier,
            'price': 97500,
            'short': "Fauteuil de bureau ergonomique OC 7033 en similicuir noir matelassé avec appui-tête épais, accoudoirs rembourrés chromés, vérin réglable et base étoile 5 roulettes.",
            'desc': (
                "Offrez-vous un excellent confort de travail toute la journée avec le fauteuil de bureau direction "
                "OC 7033 en similicuir noir capitonné.\n\n"
                "Points forts :\n"
                "• Assise et dossier haut matelassés avec appui-tête rembourré pour un bon maintien du dos et de la nuque.\n"
                "• Accoudoirs cintrés chromés avec manchettes rembourrées.\n"
                "• Réglage en hauteur par vérin pneumatique, rotation 360° et pied étoile chromé à 5 roulettes fluides."
            ) + footer,
            'specs': {'Modèle': 'OC 7033', 'Revêtement': 'Similicuir noir matelassé', 'Structure': 'Pied étoile et accoudoirs chromés', 'Fonctions': 'Hauteur réglable, pivotant 360°, sur roulettes'},
            'imgs': [('chaise-bureau-oc7033-noir-97500.webp', 'Chaise de bureau direction OC 7033 noire')],
        },
        {
            'slug': 'chaise-de-bureau-moderne-haut-dossier-bleu-petrole-roulettes-260k',
            'sku': 'ONZ-CHB-MODBL-260K',
            'name': 'Chaise de Bureau Moderne Haut Dossier Bleu Pétrole sur Roulettes Pied Chromé',
            'cat': m_bureau,
            'brand': b_onizuka_lux,
            'price': 260000,
            'short': "Fauteuil de bureau direction moderne haut dossier design baquet en similicuir bleu pétrole, accoudoirs enveloppants, mécanisme inclinable et pied aluminium chromé sur roulettes.",
            'desc': (
                "Affirmez le standing de votre bureau de direction avec cette chaise de bureau moderne haut dossier "
                "au design architectural en similicuir bleu pétrole.\n\n"
                "Points forts :\n"
                "• Coque enveloppante à accoudoirs intégrés et haut dossier segmenté pour un soutien lombaire et cervical supérieur.\n"
                "• Mécanisme synchrone inclinable avec réglage de hauteur par vérin.\n"
                "• Piètement étoile 5 branches en aluminium poli chromé avec roulettes silencieuses."
            ) + footer,
            'specs': {'Coloris': 'Bleu pétrole', 'Dossier': 'Haut dossier ergonomique', 'Base': 'Pied étoile 5 branches chromé sur roulettes', 'Style': 'Direction moderne / Exécutif'},
            'imgs': [('chaise-bureau-moderne-bleu-haut-260k.webp', 'Chaise de bureau moderne haut dossier bleu pétrole')],
        },
        {
            'slug': 'chaise-de-bureau-moderne-dossier-moyen-bleu-petrole-pied-fixe-240k',
            'sku': 'ONZ-CHB-MODBLF-240K',
            'name': 'Chaise de Bureau Moderne Dossier Moyen Bleu Pétrole Pied Étoile Fixe Chromé',
            'cat': m_bureau,
            'brand': b_onizuka_lux,
            'price': 240000,
            'short': "Fauteuil de bureau ou salle de réunion moderne en similicuir bleu pétrole à coque enveloppante, hauteur réglable et pied étoile 4 branches fixe chromé.",
            'desc': (
                "Idéale pour les salles de conférence VIP, bureaux de direction ou espaces visiteurs haut de gamme, "
                "cette chaise moderne bleu pétrole marie élégance et confort durable.\n\n"
                "Points forts :\n"
                "• Coque ergonomique enveloppante avec accoudoirs intégrés et assise haute densité.\n"
                "• Pied étoile 4 branches en aluminium chromé avec patins stables antidérapants.\n"
                "• Revêtement similicuir bleu pétrole doux et facile d'entretien."
            ) + footer,
            'specs': {'Coloris': 'Bleu pétrole', 'Dossier': 'Dossier moyen enveloppant', 'Base': 'Pied étoile 4 branches fixe chromé', 'Usage': 'Direction, salle de réunion, bureau VIP'},
            'imgs': [('chaise-bureau-moderne-bleu-fixe-240k.webp', 'Chaise de bureau moderne bleu pétrole pied fixe chromé')],
        },
        {
            'slug': 'chaise-de-bureau-moderne-direction-camel-cognac-roulettes-275k',
            'sku': 'ONZ-CHB-MODCAM-275K',
            'name': 'Chaise de Bureau Moderne Direction Ergonomique Cuir Camel / Cognac sur Roulettes',
            'cat': m_bureau,
            'brand': b_onizuka_lux,
            'price': 275000,
            'short': "Fauteuil de direction prestige design italien en cuir PU camel / cognac à dossier haut ergonomique ajouré, double manette d'inclinaison et pied aluminium poli sur roulettes.",
            'desc': (
                "Le summum du confort et du luxe pour votre bureau exécutif : fauteuil de direction moderne "
                "habillé d'un superbe revêtement camel / cognac avec coque arrière contrastée noire.\n\n"
                "Points forts :\n"
                "• Dossier haut ergonomique épousant la courbure naturelle du dos avec large appui-tête sculpté.\n"
                "• Accoudoirs monoblocs galbés, mécanisme multifonction réglable en hauteur et en inclinaison.\n"
                "• Base 5 branches en alliage d'aluminium poli avec roulettes design ultra-fluides."
            ) + footer,
            'specs': {'Coloris': 'Camel / Cognac & dos noir', 'Dossier': 'Haut dossier ergonomique prestige', 'Base': 'Aluminium poli 5 roulettes design', 'Réglages': 'Hauteur & inclinaison verrouillable'},
            'imgs': [('chaise-bureau-moderne-camel-275k.webp', 'Chaise de bureau moderne direction camel cognac')],
        },
        {
            'slug': 'chaise-visiteur-de-bureau-luxe-beige-taupe-pied-luge-115k',
            'sku': 'ONZ-CHV-LUXBG-115K',
            'name': 'Chaise Visiteur de Bureau Luxe Similicuir Beige / Taupe Pied Luge Chromé',
            'cat': m_bureau,
            'brand': b_onizuka_lux,
            'price': 115000,
            'short': "Fauteuil visiteur de bureau luxe en similicuir beige taupe avec coussin lombaire intégré, accoudoirs enveloppants et piètement luge tubulaire chromé.",
            'desc': (
                "Accueillez vos clients et partenaires dans un confort remarquable avec cette chaise visiteur "
                "de bureau luxe au design contemporain beige taupe.\n\n"
                "Points forts :\n"
                "• Assise généreuse, accoudoirs intégrés et coussin lombaire épais pour un accueil haut de gamme.\n"
                "• Piètement luge en acier chromé brillant offrant une excellente stabilité et une légère souplesse.\n"
                "• S'accorde parfaitement avec nos fauteuils de direction beige taupe."
            ) + footer,
            'specs': {'Type': 'Chaise visiteur / Salle de réunion', 'Coloris': 'Beige / Taupe', 'Piètement': 'Luge en acier chromé', 'Confort': 'Coussin lombaire et accoudoirs intégrés'},
            'imgs': [('chaise-visiteur-bureau-luxe-beige-115k.webp', 'Chaise visiteur de bureau luxe beige taupe pied luge')],
        },
        {
            'slug': 'chaise-de-bureau-moderne-direction-beige-taupe-appui-tete-275k',
            'sku': 'ONZ-CHB-MODBG-275K',
            'name': 'Chaise de Bureau Moderne Direction Haut Dossier Beige / Taupe avec Appui-Tête sur Roulettes',
            'cat': m_bureau,
            'brand': b_onizuka_lux,
            'price': 275000,
            'short': "Fauteuil de direction moderne haut dossier en similicuir beige taupe avec appui-tête épais, coussin lombaire intégré, mécanisme inclinable et pied chromé 5 roulettes.",
            'desc': (
                "Alliez raffinement lumineux et ergonomie avancée avec cette chaise de bureau moderne de direction "
                "coloris beige taupe.\n\n"
                "Points forts :\n"
                "• Haut dossier ergonomique équipé d'un coussin appui-tête et d'un soutien lombaire rembourré.\n"
                "• Accoudoirs galbés design avec insert contrasté et assise mousse haute résilience.\n"
                "• Mécanisme de réglage en hauteur et inclinaison sur pied étoile 5 branches chromé à roulettes."
            ) + footer,
            'specs': {'Coloris': 'Beige / Taupe', 'Dossier': 'Haut dossier avec appui-tête et soutien lombaire', 'Base': 'Pied étoile 5 branches chromé sur roulettes', 'Style': 'Direction moderne / Exécutif'},
            'imgs': [('chaise-bureau-moderne-beige-275k.webp', 'Chaise de bureau moderne direction beige taupe')],
        },
        {
            'slug': 'table-de-coin-ronde-2-niveaux-bois-noyer-metal-noir-mgs-19k',
            'sku': 'ONZ-TBC-MGS2N-19K',
            'name': 'Table de Coin Ronde 2 Niveaux Bois Noyer & Structure Métal Noir (MGS)',
            'cat': m_tb_simple,
            'brand': b_mobilier,
            'price': 19000,
            'short': "Table de coin ronde pratique à 2 plateaux finition bois noyer sur structure métal noir croisé — idéale en bout de canapé ou table de chevet.",
            'desc': (
                "Compacte, moderne et multifonction, cette table de coin ronde 2 niveaux (MGS) trouve sa place aussi bien "
                "au salon à côté du canapé qu'en table de chevet dans la chambre.\n\n"
                "Points forts :\n"
                "• Double plateau rond en finition bois noyer : plateau supérieur pour lampe/tasse et étagère inférieure pour livres ou télécommandes.\n"
                "• Structure métallique noire à piètement croisé assurant une parfaite stabilité."
            ) + footer,
            'specs': {'Modèle': 'MGS', 'Forme': 'Ronde 2 niveaux', 'Matériaux': 'Bois finition noyer & métal noir', 'Usage': 'Bout de canapé, table de coin, table de chevet'},
            'imgs': [('table-de-coin-ronde-2niveaux-mgs-19k.webp', 'Table de coin ronde 2 niveaux bois noyer métal noir')],
        },
        {
            'slug': 'table-de-coin-bout-de-canape-en-c-roulettes-noyer-ym088-19k',
            'sku': 'ONZ-TBC-YM088-19K',
            'name': 'Table de Coin Bout de Canapé en C sur Roulettes Bois Noyer (YM088)',
            'cat': m_tb_simple,
            'brand': b_mobilier,
            'price': 19000,
            'short': "Table de coin mobile en C modèle YM088 sur roulettes avec plateau bois noyer à rebords et étagère basse — se glisse facilement sous le canapé ou le lit.",
            'desc': (
                "Travaillez sur votre ordinateur portable ou prenez votre café confortablement depuis votre canapé "
                "grâce à la table de coin en C sur roulettes YM088.\n\n"
                "Points forts :\n"
                "• Structure incurvée en C en métal noir permettant de glisser la base sous le canapé ou le lit.\n"
                "• 4 roulettes discrètes pour la déplacer sans effort d'une pièce à l'autre.\n"
                "• Plateau rectangulaire bois noyer + plateau bas de rangement."
            ) + footer,
            'specs': {'Modèle': 'YM088', 'Forme': 'Bout de canapé en C mobile', 'Mobilité': 'Sur roulettes', 'Matériaux': 'Bois noyer & arceau métal noir'},
            'imgs': [('table-de-coin-c-roulettes-ym088-19k.webp', 'Table de coin en C sur roulettes YM088')],
        },
        {
            'slug': 'table-de-coin-ronde-effet-marbre-blanc-pied-courbe-noir-19k',
            'sku': 'ONZ-TBC-MRBC-19K',
            'name': 'Table de Coin Ronde Bout de Canapé Plateau Effet Marbre Blanc & Pied Courbe Noir',
            'cat': m_tb_simple,
            'brand': b_mobilier,
            'price': 19000,
            'short': "Table de coin ronde design en C avec plateau effet marbre blanc veiné et pied courbe en métal noir — se glisse sous le canapé pour un gain de place élégant.",
            'desc': (
                "Apportez une touche chic et pratique à votre salon avec cette table de coin ronde au plateau effet "
                "marbre blanc veiné et pied courbe noir.\n\n"
                "Points forts :\n"
                "• Base ronde plate conçue pour se glisser facilement sous le canapé ou le fauteuil.\n"
                "• Plateau rond effet marbre blanc facile à essuyer pour café, livre, téléphone ou décoration.\n"
                "• Bras courbé en métal noir mat offrant un design moderne et aérien."
            ) + footer,
            'specs': {'Forme': 'Ronde design en C', 'Plateau': 'Effet marbre blanc veiné', 'Pied': 'Métal noir courbe avec socle rond plat', 'Usage': 'Bout de canapé, salon, chambre'},
            'imgs': [('table-de-coin-marbre-pied-courbe-19k.webp', 'Table de coin ronde marbre blanc pied courbe noir')],
        },
        {
            'slug': 'table-basse-marbre-noir-sementa-tiroir-blanc-or-106cm-170k',
            'sku': 'ONZ-TBM-SEM106-170K',
            'name': 'Table Basse Marbre Noir Sementa avec Tiroir Blanc Bordure Or & Pieds Dorés (106×60×42 cm)',
            'cat': m_tb_simple,
            'brand': b_onizuka_lux,
            'price': 170000,
            'short': "Table basse rectangulaire de luxe Sementa (106 x 60 x 42 cm) double plateau effet marbre noir brillant, niche ouverte, grand tiroir blanc à moulure dorée et pieds or.",
            'desc': (
                "Alliez prestige et rangement astucieux dans votre salon avec la table basse Sementa en finition "
                "marbre noir brillant et détails dorés.\n\n"
                "Points forts :\n"
                "• Double plateau effet marbre noir veiné rehaussé de liserés dorés élégants.\n"
                "• Rangement pratique : 1 grand tiroir blanc avec cadre doré et poignée marbrée + 1 niche ouverte spacieuse.\n"
                "• Dimensions idéales : Longueur 106 cm × Profondeur 60 cm × Hauteur 42 cm.\n"
                "• Pieds design en métal doré haute stabilité."
            ) + footer,
            'specs': {'Modèle': 'Sementa Coffee Table', 'Dimensions': 'L 106 cm × P 60 cm × H 42 cm', 'Finition': 'Effet marbre noir brillant, blanc & bordures or', 'Rangements': '1 tiroir + 1 niche ouverte', 'Pieds': 'Métal doré'},
            'imgs': [('table-basse-marbre-sementa-noir-or-170k.webp', 'Table basse marbre noir Sementa 106x60x42 cm')],
        },
        {
            'slug': 'armoire-vestiaire-entree-1-porte-miroir-pateres-chaussures-140k',
            'sku': 'ONZ-ARM-ENT140-140K',
            'name': "Armoire Vestiaire d'Entrée 1 Porte Miroir avec Patères & Range-Chaussures (Blanc & Noyer)",
            'cat': m_armoire,
            'brand': b_mobilier,
            'price': 140000,
            'short': "Armoire vestiaire d'entrée compacte bicolore blanc et bois noyer avec 1 porte grand miroir, 3 patères métalliques et niches range-chaussures ouvertes.",
            'desc': (
                "Gardez votre entrée ou chambre parfaitement ordonnée grâce à cette armoire vestiaire multifonction "
                "bicolore blanc et bois noyer.\n\n"
                "Points forts :\n"
                "• 1 grande porte équipée d'un miroir pleine hauteur pratique avant de sortir.\n"
                "• Panneau vestiaire bois noyer avec 3 crochets patères doubles pour vestes, sacs et parapluies.\n"
                "• 3 niches ouvertes en partie basse pour ranger chaussures et boîtes proprement."
            ) + footer,
            'specs': {'Type': "Armoire vestiaire d'entrée multifonction", 'Coloris': 'Blanc & bois noyer', 'Équipements': '1 porte miroir, 3 patères doubles, niches range-chaussures'},
            'imgs': [('armoire-entree-miroir-pateres-140k.webp', "Armoire vestiaire d'entrée 1 porte miroir 140000 FCFA")],
        },
        {
            'slug': 'grande-armoire-vestiaire-entree-penderie-miroir-tiroir-banc-250k',
            'sku': 'ONZ-ARM-ENT250-250K',
            'name': "Grande Armoire Vestiaire d'Entrée Complète avec Penderie, Miroir, Tiroir, Banc & Range-Chaussures",
            'cat': m_armoire,
            'brand': b_mobilier,
            'price': 250000,
            'short': "Grande armoire vestiaire complète blanc et bois chêne naturel combinant armoire penderie 1 porte, miroir vertical, 3 patères, étagère haute, tiroir, meuble bas et banc range-chaussures.",
            'desc': (
                "Solution tout-en-un grand format pour équiper élégamment votre hall d'entrée, couloir ou chambre "
                "avec un maximum de rangements fermés et ouverts.\n\n"
                "Points forts :\n"
                "• Grande colonne armoire 1 porte à gauche pour manteaux et vêtements.\n"
                "• Espace vestiaire central avec étagère haute, 3 crochets doubles et coffre bas faisant office de banc pour se chausser.\n"
                "• Module droit complet avec miroir mural vertical, 1 tiroir pratique (clés, papiers) et 1 placard fermé."
            ) + footer,
            'specs': {'Type': "Grande armoire vestiaire d'entrée complète", 'Coloris': 'Blanc & bois chêne naturel', 'Équipements': 'Armoire 1 porte, miroir, 3 patères, étagère, tiroir, banc coffre, placard bas'},
            'imgs': [('armoire-entree-complete-miroir-banc-250k.webp', "Grande armoire vestiaire d'entrée complète 250000 FCFA")],
        },
        {
            'slug': 'salon-de-bureau-direction-5-places-bicolore-beige-chocolat-460k',
            'sku': 'ONZ-SLB-DIR5P-460K',
            'name': 'Salon de Bureau Direction 5 Places Bicolore Beige & Marron Chocolat avec Finitions Dorées',
            'cat': m_bureau,
            'brand': b_onizuka_lux,
            'price': 460000,
            'short': "Salon de bureau direction prestigieux 5 places (1 canapé 3 places + 2 fauteuils 1 place) en similicuir bicolore beige sable et marron chocolat avec boutons dorés.",
            'desc': (
                "Donnez un cachet prestigieux à votre bureau de direction, cabinet ou salle d'attente VIP avec ce "
                "salon de bureau 5 places au design bicolore raffiné.\n\n"
                "Points forts :\n"
                "• Ensemble complet 5 places : 1 canapé large 3 places + 2 fauteuils individuels assortis.\n"
                "• Revêtement similicuir haut de gamme bicolore beige sable & accoudoirs marron chocolat rehaussés de rivets décoratifs dorés.\n"
                "• Coussins de dossier épais capitonnés pour un confort d'accueil exceptionnel."
            ) + footer,
            'specs': {'Composition': '1 canapé 3 places + 2 fauteuils 1 place (5 places)', 'Coloris': 'Beige sable & marron chocolat, détails dorés', 'Revêtement': 'Similicuir haute qualité facile à nettoyer', 'Usage': "Bureau de direction, salon d'attente VIP, cabinet"},
            'imgs': [('salon-de-bureau-luxe-beige-chocolat-460k.webp', 'Salon de bureau luxe 5 places beige et chocolat')],
        },
        {
            'slug': 'fauteuil-de-salon-moderne-boucle-beige-et-velours-orange-terracotta',
            'sku': 'ONZ-FSAL-BOUCOR-DEM',
            'name': 'Fauteuil de Salon Moderne Tissu Bouclé Beige & 2 Fauteuils Velours Orange Terracotta (Prix sur demande)',
            'cat': m_fauteuil_imp,
            'brand': b_onizuka_lux,
            'price': 0,
            'short': "Ensemble salon contemporain haut de gamme composé de 2 grands canapés aux lignes arrondies en tissu bouclé beige avec coussins bicolores et 2 fauteuils ronds velours orange terracotta. Prix sur demande.",
            'desc': (
                "Un salon d'architecte chaleureux et tendance aux formes arrondies ultra-confortables.\n\n"
                "Points forts :\n"
                "• 2 grands canapés aux courbes douces en tissu bouclé beige texturé avec coussins bicolores orange/noir.\n"
                "• 2 fauteuils individuels coque en velours orange terracotta très doux.\n"
                "• Assises profondes mousse haute densité pour un confort salon de luxe.\n"
                "• Prix sur demande : cliquez sur WhatsApp (+223 92 67 37 99) pour obtenir le tarif exact et les disponibilités."
            ) + footer,
            'specs': {'Composition': '2 canapés tissu bouclé beige + 2 fauteuils velours orange terracotta', 'Style': 'Contemporain / Design arrondi', 'Tarification': 'Prix sur demande (devis WhatsApp instantané)'},
            'imgs': [('fauteuil-salon-boucle-beige-orange-demande.webp', 'Fauteuil de salon moderne tissu bouclé beige et velours orange')],
        },
        {
            'slug': 'grand-salon-angle-en-u-modulable-beige-lin-meridienne',
            'sku': 'ONZ-FSAL-ANGU-DEM',
            'name': "Grand Salon d'Angle en U Modulable Tissu Beige Lin avec Méridienne & Coussins Terracotta (Prix sur demande)",
            'cat': m_fauteuil_imp,
            'brand': b_onizuka_lux,
            'price': 0,
            'short': "Grand canapé d'angle panoramique en U modulable en tissu texturé beige lin avec large méridienne détente et coussins décoratifs beige et terracotta. Prix sur demande.",
            'desc': (
                "Transformez votre grand séjour en un espace lounge digne des plus beaux hôtels avec ce grand salon "
                "d'angle panoramique en U aux proportions généreuses.\n\n"
                "Points forts :\n"
                "• Format panoramique en U avec large méridienne détente idéale pour toute la famille et les réceptions.\n"
                "• Tissu chiné beige lin doux, résistant et lumineux accompagné de coussins beige et terracotta.\n"
                "• Assises larges et profondes haute densité au confort exceptionnel.\n"
                "• Prix sur demande : contactez-nous directement sur WhatsApp (+223 92 67 37 99) pour le tarif et les dimensions."
            ) + footer,
            'specs': {'Configuration': "Grand salon d'angle panoramique en U avec méridienne", 'Revêtement': 'Tissu texturé beige lin haute qualité', 'Tarification': 'Prix sur demande (devis WhatsApp instantané)'},
            'imgs': [
                ('fauteuil-salon-angle-u-beige-1.webp', "Grand salon d'angle en U beige lin vue 1"),
                ('fauteuil-salon-angle-u-beige-2.webp', "Grand salon d'angle en U beige lin vue 2"),
            ],
        },
        {
            'slug': 'fauteuil-salon-7-places-complet-chesterfield-blanc-creme-or-sur-commande',
            'sku': 'ONZ-FCMD-CHESTBL-DEM',
            'name': 'Fauteuil de Salon 7 Places Complet Capitonnage Chesterfield Blanc Crème & Or + Table Basse (Sur commande)',
            'cat': m_fauteuil_cmd,
            'brand': b_onizuka_lux,
            'price': 0,
            'short': "Salon 7 places complet sur commande : grand canapé d'angle capitonné Chesterfield blanc crème, fauteuil 1 place et table basse capitonnée plateau verre noir, finitions et pieds or. Prix sur demande.",
            'desc': (
                "Réalisé sur commande avec finitions soignées : ce somptueux salon 7 places complet style Chesterfield "
                "blanc crème et or apporte un luxe royal à votre séjour.\n\n"
                "Points forts :\n"
                "• Ensemble complet 7 places : grand canapé d'angle capitonné + fauteuil 1 place + table basse capitonnée assortie avec plateau verre noir.\n"
                "• Capitonnage intégral avec boutons dorés, baguettes décoratives or et pieds métalliques dorés.\n"
                "• Personnalisable sur commande (dimensions et choix du coloris selon votre salon).\n"
                "• Prix sur demande : contactez notre équipe sur WhatsApp (+223 92 67 37 99) pour votre devis personnalisé."
            ) + footer,
            'specs': {'Capacité': '7 places complet + table basse assortie', 'Style': 'Chesterfield capitonné luxe blanc crème & or', 'Disponibilité': 'Sur commande (personnalisable)', 'Tarification': 'Prix sur demande'},
            'imgs': [('salon-7p-commande-chesterfield-blanc-or.webp', 'Salon 7 places complet Chesterfield blanc crème et or sur commande')],
        },
        {
            'slug': 'fauteuil-salon-7-places-complet-velours-beige-matelasse-or-sur-commande',
            'sku': 'ONZ-FCMD-VELBG-DEM',
            'name': 'Fauteuil de Salon 7 Places Complet Velours Beige Matelassé & Or + Table Basse Marbre & Pouf (Sur commande)',
            'cat': m_fauteuil_cmd,
            'brand': b_onizuka_lux,
            'price': 0,
            'short': "Salon 7 places complet sur commande en velours beige matelassé avec bordures dorées, table basse effet marbre assortie et grand pouf coffre matelassé. Prix sur demande.",
            'desc': (
                "Un ensemble de salon complet 7 places raffiné et lumineux réalisé sur commande en velours beige "
                "matelassé losange avec finitions dorées.\n\n"
                "Points forts :\n"
                "• Ensemble complet 7 places (3+2+1+1 ou modulable) + table basse plateau effet marbre + grand pouf coffre assorti.\n"
                "• Côtés matelassés losange, cadres métalliques dorés brillants et coussins décoratifs inclus.\n"
                "• Confection sur commande aux dimensions et coloris de votre choix.\n"
                "• Prix sur demande : écrivez-nous sur WhatsApp (+223 92 67 37 99) pour votre devis."
            ) + footer,
            'specs': {'Capacité': '7 places complet + table basse + pouf coffre', 'Revêtement': 'Velours beige matelassé & finitions or', 'Disponibilité': 'Sur commande (personnalisable)', 'Tarification': 'Prix sur demande'},
            'imgs': [('salon-7p-commande-velours-beige-or.webp', 'Salon 7 places complet velours beige matelassé et or sur commande')],
        },
        {
            'slug': 'fauteuil-salon-7-places-complet-velours-bleu-royal-cannele-or-sur-commande',
            'sku': 'ONZ-FCMD-VELBL-DEM',
            'name': 'Fauteuil de Salon 7 Places Complet Velours Bleu Royal Cannelé & Or + Table Basse Ronde (Sur commande)',
            'cat': m_fauteuil_cmd,
            'brand': b_onizuka_lux,
            'price': 0,
            'short': "Salon 7 places complet sur commande en velours bleu royal cannelé avec courbes dorées, coussins ruban or et table basse ronde assortie plateau verre noir. Prix sur demande.",
            'desc': (
                "Faites sensation dans votre salon avec cet ensemble complet 7 places sur commande en velours bleu royal "
                "cannelé sublimé par des moulures dorées courbes.\n\n"
                "Points forts :\n"
                "• Salon complet 7 places + table basse ronde cannelée assortie avec plateau verre noir et socle doré.\n"
                "• Velours bleu royal ultra-doux, coutures cannelées verticales et coussins décoratifs à bande or.\n"
                "• Réalisation sur commande avec choix de teintes possible.\n"
                "• Prix sur demande : cliquez sur WhatsApp (+223 92 67 37 99) pour obtenir votre devis rapide."
            ) + footer,
            'specs': {'Capacité': '7 places complet + table basse ronde assortie', 'Revêtement': 'Velours bleu royal cannelé & finitions or', 'Disponibilité': 'Sur commande (personnalisable)', 'Tarification': 'Prix sur demande'},
            'imgs': [('salon-7p-commande-velours-bleu-or.webp', 'Salon 7 places complet velours bleu royal cannelé et or sur commande')],
        },
        {
            'slug': 'fauteuil-salon-7-places-complet-velours-gris-perle-cannele-or-sur-commande',
            'sku': 'ONZ-FCMD-VELGR-DEM',
            'name': 'Fauteuil de Salon 7 Places Complet Velours Gris Perle Cannelé & Or + Table Basse Marbre Noir (Sur commande)',
            'cat': m_fauteuil_cmd,
            'brand': b_onizuka_lux,
            'price': 0,
            'short': "Salon 7 places complet sur commande en velours gris perle cannelé avec finitions dorées, coussins gris et noirs à bande or et table basse carrée marbre noir. Prix sur demande.",
            'desc': (
                "Moderne, chic et intemporel : cet ensemble salon 7 places complet sur commande en velours gris perle "
                "cannelé marie élégance contemporaine et finitions dorées.\n\n"
                "Points forts :\n"
                "• Salon complet 7 places + table basse carrée cannelée assortie avec plateau effet marbre noir.\n"
                "• Velours gris perle haute qualité, inserts métalliques dorés et coussins assortis inclus.\n"
                "• Fabrication sur commande avec personnalisation possible.\n"
                "• Prix sur demande : contactez-nous sur WhatsApp (+223 92 67 37 99) pour le tarif."
            ) + footer,
            'specs': {'Capacité': '7 places complet + table basse carrée marbre noir', 'Revêtement': 'Velours gris perle cannelé & finitions or', 'Disponibilité': 'Sur commande (personnalisable)', 'Tarification': 'Prix sur demande'},
            'imgs': [('salon-7p-commande-velours-gris-or.webp', 'Salon 7 places complet velours gris perle cannelé et or sur commande')],
        },
    ]

    created_count = 0
    for item in items:
        defaults = {
            'sku': item['sku'],
            'name': item['name'],
            'category': item['cat'],
            'brand': item['brand'],
            'price': item['price'],
            'sale_price': None,
            'short_description': item['short'],
            'description': item['desc'],
            'specifications': item['specs'],
            'stock': 10,
            'track_stock': True,
            'is_active': True,
            'is_featured': True,
            'is_new': True,
        }
        if item.get('video'):
            defaults['video_file'] = item['video']

        product, created = Product.objects.update_or_create(
            slug=item['slug'],
            defaults=defaults,
        )
        if created:
            created_count += 1

        product.images.all().delete()
        for idx, (fn, alt) in enumerate(item['imgs']):
            ProductImage.objects.create(
                product=product,
                image=f'products/{fn}',
                alt_text=alt,
                is_primary=(idx == 0),
                order=idx,
            )

        tag = 'CRÉÉ' if created else 'MAJ'
        price_lbl = f'{product.price} FCFA' if product.price > 0 else 'Sur demande'
        vid_lbl = ' + VIDÉO' if item.get('video') else ''
        print(f'[{tag}] {product.name} ({price_lbl}){vid_lbl}')

    print(f'=== LOT 40 TERMINÉ : {len(items)} produits traités ({created_count} créés) | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
