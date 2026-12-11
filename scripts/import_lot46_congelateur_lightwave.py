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

    data = {
        'slug': 'congelateur-horizontal-lightwave-435-litres-2-battants-vitres-coulissantes-390k',
        'sku': 'ONZ-LGW-CG435L-390K',
        'name': 'Congélateur Coffre Horizontal Lightwave 435 Litres Double Battant Inox Anthracite (-27°C & Vitres Coulissantes)',
        'price': 390000,
        'short_description': (
            "Congélateur horizontal grande capacité Lightwave 435 litres finition inox anthracite à 2 portes battantes, "
            "vitres coulissantes intérieures, congélation ultra-rapide -27°C, panier métallique et maintien prolongé du froid."
        ),
        'description': (
            "Conservez de grandes quantités de viandes, poissons, boissons et produits frais à la maison ou dans votre "
            "commerce grâce au congélateur coffre horizontal Lightwave 435 litres double battant.\n\n"
            "Points forts :\n"
            "• Grande capacité de 435 litres avec 2 portes battantes indépendantes pour limiter les pertes de froid à l'ouverture.\n"
            "• Vitres coulissantes intérieures transparentes + éclairage LED intégré sous les portes + panier de rangement pratique.\n"
            "• Congélation puissante jusqu'à -27°C (Fast Freezing) pour préserver la fraîcheur et le goût des aliments.\n"
            "• Maintien prolongé du froid (Holds Cold Longer) en cas de coupure de courant, faible niveau sonore et économie d'énergie (Energy Saving).\n"
            "• Finition élégante inox gris anthracite avec thermostat réglable en façade.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Marque': 'Lightwave',
            'Type': 'Congélateur coffre horizontal double battant (2 portes)',
            'Capacité': '435 Litres',
            'Congélation': "Puissante jusqu'à -27°C (Fast Freezing)",
            'Équipements': 'Vitres coulissantes intérieures, éclairage LED, panier de rangement',
            'Performance': 'Energy Saving, faible bruit, maintien prolongé du froid',
            'Finition': 'Inox gris anthracite',
        },
        'images': [
            ('congelateur-horizontal-lightwave-435l-2portes-1.webp', 'Congélateur horizontal Lightwave 435 litres 2 battants inox anthracite'),
            ('congelateur-horizontal-lightwave-435l-2portes-2.webp', 'Intérieur congélateur Lightwave 435 litres avec vitres coulissantes et panier'),
        ],
    }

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
    print(f'[{tag}] {product.name} ({product.price} FCFA) - {len(data["images"])} images')
    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
