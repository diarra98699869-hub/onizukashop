import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def run():
    cat_cam = Category.objects.get(slug='cameras-videosurveillance')
    cat_bureau = Category.objects.get(slug='bureaux-salons-attente')
    cat_petit = Category.objects.get(slug='petit-electromenager')

    brand_startrack, _ = Brand.objects.get_or_create(
        slug='star-track',
        defaults={'name': 'Star Track'}
    )
    brand_mobilier, _ = Brand.objects.get_or_create(
        slug='mobilier-onizuka',
        defaults={'name': 'Mobilier Onizuka'}
    )
    brand_sonifer, _ = Brand.objects.get_or_create(
        slug='sonifer',
        defaults={'name': 'Sonifer'}
    )

    products_data = [
        {
            'slug': 'kit-camera-surveillance-star-track-8-tetes-hd-1080p-4k-vision-nocturne',
            'sku': 'ONZ-STRK-CAM8-160K',
            'name': 'Kit Caméras de Surveillance 8 Têtes Star Track HD 1080P/4K (8CH) Vision Nocturne Couleur & Micro Intégré',
            'category': cat_cam,
            'brand': brand_startrack,
            'price': 160000,
            'short_description': (
                "Système complet de vidéosurveillance Star Track 8 caméras HD 1080P/4K avec enregistreur 8 canaux 5-en-1, "
                "vision nocturne en couleur, micro intégré, étanchéité IP65 et suivi à distance sur smartphone (P2P)."
            ),
            'description': (
                "Sécurisez efficacement votre maison, boutique, entrepôt ou bureau avec le kit complet de vidéosurveillance "
                "Star Track 8 têtes (8CH Security System) série HD 1080P/4K.\n\n"
                "Points forts :\n"
                "• Kit complet 8 caméras : 4 caméras dômes (intérieur) + 4 caméras tubes (extérieur) avec enregistreur DVR 8 canaux.\n"
                "• Haute définition HD 1080P / 4K avec compression vidéo H.265+ pour des images nettes et un stockage optimisé.\n"
                "• Vision nocturne en couleur (Colored Night Vision) pour une surveillance claire même dans l'obscurité totale.\n"
                "• Microphone intégré (Built-in Microphone) permettant l'enregistrement audio en direct.\n"
                "• Technologie 5-en-1 compatible IP, AHD, Analogique, TVI et CVI.\n"
                "• Résistance extérieure IP65 contre la pluie et la poussière.\n"
                "• Accès à distance P2P : visualisez vos caméras en temps réel depuis votre smartphone où que vous soyez.\n"
                "• Installation facile (DIY) adaptée aux particuliers comme aux professionnels.\n\n"
                "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
            ),
            'specifications': {
                'Marque': 'Star Track',
                'Nombre de caméras': '8 têtes (4 dômes + 4 tubes)',
                'Canaux enregistreur': '8CH (8 canaux)',
                'Résolution': 'HD Series 1080P / 4K',
                'Compatibilité': '5-en-1 (IP / AHD / Analog / TVI / CVI)',
                'Audio': 'Microphone intégré',
                'Vision nocturne': 'Couleur (Colored Night Vision)',
                'Compression vidéo': 'H.265+',
                'Étanchéité': 'IP65 (intérieur et extérieur)',
                'Accès mobile': 'P2P sur smartphone',
            },
            'image': ('camera-surveillance-startrack-8-tetes-hd-4k.webp', 'Kit caméras de surveillance 8 têtes Star Track HD 1080P 4K'),
        },
        {
            'slug': 'kit-camera-surveillance-star-track-4-tetes-hd-1080p-4k-vision-nocturne',
            'sku': 'ONZ-STRK-CAM4-85K',
            'name': 'Kit Caméras de Surveillance 4 Têtes Star Track HD 1080P/4K (4CH) Vision Nocturne Couleur & Micro Intégré',
            'category': cat_cam,
            'brand': brand_startrack,
            'price': 85000,
            'short_description': (
                "Système complet de vidéosurveillance Star Track 4 caméras HD 1080P/4K avec enregistreur 4 canaux 5-en-1, "
                "vision nocturne couleur, micro intégré, IP65 et accès smartphone P2P."
            ),
            'description': (
                "Protégez votre domicile, magasin ou local professionnel avec le kit complet de vidéosurveillance "
                "Star Track 4 têtes (4CH Security System) série HD 1080P/4K.\n\n"
                "Points forts :\n"
                "• Kit complet 4 caméras : 2 caméras dômes (intérieur) + 2 caméras tubes (extérieur) avec enregistreur DVR 4 canaux.\n"
                "• Image haute définition HD 1080P / 4K avec compression intelligente H.265+.\n"
                "• Vision nocturne en couleur (Colored Night Vision) pour ne rien manquer de jour comme de nuit.\n"
                "• Microphone intégré pour capter le son en plus de l'image.\n"
                "• Système hybride 5-en-1 (IP / AHD / Analog / TVI / CVI).\n"
                "• Indice de protection IP65 résistant aux intempéries et à la poussière.\n"
                "• Visualisation en direct sur téléphone via connexion P2P.\n\n"
                "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
            ),
            'specifications': {
                'Marque': 'Star Track',
                'Nombre de caméras': '4 têtes (2 dômes + 2 tubes)',
                'Canaux enregistreur': '4CH (4 canaux)',
                'Résolution': 'HD Series 1080P / 4K',
                'Compatibilité': '5-en-1 (IP / AHD / Analog / TVI / CVI)',
                'Audio': 'Microphone intégré',
                'Vision nocturne': 'Couleur (Colored Night Vision)',
                'Compression vidéo': 'H.265+',
                'Étanchéité': 'IP65 (intérieur et extérieur)',
                'Accès mobile': 'P2P sur smartphone',
            },
            'image': ('camera-surveillance-startrack-4-tetes-hd-4k.webp', 'Kit caméras de surveillance 4 têtes Star Track HD 1080P 4K'),
        },
        {
            'slug': 'armoire-metallique-bureau-basse-4-tiroirs-1-porte-serrures',
            'sku': 'ONZ-MOB-ARMBUR4T-85K',
            'name': 'Armoire Métallique de Bureau Basse 4 Tiroirs & 1 Porte avec Serrures à Clés',
            'category': cat_bureau,
            'brand': brand_mobilier,
            'price': 85000,
            'short_description': (
                "Armoire métallique de bureau robuste en acier peint gris clair, équipée de 4 tiroirs de classement "
                "et 1 compartiment à porte battante avec serrures à clés sécurisées."
            ),
            'description': (
                "Organisez et sécurisez vos dossiers, archives et fournitures professionnelles grâce à cette "
                "armoire métallique de bureau compacte et ultra-robuste.\n\n"
                "Points forts :\n"
                "• Double espace de rangement pratique : 4 grands tiroirs coulissants à gauche et 1 compartiment à porte battante à droite.\n"
                "• Sécurité renforcée : double verrouillage à clé indépendant pour protéger vos documents confidentiels et effets personnels.\n"
                "• Structure 100% métallique en acier épais traité anti-corrosion, finition gris clair sobre et professionnelle.\n"
                "• Poignées encastrées ergonomiques pour une ouverture fluide et un design épuré.\n"
                "• Format bas idéal pour se glisser à côté d'un bureau et servir également de support (imprimante, classeurs, matériel).\n\n"
                "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
            ),
            'specifications': {
                'Type': 'Armoire métallique de bureau basse',
                'Rangements': '4 tiroirs + 1 compartiment 1 porte battante',
                'Sécurité': 'Serrures à clés sécurisées',
                'Matériau': 'Acier métallique haute résistance',
                'Coloris': 'Gris clair professionnel',
                'Usage': 'Bureau, administration, commerce, cabinet, maison',
            },
            'image': ('armoire-metallique-bureau-4tiroirs-1porte-85k.webp', 'Armoire métallique de bureau 4 tiroirs et 1 porte avec clés'),
        },
        {
            'slug': 'four-electrique-petit-dejeuner-3-en-1-sonifer-sf-4004s-1250w',
            'sku': 'ONZ-SNF-SF4004S-42K',
            'name': 'Four Électrique Petit Déjeuner 3-en-1 Sonifer SF-4004S (1250W) — Café, Grill & Cuisson',
            'category': cat_petit,
            'brand': brand_sonifer,
            'price': 42000,
            'short_description': (
                "Station petit-déjeuner électrique 3-en-1 Sonifer SF-4004S de 1250W combinant mini-four (100°C-230°C), "
                "cafetière intégrée avec verseuse en verre et poêle de cuisson supérieure avec couvercle en verre."
            ),
            'description': (
                "Préparez un petit-déjeuner complet en quelques minutes avec un seul appareil compact ! "
                "Le four électrique petit-déjeuner 3-en-1 Sonifer SF-4004S (1250W) réunit cafetière, mini-four et poêle de cuisson.\n\n"
                "Les 3 fonctions réunies :\n"
                "• Fonction Café & Thé (Cook) : cafetière électrique intégrée avec verseuse en verre pour préparer café, thé ou lait chaud.\n"
                "• Fonction Mini-Four / Grill (Bake) : idéal pour griller le pain, réchauffer viennoiseries, cuire ailes de poulet, pizzas ou frites. Température réglable de 100°C à 230°C avec minuterie.\n"
                "• Fonction Poêle / Plaque Supérieure (Fried) : plaque antiadhésive avec couvercle en verre trempé pour cuire œufs au plat, omelettes, saucisses, bacon ou crêpes.\n\n"
                "Points forts :\n"
                "• Puissance totale de 1250W pour une chauffe rapide et homogène.\n"
                "• Gain de place maximal sur le plan de travail — parfait pour la maison, les studios ou les bureaux.\n"
                "• Facile à utiliser grâce aux boutons de réglage dédiés (température, minuterie, interrupteur cafetière).\n\n"
                "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
            ),
            'specifications': {
                'Marque': 'Sonifer',
                'Modèle': 'SF-4004S (Breakfast Maker 3-in-1)',
                'Puissance': '1250W',
                'Fonctions': '3-en-1 : Mini-Four + Cafetière + Poêle de cuisson',
                'Température du four': 'Réglable de 100°C à 230°C',
                'Minuterie': 'Intégrée',
                'Accessoires inclus': 'Verseuse en verre, grille de four, plaque de cuisson avec couvercle en verre',
                'Coloris': 'Noir élégant',
            },
            'image': ('four-petit-dejeuner-3en1-sonifer-sf4004s.webp', 'Four électrique petit déjeuner 3 en 1 Sonifer SF-4004S 1250W'),
        },
    ]

    for item in products_data:
        img_file, img_alt = item['image']
        product, created = Product.objects.update_or_create(
            slug=item['slug'],
            defaults={
                'sku': item['sku'],
                'name': item['name'],
                'category': item['category'],
                'brand': item['brand'],
                'price': item['price'],
                'sale_price': None,
                'short_description': item['short_description'],
                'description': item['description'],
                'specifications': item['specifications'],
                'stock': 15,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            }
        )
        product.images.all().delete()
        ProductImage.objects.create(
            product=product,
            image=f'products/{img_file}',
            alt_text=img_alt,
            is_primary=True,
            order=0,
        )
        status = 'CRÉÉ' if created else 'MAJ'
        print(f'[{status}] {product.name} ({product.price} FCFA)')

    print(f'TOTAL PRODUITS EN BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
