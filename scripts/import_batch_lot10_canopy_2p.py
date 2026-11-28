"""
ONIZUKA SHOP - Import Lot 10 : Moustiquaire Royale 2 Pieds avec Dôme Arrondi (57 000 FCFA)
"""
import os
import sys
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.core.cache import cache
from shop.models import Category, Brand, Product, ProductImage


def process_image(src_path, dest_name):
    dest_dir = BASE_DIR / 'media' / 'products'
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / dest_name

    with Image.open(src_path) as img:
        img = img.convert('RGB')
        max_dim = 1600
        w, h = img.size
        if max(w, h) > max_dim:
            if w > h:
                new_w = max_dim
                new_h = int(h * (max_dim / w))
            else:
                new_h = max_dim
                new_w = int(w * (max_dim / h))
            img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
        img.save(dest_path, 'WEBP', quality=88)
    return str(dest_path.relative_to(BASE_DIR / 'media')).replace('\\', '/')


def main():
    print("=" * 60)
    print("📦 IMPORTATION DU LOT 10 : MOUSTIQUAIRE ROYALE 2 PIEDS (57 000 FCFA)")
    print("=" * 60)

    brand_obj = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand_obj:
        brand_obj = Brand.objects.create(name="Onizuka Confort", slug='onizuka-confort', is_active=True)

    cat_literie = Category.objects.filter(slug='matelas-literie').first()
    if not cat_literie:
        parent_meuble = Category.objects.filter(slug='meubles-mobilier').first()
        cat_literie = Category.objects.create(
            name="Matelas & Literie",
            slug='matelas-literie',
            parent=parent_meuble,
            is_active=True
        )

    product_data = {
        'name': "Moustiquaire Royale Baldaquin 2 Pieds avec Dôme Arrondi (Haute Couture)",
        'slug': "moustiquaire-royale-baldaquin-2-pieds-dome-arrondi-57k",
        'sku': "MOUST-ROYAL-2P-57",
        'category': cat_literie,
        'price': 57000,
        'addon_label': "Installation professionnelle à domicile (+7 500 FCFA)",
        'addon_price': 7500,
        'description': (
            "Prestigieuse moustiquaire royale baldaquin modèle 2 pieds autoportants renforcés avec élégant dôme supérieur "
            "arrondi et voiles vaporeux double épaisseur brodés de dentelle délicate. Disponible en 5 somptueuses "
            "couleurs : Violet Majestueux, Bleu Turquoise Lagon, Lilas Lavande Doux, Bleu Ciel Pastel et Rose Poudré. "
            "Sa structure 2 pieds au design ingénieux s'intègre harmonieusement contre la tête de lit sans encombrer "
            "les allées de la chambre. Offre un rideau protecteur hermétique impénétrable contre les moustiques tout en "
            "assurant une excellente aération et une ambiance féerique et luxueuse digne des plus grands hôtels. "
            "Option d'installation professionnelle à domicile disponible à Bamako (+7 500 FCFA)."
        ),
        'short_description': "Moustiquaire royale 2 pieds avec dôme supérieur arrondi, dentelle brodée et protection intégrale.",
        'is_featured': True,
        'images': [
            (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881194831_20d74194.jpg", "moustiquaire-royale-2p-violet.webp", "Moustiquaire royale 2 pieds dôme violet"),
            (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881201610_c302645b.jpg", "moustiquaire-royale-2p-turquoise.webp", "Moustiquaire royale 2 pieds turquoise"),
            (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881206902_8d9d2e05.jpg", "moustiquaire-royale-2p-lavande.webp", "Moustiquaire royale 2 pieds lavande doux"),
            (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881213103_3137d72d.jpg", "moustiquaire-royale-2p-bleu-ciel.webp", "Moustiquaire royale 2 pieds bleu ciel"),
            (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881219131_bcbbbd57.jpg", "moustiquaire-royale-2p-rose-poudre.webp", "Moustiquaire royale 2 pieds rose poudré"),
        ]
    }

    images_info = product_data.pop('images')

    product, created = Product.objects.get_or_create(
        sku=product_data['sku'],
        defaults={
            **product_data,
            'brand': brand_obj,
            'sale_price': None,
            'stock': 15,
            'is_active': True,
            'status': 'active',
        }
    )

    if not created:
        for k, v in product_data.items():
            setattr(product, k, v)
        product.sale_price = None
        product.save()

    ProductImage.objects.filter(product=product).delete()
    for idx, (img_src, dest_name, alt) in enumerate(images_info):
        if os.path.exists(img_src):
            rel_img_path = process_image(img_src, dest_name)
            pi = ProductImage.objects.create(
                product=product,
                image=rel_img_path,
                alt_text=alt,
                is_primary=(idx == 0),
                order=idx
            )
            try:
                _ = pi.thumbnail.file
                _ = pi.medium.file
            except Exception:
                pass

    status_str = "CRÉÉ" if created else "MIS À JOUR"
    print(f"✨ [{status_str}] {product.name} | Prix: {product.price:,} FCFA (SKU: {product.sku})")
    if product.addon_label:
        print(f"   ➕ Option 1-clic : {product.addon_label} ({int(product.addon_price):,} FCFA)")

    cache.clear()
    print("🧹 Cache vidé avec succès !")
    print("=" * 60)
    print(" Moustiquaire royale 2 pieds importée avec succès !")
    print("=" * 60)


if __name__ == '__main__':
    main()
