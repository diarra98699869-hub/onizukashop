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

PRODUCTS_CONFIG = [
    {
        "name": "Machine à Café Multi-Capsules 3-en-1 Sonifer SF-3547 (1450W)",
        "sku": "SONIFER-SF3547-CAFE-3EN1",
        "category_slug": "petit-electromenager",
        "brand_name": "Sonifer",
        "brand_slug": "sonifer",
        "price": 87500,
        "warranty": "14 mois",
        "stock": 15,
        "short_description": "Machine à café 3-en-1 Sonifer 1450W compatible Nespresso, Dolce Gusto et café moulu, chaudière Upgrade Boiler haute stabilité thermique.",
        "description": """La cafetière multi-fonctionnelle Sonifer SF-3547 révolutionne vos pauses café en s'adaptant à toutes vos envies grâce à son ingénieux système à 3 adaptateurs interchangeables !

Compatibilité universelle 3-en-1 :
1. Adaptateur pour capsules format Nespresso.
2. Adaptateur pour capsules format Nescafé Dolce Gusto.
3. Adaptateur pour café moulu traditionnel avec filtre espresso en inox.

Points forts :
- Puissance d'extraction de 1450W pour une montée en température ultra-rapide et une crema dense.
- Technologie Upgrade Boiler Heater garantissant une température de percolation parfaitement stable.
- Deux sélections de tasses automatiques : Petite tasse (Espresso corsé) et Grande tasse (Lungo aromatique).
- Grand réservoir d'eau transparent amovible pour un remplissage facile.
- Bac égouttoir réglable et amovible adapté aux tasses et grands mugs.
- Design compact et élégant aux finitions noir et rouge bordeaux.""",
        "specifications": {
            "Marque": "Sonifer",
            "Modèle": "SF-3547",
            "Compatibilité": "3-en-1 (Nespresso, Dolce Gusto, Café moulu)",
            "Puissance": "1450W",
            "Technologie": "Upgrade Boiler Heater (Stabilité thermique)",
            "Touches": "Sélection Espresso (court) et Lungo (long)",
            "Réservoir": "Amovible transparent grande capacité",
            "Garantie": "14 mois constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034997351_3c5e7e57.jpg"),
                "target": "machine-a-cafe-multicapsules-sonifer-sf3547.webp",
                "is_primary": True,
                "alt": "Machine à Café Multi-Capsules 3-en-1 Sonifer SF-3547 1450W"
            }
        ]
    },
    {
        "name": "Cuisinière à Gaz 4 Feux 50x50 Roch Allumage Automatique avec Four Multifonction",
        "sku": "ROCH-CUIS-50X50-4FEUX-135K",
        "category_slug": "cuisinieres-cuisson",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 135000,
        "warranty": "1 an",
        "stock": 10,
        "short_description": "Cuisinière à gaz 4 feux 50x50cm Roch avec allumage automatique piezo, grand four à gaz multifonction, couvercle en verre trempé et double vitrage.",
        "description": """La cuisinière à gaz Roch 50x50 cm allie design moderne italien, robustesse turque et performances de cuisson pour préparer facilement tous vos plats du quotidien et vos rôtis de fête.

Points forts :
- Table de cuisson 4 feux à gaz à haut rendement avec grilles émaillées stables et résistantes.
- Allumage automatique électronique intégré (bouton poussoir piezo) pour allumer vos feux sans allumettes en toute sécurité.
- Grand four à gaz multifonction avec brûleur inférieur pour la cuisson et gril supérieur pour gratiner et dorer vos plats.
- Couvercle supérieur rabattable en verre trempé transparent servant de crédence anti-éclaboussures.
- Porte du four avec double vitrage isolant et large poignée tubulaire athermique.
- Finition premium gris métallisé facile d'entretien résistant aux projections et à l'humidité de la cuisine.
- Fabrication de haute qualité : Designed in Italy / Made in Turkey.""",
        "specifications": {
            "Marque": "Roch",
            "Dimensions": "50 x 50 x 85 cm (Format compact optimisé)",
            "Nombre de feux": "4 brûleurs à gaz haute efficacité",
            "Allumage": "Automatique électronique (bouton poussoir piezo)",
            "Type de four": "Four à gaz multifonction avec gril supérieur",
            "Porte du four": "Double vitrage thermique avec hublot panoramique",
            "Couvercle": "Verre trempé rabattable de protection",
            "Conception / Origine": "Designed in Italy / Made in Turkey",
            "Accessoires inclus": "Grille métallique et grand plat lèchefrite émaillé",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796035251219_f0f02af8.jpg"),
                "target": "cuisiniere-gaz-roch-50x50-face-fermee.webp",
                "is_primary": True,
                "alt": "Cuisinière à Gaz 4 Feux 50x50 Roch Face Fermée"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796035279145_98de7171.jpg"),
                "target": "cuisiniere-gaz-roch-50x50-bruleurs-dessus.webp",
                "is_primary": False,
                "alt": "Cuisinière à Gaz Roch 4 Feux Table de Cuisson Relevée"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796035286236_1fe67dfe.jpg"),
                "target": "cuisiniere-gaz-roch-50x50-four-ouvert.webp",
                "is_primary": False,
                "alt": "Four Multifonction Cuisinière Roch Intérieur avec Grille et Plat"
            }
        ]
    }
]

def main():
    server_data = []

    for item in PRODUCTS_CONFIG:
        # Brand lookup
        brand = Brand.objects.filter(slug=item["brand_slug"]).first()
        if not brand:
            brand = Brand.objects.filter(name=item["brand_name"]).first()
        if not brand:
            brand = Brand.objects.create(
                name=item["brand_name"],
                slug=item["brand_slug"],
                description=f"Produits et équipements certifiés {item['brand_name']}."
            )
        print(f"Marque : {brand.name}")

        # Category lookup
        cat = Category.objects.filter(slug=item["category_slug"]).first()
        if not cat:
            cat = Category.objects.first()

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
                stock=item["stock"],
                short_description=item["short_description"],
                description=item["description"],
                specifications=item["specifications"],
                is_featured=True,
                is_active=True
            )
            product.save()
            print(f"[CREE] {product.name} ({product.price} FCFA)")
        else:
            product.name = item["name"]
            product.category = cat
            product.brand = brand
            product.price = item["price"]
            product.sale_price = None
            product.stock = item["stock"]
            product.short_description = item["short_description"]
            product.description = item["description"]
            product.specifications = item["specifications"]
            product.is_active = True
            product.save()
            print(f"[MIS A JOUR] {product.name} ({product.price} FCFA)")

        # Clear and recreate images
        ProductImage.objects.filter(product=product).delete()

        server_images = []
        for img_info in item["images"]:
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

        server_item = {k: v for k, v in item.items() if k != "images"}
        server_item["images"] = server_images
        server_data.append(server_item)

    # Generate server import script
    server_script_code = f'''# Auto-generated script for Lot 17 (Sonifer Coffee SF-3547 & Cooker Roch 50x50) deployment on o2switch server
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

SERVER_PRODUCTS = {repr(server_data)}

def deploy():
    print("Démarrage du déploiement Lot 17 sur le serveur o2switch...")
    for item in SERVER_PRODUCTS:
        brand = Brand.objects.filter(slug=item["brand_slug"]).first()
        if not brand:
            brand = Brand.objects.filter(name=item["brand_name"]).first()
        if not brand:
            brand = Brand.objects.create(
                name=item["brand_name"],
                slug=item["brand_slug"],
                description=f"Produits et équipements certifiés {{item['brand_name']}}."
            )

        cat = Category.objects.filter(slug=item["category_slug"]).first()
        if not cat:
            cat = Category.objects.first()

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
                stock=item["stock"],
                short_description=item["short_description"],
                description=item["description"],
                specifications=item["specifications"],
                is_featured=True,
                is_active=True
            )
            product.save()
            print(f"[SERVEUR CREE] {{product.name}} ({{product.price}} FCFA)")
        else:
            product.name = item["name"]
            product.category = cat
            product.brand = brand
            product.price = item["price"]
            product.sale_price = None
            product.stock = item["stock"]
            product.short_description = item["short_description"]
            product.description = item["description"]
            product.specifications = item["specifications"]
            product.is_active = True
            product.save()
            print(f"[SERVEUR MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

        ProductImage.objects.filter(product=product).delete()

        for img_info in item["images"]:
            target_fn = img_info["target"]
            dest_path = os.path.join(MEDIA_ROOT, target_fn)
            with open(dest_path, 'wb') as f:
                f.write(base64.b64decode(img_info["b64"]))
            
            ProductImage.objects.create(
                product=product,
                image=f"products/{{target_fn}}",
                is_primary=img_info["is_primary"],
                alt_text=img_info["alt"]
            )
            print(f"  -> Image restaurée : {{target_fn}}")

    print("\\nDéploiement du Lot 17 terminé avec succès sur o2switch !")

if __name__ == '__main__':
    deploy()
'''
    server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot17_coffee_and_cooker.py')
    with open(server_script_path, 'w', encoding='utf-8') as f:
        f.write(server_script_code)
    print(f"\nScript serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} bytes)")

if __name__ == '__main__':
    main()
