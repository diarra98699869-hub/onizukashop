import os
import sys
import base64

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from shop.models import Product

skus = [
    'CHAMBRE-2P-ARM4P-COIFFEUSE-LED',
    'CHAMBRE-2P-CAPITONNE-ROND-525K',
    'CHAMBRE-2P-COLONNES-LED-525K',
    'CHAMBRE-2P-ARCHE-ROYALE-525K'
]

products_data = []

for sku in skus:
    p = Product.objects.filter(sku=sku).first()
    if not p:
        continue
    
    imgs = []
    for pimg in p.images.all():
        img_path = os.path.join(BASE_DIR, 'media', pimg.image.name)
        if os.path.exists(img_path):
            with open(img_path, 'rb') as f:
                b64 = base64.b64encode(f.read()).decode('utf-8')
            imgs.append({
                "target": os.path.basename(pimg.image.name),
                "is_primary": pimg.is_primary,
                "alt": pimg.alt_text,
                "b64": b64
            })

    products_data.append({
        "sku": p.sku,
        "name": p.name,
        "price": int(p.price),
        "video_rel": p.video_file.name if p.video_file else "",
        "short_description": p.short_description,
        "description": p.description,
        "specifications": p.specifications,
        "images": imgs
    })

server_code = f'''# Auto-generated script to deploy the 4 complete bedroom models & videos on o2switch
import os
import sys
import base64
from decimal import Decimal
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from django.conf import settings
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(settings.MEDIA_ROOT, 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

DATA = {repr(products_data)}

def deploy():
    print("Démarrage du déploiement des 4 modèles de chambres et vidéos sur o2switch...")
    brand = Brand.objects.filter(slug="onizouka-luxury-home").first()
    if not brand:
        brand = Brand.objects.create(
            name="Onizouka Luxury Home",
            slug="onizouka-luxury-home",
            description="Mobilier de chambre et ameublement de prestige à Bamako."
        )

    cat = Category.objects.filter(slug="chambre-a-coucher").first() or Category.objects.first()

    for item in DATA:
        slug = slugify(item["name"])
        product = Product.objects.filter(sku=item["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        if not product:
            product = Product(
                name=item["name"],
                slug=slug,
                sku=item["sku"],
                category=cat,
                brand=brand,
                price=item["price"],
                sale_price=None,
                stock=8,
                video_file=item["video_rel"],
                short_description=item["short_description"],
                description=item["description"],
                specifications=item["specifications"],
                is_featured=True,
                is_active=True
            )
            product.save()
            print(f"[SERVEUR CREE] {{product.name}} (SKU: {{product.sku}})")
        else:
            product.name = item["name"]
            product.sku = item["sku"]
            product.category = cat
            product.brand = brand
            product.price = item["price"]
            product.sale_price = None
            product.stock = 8
            product.video_file = item["video_rel"]
            product.short_description = item["short_description"]
            product.description = item["description"]
            product.specifications = item["specifications"]
            product.is_active = True
            product.save()
            print(f"[SERVEUR MIS A JOUR] {{product.name}} (SKU: {{product.sku}})")

        ProductImage.objects.filter(product=product).delete()
        for img in item["images"]:
            dest = os.path.join(MEDIA_ROOT, img["target"])
            with open(dest, 'wb') as f:
                f.write(base64.b64decode(img["b64"]))
            ProductImage.objects.create(
                product=product,
                image=f"products/{{img['target']}}",
                is_primary=img["is_primary"],
                alt_text=img["alt"]
            )
            print(f"  -> Image restaurée : {{img['target']}}")

    print("\\nDéploiement des 4 chambres et vidéos terminé avec succès sur o2switch !")

if __name__ == '__main__':
    deploy()
'''

out_path = os.path.join(BASE_DIR, 'scripts', 'import_server_4_chambres_videos.py')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(server_code)
print(f"Script serveur regénéré : {out_path} ({os.path.getsize(out_path)} octets)")
