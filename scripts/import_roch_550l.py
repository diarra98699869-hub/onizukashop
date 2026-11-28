"""
Import du Congélateur Horizontal Roch 550 Litres pour Onizuka Shop
Prix : 415 000 FCFA
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
import django
django.setup()

from PIL import Image
from django.utils.text import slugify
from shop.models import Category, Brand, Product, ProductImage

MEDIA_ROOT = BASE_DIR / 'media'
DEST_DIR = MEDIA_ROOT / 'products' / 'congelateurs_coffres'
DEST_DIR.mkdir(parents=True, exist_ok=True)

USER_UPLOADED = Path('C:/Users/a/.gemini/antigravity/brain/507b0a9b-c11c-4a9e-a9ab-0b97eff9541e/.user_uploaded')

def convert_to_webp(src_path: Path, dest_path: Path):
    with Image.open(src_path) as im:
        rgb_im = im.convert('RGB')
        rgb_im.save(dest_path, 'WEBP', quality=88, method=6)
    print(f" -> WebP généré: {dest_path.name} ({dest_path.stat().st_size // 1024} Ko)")

def run():
    print("=== DÉBUT IMPORT DU CONGÉLATEUR COFFRE ROCH 550L ===")
    
    brand = Brand.objects.get(slug='roch')
    cat = Category.objects.get(slug='congelateurs-horizontaux')
    
    sku = 'ONZ-ROCH-CH-550L'
    name = 'Congélateur Coffre Horizontal Roch 550 Litres PRO - 2 Battants Fast Freezing'
    price = 415000
    
    desc = (
        "Congélateur coffre horizontal professionnel Roch d'une grande capacité de 550 litres, "
        "conçu spécialement pour un usage intensif et commercial à Bamako. Doté de la technologie exclusive "
        "« ROCH Fast Freezing » assurant une descente ultrarapide en température pour préserver la fraîcheur absolue "
        "des viandes, poissons, glaces, volailles et boissons. Équipé d'une double porte à deux battants indépendants "
        "limitant la déperdition d'air froid, d'un double éclairage intérieur LED automatique, de 2 grands paniers "
        "suspendus amovibles et de serrures à clé de sécurité. Sa cuve interne en aluminium martelé gaufré garantit "
        "une répartition optimale du froid et une protection totale contre la corrosion. Tropicalisé lourd pour résister "
        "aux très fortes chaleurs sans surconsommation électrique. Disponible en direct au Showroom Onizuka Shop à Dibidani "
        "ou en livraison express avec garantie officielle."
    )
    
    specs = {
        'Capacité brute / nette': '550 Litres',
        'Marque': 'Roch',
        'Technologie': 'Roch Fast Freezing (Surgélation ultra-rapide)',
        'Type': 'Congélateur coffre horizontal double porte (2 battants)',
        'Portes / Battants': '2 grands battants indépendants avec poignées intégrées',
        'Sécurité': 'Double serrure à clé indépendante',
        'Éclairage': 'Double éclairage LED automatique intégré aux couvercles',
        'Rangement': '2 grands paniers métalliques suspendus amovibles',
        'Cuve intérieure': 'Aluminium gaufré martelé haute conduction thermique',
        'Alimentation': '220V - 240V / 50Hz',
        'Classe climatique': 'T (Tropicalisé lourd spécial Bamako)',
        'Consommation': 'Moteur Inverter économe en énergie (Low Energy Consumption)',
        'Couleur': 'Gris Silver métallisé haute durabilité',
        'Vidange': 'Bouchon de purge frontal pour un dégivrage rapide',
    }
    
    product, created = Product.objects.update_or_create(
        sku=sku,
        defaults={
            'name': name,
            'slug': slugify('congelateur-horizontal-roch-550-litres'),
            'brand': brand,
            'category': cat,
            'price': price,
            'description': desc,
            'specifications': specs,
            'stock': 10,
            'track_stock': True,
            'status': Product.Status.ACTIVE,
            'is_active': True,
            'is_featured': True,
        }
    )
    
    ProductImage.objects.filter(product=product).delete()
    
    img_closed_src = USER_UPLOADED / 'media_1795791951332_fad64636.jpg'
    img_open_src = USER_UPLOADED / 'media_1795791956985_c9fc803d.jpg'
    
    dest_closed = DEST_DIR / 'roch_coffre_550l_ferme.webp'
    dest_open = DEST_DIR / 'roch_coffre_550l_ouvert.webp'
    
    if img_closed_src.exists():
        convert_to_webp(img_closed_src, dest_closed)
        ProductImage.objects.create(
            product=product,
            image='products/congelateurs_coffres/roch_coffre_550l_ferme.webp',
            alt_text='Congélateur Coffre Horizontal Roch 550 Litres PRO - Vue face fermée Dibidani',
            order=0,
            is_primary=True,
        )
        
    if img_open_src.exists():
        convert_to_webp(img_open_src, dest_open)
        ProductImage.objects.create(
            product=product,
            image='products/congelateurs_coffres/roch_coffre_550l_ouvert.webp',
            alt_text='Congélateur Coffre Horizontal Roch 550 Litres PRO - Vue intérieure ouverte double panier LED',
            order=1,
            is_primary=False,
        )
        
    print(f"Produit {'Créé' if created else 'Mis à jour'} avec succès : {product.name} ({product.price:,} FCFA)")
    print(f"Total produits actifs : {Product.objects.filter(is_active=True).count()}")

if __name__ == '__main__':
    run()
