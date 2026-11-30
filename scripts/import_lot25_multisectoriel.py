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

brand_calus = get_or_create_brand("Calus", "calus", "Lampes solaires d'urgence, éclairage autonome et accessoires d'énergie mobile.")
brand_aiwa = get_or_create_brand("Aiwa", "aiwa", "Marque japonaise légendaire de systèmes audio haute fidélité, enceintes de fête et boomers puissants.")
brand_iman = get_or_create_brand("Iman", "iman", "Appareils de petit électroménager robustes, blenders performants et équipement culinaire du quotidien.")

# Helper Categories
cat_solaire = Category.objects.filter(slug="energie-solaire-batteries").first()
cat_boomers = Category.objects.filter(slug="party-box-boomers").first()
cat_petit_elec = Category.objects.filter(slug="petit-electromenager").first()

PRODUCTS = [
    {
        "name": "Lampe Solaire Portable Rechargeable Calus LE-S1 (Crochet Métal & Aimant Puissant)",
        "sku": "LAMPE-SOLAIRE-PORTABLE-CALUS-LES1-7K2",
        "price": 7200,
        "stock": 50,
        "brand": brand_calus,
        "category": cat_solaire,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049298381_5fe739f6.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049291028_917d21b3.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049305553_35c5479d.jpg"
        ],
        "target_img_names": [
            "lampe-solaire-portable-calus-les1-utilisation.webp",
            "lampe-solaire-portable-calus-les1-boite.webp",
            "lampe-solaire-portable-calus-les1-stock.webp"
        ],
        "short_description": "Lampe solaire d'urgence portable et rechargeable Calus LE-S1 avec panneau solaire intégré, batterie 5400mAh, crochet en métal, aimant puissant et 3 modes d'éclairage.",
        "description": """La lampe solaire portable rechargeable Calus LE-S1 est l'accessoire indispensable pour faire face aux délestages et aux coupures de courant à Bamako, ainsi que pour les voyages, campings et chantiers nocturnes.
Dotée d'une double recharge (par son panneau solaire intégré ou via câble USB), elle offre une autonomie prolongée et un éclairage LED blanc éclatant équivalent 100W.

Points forts :
- Double recharge flexible : s'alimente gratuitement à l'énergie solaire grâce à son panneau photovoltaïque supérieur, ou rapidement sur secteur / powerbank via USB.
- Pack batterie haute capacité : 3 cellules rechargeables 1800 mAh intégrées (total 5400 mAh) pour de longues heures d'éclairage continu.
- Fixation universelle 2-en-1 : crochet métallique solide rétractable pour l'accrocher partout (branches, plafonds, tentes) + base magnétique puissante pour la plaquer sur toute surface métallique (capot de voiture, étagères, tôles).
- 3 modes de fonctionnement : pleine puissance (éclairage maximal), mi-puissance (économie d'énergie) et mode veille / arrêt.
- Diffuseur PC Shade antireflet grand angle offrant une répartition douce et homogène de la lumière sans éblouir.
- Format compact, robuste et ultra-léger facile à glisser dans un sac ou une boîte à gants.""",
        "specifications": {
            "Marque": "Calus",
            "Modèle": "LE-S1 Solar Emergency Lamp",
            "Puissance lumineuse": "Équivalent 100W LED grand angle (CRI >80)",
            "Batterie": "Lithium 3 x 1800 mAh (5400 mAh total)",
            "Recharge": "Solaire (panneau intégré) + Port USB (câble inclus)",
            "Modes": "3 modes (Fort / Moyen / Arrêt)",
            "Fixation": "Crochet métal de suspension + Aimant magnétique puissant au dos",
            "Garantie": "6 mois"
        }
    },
    {
        "name": "Boomer Rechargeable Aiwa Party Pulse X10TWS (Effets Lumineux LED RGB & Karaoké)",
        "sku": "BOOMER-RECHARGEABLE-AIWA-PARTY-PULSE-X10TWS-135K",
        "price": 135000,
        "stock": 10,
        "brand": brand_aiwa,
        "category": cat_boomers,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049333197_49089f54.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049338674_b36fa2ad.jpg"
        ],
        "target_img_names": [
            "boomer-rechargeable-aiwa-party-pulse-x10tws-led.webp",
            "boomer-rechargeable-aiwa-party-pulse-x10tws-boutique.webp"
        ],
        "short_description": "Enceinte Party Box nomade rechargeable Aiwa Party Pulse X10TWS avec spectacle lumineux LED RGB multicolore, basses percutantes, technologie Bluetooth TWS et entrée micro karaoké.",
        "description": """Faites monter l'ambiance de vos fêtes, cérémonies et soirées avec le boomer sono rechargeable Aiwa Party Pulse X10TWS !
Doté de haut-parleurs haute fidélité délivrant des basses profondes et des aigus cristallins, il illumine vos espaces grâce à sa façade à effets LED RGB dynamiques synchronisés sur le rythme de votre musique.

Points forts :
- Son puissant Aiwa Signature : basses profondes et acoustique percutante conçue pour sonoriser salons, cours et fêtes en plein air.
- Spectacle lumineux dynamique : bordures et étoiles LED RGB multicolores avec plusieurs jeux de lumière festifs.
- Véritable stéréo sans fil (TWS) : possibilité de coupler deux enceintes Aiwa sans fil pour créer un mur sonore stéréo impressionnant.
- Batterie interne rechargeable haute endurance pour faire la fête partout sans prise secteur.
- Entrée microphone filaire / sans fil avec réglages d'écho pour animer des sessions karaoké endiablées ou faire des annonces.
- Connectivité complète : Bluetooth 5.0 longue portée, port clé USB, lecteur de carte TF/SD, entrée Auxiliaire jack 3.5mm et radio FM.
- Poignée de transport robuste intégrée au sommet pour un transport facile.""",
        "specifications": {
            "Marque": "Aiwa",
            "Modèle": "Party Pulse X10TWS",
            "Type": "Boomer Party Box portable rechargeable",
            "Éclairage": "Spectacle lumineux LED RGB multicolore en façade",
            "Technologie sans fil": "Bluetooth 5.0 + Fonction TWS (True Wireless Stereo)",
            "Karaoké": "Entrée Micro Jack 6.35mm avec contrôle du volume & écho",
            "Lecteurs": "USB MP3, Carte mémoire TF/MicroSD, Aux 3.5mm, Radio FM",
            "Alimentation": "Batterie lithium rechargeable intégrée + Secteur",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Mixeur Blender Électrique Performant 2-en-1 avec Moulin Broyeur d'Épices (Bol 1.5L)",
        "sku": "MIXEUR-BLENDER-2EN1-MOULIN-EPICES-22K5",
        "price": 22500,
        "stock": 30,
        "brand": brand_iman,
        "category": cat_petit_elec,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049408755_ec0b164b.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049401436_e410d6a9.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049416857_b30405f8.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796049422971_20add2df.jpg"
        ],
        "target_img_names": [
            "mixeur-blender-2en1-iman-mm1708.webp",
            "mixeur-blender-2en1-sinboss-so666.webp",
            "mixeur-blender-2en1-iman-mm888.webp",
            "mixeur-blender-2en1-iman-mm144-super.webp"
        ],
        "short_description": "Blender culinaire électrique 2-en-1 puissant avec grand bol gradué 1.5L pour jus et smoothies, plus petit moulin à sec pour moudre piment, café, soumbala et épices.",
        "description": """Le mixeur blender 2-en-1 est l'appareil indispensable de toute cuisine africaine moderne !
Conçu pour mixer, piler, broyer et émulsionner avec rapidité, il est livré avec son grand bol pour boissons et son petit moulin broyeur spécial épices sèches.

Points forts :
- Fonction 2-en-1 polyvalente :
  1. Grand bol blender 1.5L : idéal pour réaliser de délicieux jus de fruits frais (mangue, bissap, gingembre), smoothies onctueux, soupes et sauces tomates.
  2. Moulin sec (grinder) : indispensable pour moudre instantanément piment sec, poivre, graines, café, soumbala, arachides et ail séché.
- Lames robustes en acier inoxydable haute résistance capables de broyer finement tous les ingrédients.
- Moteur puissant et économe : nouvelle technologie réduisant la consommation électrique jusqu'à 40%.
- Sélecteur rotatif ergonomique multi-vitesses avec touche impulsion (Pulse) pour maîtriser la consistance désirée.
- Système de verrouillage sécurisé de la base et pieds ventouses antidérapants pour une stabilité totale durant le mixage.
- Bols amovibles faciles à démonter et laver.""",
        "specifications": {
            "Marque": "Iman / Sinboss (Gamme Premium 2-in-1)",
            "Capacité bol principal": "1.5 Litre gradué",
            "Accessoire inclus": "Petit moulin broyeur d'épices à sec",
            "Lames": "Acier inoxydable 4/6 couteaux haute dureté",
            "Commandes": "Sélecteur de vitesses + Fonction Pulse",
            "Alimentation": "220-240V / 50Hz (Éco-énergétique -40% consommation)",
            "Sécurité": "Verrouillage de sécurité + pieds antidérapants",
            "Garantie": "1 an"
        }
    }
]

print(f"--- TRAITEMENT DU LOT 25 ({len(PRODUCTS)} PRODUITS) ---")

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
server_script_code = f'''# Auto-generated script to deploy Lot 25 on o2switch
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
    print("=== DÉPLOIEMENT LOT 25 SUR O2SWITCH ===")
    
    # Helper Brands
    brand_calus = Brand.objects.filter(slug="calus").first()
    if not brand_calus:
        brand_calus = Brand.objects.create(name="Calus", slug="calus", description="Lampes solaires d'urgence et éclairage autonome.")

    brand_aiwa = Brand.objects.filter(slug="aiwa").first()
    if not brand_aiwa:
        brand_aiwa = Brand.objects.create(name="Aiwa", slug="aiwa", description="Systèmes audio haute fidélité et boomers.")

    brand_iman = Brand.objects.filter(slug="iman").first()
    if not brand_iman:
        brand_iman = Brand.objects.create(name="Iman", slug="iman", description="Petit électroménager et blenders performants.")

    # Helper Categories
    cat_solaire = Category.objects.filter(slug="energie-solaire-batteries").first()
    cat_boomers = Category.objects.filter(slug="party-box-boomers").first()
    cat_petit_elec = Category.objects.filter(slug="petit-electromenager").first()

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        brand_obj = Brand.objects.filter(slug=pdata["brand_slug"]).first() or brand_iman
        cat_obj = Category.objects.filter(slug=pdata["category_slug"]).first() or cat_petit_elec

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

    print("\\n=== LOT 25 DÉPLOYÉ AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot25_multisectoriel.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
