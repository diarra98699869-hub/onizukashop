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

brand_kaysun = get_or_create_brand("Kaysun", "kaysun", "Équipements solaires DC, congélateurs autonomes et cuisson haute performance.")
brand_itel = get_or_create_brand("Itel", "itel", "Innovations technologiques fiables, centrales électriques portables et solutions solaires intelligentes.")
brand_milano = get_or_create_brand("Milano", "milano", "Mobilier contemporain haut de gamme, chaises design et confort professionnel.")

# Helper Categories
cat_coffres = Category.objects.filter(slug="congelateurs-horizontaux").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()
cat_solaire = Category.objects.filter(slug="energie-solaire-batteries").first() or Category.objects.filter(slug="maison-protection").first()

cat_mobilier_parent = Category.objects.filter(slug="meubles-mobilier").first()
cat_bar = Category.objects.filter(slug="chaises-bar-tabourets").first()
if not cat_bar:
    cat_bar = Category.objects.create(
        name="Chaises de Bar & Tabourets",
        slug="chaises-bar-tabourets",
        parent=cat_mobilier_parent,
        description="Tabourets de bar réglables, chaises de comptoir, sièges de salon de coiffure et atelier."
    )

PRODUCTS = [
    {
        "name": "Congélateur Solaire Coffre Kaysun KS BD 175 (175 Litres) DC Solaire 12V / 24V",
        "sku": "CONGELATEUR-SOLAIRE-DC-KAYSUN-175L-215K",
        "price": 215000,
        "stock": 8,
        "brand": brand_kaysun,
        "category": cat_coffres,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048430790_7c47d307.jpg"
        ],
        "target_img_names": [
            "congelateur-solaire-dc-kaysun-bd175-175l.webp"
        ],
        "short_description": "Congélateur coffre solaire 100% DC 175 Litres Kaysun KS BD 175 avec technologie Super Fast Freezing, vitre coulissante intérieure et serrure à clé.",
        "description": """Le congélateur coffre horizontal Kaysun KS BD 175 (175 Litres) est conçu pour être alimenté directement en courant continu DC 12V ou 24V via vos panneaux solaires et parcs de batteries.
Sans besoin d'onduleur 220V intermédiaire, il garantit un rendement énergétique maximal et élimine les pertes de conversion électrique.

Points forts :
- Alimentation directe DC 12V / 24V : raccordement facile et immédiat à votre batterie solaire.
- Capacité de 175 litres avec technologie Super Fast Freezing pour une congélation éclair des viandes, poissons et rafraîchissement des boissons.
- Double protection thermique : battant supérieur opaque capitonné + vitres coulissantes transparentes intérieures pour retenir le froid lors des ouvertures.
- Serrure à clé extérieure sécurisée intégrée dans la poignée frontale.
- Thermostat mécanique avec témoins lumineux de contrôle du froid en bas de caisse.
- Cuve intérieure en aluminium gaufré résistant à la corrosion et facile à nettoyer.""",
        "specifications": {
            "Marque": "Kaysun",
            "Modèle": "KS BD 175",
            "Capacité": "175 Litres",
            "Type": "Congélateur Coffre Horizontal DC Solaire",
            "Tension": "Courant continu DC 12V / 24V automatique",
            "Isolation": "Double barrière thermique (battant + vitres coulissantes)",
            "Sécurité": "Serrure à clé intégrée",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Congélateur Solaire Coffre Kaysun KS BD 340 (325 Litres) DC Solaire 12V / 24V",
        "sku": "CONGELATEUR-SOLAIRE-DC-KAYSUN-325L-315K",
        "price": 315000,
        "stock": 6,
        "brand": brand_kaysun,
        "category": cat_coffres,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048469453_346da8c1.jpg"
        ],
        "target_img_names": [
            "congelateur-solaire-dc-kaysun-bd340-325l.webp"
        ],
        "short_description": "Congélateur coffre solaire grand volume 325 Litres Kaysun KS BD 340 fonctionnant en courant continu DC 12V/24V avec vitres coulissantes et super congélation.",
        "description": """Besoin d'un grand volume de stockage frigorifique fonctionnant 100% à l'énergie solaire ? Le congélateur coffre Kaysun KS BD 340 offre 325 litres de capacité utile en alimentation directe DC 12V/24V.
Parfait pour les épiceries, restaurants, grandes familles et fermes autonomes hors réseau électrique conventionnel.

Points forts :
- Très grand volume de 325 litres pour conserver de gros volumes de denrées périssables, poissons, gibiers et blocs de glace.
- Compresseur tropicalisé DC ultra-économe fonctionnant directement sur batteries 12V ou 24V.
- Vitres coulissantes intérieures transparentes isolantes permettant de repérer ses aliments sans laisser s'échapper le froid.
- Robuste poignée centrale ergonomique avec serrure à clé de sécurité.
- Régulation thermostatique précise avec voyants de fonctionnement.
- Carrosserie extérieure en acier galvanisé traité anti-rouille et pieds stables.""",
        "specifications": {
            "Marque": "Kaysun",
            "Modèle": "KS BD 340",
            "Capacité utile": "325 Litres",
            "Type": "Congélateur Coffre Horizontal DC Solaire Grand Volume",
            "Tension d'alimentation": "DC 12V / 24V",
            "Fonctions": "Super Fast Freezing, vitres coulissantes intérieures",
            "Fermeture": "Battant grand angle avec serrure de sécurité",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Congélateur Solaire Coffre Kaysun 400 Litres (2 Portes Indépendantes) DC Solaire 12V / 24V",
        "sku": "CONGELATEUR-SOLAIRE-DC-KAYSUN-400L-385K",
        "price": 385000,
        "stock": 5,
        "brand": brand_kaysun,
        "category": cat_coffres,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048486587_b8dbfab8.jpg"
        ],
        "target_img_names": [
            "congelateur-solaire-dc-kaysun-400l-2-portes.webp"
        ],
        "short_description": "Congélateur coffre géant solaire 400L Kaysun à double battant supérieur indépendant (2 portes) avec vitres coulissantes et compresseur DC 12V/24V.",
        "description": """Le fleuron de la gamme solaire Kaysun : un congélateur coffre géant de 400 litres doté de deux battants supérieurs indépendants pour limiter au maximum les pertes thermiques.
Spécialement développé pour les commerces, supérettes, boucheries et grands domaines fonctionnant en alimentation solaire DC 12V / 24V.

Points forts :
- Capacité massive de 400 litres permettant le stockage intensif de tous types de produits surgelés.
- Conception 2 portes (2 battants séparés) : ouvrez uniquement la moitié nécessaire, conservant ainsi le froid dans l'autre compartiment.
- Vitres coulissantes intérieures intégrées sous chaque battant pour une isolation thermique maximale.
- Système Super Fast Freezing assurant une descente en température ultra-rapide jusqu'à -18°C.
- Deux poignées avec serrures à clé indépendantes pour un contrôle d'accès total.
- Compresseur DC sans balais (brushless) d'une fiabilité exceptionnelle face aux fortes chaleurs tropicales.""",
        "specifications": {
            "Marque": "Kaysun",
            "Capacité totale": "400 Litres",
            "Configuration": "Coffre horizontal à 2 battants indépendants (2 portes)",
            "Alimentation": "Directe DC Solaire 12V / 24V",
            "Isolation": "Double battant hermétique + sous-vitres coulissantes",
            "Sécurité": "Double serrure à clé",
            "Finition": "Blanc tropicalisé traité anti-corrosion",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Centrale Électrique Portable & Batterie Lithium Itel All-in-One 1 kWh (AC 220V / DC Solaire)",
        "sku": "BATTERIE-LITHIUM-ITEL-ALL-IN-ONE-1KWH-149K",
        "price": 149000,
        "stock": 15,
        "brand": brand_itel,
        "category": cat_solaire,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048504809_8464195b.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048509079_f43b3580.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048514072_8a44c06a.jpg"
        ],
        "target_img_names": [
            "batterie-lithium-itel-all-in-one-1kwh-face.webp",
            "batterie-lithium-itel-all-in-one-1kwh-profil-prises.webp",
            "batterie-lithium-itel-all-in-one-1kwh-arriere-charge.webp"
        ],
        "short_description": "Centrale d'énergie solaire tout-en-un Itel 1 kWh avec batterie lithium intégrée, onduleur pur sinus 220V 500W, écran jauge LED et double recharge solaire/secteur.",
        "description": """Dites adieu aux délestages et aux pannes de courant grâce à la centrale d'énergie tout-en-un Itel All-in-One 1 kWh !
Véritable générateur électrique silencieux et autonome, cet appareil intègre dans un boîtier compact et portable une batterie lithium LiFePO4 haute sécurité, un convertisseur pur sinus 220V et un régulateur de charge solaire intelligent.

Points forts :
- Capacité énergétique de 1 kWh (1000 Wh) pour alimenter vos appareils essentiels : TV, ventilateurs, ordinateurs portables, éclairage LED, box Wi-Fi et smartphones.
- Onduleur 220V 50Hz (jusqu'à 500W Max) avec 2 prises universelles en façade latérale.
- Double méthode de recharge ultra-flexible : par panneau solaire (entrée PV IN) ou directement sur le secteur électrique (AC IN).
- Écran LCD circulaire rétroéclairé en façade avec pourcentage d'autonomie restant en direct.
- Poignée de transport supérieure en acier inoxydable solide pour emporter l'énergie partout avec vous.
- Système de gestion de batterie intelligent (BMS) protégeant contre les surcharges, courts-circuits et surchauffes.""",
        "specifications": {
            "Marque": "Itel",
            "Modèle": "All-in-One Solar Generator 1kWh",
            "Capacité": "1 kWh (1000 Wh) Technologie Lithium LiFePO4",
            "Sorties AC": "2 prises universelles 220V 50Hz (Puissance jusqu'à 500W)",
            "Entrées de charge": "Secteur (AC IN) + Entrée Solaire directe (PV IN)",
            "Écran": "Afficheur numérique LED circulaire multifonction",
            "Transport": "Poignée ergonomique en acier chromé",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Chaise de Bar Professionnelle avec Dossier Rembourré & Pied Pivotant sur Roulettes",
        "sku": "CHAISE-BAR-PIVOTANTE-DOSSIER-BOURRE-72K5",
        "price": 72500,
        "stock": 25,
        "brand": brand_milano,
        "category": cat_bar,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048604000_03d4159c.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048609286_705a15a4.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796048614942_4f512511.jpg"
        ],
        "target_img_names": [
            "chaise-bar-pivotante-dossier-roulettes-schema.webp",
            "chaise-bar-pivotante-dossier-ovale-noir.webp",
            "chaise-bar-pivotante-dossier-carre-dore.webp"
        ],
        "short_description": "Chaise tabouret de bar et comptoir professionnel avec dossier matelassé, assise capitonnée ultra-confort, vérin pneumatique réglable et pied étoilé sur roulettes.",
        "description": """Polyvalente, robuste et ultra-confortable, cette chaise tabouret de bar professionnelle avec dossier rembourré s'adapte à tous vos usages : comptoirs de bar, réceptions d'hôtel, salons de coiffure, instituts de beauté, cabinets, comptoirs de caisse ou bureaux hauts.
Son assise circulaire épaisse et son dossier ergonomique offrent un soutien lombaire idéal même lors de longues heures d'assise.

Points forts :
- Assise ronde capitonnée grand confort garnie de mousse haute densité et recouverte de simili cuir résistant et facile à nettoyer.
- Dossier ergonomique rembourré pour un maintien optimal du dos.
- Hauteur ajustable en continu via une manette latérale actionnant un vérin à gaz robuste.
- Rotation intégrale 360° fluide et silencieuse.
- Pied étoilé à 5 branches métalliques renforcées assurant une stabilité exemplaire.
- 5 roulettes pivotantes multidirectionnelles protégées permettant un déplacement silencieux sans rayer le sol.""",
        "specifications": {
            "Marque": "Milano",
            "Type": "Chaise de bar / Tabouret professionnel réglable avec dossier",
            "Assise": "Ronde capitonnée grand confort (mousse haute résilience)",
            "Revêtement": "Simili cuir premium imperméable et lavable",
            "Réglage": "Vérin pneumatique à gaz avec levier de hauteur",
            "Mobilité": "Rotation 360° + 5 roulettes pivotantes silencieuses",
            "Structure": "Métal chromé haute résistance",
            "Garantie": "1 an"
        }
    }
]

print(f"--- TRAITEMENT DU LOT 24 ({len(PRODUCTS)} PRODUITS) ---")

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
server_script_code = f'''# Auto-generated script to deploy Lot 24 on o2switch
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
    print("=== DÉPLOIEMENT LOT 24 SUR O2SWITCH ===")
    
    # Helper Brands
    brand_kaysun = Brand.objects.filter(slug="kaysun").first()
    if not brand_kaysun:
        brand_kaysun = Brand.objects.create(name="Kaysun", slug="kaysun", description="Équipements solaires DC et cuisson.")

    brand_itel = Brand.objects.filter(slug="itel").first()
    if not brand_itel:
        brand_itel = Brand.objects.create(name="Itel", slug="itel", description="Innovations technologiques et centrales électriques solaires.")

    brand_milano = Brand.objects.filter(slug="milano").first()
    if not brand_milano:
        brand_milano = Brand.objects.create(name="Milano", slug="milano", description="Mobilier contemporain haut de gamme.")

    # Helper Categories
    cat_coffres = Category.objects.filter(slug="congelateurs-horizontaux").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()
    cat_solaire = Category.objects.filter(slug="energie-solaire-batteries").first() or Category.objects.filter(slug="maison-protection").first()
    
    cat_mobilier_parent = Category.objects.filter(slug="meubles-mobilier").first()
    cat_bar = Category.objects.filter(slug="chaises-bar-tabourets").first()
    if not cat_bar:
        cat_bar = Category.objects.create(
            name="Chaises de Bar & Tabourets",
            slug="chaises-bar-tabourets",
            parent=cat_mobilier_parent,
            description="Tabourets de bar réglables, chaises de comptoir, sièges de salon de coiffure et atelier."
        )

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        brand_obj = Brand.objects.filter(slug=pdata["brand_slug"]).first() or brand_kaysun
        cat_obj = Category.objects.filter(slug=pdata["category_slug"]).first() or cat_coffres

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

    print("\\n=== LOT 24 DÉPLOYÉ AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot24_solaire_kaysun_itel.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
