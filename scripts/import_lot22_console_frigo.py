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

MEDIA_DIR = os.path.join(BASE_DIR, 'media', 'products')
os.makedirs(MEDIA_DIR, exist_ok=True)

# Helper Brands
def get_or_create_brand(name, slug, desc):
    b = Brand.objects.filter(slug=slug).first()
    if not b:
        b = Brand.objects.filter(name__iexact=name).first()
    if not b:
        b = Brand.objects.create(name=name, slug=slug, description=desc)
    return b

brand_gamegaga = get_or_create_brand("Gamegaga", "gamegaga", "Consoles portables et univers du rétrogaming nouvelle génération.")
brand_roch = get_or_create_brand("Roch", "roch", "Appareils électroménagers fiables, innovants et robustes.")

# Helper Categories
cat_parent_loisirs = Category.objects.filter(slug="sports-velos-loisirs").first()
cat_gaming = Category.objects.filter(slug="consoles-jeux-video").first()
if not cat_gaming:
    cat_gaming = Category.objects.create(
        name="Consoles & Jeux Vidéo",
        slug="consoles-jeux-video",
        parent=cat_parent_loisirs,
        description="Consoles de jeux rétro portables, manettes et divertissement multimédia."
    )

cat_refrig = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()

PRODUCTS = [
    {
        "name": "Console de Jeux Rétro Portable M25 Gamegaga Écran HD 4.3\" (Plus de 20 000 Jeux)",
        "sku": "CONSOLE-JEUX-RETRO-M25-44K",
        "price": 44000,
        "stock": 25,
        "brand": brand_gamegaga,
        "category": cat_gaming,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047340998_50df0163.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047347114_4c9aa1ce.jpg"
        ],
        "target_img_names": [
            "console-jeux-retro-m25-gamegaga-face.webp",
            "console-jeux-retro-m25-gamegaga-profil.webp"
        ],
        "short_description": "Console de jeux rétro portable M25 Gamegaga avec écran couleur HD 4.3 pouces, double joystick 3D analogique, gâchettes arrières et milliers de jeux cultes préinstallés.",
        "description": """Revivez les plus grands classiques du jeu vidéo partout avec vous grâce à la console portable Gamegaga M25 !
Conçue avec l'ergonomie d'une véritable manette de salon (prise en main bicolore noir & blanc, double joystick 3D analogique fluide et gâchettes L1/L2/R1/R2), elle offre un confort de jeu inégalé pour petits et grands.

Points forts :
- Écran haute définition 4.3 pouces offrant des couleurs éclatantes et un grand angle de vision.
- Émulateur puissant compatible avec plus de 10 plateformes légendaires (PlayStation 1, Arcade, NeoGeo, Game Boy Advance, Super Nintendo, MegaDrive, etc.).
- Plus de 20 000 jeux rétro cultes préinstallés sur carte mémoire microSD fournie (sauvegardes en temps réel possibles).
- Double joystick 3D 360° et croix directionnelle précise pour tous types de jeux (combat, course, aventure, football).
- Batterie rechargeable lithium 3000 mAh assurant 4 à 6 heures de jeu ininterrompu avec recharge rapide Type-C.
- Sortie audio pour écouteurs et haut-parleurs stéréo intégrés puissants.""",
        "specifications": {
            "Modèle": "M25 Video Game Handheld Console",
            "Marque": "Gamegaga",
            "Écran": "4.3 pouces HD IPS antireflet",
            "Contrôles": "Double joystick analogique 3D + Gâchettes arrière + Croix",
            "Jeux inclus": "Plus de 20 000 jeux rétro prêts à jouer",
            "Émulateurs": "PS1, CPS, FBA, NEOGEO, GBA, GBC, GB, SFC, FC, MD, etc.",
            "Batterie": "Lithium polymère 3000 mAh rechargeable (USB-C)",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Réfrigérateur Combiné Roch 246 Litres avec Fontaine à Eau Fraîche Intégrée",
        "sku": "FRIGO-COMBINE-ROCH-246L-FONTAINE-310K",
        "price": 310000,
        "stock": 8,
        "brand": brand_roch,
        "category": cat_refrig,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047436592_a07ba9c3.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047442555_b04f7bef.jpg"
        ],
        "target_img_names": [
            "refrigerateur-combine-roch-246l-fontaine-face.webp",
            "refrigerateur-combine-roch-246l-fontaine-ouvert.webp"
        ],
        "short_description": "Réfrigérateur combiné Roch 246 litres avec distributeur d'eau fraîche en façade, partie inférieure congélateur 4 tiroirs coulissants et finition inox brossé.",
        "description": """Le Réfrigérateur Combiné Roch 246 Litres Nature Fresh avec fontaine intégrée combine à merveille élégance contemporaine, praticité et performance frigorifique tropicalisée.
Son distributeur d'eau fraîche encastré permet de se désaltérer instantanément sans ouvrir la porte, maintenant ainsi le froid intérieur intact et réduisant la consommation électrique.

Points forts :
- Fontaine distributeur d'eau fraîche intégrée sur la porte haute avec réservoir amovible facile à nettoyer.
- Capacité idéale de 246 litres pour une conservation optimale des aliments du quotidien.
- Congélateur bas grand volume équipé de 4 tiroirs coulissants transparents pour ranger viandes, poissons et surgelés séparément.
- Technologie Roch Nature Fresh : régulation thermique constante et maintien de l'humidité naturelle des fruits et légumes.
- Serrure à clé intégrée sur la porte du congélateur pour sécuriser vos réserves.
- Compresseur tropicalisé robuste garanti et conçu pour supporter les fortes chaleurs de Bamako.""",
        "specifications": {
            "Marque": "Roch",
            "Série": "Nature Fresh Series",
            "Capacité totale": "246 Litres",
            "Distributeur": "Fontaine à eau fraîche intégrée en façade (réservoir autonome)",
            "Congélateur": "Bas à 4 grands tiroirs coulissants 4 étoiles",
            "Sécurité": "Serrure à clé intégrée",
            "Finition": "Gris Inox Satiné anti-traces",
            "Garantie": "2 ans"
        }
    }
]

print(f"--- TRAITEMENT DU LOT 22 ({len(PRODUCTS)} PRODUITS) ---")

deployed_products = []

for item in PRODUCTS:
    print(f"\nTraitement de : {item['name']} ({item['price']} FCFA)")
    
    saved_img_names = []
    b64_imgs = []
    for src_path, target_name in zip(item['src_imgs'], item['target_img_names']):
        dest_path = os.path.join(MEDIA_DIR, target_name)
        if os.path.exists(src_path):
            with Image.open(src_path) as im:
                im.convert('RGB').save(dest_path, 'WEBP', quality=92)
            print(f"  [OK WebP] {target_name}")
            saved_img_names.append(target_name)
            with open(dest_path, 'rb') as f:
                b64_imgs.append(base64.b64encode(f.read()).decode('utf-8'))
        else:
            print(f"  [AVERTISSEMENT] Fichier source introuvable : {src_path}")
            if os.path.exists(dest_path):
                saved_img_names.append(target_name)
                with open(dest_path, 'rb') as f:
                    b64_imgs.append(base64.b64encode(f.read()).decode('utf-8'))

    slug = slugify(item['name'])
    product = Product.objects.filter(sku=item['sku']).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()
    
    if not product:
        product = Product(
            name=item['name'],
            slug=slug,
            sku=item['sku'],
            category=item['category'],
            brand=item['brand'],
            price=item['price'],
            sale_price=None,
            stock=item['stock'],
            short_description=item['short_description'],
            description=item['description'],
            specifications=item['specifications'],
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"  [LOCAL CREE] {product.name} ({product.price} FCFA)")
    else:
        product.name = item['name']
        product.category = item['category']
        product.brand = item['brand']
        product.price = item['price']
        product.sale_price = None
        product.stock = item['stock']
        product.short_description = item['short_description']
        product.description = item['description']
        product.specifications = item['specifications']
        product.is_active = True
        product.save()
        print(f"  [LOCAL MIS A JOUR] {product.name} ({product.price} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    for i, img_name in enumerate(saved_img_names):
        ProductImage.objects.create(
            product=product,
            image=f"products/{img_name}",
            is_primary=(i == 0),
            alt_text=f"{item['name']} - Photo {i+1}"
        )
    print(f"  -> {len(saved_img_names)} image(s) attachée(s).")

    deployed_products.append({
        "data": {
            "name": item["name"],
            "sku": item["sku"],
            "brand_slug": item["brand"].slug,
            "category_slug": item["category"].slug,
            "price": item["price"],
            "stock": item["stock"],
            "short_description": item["short_description"],
            "description": item["description"],
            "specifications": item["specifications"]
        },
        "images": list(zip(saved_img_names, b64_imgs))
    })

# Génération du script serveur autonome avec sys.path.insert
server_script_code = f'''# Auto-generated script to deploy Lot 22 on o2switch
import os
import sys
import base64
from decimal import Decimal

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from django.conf import settings
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(settings.MEDIA_ROOT, 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

ITEMS = {repr(deployed_products)}

def deploy():
    print("=== DÉPLOIEMENT LOT 22 SUR O2SWITCH ===")
    
    # Brands helper
    brand_gamegaga = Brand.objects.filter(slug="gamegaga").first()
    if not brand_gamegaga:
        brand_gamegaga = Brand.objects.create(name="Gamegaga", slug="gamegaga", description="Consoles portables et univers du rétrogaming.")
    
    brand_roch = Brand.objects.filter(slug="roch").first() or Brand.objects.first()

    # Category gaming
    cat_parent_loisirs = Category.objects.filter(slug="sports-velos-loisirs").first()
    cat_gaming = Category.objects.filter(slug="consoles-jeux-video").first()
    if not cat_gaming:
        cat_gaming = Category.objects.create(
            name="Consoles & Jeux Vidéo",
            slug="consoles-jeux-video",
            parent=cat_parent_loisirs,
            description="Consoles de jeux rétro portables, manettes et divertissement multimédia."
        )

    cat_refrig = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        if pdata["sku"] == "CONSOLE-JEUX-RETRO-M25-44K":
            brand_obj = brand_gamegaga
            cat_obj = cat_gaming
        else:
            brand_obj = brand_roch
            cat_obj = cat_refrig

        if not product:
            product = Product(
                name=pdata["name"],
                slug=slug,
                sku=pdata["sku"],
                category=cat_obj,
                brand=brand_obj,
                price=pdata["price"],
                sale_price=None,
                stock=pdata["stock"],
                short_description=pdata["short_description"],
                description=pdata["description"],
                specifications=pdata["specifications"],
                is_featured=True,
                is_active=True
            )
            product.save()
            print(f"[SERVEUR CREE] {{product.name}} ({{product.price}} FCFA)")
        else:
            product.name = pdata["name"]
            product.category = cat_obj
            product.brand = brand_obj
            product.price = pdata["price"]
            product.sale_price = None
            product.stock = pdata["stock"]
            product.short_description = pdata["short_description"]
            product.description = pdata["description"]
            product.specifications = pdata["specifications"]
            product.is_active = True
            product.save()
            print(f"[SERVEUR MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

        ProductImage.objects.filter(product=product).delete()
        for i, (img_name, b64_str) in enumerate(item["images"]):
            dest_file = os.path.join(MEDIA_ROOT, img_name)
            with open(dest_file, 'wb') as f:
                f.write(base64.b64decode(b64_str))
            
            ProductImage.objects.create(
                product=product,
                image=f"products/{{img_name}}",
                is_primary=(i == 0),
                alt_text=f"{{product.name}} - Photo {{i+1}}"
            )
            print(f"   -> Image restaurée : {{img_name}}")

    print("\\n=== LOT 22 DÉPLOYÉ AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot22_console_frigo.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
