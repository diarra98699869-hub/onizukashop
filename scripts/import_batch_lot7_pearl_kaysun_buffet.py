"""
Script d'importation Lot 7 Onizuka Shop :
- Réfrigérateur 1 Porte Pearl 176L Modèle Japonais Rétro Crème (185 000 FCFA)
- Réfrigérateur Combiné Kaysun 220L Inox Silver Double Porte (235 000 FCFA)
- Buffet / Console / Commode de Rangement 3 Portes Noir Cannelé & Or Prestige (140 000 FCFA)
"""

import os
import sys
import shutil
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Category, Brand, Product, ProductImage

MEDIA_PRODUCTS = BASE_DIR / 'media' / 'products'
MEDIA_PRODUCTS.mkdir(parents=True, exist_ok=True)

USER_UPLOADED_DIR = Path(r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded")

def copy_and_convert_image(src_name, dest_filename):
    dest_path = MEDIA_PRODUCTS / dest_filename
    if dest_path.exists():
        return f"products/{dest_filename}"
    
    src_path = USER_UPLOADED_DIR / src_name
    if src_path.exists():
        try:
            with Image.open(src_path) as img:
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                img.save(dest_path, 'JPEG', quality=90, optimize=True)
            return f"products/{dest_filename}"
        except Exception as e:
            print(f"Erreur conversion {src_name}: {e}")
            shutil.copy2(src_path, dest_path)
            return f"products/{dest_filename}"
    else:
        print(f"Image introuvable dans uploads ({src_path}) et media ({dest_path})")
        return None

def get_or_create_cat(name, parent_slug=None, icon=None):
    slug = slugify(name)
    parent = None
    if parent_slug:
        parent = Category.objects.filter(slug=parent_slug).first()
    
    cat, created = Category.objects.get_or_create(
        slug=slug,
        defaults={
            'name': name,
            'parent': parent,
            'icon': icon or 'shopping-bag',
            'is_active': True,
        }
    )
    if not created and parent and cat.parent != parent:
        cat.parent = parent
        cat.save()
    return cat

def get_or_create_brand(name):
    slug = slugify(name)
    brand, _ = Brand.objects.get_or_create(slug=slug, defaults={'name': name})
    return brand

def create_product(data, image_sources=None):
    slug = slugify(data['name'])
    base_slug = slug
    idx = 1
    while Product.objects.filter(slug=slug).exclude(sku=data['sku']).exists():
        slug = f"{base_slug}-{idx}"
        idx += 1
    
    price = data['price']
    sale_price = None
    if data.get('old_price') and data['old_price'] > price:
        sale_price = price
        regular_price = data['old_price']
    else:
        regular_price = price
    
    product, created = Product.objects.update_or_create(
        sku=data['sku'],
        defaults={
            'name': data['name'],
            'slug': slug,
            'category': data['category'],
            'brand': data.get('brand'),
            'price': regular_price,
            'sale_price': sale_price,
            'stock': data.get('stock', 10),
            'short_description': data.get('short_description', ''),
            'description': data.get('description', ''),
            'specifications': {f"spec_{i}": f for i, f in enumerate(data.get('features', []))},
            'is_featured': data.get('is_featured', False),
            'is_new': True,
            'status': 'in_stock',
            'is_active': True,
        }
    )
    
    if image_sources:
        for i, src in enumerate(image_sources):
            dest_name = f"{data['sku'].lower()}_{i+1}.jpg"
            rel_path = copy_and_convert_image(src, dest_name)
            if rel_path:
                img_obj, img_created = ProductImage.objects.get_or_create(
                    product=product,
                    image=rel_path,
                    defaults={'is_primary': (i == 0), 'order': i, 'alt_text': product.name}
                )
                if i == 0 and not product.images.filter(is_primary=True).exists():
                    img_obj.is_primary = True
                    img_obj.save()

    status_str = "CRÉÉ" if created else "MIS À JOUR"
    displayed_price = sale_price if sale_price else regular_price
    print(f"[{status_str}] {product.name} ({displayed_price:,} FCFA) - SKU: {product.sku}")
    return product

def run_import():
    print("=== DÉBUT IMPORTATION DU LOT 7 (PEARL 176L, KAYSUN 220L, BUFFET CONSOLE) ===")
    
    # Catégories & Marques
    cat_refrig = Category.objects.filter(slug='refrigerateurs-congelateurs').first() or get_or_create_cat("Réfrigérateurs & Congélateurs", icon="refrigerator")
    cat_meubles = Category.objects.filter(slug='meubles-mobilier').first() or get_or_create_cat("Meubles & Mobilier", icon="couch")
    cat_salon = Category.objects.filter(slug='le-salon-sejour').first() or Category.objects.filter(slug='salon-sejour').first() or get_or_create_cat("Le Salon & Séjour", parent_slug=cat_meubles.slug, icon="sofa")

    b_pearl = get_or_create_brand("Pearl")
    b_kaysun = get_or_create_brand("Kaysun")
    b_onizuka = get_or_create_brand("Onizuka Confort")

    # 1. Pearl 176 Litres – 1 porte, modèle japonais (185 000 FCFA)
    create_product({
        "sku": "PEARL-1P-176L-JAPON",
        "name": "Réfrigérateur 1 Porte Pearl 176 Litres Modèle Japonais Rétro Crème (Serrure à Clé)",
        "price": 185000,
        "old_price": 210000,
        "category": cat_refrig,
        "brand": b_pearl,
        "short_description": "Réfrigérateur 176L compact vintage japonais, coloris crème ivoire, compartiment freezer glaçons, serrure intégrée.",
        "description": "L'élégance du design japonais vintage combinée à la robustesse moderne. Le réfrigérateur 1 porte Pearl 176 Litres arbore une sublime finition arrondie coloris crème ivoire rétro, parfaite pour apporter du cachet à votre cuisine, salon ou bureau. Doté d'un compartiment congélateur/freezer interne pour glaçons et surgelés, de clayettes renforcées réglables, d'un grand bac à légumes transparent et d'une serrure à clé au bas de la porte pour sécuriser vos boissons et denrées. Compresseur tropicalisé silencieux et basse consommation.",
        "features": [
            "Marque : Pearl (Gamme Spéciale Japon)",
            "Modèle : 1 Porte 176 Litres Rétro",
            "Capacité totale : 176 Litres",
            "Coloris : Crème / Ivoire vintage aux angles adoucis",
            "Freezer : Compartiment congélateur supérieur fermé intégré",
            "Sécurité : Serrure à clé en façade basse avec jeu de clés",
            "Aménagement : 3 clayettes réglables, bac fraîcheur légumes, balconnets de porte bouteilles",
            "Performance : Compresseur tropicalisé adapté au climat chaud de Bamako",
            "Livraison rapide à domicile par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795876031722_d306f4d3.jpg", "media_1795876025723_263e34ce.jpg"])

    # 2. Kaysun 220 Litres – Réfrigérateur combiné (235 000 FCFA)
    create_product({
        "sku": "KAYSUN-COMB-220L",
        "name": "Réfrigérateur Combiné Kaysun 220 Litres Inox Silver (Double Porte avec Serrure)",
        "price": 235000,
        "old_price": 265000,
        "category": cat_refrig,
        "brand": b_kaysun,
        "short_description": "Réfrigérateur combiné 220L Kaysun Faster Cooling, réfrigérateur haut 132L + congélateur bas 88L à 3 tiroirs, serrure à clé.",
        "description": "La solution de froid idéale et polyvalente pour toute la famille. Le combiné Kaysun 220 Litres assure un refroidissement express et une fraîcheur prolongée grâce à sa technologie Faster Cooling Long Lasting Freshness. Agencement ergonomique : compartiment réfrigérateur supérieur (132L) à hauteur des yeux avec clayettes réglables et éclairage LED zénithal, et compartiment congélateur bas (88L) composé de 3 tiroirs/paniers coulissants avec serrure à clé intégrée. Façade acier inox brossé moderne et silencieux (40dB).",
        "features": [
            "Marque : Kaysun (Original Certifié)",
            "Configuration : Combiné 2 portes (Réfrigérateur 132L haut + Congélateur 88L bas)",
            "Volume total : 220 Litres certifiés",
            "Congélateur : 3 tiroirs et paniers indépendants de congélation rapide",
            "Sécurité : Serrure à clé intégrée sur la porte congélateur",
            "Finition : Inox Silver acier brossé résistant aux traces",
            "Éclairage : Éclairage intérieur LED moderne et plafonnier lumineux",
            "Garantie et livraison offertes à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795876108490_ec7000ad.jpg", "media_1795876084563_1bee948a.jpg"])

    # 3. Buffet, commode, console de rangement 3 portes (140 000 FCFA)
    create_product({
        "sku": "BUFFET-CONSOLE-3P-NOIR-OR-140",
        "name": "Buffet Console Commode de Rangement 3 Portes Noir Cannelé & Médaillon d'Or Prestige",
        "price": 140000,
        "old_price": 170000,
        "category": cat_salon,
        "brand": b_onizuka,
        "short_description": "Meuble d'entrée et buffet de salon 3 portes noir laqué, médaillon concentrique or central, panneaux cannelés et pieds dorés.",
        "description": "Un meuble d'apparat au design magistral pour sublimer votre salon, séjour ou hall d'entrée. Cette console-buffet combine des façades noires laquées cannelées verticales avec un spectaculaire médaillon circulaire central gravé d'anneaux concentriques et rehaussé d'une poignée bijou soleil dorée. Dotée de 3 portes battantes et de compartiments spacieux avec étagères intérieures pour ranger vaisselle, linge de table ou documents. Repose sur un châssis renforcé à traverse et pieds fuseaux métalliques dorés inoxydables.",
        "features": [
            "Type : Buffet bas, meuble console d'entrée et commode de rangement salon",
            "Configuration : 3 grandes portes battantes + étagères intérieures volumineuses",
            "Design sculptural : Médaillon circulaire concentrique central avec bouton bijou or",
            "Finition portes : Panneaux noir laqué cannelé vertical anti-rayures",
            "Piétement : Traverse inférieure et pieds fuseaux biseautés en métal doré or brossé",
            "Plateau supérieur : Surface laquée noire brillante parfaite pour poser vases, cadres et lampes",
            "Usage : Idéal dans un salon, séjour, couloir d'entrée ou salle à manger",
            "Livraison et montage soignés inclus à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795876127115_ca3ca349.jpg"])

    print("\n🎉 === IMPORTATION DU LOT 7 TERMINÉE AVEC SUCCÈS ! ===")

if __name__ == '__main__':
    run_import()
