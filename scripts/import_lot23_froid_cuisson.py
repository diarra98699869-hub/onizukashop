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

brand_innova = get_or_create_brand("Innova", "innova", "Électroménager moderne, design et haute efficacité énergétique.")
brand_victoria = get_or_create_brand("Victoria", "victoria", "Spécialiste du froid tropicalisé, congélateurs solaires et robustesse extrême.")
brand_kaysun = get_or_create_brand("Kaysun", "kaysun", "Équipements de cuisine et cuisson fiables, sécurisés et performants.")
brand_smart_tech = get_or_create_brand("Smart Tech", "smart-tech", "Appareils de climatisation, rafraîchissement d'air et confort intérieur.")

# Helper Categories
cat_refrig = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()
cat_congel_vert = Category.objects.filter(slug="congelateurs-verticaux").first() or cat_refrig
cat_cuisson = Category.objects.filter(slug="cuisinieres-cuisson").first() or Category.objects.filter(slug="electromenager-cuisine").first()
cat_ventilation = Category.objects.filter(slug="ventilateurs").first() or Category.objects.filter(slug="climatisation").first()

PRODUCTS = [
    {
        "name": "Réfrigérateur Double Porte INNOVA 135 Litres TM-335 avec Fontaine à Eau Fraîche",
        "sku": "FRIGO-INNOVA-TM335-135L-FONTAINE-185K",
        "price": 185000,
        "stock": 10,
        "brand": brand_innova,
        "category": cat_refrig,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047934527_0672ecef.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047955806_107fb46f.jpg"
        ],
        "target_img_names": [
            "refrigerateur-innova-135l-fontaine-tm335-face.webp",
            "refrigerateur-innova-135l-fontaine-tm335-ouvert.webp"
        ],
        "short_description": "Réfrigérateur double porte INNOVA TM-335 de 135L avec fontaine distributeur d'eau fraîche intégrée en façade, compartiment congélateur haut et finition inox brossé.",
        "description": """Le réfrigérateur double porte INNOVA TM-335 allie compacité idéale et grand confort d'utilisation grâce à son distributeur d'eau fraîche encastré en façade.
Permettant de se servir de l'eau glacée sans jamais ouvrir la porte, il préserve le froid intérieur et minimise la consommation d'énergie.

Points forts :
- Distributeur d'eau fraîche en façade pratique avec réservoir indépendant facile à recharger et nettoyer.
- Capacité totale de 135 litres parfaitement compartimentée entre réfrigération et congélation.
- Compartiment congélateur supérieur 4 étoiles pour glaçons, glaces et conservation des viandes.
- Clayettes intérieures en verre trempé réglables, bac à légumes transparent et balconnets de porte spacieux.
- Serrure à clé intégrée pour verrouiller et sécuriser vos provisions.
- Finition Inox Silver anti-traces élégante et compresseur tropicalisé silencieux.""",
        "specifications": {
            "Marque": "INNOVA",
            "Modèle": "TM-335",
            "Capacité totale": "135 Litres",
            "Distributeur": "Fontaine à eau fraîche intégrée en façade",
            "Configuration": "Double porte (Congélateur haut / Réfrigérateur bas)",
            "Sécurité": "Serrure à clé intégrée",
            "Finition": "Gris Inox Satiné",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Rafraîchisseur & Humidificateur d'Air Mobile sur Pied 20 Litres",
        "sku": "RAFRAICHISSEUR-AIR-MOBILE-20L-60K",
        "price": 60000,
        "stock": 20,
        "brand": brand_smart_tech,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047974018_5ada0123.jpg"
        ],
        "target_img_names": [
            "rafraichisseur-air-humidificateur-mobile-20l.webp"
        ],
        "short_description": "Rafraîchisseur d'air évaporatif et humidificateur mobile 20L monté sur pied surélevé avec roulettes 360°, oscillation automatique et faible consommation.",
        "description": """Combattez efficacement la chaleur sèche et les canicules grâce à ce rafraîchisseur et humidificateur d'air mobile de 20 litres.
Monté sur un pied surélevé à roulettes multidirectionnelles, il diffuse une brise fraîche et humide à hauteur idéale dans votre salon, chambre ou bureau.

Points forts :
- Réservoir d'eau de 20 litres offrant de longues heures de rafraîchissement continu sans réapprovisionnement fréquent.
- Système d'humidification évaporatif écologique : abaisse la température ambiante de plusieurs degrés sans gaz frigorigène nocif.
- Pied ergonomique surélevé assurant une diffusion optimale du flux d'air au niveau du lit ou des canapés.
- Grille frontale à lamelles oscillantes pour une couverture large de la pièce.
- Roulettes 360° robustes pour déplacer l'appareil sans aucun effort d'une pièce à l'autre.
- Très faible consommation d'énergie, idéal pour un fonctionnement prolongé ou sur installation solaire.""",
        "specifications": {
            "Capacité du réservoir": "20 Litres",
            "Type": "Rafraîchisseur d'air évaporatif & humidificateur sur pied",
            "Mobilité": "4 roulettes pivotantes 360°",
            "Oscillation": "Balayage d'air automatique",
            "Usage": "Salon, chambre, bureau, terrasse couverte",
            "Consommation": "Économique (faible puissance électrique)",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Cuisinière Électrique Tout-en-Un Kaysun 50x50cm (4 Plaques Fonte + Four Électrique)",
        "sku": "CUISINIERE-ELECTRIQUE-KAYSUN-50X50-195K",
        "price": 195000,
        "stock": 12,
        "brand": brand_kaysun,
        "category": cat_cuisson,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796047990460_682226a2.jpg"
        ],
        "target_img_names": [
            "cuisiniere-electrique-kaysun-50x50cm-4-feux.webp"
        ],
        "short_description": "Cuisinière 100% électrique Kaysun 50x50cm avec 4 foyers à plaques chauffantes en fonte, grand four électrique à porte vitrée et couvercle de protection rabattable.",
        "description": """La cuisinière électrique Kaysun 50x50 cm est la solution parfaite pour cuisiner en toute sérénité sans dépendre des bouteilles de gaz.
Alliant compacité et puissance thermique, elle s'intègre harmonieusement dans toutes les cuisines modernes tout en offrant des performances de cuisson exceptionnelles.

Points forts :
- Table de cuisson 4 foyers électriques en fonte solide : montée en température rapide et excellente rétention de chaleur.
- Grand four électrique intégré avec contrôle thermostatique précis pour réussir rôtis, gâteaux, pains et gratins.
- Porte du four double vitrage haute isolation thermique protégeant des brûlures et réduisant les pertes de chaleur.
- Format compact 50 x 50 cm optimisé pour les appartements et cuisines sans perte d'espace.
- Couvercle supérieur rabattable en métal protégeant la table de cuisson contre la poussière lorsqu'elle n'est pas utilisée.
- Manettes ergonomiques robustes avec témoins lumineux de fonctionnement.""",
        "specifications": {
            "Marque": "Kaysun",
            "Dimensions": "50 cm x 50 cm x 85 cm",
            "Foyers": "4 plaques chauffantes électriques en fonte",
            "Four": "Four électrique grande capacité avec thermostat réglable",
            "Porte": "Double vitrage tempéré haute résistance",
            "Couvercle": "Métallique rabattable",
            "Alimentation": "220-240V / 50Hz",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Réfrigérateur Double Porte Victoria 135 Litres Congélation Supérieure",
        "sku": "FRIGO-VICTORIA-135L-DOUBLE-PORTE-145K",
        "price": 145000,
        "stock": 15,
        "brand": brand_victoria,
        "category": cat_refrig,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048004492_4673484c.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048009488_2cec827d.jpg"
        ],
        "target_img_names": [
            "refrigerateur-victoria-135l-double-porte-face.webp",
            "refrigerateur-victoria-135l-double-porte-ouvert.webp"
        ],
        "short_description": "Réfrigérateur double porte Victoria 135L avec compartiment congélateur haut indépendant, thermostat réglable, serrure de sécurité et compresseur tropicalisé.",
        "description": """Le réfrigérateur double porte Victoria 135 Litres est réputé pour sa robustesse légendaire et sa capacité à maintenir un froid intense même par temps de forte chaleur.
Sa conception deux portes sépare hermétiquement la congélation de la réfrigération pour une efficacité énergétique maximale.

Points forts :
- Capacité nette de 135 litres idéale pour les familles, célibataires exigeants ou bureaux.
- Congélateur haut séparé puissant permettant de congeler viandes, poissons et préparer des glaçons rapidement.
- Partie réfrigérateur bien agencée avec clayettes amovibles, balconnet à bouteilles et casier à œufs.
- Serrure à clé extérieure pour sécuriser le contenu de l'appareil.
- Isolation thermique renforcée maintenant le froid durant plusieurs heures en cas de coupure de courant.
- Compresseur tropicalisé haute durabilité spécialement conçu pour le climat malien.""",
        "specifications": {
            "Marque": "Victoria",
            "Capacité totale": "135 Litres",
            "Type": "Double Porte (Congélateur en haut / Réfrigérateur en bas)",
            "Classe climatique": "T (Tropicalisé - résiste aux fortes chaleurs)",
            "Sécurité": "Serrure à clé intégrée",
            "Couleur": "Gris Silver Satiné",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Congélateur Vertical DC Solaire Victoria BD198 (12V / 24V) 7 Compartiments",
        "sku": "CONGELATEUR-SOLAIRE-DC-VICTORIA-BD198-325K",
        "price": 325000,
        "stock": 6,
        "brand": brand_victoria,
        "category": cat_congel_vert,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048032944_83d73e10.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048038791_1449d03a.jpg"
        ],
        "target_img_names": [
            "congelateur-solaire-dc-victoria-bd198-face.webp",
            "congelateur-solaire-dc-victoria-bd198-ouvert.webp"
        ],
        "short_description": "Congélateur vertical 100% DC solaire Victoria BD198 fonctionnant directement sur batterie 12V/24V avec 7 étagères de congélation rapide et serrure.",
        "description": """Le congélateur vertical solaire Victoria BD198 est conçu pour fonctionner directement sur une installation solaire ou un banc de batteries en courant continu DC 12V ou 24V, sans nécessiter de convertisseur/onduleur !
Fini les pertes d'énergie dues à la conversion AC/DC : son compresseur DC haute efficacité consomme un minimum d'énergie tout en délivrant une puissance de congélation extrême.

Points forts :
- Alimentation directe DC 12V / 24V : se branche directement sur batterie solaire grâce aux câbles pinces fournis.
- 7 étagères de congélation rapide permettant de classer viandes, poissons, légumes et sachets de glace en toute clarté.
- Porte verticale avec joints magnétiques épais et serrure à clé intégrée pour verrouiller le congélateur.
- Idéal pour les zones périurbaines, campements, fermes, boutiques et résidences alimentées à l'énergie solaire.
- Économie maximale d'énergie : élimine le besoin d'un gros onduleur 220V qui consomme en continu.""",
        "specifications": {
            "Marque": "Victoria",
            "Modèle": "BD198 DC Solar",
            "Tension d'alimentation": "Courant Continu DC 12V / 24V automatique",
            "Rangement": "7 étagères / compartiments de congélation rapide",
            "Accessoires inclus": "Câbles de raccordement batterie avec pinces crocodiles",
            "Sécurité": "Serrure à clé intégrée",
            "Finition": "Silver tropicalisé",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Refroidisseur d'Air Solaire & Rechargeable Victoria MT-45 (65 Litres) avec Écran Numérique",
        "sku": "REFROIDISSEUR-RECHARGEABLE-SOLAIRE-VICTORIA-65L-220K",
        "price": 220000,
        "stock": 8,
        "brand": brand_victoria,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048139985_a5d91fbe.jpg"
        ],
        "target_img_names": [
            "refroidisseur-rechargeable-solaire-victoria-65l-mt45.webp"
        ],
        "short_description": "Refroidisseur d'air hybride rechargeable et solaire Victoria MT-45 de 65L avec écran numérique, batterie interne, 6 vitesses, moteur DC basse consommation et roulettes.",
        "description": """Restez au frais en toute circonstance, même pendant les coupures d'électricité d'EDM !
Le rafraîchisseur d'air Victoria MT-45 (65 Litres) est un appareil hybride de pointe intégrant sa propre batterie rechargeable et une entrée directe pour panneau solaire.

Points forts :
- Grande réserve d'eau de 65 litres pour une autonomie de rafraîchissement prolongée toute la journée ou toute la nuit.
- Double alimentation : fonctionne sur secteur 220V, sur batterie intégrée rechargeable ou branché directement à un panneau solaire DC.
- Écran numérique LCD en façade affichant la vitesse et le niveau de batterie en temps réel.
- Moteur DC ultra-performant et économe de 70W avec 6 vitesses de ventilation ajustables.
- Grille oscillante motorisée pour balayer l'air frais dans toute la pièce.
- Roulettes robustes pour un déplacement facile entre salon, terrasse et chambres.""",
        "specifications": {
            "Marque": "Victoria",
            "Modèle": "MT-45 Solar & Rechargeable Air Cooler",
            "Capacité du réservoir": "65 Litres",
            "Alimentation": "Hybride Secteur AC + Batterie interne rechargeable + Entrée Panneau Solaire DC",
            "Puissance": "70W (Moteur DC basse consommation)",
            "Vitesses": "6 vitesses réglables",
            "Écran": "Panneau de contrôle digital LED avec jauge de batterie",
            "Mobilité": "4 roulettes de transport 360°",
            "Garantie": "1 an"
        }
    }
]

print(f"--- TRAITEMENT DU LOT 23 ({len(PRODUCTS)} PRODUITS) ---")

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
server_script_code = f'''# Auto-generated script to deploy Lot 23 on o2switch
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
    print("=== DÉPLOIEMENT LOT 23 SUR O2SWITCH ===")
    
    # Helper Brands
    brand_innova = Brand.objects.filter(slug="innova").first()
    if not brand_innova:
        brand_innova = Brand.objects.create(name="Innova", slug="innova", description="Électroménager moderne.")
    
    brand_victoria = Brand.objects.filter(slug="victoria").first()
    if not brand_victoria:
        brand_victoria = Brand.objects.create(name="Victoria", slug="victoria", description="Froid tropicalisé et solaire.")
        
    brand_kaysun = Brand.objects.filter(slug="kaysun").first()
    if not brand_kaysun:
        brand_kaysun = Brand.objects.create(name="Kaysun", slug="kaysun", description="Équipements de cuisine et cuisson.")

    brand_smart_tech = Brand.objects.filter(slug="smart-tech").first()
    if not brand_smart_tech:
        brand_smart_tech = Brand.objects.create(name="Smart Tech", slug="smart-tech", description="Climatisation et confort.")

    # Helper Categories
    cat_refrig = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()
    cat_congel_vert = Category.objects.filter(slug="congelateurs-verticaux").first() or cat_refrig
    cat_cuisson = Category.objects.filter(slug="cuisinieres-cuisson").first() or Category.objects.filter(slug="electromenager-cuisine").first()
    cat_ventilation = Category.objects.filter(slug="ventilateurs").first() or Category.objects.filter(slug="climatisation").first()

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        brand_obj = Brand.objects.filter(slug=pdata["brand_slug"]).first() or brand_victoria
        cat_obj = Category.objects.filter(slug=pdata["category_slug"]).first() or cat_refrig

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

    print("\\n=== LOT 23 DÉPLOYÉ AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot23_froid_cuisson.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
