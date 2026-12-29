import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'pack-toilette-salle-de-bain-complet-blanc-ceramique-85k',
        'sku': 'ONZ-SAN-PACKCOMP-85K',
        'name': "Pack Toilette Complet Blanc Céramique (WC + Lavabo Colonne + Miroir + Douche & Accessoires)",
        'price': 85000,
        'cat_slug': 'sanitaire-chauffe-eau',
        'brand_slug': 'onizuka-home',
        'brand_name': 'Onizuka Home',
        'short_description': (
            "Ensemble sanitaire complet prêt à poser en céramique blanche : WC complet avec réservoir, "
            "lavabo sur colonne, miroir mural, colonne de douche chromée, robinetterie et accessoires."
        ),
        'description': (
            "Équipez intégralement votre salle de bain ou vos toilettes à prix imbattable avec ce pack "
            "sanitaire complet en céramique blanche émaillée haute résistance.\n\n"
            "Points forts :\n"
            "• Cuvette WC complète en céramique blanche brillante avec réservoir, mécanisme de chasse et abattant.\n"
            "• Lavabo élégant sur colonne assortie avec robinet mitigeur.\n"
            "• Miroir mural rectangulaire inclus.\n"
            "• Colonne de douche chromée avec pommeau + kit complet d'accessoires (porte-serviettes, patères, robinetterie et raccords).\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': 'WC complet + Lavabo sur colonne + Miroir + Colonne de douche + Kit accessoires & robinetterie',
            'Matériau': 'Céramique sanitaire blanche émaillée haute brillance',
            'Douche': 'Colonne tubulaire finition chromée avec pommeau',
            'Usage': 'Salle de bain, toilettes maison, appartement, bureau, chantier neuf ou rénovation',
        },
        'images': [
            ('pack-toilette-salle-de-bain-complet-blanc-ceramique-85k.webp', "Pack toilette complet blanc céramique WC lavabo colonne miroir douche et accessoires"),
        ],
    },
    {
        'slug': 'lustre-plafonnier-ventilateur-led-multicolore-pales-retractables-110k',
        'sku': 'ONZ-DEC-LUSTVMUL-110K',
        'name': "Lustre Ventilateur Plafonnier LED Multicolore à Pales Rétractables (Or / Noir)",
        'price': 110000,
        'cat_slug': 'materiel-decoratif',
        'brand_slug': 'onizuka-luxury-home',
        'brand_name': 'Onizuka Luxury Home',
        'short_description': (
            "Lustre ventilateur 2-en-1 moderne à éclairage LED multicolore, tambour métallique ajouré géométrique "
            "(finition Or ou Noir) et pales transparentes rétractables invisibles à l'arrêt."
        ),
        'description': (
            "Alliez fraîcheur silencieuse et éclairage d'ambiance spectaculaire avec ce lustre ventilateur "
            "LED multicolore au design géométrique ajouré, disponible en finition Or ou Noir.\n\n"
            "Points forts :\n"
            "• Fonction 2-en-1 : lustre design LED multicolore + ventilateur de plafond silencieux intégré.\n"
            "• Pales transparentes rétractables qui se déploient automatiquement en marche et se replient discrètement à l'arrêt.\n"
            "• Éclairage LED multicolore réglable pour adapter l'atmosphère de votre salon ou chambre selon vos envies.\n"
            "• Tambour ajouré contemporain disponible en deux coloris chic : Doré brillant ou Noir mat.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Plafonnier avec Ventilateur Rétractable',
            'Éclairage': 'LED Multicolore à intensité / teintes variables',
            'Pales': 'Transparentes rétractables (invisibles à l\'arrêt)',
            'Coloris disponibles': 'Or brillant / Noir mat',
            'Usage': 'Salon, chambre, salle à manger, bureau',
        },
        'images': [
            ('lustre-ventilo-multicolore-ajoure-or-110k.webp', "Lustre ventilateur LED multicolore tambour ajouré finition Or"),
            ('lustre-ventilo-multicolore-ajoure-noir-110k.webp', "Lustre ventilateur LED multicolore tambour ajouré finition Noir"),
        ],
    },
    {
        'slug': 'lustre-suspendu-led-anneau-infini-4-boules-cristal-85k',
        'sku': 'ONZ-DEC-LUSTINF4-85K',
        'name': "Lustre Suspendu LED Design Anneau Infini & 4 Boules Cristal (Noir / Or)",
        'price': 85000,
        'cat_slug': 'materiel-decoratif',
        'brand_slug': 'onizuka-luxury-home',
        'brand_name': 'Onizuka Luxury Home',
        'short_description': (
            "Lustre suspendu contemporain à double anneau lumineux croisé et 4 globes cristal scintillants, "
            "avec plafonnier LED intégré. Disponible en finition Noir ou Or."
        ),
        'description': (
            "Sublimez votre salon ou salle à manger avec ce lustre suspendu LED au design sculptural "
            "alliant anneau infini lumineux et 4 boules de cristal étincelantes.\n\n"
            "Points forts :\n"
            "• Double anneau croisé façon infini serti de bandeaux lumineux LED scintillants.\n"
            "• 4 suspensions boules en verre cristal texturé diffusant une lumière chaleureuse et raffinée.\n"
            "• Rosace de plafond ronde rétroéclairée par un anneau LED assorti.\n"
            "• Disponible en deux finitions élégantes : Noir mat moderne ou Or champagne lumineux.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Suspendu LED Moderne',
            'Composition': 'Plafonnier LED + Double anneau infini + 4 boules cristal',
            'Coloris disponibles': 'Noir mat / Or champagne',
            'Usage': 'Salon, salle à manger, hall d\'entrée, chambre parentale',
        },
        'images': [
            ('lustre-suspendu-led-anneau-infini-4-boules-cristal-85k.webp', "Lustre suspendu LED anneau infini 4 boules cristal Noir et Or"),
        ],
    },
    {
        'slug': 'lustre-ventilateur-prestige-cristal-tubes-or-pales-retractables-125k',
        'sku': 'ONZ-DEC-LUSTVCRI-125K',
        'name': "Lustre Ventilateur Prestige Cristal & Tubes Or / Noir & Or à Pales Rétractables",
        'price': 125000,
        'cat_slug': 'materiel-decoratif',
        'brand_slug': 'onizuka-luxury-home',
        'brand_name': 'Onizuka Luxury Home',
        'short_description': (
            "Grand lustre ventilateur haut de gamme à pampilles de cristal taillé en cascade, couronne de tubes "
            "métalliques (Tout Or ou Noir & Or) et pales de ventilateur transparentes rétractables."
        ),
        'description': (
            "Apportez un luxe palace et une brise rafraîchissante à votre séjour avec ce lustre ventilateur "
            "prestige en cristal taillé et tubes métalliques dorés.\n\n"
            "Points forts :\n"
            "• Double fonction 2-en-1 : majestueux lustre en cristal + ventilateur de plafond discret à pales transparentes rétractables.\n"
            "• Cascade multi-niveaux de prismes en cristal clair captant et multipliant l'éclat lumineux.\n"
            "• Couronne décorative en tubes métalliques biseautés disponible en finition Tout Or ou bicolore Noir & Or.\n"
            "• Moteur silencieux idéal pour les grands salons, suites parentales et salles de réception.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Cristal Prestige avec Ventilateur Rétractable',
            'Matériaux': 'Cristal taillé en cascade & tubes métalliques dorés',
            'Pales': 'Transparentes rétractables invisibles à l\'arrêt',
            'Finitions disponibles': 'Tout Or / Noir & Or',
            'Usage': 'Grand salon, suite parentale, salle à manger, réception',
        },
        'images': [
            ('lustre-ventilo-cristal-tubes-or-ouvert-125k-3.webp', "Lustre ventilateur prestige cristal tubes or pales déployées"),
            ('lustre-ventilo-cristal-tubes-noir-or-125k-2.webp', "Lustre ventilateur prestige cristal tubes noir et or"),
            ('lustre-ventilo-cristal-tubes-or-125k-1.webp', "Lustre ventilateur prestige cristal tubes or pales repliées"),
        ],
    },
    {
        'slug': 'lustre-suspendu-rond-cascade-cristal-givre-cerclage-or-75k',
        'sku': 'ONZ-DEC-LUSTCRIG-75K',
        'name': "Lustre Suspendu Rond Prestige Cascade Cristal Givré & Cerclage Or",
        'price': 75000,
        'cat_slug': 'materiel-decoratif',
        'brand_slug': 'onizuka-luxury-home',
        'brand_name': 'Onizuka Luxury Home',
        'short_description': (
            "Lustre suspendu circulaire luxueux à couronne dorée ajourée et cascade dense de lames de cristal "
            "givré translucide sur câbles de suspension fins."
        ),
        'description': (
            "Créez un point focal éblouissant au cœur de votre salon avec ce lustre rond en cascade de "
            "cristal givré serti d'un cerclage métallique doré.\n\n"
            "Points forts :\n"
            "• Large couronne circulaire dorée à découpe artistique élégante.\n"
            "• Cascade dense de prismes et lames de cristal givré offrant une diffusion lumineuse somptueuse et scintillante.\n"
            "• Suspension par fins câbles métalliques réglables en hauteur pour s'adapter à tous les plafonds.\n"
            "• Finition prestige idéale pour salon moderne, salle à manger ou hall d'entrée.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Suspendu Rond Cristal',
            'Matériaux': 'Cerclage métal doré & lames de cristal givré translucide',
            'Suspension': 'Câbles fins réglables avec rosace dorée',
            'Usage': 'Salon, salle à manger, hall, chambre prestige',
        },
        'images': [
            ('lustre-rond-cascade-cristal-givre-cerclage-or-75k.webp', "Lustre suspendu rond cascade cristal givré cerclage or"),
        ],
    },
    {
        'slug': 'lustre-suspendu-led-ruban-ondule-or-4-boules-cristal-80k',
        'sku': 'ONZ-DEC-LUSTRUB4-80K',
        'name': "Lustre Suspendu LED Ruban Ondulé Or & 4 Boules Cristal Scintillantes",
        'price': 80000,
        'cat_slug': 'materiel-decoratif',
        'brand_slug': 'onizuka-luxury-home',
        'brand_name': 'Onizuka Luxury Home',
        'short_description': (
            "Lustre suspendu artistique à ruban LED ondulé doré entourant 4 boules de cristal scintillantes "
            "suspendues sur câbles fins."
        ),
        'description': (
            "Apportez une touche artistique et ultra-moderne à votre plafond avec ce lustre suspendu LED "
            "au ruban doré ondulé enveloppant 4 boules cristal lumineuses.\n\n"
            "Points forts :\n"
            "• Ruban sculptural ondulé en métal doré brillant avec diffuseur LED continu haute luminosité.\n"
            "• 4 globes centraux en cristal pailleté créant un rendu féerique et chaleureux.\n"
            "• Suspension multi-câbles aérienne depuis une rosace ronde dorée et noire.\n"
            "• Idéal pour sublimer un salon contemporain, une salle à manger ou une chambre.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Suspendu LED Design Ondulé',
            'Composition': 'Ruban LED doré ondulé + 4 boules cristal scintillantes',
            'Finition': 'Or miroir, diffuseur blanc LED & cristal brillant',
            'Usage': 'Salon, salle à manger, chambre, réception',
        },
        'images': [
            ('lustre-suspendu-led-ruban-or-4-boules-cristal-80k.webp', "Lustre suspendu LED ruban ondulé or et 4 boules cristal scintillantes"),
        ],
    },
]


def run():
    meubles, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles', 'order': 2, 'is_active': True},
    )
    deco_cat, _ = Category.objects.get_or_create(
        slug='materiel-decoratif',
        defaults={'name': 'Matériel Décoratif', 'parent': meubles, 'order': 13, 'is_active': True},
    )
    san_cat, _ = Category.objects.get_or_create(
        slug='sanitaire-chauffe-eau',
        defaults={'name': 'Sanitaire & Douches', 'order': 6, 'is_active': True},
    )
    cats = {
        'materiel-decoratif': deco_cat,
        'sanitaire-chauffe-eau': san_cat,
    }

    for data in PRODUCTS:
        brand, _ = Brand.objects.get_or_create(
            slug=data['brand_slug'],
            defaults={'name': data['brand_name']},
        )
        product, created = Product.objects.update_or_create(
            slug=data['slug'],
            defaults={
                'sku': data['sku'],
                'name': data['name'],
                'category': cats[data['cat_slug']],
                'brand': brand,
                'price': data['price'],
                'sale_price': None,
                'short_description': data['short_description'],
                'description': data['description'],
                'specifications': data['specifications'],
                'stock': 10,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            },
        )
        product.images.all().delete()
        for idx, (fn, alt) in enumerate(data['images']):
            ProductImage.objects.create(
                product=product,
                image=f'products/{fn}',
                alt_text=alt,
                is_primary=(idx == 0),
                order=idx,
            )
        tag = 'CRÉÉ' if created else 'MAJ'
        print(f'[{tag}] {product.name} ({product.price} FCFA)')

    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
