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

brand_sharp = get_or_create_brand("Sharp", "sharp", "Électroménager japonais de haute technologie.")
brand_roch = get_or_create_brand("Roch", "roch", "Appareils électroménagers fiables et robustes.")
brand_innova = get_or_create_brand("Innova", "innova", "Électroménager moderne et accessible.")
brand_carlstrom = get_or_create_brand("Carlstrom", "carlstrom", "Spécialiste scandinave de la réfrigération et du froid commercial.")
brand_kysun = get_or_create_brand("Kysun Solar", "kysun-solar", "Batteries lithium LiFePO4 et solutions solaires industrielles.")
brand_onizuka = get_or_create_brand("Onizuka Confort", "onizuka-confort", "Mobilier d'accueil, salle à manger et confort professionnel.")

# Categories
cat_refrig = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()
cat_ventilation = Category.objects.filter(slug="ventilateurs").first() or Category.objects.filter(slug="climatisation").first()
cat_solaire = Category.objects.filter(slug="energie-solaire-batteries").first() or Category.objects.first()
cat_salle_manger = Category.objects.filter(slug="salle-a-manger-tables").first() or Category.objects.first()
cat_bureau_attente = Category.objects.filter(slug="bureaux-salons-attente").first() or Category.objects.first()

PRODUCTS = [
    {
        "name": "Banquette Salle d'Attente 3 Places Métallique (Acier Perforé Argenté)",
        "sku": "BANQUETTE-3P-METAL-ATTENTE-85K",
        "price": 85000,
        "stock": 20,
        "brand": brand_onizuka,
        "category": cat_bureau_attente,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046875502_904dc071.jpg"],
        "target_img_names": ["banquette-salle-attente-3-places-metallique-perforee.webp"],
        "short_description": "Banquette d'accueil 3 places en tôle d'acier perforé haute résistance, accoudoirs chromés ergonomiques et piètement renforcé pour cliniques, agences et réceptions.",
        "description": """Idéale pour les cliniques, cabinets médicaux, banques, agences, administrations, aéroports et halls d'accueil d'entreprises à Bamako, cette banquette 3 places métallique offre une robustesse exceptionnelle et un entretien d'une simplicité totale.

Points forts :
- 3 assises ergonomiques individuelles en tôle d'acier perforé évitant l'accumulation de chaleur.
- Poutre transversale porteuse renforcée supportant jusqu'à 450 kg de charge répartie (150 kg par assise).
- Accoudoirs profilés aux extrémités pour un confort d'appui optimal et faciliter le lever des visiteurs.
- Piétements stables en forme de patins en acier avec embouts antidérapants réglables.
- Finition laquée époxy argentée traitée anti-corrosion, anti-rayures et facile à désinfecter.""",
        "specifications": {
            "Capacité": "3 places assises",
            "Matière": "Acier galvanisé & tôle perforée laquée époxy",
            "Charge maximale": "450 kg (150 kg par siège)",
            "Dimensions": "175 cm (L) x 65 cm (P) x 78 cm (H)",
            "Accoudoirs": "2 accoudoirs aux extrémités",
            "Coloris": "Gris argenté métallisé",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Réfrigérateur Combiné Inverter Sharp SJ-S360 253 Litres (Garantie Compresseur 10 Ans)",
        "sku": "SHARP-FRIGO-INVERTER-SJ-S360-253L-385K",
        "price": 385000,
        "stock": 8,
        "brand": brand_sharp,
        "category": cat_refrig,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046899936_d022cf79.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046904857_330bdccc.jpg"
        ],
        "target_img_names": [
            "refrigerateur-sharp-inverter-sj-s360-253l-face.webp",
            "refrigerateur-sharp-inverter-sj-s360-253l-interieur.webp"
        ],
        "short_description": "Réfrigérateur 2 portes Sharp Inverter 253 litres modèle SJ-S360, froid ventilé No Frost, économie d'énergie record et compresseur Inverter garanti 10 ans.",
        "description": """Le Réfrigérateur Sharp SJ-S360 Inverter 253 Litres est le fleuron de la technologie de conservation japonaise. Doté du compresseur J-Tech Inverter haute performance garanti 10 ans, il adapte sa vitesse de refroidissement en temps réel pour maintenir une fraîcheur stable avec une consommation d'énergie ultra-réduite.

Points forts :
- Moteur J-Tech Inverter Sharp : silence de fonctionnement absolu, refroidissement ultra-rapide et garantie compresseur 10 ans.
- Capacité idéale de 253 litres adaptée aux exigences de stockage des ménages.
- Froid ventilé No Frost empêchant la formation de givre et préservant les vitamines des aliments.
- Système de désodorisation Ag+ Nano Deodorizer éliminant 99% des bactéries et mauvaises odeurs.
- Clayettes en verre trempé pouvant supporter jusqu'à 100 kg chacune.""",
        "specifications": {
            "Marque": "Sharp",
            "Modèle": "SJ-S360 Inverter Series",
            "Capacité totale": "253 Litres",
            "Technologie compresseur": "J-Tech Inverter (Garantie 10 ans)",
            "Système de froid": "No Frost ventilé sans givre",
            "Finition": "Gris acier brossé noble",
            "Garantie": "2 ans générale / 10 ans compresseur"
        }
    },
    {
        "name": "Refroidisseur d'Air Évaporatif Industriel Mural Grand Espace - Modèle Petit",
        "sku": "REFROIDISSEUR-INDUS-MURAL-PETIT-270K",
        "price": 270000,
        "stock": 5,
        "brand": brand_onizuka,
        "category": cat_ventilation,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046950808_381fea4a.jpg"],
        "target_img_names": ["refroidisseur-industriel-mural-grand-espace-petit.webp"],
        "short_description": "Climatiseur évaporatif industriel mural grand débit, modèle Petit pour surfaces jusqu'à 100-150 m², soufflerie canalisée haute pression et châssis mobile sur roulettes.",
        "description": """Conçu pour refroidir efficacement les ateliers, entrepôts, restaurants, mosquées, salles de réception et grands magasins à Bamako où les climatiseurs traditionnels sont trop coûteux, ce refroidisseur industriel évaporatif mural propulse un flux d'air rafraîchi et humidifié puissant.

Points forts :
- Capacité de couverture jusqu'à 100-150 m² avec débit d'air puissant.
- Gaine de soufflage directionnelle coudée avec volets d'orientation réglables.
- Panneaux évaporatifs alvéolaires 4 faces haute efficacité thermique.
- Châssis métallique renforcé monté sur roulettes de manutention robustes.
- Consommation électrique minimale comparée à une climatisation centrale.""",
        "specifications": {
            "Gamme": "Industrielle Grand Espace",
            "Version": "Petit Modèle (100 à 150 m²)",
            "Débit d'air": "18 000 m³/h",
            "Panneaux": "Nid d'abeille 4 faces haute rétention",
            "Installation": "Mural / Traversée de paroi ou mobile sur roulettes",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Refroidisseur d'Air Évaporatif Industriel Mural Grand Espace - Modèle Moyen",
        "sku": "REFROIDISSEUR-INDUS-MURAL-MOYEN-375K",
        "price": 375000,
        "stock": 5,
        "brand": brand_onizuka,
        "category": cat_ventilation,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046950808_381fea4a.jpg"],
        "target_img_names": ["refroidisseur-industriel-mural-grand-espace-moyen.webp"],
        "short_description": "Refroidisseur industriel évaporatif mural modèle Moyen pour surfaces de 200 à 300 m², turbine grand débit et réservoir d'eau haute capacité.",
        "description": """Version intermédiaire haute puissance de notre refroidisseur industriel mural, idéale pour rafraîchir des espaces professionnels de 200 à 300 m² (hangars de stockage, usines, supermarchés, salles polyvalentes).

Points forts :
- Débit d'air de 25 000 m³/h assurant un renouvellement continu et un abaissement de température immédiat.
- Gaine de diffusion grand format avec grilles motorisées.
- Structure en polypropylène vierge thermoformé résistant aux UV et à la corrosion.
- Économie énergétique de 85% par rapport à un système de climatisation compresseur équivalent.""",
        "specifications": {
            "Gamme": "Industrielle Grand Espace",
            "Version": "Modèle Moyen (200 à 300 m²)",
            "Débit d'air": "25 000 m³/h",
            "Alimentation": "220-240V monophasé haute efficacité",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Refroidisseur d'Air Évaporatif Industriel Mural Grand Espace - Grand Modèle Géant",
        "sku": "REFROIDISSEUR-INDUS-MURAL-GRAND-800K",
        "price": 800000,
        "stock": 3,
        "brand": brand_onizuka,
        "category": cat_ventilation,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046950808_381fea4a.jpg"],
        "target_img_names": ["refroidisseur-industriel-mural-grand-espace-grand.webp"],
        "short_description": "Centrale de refroidissement évaporatif industrielle géante pour très grands volumes (500 m² et plus), débit colossal 35 000+ m³/h et commande électronique avancée.",
        "description": """Le colosse de la réfrigération évaporative industrielle : ce modèle Grand est conçu pour climatiser des complexes industriels, immenses entrepôts logistiques, gymnases, grands centres commerciaux et cours couvertes jusqu'à plus de 500 m².

Points forts :
- Puissance de soufflage colossale supérieure à 35 000 m³/h.
- Grande gaine d'insufflation renforcée avec buses orientables haute portée.
- Pompe à eau industrielle submersible anti-calcaire avec filtre autonettoyant.
- Pupitre de commande mural digital avec contrôle de vitesse variable et sonde hygrométrique.""",
        "specifications": {
            "Gamme": "Industrielle Grand Espace",
            "Version": "Grand Modèle Professionnel (500 m² et plus)",
            "Débit d'air": "35 000+ m³/h",
            "Moteur": "Moteur industriel cuivre 100% à service continu 24/7",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Réfrigérateur Frigo Bar Carlstrom 95 Litres (Finition Blanche & Sécurité Clé)",
        "sku": "FRIGO-BAR-CARLSTROM-95L-100K",
        "price": 100000,
        "stock": 15,
        "brand": brand_carlstrom,
        "category": cat_refrig,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046971031_f83a3664.jpg"],
        "target_img_names": ["refrigerateur-frigo-bar-carlstrom-95-litres-blanc.webp"],
        "short_description": "Frigo bar Carlstrom 95L haute performance, compartiment freezer à glaçons, clayettes ajustables, bac à légumes et porte sécurisée par serrure à clé.",
        "description": """Le frigo bar 95 litres Carlstrom Beverage Cooler est l'appareil indispensable pour les chambres d'hôtel, bureaux de direction, studios d'étudiants ou salons privatifs. Il offre une capacité de rangement spacieuse pour canettes, grandes bouteilles d'eau et denrées fraîches tout en conservant un format compact.

Points forts :
- Capacité nette de 95 litres avec compartiment freezer supérieur pour glaçons.
- Balconnets de porte spacieux pouvant accueillir de grandes bouteilles de 1,5L et des canettes.
- Clayettes filaires amovibles et bac inférieur transparent pour fruits et légumes.
- Serrure à clé intégrée sur la porte pour préserver vos boissons et médicaments en toute confidentialité.
- Fonctionnement silencieux et compresseur économique adapté aux températures tropicales.""",
        "specifications": {
            "Marque": "Carlstrom",
            "Modèle": "Beverage Cooler 95L",
            "Capacité": "95 Litres",
            "Freezer": "Bac à glaçons intégré avec portillon",
            "Sécurité": "Serrure avec clé fournie",
            "Coloris": "Blanc laqué / Flancs noirs texturés",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Réfrigérateur Frigo Bar Roch Black Édition 60 Litres (Finition Noir Mat)",
        "sku": "FRIGO-BAR-ROCH-BLACK-EDITION-66K",
        "price": 66500,
        "stock": 20,
        "brand": brand_roch,
        "category": cat_refrig,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796046995029_28aa4e42.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047000269_a6263f64.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047004662_eb9d8d08.jpg"
        ],
        "target_img_names": [
            "refrigerateur-bar-roch-black-edition-face.webp",
            "refrigerateur-bar-roch-black-edition-ouvert.webp",
            "refrigerateur-bar-roch-black-edition-showroom.webp"
        ],
        "short_description": "Frigo bar Roch Black Édition élégant noir mat, format cubique compact, compartiment freezer, thermostat réglable et serrure à clé.",
        "description": """Avec son look ultra-chic noir mat 'Black Édition', ce mini réfrigérateur bar Roch allie compacité, esthétique contemporaine et efficacité de refroidissement. Parfait pour une chambre, un bureau exécutif ou un bar privé.

Points forts :
- Finition extérieure Noir Mat 'Black Édition' sobre et haut de gamme.
- Compartiment freezer à glaçons intégré avec régulateur de température mécanique.
- Serrure à clé en façade assurant la sécurité de vos boissons et snacks.
- Balconnets de contre-porte adaptés aux canettes et bouteilles.
- Compresseur tropicalisé basse consommation silencieux.""",
        "specifications": {
            "Marque": "Roch",
            "Série": "Black Édition Nature Fresh",
            "Capacité": "Format compact Frigo Bar (environ 50-60L)",
            "Coloris": "Noir Mat Carbone",
            "Équipements": "Freezer, clayette métal, serrure à clé",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Ensemble Salle à Manger Grand Luxe 6 Places Marbre Noir & Piètement Colonne Chromée",
        "sku": "SALLE-MANGER-6P-MARBRE-NOIR-PIED-COLONNE-370K",
        "price": 370000,
        "stock": 6,
        "brand": brand_onizuka,
        "category": cat_salle_manger,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047038955_6c241d26.jpg"],
        "target_img_names": ["salle-a-manger-marbre-luxueux-6-places-noir-chrome.webp"],
        "short_description": "Table de salle à manger 6 places plateau marbre noir miroir avec piètement architectural en colonnes d'acier chromé argenté et 6 chaises capitonnées noir et or.",
        "description": """Cette salle à manger 6 places d'exception transforme votre séjour en une salle de réception digne des plus grands palaces. Sa table rectangulaire arbore un somptueux plateau en marbre noir poli miroir reposant sur des pieds sculpturaux formés de faisceaux de colonnes métalliques argentées.

Points forts :
- Plateau en marbre trempé haute brillance noir profond avec reflets luxueux, résistant à la chaleur et aux rayures.
- Piétements d'angle architecturaux formés de tubes verticaux en acier chromé poli façon orgue baroque.
- 6 chaises grand confort au dossier capitonné en losanges avec surpiqûres couture et pieds fuselés noirs rehaussés d'embouts dorés.
- Assise moelleuse rembourrée de mousse haute densité pour de longs repas conviviaux.""",
        "specifications": {
            "Capacité": "6 personnes (Table + 6 Chaises incluses)",
            "Plateau": "Marbre noir poli miroir haute densité",
            "Piètement table": "Colonnes en acier chromé argenté brillant",
            "Chaises": "6 chaises capitonnées velours/cuir noir avec embouts pieds or",
            "Dimensions table": "150-160 cm (L) x 90 cm (l) x 75 cm (H)",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Batterie Lithium KYSUN Solar LiFePO4 5 kWh 24V (200Ah Haute Capacité)",
        "sku": "BATTERIE-LITHIUM-KYSUN-5KWH-24V-450K",
        "price": 450000,
        "stock": 10,
        "brand": brand_kysun,
        "category": cat_solaire,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047055205_2167c7b3.jpg"],
        "target_img_names": ["batterie-lithium-kysun-5kwh-24v-200ah-lifepo4.webp"],
        "short_description": "Batterie solaire lithium LiFePO4 KYSUN 5.12 kWh 24V 200Ah en armoire verticale mobile sur roulettes, BMS intelligent intégré, durée de vie supérieure à 6000 cycles.",
        "description": """La batterie lithium LiFePO4 KYSUN 5 kWh 24V est la solution de stockage solaire la plus fiable et durable pour alimenter vos réfrigérateurs, téléviseurs, climatiseurs, ventilateurs et éclairages 24h/24 sans dépendre du réseau EDM à Bamako.

Points forts :
- Chimie Lithium Fer Phosphate (LiFePO4) : la technologie la plus sûre au monde, sans risque d'échauffement ni d'incendie.
- Capacité énergétique de 5 kWh (200Ah sous 24V nominal) offrant une autonomie prolongée jour et nuit.
- Durée de vie exceptionnelle de plus de 6000 cycles de décharge (soit plus de 10 à 15 ans d'utilisation quotidienne).
- BMS (Battery Management System) intelligent intégré protégeant contre les surtensions, décharges profondes et courts-circuits.
- Châssis vertical robuste en acier laqué blanc avec poignées ergonomiques et roulettes pivotantes pour un déplacement aisé.""",
        "specifications": {
            "Marque": "KYSUN Solar",
            "Technologie": "LiFePO4 (Lithium Fer Phosphate)",
            "Énergie stockée": "5.12 kWh",
            "Tension nominale": "24V (ou 25.6V / 200Ah)",
            "Cycles de vie": "> 6000 cycles à 80% DoD",
            "BMS": "BMS intelligent intégré haute précision",
            "Format": "Armoire verticale mobile sur 4 roulettes",
            "Garantie": "5 ans constructeur"
        }
    },
    {
        "name": "Réfrigérateur Frigo Bar Innova 90 Litres Classe A+ (Modèle IN120 Gris Silver)",
        "sku": "FRIGO-BAR-INNOVA-90L-IN120-87K",
        "price": 87500,
        "stock": 15,
        "brand": brand_innova,
        "category": cat_refrig,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047086357_5b7b2f03.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047091334_d5ad782a.jpg"
        ],
        "target_img_names": [
            "refrigerateur-bar-innova-90l-in120-face.webp",
            "refrigerateur-bar-innova-90l-in120-ouvert.webp"
        ],
        "short_description": "Frigo bar 90L Innova modèle IN120 gris silver classe énergétique A+, compartiment freezer glaçons, thermostat ajustable et serrure à clé.",
        "description": """Le réfrigérateur bar Innova 90 Litres (modèle officiel IN120) offre un équilibre parfait entre compacité, esthétique silver raffinée et performance frigorifique. Avec sa classe énergétique A+, il consomme un minimum d'électricité tout en maintenant vos boissons et aliments parfaitement glacés.

Points forts :
- Capacité optimale de 90 litres avec compartiment freezer supérieur à portillon.
- Clayettes transparentes amovibles et bac à légumes transparent grand format.
- Contre-porte ergonomique avec multiples balconnets pour canettes et grandes bouteilles.
- Serrure à clé intégrée sur la partie basse de la porte pour sécuriser le contenu.
- Finition gris silver élégante s'intégrant discrètement dans tous les bureaux et chambres.""",
        "specifications": {
            "Marque": "Innova",
            "Modèle": "IN120 Silver",
            "Capacité": "90 Litres",
            "Classe énergétique": "A+",
            "Équipements": "Freezer, bac à légumes, clayettes modulables, serrure à clé",
            "Coloris": "Gris Silver métallisé",
            "Garantie": "1 an"
        }
    }
]

print(f"--- TRAITEMENT DU LOT 21 ({len(PRODUCTS)} PRODUITS) ---")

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

# Génération du script serveur autonome
server_script_code = f'''# Auto-generated script to deploy Lot 21 Multisectoriel on o2switch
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
    print("=== DÉPLOIEMENT LOT 21 MULTISECTORIEL SUR O2SWITCH ===")
    
    # Brands helper
    brands = {{}}
    for bslug, bname, bdesc in [
        ("sharp", "Sharp", "Électroménager japonais de haute technologie."),
        ("roch", "Roch", "Appareils électroménagers fiables et robustes."),
        ("innova", "Innova", "Électroménager moderne et accessible."),
        ("carlstrom", "Carlstrom", "Spécialiste scandinave de la réfrigération et du froid commercial."),
        ("kysun-solar", "Kysun Solar", "Batteries lithium LiFePO4 et solutions solaires industrielles."),
        ("onizuka-confort", "Onizuka Confort", "Mobilier d'accueil, salle à manger et confort professionnel.")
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

    print("\\n=== TOUS LES PRODUITS DU LOT 21 ONT ÉTÉ DÉPLOYÉS AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot21_multisectoriel.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
