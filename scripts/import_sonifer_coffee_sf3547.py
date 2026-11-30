import os
import sys
import base64
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(BASE_DIR, 'media', 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

USER_UPLOADED = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded"
SRC_IMG = os.path.join(USER_UPLOADED, "media_1796034997351_3c5e7e57.jpg")
TARGET_IMG = "machine-a-cafe-multicapsules-sonifer-sf3547.webp"
DEST_PATH = os.path.join(MEDIA_ROOT, TARGET_IMG)

def main():
    # 1. Convert image
    if os.path.exists(SRC_IMG):
        im = Image.open(SRC_IMG)
        im.convert('RGB').save(DEST_PATH, 'WEBP', quality=90)
        print(f"Image générée : {TARGET_IMG}")
    else:
        print(f"ATTENTION : Image source introuvable : {SRC_IMG}")

    with open(DEST_PATH, 'rb') as f:
        b64_img = base64.b64encode(f.read()).decode('utf-8')

    # 2. Brand
    brand = Brand.objects.filter(slug="sonifer").first()
    if not brand:
        brand = Brand.objects.filter(name="Sonifer").first()
    if not brand:
        brand = Brand.objects.create(name="Sonifer", slug="sonifer", description="Appareils électroménagers Sonifer.")
    print(f"Marque : {brand.name}")

    # 3. Category
    cat = Category.objects.filter(slug="petit-electromenager").first()
    if not cat:
        cat = Category.objects.first()

    name = "Machine à Café Multi-Capsules 3-en-1 Sonifer SF-3547 (1450W)"
    sku = "SONIFER-SF3547-CAFE-3EN1"
    price = 87500
    warranty = "14 mois"
    slug = slugify(name)

    short_description = "Machine à café multi-capsules 3-en-1 Sonifer SF-3547 1450W compatible Nespresso, Dolce Gusto et café moulu avec chaudière haute stabilité thermique."
    description = """La machine à café multi-fonctionnelle Sonifer SF-3547 est le summum de la polyvalence pour les amateurs de café : elle accepte toutes vos capsules préférées ainsi que le café moulu traditionnel !

Système 3-en-1 universel :
1. Adaptateur pour capsules compatibles Nespresso (ristretto, espresso, lungo).
2. Adaptateur pour capsules compatibles Dolce Gusto (cappuccino, chococino, latte macchiato, thé).
3. Adaptateur pour café moulu traditionnel avec filtre espresso en acier inoxydable.

Points forts :
- Puissance de 1450W avec technologie Upgrade Boiler Heater assurant une température de percolation optimale et constante dès la première tasse.
- 2 touches de sélection automatiques : petite tasse (Espresso) et grande tasse (Lungo).
- Réservoir d'eau transparent amovible d'une grande contenance à l'arrière, facile à remplir et nettoyer.
- Bac récolte-gouttes réglable en hauteur pour accueillir tasses expresso ou grands mugs.
- Arrêt automatique de sécurité et mise en veille économique.
- Design compact et élégant aux lignes modernes noir et rouge carmin."""

    specifications = {
        "Marque": "Sonifer",
        "Modèle": "SF-3547 (Multi-Functional Capsule Coffee Machine)",
        "Système 3-en-1": "Capsules Nespresso + Capsules Dolce Gusto + Café moulu",
        "Puissance nominale": "1450W",
        "Chaudière": "Upgrade Boiler Heater (Température stable haute précision)",
        "Sélections": "Petite tasse (Espresso) & Grande tasse (Lungo)",
        "Réservoir d'eau": "Transparent amovible grande capacité",
        "Pression d'extraction": "Haute pression pour crema dorée",
        "Garantie": "14 mois constructeur"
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
            stock=15,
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
        product.stock = 15
        product.short_description = short_description
        product.description = description
        product.specifications = specifications
        product.is_active = True
        product.save()
        print(f"[MIS A JOUR] {product.name} ({product.price} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    ProductImage.objects.create(
        product=product,
        image=f"products/{TARGET_IMG}",
        is_primary=True,
        alt_text=product.name
    )
    print(f"  -> Image associée : products/{TARGET_IMG}")

    # Server deploy script
    server_code = f'''# Auto-generated script for Sonifer SF-3547 deployment on o2switch server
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
TARGET_IMAGE = "{TARGET_IMG}"

def deploy():
    print("Déploiement de la cafetière Sonifer SF-3547 sur o2switch...")
    brand = Brand.objects.filter(slug="sonifer").first()
    if not brand:
        brand = Brand.objects.filter(name="Sonifer").first()
    if not brand:
        brand = Brand.objects.create(name="Sonifer", slug="sonifer", description="Appareils électroménagers Sonifer.")

    cat = Category.objects.filter(slug="petit-electromenager").first()
    if not cat:
        cat = Category.objects.first()

    name = "{name}"
    sku = "{sku}"
    price = {price}
    slug = slugify(name)

    dest_path = os.path.join(MEDIA_ROOT, TARGET_IMAGE)
    with open(dest_path, 'wb') as f:
        f.write(base64.b64decode(B64_IMAGE))

    product = Product.objects.filter(sku=sku).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()

    short_desc = """{short_description}"""
    desc = """{description}"""
    specs = {repr(specifications)}

    if not product:
        product = Product(
            name=name,
            slug=slug,
            sku=sku,
            category=cat,
            brand=brand,
            price=price,
            sale_price=None,
            stock=15,
            short_description=short_desc,
            description=desc,
            specifications=specs,
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"[SERVEUR CREE] {{product.name}} ({{product.price}} FCFA)")
    else:
        product.name = name
        product.category = cat
        product.brand = brand
        product.price = price
        product.sale_price = None
        product.stock = 15
        product.short_description = short_desc
        product.description = desc
        product.specifications = specs
        product.is_active = True
        product.save()
        print(f"[SERVEUR MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    ProductImage.objects.create(
        product=product,
        image=f"products/{{TARGET_IMAGE}}",
        is_primary=True,
        alt_text=product.name
    )
    print(f"  -> Image restaurée : {{TARGET_IMAGE}}")
    print("\\nMachine à café Sonifer SF-3547 déployée avec succès !")

if __name__ == '__main__':
    deploy()
'''
    server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_sonifer_coffee_sf3547.py')
    with open(server_script_path, 'w', encoding='utf-8') as f:
        f.write(server_code)
    print(f"Script serveur généré : {server_script_path}")

if __name__ == '__main__':
    main()
