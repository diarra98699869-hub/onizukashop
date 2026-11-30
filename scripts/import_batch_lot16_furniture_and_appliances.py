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
        "name": "Chaise de Bar et Guichet Moderne Pivotante Réglable en Hauteur",
        "sku": "CHAISE-GUICHET-PIVOTANTE-41K",
        "category_slug": "bureaux-salons-attente",
        "brand_name": "Onizuka Confort",
        "brand_slug": "onizouka-confort",
        "price": 41500,
        "warranty": "1 an",
        "stock": 25,
        "short_description": "Chaise de guichet et tabouret de bar design pivotant à 360°, hauteur réglable par vérin à gaz, piètement chromé circulaire avec repose-pieds ergonomique.",
        "description": """Cette chaise de bar et guichet allie style contemporain, robustesse et confort pour vos comptoirs de réception, guichets d'entreprise, cuisines américaines et bars à Bamako.

Points forts :
- Assise incurvée ergonomique enveloppante offrant un excellent maintien lombaire.
- Hauteur ajustable facilement par commande à levier sous l'assise (vérin pneumatique à gaz haute résistance).
- Rotation libre à 360 degrés ultra-fluide pour une liberté de mouvement totale au comptoir ou guichet.
- Structure métallique tubulaire en acier chromé brillant avec repose-pieds circulaire soudé.
- Large base circulaire lestée équipée d'un joint en caoutchouc anti-dérapant protégeant les carrelages.
- Disponible en plusieurs coloris éclatants (Blanc, Rouge, Bleu, Noir, Jaune, Vert, Orange) faciles à nettoyer d'un simple coup de chiffon.""",
        "specifications": {
            "Marque": "Onizuka Confort",
            "Type de siège": "Chaise de guichet / Tabouret de bar réglable",
            "Rotation": "Pivotante à 360°",
            "Réglage hauteur": "Vérin hydraulique à gaz avec levier de contrôle",
            "Structure et pied": "Acier chromé brillant inoxydable haute résistance",
            "Repose-pieds": "Anneau repose-pieds ergonomique intégré",
            "Sécurité sol": "Base lestée anti-basculement avec joint de protection",
            "Garantie": "1 an",
            "Usage": "Guichets, comptoirs d'accueil, cuisines, bars et salons"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034607002_22a15215.jpg"),
                "target": "chaise-bar-guichet-pivotante-couleurs.webp",
                "is_primary": True,
                "alt": "Chaise de Bar et Guichet Design Pivotante Multicolore"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034574243_d876d259.jpg"),
                "target": "chaise-bar-guichet-pivotante-blanche.webp",
                "is_primary": False,
                "alt": "Chaise de Bar Guichet Blanche Pied Chromé"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034591236_4d2a58dd.jpg"),
                "target": "chaise-bar-guichet-pivotante-bleue.webp",
                "is_primary": False,
                "alt": "Chaise de Bar Guichet Bleue Pied Chromé"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034599386_810128a6.jpg"),
                "target": "chaise-bar-guichet-pivotante-noire.webp",
                "is_primary": False,
                "alt": "Chaise de Bar Guichet Noire Pied Chromé"
            }
        ]
    },
    {
        "name": "Coiffeuse Moderne avec Miroir LED Tactile et Veilleuse Lumineuse",
        "sku": "COIFFEUSE-SIMPLE-LED-118K",
        "category_slug": "coiffeuses-miroirs",
        "brand_name": "Onizuka Confort",
        "brand_slug": "onizouka-confort",
        "price": 118000,
        "warranty": "2 ans",
        "stock": 10,
        "short_description": "Coiffeuse élégante design contemporain avec grand miroir lumineux à cadre LED doré tactile, vitrine striée illuminée, tiroir et caisson de rangement.",
        "description": """La coiffeuse moderne Onizuka Confort apporte une touche de charme et de modernité dans votre chambre à coucher tout en vous offrant un espace de beauté complet et pratique.

Points forts :
- Grand miroir panoramique rétro-éclairé par un ruban LED doré chaleureux activable par bouton tactile en façade.
- Colonne de rangement supérieure avec vitrine striée translucide et éclairage intérieur d'ambiance pour parfums et soins.
- Large plateau de maquillage avec tiroir central discret pour bijoux, pinceaux et cosmétiques.
- Caisson latéral fermé à porte battante et tiroir avec poignées modernes verticales bicolores.
- Finition soignée combinant teintes pastel douces (lilas, mint et bois clair) résistantes aux rayures et faciles à entretenir.""",
        "specifications": {
            "Marque": "Onizuka Confort",
            "Éclairage": "Miroir LED tactile à contour lumineux doré + veilleuse vitrine",
            "Rangements": "Tiroir central + caisson latéral à porte + colonne vitrine",
            "Miroir": "Verre haute clarté anti-déformation",
            "Structure": "Panneaux de particules haute densité mélamine",
            "Pieds": "Pieds métalliques surélevés pour faciliter le nettoyage",
            "Garantie": "2 ans",
            "Dimensions": "Format compact ergonomique adapté à toute chambre"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034639231_58d1c5af.jpg"),
                "target": "coiffeuse-moderne-miroir-led-tactile-118k.webp",
                "is_primary": True,
                "alt": "Coiffeuse Moderne avec Miroir LED Tactile et Veilleuse Lumineuse"
            }
        ]
    },
    {
        "name": "Table à Manger 6 Places en Marbre avec Piètement Design et 6 Chaises",
        "sku": "TABLE-MANGER-6P-MARBRE-325K",
        "category_slug": "salle-a-manger-tables",
        "brand_name": "Onizuka Confort",
        "brand_slug": "onizouka-confort",
        "price": 325000,
        "warranty": "2 ans",
        "stock": 6,
        "short_description": "Ensemble salle à manger complet comprenant une table de luxe avec plateau en marbre poli haute résistance et 6 chaises capitonnées grand confort.",
        "description": """Sublimez votre salle à manger avec cet ensemble de réception 6 places combinant la noblesse du marbre véritable et le raffinement de chaises ergonomiques haut de gamme.

Points forts :
- Plateau rectangulaire en marbre luxueux aux veinures élégantes, traité contre les taches, la chaleur des plats et les rayures.
- Piètement central design ultra-robuste assurant une stabilité parfaite sans gêner l'assise des convives.
- Livrée avec 6 chaises rembourrées recouvertes d'un revêtement doux et résistant avec dossier galbé grand confort.
- Châssis renforcé conçu pour durer des décennies lors des repas de famille et réceptions festives.
- Facile à nettoyer avec un chiffon humide pour conserver son éclat brillant miroir.""",
        "specifications": {
            "Marque": "Onizuka Confort",
            "Capacité": "6 personnes (6 places assises)",
            "Matériau du plateau": "Marbre poli haute densité anti-taches et résistant à la chaleur",
            "Piètement": "Structure centrale métallique et composite renforcée",
            "Chaises": "6 chaises assorties avec assises et dossiers rembourrés",
            "Forme": "Rectangulaire aux angles adoucis",
            "Garantie": "2 ans constructeur",
            "Usage": "Salle à manger, salon de réception, villa de standing"
        },
        "images": [
            {
                "src": os.path.join(EXTRACTED, "table_marbre_6p_06.jpg"),
                "target": "table-a-manger-6-places-marbre-luxe.webp",
                "is_primary": True,
                "alt": "Table à Manger 6 Places Plateau Marbre avec 6 Chaises"
            },
            {
                "src": os.path.join(EXTRACTED, "table_marbre_6p_05.jpg"),
                "target": "table-a-manger-6-places-marbre-angle.webp",
                "is_primary": False,
                "alt": "Ensemble Table Salle à Manger Marbre et Chaises Confort"
            }
        ]
    },
    {
        "name": "Hachoir à Viande Électrique Professionnel BOMA BM-386 (2000W)",
        "sku": "BOMA-BM386-HACHOIR-2000W",
        "category_slug": "petit-electromenager",
        "brand_name": "Boma",
        "brand_slug": "boma",
        "price": 55000,
        "warranty": "1 an",
        "stock": 15,
        "short_description": "Hachoir à viande puissant 2000W BOMA BM-386 avec engrenages en fonte de précision, lames en inox, protection thermique et kit saucisses/kebbé.",
        "description": """Le hachoir à viande électrique BOMA BM-386 (German Design Since 1996) est l'appareil professionnel parfait pour hacher rapidement et sans effort viandes de bœuf, mouton, volaille, poissons et légumes.

Points forts :
- Puissance maximale moteur bloqué de 2000W (Heavy Duty) pour un débit de hachage impressionnant sans blocage.
- Engrenages et raccords en fonte mécanique de précision (Precision casting gear connection) garantissant une longévité extrême.
- Système de sécurité intégré contre la surchauffe et les surcharges électriques (Safety overheat & overload protection).
- Corps compact avec finition inox brossé hygiénique et matériaux alimentaires certifiés (Healthy food grade parts).
- Kit complet d'accessoires inclus : large plateau de chargement supérieur en métal, poussoir ergonomique, 3 grilles de hachage en acier inoxydable (fine, moyenne, grossière) et adaptateurs pour saucisses fraîches et kebbé maison.
- Idéal pour les familles, les fêtes de Tabaski et les petits commerces de restauration.""",
        "specifications": {
            "Marque": "Boma",
            "Modèle": "BM-386",
            "Conception": "German Design (Since 1996)",
            "Puissance nominale / max": "2000W",
            "Matière des engrenages": "Fonte de précision haute résistance",
            "Lames et grilles": "Acier inoxydable alimentaire de qualité supérieure",
            "Sécurité": "Protection anti-surchauffe et anti-surcharge moteur",
            "Accessoires": "Poussoir, 3 disques de hachage, embout à saucisses, kit kebbé",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034691302_608c7d4e.jpg"),
                "target": "hachoir-a-viande-electrique-boma-bm386-2000w.webp",
                "is_primary": True,
                "alt": "Hachoir à Viande Électrique Professionnel BOMA BM-386 2000W"
            }
        ]
    },
    {
        "name": "Four Électrique Grande Capacité 46L Double Porte Star (Rôtissoire & Gril)",
        "sku": "FOUR-STAR-46L-DOUBLE-PORTE",
        "category_slug": "cuisinieres-cuisson",
        "brand_name": "Star",
        "brand_slug": "star",
        "price": 95000,
        "warranty": "1 an",
        "stock": 12,
        "short_description": "Four électrique grande capacité 46 Litres avec double porte battante style français, fonction tournebroche rôtissoire 360°, chaleur tournante et kit complet d'accessoires.",
        "description": """Le grand four électrique Star 46 Litres révolutionne votre cuisine avec son ouverture innovante à double porte battante (French Door) et son volume généreux permettant de cuire facilement de gros poulets rôtis, pâtisseries, pizzas et gratins familiaux.

Points forts :
- Capacité XL familiale de 46 Litres (format 560 x 413 x 349 mm).
- Double porte battante en verre trempé haute isolation thermique offrant un accès panoramique aisé sans encombrer votre plan de travail.
- Fonction rôtissoire motorisée avec tournebroche inox 360° pour des poulets rôtis croustillants et dorés à cœur.
- Modes de cuisson polyvalents : convection naturelle, gril supérieur, chaleur tournante et décongélation.
- Éclairage intérieur puissant pour surveiller la cuisson de vos préparations sans ouvrir le four.
- Thermostat réglable avec précision jusqu'à 250°C et minuterie mécanique avec arrêt automatique et sonnerie de fin de cuisson.
- Kit complet d'accessoires fourni : grille de cuisson inox, lèchefrite émaillée, plateau à pizza rond, broche rôtissoire et poignée d'extraction sécurisée.""",
        "specifications": {
            "Marque": "Star",
            "Modèle": "Double Porte 46L",
            "Capacité": "46 Litres (Format XL)",
            "Système d'ouverture": "Double porte battante (French Door)",
            "Dimensions": "560 mm (L) x 413 mm (P) x 349 mm (H)",
            "Fonctions": "Rôtissoire 360°, Convection, Gril, Pâtisserie",
            "Accessoires inclus": "Tournebroche, Grille, Plaque lèchefrite, Poignée, Plat pizza",
            "Thermostat": "Réglable jusqu'à 250°C avec minuterie",
            "Éclairage intérieur": "Oui",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034771748_861cd814.jpg"),
                "target": "four-electrique-star-46l-double-porte-dimensions.webp",
                "is_primary": True,
                "alt": "Four Électrique 46L Star Double Porte en Situation"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796034765419_ec2a03f7.jpg"),
                "target": "four-electrique-star-46l-double-porte-accessoires.webp",
                "is_primary": False,
                "alt": "Four Électrique 46L Star avec Tous ses Accessoires"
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
    server_script_code = f'''# Auto-generated script for Lot 16 Furniture & Appliances deployment on o2switch server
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
    print("Démarrage du déploiement Lot 16 sur le serveur o2switch...")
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

    print("\\nDéploiement du Lot 16 terminé avec succès sur o2switch !")

if __name__ == '__main__':
    deploy()
'''
    server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot16_furniture_and_appliances.py')
    with open(server_script_path, 'w', encoding='utf-8') as f:
        f.write(server_script_code)
    print(f"\nScript serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} bytes)")

if __name__ == '__main__':
    main()
