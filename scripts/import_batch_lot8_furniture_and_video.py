"""
ONIZUKA SHOP - Import Lot 8 : Mobilier de Chambre & Dressing + Vidéo de Démonstration
- Armoire Dressing 3 Portes Blanc avec Miroir Central & 2 Tiroirs (160 000 FCFA)
- Armoire Dressing 3 Portes Noyer / Chêne avec Miroir & 2 Tiroirs (160 000 FCFA)
- Meuble Commode de Rangement 2 Portes & 2 Tiroirs Blanc & Plateau Bois (85 000 FCFA)
- Coiffeuse Simple Moderne avec Miroir, Rangements & Tabouret + VIDÉO RÉELLE (77 000 FCFA)
"""
import os
import sys
import shutil
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.core.files import File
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
    print("📦 IMPORTATION DU LOT 8 : MEUBLES & COIFFEUSE AVEC VIDÉO")
    print("=" * 60)

    # 1. Catégories & Marque
    brand_obj = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand_obj:
        brand_obj = Brand.objects.create(name="Onizuka Confort", slug='onizuka-confort', is_active=True)

    parent_cat, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles & Maison', 'is_active': True, 'order': 4}
    )

    cat_armoires, _ = Category.objects.get_or_create(
        slug='armoires-dressings',
        defaults={'name': 'Armoires & Dressings', 'parent': parent_cat, 'is_active': True, 'order': 1}
    )

    cat_commodes, _ = Category.objects.get_or_create(
        slug='buffets-commodes',
        defaults={'name': 'Buffets & Commodes', 'parent': parent_cat, 'is_active': True, 'order': 2}
    )

    cat_coiffeuses, _ = Category.objects.get_or_create(
        slug='coiffeuses-miroirs',
        defaults={'name': 'Coiffeuses & Miroirs', 'parent': parent_cat, 'is_active': True, 'order': 3}
    )

    # Copie de la vidéo
    video_src = Path(r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880688572_189ba764.mp4")
    video_rel_path = "products/videos/coiffeuse_simple_demo_77k.mp4"
    video_dest = BASE_DIR / 'media' / video_rel_path
    video_dest.parent.mkdir(parents=True, exist_ok=True)
    if video_src.exists():
        shutil.copy2(video_src, video_dest)
        print(f"🎬 Vidéo MP4 copiée vers : {video_rel_path}")

    products_data = [
        {
            'name': "Armoire Dressing 3 Portes Blanc avec Grand Miroir & 2 Tiroirs",
            'slug': "armoire-dressing-3-portes-blanc-miroir-2-tiroirs-160k",
            'sku': "ARM-3P-BLC-160",
            'category': cat_armoires,
            'price': 160000,
            'description': (
                "Grande armoire dressing moderne 3 portes battantes avec finition laquée blanc texturé bois "
                "et médaillons ovales élégants. Équipée d'un grand miroir central biseauté en pied, de serrures "
                "sécurisées, d'une grande penderie pour vêtements longs et de multiples étagères de rangement "
                "spacieuses. En bas au centre, 2 tiroirs coulissants indépendants avec poignées en bois massif "
                "offrent un rangement pratique pour sous-vêtements et accessoires. Fabrication robuste, "
                "design épuré et lumineux idéal pour toute chambre à coucher à Bamako."
            ),
            'short_description': "Armoire dressing 3 portes blanc avec grand miroir central, penderie, étagères et 2 tiroirs.",
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880543438_4ad23de3.jpg", "armoire-3p-blanc-face.webp", "Armoire dressing 3 portes blanc face miroir"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880549651_dad6cbcd.jpg", "armoire-3p-blanc-angle.webp", "Armoire dressing 3 portes blanc vue d'angle"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880555049_7327cd14.jpg", "armoire-3p-blanc-interieur.webp", "Armoire dressing 3 portes blanc intérieur ouvert penderie"),
            ]
        },
        {
            'name': "Armoire Dressing 3 Portes Bois Noyer avec Miroir & 2 Tiroirs",
            'slug': "armoire-dressing-3-portes-noyer-miroir-2-tiroirs-160k",
            'sku': "ARM-3P-NOY-160",
            'category': cat_armoires,
            'price': 160000,
            'description': (
                "Élégante armoire dressing 3 portes battantes en bois foncé façon noyer / chêne royal avec "
                "moulures sculptées classiques. Comprend un grand miroir central en pied avec serrure sécurisée, "
                "un compartiment penderie avec barre transversale pour cintres, des étagères latérales pour linge "
                "plié, et 2 tiroirs centraux inférieurs avec poignées métalliques argentées. Finition bois chaleureuse "
                "et résistante, conçue pour un intérieur prestigieux et un rangement optimal de toute la garde-robe."
            ),
            'short_description': "Armoire dressing 3 portes bois noyer avec miroir central, penderie et 2 tiroirs coulissants.",
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880582501_9433f632.jpg", "armoire-3p-noyer-face.webp", "Armoire dressing 3 portes noyer avec miroir central"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880588448_62dc15bf.jpg", "armoire-3p-noyer-interieur.webp", "Armoire dressing 3 portes noyer intérieur penderie"),
            ]
        },
        {
            'name': "Meuble Commode de Rangement 2 Portes & 2 Tiroirs Blanc & Plateau Bois",
            'slug': "commode-rangement-2-portes-2-tiroirs-blanc-bois-85k",
            'sku': "CMD-2P-BLC-85",
            'category': cat_commodes,
            'price': 85000,
            'description': (
                "Meuble commode bahut de rangement compact et polyvalent à 2 grandes portes battantes et 2 tiroirs "
                "supérieurs indépendants. Façade blanche cannelée moderne rehaussée de poignées boules dorées "
                "haut de gamme et d'un plateau supérieur finition bois naturel. L'intérieur spacieux est agencé "
                "en 4 niveaux d'étagères amovibles, parfait comme meuble d'entrée, rangement de chaussures, vaisselier "
                "ou meuble d'appoint pour salon et chambre. Pieds surélevés ronds pour faciliter le nettoyage du sol."
            ),
            'short_description': "Commode bahut de rangement 2 portes, 2 tiroirs, 4 étagères intérieures et poignées dorées.",
            'is_featured': False,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880610353_c6dbea03.jpg", "commode-2p-blanc-ferme.webp", "Commode de rangement 2 portes blanc et poignées dorées"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880617876_3088271f.jpg", "commode-2p-blanc-ouvert.webp", "Commode rangement 2 portes intérieur étagères chaussures"),
            ]
        },
        {
            'name': "Coiffeuse Simple Moderne avec Grand Miroir, Tiroirs & Tabouret Rembourré",
            'slug': "coiffeuse-simple-moderne-miroir-tiroirs-tabouret-77k",
            'sku': "COIF-SMP-77",
            'category': cat_coiffeuses,
            'price': 77000,
            'description': (
                "Coiffeuse moderne et compacte avec miroir de beauté vertical, meuble de rangement latéral "
                "à étagères ouvertes pour vos parfums, crèmes et maquillage, grand tiroir central avec serrure "
                "à clé pour objets précieux, et caisson inférieur à porte battante. Livrée complète avec son "
                "tabouret assorti rembourré en similicuir doux. Finition bois chêne naturel bicolore ultra-tendance. "
                "Vidéo de démonstration réelle disponible montrant les finitions et la praticité au quotidien."
            ),
            'short_description': "Coiffeuse de chambre complète avec miroir, étagères de maquillage, tiroir à clé et tabouret.",
            'video_file': video_rel_path if video_src.exists() else None,
            'is_featured': True,
            'images': [
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880645195_c16ca5ee.jpg", "coiffeuse-simple-ambiance-1.webp", "Coiffeuse moderne avec miroir et tabouret chêne"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880651610_7d426eac.jpg", "coiffeuse-simple-ambiance-2.webp", "Coiffeuse moderne tiroirs blancs et miroir rond"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880659401_07299161.jpg", "coiffeuse-simple-ambiance-3.webp", "Coiffeuse moderne bicolore blanc chêne et miroir"),
                (r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1795880681488_aabd1ff5.jpg", "coiffeuse-simple-ambiance-4.webp", "Coiffeuse meuble chambre marbre et tabouret"),
            ]
        },
    ]

    for p_data in products_data:
        images_info = p_data.pop('images')
        video_f = p_data.pop('video_file', None)

        product, created = Product.objects.get_or_create(
            sku=p_data['sku'],
            defaults={
                **p_data,
                'brand': brand_obj,
                'sale_price': None,
                'stock': 8,
                'is_active': True,
                'status': 'active',
                'video_file': video_f,
            }
        )

        if not created:
            for k, v in p_data.items():
                setattr(product, k, v)
            product.sale_price = None
            if video_f:
                product.video_file = video_f
            product.save()

        # Images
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
        if product.video_file:
            print(f"   🎥 Vidéo attachée : {product.video_file.name}")

    # Invalidation du cache
    cache.clear()
    print("🧹 Cache vidé avec succès !")
    print("=" * 60)
    print(" Lot 8 importé et prêt pour la vente !")
    print("=" * 60)


if __name__ == '__main__':
    main()
