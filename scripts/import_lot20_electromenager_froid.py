import os
import sys
import base64
import shutil
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

MEDIA_DIR = os.path.join(BASE_DIR, 'media', 'products')
VIDEOS_DIR = os.path.join(MEDIA_DIR, 'videos')
os.makedirs(MEDIA_DIR, exist_ok=True)
os.makedirs(VIDEOS_DIR, exist_ok=True)

# Brands setup
def get_or_create_brand(name, slug, desc):
    b = Brand.objects.filter(slug=slug).first()
    if not b:
        b = Brand.objects.filter(name__iexact=name).first()
    if not b:
        b = Brand.objects.create(name=name, slug=slug, description=desc)
    return b

brand_sharp = get_or_create_brand("Sharp", "sharp", "Électroménager et technologie japonaise de haute fiabilité.")
brand_smart = get_or_create_brand("Smart Technology", "smart-technology", "Appareils électroménagers et rafraîchisseurs d'air innovants.")
brand_vida = get_or_create_brand("VIDA", "vida", "Spécialiste du froid et de la conservation alimentaire tropicalisée.")
brand_pearl = get_or_create_brand("Pearl", "pearl", "Réfrigérateurs américains, congélateurs et électroménager de prestige.")
brand_onizuka = get_or_create_brand("Onizuka Confort", "onizuka-confort", "Mobilier et équipements de confort pour la maison et le bureau.")

# Categories setup
cat_lave_linge = Category.objects.filter(slug="lave-linge-seche-linge").first() or Category.objects.filter(slug="electromenager-cuisine").first()
cat_ventilateurs = Category.objects.filter(slug="ventilateurs").first() or Category.objects.filter(slug="climatisation").first()
cat_refrigerateurs = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()

PRODUCTS = [
    {
        "name": "Machine à Laver Semi-Automatique Sharp 9 kg / 5.5 kg Essorage Aerojet (Double Bac)",
        "sku": "SHARP-LL-9KG-5.5KG-AEROJET-160K",
        "price": 160000,
        "stock": 10,
        "brand": brand_sharp,
        "category": cat_lave_linge,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796045940764_ec98ea0c.jpg"],
        "target_img_names": ["lave-linge-sharp-semi-automatique-9kg-5-5kg-aerojet.webp"],
        "video_src": None,
        "video_target": None,
        "short_description": "Lave-linge semi-automatique double bac Sharp Aerojet, capacité de lavage 9 kg et essorage 5.5 kg, idéal pour les familles nombreuses à Bamako.",
        "description": """La machine à laver semi-automatique Sharp Aerojet est la solution parfaite pour un lavage rapide, puissant et économe en eau et en électricité.
Conçue avec deux bacs indépendants (un bac de lavage de 9 kg et un bac d'essorage centrifuge haute vitesse de 5.5 kg), elle permet de laver et d'essorer deux tournées de linge simultanément pour un gain de temps précieux.

Points forts :
- Capacité généreuse : 9 kg de lavage pour draps, couvertures et vêtements de toute la famille, et 5.5 kg d'essorage ultra-rapide.
- Technologie Sharp Aerojet : flux d'eau multidirectionnel puissant détachant en profondeur tout en préservant les fibres textiles.
- Carrosserie double paroi anti-rouille résistante à l'humidité et aux chocs.
- Minuterie mécanique indépendante pour le lavage et l'essorage, insensible aux coupures ou micro-variations de tension.
- Filtre à peluches haute efficacité démontable et lavable.""",
        "specifications": {
            "Marque": "Sharp",
            "Modèle": "ES-T95AR Aerojet Series",
            "Capacité de lavage": "9.0 kg",
            "Capacité d'essorage": "5.5 kg",
            "Type": "Semi-automatique à 2 bacs (Twin Tub)",
            "Vitesse essorage": "1300 à 1400 tr/min",
            "Corps": "Plastique renforcé anticorrosion et antirouille",
            "Tension": "220-240V / 50Hz",
            "Garantie": "1 an constructeur"
        }
    },
    {
        "name": "Ventilateur Mural Rechargeable 18\" Autonomie 8H avec Télécommande (Modèle RC-1801)",
        "sku": "VENTILATEUR-MURAL-RECHARGEABLE-18P-8H-40K",
        "price": 40000,
        "stock": 25,
        "brand": brand_onizuka,
        "category": cat_ventilateurs,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796045967686_3af68bca.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796045972243_70a1c6f2.jpg"
        ],
        "target_img_names": [
            "ventilateur-mural-rechargeable-18-pouces-telecommande.webp",
            "ventilateur-mural-rechargeable-18-pouces-carton-rc1801.webp"
        ],
        "video_src": None,
        "video_target": None,
        "short_description": "Ventilateur mural rechargeable 18 pouces grande envergure avec télécommande sans fil et batterie intégrée assurant jusqu'à 8 heures d'autonomie sans courant.",
        "description": """Ne subissez plus la chaleur lors des coupures de courant ! Ce ventilateur mural rechargeable de 18 pouces (45 cm) modèle RC-1801 assure un flux d'air puissant et continu tout en libérant totalement l'espace au sol.

Points forts :
- Grande autonomie de 8 heures grâce à sa batterie interne rechargeable haute capacité.
- Télécommande sans fil incluse permettant d'allumer, d'éteindre et de régler les vitesses à distance depuis votre lit ou canapé.
- Tirettes manuelles de commande intégrées en cas d'absence de la télécommande.
- Diamètre 18 pouces avec pales profilées aérodynamiques pour une ventilation efficace et silencieuse.
- Grille de protection métallique sécurisée et oscillation grand angle à 90°.""",
        "specifications": {
            "Modèle": "RC-1801 18\" Rechargeable Wall Fan",
            "Diamètre": "18 pouces (45 cm)",
            "Autonomie batterie": "Jusqu'à 8 heures d'utilisation continue",
            "Contrôle": "Télécommande sans fil infrarouge + tirettes manuelles",
            "Installation": "Fixation murale sécurisée avec support fourni",
            "Vitesses": "3 vitesses (Basse, Moyenne, Haute)",
            "Alimentation": "Secteur 220V + Batterie rechargeable interne",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Rafraîchisseur d'Air & Humidificateur Rechargeable Smart Technology 40 Litres (avec Télécommande)",
        "sku": "HUMIDIFICATEUR-RECHARGEABLE-40L-SMART-TECH-135K",
        "price": 135000,
        "stock": 15,
        "brand": brand_smart,
        "category": cat_ventilateurs,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046049460_465694c2.jpg"],
        "target_img_names": ["humidificateur-rafraichisseur-rechargeable-40l-smart-tech.webp"],
        "video_src": None,
        "video_target": None,
        "short_description": "Rafraîchisseur d'air évaporatif rechargeable 40 litres Smart Technology avec télécommande, compartiment à glace et fonctionnement autonome sur batterie.",
        "description": """Le rafraîchisseur d'air et humidificateur rechargeable Smart Technology 40 Litres est l'alternative économique et écologique idéale au climatiseur traditionnel. Grâce à son système évaporatif par ruissellement d'eau fraîche et de glaçons, il fait baisser la température ressentie de 4 à 8°C tout en purifiant l'air ambiant.
Sa batterie rechargeable intégrée vous assure une fraîcheur salvatrice même lors des pires délestages d'électricité à Bamako.

Points forts :
- Fonctionnement hybride : sur secteur 220V ou sur batterie rechargeable intégrée.
- Réservoir de 40 litres garantissant une autonomie de brumisation fraîche de plus de 24 heures.
- Compartiment supérieur pour blocs réfrigérants / glaçons pour un effet 'glacier' instantané.
- Télécommande sans fil et écran digital tactile en façade.
- Roulettes pivotantes 360° pour le déplacer facilement d'une pièce à l'autre.""",
        "specifications": {
            "Marque": "Smart Technology",
            "Capacité réservoir": "40 Litres",
            "Fonctionnalité": "Rechargeable sur batterie interne + Secteur",
            "Commandes": "Télécommande sans fil + panneau tactile",
            "Orientation": "Oscillation automatique des volets horizontaux & verticaux",
            "Mobilité": "4 roulettes robustes multidirectionnelles",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Rafraîchisseur d'Air & Humidificateur Grand Débit 70 Litres avec Télécommande",
        "sku": "HUMIDIFICATEUR-70L-TELECOMMANDE-120K",
        "price": 120000,
        "stock": 15,
        "brand": brand_smart,
        "category": cat_ventilateurs,
        "src_imgs": [
            r"c:\Censure\OnizoukShop\media\extracted_frames\hum70_v2_f1.jpg",
            r"c:\Censure\OnizoukShop\media\extracted_frames\hum70_v1_f1.jpg"
        ],
        "target_img_names": [
            "humidificateur-rafraichisseur-air-70l-telecommande.webp",
            "humidificateur-rafraichisseur-air-70l-vue-2.webp"
        ],
        "video_src": r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046069219_a7479ef5.mp4",
        "video_target": "humidificateur-70l-demo.mp4",
        "short_description": "Rafraîchisseur d'air puissant 70 litres avec télécommande, débit d'air haute performance pour grands salons, bureaux, boutiques et terrasses couvertes.",
        "description": """Ce puissant rafraîchisseur d'air évaporatif de 70 litres a été conçu pour délivrer un volume d'air frais massif dans les grands espaces intérieurs ou semi-ouverts. Son immense cuve de 70 litres permet un fonctionnement continu pendant plusieurs jours sans réapprovisionnement fréquent.

Points forts :
- Capacité géante de 70 litres avec indicateur visuel de niveau d'eau en façade.
- Grande turbine ventilatrice projetant un flux d'air frais longue portée (jusqu'à 12 mètres).
- Panneaux évaporatifs alvéolaires 3 faces en nid d'abeille haute efficacité thermique.
- Télécommande sans fil incluse pour régler les 3 allures de ventilation et la minuterie.
- Économique : consomme jusqu'à 80% d'électricité en moins qu'un climatiseur classique.""",
        "specifications": {
            "Capacité": "70 Litres d'eau",
            "Débit d'air": "Grand volume (pièces jusqu'à 50-60 m²)",
            "Accessoires": "Télécommande sans fil incluse",
            "Filtres": "Filtres nids d'abeille lavables haute rétention",
            "Consommation": "Faible consommation énergétique",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Réfrigérateur Combiné VIDA 295 Litres Moitié-Moitié (Congélateur Bas à Tiroirs)",
        "sku": "FRIGO-COMBINE-VIDA-295L-MOITIE-MOITIE-270K",
        "price": 270000,
        "stock": 8,
        "brand": brand_vida,
        "category": cat_refrigerateurs,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046159708_d4e472d7.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046141627_f9c02be3.jpg"
        ],
        "target_img_names": [
            "refrigerateur-combine-vida-295l-face.webp",
            "refrigerateur-combine-vida-295l-ouvert.webp"
        ],
        "video_src": None,
        "video_target": None,
        "short_description": "Réfrigérateur combiné 295L VIDA modèle 50/50 moitié-moitié, partie haute réfrigérateur et partie basse grand congélateur 4 tiroirs avec serrure.",
        "description": """Le Réfrigérateur Combiné VIDA 295 Litres 'Moitié-Moitié' est spécialement pensé pour les familles qui ont autant besoin d'un vrai congélateur que d'un espace réfrigérateur.
Sa partie inférieure est composée d'un authentique congélateur 4 étoiles doté de 4 grands tiroirs transparents indépendants, permettant de stocker viandes, poissons et surgelés sans aucun mélange d'odeurs.

Points forts :
- Capacité totale 295 litres avec répartition équilibrée 50% réfrigérateur / 50% congélateur.
- Congélateur bas à 4 grands tiroirs coulissants indépendants pour une organisation parfaite.
- Réfrigérateur haut avec clayettes en verre sécurit réglables, balconnet pour grandes bouteilles et grand bac à légumes.
- Serrure à clé intégrée sur la porte pour sécuriser vos denrées.
- Moteur tropicalisé conçu pour résister aux chaleurs intenses et classe d'efficacité énergétique A+.""",
        "specifications": {
            "Marque": "VIDA",
            "Modèle": "VIDA 295 L Combi Series",
            "Capacité totale": "295 Litres",
            "Configuration": "Combiné 50/50 (Réfrigérateur haut / Congélateur bas)",
            "Congélateur": "4 tiroirs transparents coulissants 4 étoiles",
            "Sécurité": "Serrure avec clé intégrée",
            "Gaz réfrigérant": "R600a écologique et performant",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Réfrigérateur Combiné VIDA 300 Litres avec Distributeur d'Eau Fraîche Intégré",
        "sku": "FRIGO-COMBINE-VIDA-300L-DISTRIBUTEUR-EAU-275K",
        "price": 275000,
        "stock": 8,
        "brand": brand_vida,
        "category": cat_refrigerateurs,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046191487_ca3e5f37.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046199367_24ca868d.jpg"
        ],
        "target_img_names": [
            "refrigerateur-combine-vida-300l-distributeur-face.webp",
            "refrigerateur-combine-vida-300l-distributeur-ouvert.webp"
        ],
        "video_src": None,
        "video_target": None,
        "short_description": "Réfrigérateur combiné 300L VIDA avec fontaine à eau fraîche intégrée en façade, congélateur bas à tiroirs et finition inox satiné anti-traces.",
        "description": """Savourez de l'eau glacée à tout moment sans jamais ouvrir votre réfrigérateur ! Le combiné VIDA 300 Litres intègre un distributeur d'eau autonome en façade avec réservoir d'eau interne facile à remplir et à nettoyer (aucun raccordement de plomberie requis).

Points forts :
- Distributeur d'eau fraîche intégré en façade : servez-vous en un geste sans déperdition de froid.
- Capacité de 300 litres idéale pour le quotidien familial.
- Compartiment congélateur inférieur à tiroirs transparents préservant la fraîcheur et la qualité nutritionnelle des aliments.
- Finition inox satiné moderne et élégante qui s'accorde avec toutes les cuisines.
- Clayettes en verre trempé renforcé résistantes aux charges lourdes.""",
        "specifications": {
            "Marque": "VIDA",
            "Modèle": "VIDA 300 L Water Dispenser Series",
            "Capacité": "300 Litres",
            "Distributeur": "Fontaine à eau fraîche intégrée en façade (réservoir autonome)",
            "Congélateur": "Bas à tiroirs coulissants 4 étoiles",
            "Finition": "Inox brossé anti-traces",
            "Sécurité": "Serrure à clé incluse",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Réfrigérateur Américain Multi-Portes French Door PEARL 600 Litres avec Distributeur d'Eau & Glaçons",
        "sku": "FRIGO-AMERICAIN-PEARL-600L-MULTI-PORTES-650K",
        "price": 650000,
        "stock": 5,
        "brand": brand_pearl,
        "category": cat_refrigerateurs,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046214289_4ec81ee2.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046223769_1d326b7f.jpg"
        ],
        "target_img_names": [
            "refrigerateur-americain-pearl-600l-distributeur-face.webp",
            "refrigerateur-americain-pearl-600l-ouvert.webp"
        ],
        "video_src": None,
        "video_target": None,
        "short_description": "Réfrigérateur américain French Door 600 litres PEARL 4 portes, distributeur d'eau et glaçons tactile, technologie Total No Frost et compresseur Inverter garanti 10 ans.",
        "description": """Le summum du luxe et de l'espace pour votre cuisine : le Réfrigérateur Américain PEARL 600 Litres Multi-Portes French Door.
Avec son design avant-gardiste à 4 accès indépendants (double porte haute réfrigérateur panoramique et deux grands tiroirs congélateur coulissants), il maximise le stockage tout en réduisant de 50% les déperditions de température.

Points forts :
- Volume colossal de 600 litres pour stocker les provisions d'un mois entier en toute sérénité.
- Distributeur d'eau fraîche, glace pilée et glaçons encastré avec panneau de commande digital tactile à LED.
- Système de froid ventilé Total No Frost : fini la corvée de dégivrage, pas d'humidité superflue ni de givre sur les emballages.
- Paroi arrière métallique Cooling Metal Tech conservant le froid de manière uniforme dans chaque recoin.
- Compresseur Inverter ultra-silencieux, économique et garanti 10 ans.""",
        "specifications": {
            "Marque": "PEARL",
            "Capacité totale": "600 Litres",
            "Type": "French Door / Réfrigérateur Américain Multi-Portes (4 portes)",
            "Distributeur": "Eau fraîche, glace pilée et glaçons avec écran LED tactile",
            "Technologie de froid": "Total No Frost ventilé & Metal Cooling",
            "Compresseur": "Inverter silencieux haute efficacité (garantie moteur 10 ans)",
            "Finition": "Acier inoxydable brossé premium anti-traces",
            "Garantie": "2 ans générale / 10 ans compresseur"
        }
    }
]

print(f"--- TRAITEMENT DE {len(PRODUCTS)} PRODUITS ELECTROMENAGER & FROID ---")

deployed_products = []

for item in PRODUCTS:
    print(f"\nTraitement de : {item['name']} ({item['price']} FCFA)")
    
    # Conversion des images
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

    # Traitement vidéo éventuelle
    video_relative_path = None
    if item['video_src'] and os.path.exists(item['video_src']):
        dest_vid = os.path.join(VIDEOS_DIR, item['video_target'])
        shutil.copy2(item['video_src'], dest_vid)
        video_relative_path = f"products/videos/{item['video_target']}"
        print(f"  [OK Vidéo] {video_relative_path}")

    # Sauvegarde BDD Locale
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
            video_file=video_relative_path if video_relative_path else "",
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
        if video_relative_path:
            product.video_file = video_relative_path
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
            "specifications": item["specifications"],
            "video_file": video_relative_path if video_relative_path else ""
        },
        "images": list(zip(saved_img_names, b64_imgs))
    })

# Génération du script serveur autonome
server_script_code = f'''# Auto-generated script to deploy Lot 20 Electroménager & Froid on o2switch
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

ITEMS = {repr(deployed_products)}

def deploy():
    print("=== DÉPLOIEMENT LOT 20 ÉLECTROMÉNAGER & FROID SUR O2SWITCH ===")
    
    # Brands helper
    brands = {{}}
    for bslug, bname, bdesc in [
        ("sharp", "Sharp", "Électroménager et technologie japonaise de haute fiabilité."),
        ("smart-technology", "Smart Technology", "Appareils électroménagers et rafraîchisseurs d'air innovants."),
        ("vida", "VIDA", "Spécialiste du froid et de la conservation alimentaire tropicalisée."),
        ("pearl", "Pearl", "Réfrigérateurs américains, congélateurs et électroménager de prestige."),
        ("onizuka-confort", "Onizuka Confort", "Mobilier et équipements de confort pour la maison et le bureau.")
    ]:
        b = Brand.objects.filter(slug=bslug).first()
        if not b:
            b = Brand.objects.filter(name__iexact=bname).first()
        if not b:
            b = Brand.objects.create(name=bname, slug=bslug, description=bdesc)
        brands[bslug] = b

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        brand_obj = brands.get(pdata["brand_slug"]) or Brand.objects.filter(slug=pdata["brand_slug"]).first() or Brand.objects.first()
        cat_obj = Category.objects.filter(slug=pdata["category_slug"]).first() or Category.objects.first()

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
                video_file=pdata.get("video_file", ""),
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
            if pdata.get("video_file"):
                product.video_file = pdata["video_file"]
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

    print("\\n=== TOUS LES PRODUITS DU LOT 20 ONT ÉTÉ DÉPLOYÉS AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot20_electromenager_froid.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
