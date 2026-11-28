"""
ONIZUKA SHOP - Import Lot 9 : Tableaux Blancs Magnétiques à Feutre & Moustiquaire Royale 4 Pieds
- Tableau blanc mural 150x100 cm : 60 000 FCFA
- Tableau blanc mural 120x90 cm  : 50 000 FCFA
- Tableau blanc sur trépied 90x60 cm : 60 000 FCFA
- Tableau blanc sur trépied 120x90 cm : 89 000 FCFA
- Moustiquaire royale 4 pieds : 49 000 FCFA (Option installation +7 500 FCFA)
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
    print("📦 IMPORTATION DU LOT 9 : TABLEAUX À FEUTRE & MOUSTIQUAIRE ROYALE")
    print("=" * 60)

    brand_obj = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand_obj:
        brand_obj = Brand.objects.create(name="Onizuka Confort", slug='onizuka-confort', is_active=True)

    # Catégories
    cat_bureau = Category.objects.filter(slug='bureaux-salons-attente').first()
    if not cat_bureau:
        parent_meuble = Category.objects.filter(slug='meubles-mobilier').first()
        cat_bureau = Category.objects.create(
            name="Bureaux & Salons d'Attente",
            slug='bureaux-salons-attente',
            parent=parent_meuble,
            is_active=True
        )

    cat_literie = Category.objects.filter(slug='matelas-literie').first()
    if not cat_literie:
        parent_meuble = Category.objects.filter(slug='meubles-mobilier').first()
        cat_literie = Category.objects.create(
            name="Matelas & Literie",
            slug='matelas-literie',
            parent=parent_meuble,
            is_active=True
        )

    products_data = [
        # 1. Tableau mural 150x100
        {
            'name': "Tableau Blanc Magnétique Mural à Feutre 150x100 cm (Cadre Aluminium)",
            'slug': "tableau-blanc-magnetique-mural-feutre-150x100-cm",
            'sku': "TAB-MUR-150X100",
            'category': cat_bureau,
            'price': 60000,
            'dimensions': "150 x 100 cm",
            'description': (
                "Grand tableau blanc magnétique effaçable à sec 150 x 100 cm conçu pour salles de réunion, "
                "bureaux d'entreprise, écoles, centres de formation et universités à Bamako. Surface laquée "
                "ultra-lisse haute résistance anti-rayures permettant une écriture fluide au feutre et un "
                "effaçage impeccable sans traces fantômes. Cadre en aluminium anodisé élégant avec coins de "
                "sécurité arrondis et auget porte-marqueurs intégré. Compatible avec tous les aimants pour afficher "
                "notes, plannings et documents de travail. Livré avec kit de fixation murale invisible."
            ),
            'short_description': "Tableau blanc magnétique mural 150x100 cm avec cadre aluminium et surface effaçable à sec.",
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881058902_89bed6d0.jpg", "tableau-blanc-mural-150x100-accessoires.webp", "Tableau blanc magnétique mural 150x100 cm"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881052540_9ab358ab.jpg", "tableau-blanc-mural-cadre-alu.webp", "Tableau magnétique mural cadre alu"),
            ]
        },
        # 2. Tableau mural 120x90
        {
            'name': "Tableau Blanc Magnétique Mural à Feutre 120x90 cm (Cadre Aluminium)",
            'slug': "tableau-blanc-magnetique-mural-feutre-120x90-cm",
            'sku': "TAB-MUR-120X90",
            'category': cat_bureau,
            'price': 50000,
            'dimensions': "120 x 90 cm",
            'description': (
                "Tableau blanc magnétique mural effaçable à sec 120 x 90 cm, format standard idéal pour bureaux "
                "individuels, salles de classe, révision à domicile et espaces de coworking. Surface blanche brillante "
                "aimantée assurant un effaçage propre et sans résidu. Cadre robuste en aluminium profilé avec réglette "
                "porte-feutres amovible. Montage facile horizontal ou vertical. Matériel professionnel durable."
            ),
            'short_description': "Tableau blanc magnétique mural 120x90 cm cadre aluminium profilé pour bureau et classe.",
            'is_featured': False,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881052540_9ab358ab.jpg", "tableau-blanc-mural-120x90.webp", "Tableau blanc magnétique mural 120x90 cm"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881058902_89bed6d0.jpg", "tableau-blanc-mural-120x90-kit.webp", "Tableau blanc mural kit complet"),
            ]
        },
        # 3. Tableau sur trépied 90x60
        {
            'name': "Tableau Blanc Magnétique Sur Trépied Réglable 90x60 cm (Chevalet Mobile)",
            'slug': "tableau-blanc-magnetique-trepied-reglable-90x60-cm",
            'sku': "TAB-TRE-90X60",
            'category': cat_bureau,
            'price': 60000,
            'dimensions': "90 x 60 cm",
            'description': (
                "Tableau blanc magnétique sur trépied chevalet réglable en hauteur 90 x 60 cm. Parfaitement mobile "
                "et pliable, idéal pour présentations professionnelles, réunions agiles, conférences, cours particuliers "
                "et brainstorming. Structure en trépied métallique triangulaire ultra-stable avec patins antidérapants. "
                "Barre de fixation supérieure pour bloc de papier paperboard et surface métallique effaçable pour feutres "
                "et aimants. Se replie en quelques secondes pour un transport ou rangement sans encombrement."
            ),
            'short_description': "Tableau blanc mobile sur trépied réglable 90x60 cm pour réunions et présentations.",
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881045460_b4caf4db.jpg", "tableau-blanc-trepied-90x60-accessoires.webp", "Tableau blanc sur trépied 90x60 cm avec feutres"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881070570_e7220c0c.jpg", "tableau-blanc-trepied-chevalet.webp", "Tableau chevalet trépied réglable"),
            ]
        },
        # 4. Tableau sur trépied 120x90
        {
            'name': "Tableau Blanc Magnétique Grand Format Sur Trépied Réglable 120x90 cm",
            'slug': "tableau-blanc-magnetique-grand-format-trepied-120x90-cm",
            'sku': "TAB-TRE-120X90",
            'category': cat_bureau,
            'price': 89000,
            'dimensions': "120 x 90 cm",
            'description': (
                "Tableau blanc magnétique géant 120 x 90 cm monté sur trépied chevalet télescopique renforcé. "
                "Offre une très large surface d'écriture panoramique pour les grandes salles de conférence, séminaires, "
                "ateliers de formation et directions d'entreprise à Bamako. Hauteur réglable avec système de verrouillage "
                "robuste. Cadre aluminium premium, auget de dépose pour brosse et marqueurs. Stable, majestueux et mobile."
            ),
            'short_description': "Grand tableau blanc magnétique panoramique 120x90 cm sur trépied télescopique renforcé.",
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881070570_e7220c0c.jpg", "tableau-blanc-trepied-120x90-panoramique.webp", "Grand tableau blanc sur trépied 120x90 cm"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881045460_b4caf4db.jpg", "tableau-blanc-trepied-zoom.webp", "Tableau blanc trépied détail accessoires"),
            ]
        },
        # 5. Moustiquaire royale 4 pieds
        {
            'name': "Moustiquaire Royale Baldaquin 4 Pieds Inox Haute Couture (Modèles d'Excellence)",
            'slug': "moustiquaire-royale-baldaquin-4-pieds-inox-49k",
            'sku': "MOUST-ROYAL-4P-49",
            'category': cat_literie,
            'price': 49000,
            'addon_label': "Installation professionnelle à domicile (+7 500 FCFA)",
            'addon_price': 7500,
            'description': (
                "Somptueuse moustiquaire royale baldaquin 4 pieds en acier inoxydable haute résistance avec armature "
                "renforcée et draperie double épaisseur brodée. Disponible dans de magnifiques déclinaisons de coloris "
                "royaux : Doré Champagne, Bleu Ciel / Canard, Rose Poudré Pêche, Violet Pourpre et Gris Perle Argenté. "
                "Assure une protection hermétique intégrale et impénétrable contre les moustiques tout en offrant "
                "une circulation d'air douce et aérée. Transforme instantanément votre lit et chambre à coucher en une "
                "suite présidentielle de palace. Option d'installation à domicile disponible à Bamako (+7 500 FCFA)."
            ),
            'short_description': "Moustiquaire royale baldaquin 4 pieds inox, broderies de luxe et protection intégrale.",
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881133269_fdf178f5.jpg", "moustiquaire-royale-dore-champagne.webp", "Moustiquaire royale 4 pieds doré champagne"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881139602_a5b25279.jpg", "moustiquaire-royale-bleu-canard.webp", "Moustiquaire royale 4 pieds bleu canard céleste"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881147243_f52f6af1.jpg", "moustiquaire-royale-rose-poudre.webp", "Moustiquaire royale 4 pieds rose poudré pêche"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881161972_d55c8355.jpg", "moustiquaire-royale-violet-pourpre.webp", "Moustiquaire royale 4 pieds violet pourpre"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795881169072_65e44f48.jpg", "moustiquaire-royale-gris-perle-argent.webp", "Moustiquaire royale 4 pieds gris perle argent"),
            ]
        },
    ]

    for p_data in products_data:
        images_info = p_data.pop('images')

        product, created = Product.objects.get_or_create(
            sku=p_data['sku'],
            defaults={
                **p_data,
                'brand': brand_obj,
                'sale_price': None,
                'stock': 12,
                'is_active': True,
                'status': 'active',
            }
        )

        if not created:
            for k, v in p_data.items():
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
    print(" Lot 9 importé et prêt pour la vente !")
    print("=" * 60)


if __name__ == '__main__':
    main()
