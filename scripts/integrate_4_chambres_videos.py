import os
import sys
import shutil
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

UPLOAD = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded"
VIDEOS_DIR = os.path.join(BASE_DIR, 'media', 'products', 'videos')
PRODUCTS_IMG_DIR = os.path.join(BASE_DIR, 'media', 'products')
EXTRACTED = os.path.join(BASE_DIR, 'media', 'extracted_frames')

os.makedirs(VIDEOS_DIR, exist_ok=True)
os.makedirs(PRODUCTS_IMG_DIR, exist_ok=True)

# 1. Copier les 4 vidéos vers media/products/videos/
VIDEO_COPIES = [
    (
        os.path.join(UPLOAD, "media_1796034258862_fa791e12.mp4"),
        os.path.join(VIDEOS_DIR, "chambre-2p-modele-v-prestige.mp4")
    ),
    (
        os.path.join(UPLOAD, "media_1796034266608_bda385a3.mp4"),
        os.path.join(VIDEOS_DIR, "chambre-2p-modele-capitonne-rond.mp4")
    ),
    (
        os.path.join(UPLOAD, "media_1796034275124_669edc41.mp4"),
        os.path.join(VIDEOS_DIR, "chambre-2p-modele-colonnes-led.mp4")
    ),
    (
        os.path.join(UPLOAD, "media_1796034291789_e19c81e1.mp4"),
        os.path.join(VIDEOS_DIR, "chambre-2p-modele-arche-royale.mp4")
    )
]

for src, dst in VIDEO_COPIES:
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"[OK] Vidéo copiée : {os.path.basename(dst)} ({os.path.getsize(dst)} octets)")
    else:
        print(f"[WARN] Fichier source introuvable : {src}")

# Copie rétrocompatible
dst_compat = os.path.join(VIDEOS_DIR, "chambre-a-coucher-2-places-luxe.mp4")
if os.path.exists(VIDEO_COPIES[0][1]):
    shutil.copy2(VIDEO_COPIES[0][1], dst_compat)

# 2. Définition des 4 modèles de chambre complète à 525 000 FCFA
brand, _ = Brand.objects.get_or_create(
    slug="onizouka-luxury-home",
    defaults={"name": "Onizouka Luxury Home", "description": "Mobilier de chambre et ameublement de prestige à Bamako."}
)
cat = Category.objects.filter(slug="chambre-a-coucher").first() or Category.objects.first()

MODELS_DATA = [
    {
        "sku": "CHAMBRE-2P-ARM4P-COIFFEUSE-LED",
        "name": "Chambre à Coucher Complète 2 Places Modèle V-Prestige (Lit 2P + Armoire 4P + Coiffeuse Veilleuse)",
        "price": 525000,
        "video_rel": "products/videos/chambre-2p-modele-v-prestige.mp4",
        "short_description": "Chambre à coucher 2 places haut de gamme comprenant lit 2P tête capitonnée avec médaillon V doré, armoire dressing 4 portes et coiffeuse avec veilleuse tactile.",
        "description": """La chambre à coucher complète 2 places Modèle V-Prestige incarne le raffinement contemporain absolu pour votre intérieur à Bamako.

Composition du pack complet (525 000 FCFA) :
1. Lit 2 places grand confort avec sommier renforcé et magnifique tête de lit capitonnée ornée d'un élégant médaillon doré en V et colonnes lumineuses d'ambiance.
2. Armoire dressing 4 portes spacieuse coordonnée avec grande penderie et multiples étagères profondes.
3. Coiffeuse de luxe moderne avec grand miroir et veilleuse tactile digitale intégrée.
4. Deux tables de chevet assorties avec tiroirs coulissants fluides.

Démonstration vidéo réelle :
Visionnez la visite complète de la chambre filmée en showroom directement via l'onglet Vidéo ci-dessus.""",
        "specifications": {
            "Modèle": "V-Prestige Noir & Or",
            "Composition": "Lit 2 places + Armoire dressing 4P + Coiffeuse tactile + 2 Chevets",
            "Dimensions lit": "Standard 2 places (160 x 190 cm / 180 x 200 cm)",
            "Tête de lit": "Capitonnée avec médaillon V doré et éclairage colonne",
            "Armoire": "4 portes battantes avec penderie et rayonnages",
            "Coiffeuse": "Miroir LED tactile avec affichage digital et rangements",
            "Garantie": "2 ans",
            "Vidéo": "Démonstration showroom réelle disponible"
        },
        "frames": [
            ("chambre_vid1_05.jpg", "chambre-2p-v-prestige-lit.webp", True, "Lit 2 Places Tête Capitonnée V-Prestige"),
            ("chambre_vid1_20.jpg", "chambre-2p-v-prestige-armoire.webp", False, "Armoire Dressing 4 Portes V-Prestige"),
            ("chambre_vid1_40.jpg", "chambre-2p-v-prestige-coiffeuse.webp", False, "Coiffeuse Moderne avec Veilleuse Digitale V-Prestige")
        ]
    },
    {
        "sku": "CHAMBRE-2P-CAPITONNE-ROND-525K",
        "name": "Chambre à Coucher Complète 2 Places Modèle Capitonné Rond & Or (Lit 2P + Armoire 4P + Coiffeuse)",
        "price": 525000,
        "video_rel": "products/videos/chambre-2p-modele-capitonne-rond.mp4",
        "short_description": "Chambre complète 2 places design capitonné boutons ronds et or, avec lit 2P, armoire dressing 4 portes spacieuse, coiffeuse miroir tactile et chevets.",
        "description": """Le modèle Capitonné Rond & Or offre une atmosphère chaleureuse, feutrée et ultra-luxueuse pour votre chambre parentale.

Composition du pack complet (525 000 FCFA) :
1. Lit 2 places avec sommier robuste et tête de lit matelassée capitonnée à boutons ronds avec appliques lumineuses dorées latérales.
2. Armoire dressing 4 portes avec finition assortie, penderie centrale et compartiments de rangement.
3. Coiffeuse moderne assortie avec miroir éclairé et tiroirs de maquillage.
4. Tables de chevet coordonnées.

Démonstration vidéo réelle :
Visionnez la visite complète de la chambre filmée en showroom directement via l'onglet Vidéo ci-dessus.""",
        "specifications": {
            "Modèle": "Capitonné Rond & Finition Or",
            "Composition": "Lit 2 places + Armoire dressing 4P + Coiffeuse + 2 Chevets",
            "Dimensions lit": "Standard 2 places (160 x 190 cm / 180 x 200 cm)",
            "Tête de lit": "Matelassée capitonnée boutons ronds et éclairage latéral",
            "Armoire": "4 portes avec miroir et compartiments",
            "Coiffeuse": "Miroir lumineux avec tiroirs",
            "Garantie": "2 ans",
            "Vidéo": "Démonstration showroom réelle disponible"
        },
        "frames": [
            ("chambre_vid2_05.jpg", "chambre-2p-capitonne-rond-lit.webp", True, "Lit 2 Places Tête Capitonnée Boutons Ronds"),
            ("chambre_vid2_20.jpg", "chambre-2p-capitonne-rond-armoire.webp", False, "Armoire 4 Portes Modèle Capitonné Rond"),
            ("chambre_vid2_38.jpg", "chambre-2p-capitonne-rond-coiffeuse.webp", False, "Coiffeuse et Chevets Modèle Capitonné Rond")
        ]
    },
    {
        "sku": "CHAMBRE-2P-COLONNES-LED-525K",
        "name": "Chambre à Coucher Complète 2 Places Modèle Colonnes Lumineuses Blanc & Or (Lit 2P + Armoire 4P + Coiffeuse)",
        "price": 525000,
        "video_rel": "products/videos/chambre-2p-modele-colonnes-led.mp4",
        "short_description": "Chambre à coucher 2 places royale blanc laqué et or avec tête de lit à 2 grandes colonnes lumineuses LED intégrées, armoire 4P et coiffeuse.",
        "description": """Le modèle Colonnes Lumineuses Blanc & Or apporte une clarté éclatante et un design digne des plus grands palais modernes.

Composition du pack complet (525 000 FCFA) :
1. Lit 2 places majestueux avec tête de lit blanc laqué & motifs dorés découpés au laser, équipée de deux colonnes lumineuses LED verticales.
2. Armoire dressing 4 portes blanc et or avec penderie spacieuse et rayonnages linge.
3. Coiffeuse de luxe assortie avec miroir éclairé et multiples tiroirs.
4. Deux tables de nuit intégrées dans l'alignement des colonnes lumineuses.

Démonstration vidéo réelle :
Visionnez la visite complète de la chambre filmée en showroom directement via l'onglet Vidéo ci-dessus.""",
        "specifications": {
            "Modèle": "Colonnes Lumineuses Blanc Laqué & Or",
            "Composition": "Lit 2 places + Armoire dressing 4P + Coiffeuse + 2 Chevets",
            "Dimensions lit": "Standard 2 places (160 x 190 cm / 180 x 200 cm)",
            "Tête de lit": "Blanc laqué avec 2 colonnes lumineuses LED verticales",
            "Armoire": "4 portes battantes avec rangements profonds",
            "Coiffeuse": "Miroir éclairé et tiroirs de maquillage",
            "Garantie": "2 ans",
            "Vidéo": "Démonstration showroom réelle disponible"
        },
        "frames": [
            ("chambre_vid3_05.jpg", "chambre-2p-colonnes-led-lit.webp", True, "Lit 2 Places Colonnes Lumineuses LED Blanc et Or"),
            ("chambre_vid3_20.jpg", "chambre-2p-colonnes-led-armoire.webp", False, "Armoire 4 Portes Modèle Colonnes Lumineuses"),
            ("chambre_vid3_38.jpg", "chambre-2p-colonnes-led-coiffeuse.webp", False, "Coiffeuse Assortie Modèle Colonnes Lumineuses")
        ]
    },
    {
        "sku": "CHAMBRE-2P-ARCHE-ROYALE-525K",
        "name": "Chambre à Coucher Complète 2 Places Modèle Arche Royale Rétroéclairée (Lit 2P + Armoire 4P + Coiffeuse)",
        "price": 525000,
        "video_rel": "products/videos/chambre-2p-modele-arche-royale.mp4",
        "short_description": "Chambre complète 2 places avec tête de lit architecturale à arche géométrique rétroéclairée LED, cercle velours central, armoire 4P et coiffeuse.",
        "description": """Le modèle Arche Royale Rétroéclairée marie l'ébénisterie fine et la technologie lumineuse pour un espace nuit spectaculaire.

Composition du pack complet (525 000 FCFA) :
1. Lit 2 places avec sommier robuste et tête de lit spectaculaire en arche étagée avec cercle capitonné central et éclairage indirect LED doré.
2. Armoire dressing 4 portes avec poignées dorées, penderie et compartiments de rangement.
3. Coiffeuse moderne avec miroir éclairant et compartiments.
4. Deux tables de chevet avec tiroirs assortis.

Démonstration vidéo réelle :
Visionnez la visite complète de la chambre filmée en showroom directement via l'onglet Vidéo ci-dessus.""",
        "specifications": {
            "Modèle": "Arche Royale Chocolat & Or Rétroéclairée",
            "Composition": "Lit 2 places + Armoire dressing 4P + Coiffeuse + 2 Chevets",
            "Dimensions lit": "Standard 2 places (160 x 190 cm / 180 x 200 cm)",
            "Tête de lit": "Arche étagée avec cercle velours et rétroéclairage LED",
            "Armoire": "4 portes avec penderie et étagères",
            "Coiffeuse": "Miroir éclairé et tiroirs",
            "Garantie": "2 ans",
            "Vidéo": "Démonstration showroom réelle disponible"
        },
        "frames": [
            ("chambre_vid4_05.jpg", "chambre-2p-arche-royale-lit.webp", True, "Lit 2 Places Tête Arche Royale Rétroéclairée"),
            ("chambre_vid4_20.jpg", "chambre-2p-arche-royale-armoire.webp", False, "Armoire 4 Portes Modèle Arche Royale"),
            ("chambre_vid4_38.jpg", "chambre-2p-arche-royale-coiffeuse.webp", False, "Coiffeuse et Chevets Modèle Arche Royale")
        ]
    }
]

print("\n--- Création et mise à jour des 4 modèles de chambre ---")
for item in MODELS_DATA:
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
            stock=8,
            video_file=item["video_rel"],
            short_description=item["short_description"],
            description=item["description"],
            specifications=item["specifications"],
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"[CREE] {product.name} (SKU: {product.sku})")
    else:
        product.name = item["name"]
        product.sku = item["sku"]
        product.category = cat
        product.brand = brand
        product.price = item["price"]
        product.sale_price = None
        product.video_file = item["video_rel"]
        product.short_description = item["short_description"]
        product.description = item["description"]
        product.specifications = item["specifications"]
        product.is_active = True
        product.save()
        print(f"[MIS A JOUR] {product.name} (SKU: {product.sku})")

    # Suppression et recréation des images propres pour chaque modèle
    ProductImage.objects.filter(product=product).delete()
    for src_fn, target_fn, is_pri, alt_txt in item["frames"]:
        src_path = os.path.join(EXTRACTED, src_fn)
        dest_path = os.path.join(PRODUCTS_IMG_DIR, target_fn)
        if os.path.exists(src_path):
            with Image.open(src_path) as im:
                im.convert('RGB').save(dest_path, 'WEBP', quality=90)
            ProductImage.objects.create(
                product=product,
                image=f"products/{target_fn}",
                is_primary=is_pri,
                alt_text=alt_txt
            )
            print(f"  -> Image ajoutée : {target_fn}")
        else:
            print(f"  [WARN] Frame source manquante : {src_path}")

print("\nOpération locale terminée avec succès !")
