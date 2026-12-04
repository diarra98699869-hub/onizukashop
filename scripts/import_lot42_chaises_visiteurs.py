import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def run():
    meubles, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles', 'order': 2, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='bureaux-salons-attente',
        defaults={'name': 'Bureau & Chaises', 'parent': meubles, 'order': 15, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='mobilier-onizuka',
        defaults={'name': 'Mobilier Onizuka'},
    )

    footer = (
        "\n\nDisponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). "
        "Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    )

    items = [
        {
            'slug': 'chaise-visiteur-bureau-4029-maille-beige-pied-luge-chrome-30k',
            'sku': 'ONZ-CHV-4029BG-30K',
            'name': 'Chaise Visiteur de Bureau 4029 Dossier Maille Beige & Assise Noire (Pied Luge Chromé)',
            'color': 'Beige & Noir',
            'img': ('chaise-visiteur-4029-beige-30k.webp', 'Chaise visiteur 4029 dossier maille beige pied luge chromé'),
            'short': "Chaise visiteur de bureau modèle 4029 avec dossier ergonomique en maille respirante beige, assise rembourrée noire, accoudoirs et piètement luge en acier chromé.",
        },
        {
            'slug': 'chaise-visiteur-bureau-4029-maille-noir-pied-luge-chrome-30k',
            'sku': 'ONZ-CHV-4029NR-30K',
            'name': 'Chaise Visiteur de Bureau 4029 Dossier Maille Noir Respirant (Pied Luge Chromé)',
            'color': 'Noir',
            'img': ('chaise-visiteur-4029-noir-30k.webp', 'Chaise visiteur 4029 dossier maille noir pied luge chromé'),
            'short': "Chaise visiteur de bureau modèle 4029 tout noir avec dossier en maille respirante aérée, assise mousse confortable, accoudoirs ergonomiques et piètement luge chromé.",
        },
        {
            'slug': 'chaise-visiteur-bureau-4029-maille-raye-gris-noir-pied-luge-chrome-30k',
            'sku': 'ONZ-CHV-4029GN-30K',
            'name': 'Chaise Visiteur de Bureau 4029 Dossier Maille Rayé Gris & Noir (Pied Luge Chromé)',
            'color': 'Gris & Noir (rayé)',
            'price': 30000,
            'model': '4029',
            'type': "Chaise visiteur / Salle de réunion / Salle d'attente",
            'dossier': 'Maille respirante (Mesh)',
            'structure': 'Acier chromé piètement luge avec accoudoirs',
            'img': ('chaise-visiteur-4029-gris-noir-30k.webp', 'Chaise visiteur 4029 dossier maille rayé gris et noir pied luge chromé'),
            'short': "Chaise visiteur de bureau modèle 4029 avec dossier maille respirante à rayures gris et noir, assise rembourrée noire, accoudoirs et structure luge en acier chromé.",
        },
        {
            'slug': 'chaise-de-bureau-direction-haut-dossier-nervure-noir-chrome-130k',
            'sku': 'ONZ-CHB-DIRNRV-130K',
            'name': 'Chaise de Bureau Direction Haut Dossier Nervuré Similicuir Noir & Pied Étoile Chromé',
            'color': 'Noir',
            'price': 130000,
            'model': 'Direction Nervuré',
            'type': 'Fauteuil de bureau direction ergonomique sur roulettes',
            'dossier': 'Haut dossier nervuré horizontal en similicuir noir',
            'structure': 'Accoudoirs et pied étoile 5 branches en acier chromé sur roulettes',
            'img': ('chaise-bureau-direction-nervure-noir-130k.webp', 'Chaise de bureau direction haut dossier nervuré noir 130000 FCFA'),
            'short': "Fauteuil de bureau direction moderne haut dossier nervuré en similicuir noir élégant avec accoudoirs rembourrés chromés, réglage en hauteur, inclinaison et base 5 roulettes.",
        },
    ]

    for item in items:
        fn, alt = item['img']
        item_price = item.get('price', 30000)
        if item_price == 30000:
            desc = (
                f"Équipez vos bureaux, salles de réunion, salles d'attente ou cabinets avec cette chaise visiteur "
                f"moderne et résistante modèle 4029 coloris {item['color']}.\n\n"
                "Points forts :\n"
                "• Dossier moyen en maille respirante (Mesh) qui laisse circuler l'air — idéal pour le climat chaud de Bamako.\n"
                "• Assise rembourrée confortable en tissu maillé noir haute résistance.\n"
                "• Piètement luge en tube d'acier chromé brillant avec patins protecteurs de sol et accoudoirs cintrés.\n"
                "• Design professionnel léger, stable et facile à déplacer."
            ) + footer
        else:
            desc = (
                "Alliez design exécutif épuré et confort au quotidien avec cette chaise de bureau de direction "
                "à haut dossier nervuré en similicuir noir.\n\n"
                "Points forts :\n"
                "• Haut dossier ergonomique à surpiqûres horizontales offrant un excellent maintien dorsal.\n"
                "• Accoudoirs design en acier chromé avec repose-bras rembourrés assortis.\n"
                "• Réglage en hauteur par vérin pneumatique, rotation 360°, bascule inclinable et base étoile chromée 5 roulettes.\n"
                "• Revêtement similicuir noir résistant et très facile d'entretien."
            ) + footer

        product, created = Product.objects.update_or_create(
            slug=item['slug'],
            defaults={
                'sku': item['sku'],
                'name': item['name'],
                'category': cat,
                'brand': brand,
                'price': item_price,
                'sale_price': None,
                'short_description': item['short'],
                'description': desc,
                'specifications': {
                    'Modèle': item.get('model', '4029'),
                    'Type': item.get('type', "Chaise visiteur / Salle de réunion / Salle d'attente"),
                    'Coloris': item['color'],
                    'Dossier': item.get('dossier', 'Maille respirante (Mesh)'),
                    'Structure': item.get('structure', 'Acier chromé piètement luge avec accoudoirs'),
                },
                'stock': 20,
                'track_stock': True,
                'is_active': True,
                'is_featured': (item_price >= 100000),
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

    print(f'=== LOT 42 TERMINÉ | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
