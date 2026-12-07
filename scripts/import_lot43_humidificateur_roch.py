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
        slug='refroidisseur',
        defaults={'name': 'Refroidisseur', 'parent': electro, 'order': 4, 'is_active': True},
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
            'slug': 'humidificateur-rafraichisseur-air-roch-20l-rechargeable-dc-cooler-130k',
            'sku': 'ONZ-RCH-HUM20L-130K',
            'name': "Humidificateur Rafraîchisseur d'Air Rechargeable Roch DC Cooler 20 Litres (Garantie 12 Mois)",
            'price': 130000,
            'eco': True,
            'short': (
                "Humidificateur et rafraîchisseur d'air rechargeable Roch DC Cooler 20 litres sur roulettes, "
                "idéal contre la chaleur et les coupures d'électricité à Bamako — garantie officielle 12 mois."
            ),
            'desc': (
                "Gardez votre chambre, salon ou bureau frais même en cas de coupure d'électricité grâce à "
                "l'humidificateur / rafraîchisseur d'air rechargeable Roch DC Cooler 20 litres.\n\n"
                "Points forts :\n"
                "• Technologie DC Cooler Rechargeable : fonctionne sur secteur et sur batterie intégrée pour continuer à rafraîchir pendant les délestages.\n"
                "• Grand réservoir d'eau de 20 litres offrant de longues heures d'air frais et humidifié sans remplissage fréquent.\n"
                "• Large grille frontale avec refroidissement par évaporation pour abaisser efficacement la sensation de chaleur.\n"
                "• Socle croisé ultra-stable monté sur 4 roulettes pivotantes.\n"
                "• Qualité Roch certifiée avec garantie officielle 12 mois."
            ) + footer,
            'specs': {
                'Marque': 'Roch',
                'Type': "Humidificateur / Rafraîchisseur d'air rechargeable (DC Cooler)",
                'Capacité réservoir': '20 Litres',
                'Alimentation': 'Secteur + Batterie rechargeable intégrée (DC)',
                'Mobilité': 'Piètement croisé sur 4 roulettes pivotantes',
                'Garantie': '12 mois',
            },
            'img': ('humidificateur-roch-dc-cooler-20l-rechargeable-130k.webp', 'Humidificateur Roch 20 litres rechargeable DC Cooler 130000 FCFA'),
        },
        {
            'slug': 'refroidisseur-armoire-roch-45-litres-double-grille-digital-165k',
            'sku': 'ONZ-RCH-REF45L-165K',
            'name': "Refroidisseur d'Air Armoire Roch 45 Litres Double Grille & Panneau Digital (3-en-1)",
            'price': 165000,
            'eco': False,
            'short': (
                "Refroidisseur et humidificateur d'air format armoire Roch 45 litres à double bouche de soufflage, "
                "panneau de commande digital tactile, oscillation automatique et roulettes renforcées avec frein."
            ),
            'desc': (
                "Rafraîchissez rapidement les grands salons, bureaux, boutiques, salles de réunion ou terrasses "
                "avec le refroidisseur d'air armoire Roch 45 litres 3-en-1 (Refroidit, Humidifie & Purifie).\n\n"
                "Points forts :\n"
                "• Format colonne armoire à double grille de soufflage haute portée pour diffuser l'air frais dans toute la pièce.\n"
                "• Grand réservoir d'eau de 45 litres assurant une autonomie prolongée.\n"
                "• Tableau de commande tactile digital moderne en façade (vitesse, mode froid, minuterie, oscillation automatique).\n"
                "• Monté sur 4 roulettes robustes (dont roulettes verrouillables) pour un déplacement sans effort."
            ) + footer,
            'specs': {
                'Marque': 'Roch',
                'Type': "Refroidisseur / Humidificateur d'air format armoire (3-en-1)",
                'Capacité réservoir': '45 Litres',
                'Soufflage': 'Double grille large portée avec oscillation',
                'Commande': 'Panneau tactile digital LED + minuterie',
                'Mobilité': '4 roulettes robustes avec frein',
            },
            'img': ('refroidisseur-armoire-roch-45l-165k.webp', 'Refroidisseur armoire Roch 45 litres 165000 FCFA'),
        },
        {
            'slug': 'humidificateur-armoire-roch-70-litres-grande-capacite-digital-195k',
            'sku': 'ONZ-RCH-HUM70L-195K',
            'name': "Humidificateur Refroidisseur d'Air Armoire Roch 70 Litres Grande Capacité Double Grille & Digital",
            'price': 195000,
            'eco': False,
            'short': (
                "Humidificateur refroidisseur d'air armoire grande capacité Roch 70 litres à double turbine/grille, "
                "panneau digital tactile avec affichage LED — puissance maximale pour grands salons, mosquées, boutiques et événements."
            ),
            'desc': (
                "Conçu pour les très grands espaces et les journées les plus chaudes au Mali, cet humidificateur "
                "refroidisseur d'air armoire Roch 70 litres offre un débit d'air frais exceptionnel.\n\n"
                "Points forts :\n"
                "• Réservoir XXL de 70 litres pour des heures d'utilisation continue sans avoir à recharger l'eau.\n"
                "• Double grille verticale grand format projetant un flux d'air frais et naturel sur une large zone.\n"
                "• Panneau de commande digital avec afficheur LED (réglage vitesses, refroidissement eau, minuterie, balayage automatique).\n"
                "• Idéal pour grands salons, bureaux open-space, magasins, restaurants, salles d'attente et cérémonies."
            ) + footer,
            'specs': {
                'Marque': 'Roch',
                'Type': "Humidificateur / Refroidisseur d'air armoire XXL",
                'Capacité réservoir': '70 Litres',
                'Soufflage': 'Double grille verticale haute puissance',
                'Commande': 'Panneau tactile digital avec affichage LED',
                'Usage': 'Grands salons, commerces, bureaux, mosquées, événements',
            },
            'img': ('humidificateur-armoire-roch-70l-195k.webp', 'Humidificateur armoire Roch 70 litres 195000 FCFA'),
        },
    ]

    for item in items:
        fn, alt = item['img']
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
                'description': item['desc'],
                'specifications': item['specs'],
                'stock': 15,
                'track_stock': True,
                'is_eco_solar': item['eco'],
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

    print(f'=== LOT 43 TERMINÉ | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
