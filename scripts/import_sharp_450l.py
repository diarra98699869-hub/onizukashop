"""
Import du Congélateur Horizontal Sharp 450L Réf 580 pour Onizuka Shop
Prix : 435 000 FCFA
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
    print("=== DÉBUT IMPORT DU CONGÉLATEUR SHARP 450L RÉF 580 ===")
    
    brand = Brand.objects.get(slug='sharp')
    cat = Category.objects.get(slug='congelateurs-horizontaux')
    
    sku = 'ONZ-SHP-CH-450L'
    name = 'Congélateur Coffre Horizontal Sharp 450 Litres - Super Fast Freezing Réf 580'
    price = 435000
    
    desc = (
        "Congélateur coffre horizontal haut de gamme Sharp 450 litres (Réf 580), conçu avec l'ingénierie japonaise de précision "
        "« Trusted Japanese Brand ». Équipé de la technologie puissante « Sharp Super Fast Freezing » assurant une surgélation "
        "rapide à cœur et une préservation nutritionnelle irréprochable de vos aliments. Intègre un système exclusif de vitres "
        "coulissantes intérieures transparentes étanches empêchant le froid de s'échapper lors de l'ouverture du grand couvercle principal. "
        "Doté d'un éclairage intérieur automatique, d'un panier métallique suspendu amovible, d'une serrure à clé et d'un panneau de "
        "commande électronique avec témoins lumineux de fonctionnement et alarme. Compresseur tropicalisé ultra-robuste adapté aux "
        "conditions climatiques extrêmes de Bamako et aux fluctuations du réseau EDM. Vendu avec garantie officielle Onizuka Shop au Grand Marché (Dibidani)."
    )
    
    specs = {
        'Capacité nette': '450 Litres',
        'Référence modèle': 'Réf 580 / Super Fast Freezing',
        'Marque': 'Sharp (Trusted Japanese Brand)',
        'Technologie de froid': 'Super Fast Freezing (Surgélation ultra-rapide)',
        'Système thermique': 'Vitres coulissantes intérieures transparentes anti-déperdition',
        'Porte principale': '1 très large battant avec joint antibactérien démontable',
        'Sécurité': 'Serrure à clé intégrée',
        'Éclairage': 'Éclairage intérieur LED automatique',
        'Rangement': 'Panier métallique suspendu pour accès rapide',
        'Contrôle': 'Thermostat réglable frontal avec témoins Power, Run et Alerte',
        'Cuve intérieure': 'Aluminium gaufré martelé haute conduction et anti-rouille',
        'Alimentation': '220V - 240V / 50Hz',
        'Classe climatique': 'T (Tropicalisé lourd spécial Bamako)',
        'Couleur': 'Gris Silver métallisé haute durabilité',
        'Vidange': 'Bouchon de dégivrage frontal pratique',
    }
    
    product, created = Product.objects.update_or_create(
        sku=sku,
        defaults={
            'name': name,
            'slug': slugify('congelateur-horizontal-sharp-450-litres-ref-580'),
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
    print(f" -> Produit {'Créé' if created else 'Mis à jour'} (ID={product.id})")
    
    ProductImage.objects.filter(product=product).delete()
    
    img_src = USER_UPLOADED / 'media_1795792379006_4cebfb3a.jpg'
    dest_file = DEST_DIR / 'sharp_coffre_450l_ref580.webp'
    
    if img_src.exists():
        convert_to_webp(img_src, dest_file)
        ProductImage.objects.create(
            product=product,
            image='products/congelateurs_coffres/sharp_coffre_450l_ref580.webp',
            alt_text=f"{product.name} - Vue réelle showroom Dibidani",
            order=0,
            is_primary=True,
        )
    else:
        print(f" [ATTENTION] Fichier introuvable: {img_src}")
        
    print(f"=== IMPORT SHARP 450L TERMINÉ AVEC SUCCÈS ===")
    print(f"Total produits actifs dans le catalogue : {Product.objects.filter(is_active=True).count()}")

if __name__ == '__main__':
    run()
