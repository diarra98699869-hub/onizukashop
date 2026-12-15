import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'fauteuil-salon-complet-8-places-velours-bleu-ardoise-creme-pouf-1950k',
        'sku': 'ONZ-SAL-8PBLC-1950K',
        'name': "Fauteuil Salon Complet 8 Places Luxe Velours Bleu Ardoise & Crème avec Pouf Central",
        'price': 1950000,
        'short_description': (
            "Grand salon complet importé 8 places en velours doux bicolore bleu ardoise et crème, "
            "comprenant 2 grands canapés, 2 fauteuils cabriolet design, 1 pouf central capitonné et coussins assortis."
        ),
        'description': (
            "Offrez à votre séjour un confort exceptionnel et un style contemporain digne des plus beaux intérieurs "
            "avec ce salon complet importé 8 places en velours bleu ardoise et crème.\n\n"
            "Points forts :\n"
            "• Capacité généreuse de 8 places : 2 grands canapés spacieux (3+3 places) + 2 fauteuils cabriolet enveloppants (1+1 place).\n"
            "• Pouf central capitonné assorti inclus, idéal comme repose-pieds, assise d'appoint ou table basse textile.\n"
            "• Revêtement velours haut de gamme bicolore bleu ardoise / crème au toucher soyeux et résistant.\n"
            "• Dossiers ergonomiques avec têtières confortables, larges accoudoirs et piètement design noir mat surélevé.\n"
            "• Coussins décoratifs assortis inclus.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '8 places complètes',
            'Composition': '2 grands canapés + 2 fauteuils cabriolet + 1 pouf central capitonné + coussins',
            'Revêtement': 'Velours premium bicolore Bleu Ardoise & Crème',
            'Structure': 'Châssis robuste avec pieds surélevés finition foncée',
            'Style': 'Contemporain Luxe Importé',
        },
        'img': ('fauteuil-salon-8-places-velours-bleu-ardoise-creme-1950k.webp', "Fauteuil salon complet 8 places velours bleu ardoise et crème avec pouf central"),
    },
    {
        'slug': 'fauteuil-salon-complet-8-places-velours-beige-creme-marron-taupe-1950k',
        'sku': 'ONZ-SAL-8PBGT-1950K',
        'name': "Fauteuil Salon Complet 8 Places Luxe Velours Beige Crème & Marron Taupe Capitonné",
        'price': 1950000,
        'short_description': (
            "Salon complet importé 8 places haut de gamme en velours capitonné beige crème et marron taupe, "
            "comprenant 2 grands canapés, 2 fauteuils cabriolet enveloppants et coussins décoratifs assortis."
        ),
        'description': (
            "Sublimez votre salon avec cet ensemble complet importé 8 places au mariage chaleureux et raffiné "
            "de velours beige crème capitonné et d'accents marron taupe.\n\n"
            "Points forts :\n"
            "• Ensemble spacieux de 8 places : 2 grands canapés (3+3 places) + 2 fauteuils individuels cabriolet (1+1 place).\n"
            "• Assises et dossiers élégamment capitonnés offrant un maintien ferme et un confort durable.\n"
            "• Contraste luxueux velours beige crème clair et empiècements extérieurs marron taupe foncé.\n"
            "• Pieds effilés foncés robustes facilitant l'entretien sous le salon.\n"
            "• Coussins décoratifs coordonnés inclus.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '8 places complètes',
            'Composition': '2 grands canapés + 2 fauteuils cabriolet + coussins assortis',
            'Revêtement': 'Velours capitonné Beige Crème & Marron Taupe',
            'Structure': 'Châssis renforcé avec piètement foncé élégant',
            'Style': 'Moderne Élégance & Confort Importé',
        },
        'img': ('fauteuil-salon-8-places-velours-beige-creme-taupe-1950k.webp', "Fauteuil salon complet 8 places velours beige crème et marron taupe capitonné"),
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
