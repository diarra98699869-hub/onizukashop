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
EXTRACTED = os.path.join(BASE_DIR, 'media', 'extracted_frames')

PRODUCTS_CONFIG = [
    {
        "name": "Batterie Lithium LiFePO4 Blue Carbon 5kWh 24V (200Ah)",
        "sku": "BC-5KW-24V-LITHIUM",
        "category_slug": "energie-solaire-batteries",
        "brand_name": "Blue Carbon",
        "brand_slug": "blue-carbon",
        "price": 405000,
        "warranty": "5 ans",
        "stock": 10,
        "short_description": "Batterie solaire lithium LiFePO4 24V 5kWh (200Ah) avec écran LCD de contrôle, BMS industriel haute sécurité et garantie 5 ans constructeur.",
        "description": """La batterie lithium Blue Carbon 5kWh 24V (SSE Sonikara Solar Electro) est la référence haut de gamme en stockage d'énergie solaire pour alimenter habitations, bureaux et commerces à Bamako.

Points forts :
- Capacité nominale de 5 kWh (5000Wh sous 24V / 200Ah).
- Chimie LiFePO4 (Lithium Fer Phosphate) ultra-stable, résistante aux fortes chaleurs sahéliennes sans risque d'emballement thermique.
- Écran LCD digital en façade affichant la tension précise en temps réel (26.3V) et la jauge de niveau de charge.
- BMS (Battery Management System) industriel intégré assurant la protection totale contre les surcharges, décharges profondes, courts-circuits et surchauffes.
- Bornes de connexion renforcées haute intensité avec caches de sécurité amovibles.
- Poignées ergonomiques intégrées et châssis thermo-laqué blanc anti-corrosion.
- Durée de vie exceptionnelle supérieure à 5000 cycles de décharge avec garantie 5 ans.""",
        "specifications": {
            "Marque": "Blue Carbon",
            "Édition": "SSE Sonikara Solar Electro",
            "Modèle": "BCT 5kWh 24V",
            "Technologie": "Lithium Fer Phosphate (LiFePO4 / LFP)",
            "Énergie stockée": "5 kWh (5000Wh)",
            "Tension nominale": "24V (25.6V nominal)",
            "Capacité nominale": "200Ah",
            "Affichage": "Écran numérique LCD rétroéclairé",
            "Sécurité": "BMS intelligent multicouche intégré",
            "Connectique": "Borniers haute intensité avec protection",
            "Garantie": "5 ans constructeur",
            "Durée de vie": "≥ 5000 cycles"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796033854076_dae2cf80.jpg"),
                "target": "batterie-lithium-blue-carbon-5kw-24v.webp",
                "is_primary": True,
                "alt": "Batterie Lithium LiFePO4 Blue Carbon 5kWh 24V"
            }
        ]
    },
    {
        "name": "Machine à Café Espresso NS CA-737 (1.6L / 850W)",
        "sku": "NS-CA737-ESPRESSO",
        "category_slug": "petit-electromenager",
        "brand_name": "NS",
        "brand_slug": "ns",
        "price": 60000,
        "warranty": "1 an",
        "stock": 15,
        "short_description": "Cafetière espresso et cappuccino 1.6L 850W avec buse vapeur en inox, plateau chauffe-tasses et voyants lumineux de fonctionnement.",
        "description": """La machine à café espresso NS CA-737 est l'appareil indispensable pour préparer chez vous ou au bureau des expressos aromatiques, des cafés crèmes onctueux et des cappuccinos dignes des meilleurs salons.

Points forts :
- Réservoir d'eau transparent amovible de 1.6 Litre haute capacité.
- Puissance de chauffe optimale de 850W avec pompe haute pression pour une extraction parfaite des arômes et une crema dorée.
- Buse vapeur orientable en acier inoxydable pour faire mousser le lait à la perfection.
- Commandes ergonomiques en façade avec voyants d'affichage lumineux LED.
- Plateau supérieur chauffe-tasses en métal pour conserver la chaleur de vos tasses.
- Bac d'égouttement amovible facile à nettoyer et porte-filtre métallique à poignée isolante.
- Design élégant combinant noir mat et finitions inox brossé.""",
        "specifications": {
            "Marque": "NS",
            "Modèle": "CA-737",
            "Type d'appareil": "Cafetière Espresso & Cappuccino",
            "Puissance": "850W",
            "Capacité du réservoir": "1.6 Litre",
            "Buse vapeur": "Mousseur de lait orientable en acier inoxydable",
            "Affichage": "Indicateurs lumineux LED en façade",
            "Plateau": "Chauffe-tasses supérieur intégré",
            "Entretien": "Bac récolte-gouttes et filtre amovibles",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796033910701_a47c2277.jpg"),
                "target": "cafetiere-espresso-ns-ca737-16l.webp",
                "is_primary": True,
                "alt": "Cafetière Espresso NS CA-737 1.6L 850W"
            }
        ]
    },
    {
        "name": "Armoire Dressing 4 Portes Moderne Haute Finition",
        "sku": "ARM-4P-MODERNE-225K",
        "category_slug": "armoires-dressings",
        "brand_name": "Onizouka Confort",
        "brand_slug": "onizouka-confort",
        "price": 225000,
        "warranty": "2 ans",
        "stock": 8,
        "short_description": "Grande armoire dressing 4 portes avec penderie spacieuse, étagères de rangement modulables et poignées ergonomiques modernes.",
        "description": """Cette armoire dressing 4 portes au design contemporain sublime votre chambre tout en offrant un volume de rangement exceptionnel pour vos vêtements, draps et accessoires.

Points forts :
- 4 grandes portes ouvrantes avec charnières amorties et poignées design épurées.
- Espace penderie généreux avec barre de suspension renforcée pour robes, costumes et vestes.
- Multiples compartiments étagères profonds pour le linge plié, sacs et chaussures.
- Structure robuste en panneaux de bois mélaminé haute densité résistant à l'usure quotidienne.
- Finition soignée et moderne qui s'intègre harmonieusement dans tout type d'intérieur à Bamako.""",
        "specifications": {
            "Marque": "Onizouka Confort",
            "Nombre de portes": "4 portes battantes",
            "Aménagement intérieur": "Penderie + Étagères de rangement spacieuses",
            "Matériau": "Bois mélaminé haute densité résistant",
            "Charnières": "Fermeture douce et robuste",
            "Garantie": "2 ans",
            "Usage": "Chambre parentale, suite ou chambre d'amis"
        },
        "images": [
            {
                "src": os.path.join(EXTRACTED, "armoire_4p_02.jpg"),
                "target": "armoire-dressing-4-portes-moderne.webp",
                "is_primary": True,
                "alt": "Armoire Dressing 4 Portes Moderne"
            }
        ]
    },
    {
        "name": "Chambre à Coucher Complète 2 Places (Lit 2P + Armoire 4P + Coiffeuse Veilleuse Digitale)",
        "sku": "CHAMBRE-2P-ARM4P-COIFFEUSE-LED",
        "category_slug": "chambre-a-coucher",
        "brand_name": "Onizouka Luxury Home",
        "brand_slug": "onizouka-luxury-home",
        "price": 525000,
        "warranty": "2 ans",
        "stock": 5,
        "short_description": "Ensemble chambre à coucher de luxe 2 places comprenant lit capitonné, armoire 4 portes assortie et coiffeuse moderne avec miroir lumineux veilleuse digitale.",
        "description": """L'ensemble chambre à coucher 2 places Onizouka Luxury Home transforme votre espace de vie en une véritable suite d'hôtel 5 étoiles avec son design raffiné et ses équipements technologiques intégrés.

Composition complète de l'ensemble :
1. Lit 2 places grand confort avec sommier renforcé et magnifique tête de lit rembourrée au design géométrique contemporain.
2. Armoire dressing 4 portes spacieuse coordonnée comprenant compartiment penderie et multiples étagères de rangement profondes.
3. Coiffeuse de luxe moderne équipée d'un miroir avec veilleuse lumineuse digitale tactile (contrôle de l'éclairage LED, affichage numérique et tiroirs de maquillage organisés).
4. Tabouret d'assise et chevets coordonnés.

Points forts :
- Finitions haut de gamme avec matériaux nobles résistants à l'humidité et au climat de Bamako.
- Éclairage LED d'ambiance intégré sur la coiffeuse créant une atmosphère chaleureuse et feutrée.
- Rapport qualité/prix exceptionnel pour une chambre complète prête à poser.""",
        "specifications": {
            "Marque": "Onizouka Luxury Home",
            "Composition": "Lit 2 places + Armoire 4 portes + Coiffeuse digitale + Accessoires",
            "Dimensions lit": "Standard 2 places (160 x 190 cm / 180 x 200 cm)",
            "Tête de lit": "Design capitonné contemporain",
            "Armoire": "4 portes battantes avec penderie et rayonnages",
            "Coiffeuse": "Miroir LED tactile avec veilleuse lumineuse et affichage digital",
            "Garantie": "2 ans constructeur",
            "Style": "Moderne Luxe Hôtelier"
        },
        "images": [
            {
                "src": os.path.join(EXTRACTED, "chambre_vid4_05.jpg"),
                "target": "chambre-a-coucher-2-places-luxe-lit.webp",
                "is_primary": True,
                "alt": "Lit 2 Places Tête Capitonnée Chambre Complète"
            },
            {
                "src": os.path.join(EXTRACTED, "chambre_vid1_20.jpg"),
                "target": "chambre-a-coucher-2-places-armoire-4p.webp",
                "is_primary": False,
                "alt": "Armoire 4 Portes Dressing Chambre Complète"
            },
            {
                "src": os.path.join(EXTRACTED, "chambre_vid1_40.jpg"),
                "target": "chambre-a-coucher-2-places-coiffeuse-led.webp",
                "is_primary": False,
                "alt": "Coiffeuse Moderne avec Miroir Veilleuse Digitale LED"
            }
        ]
    },
    {
        "name": "Mixeur Blender Portable Rechargeable Sonifer SF-8175 (Glaçons & Fruits)",
        "sku": "SONIFER-SF8175-BLENDER",
        "category_slug": "petit-electromenager",
        "brand_name": "Sonifer",
        "brand_slug": "sonifer",
        "price": 25000,
        "warranty": "1 an",
        "stock": 20,
        "short_description": "Blender tasse portable rechargeable USB Sonifer SF-8175 avec 10 lames en inox 304, broyage de glaçons, 18500 tr/min et étanchéité IPX6.",
        "description": """Le blender portable rechargeable Sonifer SF-8175 (SF-8010 Series) est votre compagnon nomade parfait pour mixer des smoothies vitaminés, jus détox, shakes protéinés et boissons glacées n'importe où.

Points forts :
- Bloc de coupe ultra-performant à 10 lames en acier inoxydable 304 capable de broyer les glaçons (Ice Crushing Power).
- Moteur haute vitesse propulsé à 18 500 tours/minute pour une texture ultra-fine et soyeuse en moins de 40 secondes.
- Tasse nomade avec sangle de transport ergonomique et couvercle hermétique étanche IPX6.
- Batterie lithium rechargeable par câble USB universel (sur chargeur téléphone, allume-cigare ou ordinateur portable).
- Matériaux alimentaires garantis sans BPA, faciles à rincer directement sous l'eau courante.
- Compact, léger et idéal pour le sport, le bureau, l'école ou les déplacements à Bamako.""",
        "specifications": {
            "Marque": "Sonifer",
            "Modèle": "SF-8175 / SF-8010 Series",
            "Lames": "10 lames en acier inoxydable 304",
            "Vitesse moteur": "18 500 RPM (tours/minute)",
            "Fonction spéciale": "Broyage de glaçons (Ice Crushing Power)",
            "Alimentation": "Batterie lithium rechargeable USB",
            "Étanchéité": "Certifié IPX6",
            "Format": "Tasse nomade avec sangle de transport",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034315748_81929f44.jpg"),
                "target": "sonifer-blender-portable-sf8175.webp",
                "is_primary": True,
                "alt": "Mixeur Blender Portable Rechargeable Sonifer SF-8175"
            }
        ]
    },
    {
        "name": "Machine à Glaçons Compacte Sonifer SF-6522 (Ice Maker 1.2L)",
        "sku": "SONIFER-SF6522-ICE-MAKER",
        "category_slug": "petit-electromenager",
        "brand_name": "Sonifer",
        "brand_slug": "sonifer",
        "price": 75000,
        "warranty": "1 an",
        "stock": 10,
        "short_description": "Machine à glaçons rapide 1.2L Sonifer SF-6522 produisant 9 glaçons par cycle avec panneau de contrôle LED et pelle à glace incluse.",
        "description": """Fini le manque de glaçons lors des journées chaudes ou des réceptions ! La machine à glaçons Sonifer SF-6522 fabrique de la glace fraîche en un temps record directement sur votre plan de travail.

Points forts :
- Production express de 9 glaçons cylindriques creux par cycle de quelques minutes seulement.
- Réservoir d'eau d'une capacité de 1.2 Litre facile à remplir.
- Panneau de commande électronique intuitif avec voyants LED (indicateur manque d'eau et bac à glaçons plein).
- Puissance énergétique économique de 112W à compresseur silencieux et haute efficacité.
- Couvercle transparent avec hublot pour surveiller la production de glaçons sans ouvrir la machine.
- Livrée avec panier à glaçons amovible et pelle à glace hygiénique.
- Format compact et léger, parfait pour la maison, le salon, le bureau ou les barbecues.""",
        "specifications": {
            "Marque": "Sonifer",
            "Modèle": "SF-6522",
            "Type": "Machine à glaçons automatique (Ice Maker)",
            "Capacité réservoir d'eau": "1.2 Litre",
            "Production par cycle": "9 glaçons en forme d'ogive",
            "Puissance nominale": "112W",
            "Affichage": "Panneau de commande LED indicateur d'état",
            "Accessoires inclus": "Bac amovible et pelle à glaçons",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034348502_56ee8e36.jpg"),
                "target": "machine-a-glacons-sonifer-sf6522.webp",
                "is_primary": True,
                "alt": "Machine à Glaçons Compacte Sonifer SF-6522"
            }
        ]
    },
    {
        "name": "Réfrigérateur Mini Bar Roch 60 Litres Nature Fresh (avec Serrure)",
        "sku": "ROCH-RFR60S-MINIBAR",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 65000,
        "warranty": "1 an",
        "stock": 12,
        "short_description": "Réfrigérateur mini bar 60L Roch Nature Fresh classe A+ ultra-silencieux (39dB) avec compartiment freezer et fermeture à clé.",
        "description": """Le réfrigérateur mini bar Roch 60 Litres (Nature Fresh) allie compacité, froid rapide et consommation électrique ultra-faible pour garder vos boissons et aliments toujours au frais.

Points forts :
- Volume utile optimal de 60 Litres adapté pour les chambres d'hôtel, bureaux, chambres d'étudiants ou salons privés.
- Serrure de sécurité avec clé intégrée sur la porte pour garder vos boissons et encas sous contrôle.
- Compartiment congélateur / freezer supérieur intégré avec bac à glaçons inclus pour glaçons et surgelés rapides.
- Étagère en verre trempé haute résistance et balconnets de porte pratiques pour bouteilles et canettes.
- Classe énergétique A+ super économique (seulement 107 kWh/an) et compresseur tropicalisé fiable face aux baisses de tension.
- Fonctionnement ultra-silencieux à seulement 39 dB.
- Finition gris métallisé moderne avec joint de porte hermétique anti-bactérien.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RFR-60S-I / Nature Fresh",
            "Capacité totale": "60 Litres",
            "Classe énergétique": "A+ Super Économique (107 kWh/an)",
            "Niveau sonore": "39 dB (Ultra silencieux)",
            "Compartiment": "Freezer à glaçons supérieur intégré",
            "Sécurité": "Serrure intégrée avec clé",
            "Régulation": "Régulateur de température réglable",
            "Clayettes": "Étagère en verre trempé haute résistance",
            "Garantie": "1 an constructeur (12 Months Warranty)"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034421414_aa60caa1.jpg"),
                "target": "mini-bar-roch-60-litres-nature-fresh.webp",
                "is_primary": True,
                "alt": "Réfrigérateur Mini Bar Roch 60 Litres Fermé avec Serrure"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034435382_ecd06aa7.jpg"),
                "target": "mini-bar-roch-60-litres-nature-fresh-ouvert.webp",
                "is_primary": False,
                "alt": "Réfrigérateur Mini Bar Roch 60 Litres Intérieur Ouvert"
            }
        ]
    }
]

def main():
    server_data = []

    for item in PRODUCTS_CONFIG:
        # Brand lookup by slug or name
        brand = Brand.objects.filter(slug=item["brand_slug"]).first()
        if not brand:
            brand = Brand.objects.filter(name=item["brand_name"]).first()
        if not brand:
            brand = Brand.objects.create(
                name=item["brand_name"],
                slug=item["brand_slug"],
                description=f"Produits et équipements certifiés {item['brand_name']}."
            )

        # Category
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

        # Clear old images for this product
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
    server_script_code = f'''# Auto-generated script for Lot 15 Multiproducts deployment on o2switch server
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
    print("Démarrage du déploiement Lot 15 sur le serveur o2switch...")
    for item in SERVER_PRODUCTS:
        # Brand lookup by slug or name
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

    print("\\nDéploiement du Lot 15 terminé avec succès sur o2switch !")

if __name__ == '__main__':
    deploy()
'''
    server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot15_multiproducts.py')
    with open(server_script_path, 'w', encoding='utf-8') as f:
        f.write(server_script_code)
    print(f"\nScript serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} bytes)")

if __name__ == '__main__':
    main()
