# Update clean cropped image for Bureau Compact Dubaï 120cm
import os
import sys
import base64

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.conf import settings

IMG_NAME = 'bureau-compact-dubai-120cm-3-tiroirs-hetre-noir.webp'
B64_DATA = """"""

media_dir = os.path.join(settings.MEDIA_ROOT, 'products')
os.makedirs(media_dir, exist_ok=True)
dest_path = os.path.join(media_dir, IMG_NAME)

with open(dest_path, 'wb') as f:
    f.write(base64.b64decode(B64_DATA))

print(f'[OK] Image rognée et nettoyée mise à jour sur le serveur : {dest_path}')
