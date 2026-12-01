import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from django.conf import settings
from shop.models import Product, Category, Brand, ProductImage

ITEMS = [
    {
        'data': {
            'name': "Console Microsoft Xbox Series S 512 Go SSD (Nouvelle Génération 120 FPS + Manette Sans Fil Officielle)",
            'sku': 'CONS-XBOX-SERIES-S-512G',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'microsoft-xbox',
            'price': 435000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console nouvelle génération Microsoft Xbox Series S 512 Go SSD All-Digital : performances ultra-rapides jusqu'à 120 FPS, Ray Tracing, Quick Resume et manette sans fil officielle blanche incluse.",
            'description': """La Console Nouvelle Génération la Plus Compacte et Rapide : Xbox Series S 512 Go

Passez au tout numérique avec la Microsoft Xbox Series S. Dotée de l'architecture Xbox Velocity et d'un SSD NVMe ultra-rapide de 512 Go, elle offre des temps de chargement quasi instantanés et une fluidité exceptionnelle jusqu'à 120 images par seconde.

Points Forts et Performances :

• Architecture Nouvelle Génération : Profitez de graphismes détaillés jusqu'en 1440p natif (mise à l'échelle 4K UHD), Ray Tracing matériel et HDR dynamique.

• Fluidité jusqu'à 120 FPS : Idéale pour les jeux compétitifs (EA Sports FC, Call of Duty, Fortnite, Forza Horizon) avec une réactivité immédiate.

• Stockage SSD NVMe 512 Go Ultra-Rapide : Lancez vos jeux en quelques secondes et basculez instantanément entre plusieurs titres grâce à la fonction Quick Resume.

• Compatible Xbox Game Pass : Accédez à un catalogue immense de centaines de jeux récents et cultes dès le premier jour.

• Pack Complet Neuf : Livrée dans sa boîte scellée avec la manette sans fil officielle Xbox Robot White, le câble HDMI haute vitesse et le câble d'alimentation.""",
            'specifications': {
                'Marque': 'Microsoft Xbox',
                'Modèle': 'Xbox Series S (All-Digital)',
                'Stockage': 'SSD NVMe personnalisé 512 Go',
                'Résolution & Fluidité': 'Jusqu\'à 1440p natif (upscaling 4K UHD) • Jusqu\'à 120 FPS',
                'Technologies': 'Xbox Velocity Architecture, Quick Resume, Ray Tracing, Dolby Vision & Atmos',
                'Format': '100% Numérique (sans lecteur de disque)',
                'Contenu du pack': 'Console Xbox Series S 512 Go + 1 Manette sans fil Xbox blanche + Câble HDMI + Alimentation',
                'Connectivité': 'Wi-Fi, Ethernet, HDMI 2.1, 3 ports USB 3.1, slot d\'extension stockage',
                'État': 'Neuf en boîte d\'origine scellée',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'xbox-series-s-512go-console-manette-angle.webp',
            'xbox-series-s-512go-boite.webp',
            'xbox-series-s-512go-face-manette.webp',
            'xbox-series-s-512go-profil-manette.webp',
        ]
    }
]


def main():
    print(f"=== DÉBUT IMPORT LOT 31 ({len(ITEMS)} PRODUIT) ===")
    for item in ITEMS:
        d = dict(item['data'])
        brand_slug = d.pop('brand_slug')
        brand_name = 'Microsoft Xbox'
        brand, _ = Brand.objects.get_or_create(
            slug=brand_slug,
            defaults={'name': brand_name}
        )

        cat_slug = d.pop('category_slug')
        cat = Category.objects.filter(slug=cat_slug).first() or Category.objects.first()

        prod = Product.objects.filter(sku=d['sku']).first()
        if prod:
            for k, v in d.items():
                setattr(prod, k, v)
            prod.brand = brand
            prod.category = cat
            prod.is_active = True
            prod.save()
            print(f"[LOCAL MAJ] {prod.name} ({prod.price} FCFA)")
        else:
            prod = Product.objects.create(
                brand=brand,
                category=cat,
                slug=slugify(d['name'])[:100],
                is_active=True,
                **d
            )
            print(f"[LOCAL CRÉÉ] {prod.name} ({prod.price} FCFA)")

        for idx, img_name in enumerate(item['images']):
            rel_path = f"products/{img_name}"
            existing = ProductImage.objects.filter(product=prod, image=rel_path).first()
            if not existing:
                ProductImage.objects.create(
                    product=prod,
                    image=rel_path,
                    is_primary=(idx == 0),
                    order=idx,
                    alt_text=f"{prod.name} vue {idx + 1}"
                )
                print(f"  [IMAGE AJOUTÉE] {img_name}")

    print(f"\n=== LOT 31 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")


if __name__ == '__main__':
    main()
