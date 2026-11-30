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

PRODUCTS_DATA = [
    {
        "name": "Cuisinière à Gaz 4 Feux 50x50 Roch Noire & Inox avec Four",
        "sku": "ROCH-CUIS-50X50-NOIR-92K",
        "category_slug": "cuisinieres-cuisson",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 92500,
        "warranty": "1 an",
        "stock": 12,
        "short_description": "Cuisinière à gaz 4 feux 50x50 cm Roch avec grand four intégré, bandeau inox brossé, châssis noir contemporain et couvercle de protection.",
        "description": """La cuisinière à gaz Roch 50x50 cm noire et inox offre un excellent rapport qualité/prix pour équiper votre cuisine avec un appareil fiable, élégant et économique.

Points forts :
- Table de cuisson à 4 brûleurs à gaz performants avec réglage précis de la flamme.
- Grilles émaillées robustes supportant facilement de grandes casseroles et marmites.
- Grand four à gaz intégré avec sole inférieure pour réussir gâteaux, gratins, poissons et viandes rôties.
- Couvercle supérieur rabattable protégeant la table de cuisson lorsqu'elle n'est pas utilisée.
- Porte du four avec hublot transparent et poignée ergonomique isolante athermique.
- Bandeau de commande supérieur en acier inoxydable brossé avec manettes ergonomiques en façade.
- Châssis noir mat moderne anti-taches et facile d'entretien au quotidien.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RGC-50x50 Black Series",
            "Dimensions": "50 x 50 x 85 cm (Format compact idéal pour tout espace)",
            "Nombre de feux": "4 feux vifs à gaz",
            "Four": "Four à gaz avec grille métallique chromée incluse",
            "Porte": "Porte avec hublot vitré et poignée isolante",
            "Couvercle": "Couvercle rabattable de protection",
            "Finition": "Corps noir avec panneau de contrôle supérieur en acier inoxydable",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796038183453_fe067140.jpg"),
                "target": "cuisiniere-gaz-roch-50x50-noir-face.webp",
                "is_primary": True,
                "alt": "Cuisinière à Gaz 4 Feux 50x50 Roch Noire et Inox Face Fermée"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796038191941_4a338385.jpg"),
                "target": "cuisiniere-gaz-roch-50x50-noir-dessus.webp",
                "is_primary": False,
                "alt": "Cuisinière à Gaz Roch 50x50 Table de Cuisson 4 Feux"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796038198273_ba1fff24.jpg"),
                "target": "cuisiniere-gaz-roch-50x50-noir-four.webp",
                "is_primary": False,
                "alt": "Cuisinière Roch 50x50 Intérieur Four Ouvert avec Grille"
            }
        ]
    },
    {
        "name": "Chauffe-Eau Électrique pour Douche Roch 30 Litres",
        "sku": "ROCH-CHAUFFE-EAU-30L",
        "category_slug": "sanitaire-chauffe-eau",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 69000,
        "warranty": "1 an",
        "stock": 15,
        "short_description": "Chauffe-eau électrique mural 30L Roch avec cuve émaillée haute résistance, thermostat réglable en façade, thermomètre analogique et voyant lumineux.",
        "description": """Le chauffe-eau électrique Roch 30 Litres assure une eau chaude abondante, rapide et à température idéale pour votre douche quotidienne à Bamako.

Points forts :
- Capacité de 30 Litres adaptée pour une utilisation familiale quotidienne en salle de bain.
- Cuve intérieure émaillée traitée contre le calcaire, la corrosion et la rouille pour une longévité maximale.
- Thermostat réglable en façade permettant d'ajuster facilement la température de l'eau.
- Cadran thermomètre analogique frontal indiquant la température de l'eau en temps réel.
- Isolation thermique en mousse de polyuréthane haute densité gardant l'eau chaude pendant de longues heures tout en économisant l'électricité.
- Dispositifs de sécurité intégrés : protection anti-surchauffe, coupure automatique et soupape de surpression fournie.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RWH-30L",
            "Capacité": "30 Litres",
            "Type": "Chauffe-eau électrique mural pour douche",
            "Thermostat": "Réglable en façade (OFF / Low / High)",
            "Indicateur": "Thermomètre analogique et voyant lumineux de chauffe",
            "Cuve": "Acier émaillé haute résistance anti-corrosion",
            "Isolation": "Polyuréthane haute densité à faible déperdition",
            "Sécurité": "Anti-surchauffe, coupure automatique, soupape incluse",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796038215465_cca9c9f5.jpg"),
                "target": "chauffe-eau-douche-roch-30-litres.webp",
                "is_primary": True,
                "alt": "Chauffe-Eau Électrique pour Douche Roch 30 Litres"
            }
        ]
    },
    {
        "name": "Fontaine Distributeur d'Eau Réfrigérant Roch 3 Robinets avec Cabine Frigo",
        "sku": "ROCH-FONTAINE-3ROB-CABINE",
        "category_slug": "petit-electromenager",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 98000,
        "warranty": "1 an",
        "stock": 10,
        "short_description": "Distributeur fontaine à eau réfrigérante Roch avec 3 robinets (froide, tempérée, chaude), cabine réfrigérée basse et sécurité enfant.",
        "description": """La fontaine à eau réfrigérante Roch est l'équipement indispensable pour les bureaux, salons, commerces et résidences, offrant de l'eau fraîche, tempérée ou chaude à tout moment de la journée.

Points forts :
- 3 robinets poussoirs ergonomiques indépendants : Eau fraîche glacée, Eau à température ambiante et Eau chaude (parfaite pour thés, cafés et infusions instantanés).
- Mini-cabine réfrigérée intégrée dans la partie basse pour conserver canettes, petites bouteilles de jus et en-cas au frais.
- Compresseur tropicalisé silencieux et économique assurant un refroidissement rapide même par forte chaleur.
- Sécurité enfant intégrée sur le robinet d'eau chaude pour prévenir tout risque de brûlure accidentelle.
- Bac récolte-gouttes amovible facile à vider et nettoyer.
- Compatible avec toutes les bonbonnes d'eau standard du commerce (10L, 15L, 19L / 20L).""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "Water Dispenser Série RWD",
            "Nombre de robinets": "3 robinets (Chaude, Ambiante, Glacée)",
            "Compartiment bas": "Mini-cabine réfrigérée intégrée (Cooling Cabinet)",
            "Refroidissement": "Compresseur frigorifique haute performance",
            "Sécurité": "Verrouillage de sécurité enfant sur l'eau chaude",
            "Compatibilité": "Bonbonnes d'eau standard 10L à 20L",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796038238092_0e6d73e5.jpg"),
                "target": "fontaine-distributeur-eau-roch-3-robinets-cabine.webp",
                "is_primary": True,
                "alt": "Fontaine Distributeur d'Eau Roch 3 Robinets avec Cabine Frigo"
            }
        ]
    },
    {
        "name": "Ensemble Meuble TV et Table Basse de Luxe Effet Cheminée 3D Flammes LED",
        "sku": "ENSEMBLE-TV-TABLE-CHEMINEE-375K",
        "category_slug": "le-salon-sejour",
        "brand_name": "Onizuka Luxury Home",
        "brand_slug": "onizouka-luxury-home",
        "price": 375000,
        "warranty": "2 ans",
        "stock": 5,
        "short_description": "Ensemble salon de prestige comprenant un meuble TV XXL avec foyer électrique effet cheminée 3D flammes LED et une table basse ovale en marbre assortie.",
        "description": """Transformez votre salon en un espace d'exception digne des plus grands palais avec cet ensemble meuble TV et table basse haut de gamme à effet cheminée contemporaine.

Composition de l'ensemble :
1. Grand meuble TV panoramique intégrant une cheminée électrique LED réaliste avec effet de flammes rougeoyantes et bûches incandescentes 3D (contrôle par télécommande). Plateau supérieur en marbre raffiné résistant aux rayures, soutenu par des montants dorés cannelés en éventail.
2. Table basse ovale coordonnée avec plateau en marbre poli, façades laquées blanches ou noires, caisson à double tiroir de rangement et piétement artistique doré.

Points forts :
- Ambiance chaleureuse et feutrée unique grâce aux flammes LED immersives sans fumée ni danger.
- Finitions dorées luxueuses résistantes à l'oxydation et plateaux en marbre poli résistant aux taches.
- Rangements fonctionnels intégrés pour décodeurs, consoles, télécommandes et accessoires de salon.
- Le joyau central de décoration pour les salons modernes à Bamako.""",
        "specifications": {
            "Marque": "Onizuka Luxury Home",
            "Composition": "Grand meuble TV avec cheminée LED + Table basse ovale assortie",
            "Effet cheminée": "Flammes LED 3D rougeoyantes réalistes avec télécommande",
            "Plateaux": "Marbre véritable poli haute densité anti-taches",
            "Détails décoratifs": "Colonnes et pieds cannelés dorés en éventail",
            "Rangements": "Tiroirs et niches de rangement spacieuses intégrées",
            "Garantie": "2 ans",
            "Style": "Luxe Contemporain Néo-Classique"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040250444_e34bbe92.jpg"),
                "target": "meuble-tv-table-cheminee-led-marbre-blanc.webp",
                "is_primary": True,
                "alt": "Ensemble Meuble TV et Table Basse Cheminée LED Marbre Blanc"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040243999_01937965.jpg"),
                "target": "meuble-tv-cheminee-led-showroom.webp",
                "is_primary": False,
                "alt": "Meuble TV Cheminée Flammes LED et Table Basse Showroom"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040257014_6ad528bb.jpg"),
                "target": "meuble-tv-table-cheminee-led-marbre-noir.webp",
                "is_primary": False,
                "alt": "Ensemble Meuble TV et Table Basse Cheminée Marbre Noir"
            }
        ]
    },
    {
        "name": "Panneau Solaire Monocristallin Haute Efficacité 550W (Half-Cut PERC)",
        "sku": "PANNEAU-SOLAIRE-550W-MONO",
        "category_slug": "energie-solaire-batteries",
        "brand_name": "Sunland Vi",
        "brand_slug": "sunland-vi",
        "price": 57000,
        "warranty": "10 ans",
        "stock": 40,
        "short_description": "Panneau solaire photovoltaïque 550W monocristallin technologie demi-cellules Half-Cut haute performance, cadre renforcé et connecteurs MC4 étanches IP68.",
        "description": """Le panneau solaire photovoltaïque monocristallin 550W délivre une puissance de pointe colossale avec un rendement supérieur à 21.3% pour alimenter vos installations solaires résidentielles et professionnelles à Bamako.

Points forts :
- Puissance crête réelle de 550W en technologie demi-cellules (Half-Cut Cell) réduisant les pertes d'énergie et optimisant la production en cas d'ombrage partiel.
- Cellules de silicium monocristallin de grade A assurant une production maximale même sous fort ensoleillement et températures sahéliennes élevées.
- Cadre rigide en aluminium anodisé argenté anti-torsion résistant aux vents violents et aux tempêtes de poussière.
- Verre trempé solaire de 3.2 mm haute transmission avec traitement anti-reflet et autonettoyant.
- Boîte de jonction étanche IP68 avec diodes by-pass et câbles précâblés équipés de connecteurs MC4 universels.
- Idéal pour coupler avec les convertisseurs hybrides et batteries lithium pour une autonomie énergétique totale.""",
        "specifications": {
            "Marque": "Sunland Vi",
            "Type de panneau": "Silicium Monocristallin Half-Cut (Demi-cellules)",
            "Puissance maximale (Pmax)": "550W",
            "Rendement du module": "> 21.3%",
            "Cadre": "Aluminium anodisé robuste résistant à la corrosion",
            "Boîte de jonction": "Étanche IP68 avec diodes by-pass intégrées",
            "Connectique": "Câbles 4mm² avec connecteurs MC4 universels",
            "Garantie constructeur": "10 ans produit / 25 ans rendement linéaire"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040274801_bb53c730.jpg"),
                "target": "panneau-solaire-monocristallin-550w-face-arriere.webp",
                "is_primary": True,
                "alt": "Panneau Solaire Monocristallin 550W Vue Face et Arrière"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040280751_a12bcd54.jpg"),
                "target": "panneau-solaire-monocristallin-550w-cellules.webp",
                "is_primary": False,
                "alt": "Panneau Solaire 550W Demi-Cellules Haute Performance"
            }
        ]
    },
    {
        "name": "Réfrigérateur Combiné NS 220 Litres Finition Inox Brossé",
        "sku": "NS-REF-COMBINE-220L",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "NS",
        "brand_slug": "ns",
        "price": 235000,
        "warranty": "1 an",
        "stock": 10,
        "short_description": "Réfrigérateur combiné 220L NS avec réfrigérateur supérieur spacieux et congélateur bas à 4 tiroirs coulissants transparents, classe A+.",
        "description": """Le réfrigérateur combiné NS 220 Litres offre une organisation de stockage idéale avec son compartiment réfrigérateur à portée de main en haut et son congélateur XXL en bas doté de 4 tiroirs coulissants.

Points forts :
- Capacité totale de 220 Litres parfaitement proportionnée pour les besoins d'un foyer moderne.
- Partie réfrigérateur haute : clayettes solides en verre trempé réglables, grand bac à légumes Fresh Zone et balconnets de porte profonds.
- Partie congélateur basse : 4 grands tiroirs transparents indépendants pour classer viandes, poissons, légumes et glaçons sans mélange d'odeurs.
- Finition inox brossé moderne et poignées ergonomiques chromées verticales.
- Classe énergétique A+ économique (244 kWh/an) avec compresseur tropicalisé résistant aux chaleurs de Bamako.
- Éclairage intérieur LED éclatant et froid homogène anti-givre.""",
        "specifications": {
            "Marque": "NS",
            "Modèle": "RFR-220 Combi",
            "Capacité totale": "220 Litres",
            "Configuration": "Combiné (Réfrigérateur haut + Congélateur bas)",
            "Congélateur": "4 tiroirs transparents indépendants",
            "Finition": "Acier inoxydable brossé avec poignées chromées",
            "Classe énergétique": "A+ Super Économique",
            "Garantie": "1 an constructeur (Garantie 1 An)"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040303354_24efaeaa.jpg"),
                "target": "refrigerateur-combine-ns-220-litres-face.webp",
                "is_primary": True,
                "alt": "Réfrigérateur Combiné NS 220 Litres Inox Brossé"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040297705_67a486b6.jpg"),
                "target": "refrigerateur-combine-ns-220-litres-interieur.webp",
                "is_primary": False,
                "alt": "Réfrigérateur Combiné NS 220L Intérieur 4 Tiroirs Congélateur"
            }
        ]
    },
    {
        "name": "Réfrigérateur Combiné 2 Portes Roch 145 Litres (RFR-145DB-W)",
        "sku": "ROCH-RFR145DB-149K",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 149000,
        "warranty": "1 an",
        "stock": 12,
        "short_description": "Réfrigérateur double porte 145L Roch Nature Fresh classe A+ ultra-silencieux (40dB), compartiment congélateur supérieur et serrure à clé.",
        "description": """Le réfrigérateur 2 portes Roch RFR-145DB-W (145 Litres) garantit une fraîcheur longue durée pour tous vos aliments avec une consommation d'énergie minimale.

Points forts :
- Capacité utile de 145 Litres (réfrigérateur + congélateur séparé en haut).
- Système de froid Nature Fresh maintenant humidité et vitamines des fruits et légumes.
- Serrure de sécurité avec clé intégrée sur la porte pour garder vos provisions sous contrôle.
- Classe énergétique A+ économique (113 kWh/an) et niveau sonore très bas (40 dB).
- Clayettes en verre trempé faciles à régler et nettoyer.
- Finition dark grey moderne anti-traces s'intégrant dans toutes les cuisines.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RFR-145DB-W (Nature Fresh)",
            "Capacité": "145 Litres",
            "Type": "Double porte (Congélateur haut / Réfrigérateur bas)",
            "Classe énergétique": "A+ (113 kWh/an)",
            "Niveau sonore": "40 dB (Très silencieux)",
            "Sécurité": "Fermeture intégrée avec clé",
            "Couleur": "Dark Grey / Gris anthracite moderne",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040394476_ba103f12.jpg"),
                "target": "refrigerateur-combine-roch-145-litres-rfr145db.webp",
                "is_primary": True,
                "alt": "Réfrigérateur 2 Portes Roch 145 Litres RFR-145DB-W"
            }
        ]
    },
    {
        "name": "Réfrigérateur Double Porte Roch 186 Litres (RFR-175DT-W)",
        "sku": "ROCH-RFR175DT-182K",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 182000,
        "warranty": "1 an",
        "stock": 10,
        "short_description": "Réfrigérateur 2 portes Roch 186L Nature Fresh avec grand congélateur supérieur, compresseur fiable tropicalisé, classe A+ et serrure à clé.",
        "description": """Le grand réfrigérateur double porte Roch RFR-175DT-W délivre un volume généreux de 186 Litres pour stocker sereinement toutes les courses familiales au frais.

Points forts :
- Volume spacieux de 186 Litres avec compartiment congélateur supérieur 4 étoiles pour surgélation rapide.
- Froid Nature Fresh homogène et compresseur tropicalisé conçu pour supporter les fortes chaleurs de Bamako.
- Serrure avec clé sur la porte inférieure du réfrigérateur.
- Étagères en verre trempé renforcé résistantes aux charges lourdes et grand bac à légumes transparent.
- Consommation électrique très modérée : classe A+ (124 kWh/an).
- Finition gris foncé métallisé anti-salissures élégante et poignée intégrée invisible.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RFR-175DT-W (Nature Fresh)",
            "Capacité": "186 Litres",
            "Configuration": "Double porte (Congélateur haut + Réfrigérateur bas)",
            "Classe énergétique": "A+ (124 kWh/an)",
            "Sécurité": "Serrure intégrée avec clé",
            "Clayettes": "Verre trempé haute résistance",
            "Couleur": "Dark Grey",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040409928_2ba4b2c6.jpg"),
                "target": "refrigerateur-double-porte-roch-186-litres-rfr175dt.webp",
                "is_primary": True,
                "alt": "Réfrigérateur Double Porte Roch 186 Litres RFR-175DT-W"
            }
        ]
    },
    {
        "name": "Réfrigérateur Double Porte Roch 132 Litres (RFR-125DT-W)",
        "sku": "ROCH-RFR125DT-115K",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 115000,
        "warranty": "1 an",
        "stock": 12,
        "short_description": "Réfrigérateur 2 portes compact Roch 132L Nature Fresh classe A+ (110 kWh/an) avec congélateur supérieur séparé, bac à légumes et clé.",
        "description": """Le réfrigérateur 2 portes Roch RFR-125DT-W (132 Litres) est le choix parfait pour les appartements, chambres d'hôtes ou petites familles cherchant un appareil complet, fiable et économique.

Points forts :
- Capacité totale de 132 Litres avec séparation nette entre congélateur supérieur et réfrigérateur bas.
- Froid rapide et constant avec thermostat réglable intérieur.
- Équipement intérieur complet : clayettes en verre, bac à légumes transparent, balconnets de porte et compartiment à œufs.
- Serrure à clé sur la porte du réfrigérateur.
- Très faible consommation d'énergie : classe A+ (110 kWh/an) et niveau sonore très bas (40 dB).
- Finition dark grey moderne avec pieds réglables pour une stabilité parfaite sur tout sol.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RFR-125DT-W",
            "Capacité totale": "132 Litres",
            "Type": "Double porte (Congélateur en haut)",
            "Consommation": "Classe A+ (110 kWh/an)",
            "Niveau sonore": "40 dB",
            "Sécurité": "Fermeture à clé",
            "Couleur": "Dark Grey",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040430349_572b3671.jpg"),
                "target": "refrigerateur-2-portes-roch-132-litres-face.webp",
                "is_primary": True,
                "alt": "Réfrigérateur 2 Portes Roch 132 Litres RFR-125DT-W Fermé"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040434895_f8b5baf3.jpg"),
                "target": "refrigerateur-2-portes-roch-132-litres-interieur.webp",
                "is_primary": False,
                "alt": "Réfrigérateur 2 Portes Roch 132 Litres Intérieur Ouvert"
            }
        ]
    },
    {
        "name": "Réfrigérateur Table-Top Double Porte Roch 90 Litres (RFR-110DT)",
        "sku": "ROCH-RFR110DT-90L-95K",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "Roch",
        "brand_slug": "roch",
        "price": 95000,
        "warranty": "1 an",
        "stock": 15,
        "short_description": "Réfrigérateur bar table-top 90L Roch avec double porte (vrai congélateur supérieur séparé), serrure à clé et panier métallique.",
        "description": """Le réfrigérateur bar Roch 90 Litres (RFR-110DT) est un modèle unique sur le marché : malgré son format compact table-top, il dispose d'une vraie configuration 2 portes avec compartiment congélateur totalement séparé !

Points forts :
- Capacité optimisée de 90 Litres (série 110 Roch) idéale pour bureaux, chambres à coucher, studios et chambres d'étudiants.
- Double porte pratique évitant toute perte de froid dans le congélateur quand on ouvre le réfrigérateur.
- Serrure de sécurité avec clé intégrée sur la porte basse.
- Compartiment bas équipé d'un panier métallique suspendu et de balconnets de porte pour canettes et bouteilles.
- Compresseur silencieux tropicalisé haute fiabilité face aux variations de tension.
- Finition gris métallisé élégante et compacte qui se glisse facilement sous un plan de travail.""",
        "specifications": {
            "Marque": "Roch",
            "Modèle": "RFR-110DT (Série 90L)",
            "Capacité": "90 Litres",
            "Configuration": "Double porte (Congélateur haut séparé + Réfrigérateur bas)",
            "Équipement": "Panier métallique inférieur, clayette, balconnets de porte",
            "Sécurité": "Serrure intégrée avec clé",
            "Compresseur": "Tropicalisé silencieux",
            "Couleur": "Gris métallisé argenté",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040456886_57276431.jpg"),
                "target": "refrigerateur-bar-roch-90l-double-porte-ferme.webp",
                "is_primary": True,
                "alt": "Réfrigérateur Bar Roch 90 Litres Double Porte Fermé"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040451553_466c9f0e.jpg"),
                "target": "refrigerateur-bar-roch-90l-double-porte-ouvert.webp",
                "is_primary": False,
                "alt": "Réfrigérateur Bar Roch 90 Litres Intérieur Ouvert"
            }
        ]
    },
    {
        "name": "Réfrigérateur Combiné NS 120 Litres (Congélateur Bas 2 Tiroirs)",
        "sku": "NS-REF-COMBINE-120L-125K",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "NS",
        "brand_slug": "ns",
        "price": 125000,
        "warranty": "1 an",
        "stock": 12,
        "short_description": "Réfrigérateur combiné compact 120L NS avec congélateur bas à 2 grands tiroirs transparents, classe A+ (188 kWh/an) et fermeture à clé.",
        "description": """Le réfrigérateur combiné NS 120 Litres réunit tous les atouts d'un combiné moderne dans un format compact, pratique et économique pour les petites cuisines et appartements.

Points forts :
- Capacité totale de 120 Litres répartie intelligemment entre réfrigérateur en haut et congélateur en bas.
- Congélateur bas équipé de 2 grands tiroirs transparents coulissants facilitant le rangement de vos surgelés.
- Réfrigérateur haut avec étagères modulables en verre, bac à légumes et balconnets de porte.
- Serrure de sécurité avec clé sur la porte inférieure.
- Classe énergétique A+ économique (188.1 kWh/an) et compresseur silencieux (45 dB).
- Finition gris métallisé argentée moderne avec joints de porte amovibles faciles à nettoyer.""",
        "specifications": {
            "Marque": "NS",
            "Modèle": "RFR-120 Combi",
            "Capacité totale": "120 Litres",
            "Configuration": "Combiné (Réfrigérateur haut + Congélateur bas 2 tiroirs)",
            "Consommation": "Classe A+ (188.1 kWh/an)",
            "Niveau sonore": "45 dB",
            "Sécurité": "Fermeture à clé",
            "Finition": "Gris métallisé argenté",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040538066_d9e0415c.jpg"),
                "target": "refrigerateur-combine-ns-120-litres-ferme.webp",
                "is_primary": True,
                "alt": "Réfrigérateur Combiné NS 120 Litres Fermé"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040544090_cd38cab3.jpg"),
                "target": "refrigerateur-combine-ns-120-litres-interieur.webp",
                "is_primary": False,
                "alt": "Réfrigérateur Combiné NS 120 Litres Intérieur Ouvert"
            }
        ]
    },
    {
        "name": "Grand Réfrigérateur Combiné NS 310 Litres Inox Premium",
        "sku": "NS-REF-COMBINE-310L-325K",
        "category_slug": "refrigerateurs-combines",
        "brand_name": "NS",
        "brand_slug": "ns",
        "price": 325000,
        "warranty": "1 an",
        "stock": 8,
        "short_description": "Grand réfrigérateur combiné familial 310L NS en acier inoxydable brossé avec congélateur bas à 3 grands tiroirs, clayettes en verre et serrure.",
        "description": """Le grand réfrigérateur combiné NS 310 Litres est le choix par excellence des familles nombreuses et des passionnés de cuisine cherchant volume, puissance de froid et esthétique inox haut de gamme.

Points forts :
- Capacité massive de 310 Litres offrant un espace de stockage généreux pour les courses de toute la semaine.
- Partie réfrigérateur haute panoramique : multi-clayettes en verre trempé renforcé, grand bac à légumes Fresh Crisper et balconnets de porte extra-larges.
- Partie congélateur basse : 3 grands tiroirs coulissants transparents renforcés pour organiser viandes, volailles, poissons et surgelés.
- Finition luxueuse en acier inoxydable brossé anti-traces avec poignée intégrée élégante.
- Serrure de sécurité avec clé intégrée sur la porte congélateur.
- Compresseur tropicalisé robuste et silencieux garantissant un froid constant sans givre excessif.""",
        "specifications": {
            "Marque": "NS",
            "Modèle": "RFR-310 Combi Inox",
            "Capacité totale": "310 Litres",
            "Configuration": "Combiné (Réfrigérateur haut + Congélateur bas 3 tiroirs)",
            "Matériau": "Acier inoxydable brossé premium anti-traces",
            "Tiroirs congélateur": "3 grands bacs tiroirs transparents renforcés",
            "Sécurité": "Serrure intégrée avec clé",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040560662_56719ae2.jpg"),
                "target": "refrigerateur-combine-ns-310-litres-inox-face.webp",
                "is_primary": True,
                "alt": "Grand Réfrigérateur Combiné NS 310 Litres Inox Face Fermée"
            },
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040566496_61117cf8.jpg"),
                "target": "refrigerateur-combine-ns-310-litres-inox-ouvert.webp",
                "is_primary": False,
                "alt": "Réfrigérateur Combiné NS 310L Intérieur Ouvert Multi-Clayettes"
            }
        ]
    },
    {
        "name": "Système d'Enceintes Multimédia 2.1 LG XBOOM LK72B (40W RMS Bluetooth)",
        "sku": "LG-XBOOM-LK72B-40W",
        "category_slug": "audio-enceintes-bluetooth",
        "brand_name": "LG",
        "brand_slug": "lg",
        "price": 57000,
        "warranty": "1 an",
        "stock": 20,
        "short_description": "Enceinte multimédia 2.1 LG XBOOM LK72B 40W RMS avec caisson de basses Bass Blast, Bluetooth, USB, SD, Radio FM et télécommande.",
        "description": """Vivez une expérience sonore puissante et immersive avec le système d'enceintes multimédia 2.1 LG XBOOM LK72B certifié par LG Electronics.

Points forts :
- Puissance audio réelle de 40W RMS avec technologie Bass Blast délivrant des basses profondes et percutantes pour musiques, films et jeux vidéo.
- Connectivité sans fil Bluetooth pour streamer instantanément vos morceaux depuis votre smartphone, tablette ou ordinateur portable.
- Multiples entrées multimédias : Port USB Host (lecture directe de clés USB), Lecteur de carte mémoire SD, Entrée AUX In (jack 3.5mm) et Tuner Radio FM intégré.
- Design audacieux noir avec anneaux acoustiques rouges dynamiques et écran digital LED en façade.
- Télécommande sans fil incluse permettant de piloter volume, égaliseur et pistes à distance.
- Possibilité de fixation murale pour les deux enceintes satellites afin d'optimiser l'espace du salon ou de la chambre.""",
        "specifications": {
            "Marque": "LG",
            "Modèle": "XBOOM LK72B",
            "Puissance de sortie": "40W RMS (Caisson de basses + 2 satellites)",
            "Technologie sonore": "Bass Blast (Basses profondes dynamiques)",
            "Connectivité sans fil": "Bluetooth",
            "Entrées multimédia": "USB Host, Carte SD, AUX in (3.5mm)",
            "Radio": "Tuner FM intégré avec mémorisation des stations",
            "Contrôle": "Télécommande sans fil infrarouge incluse",
            "Garantie": "1 an constructeur"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040584487_fcdd12db.jpg"),
                "target": "enceinte-bluetooth-lg-xboom-lk72b-40w.webp",
                "is_primary": True,
                "alt": "Système d'Enceintes Multimédia 2.1 LG XBOOM LK72B 40W RMS"
            }
        ]
    },
    {
        "name": "Bureau de Direction Luxe 140cm avec Caisson 3 Tiroirs à Clé",
        "sku": "BUREAU-LUX-140CM-NOIR-GRIS",
        "category_slug": "bureaux-salons-attente",
        "brand_name": "Onizuka Confort",
        "brand_slug": "onizouka-confort",
        "price": 122000,
        "warranty": "2 ans",
        "stock": 8,
        "short_description": "Bureau professionnel 140 cm en bois mélaminé haute résistance gris anthracite avec caisson latéral 3 tiroirs à clé, tirette et support unité centrale.",
        "description": """Le bureau de direction contemporain 140 cm Onizuka Confort allie élégance, robustesse et ergonomie pour travailler dans les meilleures conditions au bureau ou à domicile.

Points forts :
- Large plateau de travail de 140 cm en bois mélaminé haute densité finition chêne noir veiné résistant aux rayures, aux chocs et aux liquides.
- Caisson latéral intégré comprenant 3 tiroirs de rangement avec serrure centrale à clé pour sécuriser vos documents confidentiels et objets de valeur.
- Tiroir fin central sous plateau pour ranger stylos, carnets et accessoires de bureau.
- Passe-câble métallique encastré sur le plateau pour organiser proprement les câbles de votre ordinateur et écran.
- Pied métallique latéral design blanc courbé assurant une stabilité sans faille et un style moderne affirmé.
- Support indépendant sur roulettes inclus pour surélever l'unité centrale de votre ordinateur et faciliter le nettoyage.""",
        "specifications": {
            "Marque": "Onizuka Confort",
            "Longueur": "140 cm (Format direction confortable)",
            "Matériau": "Bois mélaminé haute densité + Piétement métal renforcé",
            "Rangement": "Caisson latéral 3 tiroirs coulissants avec fermeture à clé",
            "Organisation câbles": "Passe-câble circulaire intégré au plateau",
            "Accessoires": "Support roulant pour unité centrale inclus",
            "Garantie": "2 ans",
            "Usage": "Bureau de direction, bureau d'entreprise, télétravail"
        },
        "images": [
            {
                "src": os.path.join(USER_UPLOADED, "media_1796040607684_109e5447.jpg"),
                "target": "bureau-direction-luxe-140cm-noir-gris.webp",
                "is_primary": True,
                "alt": "Bureau de Direction Luxe 140cm Noir et Gris avec Caisson à Clé"
            }
        ]
    }
]

def main():
    server_data = []

    for item in PRODUCTS_DATA:
        # Brand lookup
        brand = Brand.objects.filter(slug=item["brand_slug"]).first()
        if not brand:
            brand = Brand.objects.filter(name=item["brand_name"]).first()
        if not brand:
            brand = Brand.objects.create(
                name=item["brand_name"],
                slug=item["brand_slug"],
                description=f"Produits certifiés {item['brand_name']}."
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

        # Images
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
    server_script_code = f'''# Auto-generated script for Lot 18 deployment on o2switch server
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
    print("Démarrage du déploiement Lot 18 (14 produits) sur le serveur o2switch...")
    for item in SERVER_PRODUCTS:
        brand = Brand.objects.filter(slug=item["brand_slug"]).first()
        if not brand:
            brand = Brand.objects.filter(name=item["brand_name"]).first()
        if not brand:
            brand = Brand.objects.create(
                name=item["brand_name"],
                slug=item["brand_slug"],
                description=f"Produits certifiés {{item['brand_name']}}."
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

    print("\\nDéploiement du Lot 18 (14 produits) terminé avec succès sur o2switch !")

if __name__ == '__main__':
    deploy()
'''
    server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot18_full_catalog.py')
    with open(server_script_path, 'w', encoding='utf-8') as f:
        f.write(server_script_code)
    print(f"\nScript serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} bytes)")

if __name__ == '__main__':
    main()
