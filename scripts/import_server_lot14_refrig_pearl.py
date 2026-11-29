"""
Script d'importation pour le Réfrigérateur Pearl PF-900IX 635L No Frost A+++ (Lot 14)
Compatible SQLite local et PostgreSQL en production (o2switch).
Règles :
- Prix promo : 587 000 FCFA
- Ancien prix barré : 625 000 FCFA (sur demande expresse du client)
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Category, Brand, Product, ProductImage

def run_import():
    print("=" * 60)
    print("IMPORTATION DU RÉFRIGÉRATEUR PEARL PF-900IX 635L (LOT 14)")
    print("=" * 60)

    # Catégorie
    category = Category.objects.filter(slug='refrigerateurs-congelateurs').first()
    if not category:
        category = Category.objects.create(name='Réfrigérateurs & Congélateurs', slug='refrigerateurs-congelateurs')

    # Marque
    brand = Brand.objects.filter(slug='pearl').first()
    if not brand:
        brand = Brand.objects.create(name='Pearl', slug='pearl')

    product_data = {
        'sku': 'REF-PEARL-PF900IX-635L',
        'name': 'Réfrigérateur Pearl PF-900IX 635 Litres Total No Frost A+++ Écran Tactile Digital Inox Brossé',
        'price': 625000,       # Ancien prix barré
        'sale_price': 587000,  # Prix promo demandé
        'stock': 12,
        'short_description': 'Réfrigérateur combiné géant Pearl PF-900IX d\'une capacité de 635 Litres avec technologie Total No Frost sans givre, classe énergétique A+++ ultra-économique, écran tactile digital vertical et finition dark inox brossé de luxe.',
        'description': """Le réfrigérateur double porte Pearl PF-900IX de 635 litres représente le summum du confort frigorifique et de l'élégance pour les grandes familles et les résidences d'exception à Bamako. Doté d'une finition Dark Inox brossée haut de gamme résistante aux traces de doigts, il apporte une présence contemporaine et prestigieuse à votre cuisine.

Grâce à sa technologie Total No Frost (sans formation de givre) et son système de ventilation Multi-Air Flow dynamique, l'air froid circule de manière uniforme dans chaque recoin, préservant la fraîcheur, les vitamines et la saveur naturelle de vos aliments sans corvée de dégivrage.

Son panneau de commande digital tactile intégré sur la porte supérieure permet un réglage précis de la température du congélateur et du réfrigérateur en un seul effleurement. L'agencement intérieur géant offre de larges clayettes en verre trempé renforcé anti-débordement, deux grands bacs à légumes transparents avec régulateur d'humidité, et des balconnets de porte extra-larges pour bouteilles et bocaux.

Classé A+++ pour une consommation électrique minimale, il est équipé d'un compresseur tropicalisé haute performance spécialement développé pour résister aux fortes températures sahéliennes de Bamako tout en restant silencieux.""",
        'specifications': {
            'Modèle': 'PF-900IX (Série Luxe Inox)',
            'Capacité totale brute': '635 Litres',
            'Technologie de froid': 'Total No Frost (Froid ventilé intégral sans givre)',
            'Classe énergétique': 'A+++ (Consommation d\'énergie ultra-réduite)',
            'Écran de contrôle': 'Écran tactile digital LED vertical sur la porte',
            'Finition carrosserie': 'Inox brossé Dark Inox anti-traces de luxe',
            'Agencement intérieur': 'Clayettes en verre trempé haute résistance, double bac à légumes transparent à humidité contrôlée, balconnets de porte maxi-format',
            'Tropicalisation': 'Compresseur renforcé spécial climats chauds (Classe T)',
            'Éclairage': 'Éclairage intérieur LED blanc éclatant à faible émission de chaleur',
            'Garantie': 'Garantie officielle Onizuka Shop avec SAV dédié à Bamako',
        },
        'images': [
            {
                'path': 'products/refrigerateur-pearl-pf900ix-635l-no-frost-face.webp',
                'alt': 'Réfrigérateur Pearl PF-900IX 635 Litres No Frost Face',
                'is_primary': True
            },
            {
                'path': 'products/refrigerateur-pearl-pf900ix-635l-interieur-ouvert.webp',
                'alt': 'Intérieur ouvert clayettes et bacs Réfrigérateur Pearl PF-900IX 635L',
                'is_primary': False
            },
            {
                'path': 'products/refrigerateur-pearl-pf900ix-635l-vue-complete.webp',
                'alt': 'Vue générale Réfrigérateur Pearl PF-900IX 635L A+++',
                'is_primary': False
            },
        ]
    }

    base_slug = slugify(product_data['name'])
    product, created = Product.objects.update_or_create(
        sku=product_data['sku'],
        defaults={
            'name': product_data['name'],
            'slug': base_slug,
            'category': category,
            'brand': brand,
            'short_description': product_data['short_description'],
            'description': product_data['description'],
            'specifications': product_data['specifications'],
            'price': product_data['price'],
            'sale_price': product_data['sale_price'],
            'stock': product_data['stock'],
            'track_stock': True,
            'is_active': True,
            'is_featured': True,
            'is_new': True,
            'meta_title': f"{product_data['name']} - Onizuka Shop Bamako",
            'meta_description': product_data['short_description'][:160],
        }
    )

    action = "Créé" if created else "Mis à jour"
    print(f"[{action}] {product.name}")
    print(f"Prix normal barré : {product.price:,} FCFA")
    print(f"Prix promo réel   : {product.sale_price:,} FCFA (Remise : {product.discount_percentage:.1f}%)")

    # Images
    for idx, img_info in enumerate(product_data['images']):
        ProductImage.objects.update_or_create(
            product=product,
            image=img_info['path'],
            defaults={
                'alt_text': img_info['alt'],
                'is_primary': img_info['is_primary'],
                'order': idx,
            }
        )
    print("Images associées avec succès !")
    print("=" * 60)

if __name__ == '__main__':
    run_import()
