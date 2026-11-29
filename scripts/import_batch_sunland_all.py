import os
import sys

# Ajouter la racine du projet au sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import django
from PIL import Image

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(os.getcwd(), 'media', 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

USER_UPLOADED_DIR = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded"

PRODUCTS_DATA = [
    {
        "name": "Convertisseur Hybride Solaire Sunland Vi SIA1212 - 1.2kW (12V)",
        "sku": "SUN-SIA1212-1200W",
        "category_slug": "energie-solaire-batteries",
        "price": 87000,
        "warranty": "2 ans",
        "short_description": "Convertisseur et onduleur hybride solaire pur sinus 1.2kW (1200W) 12.8V avec régulateur de charge intégré et écran de contrôle LCD haute précision.",
        "description": """Le convertisseur hybride solaire Sunland Vi SIA1212 offre une alimentation électrique stable et sécurisée pour votre maison ou commerce à Bamako.

Points forts :
- Puissance nominale réelle de 1200W (1.2 kW) en onde sinusoïdale pure (Pure Sine Wave).
- Tension de fonctionnement 12.8V compatible avec les parcs de batteries lithium et gel.
- Régulateur de charge solaire intelligent pour optimiser le rendement des panneaux solaires.
- Écran LCD rétroéclairé avec affichage des tensions, fréquences et état de charge en temps réel.
- Protections complètes : surcharge, surtension, court-circuit et surchauffe intégrées.
- Idéal pour alimenter réfrigérateurs, téléviseurs, éclairages, ventilateurs et ordinateurs en continu.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SIA1212",
            "Puissance nominale": "1200W (1.2 kW)",
            "Tension de fonctionnement": "12.8V DC",
            "Type d'onde": "Pur Sinus (Pure Sine Wave)",
            "Écran": "Affichage numérique LCD multi-paramètres",
            "Garantie": "2 ans constructeur",
            "Usage": "Résidentiel & Professionnel"
        },
        "image_file": "media_1795985146781_157dbfb6.jpg",
        "target_image": "convertisseur-solaire-sunland-vi-sia1212.webp",
    },
    {
        "name": "Batterie Lithium LiFePO4 Sunland Vi SGB100 - 12.8V 100Ah (1200Wh)",
        "sku": "SUN-SGB100-12V100AH",
        "category_slug": "energie-solaire-batteries",
        "price": 98000,
        "warranty": "3 ans",
        "short_description": "Batterie solaire lithium LiFePO4 12.8V 100Ah (1.2kWh d'énergie stockée), puissance de sortie continue 1536W avec BMS intelligent.",
        "description": """La batterie lithium Sunland Vi SGB100 est conçue pour stocker l'énergie solaire avec un rendement exceptionnel et une longévité maximale face aux chaleurs sahéliennes.

Points forts :
- Énergie nominale : 1200Wh (1.2 kWh) sous 12.8V et 100Ah de capacité réelle.
- Chimie LiFePO4 (Lithium Fer Phosphate) ultra-sécurisée sans risque d'emballement thermique.
- Puissance maximale de décharge instantanée : 1536W.
- BMS (Battery Management System) intégré protégeant contre surcharge, décharge profonde et surchauffe.
- Écran d'état digital et poignées renforcées pour un transport et une installation faciles.
- Longue durée de vie : plus de 4000 cycles à 80% de décharge.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SGB100",
            "Technologie": "Lithium Fer Phosphate (LiFePO4 / LFP)",
            "Capacité nominale": "100Ah",
            "Énergie nominale": "1200Wh (1.2 kWh)",
            "Tension nominale": "12.8V",
            "Puissance de sortie max": "1536W",
            "Affichage": "Écran numérique digital de suivi",
            "Garantie": "3 ans constructeur"
        },
        "image_file": "media_1795985286154_9cc4a463.jpg",
        "target_image": "batterie-lithium-sunland-vi-sgb100-100ah.webp",
    },
    {
        "name": "Batterie Lithium LiFePO4 Sunland Vi SGB300 - 12.8V 300Ah (3600Wh)",
        "sku": "SUN-SGB300-12V300AH",
        "category_slug": "energie-solaire-batteries",
        "price": 190000,
        "warranty": "3 ans",
        "short_description": "Batterie solaire lithium LiFePO4 12.8V 300Ah haute capacité (3.6kWh d'énergie stockée), sortie 1536W avec écran LCD et BMS industriel.",
        "description": """La batterie lithium Sunland Vi SGB300 délivre une colossale réserve d'énergie de 3600Wh (3.6 kWh) pour alimenter vos équipements électroménagers en toute sérénité.

Points forts :
- Capacité massive de 300Ah sous 12.8V (3600Wh d'énergie utile).
- Chimie LiFePO4 (Lithium Fer Phosphate) de classe A offrant sécurité absolue et durabilité extrême.
- Puissance de sortie maximale 1536W.
- BMS de pointe intégré régulant équilibrage des cellules et protections électroniques.
- Écran digital de contrôle du niveau de charge et poignées latérales robustes.
- Conçue pour résister aux cycles quotidiens intensifs au Mali.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SGB300",
            "Technologie": "Lithium Fer Phosphate (LiFePO4 / LFP)",
            "Capacité nominale": "300Ah",
            "Énergie nominale": "3600Wh (3.6 kWh)",
            "Tension nominale": "12.8V",
            "Puissance de sortie max": "1536W",
            "Affichage": "Écran LCD digital de contrôle",
            "Garantie": "3 ans constructeur"
        },
        "image_file": "media_1795985268981_7ce64f19.jpg",
        "target_image": "batterie-lithium-sunland-vi-sgb300-300ah.webp",
    },
    {
        "name": "Système Tout-en-Un Batterie Lithium 20kWh avec Convertisseur Intégré Sunland Vi SAA6548 (6.5kW)",
        "sku": "SUN-SAA6548-20KWH",
        "category_slug": "energie-solaire-batteries",
        "price": 1600000,
        "warranty": "5 ans",
        "short_description": "Centrale solaire tout-en-un verticale 20kWh avec convertisseur 6500W pur sinus intégré, entrée PV 7000W et régulateur MPPT 110A.",
        "description": """Le système tout-en-un Sunland Vi SAA6548 est une station d'énergie solaire complète intégrant une réserve de batterie lithium de 20 kWh et un puissant onduleur hybride de 6.5 kW.

Points forts :
- Capacité de stockage colossale de 20 kWh pour une autonomie totale jour et nuit.
- Convertisseur pur sinus intégré de 6500W / 6500VA capable de démarrer climatiseurs, chambres froides et gros appareils.
- Puissance d'entrée panneaux solaires (PV) jusqu'à 7000W avec MPPT haute tension 60~430VDC.
- Courant de charge solaire maximal : 110A pour une recharge ultra-rapide.
- Design en colonne élégante sur roulettes de déplacement avec écran central et portes d'accès sécurisées.
- Zéro complication de câblage externe entre batterie et convertisseur : solution plug & play prête à l'emploi.
- Idéal pour villas de haut standing, cliniques, commerces et bureaux d'entreprise.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SAA6548",
            "Capacité de stockage": "20 kWh",
            "Puissance de sortie continue": "6500W / 6500VA Pur Sinus",
            "Entrée solaire PV max": "7000W",
            "Plage MPPT": "60 ~ 430 VDC",
            "Tension nominale DC": "360 / 490 VDC",
            "Courant de charge solaire max": "110A",
            "Type d'intégration": "Tout-en-un vertical sur roulettes avec écran LCD",
            "Garantie": "5 ans constructeur"
        },
        "image_file": "media_1795985247775_634ab651.jpg",
        "target_image": "centrale-solaire-tout-en-un-20kwh-sunland-vi-saa6548.webp",
    },
    {
        "name": "Armoire Batterie Lithium Industrielle 40kWh Sunland Vi SEB48200 (Rack 4 x 10kWh)",
        "sku": "SUN-SEB48200-40KWH",
        "category_slug": "energie-solaire-batteries",
        "price": 2500000,
        "warranty": "5 ans",
        "short_description": "Armoire rack d'énergie lithium 40kWh (4 modules 10kWh 51.2V 200Ah), durée de vie ≥ 6000 cycles, communication RS485/CAN/RS232.",
        "description": """L'armoire de stockage d'énergie Sunland Vi SEB48200 concentre 40 kWh de réserve électrique (4 modules de 10 kWh) pour les installations solaires de grande envergure.

Points forts :
- Capacité énergétique industrielle de 40 kWh (4 modules x 10 kWh à 51.2V 200Ah).
- Cellules LiFePO4 de dernière génération garantissant plus de 6000 cycles à 80% de profondeur de décharge.
- Puissance de sortie nominale de 5120W par module (extensible en parallèle jusqu'à 15 unités).
- Communication intelligente avec les plus grands onduleurs du marché via ports RS485, CAN et RS232.
- Châssis rack haute sécurité monté sur roulettes de service avec écran de supervision central.
- Conçu sans convertisseur interne pour s'adapter sur mesure à vos onduleurs hybrides triphasés ou monophasés de puissance.
- La référence ultime pour sièges d'entreprise, hôtels, fermes agricoles et résidences d'exception.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SEB48200 (Pack 40kWh)",
            "Énergie nominale totale": "40 kWh (4 x 10 kWh)",
            "Tension nominale": "51.2V",
            "Capacité nominale": "200Ah par module",
            "Puissance de sortie": "5120W par module",
            "Nombre max en parallèle": "Jusqu'à 15 unités",
            "Cycle de vie": "≥ 6000 cycles (@25°C, 80% DOD)",
            "Ports de communication": "RS485 / CAN / RS232",
            "Format": "Armoire rack industrielle sur roulettes",
            "Garantie": "5 ans constructeur"
        },
        "image_file": "media_1795985225038_a01245d7.jpg",
        "target_image": "armoire-batterie-lithium-40kwh-sunland-vi-seb48200.webp",
    },
    {
        "name": "Ventilateur Solaire Rechargeable avec Panneau Sunland Vi SFA260 (Batterie 7800mAh)",
        "sku": "SUN-SFA260-7800MAH",
        "category_slug": "ventilateurs",
        "price": 40000,
        "warranty": "1 an",
        "short_description": "Ventilateur sur pied solaire avec panneau monocristallin 18W, moteur économique 15W et batterie lithium rechargeable 7800mAh.",
        "description": """Le ventilateur solaire Sunland Vi SFA260 est la réponse parfaite aux coupures de courant et à la chaleur à Bamako.

Points forts :
- Panneau solaire monocristallin 18W haute efficacité pour un fonctionnement direct au soleil et une recharge rapide.
- Batterie lithium intégrée de 7800 mAh offrant de longues heures de ventilation fraîche en continu même la nuit.
- Moteur silencieux à haute performance énergétique (15W).
- Pied réglable en hauteur, tête inclinable et balayage oscillant automatique pour couvrir toute la pièce.
- Touches de contrôle ergonomiques sur le mât.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SFA260",
            "Panneau solaire": "Monocristallin 18W haute efficacité",
            "Puissance ventilateur": "15W",
            "Batterie": "Lithium 7800 mAh rechargeable intégrée",
            "Vitesses": "Multi-vitesses réglables",
            "Fonctions": "Oscillation automatique, hauteur ajustable",
            "Garantie": "1 an constructeur"
        },
        "image_file": "media_1795985347823_3f12c234.jpg",
        "target_image": "ventilateur-solaire-sunland-vi-sfa260-7800mah.webp",
    },
    {
        "name": "Batterie Lithium Murale Powerwall 7.5kWh Sunland Vi SEA48150 (51.2V 150Ah)",
        "sku": "SUN-SEA48150-75KWH",
        "category_slug": "energie-solaire-batteries",
        "price": 460000,
        "warranty": "5 ans",
        "short_description": "Batterie lithium murale 7.5kWh (51.2V 150Ah) haute performance pour installation résidentielle et solaire, cycle ≥ 6000 cycles.",
        "description": """La batterie murale Sunland Vi SEA48150 combine élégance, compacité et très grande capacité de stockage avec 7.5 kWh sous 51.2V.

Points forts :
- Énergie nominale de 7.5 kWh (51.2V 150Ah), idéale pour l'autonomie d'une maison complète.
- Puissance de sortie continue de 5120W capable d'alimenter tous vos équipements domestiques.
- Cellules LiFePO4 haut de gamme garantissant plus de 6000 cycles à 80% DOD.
- Format mural extra-plat à fixer au mur (gain d'espace exceptionnel).
- Communication avancée avec onduleurs via ports RS485, CAN et RS232.
- Possibilité de coupler jusqu'à 15 unités en parallèle pour atteindre plus de 112 kWh de stockage.
- Écran central de diagnostic et statut LED.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SEA48150",
            "Énergie nominale": "7.5 kWh (7500Wh)",
            "Tension nominale": "51.2V",
            "Capacité nominale": "150Ah",
            "Puissance de sortie": "5120W",
            "Cycle de vie": "≥ 6000 cycles (@25°C, 80% DOD)",
            "Communication": "RS485 / CAN / RS232",
            "Mise en parallèle": "Jusqu'à 15 modules",
            "Format": "Montage mural type Powerwall",
            "Garantie": "5 ans constructeur"
        },
        "image_file": "media_1795986343793_20ebd870.jpg",
        "target_image": "batterie-lithium-murale-75kwh-sunland-vi-sea48150.webp",
    },
    {
        "name": "Projecteur Solaire LED 300W Haute Luminosité Sunland Vi SLA300 (Autonomie 20H)",
        "sku": "SUN-SLA300-300W",
        "category_slug": "energie-solaire-batteries",
        "price": 37000,
        "warranty": "2 ans",
        "short_description": "Projecteur solaire LED 300W extérieur avec grand panneau 35W, batterie LiFePO4 330Wh, télécommande sans fil et 20h d'autonomie.",
        "description": """Le projecteur solaire LED Sunland Vi SLA300 est la solution idéale pour illuminer cours, hangars, entrées de villa, jardins et rues sans payer un seul franc d'électricité.

Points forts :
- Puissance d'éclairage LED 300W avec puce optique grand angle ultra-lumineuse.
- Grand panneau solaire photovoltaïque déporté de 35W (dimensions 600 x 350 mm) avec câble de liaison.
- Batterie interne LiFePO4 de 330Wh assurant jusqu'à 20 heures d'éclairage continu.
- Allumage automatique à la tombée de la nuit (capteur crépusculaire) et extinction au lever du soleil.
- Télécommande sans fil incluse : sélection des modes, minuterie et variateur de luminosité.
- Boîtier métallique étanche résistant aux pluies torrentielles et aux fortes chaleurs (IP66/IP67).""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SLA300",
            "Puissance d'éclairage": "300W LED",
            "Puissance panneau solaire": "35W (600 x 350 mm)",
            "Batterie": "LiFePO4 330Wh haute longévité",
            "Autonomie": "Jusqu'à 20 heures en continu",
            "Dimensions du projecteur": "305 x 240 x 65 mm",
            "Contrôle": "Télécommande sans fil multi-fonctions",
            "Indice de protection": "Étanche IP66 / IP67 extérieur",
            "Garantie": "2 ans constructeur"
        },
        "image_file": "media_1795985157824_71070f94.jpg",
        "target_image": "projecteur-solaire-led-300w-sunland-vi-sla300.webp",
    },
    {
        "name": "Projecteur Solaire LED 200W Haute Luminosité Sunland Vi SLA200 (Autonomie 20H)",
        "sku": "SUN-SLA200-200W",
        "category_slug": "energie-solaire-batteries",
        "price": 32000,
        "warranty": "2 ans",
        "short_description": "Projecteur solaire LED 200W étanche avec panneau solaire 25W, batterie LiFePO4 176Wh, télécommande et 20h d'autonomie.",
        "description": """Le projecteur solaire LED Sunland Vi SLA200 offre un éclairage puissant et économique pour sécuriser vos extérieurs toute la nuit.

Points forts :
- Puissance LED 200W haute clarté avec réflecteur grand champ.
- Panneau solaire dédié 25W (dimensions 450 x 350 mm) à fixation orientable.
- Batterie LiFePO4 176Wh assurant jusqu'à 20 heures d'éclairage continu.
- Détection crépusculaire automatique : s'allume seul dès la nuit tombée.
- Télécommande infrarouge pour réglage de l'intensité et programmation horaire.
- Conçu en alliage résistant aux chocs, poussières et fortes intempéries.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SLA200",
            "Puissance d'éclairage": "200W LED",
            "Puissance panneau solaire": "25W (450 x 350 mm)",
            "Batterie": "LiFePO4 176Wh",
            "Autonomie": "Jusqu'à 20 heures en continu",
            "Dimensions du projecteur": "270 x 200 x 60 mm",
            "Contrôle": "Télécommande sans fil",
            "Indice de protection": "Étanche pour usage extérieur",
            "Garantie": "2 ans constructeur"
        },
        "image_file": "media_1795985206251_b9cbca40.jpg",
        "target_image": "projecteur-solaire-led-200w-sunland-vi-sla200.webp",
    },
    {
        "name": "Ventilateur Solaire Rechargeable avec Panneau Sunland Vi SFA200 (Batterie 6000mAh)",
        "sku": "SUN-SFA200-6000MAH",
        "category_slug": "ventilateurs",
        "price": 33500,
        "warranty": "1 an",
        "short_description": "Ventilateur sur pied solaire avec panneau monocristallin 18W, moteur 15W économique et batterie lithium 6000mAh intégrée.",
        "description": """Le ventilateur solaire Sunland Vi SFA200 est votre allié confort au quotidien, garantissant un flux d'air agréable même en l'absence de réseau électrique.

Points forts :
- Panneau solaire monocristallin 18W avec câble de raccordement pour recharger directement au soleil.
- Batterie lithium 6000 mAh intégrée pour ventiler de jour comme de nuit.
- Moteur 15W basse consommation fiable et silencieux.
- Grille protectrice renforcée, oscillation automatique et hauteur ajustable.
- Parfait pour la maison, le bureau ou la chambre à coucher.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SFA200",
            "Panneau solaire": "Monocristallin 18W",
            "Puissance ventilateur": "15W",
            "Batterie": "Lithium 6000 mAh intégrée",
            "Fonctions": "Oscillation automatique, pied télescopique réglable",
            "Garantie": "1 an constructeur"
        },
        "image_file": "media_1795986270273_c88f9403.jpg",
        "target_image": "ventilateur-solaire-sunland-vi-sfa200-6000mah.webp",
    },
    {
        "name": "Ventilateur Solaire Rechargeable avec Panneau et Télécommande Sunland Vi SFA300 (Batterie 9000mAh)",
        "sku": "SUN-SFA300-9000MAH",
        "category_slug": "ventilateurs",
        "price": 42500,
        "warranty": "1 an",
        "short_description": "Ventilateur sur pied solaire avec panneau monocristallin 18W, batterie lithium géante 9000mAh, télécommande sans fil et veilleuse LED.",
        "description": """Le modèle haut de gamme Sunland Vi SFA300 propose le summum du confort solaire avec sa batterie haute capacité de 9000 mAh et sa télécommande sans fil.

Points forts :
- Batterie lithium surdimensionnée de 9000 mAh pour une autonomie record sans aucune interruption.
- Panneau solaire monocristallin 18W haute captation d'énergie.
- Télécommande sans fil complète pour piloter la vitesse, l'oscillation et la minuterie à distance.
- Veilleuse LED d'appoint intégrée sur le boîtier de commande.
- Moteur puissant et silencieux de 15W adapté aux températures élevées de Bamako.
- Hauteur réglable et conception moderne élégante en blanc épuré.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Modèle": "SFA300",
            "Panneau solaire": "Monocristallin 18W",
            "Puissance ventilateur": "15W",
            "Batterie": "Lithium 9000 mAh haute autonomie",
            "Contrôle": "Télécommande sans fil incluse",
            "Éclairage": "Veilleuse LED intégrée",
            "Fonctions": "Oscillation automatique, pied télescopique réglable",
            "Garantie": "1 an constructeur"
        },
        "image_file": "media_1795986323164_86ba17dd.jpg",
        "target_image": "ventilateur-solaire-sunland-vi-sfa300-9000mah.webp",
    }
]

def main():
    brand, _ = Brand.objects.get_or_create(
        name="Sunland Vi",
        defaults={"slug": "sunland-vi", "description": "Équipements solaires, convertisseurs et batteries lithium haute performance."}
    )

    print(f"Marque : {brand.name}")

    for item in PRODUCTS_DATA:
        # Convert image to webp
        src_path = os.path.join(USER_UPLOADED_DIR, item["image_file"])
        dest_filename = item["target_image"]
        dest_path = os.path.join(MEDIA_ROOT, dest_filename)

        if os.path.exists(src_path):
            img = Image.open(src_path)
            img.convert('RGB').save(dest_path, 'WEBP', quality=90)
            print(f"Image convertie : {dest_filename}")
        else:
            print(f"ATTENTION : Image introuvable : {src_path}")

        cat = Category.objects.filter(slug=item["category_slug"]).first()
        if not cat:
            cat = Category.objects.filter(slug="energie-solaire-batteries").first()
            if not cat:
                cat = Category.objects.first()

        slug = slugify(item["name"])

        # Verification si le produit existe deja par SKU ou slug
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
                stock=15,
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
            product.stock = 15
            product.short_description = item["short_description"]
            product.description = item["description"]
            product.specifications = item["specifications"]
            product.is_active = True
            product.save()
            print(f"[MIS A JOUR] {product.name} ({product.price} FCFA)")

        # Image
        ProductImage.objects.filter(product=product).delete()
        rel_path = f"products/{dest_filename}"
        ProductImage.objects.create(
            product=product,
            image=rel_path,
            is_primary=True,
            alt_text=product.name
        )
        print(f"  -> Image associée : {rel_path}")

    print("\nTous les 11 produits solaires Sunland Vi ont été importés avec succès !")

if __name__ == '__main__':
    main()
