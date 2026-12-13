import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'console-entree-luxe-blanche-laquee-2-tiroirs-pieds-or-miroir-rond-230k',
        'sku': 'ONZ-CNS-BLCMIR-230K',
        'name': "Console d'Entrée Luxe Blanche Laquée 2 Tiroirs & Piètement Or avec Grand Miroir Rond Design",
        'price': 230000,
        'short_description': (
            "Ensemble console d'entrée contemporaine blanc laqué brillant à 2 tiroirs et structure acier doré, "
            "livrée avec son grand miroir rond architectural à double barre verticale dorée."
        ),
        'description': (
            "Sublimez votre entrée, couloir ou salon avec cette console d'entrée contemporaine blanc laqué "
            "et or accompagnée de son grand miroir rond design assorti.\n\n"
            "Points forts :\n"
            "• Console blanc laqué brillant aux lignes épurées avec 2 tiroirs spacieux pour ranger clés, papiers et accessoires du quotidien.\n"
            "• Liseré métallique doré sous le plateau et piètement sculptural en acier doré haute stabilité.\n"
            "• Grand miroir mural rond assorti agrémenté de deux barres verticales dorées et d'un insert blanc moderne.\n"
            "• Finition haut de gamme, lumineuse et facile à nettoyer.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': "Console 2 tiroirs + Grand miroir mural rond assorti",
            'Finition': 'Blanc laqué brillant & acier doré',
            'Rangements': '2 tiroirs intégrés discrets',
            'Miroir': 'Rond design avec double barre verticale dorée',
            'Usage': "Entrée, salon, séjour, couloir, hall d'accueil",
        },
        'img': ('console-entree-blanche-2tiroirs-or-miroir-rond-230k.webp', "Console d'entrée blanche laquée 2 tiroirs pieds or avec grand miroir rond"),
    },
    {
        'slug': 'console-miroir-murale-prestige-pied-hexagonal-bronze-or-rose-190k',
        'sku': 'ONZ-CNS-BRZMOS-190K',
        'name': "Console Miroir Murale Prestige 1 Tiroir & Pied Hexagonal Pailleté Bronze Or Rose avec Grand Miroir Cadre Mosaïque",
        'price': 190000,
        'short_description': (
            "Ensemble console miroir prestige finition bronze / or rose à 1 tiroir et pied hexagonal pailleté, "
            "assorti à son grand miroir rectangulaire à cadre mosaïque miroir."
        ),
        'description': (
            "Apportez une touche de raffinement et de brillance à votre entrée, salon ou chambre avec cet "
            "ensemble console miroir prestige en finition bronze / or rose.\n\n"
            "Points forts :\n"
            "• Console habillée de verre miroir teinté bronze / or rose avec façade à motif brique miroir.\n"
            "• Tiroir central discret avec poignée cristal pour ranger clés, bijoux ou petits accessoires.\n"
            "• Pied central hexagonal au revêtement pailleté scintillant qui crée un véritable effet bijou.\n"
            "• Grand miroir mural rectangulaire assorti doté d'un large cadre mosaïque miroir lumineux.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': "Console miroir 1 tiroir + Grand miroir rectangulaire assorti",
            'Finition': 'Verre miroir teinté Bronze / Or Rose & paillettes scintillantes',
            'Rangements': '1 tiroir central avec bouton cristal',
            'Piètement': 'Colonne hexagonale pailletée',
            'Cadre miroir': 'Mosaïque miroir relief bronze / or rose',
        },
        'img': ('console-miroir-murale-bronze-mosaique-190k.webp', "Console miroir murale prestige bronze or rose pied hexagonal avec grand miroir mosaïque"),
    },
    {
        'slug': 'console-miroir-murale-prestige-pied-hexagonal-argent-chrome-190k',
        'sku': 'ONZ-CNS-ARGRAY-190K',
        'name': "Console Miroir Murale Prestige 1 Tiroir & Pied Hexagonal Pailleté Argent Chrome avec Grand Miroir Cadre Rayé",
        'price': 190000,
        'short_description': (
            "Ensemble console miroir prestige finition argent / chrome à 1 tiroir et pied hexagonal pailleté diamant, "
            "livré avec son grand miroir rectangulaire à cadre rayé lumineux."
        ),
        'description': (
            "Illuminez votre intérieur avec cet ensemble console miroir prestige finition argent / chrome, "
            "alliant design contemporain et reflets cristallins.\n\n"
            "Points forts :\n"
            "• Console en verre miroir argenté brillant avec côtés à relief briquettes miroir.\n"
            "• Tiroir central intégré avec poignée cristal pour garder votre entrée parfaitement ordonnée.\n"
            "• Pied central hexagonal serti d'un revêtement pailleté argent effet diamant.\n"
            "• Grand miroir mural rectangulaire assorti au cadre à fines baguettes miroir horizontales.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': "Console miroir 1 tiroir + Grand miroir rectangulaire assorti",
            'Finition': 'Verre miroir Argent / Chrome & paillettes effet diamant',
            'Rangements': '1 tiroir central avec bouton cristal',
            'Piètement': 'Colonne hexagonale pailletée argent',
            'Cadre miroir': 'Baguettes miroir horizontales argentées',
        },
        'img': ('console-miroir-murale-argent-raye-190k.webp', "Console miroir murale prestige argent chrome pied hexagonal avec grand miroir rayé"),
    },
    {
        'slug': 'console-entree-plateau-blanc-marbre-fleurs-or-miroir-goutte-155k',
        'sku': 'ONZ-CNS-FLRGTE-155K',
        'name': "Console d'Entrée Design Plateau Blanc Effet Marbre & Piètement Doré Fleurs Plissées avec Miroir Goutte Feuilles Or",
        'price': 155000,
        'short_description': (
            "Ensemble console d'entrée artistique plateau blanc effet marbre et piètement en U doré orné de rosaces "
            "plissées blanches et or, livré avec son miroir mural goutte assorti."
        ),
        'description': (
            "Faites forte impression dès l'entrée avec cet ensemble console et miroir au style floral chic "
            "mariant blanc lumineux et métal doré.\n\n"
            "Points forts :\n"
            "• Plateau rectangulaire blanc effet marbre élégant, résistant et facile d'entretien.\n"
            "• Piètement sculptural en métal doré posé sur socle stable, décoré de 5 rosaces plissées dorées et blanches.\n"
            "• Miroir mural assorti en forme de goutte cerclé de métal doré avec feuilles métalliques et rosaces coordonnées.\n"
            "• Pièce décorative forte idéale pour une entrée, un séjour ou un couloir de prestige.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': "Console plateau blanc + Miroir mural forme goutte assorti",
            'Finition': 'Plateau blanc effet marbre & métal doré',
            'Décoration': 'Rosaces plissées blanches et or + feuilles dorées en relief',
            'Socle': 'Base rectangulaire stable finition or brossé',
            'Usage': "Entrée, salon, couloir, espace d'accueil",
        },
        'img': ('console-marbre-blanc-fleurs-or-miroir-goutte-155k.webp', "Console d'entrée plateau blanc marbre fleurs dorées avec miroir goutte feuilles or"),
    },
    {
        'slug': 'console-entree-3-niveaux-verre-noir-or-double-miroir-goutte-155k',
        'sku': 'ONZ-CNS-3NIVDM-155K',
        'name': "Console d'Entrée 3 Niveaux Verre Noir & Structure Métal Doré avec Double Miroir Goutte Fleurs & Feuilles Or",
        'price': 155000,
        'short_description': (
            "Ensemble console d'entrée pratique à 3 étagères en verre noir et châssis métal doré géométrique, "
            "accompagnée de son double miroir goutte orné de fleurs blanches et feuilles dorées."
        ),
        'description': (
            "Alliez élégance moderne et rangement fonctionnel avec cette console 3 niveaux noir et or "
            "accompagnée de son spectaculaire double miroir goutte mural.\n\n"
            "Points forts :\n"
            "• Console à 3 plateaux en verre trempé noir brillant offrant un grand espace pour décorations, cadres ou paniers.\n"
            "• Structure fine en métal doré aux motifs géométriques latéraux raffinés.\n"
            "• Double miroir mural en forme de gouttes jumelées, encadré d'or et sublimé par une fleur blanche 3D et un feuillage doré et noir.\n"
            "• Ensemble complet au contraste noir et or très tendance.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': "Console 3 niveaux + Double miroir mural forme goutte",
            'Plateaux': '3 niveaux en verre noir brillant',
            'Structure': 'Métal doré avec motifs géométriques latéraux',
            'Miroir': 'Double goutte cadre doré avec fleur blanche et feuilles métalliques',
            'Usage': "Entrée, salon, salle à manger, bureau ou réception",
        },
        'img': ('console-3-niveaux-verre-noir-or-double-miroir-155k.webp', "Console 3 niveaux verre noir et or avec double miroir goutte fleurs et feuilles dorées"),
    },
    {
        'slug': 'console-entree-anneau-or-grande-fleur-lotus-3d-miroir-rond-170k',
        'sku': 'ONZ-CNS-FLRLOT-170K',
        'name': "Console d'Entrée Sculpturale Plateau Marbre Blanc & Anneau Doré Grande Fleur 3D avec Miroir Rond Pétales Or",
        'price': 170000,
        'short_description': (
            "Ensemble console d'entrée artistique plateau marbre blanc et piètement anneau doré garni d'une grande "
            "fleur sculptée 3D blanc et or, avec son miroir rond couronne pétales dorés et blancs."
        ),
        'description': (
            "Sublimez votre hall d'entrée ou salon avec cet ensemble console et miroir au design floral sculptural "
            "alliant marbre blanc, métal doré champagne et pétales blancs perlés.\n\n"
            "Points forts :\n"
            "• Plateau rectangulaire blanc effet marbre (livré avec film de protection d'usine à retirer lors de l'installation).\n"
            "• Piètement circulaire doré sur socle rectangulaire stable, magnifié par une grande fleur sculptée en relief 3D blanc et or.\n"
            "• Miroir mural rond assorti encadré d'une couronne de pétales métalliques dorés et blancs ajourés.\n"
            "• Pièce maîtresse lumineuse et originale pour personnaliser votre décoration intérieure.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Composition': "Console anneau fleur 3D + Miroir mural rond couronne assorti",
            'Finition': 'Plateau blanc effet marbre, métal or champagne & fleur blanc/or',
            'Piètement': 'Anneau métallique doré sur base rectangulaire stable',
            'Miroir': 'Rond encadré de pétales métalliques dorés et blancs en relief',
            'Usage': "Entrée, salon, séjour, couloir, hall d'accueil",
        },
        'img': ('console-anneau-or-fleur-lotus-miroir-rond-170k.webp', "Console d'entrée anneau doré grande fleur 3D blanc or avec miroir rond pétales"),
    },
]


def run():
    meubles, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles', 'order': 2, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='buffets-commodes',
        defaults={'name': 'Commode, Buffet & Console', 'parent': meubles, 'order': 7, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='onizuka-luxury-home',
        defaults={'name': 'Onizuka Luxury Home'},
    )

    for data in PRODUCTS:
        product, created = Product.objects.update_or_create(
            slug=data['slug'],
            defaults={
                'sku': data['sku'],
                'name': data['name'],
                'category': cat,
                'brand': brand,
                'price': data['price'],
                'sale_price': None,
                'short_description': data['short_description'],
                'description': data['description'],
                'specifications': data['specifications'],
                'stock': 8,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            },
        )
        fn, alt = data['img']
        product.images.all().delete()
        ProductImage.objects.create(
            product=product,
            image=f'products/{fn}',
            alt_text=alt,
            is_primary=True,
            order=0,
        )
        tag = 'CRÉÉ' if created else 'MAJ'
        print(f'[{tag}] {product.name} ({product.price} FCFA)')

    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
