# Auto-generated script to link product videos on o2switch
import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product

MAPPINGS = [('ARM-4P-MODERNE-225K', 'products/videos/armoire-dressing-4-portes.mp4'), ('CHAMBRE-2P-ARM4P-COIFFEUSE-LED', 'products/videos/chambre-a-coucher-2-places-luxe.mp4'), ('TABLE-MANGER-6P-MARBRE-325K', 'products/videos/table-a-manger-marbre-6-places.mp4'), ('FOUR-STAR-46L-DOUBLE-PORTE', 'products/videos/four-electrique-star-46l-double-porte.mp4')]

def deploy():
    print("Liaison des vidéos sur le serveur o2switch...")
    for sku, rel_path in MAPPINGS:
        p = Product.objects.filter(sku=sku).first()
        if p:
            p.video_file = rel_path
            p.save(update_fields=['video_file'])
            print(f" [OK] Vidéo liée pour [{sku}] {p.name}")
        else:
            print(f" [WARN] Produit {sku} introuvable")

if __name__ == '__main__':
    deploy()
