import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'lustre-suspendu-led-anneau-couronne-or-4-globes-cristal-60k',
        'sku': 'ONZ-DEC-LUSTCOR4-60K',
        'name': "Lustre Suspendu LED Anneau Couronne Or & 4 Globes Verre Cristal Ajouré",
        'price': 60000,
        'short_description': (
            "Lustre suspendu LED chic à grand anneau lumineux finition or brossé et 4 globes suspendus "
            "en verre texturé cristal avec coupoles dorées."
        ),
        'description': (
            "Illuminez votre salon, salle à manger ou chambre avec raffinement grâce à ce lustre suspendu "
            "LED doré à anneau couronne lumineux et 4 globes cristal.\n\n"
            "Points forts :\n"
            "• Grand anneau circulaire finition or brossé doté d'un diffuseur LED intérieur à motif couronne scintillant.\n"
            "• 4 globes suspendus à différentes hauteurs combinant coupole dorée brillante et verre texturé effet nid d'abeille cristal.\n"
            "• Rosace de plafond ronde dorée assortie avec câbles de suspension fins et élégants.\n"
            "• Lumière chaude et accueillante créant instantanément une atmosphère luxueuse.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Suspendu LED Design',
            'Composition': 'Anneau lumineux LED doré + 4 globes verre cristal',
            'Finition': 'Or brossé / brillant & verre cristal texturé',
            'Usage': 'Salon, salle à manger, chambre parentale, hall d\'entrée',
        },
        'images': [
            ('lustre-suspendu-led-anneau-or-4-globes-cristal-60k.webp', "Lustre suspendu LED anneau couronne or et 4 globes verre cristal ajouré"),
        ],
    },
    {
        'slug': 'grand-lustre-rond-prestige-cristal-taille-tubes-or-160k',
        'sku': 'ONZ-DEC-LUSTRDP-160K',
        'name': "Grand Lustre Rond Prestige Cristal Taillé Multi-Niveaux & Couronne Tubes Or",
        'price': 160000,
        'short_description': (
            "Majestueux lustre circulaire haut de gamme à couronne de tubes dorés biseautés "
            "et cascade conique multi-niveaux de prismes en cristal taillé brillant."
        ),
        'description': (
            "Donnez un éclat royal à votre salon ou hall d'entrée avec ce grand lustre rond prestige "
            "en cristal taillé et couronne de tubes métalliques dorés.\n\n"
            "Points forts :\n"
            "• Imposante couronne circulaire ornée de tubes métalliques dorés biseautés finition luxe.\n"
            "• Cascade dense sur plusieurs étages de longs prismes en cristal transparent taillé offrant des reflets étincelants.\n"
            "• Structure robuste finition or poli conçue pour les grands salons, suites et réceptions.\n"
            "• Livré neuf sous film protecteur d'usine.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Grand Lustre Rond Cristal Prestige',
            'Matériaux': 'Prismes en cristal taillé multi-niveaux & métal doré',
            'Forme': 'Circulaire en cascade conique',
            'Usage': 'Grand salon, hall d\'entrée, salle à manger, réception',
        },
        'images': [
            ('lustre-rond-prestige-cristal-tubes-or-160k.webp', "Grand lustre rond prestige cristal taillé multi-niveaux couronne tubes or"),
        ],
    },
    {
        'slug': 'lustre-suspendu-3-lanternes-cage-metal-noir-cristal-53k',
        'sku': 'ONZ-DEC-LUST3LN-53K',
        'name': "Lustre Suspendu 3 Lanternes Cage Métal Noir, Motifs Losanges & Verre Cristal",
        'price': 53000,
        'short_description': (
            "Suspension 3 lampes au style moderne chic en métal noir mat avec cages ajourées à motifs losanges, "
            "bagues cristal et diffuseurs en verre texturé lumineux."
        ),
        'description': (
            "Sublimez votre cuisine, salle à manger, couloir ou coin salon avec ce lustre suspendu "
            "à 3 lanternes en métal noir mat et verre texturé scintillant.\n\n"
            "Points forts :\n"
            "• 3 suspensions disposées en cascade harmonieuse depuis une rosace ronde noire mate.\n"
            "• Cages métalliques noires à bande ajourée motif losanges rehaussées d'une couronne en cristal facetté.\n"
            "• Cylindres intérieurs en verre givré texturé offrant une lumière chaude et chaleureuse.\n"
            "• Style contemporain élégant facile à intégrer dans tous les intérieurs.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Lustre Suspendu 3 Lanternes',
            'Matériaux': 'Métal noir mat, verre texturé & bagues cristal',
            'Nombre de lampes': '3 suspensions en cascade',
            'Usage': 'Cuisine, îlot, salle à manger, salon, couloir',
        },
        'images': [
            ('lustre-suspendu-3-lanternes-cage-noir-cristal-53k.webp', "Lustre suspendu 3 lanternes cage métal noir motifs losanges et verre cristal"),
        ],
    },
    {
        'slug': 'grand-lustre-carre-palace-cristal-taille-multi-etages-or-215k',
        'sku': 'ONZ-DEC-LUSTCAR-215K',
        'name': "Grand Lustre Carré Palace Cristal Taillé Multi-Étages & Couronne Lames Or",
        'price': 215000,
        'short_description': (
            "Lustre d'exception de forme carrée style palace avec couronne supérieure en lames dorées "
            "et pyramide inversée à 4 étages de cristaux taillés ultra-brillants."
        ),
        'description': (
            "Transformez votre salon en véritable espace de prestige avec ce grand lustre carré style palace "
            "en cristal taillé multi-étages et lames métalliques dorées.\n\n"
            "Points forts :\n"
            "• Architecture carrée monumentale avec large couronne en lames dorées miroir.\n"
            "• Pyramide inversée sur 4 niveaux garnie de centaines de cristaux rectangulaires taillés à facettes.\n"
            "• Éclat exceptionnel multipliant la lumière dans toute la pièce.\n"
            "• Fixation renforcée par chaîne et rosace dorée, livré neuf sous film de protection.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Type': 'Grand Lustre Carré Palace Cristal',
            'Matériaux': 'Cristaux rectangulaires taillés multi-étages & métal or miroir',
            'Forme': 'Carrée en pyramide inversée (4 niveaux)',
            'Usage': 'Grand salon de prestige, villa, salle de réception, hall',
        },
        'images': [
            ('lustre-carre-palace-cristal-or-multi-etages-215k.webp', "Grand lustre carré palace cristal taillé multi-étages couronne lames or"),
        ],
    },
]


def run():
    meubles, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles', 'order': 2, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='materiel-decoratif',
        defaults={'name': 'Matériel Décoratif', 'parent': meubles, 'order': 13, 'is_active': True},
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
