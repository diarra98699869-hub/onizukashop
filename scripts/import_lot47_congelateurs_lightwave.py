import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def run():
    electro, _ = Category.objects.get_or_create(
        slug='electromenager-cuisine',
        defaults={'name': 'Électroménager', 'order': 1, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='congelateurs-horizontaux',
        defaults={'name': 'Congélateur', 'parent': electro, 'order': 2, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='lightwave',
        defaults={'name': 'Lightwave'},
    )

    footer = (
        "\n\nDisponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). "
        "Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    )

    items = [
        {
            'slug': 'congelateur-horizontal-lightwave-210-litres-inox-vitres-coulissantes-200k',
            'sku': 'ONZ-LGW-CG210L-200K',
            'name': 'Congélateur Coffre Horizontal Lightwave 210 Litres Inox Anthracite (-27°C & Vitres Coulissantes)',
            'cap': '210 Litres',
            'doors': '1 porte battante avec éclairage LED intégré',
            'price': 200000,
            'imgs': [
                ('congelateur-horizontal-lightwave-210l-1.webp', 'Congélateur horizontal Lightwave 210 litres inox anthracite'),
                ('congelateur-horizontal-lightwave-210l-2.webp', 'Intérieur congélateur Lightwave 210 litres vitres coulissantes et panier'),
            ],
        },
        {
            'slug': 'congelateur-horizontal-lightwave-270-litres-inox-vitres-coulissantes-235k',
            'sku': 'ONZ-LGW-CG270L-235K',
            'name': 'Congélateur Coffre Horizontal Lightwave 270 Litres Inox Anthracite (-27°C & Vitres Coulissantes)',
            'cap': '270 Litres',
            'doors': '1 porte battante avec éclairage LED intégré',
            'price': 235000,
            'imgs': [
                ('congelateur-horizontal-lightwave-270l-1.webp', 'Congélateur horizontal Lightwave 270 litres inox anthracite'),
                ('congelateur-horizontal-lightwave-270l-2.webp', 'Intérieur congélateur Lightwave 270 litres vitres coulissantes et panier'),
            ],
        },
        {
            'slug': 'congelateur-horizontal-lightwave-300-litres-2-battants-vitres-coulissantes-270k',
            'sku': 'ONZ-LGW-CG300L-270K',
            'name': 'Congélateur Coffre Horizontal Lightwave 300 Litres Double Battant Inox Anthracite (-27°C & Vitres Coulissantes)',
            'cap': '300 Litres',
            'doors': '2 portes battantes indépendantes avec éclairage LED intégré',
            'price': 270000,
            'imgs': [
                ('congelateur-horizontal-lightwave-300l-1.webp', 'Congélateur horizontal Lightwave 300 litres 2 battants inox anthracite'),
                ('congelateur-horizontal-lightwave-300l-2.webp', 'Intérieur congélateur Lightwave 300 litres vitres coulissantes et panier'),
            ],
        },
        {
            'slug': 'congelateur-horizontal-lightwave-375-litres-2-battants-vitres-coulissantes-345k',
            'sku': 'ONZ-LGW-CG375L-345K',
            'name': 'Congélateur Coffre Horizontal Lightwave 375 Litres Double Battant Inox Anthracite (-27°C & Vitres Coulissantes)',
            'cap': '375 Litres',
            'doors': '2 portes battantes indépendantes avec éclairage LED intégré',
            'price': 345000,
            'imgs': [
                ('congelateur-horizontal-lightwave-375l-1.webp', 'Congélateur horizontal Lightwave 375 litres 2 battants inox anthracite'),
                ('congelateur-horizontal-lightwave-375l-2.webp', 'Intérieur congélateur Lightwave 375 litres vitres coulissantes et panier'),
            ],
        },
    ]

    for item in items:
        short = (
            f"Congélateur coffre horizontal Lightwave {item['cap']} finition inox anthracite ({item['doors']}), "
            "vitres coulissantes intérieures, congélation puissante -27°C, panier métallique et maintien prolongé du froid."
        )
        desc = (
            f"Conservez vos viandes, poissons, boissons et provisions en toute sérénité grâce au congélateur "
            f"coffre horizontal Lightwave {item['cap']} finition inox gris anthracite.\n\n"
            "Points forts :\n"
            f"• Capacité pratique de {item['cap']} avec {item['doors']}.\n"
            "• Vitres coulissantes intérieures transparentes + éclairage LED intégré + panier de rangement métallique.\n"
            "• Congélation ultra-rapide jusqu'à -27°C (Fast Freezing) pour préserver la fraîcheur des aliments.\n"
            "• Maintien prolongé du froid (Holds Cold Longer) en cas de coupure d'électricité, faible bruit et économie d'énergie (Energy Saving).\n"
            "• Thermostat réglable en façade avec témoins lumineux."
        ) + footer

        product, created = Product.objects.update_or_create(
            slug=item['slug'],
            defaults={
                'sku': item['sku'],
                'name': item['name'],
                'category': cat,
                'brand': brand,
                'price': item['price'],
                'sale_price': None,
                'short_description': short,
                'description': desc,
                'specifications': {
                    'Marque': 'Lightwave',
                    'Type': f"Congélateur coffre horizontal ({item['doors']})",
                    'Capacité': item['cap'],
                    'Congélation': "Puissante jusqu'à -27°C (Fast Freezing)",
                    'Équipements': 'Vitres coulissantes intérieures, éclairage LED, panier de rangement',
                    'Performance': 'Energy Saving, faible bruit, maintien prolongé du froid',
                    'Finition': 'Inox gris anthracite',
                },
                'stock': 10,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            },
        )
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
        print(f'[{tag}] {product.name} ({product.price} FCFA) - 2 images')

    print(f'=== LOT 47 TERMINÉ | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
