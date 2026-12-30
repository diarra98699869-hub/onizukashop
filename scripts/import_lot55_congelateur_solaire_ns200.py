import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCT_DATA = {
    'slug': 'congelateur-solaire-vertical-ns-200dc-200-litres-ac-dc-290k',
    'sku': 'ONZ-CNG-NS200DC-290K',
    'name': "Congélateur Solaire Vertical NS 200DC — 200 Litres AC/DC (Inox, Classe A+)",
    'price': 290000,
    'short_description': (
        "Congélateur armoire vertical solaire NS 200DC de 200 litres à double alimentation AC/DC "
        "(solaire batterie & secteur), congélation rapide -18°C, 6 étagères + bac inférieur, classe A+ et garantie 1 an."
    ),
    'description': (
        "Conservez vos aliments, viandes, poissons et glaces en toute autonomie même sans réseau EDM "
        "grâce au congélateur solaire vertical NS 200DC de 200 litres à double alimentation AC/DC.\n\n"
        "Points forts :\n"
        "• Double alimentation hybride AC/DC : fonctionne directement sur batterie solaire (câbles et pinces fournis) ou sur secteur 220V.\n"
        "• Compresseur haute efficience classe énergétique A+ conçu pour une très faible consommation électrique et un froid rapide jusqu'à -18°C.\n"
        "• Format vertical (armoire) ultra-pratique et peu encombrant offrant 6 étagères de congélation directe + 1 grand tiroir inférieur transparent.\n"
        "• Finition extérieure Inox Silver moderne et résistante avec garantie constructeur 1 an.\n\n"
        "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    ),
    'specifications': {
        'Marque / Modèle': 'NS • NS 200DC',
        'Type': 'Congélateur Solaire Vertical (Armoire)',
        'Capacité': '200 Litres',
        'Alimentation': 'AC / DC (Solaire batterie + Secteur)',
        'Classe énergétique': 'A+ (Compresseur très haute efficience)',
        'Température de congélation': 'Rapide jusqu\'à -18°C',
        'Rangements': '6 niveaux d\'étagères + 1 grand tiroir inférieur transparent',
        'Finition': 'Inox Silver',
        'Garantie': '1 an',
    },
    'images': [
        ('congelateur-solaire-vertical-ns-200dc-acdc-290k-1.webp', "Congélateur solaire vertical NS 200DC 200 litres AC/DC finition inox"),
        ('congelateur-solaire-vertical-ns-200dc-acdc-290k-2.webp', "Intérieur du congélateur solaire vertical NS 200DC avec 6 étagères et tiroir"),
        ('congelateur-solaire-vertical-ns-200dc-acdc-290k-3.webp', "Carton d'origine neuf congélateur solaire rapide NS 200DC"),
    ],
}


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
        slug='ns',
        defaults={'name': 'NS'},
    )

    data = PRODUCT_DATA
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
    print(f'[{tag}] {product.name} ({product.price} FCFA)')
    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
