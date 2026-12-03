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
        slug='fontaine-distributeur-eau',
        defaults={'name': "Fontaine distributeur d'eau", 'parent': electro, 'order': 8, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='nobel',
        defaults={'name': 'Nobel'},
    )

    data = {
        'slug': 'fontaine-distributeur-eau-industrielle-nobel-inox-2-robinets',
        'sku': 'ONZ-NBL-FONT2R-240K',
        'name': "Fontaine Distributeur d'Eau Industrielle Nobel Inox 2 Robinets avec Filtre à Eau",
        'price': 240000,
        'short_description': (
            "Fontaine à eau réfrigérée industrielle Nobel en acier inoxydable (Jindal Stainless) à 2 robinets "
            "avec filtre à eau inclus, bac égouttoir intégré et refroidissement haute capacité pour lieux à fort passage."
        ),
        'description': (
            "Équipez vos entreprises, écoles, mosquées, cliniques, hôtels, restaurants, ateliers ou espaces publics "
            "avec cette fontaine distributeur d'eau industrielle Nobel à 2 robinets en acier inoxydable.\n\n"
            "Points forts :\n"
            "• 2 robinets indépendants en métal chromé : permet à deux personnes de se servir simultanément sans attente.\n"
            "• Structure 100% acier inoxydable de haute qualité (Jindal Stainless / JSL) : hygiénique, anticorrosion, ultra-robuste et facile à nettoyer.\n"
            "• Refroidissement industriel haute capacité : eau fraîche en continu même par fortes chaleurs à Bamako.\n"
            "• Système de filtration d'eau inclus (filtre à eau) pour une eau plus propre et agréable à boire.\n"
            "• Bac récupérateur d'eau intégré en façade et grilles de ventilation optimisées pour une longue durée de vie du compresseur.\n"
            "• Pieds surélevés stables pour une installation propre et sécurisée sur tout type de sol.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Marque': 'Nobel',
            'Type': "Fontaine distributeur d'eau industrielle réfrigérée",
            'Nombre de robinets': '2 robinets chromés haute résistance',
            'Matériau': 'Acier inoxydable qualité alimentaire (Jindal Stainless / JSL)',
            'Filtration': 'Filtre à eau inclus',
            'Bac récupérateur': 'Intégré en acier inoxydable',
            'Usage recommandé': 'Entreprises, écoles, mosquées, hôpitaux, hôtels, restaurants, chantiers',
        },
        'images': [
            ('fontaine-eau-industrielle-nobel-2-robinets.webp', "Fontaine distributeur d'eau industrielle Nobel inox 2 robinets"),
            ('fontaine-eau-industrielle-nobel-2-robinets-magasin.webp', "Fontaine industrielle Nobel 2 robinets en stock au showroom Onizuka Shop"),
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
        }
    )

    product.images.all().delete()
    for idx, (filename, alt_text) in enumerate(data['images']):
        ProductImage.objects.create(
            product=product,
            image=f'products/{filename}',
            alt_text=alt_text,
            is_primary=(idx == 0),
            order=idx,
        )

    status = 'CRÉÉ' if created else 'MAJ'
    print(f'[{status}] {product.name} ({product.price} FCFA) - {len(data["images"])} images')
    print(f'TOTAL PRODUITS EN BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
