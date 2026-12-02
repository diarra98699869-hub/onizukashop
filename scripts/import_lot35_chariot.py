import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

ITEMS = [
    {
        'data': {
            'name': "Chariot de Rangement Pliable et Modulable 3 Niveaux sur Roulettes (Desserte à Paniers en Métal • 3 Positions)",
            'sku': 'CUIS-CHARIOT-PLIABLE-3NIV-28K',
            'category_slug': 'mobilier-cuisine',
            'brand_slug': 'mobilier-onizouka',
            'brand_display': 'Maison & Cuisine Onizouka',
            'price': 28000,
            'sale_price': None,
            'stock': 25,
            'is_featured': True,
            'is_new': True,
            'short_description': "Desserte chariot de rangement pliable en métal noir 3 niveaux sur roulettes 360° : transformable instantanément en 3 positions (verticale, inclinée en escalier ou table plate horizontale) pour fruits, légumes, vaisselle ou salon.",
            'description': """Ingénieux, Robuste et 3-en-1 : Chariot de Rangement Pliable à 3 Niveaux en Métal

Optimisez votre cuisine, salon ou bureau avec cette desserte à paniers en métal noir sur roulettes. Son mécanisme articulé astucieux permet de la plier ou de la transformer en quelques secondes selon vos besoins !

Points Forts et Modularité :

• 3 Configurations Instantanées (voir schéma & vidéo) :
  - Position Verticale (90°) : Rangement compact gain de place pour fruits, légumes, épices et ustensiles.
  - Position Inclinée (135°) : Accès facile en escalier pour exposer vos produits.
  - Position Table Plate (180°) : Se déploie en grande desserte horizontale idéale pour le service à table ou le buffet.

• Structure Métallique Robuste & Paniers Aérés : Acier laqué noir résistant à la rouille avec paniers en maille métallique laissant circuler l'air (parfait pour conserver fruits et légumes frais).

• Ultra Mobile sur 4 Roulettes Pivotantes 360° : Déplacement silencieux d'une pièce à l'autre avec freins de blocage pour une stabilité parfaite.

• Pliable à Plat Sans Outil : Se replie facilement pour le ranger derrière une porte ou dans un placard quand il n'est pas utilisé.""",
            'specifications': {
                'Type': 'Chariot de rangement pliable / Desserte modulable 3 niveaux',
                'Matériau': 'Acier métallique renforcé laqué noir avec paniers en maille aérée',
                'Modularité': '3 positions (Verticale, Inclinée en escalier, Dépliée à plat en table de service)',
                'Mobilité': '4 roulettes pivotantes à 360° avec système de blocage',
                'Usages': 'Cuisine (fruits, légumes, vaisselle), salon, salle de bain, salon de coiffure, bureau',
                'Montage': 'Prêt à l\'emploi / Pliable rapidement sans outil',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'chariot-rangement-pliable-3-niveaux-droit.webp',
            'chariot-rangement-pliable-3-niveaux-table-plate.webp',
            'chariot-rangement-pliable-3-niveaux-incline.webp',
            'chariot-rangement-pliable-3-niveaux-schema-positions.webp',
        ],
        'video': 'products/videos/chariot-rangement-pliable-3-niveaux-metal.mp4',
    }
]


def main():
    print(f"=== DÉBUT IMPORT LOT 35 ({len(ITEMS)} PRODUIT) ===")
    for item in ITEMS:
        d = dict(item['data'])
        brand_slug = d.pop('brand_slug')
        brand_display = d.pop('brand_display', brand_slug.replace('-', ' ').title())
        brand, _ = Brand.objects.get_or_create(
            slug=brand_slug,
            defaults={'name': brand_display}
        )
        cat_slug = d.pop('category_slug')
        cat = Category.objects.filter(slug=cat_slug).first() or Category.objects.first()
        video_rel = item.get('video')

        prod = Product.objects.filter(sku=d['sku']).first()
        if prod:
            for k, v in d.items():
                setattr(prod, k, v)
            prod.brand = brand
            prod.category = cat
            prod.is_active = True
            if video_rel:
                prod.video_file = video_rel
            prod.save()
            print(f"[LOCAL MAJ] {prod.name} ({prod.price} FCFA)")
        else:
            prod = Product.objects.create(
                brand=brand,
                category=cat,
                slug=slugify(d['name'])[:100],
                is_active=True,
                video_file=video_rel if video_rel else '',
                **d
            )
            print(f"[LOCAL CRÉÉ] {prod.name} ({prod.price} FCFA)")

        if video_rel:
            print(f"  [VIDÉO LIÉE] {video_rel}")

        for idx, img_name in enumerate(item['images']):
            rel_path = f"products/{img_name}"
            if not ProductImage.objects.filter(product=prod, image=rel_path).exists():
                ProductImage.objects.create(
                    product=prod,
                    image=rel_path,
                    is_primary=(idx == 0),
                    order=idx,
                    alt_text=f"{prod.name} vue {idx + 1}"
                )
                print(f"  [IMAGE AJOUTÉE] {img_name}")

    print(f"\n=== LOT 35 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")


if __name__ == '__main__':
    main()
