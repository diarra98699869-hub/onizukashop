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
    # 1. Colonne de douche Inox Chromé 72 000 FCFA
    {
        'data': {
            'name': "Colonne de Douche Moderne Acier Inoxydable Chromé (Tête Pluie Douce, Douchette Mobile & Douchette Bidet)",
            'sku': 'SANIT-DOUCHE-INOX-72K',
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 72000,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Colonne de douche complète moderne en acier inoxydable chromé : grande tête effet pluie douce, douchette à main mobile réglable, douchette flexible ressort et mitigeur pratique.",
            'description': """Confort & Style dans Votre Salle de Bain : Colonne de Douche Complète Inox Chromé

Offrez-vous une véritable expérience spa à la maison grâce à cette colonne de douche moderne et élégante en acier inoxydable chromé haute résistance.

Points Forts et Équipements :

• Grande Tête de Douche Effet Pluie Douce : Large pommeau rectangulaire offrant un jet enveloppant, relaxant et homogène.

• Douchette à Main Mobile Réglable : Support coulissant ajustable en hauteur pour s'adapter facilement aux adultes comme aux enfants.

• Douchette Jet / Bidet Flexible à Ressort Incluse : Accessoire hygiénique et pratique intégré directement au bloc mitigeur.

• Acier Inoxydable Anti-Corrosion : Finition chromée brillante résistante au calcaire, à l'humidité et au temps.

• Installation Facile : Raccordement mural standard compatible avec les salles de bain modernes.""",
            'specifications': {
                'Type': 'Colonne de douche complète multifonction',
                'Matériau': 'Acier inoxydable haute résistance finition chromée miroir',
                'Pommeau haut': 'Tête large effet pluie douce',
                'Douchette': 'Douchette à main mobile sur barre coulissante réglable',
                'Accessoire inclus': 'Douchette jet hygiénique avec flexible spirale',
                'Installation': 'Murale standard, installation facile',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['colonne-douche-inox-pluie-douce-chromee.webp']
    },
    # 2. Colonne de douche Luxe Dorée Or Brillant JB-10 112 000 FCFA
    {
        'data': {
            'name': "Colonne de Douche Luxe Dorée Or Brillant JB-10 (Tête Carrée Effet Pluie, Douchette & Mitigeur Or)",
            'sku': 'SANIT-DOUCHE-OR-JB10-112K',
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 112000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Colonne de douche haut de gamme finition Or Brillant (modèle JB-10) : grande tête carrée effet pluie, douchette assortie, robinet bec verseur et mitigeur eau chaude/froide en métal doré.",
            'description': """Luxe Royal pour Votre Salle de Bain : Colonne de Douche Dorée JB-10

Transformez votre salle de bain en suite d'hôtel 5 étoiles avec la colonne de douche JB-10 à la finition Or Brillant intégrale. Un mariage parfait entre esthétique prestigieuse et robustesse durable.

Points Forts :

• Finition Or Brillant Prestige : Revêtement doré traité anti-oxydation qui sublime instantanément les carrelages marbre blanc, noir ou beige.

• Large Pommeau Carré Effet Pluie : Jet généreux et apaisant avec picots anti-calcaire faciles à entretenir.

• Ensemble Complet 3 Sorties : Tête de douche pluie + douchette à main carrée sur support réglable + bec verseur inférieur intégré.

• Mitigeur Précis Eau Chaude / Eau Froide : Commande souple et sélecteur intégré pour basculer facilement d'une sortie à l'autre.

• Construction Robuste : Corps métallique lourd de haute qualité pour une longue durée de vie.""",
            'specifications': {
                'Modèle': 'JB-10',
                'Type': 'Colonne de douche complète luxe avec mitigeur',
                'Finition': 'Doré / Or brillant traité anti-corrosion',
                'Sorties d\'eau': '3 sorties (Pommeau pluie carré + Douchette mobile + Bec inférieur)',
                'Pommeau haut': 'Tête carrée large effet pluie anti-calcaire',
                'Mitigeur': 'Mitigeur mécanique eau chaude / eau froide avec inverseur',
                'Installation': 'Murale standard',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['colonne-douche-luxe-doree-or-jb10.webp']
    },
]


def main():
    print(f"=== DÉBUT IMPORT LOT 33 ({len(ITEMS)} PRODUITS) ===")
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
            if not ProductImage.objects.filter(product=prod, image=rel_path).exists():
                ProductImage.objects.create(
                    product=prod,
                    image=rel_path,
                    is_primary=(idx == 0),
                    order=idx,
                    alt_text=f"{prod.name} vue {idx + 1}"
                )
                print(f"  [IMAGE AJOUTÉE] {img_name}")

    print(f"\n=== LOT 33 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")


if __name__ == '__main__':
    main()
