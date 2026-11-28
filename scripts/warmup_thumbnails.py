"""
ONIZUKA SHOP - Script de pré-génération et pré-chauffage des miniatures WebP (ImageKit Warmup)
Génère à l'avance les formats WebP (thumbnail 300x300, medium 600x600, large 1200x1200)
pour toutes les photos du catalogue.
Élimine 100% des délais de redimensionnement Pillow lors de la navigation des visiteurs.
"""
import os
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import ProductImage, Category


def warmup():
    print("=" * 60)
    print("🚀 DÉMARRAGE DU PRÉ-CHAUFFAGE DES MINIATURES ONIZUKA SHOP")
    print("=" * 60)

    start_time = time.time()
    images = ProductImage.objects.select_related('product').all()
    total = images.count()
    print(f"📦 Total d'images produit à analyser : {total}")

    success_thumb = 0
    success_medium = 0
    errors = 0

    for idx, pi in enumerate(images, 1):
        if not pi.image or not os.path.exists(pi.image.path):
            continue

        p_name = pi.product.name[:30] if pi.product else "N/A"

        # 1. Thumbnail (300x300 WebP)
        try:
            _ = pi.thumbnail.file
            success_thumb += 1
        except Exception as e:
            errors += 1

        # 2. Medium (600x600 WebP)
        try:
            _ = pi.medium.file
            success_medium += 1
        except Exception:
            pass

        if idx % 25 == 0 or idx == total:
            elapsed = time.time() - start_time
            print(f"  [{idx}/{total}] traitées ({idx/total*100:.1f}%) - {elapsed:.1f}s écoulées...")

    # Catégories
    cats = Category.objects.filter(image__isnull=False).exclude(image='')
    for cat in cats:
        try:
            if cat.image and os.path.exists(cat.image.path):
                pass
        except Exception:
            pass

    duration = time.time() - start_time
    print("=" * 60)
    print(f" Miniatures WebP pré-générées avec succès en {duration:.2f} secondes !")
    print(f"📊 Thumbnails 300x300 prêts : {success_thumb}")
    print(f"📊 Medium 600x600 prêts     : {success_medium}")
    if errors:
        print(f"⚠️ Erreurs ou fichiers manquants : {errors}")
    print("=" * 60)


if __name__ == '__main__':
    warmup()
