import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'fauteuil-salon-complet-7-places-velours-gris-anthracite-cotele-pieds-or-575k',
        'sku': 'ONZ-SAL-7PGROR-575K',
        'name': "Fauteuil Salon Complet 7 Places Velours Gris Anthracite Côtelé & Pieds Or",
        'price': 575000,
        'short_description': (
            "Salon complet 7 places (3+2+1+1) en velours gris anthracite à finition côtelée verticale, "
            "orné de détails dorés sur les accoudoirs et de pieds métalliques dorés avec coussins assortis."
        ),
        'description': (
            "Apportez une touche moderne et chic à votre salon avec cet ensemble complet 7 places en velours "
            "gris anthracite rehaussé de finitions dorées élégantes.\n\n"
            "Points forts :\n"
            "• Configuration familiale 7 places (3+2+1+1) : 1 canapé 3 places, 1 canapé 2 places et 2 fauteuils individuels 1 place.\n"
            "• Revêtement velours gris anthracite doux et résistant avec coutures verticales côtelées sur les dossiers et les accoudoirs.\n"
            "• Liserés décoratifs dorés sur la façade des accoudoirs et pieds métalliques dorés surélevés pour un style contemporain raffiné.\n"
            "• Assises profondes et moelleuses livrées avec coussins d'accompagnement assortis.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '7 places complètes (3 + 2 + 1 + 1)',
            'Composition': '1 canapé 3 places + 1 canapé 2 places + 2 fauteuils 1 place + coussins assortis',
            'Revêtement': 'Velours gris anthracite finition côtelée verticale',
            'Finitions': 'Inserts dorés sur accoudoirs & pieds métalliques dorés',
            'Style': 'Moderne Chic',
        },
        'img': ('fauteuil-salon-7-places-velours-gris-anthracite-pieds-or-575k.webp', "Fauteuil salon complet 7 places velours gris anthracite côtelé pieds or"),
    },
    {
        'slug': 'fauteuil-salon-complet-8-places-velours-gris-fonce-cotele-finitions-or-650k',
        'sku': 'ONZ-SAL-8PGRFC-650K',
        'name': "Fauteuil Salon Complet 8 Places Velours Gris Foncé Côtelé & Finitions Or",
        'price': 650000,
        'short_description': (
            "Grand salon complet 8 places (3+3+1+1) en velours gris foncé texturé à larges côtes verticales, "
            "liserés dorés sur les accoudoirs, pieds métal doré et coussins coordonnés."
        ),
        'description': (
            "Habillez un grand séjour avec prestige grâce à cet ensemble salon complet 8 places en velours "
            "gris foncé côtelé aux finitions métalliques dorées.\n\n"
            "Points forts :\n"
            "• Grande capacité 8 places (3+3+1+1) : 2 grands canapés 3 places + 2 fauteuils individuels 1 place.\n"
            "• Revêtement velours texturé gris foncé au relief côtelé généreux et très confortable.\n"
            "• Barres décoratives dorées intégrées sur les accoudoirs et piètement métal doré brillant.\n"
            "• Assises profondes à mousse haute densité livrées avec leurs coussins assortis.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '8 places complètes (3 + 3 + 1 + 1)',
            'Composition': '2 canapés 3 places + 2 fauteuils 1 place + coussins assortis',
            'Revêtement': 'Velours texturé gris foncé côtelé',
            'Finitions': 'Liserés dorés sur accoudoirs & pieds métal doré',
            'Style': 'Contemporain Luxe',
        },
        'img': ('fauteuil-salon-8-places-velours-gris-fonce-cotele-or-650k.webp', "Fauteuil salon complet 8 places velours gris foncé côtelé finitions or"),
    },
    {
        'slug': 'fauteuil-salon-complet-7-places-velours-marron-chocolat-pieds-or-525k',
        'sku': 'ONZ-SAL-7PMARC-525K',
        'name': "Fauteuil Salon Complet 7 Places Velours Marron Chocolat & Pieds Or",
        'price': 525000,
        'short_description': (
            "Salon complet 7 places (3+2+1+1) en velours doux marron chocolat aux lignes cubiques modernes, "
            "assises quadrillées, dossiers à coutures verticales et pieds métalliques dorés."
        ),
        'description': (
            "Profitez d'un salon chaleureux, moderne et facile à entretenir avec cet ensemble complet 7 places "
            "en velours marron chocolat sur pieds dorés.\n\n"
            "Points forts :\n"
            "• Ensemble 7 places (3+2+1+1) : 1 canapé 3 places, 1 canapé 2 places et 2 fauteuils individuels.\n"
            "• Velours doux coloris marron chocolat intense, résistant au quotidien et peu salissant.\n"
            "• Design contemporain aux accoudoirs carrés structurés, assises capitonnées en carrés et dossiers lignés.\n"
            "• Pieds métalliques dorés robustes et coussins assortis inclus.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '7 places complètes (3 + 2 + 1 + 1)',
            'Composition': '1 canapé 3 places + 1 canapé 2 places + 2 fauteuils 1 place + coussins',
            'Revêtement': 'Velours doux Marron Chocolat',
            'Finitions': 'Assises quadrillées & pieds métalliques dorés',
            'Style': 'Moderne Cubique',
        },
        'img': ('fauteuil-salon-7-places-velours-marron-chocolat-pieds-or-525k.webp', "Fauteuil salon complet 7 places velours marron chocolat pieds or"),
    },
    {
        'slug': 'fauteuil-salon-complet-7-places-chesterfield-bicolore-chocolat-creme-or-600k',
        'sku': 'ONZ-SAL-7PCHBC-600K',
        'name': "Fauteuil Salon Complet 7 Places Chesterfield Bicolore Chocolat & Crème Finitions Or",
        'price': 600000,
        'short_description': (
            "Salon prestige 7 places style Chesterfield capitonné bicolore marron chocolat et blanc crème, "
            "sublimé par des bordures métalliques dorées incurvées et des pieds dorés."
        ),
        'description': (
            "Offrez un cachet royal et intemporel à votre intérieur avec ce salon complet 7 places style "
            "Chesterfield bicolore chocolat et crème aux bordures dorées.\n\n"
            "Points forts :\n"
            "• Ensemble 7 places harmonieux : 1 canapé 3 places blanc crème + 1 canapé 2 places chocolat + 2 fauteuils cabriolet coordonnés (1 crème, 1 chocolat).\n"
            "• Capitonné losange profond façon Chesterfield sur les dossiers, les accoudoirs et les façades.\n"
            "• Liserés métalliques dorés incurvés épousant la silhouette des accoudoirs jusqu'aux pieds dorés.\n"
            "• Revêtement velours luxueux au toucher soyeux et au fort impact visuel.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '7 places complètes (3 + 2 + 1 + 1)',
            'Composition': '1 canapé 3 places crème + 1 canapé 2 places chocolat + 2 fauteuils cabriolet (crème & chocolat)',
            'Revêtement': 'Velours capitonné Chesterfield bicolore Chocolat & Crème',
            'Finitions': 'Bordures métalliques dorées incurvées & pieds or',
            'Style': 'Chesterfield Luxe Bicolore',
        },
        'img': ('fauteuil-salon-7-places-chesterfield-bicolore-chocolat-creme-or-600k.webp', "Fauteuil salon complet 7 places Chesterfield bicolore chocolat crème finitions or"),
    },
    {
        'slug': 'grand-fauteuil-salon-complet-12-places-tissu-taupe-moderne-pieds-or-750k',
        'sku': 'ONZ-SAL-12PTAU-750K',
        'name': "Grand Fauteuil Salon Complet 12 Places Tissu Taupe Moderne & Pieds Or",
        'price': 750000,
        'short_description': (
            "Très grand salon familial 12 places en tissu tissé taupe moderne et chaleureux, "
            "assises profondes ultra-confortables, coussins assortis et pieds métalliques dorés."
        ),
        'description': (
            "Conçu spécialement pour les grands séjours et les réceptions familiales, ce très grand salon "
            "complet 12 places en tissu taupe allie générosité, confort et sobriété élégante.\n\n"
            "Points forts :\n"
            "• Capacité exceptionnelle de 12 places permettant d'accueillir confortablement toute la famille et vos invités.\n"
            "• Revêtement tissu tissé taupe chiné hautement résistant, respirant et agréable au toucher.\n"
            "• Assises profondes à mousse haute résilience, dossiers ergonomiques et larges accoudoirs.\n"
            "• Coussins d'appoint assortis inclus et pieds dorés modernes pour une finition soignée.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '12 places complètes (Grand Salon Familial)',
            'Revêtement': 'Tissu tissé chiné coloris Taupe Moderne',
            'Confort': 'Assises profondes mousse haute résilience + coussins assortis',
            'Finitions': 'Pieds métalliques dorés',
            'Usage': 'Grand salon, séjour familial, salle de réception',
        },
        'img': ('fauteuil-salon-12-places-tissu-taupe-moderne-pieds-or-750k.webp', "Grand fauteuil salon complet 12 places tissu taupe moderne pieds or"),
    },
]


def run():
    meubles, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles', 'order': 2, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='fauteuil-importe',
        defaults={'name': 'Fauteuil Importé', 'parent': meubles, 'order': 9, 'is_active': True},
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
                'stock': 5,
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
