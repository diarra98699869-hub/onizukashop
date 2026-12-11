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
        slug='lave-linge-seche-linge',
        defaults={'name': 'Lave-linge', 'parent': electro, 'order': 6, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='roch',
        defaults={'name': 'Roch'},
    )

    footer = (
        "\n\nDisponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). "
        "Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    )

    items = [
        {
            'slug': 'machine-a-laver-semi-automatique-roch-9kg-rose-gold-155k',
            'sku': 'ONZ-RCH-SA9KG-155K',
            'name': 'Machine à Laver Semi-Automatique Roch 9 Kg Double Bac (Couvercle Rose Gold)',
            'cap': '9 Kg',
            'finish': 'Couvercle verre teinté Rose Gold & corps blanc anti-rouille',
            'price': 155000,
            'img': ('machine-laver-roch-semi-auto-9kg-155k.webp', 'Machine à laver semi-automatique Roch 9 kg 155000 FCFA'),
            'short': "Lave-linge semi-automatique double bac Roch 9 Kg avec couvercle Rose Gold élégant, pulsateur puissant, cuve courbée et carrosserie 100% plastique anti-rouille.",
        },
        {
            'slug': 'machine-a-laver-semi-automatique-roch-11kg-rouge-floral-185k',
            'sku': 'ONZ-RCH-SA11KG-185K',
            'name': 'Machine à Laver Semi-Automatique Roch 11 Kg Double Bac (Couvercle Verre Rouge Floral)',
            'cap': '11 Kg',
            'finish': 'Couvercle verre rouge bordeaux à motifs floraux & corps blanc anti-rouille',
            'price': 185000,
            'img': ('machine-laver-roch-semi-auto-11kg-185k.webp', 'Machine à laver semi-automatique Roch 11 kg 185000 FCFA'),
            'short': "Lave-linge semi-automatique double bac Roch 11 Kg au couvercle verre rouge floral, panneau de commande protégé, pulsateur haute puissance et corps anti-rouille.",
        },
        {
            'slug': 'machine-a-laver-semi-automatique-roch-14kg-blanc-floral-bleu-205k',
            'sku': 'ONZ-RCH-SA14KG-205K',
            'name': 'Machine à Laver Semi-Automatique Roch 14 Kg Double Bac (Couvercle Verre Blanc Floral Bleu)',
            'cap': '14 Kg',
            'finish': 'Couvercle verre blanc décor floral bleu & corps blanc anti-rouille',
            'price': 205000,
            'img': ('machine-laver-roch-semi-auto-14kg-205k.webp', 'Machine à laver semi-automatique Roch 14 kg 205000 FCFA'),
            'short': "Lave-linge semi-automatique grande capacité double bac Roch 14 Kg avec couvercle verre décor floral bleu, lavage puissant et carrosserie plastique anti-rouille.",
        },
    ]

    for item in items:
        fn, alt = item['img']
        desc = (
            f"Facilitez la lessive de toute la famille avec cette machine à laver semi-automatique double bac "
            f"Roch {item['cap']} alliant design moderne, puissance de lavage et grande durabilité.\n\n"
            "Points forts :\n"
            f"• Grande capacité {item['cap']} à double bac (cuve de lavage + cuve d'essorage indépendantes).\n"
            "• Pulsateur puissant (Strong Pulsator) générant un flux d'eau dynamique pour éliminer les taches tenaces.\n"
            "• Cuve intérieure courbée (Curved Inner Tub) pour un lavage efficace tout en protégeant le linge.\n"
            "• Panneau de commande protégé (Hidden Control Panel), élégant et facile à nettoyer.\n"
            "• Carrosserie 100% plastique haute résistance anti-rouille (Rust Free) — idéale pour durer des années.\n"
            f"• Finition soignée : {item['finish']}."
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
                'short_description': item['short'],
                'description': desc,
                'specifications': {
                    'Marque': 'Roch',
                    'Type': 'Semi-automatique double bac (Lavage + Essorage)',
                    'Capacité': item['cap'],
                    'Finition': item['finish'],
                    'Carrosserie': '100% plastique anti-rouille (Rust Free)',
                    'Technologie': 'Strong Pulsator + Curved Inner Tub + Hidden Control Panel',
                },
                'stock': 12,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            },
        )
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

    print(f'=== LOT 45 TERMINÉ | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
