import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


NEW_PRODUCTS = [
    {
        'slug': 'console-entree-luxe-noire-poignee-or-pieds-u-miroir-rond-230k',
        'sku': 'ONZ-CNS-NRUOR-230K',
        'name': "Console d'Entrée Luxe Noire Laquée Poignée Dorée & Piètement Or en U avec Grand Miroir Rond Noir",
        'price': 230000,
        'short_description': (
            "Ensemble console d'entrée contemporaine noir laqué avec bandeau doré central et piètement or en U, "
            "livrée avec son grand miroir rond noir à double barre dorée. Actuellement indisponible (bientôt en stock)."
        ),
        'description': (
            "Actuellement indisponible — Bientôt disponible en boutique. Contactez-nous sur WhatsApp pour réserver votre exemplaire dès le prochain arrivage.\n\n"
            "Sublimez votre entrée ou salon avec cette console d'entrée contemporaine noir laqué et or "
            "accompagnée de son grand miroir rond assorti.\n\n"
            "Points forts :\n"
            "• Caisson noir laqué brillant avec large insert poignée doré miroir en façade.\n"
            "• Piètement architectural en acier doré forme U à large bande brillante.\n"
            "• Grand miroir mural rond cerclé de noir avec panneau noir vertical et double barre dorée.\n"
            "• Finition haut de gamme au contraste noir et or très chic.\n\n"
            "Disponible prochainement chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Réservation possible sur WhatsApp (+223 92 67 37 99)."
        ),
        'specifications': {
            'Disponibilité': 'Actuellement indisponible — Bientôt disponible',
            'Composition': "Console noir laqué + Grand miroir mural rond assorti",
            'Finition': 'Noir laqué brillant & acier doré miroir',
            'Piètement': 'Double pied en U doré relié à la base',
            'Miroir': 'Rond cadre noir avec double barre verticale dorée',
        },
        'img': ('console-noire-poignee-or-pieds-u-miroir-rond-230k.webp', "Console d'entrée noire laquée poignée dorée pieds U or avec grand miroir rond"),
    },
    {
        'slug': 'console-entree-luxe-noire-laquee-2-tiroirs-triple-barre-or-miroir-rond-230k',
        'sku': 'ONZ-CNS-NR2TR-230K',
        'name': "Console d'Entrée Luxe Noire Laquée 2 Tiroirs & Piètement Triple Barre Or avec Grand Miroir Rond Noir",
        'price': 230000,
        'short_description': (
            "Ensemble console d'entrée contemporaine noir laqué à 2 tiroirs et piètement sculptural triple barre dorée, "
            "avec grand miroir rond noir à double barre dorée. Actuellement indisponible (bientôt en stock)."
        ),
        'description': (
            "Actuellement indisponible — Bientôt disponible en boutique. Contactez-nous sur WhatsApp pour réserver votre exemplaire dès le prochain arrivage.\n\n"
            "Apportez une allure contemporaine et prestigieuse à votre entrée avec cette console noir laqué "
            "à 2 tiroirs et son grand miroir rond design assorti.\n\n"
            "Points forts :\n"
            "• Console noir laqué avec 2 tiroirs spacieux et liseré doré sous le plateau.\n"
            "• Piètement sculptural en acier doré avec triple barre centrale distinctive.\n"
            "• Grand miroir mural rond encadré de noir avec double barre verticale dorée.\n"
            "• Design intemporel idéal pour entrée, couloir, salon ou réception.\n\n"
            "Disponible prochainement chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Réservation possible sur WhatsApp (+223 92 67 37 99)."
        ),
        'specifications': {
            'Disponibilité': 'Actuellement indisponible — Bientôt disponible',
            'Composition': "Console 2 tiroirs noir laqué + Grand miroir mural rond assorti",
            'Finition': 'Noir laqué brillant & acier doré',
            'Rangements': '2 tiroirs intégrés discrets',
            'Miroir': 'Rond cadre noir avec double barre verticale dorée',
        },
        'img': ('console-noire-2tiroirs-triple-barre-or-miroir-rond-230k.webp', "Console d'entrée noire laquée 2 tiroirs triple barre or avec grand miroir rond"),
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

    for data in NEW_PRODUCTS:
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
                'stock': 0,
                'track_stock': True,
                'is_active': True,
                'is_featured': False,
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
        print(f'[{tag}] {product.name} ({product.price} FCFA | stock={product.stock})')

    # Mettre à jour aussi la console blanche 230k existante (statut indisponible / bientôt disponible + photo catalogue en 2e vue)
    white = Product.objects.filter(
        slug='console-entree-luxe-blanche-laquee-2-tiroirs-pieds-or-miroir-rond-230k'
    ).first()
    if white:
        white.stock = 0
        white.track_stock = True
        white.is_featured = False
        specs = dict(white.specifications or {})
        specs['Disponibilité'] = 'Actuellement indisponible — Bientôt disponible'
        white.specifications = specs
        if 'Actuellement indisponible' not in (white.description or ''):
            white.description = (
                "Actuellement indisponible — Bientôt disponible en boutique. Contactez-nous sur WhatsApp pour réserver votre exemplaire dès le prochain arrivage.\n\n"
                + (white.description or '')
            )
        white.save()
        if not white.images.filter(image='products/console-blanche-2tiroirs-or-miroir-rond-catalogue-230k.webp').exists():
            ProductImage.objects.create(
                product=white,
                image='products/console-blanche-2tiroirs-or-miroir-rond-catalogue-230k.webp',
                alt_text="Vue catalogue console blanche laquée 2 tiroirs pieds or avec grand miroir rond",
                is_primary=False,
                order=1,
            )
        print(f'[MAJ] {white.name} ({white.price} FCFA | stock={white.stock})')

    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
