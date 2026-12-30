import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'lampe-de-table-multicolore-solaire-hi-sheen-hs-3888a-12k',
        'sku': 'ONZ-DEC-HS3888A-12K',
        'name': "Lampe de Table Multicolore Solaire & Rechargeable Hi Sheen HS-3888A (LED + Effet Disco)",
        'price': 12000,
        'cat_slug': 'materiel-decoratif',
        'brand_slug': 'hi-sheen',
        'brand_name': 'Hi Sheen',
        'short_description': (
            "Lampe de table multifonction Hi Sheen HS-3888A avec boule lumineuse multicolore effet disco, "
            "anneau d'éclairage LED blanc, panneau solaire intégré et port USB rechargeable."
        ),
        'description': (
            "Créez une ambiance festive ou éclairez votre table de nuit en toute autonomie grâce à la lampe "
            "de table multifonction Hi Sheen HS-3888A multicolore et solaire.\n\n"
            "Points forts :\n"
            "• Double éclairage : boule à facettes LED multicolore (effet disco/ambiance) + anneau lumineux LED blanc pratique au quotidien.\n"
            "• Panneau solaire intégré sur le socle pour recharger facilement la lampe à la lumière du jour, même en cas de coupure d'électricité.\n"
            "• Port USB latéral et batterie rechargeable intégrée pour une utilisation sans fil n'importe où.\n"
            "• Format compact et léger idéal pour chambre, salon, fêtes, terrasse ou camping.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Marque / Modèle': 'Hi Sheen • HS-3888A',
            'Type': 'Lampe de Table Multifonction Multicolore & Solaire',
            'Éclairage': 'Boule LED multicolore + anneau LED blanc',
            'Alimentation': 'Batterie rechargeable + Panneau solaire intégré + Port USB',
        },
        'images': [
            ('lampe-de-table-multicolore-solaire-hisheen-hs3888a-12k.webp', "Lampe de table multicolore solaire rechargeable Hi Sheen HS-3888A"),
        ],
    },
    {
        'slug': 'tondeuse-cheveux-barbe-rechargeable-htc-at-1107b-9k',
        'sku': 'ONZ-PEM-HTCAT1107B-9K',
        'name': "Tondeuse Cheveux & Barbe Rechargeable HTC AT-1107B (Lame Acier Inoxydable)",
        'price': 9000,
        'cat_slug': 'petit-electromenager',
        'brand_slug': 'htc',
        'brand_name': 'HTC',
        'short_description': (
            "Tondeuse rechargeable sans fil HTC AT-1107B à moteur DC haute performance et lame de précision "
            "en acier inoxydable, design ergonomique, livrée avec câble, capot et brosse."
        ),
        'description': (
            "Réalisez vos coupes de cheveux et contours de barbe avec précision à la maison grâce à la "
            "tondeuse rechargeable HTC AT-1107B, fiable, légère et simple d'utilisation.\n\n"
            "Points forts :\n"
            "• Lame de précision en acier inoxydable pour une coupe nette et douce sur la peau.\n"
            "• Moteur DC haute performance assurant une rotation régulière et silencieuse.\n"
            "• Boîtier ergonomique agréable en main et fonctionnement sans fil rechargeable.\n"
            "• Contenu du coffret : tondeuse HTC AT-1107B, câble de charge, capot protecteur et brosse de nettoyage.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Marque / Modèle': 'HTC • AT-1107B',
            'Type': 'Tondeuse Cheveux & Barbe Rechargeable',
            'Lame': 'Acier inoxydable haute précision',
            'Moteur': 'Moteur DC haute performance',
            'Accessoires inclus': 'Câble de charge, capot protecteur, brosse de nettoyage',
        },
        'images': [
            ('tondeuse-cheveux-barbe-rechargeable-htc-at1107b-9k.webp', "Tondeuse cheveux et barbe rechargeable HTC AT-1107B"),
        ],
    },
    {
        'slug': 'repeteur-wifi-pix-link-wireless-n-300mbps-4-antennes-17500',
        'sku': 'ONZ-SEC-PIXL300-17500',
        'name': "Répéteur Wi-Fi PIX-LINK Wireless-N 300 Mbit/s à 4 Antennes Externes",
        'price': 17500,
        'cat_slug': 'maison-protection',
        'brand_slug': 'pix-link',
        'brand_name': 'PIX-LINK',
        'short_description': (
            "Amplificateur / répéteur Wi-Fi PIX-LINK 300 Mbps équipé de 4 antennes externes orientables "
            "pour étendre la portée de votre réseau sans fil dans toute la maison ou le bureau."
        ),
        'description': (
            "Éliminez les zones mortes et boostez le signal Wi-Fi dans toutes les pièces de votre maison, "
            "étage ou bureau grâce au répéteur Wi-Fi PIX-LINK Wireless-N 300 Mbit/s à 4 antennes externes.\n\n"
            "Points forts :\n"
            "• 4 antennes externes orientables offrant une couverture étendue et une meilleure traversée des murs.\n"
            "• Débit sans fil jusqu'à 300 Mbit/s (norme Wireless-N), compatible avec toutes les box et routeurs Wi-Fi.\n"
            "• Fonction double mode : Répéteur Wi-Fi sans fil ou Point d'Accès filaire vers sans fil (port Ethernet RJ45 intégré).\n"
            "• Installation rapide et simplifiée (Easy Setup) directement sur prise murale.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Marque': 'PIX-LINK',
            'Type': 'Répéteur / Amplificateur Wi-Fi Wireless-N',
            'Débit max': '300 Mbit/s (300 Mbps)',
            'Antennes': '4 antennes externes orientables',
            'Modes': 'Répéteur Wi-Fi + Point d\'accès (Port RJ45 Wired-to-Wireless)',
        },
        'images': [
            ('repeteur-wifi-pix-link-300mbps-4-antennes-17500.webp', "Répéteur Wi-Fi PIX-LINK Wireless-N 300 Mbps à 4 antennes externes"),
        ],
    },
    {
        'slug': 'enceinte-portable-rechargeable-jbf-2503-led-multicolore-22k',
        'sku': 'ONZ-AUD-JBF2503-22K',
        'name': "Enceinte Portable Rechargeable Bluetooth JBF-2503 — Double Woofer 4.5\" & LED Multicolore",
        'price': 22000,
        'cat_slug': 'audio-enceintes-bluetooth',
        'brand_slug': 'jbf',
        'brand_name': 'JBF',
        'short_description': (
            "Enceinte portable Bluetooth rechargeable JBF-2503 avec double haut-parleur 4.5 pouces, "
            "façade lumineuse LED RGB multicolore, fonction TWS, USB, carte TF, radio FM et entrée micro."
        ),
        'description': (
            "Animez vos soirées, sorties et événements avec l'enceinte portable rechargeable JBF-2503 "
            "équipée d'un double woofer 4.5 pouces et d'un jeu de lumière LED multicolore intégral.\n\n"
            "Points forts :\n"
            "• Double haut-parleur 4.5\" x 2 (6000W P.M.P.O) délivrant un son puissant et dynamique.\n"
            "• Façade lumineuse LED RGB multicolore rythmée pour une ambiance festive immédiate.\n"
            "• Connectivité complète : Bluetooth sans fil, appairage TWS (2 enceintes ensemble), USB, carte mémoire TF, Radio FM et prise microphone.\n"
            "• Batterie rechargeable intégrée et poignée de transport pour l'emporter partout.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'JBF-2503',
            'Haut-parleurs': 'Double Woofer 4.5" × 2 (6000W P.M.P.O)',
            'Éclairage': 'Façade LED RGB Multicolore',
            'Connectivité': 'Bluetooth, TWS, USB, Carte TF, Radio FM, Entrée Micro',
            'Alimentation': 'Batterie rechargeable intégrée',
        },
        'images': [
            ('enceinte-portable-rechargeable-jbf2503-led-rgb-22k.webp', "Enceinte portable rechargeable JBF-2503 LED multicolore double woofer"),
        ],
    },
    {
        'slug': 'microphone-serre-tete-sans-fil-professionnel-saeapu-ttd-830-18500',
        'sku': 'ONZ-AUD-TTD830-18500',
        'name': "Microphone Serre-Tête Sans Fil Professionnel Saeapu TTD-830 (Réduction de Bruit)",
        'price': 18500,
        'cat_slug': 'audio-enceintes-bluetooth',
        'brand_slug': 'saeapu',
        'brand_name': 'Saeapu',
        'short_description': (
            "Microphone serre-tête sans fil professionnel Saeapu TTD-830 avec réduction intelligente du bruit, "
            "audio haute fidélité, récepteur 3.5mm + adaptateur 6.35mm et double câble de recharge USB."
        ),
        'description': (
            "Gardez les mains totalement libres lors de vos conférences, cours, prêches, animations, "
            "coachings sportifs ou spectacles grâce au microphone serre-tête sans fil professionnel Saeapu TTD-830.\n\n"
            "Points forts :\n"
            "• Audio haute fidélité avec réduction intelligente du bruit ambiant (Smart Noise Reduction) pour une voix claire et nette.\n"
            "• Compatibilité universelle : récepteur sans fil rechargeable avec prise Jack 3.5mm + adaptateur 6.35mm inclus pour enceintes, amplis, tables de mixage et sono.\n"
            "• Arceau serre-tête ergonomique léger avec micro col de cygne flexible et commandes de volume (+/-) intégrées sur l'émetteur.\n"
            "• Double câble USB inclus permettant de recharger simultanément l'émetteur et le récepteur.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Marque / Modèle': 'Saeapu • TTD-830 (Pro Wireless Headset Microphone)',
            'Traitement audio': 'Haute fidélité + Réduction intelligente du bruit',
            'Connectique récepteur': 'Jack 3.5 mm + Adaptateur 6.35 mm inclus',
            'Alimentation': 'Batteries rechargeables (double câble USB fourni)',
            'Usage': 'Conférence, enseignement, prêche, sono, animation, sport',
        },
        'images': [
            ('micro-serre-tete-sans-fil-saeapu-ttd830-18500-1.webp', "Microphone serre-tête sans fil professionnel Saeapu TTD-830 avec récepteur et accessoires"),
            ('micro-serre-tete-sans-fil-saeapu-ttd830-18500-2.webp', "Coffret neuf microphone serre-tête sans fil Saeapu TTD-830"),
        ],
    },
    {
        'slug': 'lanterne-camping-led-variateur-intensite-gsh-6077-11k',
        'sku': 'ONZ-SOL-GSH6077-11K',
        'name': "Lanterne de Camping LED à Variateur d'Intensité GSH-6077 (Portable)",
        'price': 11000,
        'cat_slug': 'energie-solaire-batteries',
        'brand_slug': 'high-mountain-tiger',
        'brand_name': 'High Mountain Tiger',
        'short_description': (
            "Lanterne portable LED GSH-6077 avec bouton variateur d'intensité lumineuse (dimmer), "
            "diffusion 360° anti-éblouissement et poignée de transport robuste pour maison et camping."
        ),
        'description': (
            "Disposez d'un éclairage fiable à 360° en cas de coupure de courant, en voyage ou en camping "
            "avec la lanterne LED à variateur d'intensité GSH-6077.\n\n"
            "Points forts :\n"
            "• Variateur rotatif d'intensité lumineuse (Dimming ON/OFF) pour ajuster la puissance d'éclairage de la veilleuse douce à la pleine luminosité.\n"
            "• Diffusion lumineuse 360° homogène grâce au diffuseur cylindrique central et au réflecteur conique.\n"
            "• Poignée ergonomique rabattable pour la transporter à la main ou la suspendre facilement.\n"
            "• Format stable et robuste idéal pour la maison, les terrasses, le jardin et le camping.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'GSH-6077 (High Mountain Tiger)',
            'Type': 'Lanterne de Camping / Secours LED',
            'Réglage': 'Variateur d\'intensité lumineuse rotatif (Dimmer)',
            'Diffusion': 'Éclairage 360° avec poignée de transport',
            'Usage': 'Maison (délestage), camping, terrasse, voyage',
        },
        'images': [
            ('lanterne-camping-led-variateur-gsh6077-11k.webp', "Lanterne de camping LED à variateur d'intensité GSH-6077"),
        ],
    },
]


def run():
    electro, _ = Category.objects.get_or_create(slug='electromenager-cuisine', defaults={'name': 'Électroménager', 'order': 1, 'is_active': True})
    meubles, _ = Category.objects.get_or_create(slug='meubles-maison', defaults={'name': 'Meubles', 'order': 2, 'is_active': True})
    securite, _ = Category.objects.get_or_create(slug='maison-protection', defaults={'name': 'Sécurité & Solaire', 'order': 5, 'is_active': True})

    cats = {
        'materiel-decoratif': Category.objects.get_or_create(slug='materiel-decoratif', defaults={'name': 'Matériel Décoratif', 'parent': meubles, 'order': 13, 'is_active': True})[0],
        'petit-electromenager': Category.objects.get_or_create(slug='petit-electromenager', defaults={'name': 'Petit Électroménager', 'parent': electro, 'order': 10, 'is_active': True})[0],
        'maison-protection': securite,
        'energie-solaire-batteries': Category.objects.get_or_create(slug='energie-solaire-batteries', defaults={'name': 'Énergie Solaire & Batteries', 'parent': securite, 'order': 3, 'is_active': True})[0],
        'audio-enceintes-bluetooth': Category.objects.get_or_create(slug='audio-enceintes-bluetooth', defaults={'name': 'Audio & Enceintes', 'order': 4, 'is_active': True})[0],
    }

    for data in PRODUCTS:
        brand, _ = Brand.objects.get_or_create(
            slug=data['brand_slug'],
            defaults={'name': data['brand_name']},
        )
        product, created = Product.objects.update_or_create(
            slug=data['slug'],
            defaults={
                'sku': data['sku'],
                'name': data['name'],
                'category': cats[data['cat_slug']],
                'brand': brand,
                'price': data['price'],
                'sale_price': None,
                'short_description': data['short_description'],
                'description': data['description'],
                'specifications': data['specifications'],
                'stock': 20,
                'track_stock': True,
                'is_active': True,
                'is_featured': False,
                'is_new': True,
            },
        )
        product.images.all().delete()
        for idx, (fn, alt) in enumerate(data['images']):
            ProductImage.objects.create(
                product=product,
                image=f'products/{fn}',
                alt_text=alt,
                is_primary=(idx == 0),
                order=idx,
            )
        tag = 'CRÉÉ' if created else 'MAJ'
        print(f'[{tag}] {product.name} ({product.price} FCFA)')

    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
