import os
import sys
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from shop.models import Product

UPLOAD = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded"
VIDEOS_DIR = os.path.join(BASE_DIR, 'media', 'products', 'videos')
os.makedirs(VIDEOS_DIR, exist_ok=True)

# 1. Four electrique (muted)
src_four = os.path.join(BASE_DIR, 'media', 'products', 'four-electrique-star-46l-double-porte.mp4')
dst_four = os.path.join(VIDEOS_DIR, 'four-electrique-star-46l-double-porte.mp4')
if os.path.exists(src_four) and not os.path.exists(dst_four):
    shutil.copy2(src_four, dst_four)

# 2. Armoire 4P
src_arm = os.path.join(UPLOAD, 'media_1796034148897_859695ed.mp4')
dst_arm = os.path.join(VIDEOS_DIR, 'armoire-dressing-4-portes.mp4')
if os.path.exists(src_arm):
    shutil.copy2(src_arm, dst_arm)

# 3. Chambre 2P
src_chambre = os.path.join(UPLOAD, 'media_1796034258862_fa791e12.mp4')
dst_chambre = os.path.join(VIDEOS_DIR, 'chambre-a-coucher-2-places-luxe.mp4')
if os.path.exists(src_chambre):
    shutil.copy2(src_chambre, dst_chambre)

# 4. Table marbre
src_table = os.path.join(UPLOAD, 'media_1796034656379_ec74bde9.mp4')
dst_table = os.path.join(VIDEOS_DIR, 'table-a-manger-marbre-6-places.mp4')
if os.path.exists(src_table):
    shutil.copy2(src_table, dst_table)

VIDEO_MAPPINGS = [
    ("ARM-4P-MODERNE-225K", "products/videos/armoire-dressing-4-portes.mp4"),
    ("CHAMBRE-2P-ARM4P-COIFFEUSE-LED", "products/videos/chambre-a-coucher-2-places-luxe.mp4"),
    ("TABLE-MANGER-6P-MARBRE-325K", "products/videos/table-a-manger-marbre-6-places.mp4"),
    ("FOUR-STAR-46L-DOUBLE-PORTE", "products/videos/four-electrique-star-46l-double-porte.mp4"),
]

def main():
    print("Association des vidéos aux fiches produits...")
    for sku, rel_path in VIDEO_MAPPINGS:
        p = Product.objects.filter(sku=sku).first()
        if p:
            p.video_file = rel_path
            p.save(update_fields=['video_file'])
            print(f" -> Vidéo liée pour [{sku}] {p.name} -> {rel_path}")
        else:
            print(f" -> Produit introuvable pour [{sku}]")

    # Generate server script
    server_script = f'''# Auto-generated script to link product videos on o2switch
import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product

MAPPINGS = {repr(VIDEO_MAPPINGS)}

def deploy():
    print("Liaison des vidéos sur le serveur o2switch...")
    for sku, rel_path in MAPPINGS:
        p = Product.objects.filter(sku=sku).first()
        if p:
            p.video_file = rel_path
            p.save(update_fields=['video_file'])
            print(f" [OK] Vidéo liée pour [{{sku}}] {{p.name}}")
        else:
            print(f" [WARN] Produit {{sku}} introuvable")

if __name__ == '__main__':
    deploy()
'''
    with open(os.path.join(BASE_DIR, 'scripts', 'import_server_link_videos.py'), 'w', encoding='utf-8') as f:
        f.write(server_script)
    print("Script serveur import_server_link_videos.py généré.")

if __name__ == '__main__':
    main()
