"""
Script d'importation Lot 5 Onizuka Shop :
- Climatiseurs Split Roch Inverter Économie d'Énergie 70% Gaz R32 (Large plage 100V-285V) :
    * Roch 1.5 CV Inverter (210 000 FCFA)
    * Roch 2 CV Inverter (280 000 FCFA)
- Ensemble Meuble TV Effet Cheminée Lumineuse LED + Table Basse Marbre Capitonnée Grand Luxe (450 000 FCFA)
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
    print("=== DÉBUT IMPORTATION DU LOT 5 (CLIMATISEURS ROCH INVERTER & MEUBLE TV CHEMINÉE) ===")
    
    # Catégories & Marques
    cat_clim_parent = Category.objects.filter(slug='climatisation').first() or get_or_create_cat("Climatisation & Ventilation", icon="fan")
    cat_clim = Category.objects.filter(slug='climatiseurs').first() or get_or_create_cat("Climatiseurs", parent_slug=cat_clim_parent.slug, icon="snowflake")
    
    cat_meubles = Category.objects.filter(slug='meubles-mobilier').first() or get_or_create_cat("Meubles & Mobilier", icon="couch")
    cat_salon = Category.objects.filter(slug='le-salon-sejour').first() or Category.objects.filter(slug='salon-sejour').first() or get_or_create_cat("Le Salon & Séjour", parent_slug=cat_meubles.slug, icon="sofa")

    b_roch = get_or_create_brand("Roch")
    b_onizuka = get_or_create_brand("Onizuka Confort")

    # 1. Roch 1.5 CV Inverter (210 000 FCFA)
    create_product({
        "sku": "ROCH-CLIM-1.5CV-INV",
        "name": "Climatiseur Split Roch 1.5 CV Inverter R32 Économie 70% (12 000 BTU)",
        "price": 210000,
        "old_price": 240000,
        "category": cat_clim,
        "brand": b_roch,
        "short_description": "Climatiseur Split 1.5 CV Inverter technologie Roch Live Smarter, économie d'électricité jusqu'à 70%, gaz R32 et large plage 100V-285V.",
        "description": "Dites adieu aux factures d'électricité excessives et aux coupures liées aux baisses de tension ! Le climatiseur Split Roch 1.5 CV Inverter intègre un compresseur à ondeur DC capable d'économiser jusqu'à 70% d'énergie par rapport aux modèles conventionnels. Équipé du gaz écologique haute performance R32 et de l'innovation n°1 de l'industrie : une plage de fonctionnement ultra-large de 100V à 285V, garantissant un démarrage et un froid puissant même en cas de baisse sévère de tension à Bamako. Fonctions Mode Turbo, Auto-nettoyage antibactérien et Mode Veille silencieux.",
        "features": [
            "Marque : Roch Live Smarter (Garantie 12 Mois Constructeur)",
            "Puissance : 1.5 CV (12 000 BTU) - Idéal pour pièces de 15 à 25 m²",
            "Technologie : Inverter DC (Économie d'énergie certifiée jusqu'à 70%)",
            "Tension régulée : Ultra-large plage de tension opérationnelle 100V - 285V",
            "Gaz réfrigérant : R32 Eco-Friendly haute efficacité thermique",
            "Débit d'air : Airflow puissant boosté de +12% pour un refroidissement immédiat",
            "Confort : Mode Veille (Sleep Mode) ultra-silencieux & Mode Turbo instantané",
            "Entretien : Fonction auto-nettoyage et auto-diagnostic intelligent",
            "Livraison et mise en relation avec installateurs qualifiés à Bamako"
        ],
        "is_featured": True,
    }, [
        "media_1795874034743_21355bd8.jpg",
        "media_1795874040181_428775b7.jpg",
        "media_1795874052627_5b86e0a6.jpg"
    ])

    # 2. Roch 2 CV Inverter (280 000 FCFA)
    create_product({
        "sku": "ROCH-CLIM-2CV-INV",
        "name": "Climatiseur Split Roch 2 CV Inverter R32 Économie 70% (18 000 BTU)",
        "price": 280000,
        "old_price": 315000,
        "category": cat_clim,
        "brand": b_roch,
        "short_description": "Climatiseur Split 2 CV Inverter grande puissance pour salon et grands bureaux, économie 70%, régulateur intégré 100-285V.",
        "description": "Le confort thermique absolu pour vos grands salons, espaces ouverts et bureaux de direction. Avec sa puissance de 2 CV (18 000 BTU) et sa technologie Inverter, le climatiseur Roch refroidit de très grands volumes en un temps record tout en réduisant votre facture d'électricité jusqu'à 70%. Son système de protection électrique renforcé fonctionne de 100V à 285V sans endommager le compresseur lors des variations de courant. Livré complet avec unité intérieure élégante blanche, groupe extérieur tropicalisé et télécommande ergonomique.",
        "features": [
            "Marque : Roch Live Smarter (Garantie 12 Mois)",
            "Puissance : 2 CV (18 000 BTU) - Recommandé pour pièces de 25 à 45 m²",
            "Compresseur Inverter : Régulation intelligente du régime moteur, zéro gaspillage",
            "Protection électrique : Fonctionne sans stabilisateur externe de 100V à 285V",
            "Gaz : R32 écologique conforme aux dernières normes environnementales",
            "Modes avancés : Turbo froid express, mode nuit économique, redémarrage automatique",
            "Filtration : Filtre haute densité purificateur d'air anti-poussière",
            "Livraison express et sécurisée à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, [
        "media_1795874034743_21355bd8.jpg",
        "media_1795874040181_428775b7.jpg",
        "media_1795874052627_5b86e0a6.jpg"
    ])

    # 3. Ensemble Meuble TV Effet Cheminée + Table Basse Marbre (450 000 FCFA)
    create_product({
        "sku": "SET-TV-TB-CHEMINEE-450",
        "name": "Ensemble Meuble TV avec Cheminée Lumineuse LED & Table Basse Marbre Capitonnée Grand Luxe",
        "price": 450000,
        "old_price": 500000,
        "category": cat_salon,
        "brand": b_onizuka,
        "short_description": "Ensemble salon d'exception : meuble TV avec foyer cheminée électrique LED réaliste, table basse assortie, plateaux marbre et cuir capitonné.",
        "description": "L'apogée du design contemporain et de l'ambiance chaleureuse pour votre salon. Cet ensemble majestueux comprend un meuble TV galbé intégrant en son centre un foyer cheminée électrique à effets de flammes et braises LED rougeoyantes ultra-réalistes, flanqué de façades matelassées capitonnées blanc crème avec poignées bijoux dorées et pieds fuseaux or. Il est accompagné d'une somptueuse table basse galbée ovale assortie avec tiroir capitonné et plateau en marbre naturel veiné or et gris d'une élégance rare. Créez une atmosphère de palace 5 étoiles dans votre villa à Bamako.",
        "features": [
            "Ensemble complet : 1 Meuble TV cheminée LED + 1 Table basse galbée ovale marbre",
            "Cheminée intégrée : Foyer électrique décoratif avec flammes LED chaudes réalistes et éclairage d'ambiance",
            "Plateaux : Marbre noble naturel poli veiné gris et ambre, résistant aux rayures et à la chaleur",
            "Finition châssis : Revêtement en cuir écologique matelassé capitonné losanges blanc cassé / ivoire",
            "Piétement & ferrures : Pieds fuseaux coniques en métal doré brossé inoxydable haute résistance",
            "Rangements : Compartiments meuble TV spacieux + grand tiroir de rangement sur la table basse",
            "Dimensions généreuses : Adapté pour téléviseurs de 55, 65, 75 et jusqu'à 85 pouces",
            "Livraison premium et installation soignée offertes à Bamako par Onizuka Shop"
        ],
        "is_featured": True,
    }, ["media_1795874078065_9406e97a.jpg"])

    print("\n🎉 === IMPORTATION DU LOT 5 TERMINÉE AVEC SUCCÈS ! ===")

if __name__ == '__main__':
    run_import()
