"""
Script d'importation Lot 6 Onizuka Shop :
- Gamme Machines à Laver Sharp officielles (Anchor Series, Technologie Japon, 1200-1400 RPM) :
    * Machine à laver 6 KG ES-FE612DLZ-S — 215 000 FCFA
    * Machine à laver 7 KG ES-FE712DLZ-S — 260 000 FCFA
    * Machine à laver 8 KG ES-FS812DLZ-S — 290 000 FCFA
    * Machine à laver 9 KG ES-FE912DLZ-S — 310 000 FCFA
    * Machine à laver & Séchante 10/6 KG Inverter ES-FWD1006SD-S — 470 000 FCFA
- Tables basses grand luxe 2 pièces marbre & piétement doré (170 000 FCFA) :
    * Modèle H007 (Piétement sculptural géométrique doré & marbre)
    * Modèle H002 (Piétement sphères miroir or & titane noir)
- Réfrigérateur américain 4 portes Roch 500L avec fontaine d'eau (585 000 FCFA)
- Batterie Solaire Lithium LiFePO4 Sunland Vi 200Ah SGB200 (145 000 FCFA - Garantie 3 Ans)
"""

import os
import sys
import shutil
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Category, Brand, Product, ProductImage

MEDIA_PRODUCTS = BASE_DIR / 'media' / 'products'
MEDIA_PRODUCTS.mkdir(parents=True, exist_ok=True)

USER_UPLOADED_DIR = Path(r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded")

def copy_and_convert_image(src_name, dest_filename):
    dest_path = MEDIA_PRODUCTS / dest_filename
    if dest_path.exists():
        return f"products/{dest_filename}"
    
    src_path = USER_UPLOADED_DIR / src_name
    if src_path.exists():
        try:
            with Image.open(src_path) as img:
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                img.save(dest_path, 'JPEG', quality=90, optimize=True)
            return f"products/{dest_filename}"
        except Exception as e:
            print(f"Erreur conversion {src_name}: {e}")
            shutil.copy2(src_path, dest_path)
            return f"products/{dest_filename}"
    else:
        print(f"Image introuvable dans uploads ({src_path}) et media ({dest_path})")
        return None

def get_or_create_cat(name, parent_slug=None, icon=None):
    slug = slugify(name)
    parent = None
    if parent_slug:
        parent = Category.objects.filter(slug=parent_slug).first()
    
    cat, created = Category.objects.get_or_create(
        slug=slug,
        defaults={
            'name': name,
            'parent': parent,
            'icon': icon or 'shopping-bag',
            'is_active': True,
        }
    )
    if not created and parent and cat.parent != parent:
        cat.parent = parent
        cat.save()
    return cat

def get_or_create_brand(name):
    slug = slugify(name)
    brand, _ = Brand.objects.get_or_create(slug=slug, defaults={'name': name})
    return brand

def create_product(data, image_sources=None):
    slug = slugify(data['name'])
    base_slug = slug
    idx = 1
    while Product.objects.filter(slug=slug).exclude(sku=data['sku']).exists():
        slug = f"{base_slug}-{idx}"
        idx += 1
    
    price = data['price']
    sale_price = None
    if data.get('old_price') and data['old_price'] > price:
        sale_price = price
        regular_price = data['old_price']
    else:
        regular_price = price
    
    product, created = Product.objects.update_or_create(
        sku=data['sku'],
        defaults={
            'name': data['name'],
            'slug': slug,
            'category': data['category'],
            'brand': data.get('brand'),
            'price': regular_price,
            'sale_price': sale_price,
            'stock': data.get('stock', 10),
            'short_description': data.get('short_description', ''),
            'description': data.get('description', ''),
            'specifications': {f"spec_{i}": f for i, f in enumerate(data.get('features', []))},
            'is_featured': data.get('is_featured', False),
            'is_new': True,
            'status': 'in_stock',
            'is_active': True,
        }
    )
    
    if image_sources:
        for i, src in enumerate(image_sources):
            dest_name = f"{data['sku'].lower()}_{i+1}.jpg"
            rel_path = copy_and_convert_image(src, dest_name)
            if rel_path:
                img_obj, img_created = ProductImage.objects.get_or_create(
                    product=product,
                    image=rel_path,
                    defaults={'is_primary': (i == 0), 'order': i, 'alt_text': product.name}
                )
                if i == 0 and not product.images.filter(is_primary=True).exists():
                    img_obj.is_primary = True
                    img_obj.save()

    status_str = "CRÉÉ" if created else "MIS À JOUR"
    displayed_price = sale_price if sale_price else regular_price
    print(f"[{status_str}] {product.name} ({displayed_price:,} FCFA) - SKU: {product.sku}")
    return product

def run_import():
    print("=== DÉBUT IMPORTATION DU LOT 6 (MACHINES SHARP, TABLES BASSE, FRIGO 4P, BATTERIE) ===")
    
    # 1. Catégories & Marques
    cat_electro = Category.objects.filter(slug='electromenager-cuisine').first() or get_or_create_cat("Électroménager & Cuisine", icon="kitchen-set")
    cat_lavelinge = get_or_create_cat("Lave-Linge & Sèche-Linge", parent_slug=cat_electro.slug, icon="washing-machine")
    
    cat_meubles = Category.objects.filter(slug='meubles-mobilier').first() or get_or_create_cat("Meubles & Mobilier", icon="couch")
    cat_salon = Category.objects.filter(slug='le-salon-sejour').first() or Category.objects.filter(slug='salon-sejour').first() or get_or_create_cat("Le Salon & Séjour", parent_slug=cat_meubles.slug, icon="sofa")
    
    cat_refrig = Category.objects.filter(slug='refrigerateurs-congelateurs').first() or get_or_create_cat("Réfrigérateurs & Congélateurs", icon="refrigerator")
    
    cat_protect = Category.objects.filter(slug='maison-protection').first() or get_or_create_cat("Maison & Protection", icon="shield")
    cat_solaire = get_or_create_cat("Énergie Solaire & Batteries", parent_slug=cat_protect.slug, icon="sun")

    b_sharp = get_or_create_brand("Sharp")
    b_onizuka = get_or_create_brand("Onizuka Confort")
    b_roch = get_or_create_brand("Roch")
    b_sunland = get_or_create_brand("Sunland Vi")

    flyer_img = "media_1795875363784_4f8f10d3.jpg"

    # --- 2. GAMME MACHINES À LAVER SHARP ---
    # 2.1 Sharp 6 KG (215 000 FCFA)
    create_product({
        "sku": "SHARP-LL-6KG-ESFE612",
        "name": "Machine à Laver Hublot Sharp 6 KG ES-FE612DLZ-S (1200 RPM - Japan Technology)",
        "price": 215000,
        "old_price": 240000,
        "category": cat_lavelinge,
        "brand": b_sharp,
        "short_description": "Machine à laver frontale Sharp 6kg, 1200 tr/min, 15 programmes de lavage, mode Soaking pour taches tenaces, finition gris titane.",
        "description": "L'efficacité et la fiabilité technologique japonaise au service de votre linge. La machine à laver Sharp ES-FE612DLZ-S offre une capacité de 6 kg et un essorage rapide à 1200 tr/min garantissant un linge parfaitement lavé et essoré. Dotée de 15 programmes intelligents (Coton, Rapide, Linge délicat, Laine, Synthétique, Nettoyage du tambour), d'un écran digital LED clair et du mode Soaking exclusif pour dissoudre les taches les plus incrustées sans abîmer les fibres. Économe en eau et en électricité.",
        "features": [
            "Marque : Sharp Be Original (Garantie Officielle Onizuka Shop)",
            "Modèle : ES-FE612DLZ-S (Anchor Essential Series)",
            "Capacité de lavage : 6 KG",
            "Vitesse d'essorage : Jusqu'à 1200 tours/minute réglable",
            "Programmes : 15 programmes complets avec affichage digital LED",
            "Options : Soaking Mode (anti-taches tenaces), Départ différé (Delay Timer), Verrouillage enfant",
            "Tambour : Tambour inox alvéolé protecteur du linge et fonction Tub Self Cleaning",
            "Livraison et installation offertes partout à Bamako"
        ],
        "is_featured": True,
    }, ["media_1795874240521_b7b03690.jpg", "media_1795874236013_27a85a34.jpg", flyer_img])

    # 2.2 Sharp 7 KG (260 000 FCFA)
    create_product({
        "sku": "SHARP-LL-7KG-ESFE712",
        "name": "Machine à Laver Hublot Sharp 7 KG ES-FE712DLZ-S (1200 RPM - Gris Titane)",
        "price": 260000,
        "old_price": 290000,
        "category": cat_lavelinge,
        "brand": b_sharp,
        "short_description": "Lave-linge hublot Sharp 7kg, 1200 tours/min, 15 programmes automatiques, départ différé et hygiène renforcée.",
        "description": "Le lave-linge familial idéal pour un usage quotidien intensif. La Sharp ES-FE712DLZ-S de 7 kg combine grande capacité de chargement et soin minutieux des textiles. Grâce à ses 15 programmes et son sélecteur ergonomique rétroéclairé, vous choisissez facilement la température, la vitesse d'essorage et le cycle adapté. Finition gris titane satiné résistant aux rayures.",
        "features": [
            "Marque : Sharp Japan Technology",
            "Modèle : ES-FE712DLZ-S (Anchor Essential Series 7 KG)",
            "Capacité : 7 Kilogrammes",
            "Essorage : 1200 RPM avec contrôle anti-balourd silencieux",
            "Technologies : Deep Stain Removal, Flexibilité horaire, Sécurité enfant",
            "Consommation : Moteur basse consommation certifié classe A+++",
            "Design : Façade gris titane avec grand hublot ergonomique",
            "Livraison et mise en service à domicile à Bamako"
        ],
        "is_featured": True,
    }, ["media_1795874247450_b08408a1.jpg", "media_1795874236013_27a85a34.jpg", flyer_img])

    # 2.3 Sharp 8 KG (290 000 FCFA)
    create_product({
        "sku": "SHARP-LL-8KG-ESFS812",
        "name": "Machine à Laver Hublot Sharp 8 KG ES-FS812DLZ-S (Grand Hublot Miroir Noir 1200 RPM)",
        "price": 290000,
        "old_price": 325000,
        "category": cat_lavelinge,
        "brand": b_sharp,
        "short_description": "Lave-linge Sharp 8kg design grand luxe, immense hublot noir panoramique avec cerclage chromé, 1200 tr/min.",
        "description": "L'élégance à l'état pur alliée à une capacité supérieure de 8 kg. Le modèle Sharp ES-FS812DLZ-S se distingue immédiatement par son spectaculaire hublot panoramique noir miroir cerclé de chrome, facilitant l'insertion des couettes, draps et rideaux volumineux. Équipé de 15 programmes de lavage, d'un moteur robuste et d'un contrôle automatique de la consommation d'eau selon la charge.",
        "features": [
            "Marque : Sharp Be Original",
            "Modèle : ES-FS812DLZ-S (Anchor Essential Series 8 KG)",
            "Capacité de charge : 8 KG grand volume",
            "Hublot XXL : Porte panoramique noire miroir avec cerclage argent chromé",
            "Performances : 1200 tours/minute essorage puissant",
            "Fonctionnalités : Cycle rapide, programme laine & sous-vêtements, nettoyage cuve auto",
            "Finition : Châssis acier gris titane anti-vibrations",
            "Livraison gratuite à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795875304350_b468ef3b.jpg", "media_1795874236013_27a85a34.jpg", flyer_img])

    # 2.4 Sharp 9 KG (310 000 FCFA)
    create_product({
        "sku": "SHARP-LL-9KG-ESFE912",
        "name": "Machine à Laver Hublot Sharp 9 KG ES-FE912DLZ-S (Capacité Familiale XXL 1200 RPM)",
        "price": 310000,
        "old_price": 345000,
        "category": cat_lavelinge,
        "brand": b_sharp,
        "short_description": "Lave-linge grande famille 9kg Sharp, 1200 tr/min, traitement intensif anti-taches, silencieux et ultra-durable.",
        "description": "Conçue pour les grandes familles et les linges encombrants. Avec sa cuve généreuse de 9 kg, cette machine Sharp lave facilement le linge de toute une semaine en une seule tournée. Moteur équilibré à réduction de bruit et vibrations, technologie de trempage actif pour les vêtements de sport et uniformes scolaires, écran digital intelligent indiquant le temps restant.",
        "features": [
            "Marque : Sharp Corporation",
            "Modèle : ES-FE912DLZ-S (Anchor Essential 9 KG)",
            "Capacité : 9 KG géant",
            "Essorage : 1200 RPM réglable selon la fragilité des tissus",
            "Économie : Ajustement automatique du niveau d'eau à la charge",
            "Fiabilité : Cuve inox renforcée et pompe de vidange protégée",
            "Installation : Branchement direct et conseils d'utilisation inclus à Bamako"
        ],
        "is_featured": True,
    }, ["media_1795875309435_e7a0e788.jpg", "media_1795874236013_27a85a34.jpg", flyer_img])

    # 2.5 Sharp Lavante-Séchante Inverter 10/6 KG (470 000 FCFA)
    create_product({
        "sku": "SHARP-LL-10KG-SECHANTE-ESFWD1006",
        "name": "Machine à Laver & Séchante Inverter Sharp 10/6 KG ES-FWD1006SD-S (Moteur BLDC - Vapeur Steam)",
        "price": 470000,
        "old_price": 520000,
        "category": cat_lavelinge,
        "brand": b_sharp,
        "short_description": "Le sommet technologique 2-en-1 : lave 10 kg et sèche 6 kg en continu, moteur BLDC Inverter, fonction Vapeur Steam et Air Wash.",
        "description": "Le nec plus ultra du traitement du linge par Sharp. Cette lavante-séchante haut de gamme ES-FWD1006SD-S prend en charge 10 kg en lavage et enchaîne directement avec le séchage de 6 kg : sortez votre linge propre, sec et prêt à repasser ou à ranger dans l'armoire ! Équipée du moteur BLDC Inverter nouvelle génération (ultra-silencieux, garantie longue durée et économie d'énergie maximale), de la technologie Steam (vapeur antibactérienne pour défroisser et assainir à 99,9%) et du programme Air Wash pour désodoriser sans eau. Hublot tactile design noir miroir.",
        "features": [
            "Marque : Sharp Be Original (Technologie Inverter Avancée)",
            "Modèle : ES-FWD1006SD-S (Anchor Standard Series 10/6 KG)",
            "Double fonction : Lavage 10 KG + Séchage intégral 6 KG",
            "Moteur : BLDC Inverter économique, durable et ultra-silencieux",
            "Essorage puissant : Jusqu'à 1400 tours/minute",
            "Technologie Vapeur (Steam) : Élimine les allergènes, plis et bactéries",
            "Air Wash : Rafraîchit costumes et vestes à sec par flux d'air chaud",
            "Garantie Premium Onizuka Shop avec livraison et installation VIP à Bamako"
        ],
        "is_featured": True,
    }, ["media_1795875357834_cae8d951.jpg", "media_1795874236013_27a85a34.jpg", flyer_img])

    # --- 3. TABLES BASSES LUXE 2 PIÈCES EN MARBRE (170 000 FCFA) ---
    # 3.1 Modèle H007 (170 000 FCFA)
    create_product({
        "sku": "TB-LUXE-2P-MARBRE-H007",
        "name": "Ensemble Table Basse Gigogne Luxe 2 Pièces Marbre & Piétement Géométrique Doré Modèle H007",
        "price": 170000,
        "old_price": 200000,
        "category": cat_salon,
        "brand": b_onizuka,
        "short_description": "Ensemble salon prestige 2 tables : grande table ovale marbre avec pied sculptural or + table d'appoint ronde sphère or.",
        "description": "Une création design spectaculaire pour habiller le centre de votre salon. L'ensemble H007 se compose d'une grande table basse ovale en marbre blanc veiné or et ambre reposant sur un piétement géométrique sculptural en métal doré poli miroir, accompagnée de sa table d'appoint circulaire surélevée avec colonne dorée et contrepoids sphérique. Les deux pièces peuvent s'imbriquer en cascade ou être séparées pour moduler l'espace.",
        "features": [
            "Composition : Ensemble gigogne 2 pièces (Table ovale principale + Table d'appoint ronde)",
            "Plateaux : Marbre noble blanc veiné or et gris, finition polie brillante anti-taches",
            "Piétement grande table : Arche géométrique profilée en acier inoxydable finition or étincelante",
            "Piétement table d'appoint : Colonne métallique or avec socle lesté et sphère bijou",
            "Modèle de référence : H007 Luxe Salon",
            "Livraison et installation offertes à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795875399879_c82a8566.jpg"])

    # 3.2 Modèle H002 (170 000 FCFA)
    create_product({
        "sku": "TB-LUXE-2P-MARBRE-H002",
        "name": "Ensemble Table Basse Luxe 2 Pièces Marbre & Sphères Miroir Modèle H002 (Or & Titane Noir)",
        "price": 170000,
        "old_price": 200000,
        "category": cat_salon,
        "brand": b_onizuka,
        "short_description": "Table basse ovale marbre avec 2 sphères géantes miroir intégrées au piétement + table d'appoint ronde assortie.",
        "description": "L'un des designs de table basse les plus prisés du mobilier contemporain. Le modèle H002 intègre deux impressionnantes sphères métalliques effet miroir au cœur de son piétement ovoïde, créant un effet d'apesanteur saisissant sous le plateau en marbre veiné. Accompagnée d'une table d'appoint ronde coordonnée. Disponible en finition Dorée Chaleureuse ou en finition Titane Noir Miroir d'un chic absolu.",
        "features": [
            "Composition : 1 Table basse ovale centrale + 1 Table d'appoint satellite ronde",
            "Signature design : 2 sphères boules géantes miroir intégrées dans le piétement",
            "Plateau : Marbre naturel poli aux marbrures nuageuses riches et chaleureuses",
            "Finitions disponibles : Or miroir éclatant ou Titane noir chromé miroir",
            "Stabilité : Châssis métallique lourd pour une parfaite stabilité au sol",
            "Livraison soignée à domicile partout à Bamako"
        ],
        "is_featured": True,
    }, [
        "media_1795875405518_d56f2985.jpg",
        "media_1795875433136_0923274e.jpg",
        "media_1795875439243_5b84a344.jpg"
    ])

    # --- 4. RÉFRIGÉRATEUR AMÉRICAIN 4 PORTES ROCH 500L AVEC FONTAINE (585 000 FCFA) ---
    create_product({
        "sku": "ROCH-4P-500L-FONTAINE",
        "name": "Réfrigérateur Américain 4 Portes Roch 500 Litres RFR-500DB avec Fontaine d'Eau Inox Titane",
        "price": 585000,
        "old_price": 640000,
        "category": cat_refrig,
        "brand": b_roch,
        "short_description": "Réfrigérateur américain French Door 4 portes 500L, distributeur d'eau en façade, panneau digital tactile, 6 tiroirs congélation.",
        "description": "Le luxe d'un réfrigérateur américain 4 portes (Cross Door) de 500 Litres conçu pour les grandes résidences et familles exigeantes. Sa partie réfrigérateur supérieure s'ouvre à deux battants sans séparation centrale, offrant un espace panoramique gigantesque pour grands plateaux, casseroles et fruits. Équipé d'une fontaine à eau fraîche intégrée en façade et d'un écran de contrôle tactile digital. La partie inférieure se compose de 4 portes donnant accès à 6 compartiments de congélation séparés évitant toute transmission d'odeur. Compresseur tropicalisé et froid No-Frost sans givre.",
        "features": [
            "Marque : Roch Smart Refrigerator (Nature Fresh)",
            "Modèle : RFR-500DB Cross Door 4 Portes",
            "Volume total : 500 Litres géant",
            "Fontaine à eau : Distributeur d'eau fraîche intégré en façade sans branchement complexe",
            "Affichage : Écran tactile digital LED pour réglage précis de la température",
            "Congélateur : 6 compartiments et tiroirs coulissants indépendants",
            "Technologie : Froid ventilé intégral No-Frost sans givre, multi-airflow",
            "Finition : Acier brossé gris titane anti-traces de doigts haute résistance",
            "Service VIP : Livraison et installation offertes à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795875465907_d5ae84e9.jpg", "media_1795875471177_e5c9bc9a.jpg"])

    # --- 5. BATTERIE SOLAIRE LITHIUM LIFEPO4 200AH (145 000 FCFA) ---
    create_product({
        "sku": "BATTERIE-LITHIUM-SGB200-200AH",
        "name": "Batterie Solaire Lithium LiFePO4 Sunland Vi 200Ah SGB200 (12.8V / 2400Wh / 1536W - Garantie 3 Ans)",
        "price": 145000,
        "old_price": 175000,
        "category": cat_solaire,
        "brand": b_sunland,
        "short_description": "Batterie Lithium fer phosphate (LiFePO4) 12V 200Ah (2.4 kWh), écran digital LCD, sortie max 1536W, garantie constructeur 3 ans.",
        "description": "Fini les batteries au plomb lourdes et éphémères ! Passez à la technologie Lithium Fer Phosphate (LiFePO4) avec la batterie Sunland Vi SGB200 de 200Ah. Offrant une énergie nominale de 2400Wh (2.4 kWh) et une puissance de sortie maximale de 1536W, elle est idéale pour alimenter réfrigérateurs, téléviseurs, ventilateurs, éclairage et ordinateurs en continu via votre installation solaire ou onduleur. Équipée d'un écran digital LCD affichant la tension et l'état de charge, d'un BMS intelligent intégré protégeant contre les surcharges, surchauffes et décharges profondes. Durée de vie supérieure à 4000 cycles (plus de 10 ans d'utilisation) et garantie officielle de 3 ans.",
        "features": [
            "Marque : Sunland Vi (Garantie Officielle 3 Ans)",
            "Modèle : SGB200 Lithium Battery",
            "Technologie : LFP (Lithium Fer Phosphate / LiFePO4 haute sécurité)",
            "Tension nominale : 12.8 V",
            "Capacité nominale : 200 Ah",
            "Énergie stockée : 2400 Wh (2.4 kWh)",
            "Puissance de sortie maximale : 1536 W",
            "Contrôle : Écran LCD digital intégré affichant l'état de la batterie",
            "Sécurité : Système de gestion de batterie (BMS) intelligent intégré",
            "Poignées : Poignées de transport renforcées latérales",
            "Livraison sécurisée partout au Mali par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795875533441_eb2c0580.jpg"])

    print("\n🎉 === IMPORTATION DU LOT 6 TERMINÉE AVEC SUCCÈS ! ===")

if __name__ == '__main__':
    run_import()
