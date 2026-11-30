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

SRC_IMG = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043678101_edf6044a.jpg"
MEDIA_DIR = os.path.join(BASE_DIR, 'media', 'products')
TARGET_IMG_NAME = "bureau-direction-grand-luxe-160cm-creme-anthracite.webp"
DEST_IMG = os.path.join(MEDIA_DIR, TARGET_IMG_NAME)

# Conversion WebP
with Image.open(SRC_IMG) as im:
    im.convert('RGB').save(DEST_IMG, 'WEBP', quality=92)
print(f"[OK] Image convertie : {DEST_IMG}")

# Encodage Base64 pour le script serveur
with open(DEST_IMG, 'rb') as f:
    b64_img = base64.b64encode(f.read()).decode('utf-8')

# Marque et Catégorie
brand = Brand.objects.filter(slug="onizuka-confort").first()
if not brand:
    brand = Brand.objects.filter(name="Onizuka Confort").first()
if not brand:
    brand = Brand.objects.create(name="Onizuka Confort", slug="onizuka-confort", description="Mobilier de bureau et confort haut de gamme.")

cat = Category.objects.filter(slug="bureaux-salons-attente").first()
if not cat:
    cat = Category.objects.filter(slug="meubles-mobilier").first() or Category.objects.first()

product_data = {
    "name": "Bureau de Direction Grand Luxe 160cm avec Caisson Latéral (Design Cannelé Bicolore)",
    "sku": "BUREAU-LUX-160CM-PRESTIGE-225K",
    "price": 225000,
    "stock": 10,
    "short_description": "Bureau exécutif de direction grand luxe 160 cm bicolore crème et gris anthracite texturé, avec panneau frontal cannelé haut de gamme et caisson retour de rangement ergonomique.",
    "description": """Le Bureau de Direction Grand Luxe 160 cm est la pièce maîtresse idéale pour les chefs d'entreprise, directeurs et professionnels exigeants à Bamako souhaitant allier élégance contemporaine, standing élevé et fonctionnalité optimale.

Points forts :
- Grand plateau de travail ergonomique de 160 cm de longueur en finition texturée bois sombre / marbre graphite avec angles arrondis adoucis pour un confort d'appui parfait.
- Façade architecturale prestigieuse avec panneau frontal cannelé (rainures verticales élégantes) apportant une signature visuelle ultra-moderne et raffinée.
- Structure porteuse robuste en finition crème / beige laqué mat noble, résistante à l'usure, aux rayures et facile d'entretien.
- Caisson retour latéral intégré avec grand volume de rangement fermé, tiroirs sécurisés et niche d'accueil pour dossiers, unité centrale ou effets personnels.
- Panneau d'accentuation capitonné bordeaux sur l'arrondi du caisson ajoutant une touche luxueuse inspirée du design italien.
- Passes-câbles intégrés pour un espace de travail toujours ordonné, propre et sans fils apparents.""",
    "specifications": {
        "Modèle": "Executive Director 160 Luxury Series",
        "Longueur": "160 cm",
        "Largeur / Profondeur": "80 cm (largeur plateau)",
        "Hauteur": "75 cm (hauteur ergonomique standard)",
        "Coloris": "Bicolore Crème / Beige & Gris Anthracite Texturé",
        "Panneau frontal": "Cannelé vertical design contemporain",
        "Rangement": "Caisson retour latéral intégré avec tiroirs et niches",
        "Finition": "Mélaminé haute densité thermoformé anti-rayures & inserts capitonnés",
        "Garantie": "2 ans constructeur",
        "Usage": "Bureau de direction, cabinet d'affaires, siège d'entreprise"
    }
}

slug = slugify(product_data["name"])
product = Product.objects.filter(sku=product_data["sku"]).first()
if not product:
    product = Product.objects.filter(slug=slug).first()

if not product:
    product = Product(
        name=product_data["name"],
        slug=slug,
        sku=product_data["sku"],
        category=cat,
        brand=brand,
        price=product_data["price"],
        sale_price=None,
        stock=product_data["stock"],
        short_description=product_data["short_description"],
        description=product_data["description"],
        specifications=product_data["specifications"],
        is_featured=True,
        is_active=True
    )
    product.save()
    print(f"[LOCAL CREE] {product.name} ({product.price} FCFA)")
else:
    product.name = product_data["name"]
    product.category = cat
    product.brand = brand
    product.price = product_data["price"]
    product.sale_price = None
    product.stock = product_data["stock"]
    product.short_description = product_data["short_description"]
    product.description = product_data["description"]
    product.specifications = product_data["specifications"]
    product.is_active = True
    product.save()
    print(f"[LOCAL MIS A JOUR] {product.name} ({product.price} FCFA)")

ProductImage.objects.filter(product=product).delete()
ProductImage.objects.create(
    product=product,
    image=f"products/{TARGET_IMG_NAME}",
    is_primary=True,
    alt_text="Bureau de Direction Grand Luxe 160cm avec Caisson Latéral"
)
print("Image produit associée avec succès.")

# Génération du script de déploiement serveur
server_script_code = f'''# Auto-generated script to deploy Bureau de Direction Grand Luxe 160cm on o2switch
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

IMG_NAME = "{TARGET_IMG_NAME}"
IMG_B64 = "{b64_img}"

PROD_DATA = {repr(product_data)}

def deploy():
    print("Déploiement du Bureau de Direction Grand Luxe 160cm sur o2switch...")
    brand = Brand.objects.filter(slug="onizuka-confort").first()
    if not brand:
        brand = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand:
        brand = Brand.objects.create(name="Onizuka Confort", slug="onizuka-confort", description="Mobilier de bureau et confort haut de gamme.")

    cat = Category.objects.filter(slug="bureaux-salons-attente").first()
    if not cat:
        cat = Category.objects.filter(slug="meubles-mobilier").first() or Category.objects.first()

    slug = slugify(PROD_DATA["name"])
    product = Product.objects.filter(sku=PROD_DATA["sku"]).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()

    if not product:
        product = Product(
            name=PROD_DATA["name"],
            slug=slug,
            sku=PROD_DATA["sku"],
            category=cat,
            brand=brand,
            price=PROD_DATA["price"],
            sale_price=None,
            stock=PROD_DATA["stock"],
            short_description=PROD_DATA["short_description"],
            description=PROD_DATA["description"],
            specifications=PROD_DATA["specifications"],
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"[SERVEUR CREE] {{product.name}} ({{product.price}} FCFA)")
    else:
        product.name = PROD_DATA["name"]
        product.category = cat
        product.brand = brand
        product.price = PROD_DATA["price"]
        product.sale_price = None
        product.stock = PROD_DATA["stock"]
        product.short_description = PROD_DATA["short_description"]
        product.description = PROD_DATA["description"]
        product.specifications = PROD_DATA["specifications"]
        product.is_active = True
        product.save()
        print(f"[SERVEUR MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    dest_path = os.path.join(MEDIA_ROOT, IMG_NAME)
    with open(dest_path, 'wb') as f:
        f.write(base64.b64decode(IMG_B64))

    ProductImage.objects.create(
        product=product,
        image=f"products/{{IMG_NAME}}",
        is_primary=True,
        alt_text="Bureau de Direction Grand Luxe 160cm avec Caisson Latéral"
    )
    print(f"  -> Image restaurée sur le serveur : {{IMG_NAME}}")
    print("\\nDéploiement du bureau de direction 160cm terminé avec succès sur o2switch !")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_bureau_lux_160cm.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)
print(f"Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
