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

images_config = [
    {
        "src": os.path.join(USER_UPLOADED, "media_1796038183453_fe067140.jpg"),
        "target": "cuisiniere-gaz-roch-50x50-noir-face.webp",
        "is_primary": True,
        "alt": "Cuisinière à Gaz 4 Feux 50x50 Roch Noire et Inox Face Fermée"
    },
    {
        "src": os.path.join(USER_UPLOADED, "media_1796038191941_4a338385.jpg"),
        "target": "cuisiniere-gaz-roch-50x50-noir-dessus.webp",
        "is_primary": False,
        "alt": "Cuisinière à Gaz Roch 50x50 Table de Cuisson 4 Feux"
    },
    {
        "src": os.path.join(USER_UPLOADED, "media_1796038198273_ba1fff24.jpg"),
        "target": "cuisiniere-gaz-roch-50x50-noir-four.webp",
        "is_primary": False,
        "alt": "Cuisinière Roch 50x50 Intérieur Four Ouvert avec Grille"
    }
]

def main():
    brand = Brand.objects.filter(slug="roch").first()
    if not brand:
        brand = Brand.objects.filter(name="Roch").first()
    if not brand:
        brand = Brand.objects.create(name="Roch", slug="roch", description="Appareils électroménagers Roch.")
    print(f"Marque : {brand.name}")

    cat = Category.objects.filter(slug="cuisinieres-cuisson").first()
    if not cat:
        cat = Category.objects.first()

    name = "Cuisinière à Gaz 4 Feux 50x50 Roch Noire & Inox avec Four"
    sku = "ROCH-CUIS-50X50-NOIR-92K"
    price = 92500
    warranty = "1 an"
    slug = slugify(name)

    short_description = "Cuisinière à gaz 4 feux 50x50 cm Roch avec four intégré, bandeau inox brossé, châssis noir contemporain et couvercle de protection."
    description = """La cuisinière à gaz Roch 50x50 cm noire et inox offre un excellent rapport qualité/prix pour équiper votre cuisine avec un appareil fiable, élégant et économique.

Points forts :
- Table de cuisson à 4 brûleurs à gaz performants avec réglage précis de la flamme.
- Grilles émaillées robustes supportant facilement de grandes casseroles et marmites.
- Grand four à gaz intégré avec sole inférieure pour réussir gâteaux, gratins, poissons et viandes rôties.
- Couvercle supérieur rabattable protégeant la table de cuisson lorsqu'elle n'est pas utilisée.
- Porte du four avec hublot transparent et poignée ergonomique isolante athermique.
- Bandeau de commande supérieur en acier inoxydable brossé avec manettes ergonomiques en façade.
- Châssis noir mat moderne anti-taches et facile d'entretien au quotidien."""

    specifications = {
        "Marque": "Roch",
        "Modèle": "RGC-50x50 Black Series",
        "Dimensions": "50 x 50 x 85 cm (Format compact idéal pour tout espace)",
        "Nombre de feux": "4 feux vifs à gaz",
        "Four": "Four à gaz avec grille métallique chromée incluse",
        "Porte": "Porte avec hublot vitré et poignée isolante",
        "Couvercle": "Couvercle rabattable de protection",
        "Finition": "Corps noir avec panneau de contrôle supérieur en acier inoxydable",
        "Garantie": "1 an constructeur"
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

    ProductImage.objects.filter(product=product).delete()

    server_images = []
    for img_info in images_config:
        src = img_info["src"]
        target_fn = img_info["target"]
        dest = os.path.join(MEDIA_ROOT, target_fn)

        if os.path.exists(src):
            im = Image.open(src)
            im.convert('RGB').save(dest, 'WEBP', quality=90)
            print(f"  Image générée : {target_fn}")

            with open(dest, 'rb') as f:
                b64_img = base64.b64encode(f.read()).decode('utf-8')

            server_images.append({
                "target": target_fn,
                "is_primary": img_info["is_primary"],
                "alt": img_info["alt"],
                "b64": b64_img
            })

            ProductImage.objects.create(
                product=product,
                image=f"products/{target_fn}",
                is_primary=img_info["is_primary"],
                alt_text=img_info["alt"]
            )
        else:
            print(f"  ATTENTION : Image source introuvable : {src}")

    # Generate server script
    server_code = f'''# Auto-generated script for Roch Cooker 92,500 FCFA deployment on o2switch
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

IMAGES_DATA = {repr(server_images)}

def deploy():
    print("Déploiement de la cuisinière Roch 50x50 (92 500 FCFA) sur o2switch...")
    brand = Brand.objects.filter(slug="roch").first()
    if not brand:
        brand = Brand.objects.filter(name="Roch").first()
    if not brand:
        brand = Brand.objects.create(name="Roch", slug="roch", description="Appareils électroménagers Roch.")

    cat = Category.objects.filter(slug="cuisinieres-cuisson").first()
    if not cat:
        cat = Category.objects.first()

    name = "{name}"
    sku = "{sku}"
    price = {price}
    slug = slugify(name)

    for img_info in IMAGES_DATA:
        dest_path = os.path.join(MEDIA_ROOT, img_info["target"])
        with open(dest_path, 'wb') as f:
            f.write(base64.b64decode(img_info["b64"]))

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
            stock=12,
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
        product.stock = 12
        product.short_description = short_desc
        product.description = desc
        product.specifications = specs
        product.is_active = True
        product.save()
        print(f"[SERVEUR MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    for img_info in IMAGES_DATA:
        ProductImage.objects.create(
            product=product,
            image=f"products/{{img_info['target']}}",
            is_primary=img_info["is_primary"],
            alt_text=img_info["alt"]
        )
        print(f"  -> Image restaurée : {{img_info['target']}}")

    print("\\nCuisinière Roch 50x50 noire déployée avec succès !")

if __name__ == '__main__':
    deploy()
'''
    server_path = os.path.join(BASE_DIR, 'scripts', 'import_server_cuisiniere_roch_92k.py')
    with open(server_path, 'w', encoding='utf-8') as f:
        f.write(server_code)
    print(f"Script serveur généré : {server_path}")

if __name__ == '__main__':
    main()
