import os
import sys

# Setup Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

import base64
from PIL import Image
from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(BASE_DIR, 'media', 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

SRC_IMG = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796033854076_dae2cf80.jpg"
DEST_FILENAME = "batterie-lithium-blue-carbon-5kw-24v.webp"
DEST_PATH = os.path.join(MEDIA_ROOT, DEST_FILENAME)

def main():
    # 1. Convert image to WebP
    if os.path.exists(SRC_IMG):
        img = Image.open(SRC_IMG)
        img.convert('RGB').save(DEST_PATH, 'WEBP', quality=90)
        print(f"Image enregistree en WebP : {DEST_FILENAME}")
    else:
        print(f"ATTENTION : Image introuvable : {SRC_IMG}")

    # 2. Get or create Brand
    brand, _ = Brand.objects.get_or_create(
        name="Blue Carbon",
        defaults={"slug": "blue-carbon", "description": "Batteries solaires lithium LiFePO4 de référence internationale."}
    )
    print(f"Marque : {brand.name}")

    # 3. Get Category
    cat = Category.objects.filter(slug="energie-solaire-batteries").first()
    if not cat:
        cat = Category.objects.first()

    name = "Batterie Lithium LiFePO4 Blue Carbon 5kWh 24V (200Ah)"
    sku = "BC-5KW-24V-LITHIUM"
    price = 405000
    warranty = "5 ans"
    slug = slugify(name)

    short_description = "Batterie solaire lithium LiFePO4 24V 5kWh (200Ah) avec écran digital LCD, BMS industriel haute sécurité et garantie 5 ans."
    description = """La batterie lithium Blue Carbon 5kWh 24V (SSE Sonikara Solar Electro) est la solution de stockage solaire idéale pour sécuriser l'alimentation électrique d'une maison ou d'un commerce face aux coupures d'électricité.

Points forts :
- Capacité énergétique de 5 kWh (5000Wh sous 24V / 200Ah).
- Chimie LiFePO4 (Lithium Fer Phosphate) ultra-stable, résistante aux températures élevées et non inflammable.
- Écran digital de contrôle LCD en façade affichant la tension en temps réel (26.3V) et le niveau de charge.
- Système de gestion de batterie (BMS) intelligent protégeant contre la surcharge, la décharge profonde, les courts-circuits et les surchauffes.
- Bornes de raccordement protégées haute intensité (+ rouge / - noir) avec capots de sécurité.
- Poignées intégrées et châssis robuste thermo-laqué blanc anti-corrosion.
- Durabilité record : plus de 5000 cycles de charge/décharge avec garantie constructeur de 5 ans."""

    specifications = {
        "Marque": "Blue Carbon",
        "Distributeur / Édition": "SSE Sonikara Solar Electro",
        "Modèle": "BCT 5kWh 24V",
        "Technologie": "Lithium Fer Phosphate (LiFePO4 / LFP)",
        "Énergie stockée": "5 kWh (5000Wh)",
        "Tension nominale": "24V (25.6V nominal)",
        "Capacité": "200Ah",
        "Affichage": "Écran numérique LCD (tension et jauge de charge)",
        "Sécurité": "BMS intelligent multicouches intégré",
        "Connectique": "Borniers haute intensité sécurisés",
        "Garantie": "5 ans constructeur",
        "Durée de vie": "≥ 5000 cycles de décharge"
    }

    product = Product.objects.filter(sku=sku).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()

    if not product:
        product = Product(
            name=name,
            slug=slug,
            sku=sku,
            category=cat,
            brand=brand,
            price=price,
            sale_price=None,
            stock=12,
            short_description=short_description,
            description=description,
            specifications=specifications,
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"[CREE] {product.name} ({product.price} FCFA)")
    else:
        product.name = name
        product.category = cat
        product.brand = brand
        product.price = price
        product.sale_price = None
        product.stock = 12
        product.short_description = short_description
        product.description = description
        product.specifications = specifications
        product.is_active = True
        product.save()
        print(f"[MIS A JOUR] {product.name} ({product.price} FCFA)")

    # 4. Product Image
    ProductImage.objects.filter(product=product).delete()
    rel_path = f"products/{DEST_FILENAME}"
    ProductImage.objects.create(
        product=product,
        image=rel_path,
        is_primary=True,
        alt_text=product.name
    )
    print(f"  -> Image associee : {rel_path}")

    # 5. Generate server deployment script
    with open(DEST_PATH, 'rb') as f:
        b64_img = base64.b64encode(f.read()).decode('utf-8')

    server_script = f'''# Auto-generated script for Blue Carbon 5kW 24V Battery deployment on o2switch server
import os
import sys
import base64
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

B64_IMAGE = "{b64_img}"
TARGET_IMAGE = "{DEST_FILENAME}"

def deploy():
    brand, _ = Brand.objects.get_or_create(
        name="Blue Carbon",
        defaults={{"slug": "blue-carbon", "description": "Batteries solaires lithium LiFePO4 de référence internationale."}}
    )
    print(f"Marque : {{brand.name}}")

    dest_path = os.path.join(MEDIA_ROOT, TARGET_IMAGE)
    with open(dest_path, 'wb') as f:
        f.write(base64.b64decode(B64_IMAGE))
    print(f"Image enregistrée : {{TARGET_IMAGE}}")

    cat = Category.objects.filter(slug="energie-solaire-batteries").first()
    if not cat:
        cat = Category.objects.first()

    name = "{name}"
    sku = "{sku}"
    price = {price}
    slug = slugify(name)

    product = Product.objects.filter(sku=sku).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()

    short_description = """{short_description}"""
    description = """{description}"""
    specifications = {repr(specifications)}

    if not product:
        product = Product(
            name=name,
            slug=slug,
            sku=sku,
            category=cat,
            brand=brand,
            price=price,
            sale_price=None,
            stock=12,
            short_description=short_description,
            description=description,
            specifications=specifications,
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"[CREE] {{product.name}} ({{product.price}} FCFA)")
    else:
        product.name = name
        product.category = cat
        product.brand = brand
        product.price = price
        product.sale_price = None
        product.stock = 12
        product.short_description = short_description
        product.description = description
        product.specifications = specifications
        product.is_active = True
        product.save()
        print(f"[MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    ProductImage.objects.create(
        product=product,
        image=f"products/{{TARGET_IMAGE}}",
        is_primary=True,
        alt_text=product.name
    )
    print(f"  -> Image associée : products/{{TARGET_IMAGE}}")
    print("\\nBatterie Blue Carbon 5kWh 24V déployée avec succès sur le serveur !")

if __name__ == '__main__':
    deploy()
'''

    server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_blue_carbon.py')
    with open(server_script_path, 'w', encoding='utf-8') as f:
        f.write(server_script)
    print(f"Script serveur genere : {server_script_path}")

if __name__ == '__main__':
    main()
