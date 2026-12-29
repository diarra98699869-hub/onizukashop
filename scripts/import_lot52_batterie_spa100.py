import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


PRODUCTS = [
    {
        'slug': 'batterie-lithium-rechargeable-ac-dc-spa100-1000wh-1000w-220v-24v-150k',
        'sku': 'ONZ-SOL-SPA100-150K',
        'name': "Batterie Lithium Rechargeable AC/DC Sunland Vi SPA100 — 1kWh (1000Wh / 1000W) • Garantie 2 ans",
        'price': 150000,
        'short_description': (
            "Station d'énergie / batterie lithium rechargeable portable Sunland Vi SPA100 de 1000Wh (1 kWh) "
            "et 1000W, sorties AC 220V et DC jusqu'à 24V, écran LCD, lampe LED intégrée et garantie 2 ans."
        ),
        'description': (
            "Restez alimenté en toute circonstance face aux coupures d'électricité au Mali grâce à la batterie "
            "lithium rechargeable AC/DC Sunland Vi SPA100 (1000Wh / 1000W) — silencieuse, sans carburant et garantie 2 ans.\n\n"
            "Points forts :\n"
            "• Capacité nominale 1000Wh (1 kWh) et puissance de sortie 1000W (crête 1000W) idéale pour téléviseurs, ventilateurs, ordinateurs, Wi-Fi, éclairage et petit électroménager.\n"
            "• Sortie AC 220V (50Hz) pour vos appareils secteur + sortie DC jusqu'à 24V, prise allume-cigare, ports USB et Type-C.\n"
            "• Écran LCD numérique affichant en temps réel le pourcentage de charge et les tensions AC/DC.\n"
            "• Éclairage LED frontal intégré et poignées ergonomiques pour un transport facile.\n"
            "• Garantie officielle 2 ans.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'SPA100',
            'Capacité nominale (Quota Capacity)': '1000Wh (1 kWh)',
            'Puissance de sortie (Output Power)': '1000W',
            'Puissance de crête (Peak Power)': '1000W',
            'Tension de sortie AC': '220V / 50Hz',
            'Tension de sortie DC max': '24V (USB, Type-C, sorties DC & prise allume-cigare)',
            'Montage parallèle max (Maximum Parallel)': '0',
            'Garantie': '2 ans',
        },
        'img': ('batterie-lithium-acdc-spa100-1000wh-1000w-150k.webp', "Batterie lithium rechargeable AC/DC Sunland Vi SPA100 1000Wh 1000W"),
    },
    {
        'slug': 'batterie-lithium-rechargeable-ac-dc-spa200-2kwh-2000w-24v-230k',
        'sku': 'ONZ-SOL-SPA200-230K',
        'name': "Batterie Lithium Rechargeable AC/DC Sunland Vi SPA200 — 2kWh (2000Wh / 2000W) 24V • Garantie 2 ans",
        'price': 230000,
        'short_description': (
            "Station d'énergie portable haute puissance Sunland Vi SPA200 : capacité 2kWh (2000Wh), "
            "puissance 2000W, 4 prises AC 220V, entrée solaire DC 24V, double barre LED et garantie 2 ans."
        ),
        'description': (
            "Alimentez sereinement vos équipements domestiques ou professionnels pendant les délestages avec "
            "la batterie lithium rechargeable AC/DC Sunland Vi SPA200 de 2kWh (2000Wh / 2000W), garantie 2 ans.\n\n"
            "Points forts :\n"
            "• Grande capacité 2000Wh (2 kWh) et puissance 2000W (crête 2000W) capable d'alimenter plusieurs appareils simultanément (TV, ventilateurs, ordinateurs, box Internet, réfrigérateur ou petit électroménager).\n"
            "• 4 prises secteur AC 220V (50Hz) universelles + sortie DC max 24V, ports USB, Type-C et prise allume-cigare.\n"
            "• Entrée de recharge solaire dédiée (Solar Input DC 24V 18A) et double bandeau d'éclairage LED latéral.\n"
            "• Écran LCD intelligent indiquant la puissance consommée en watts, le niveau de batterie et la tension.\n"
            "• Garantie officielle 2 ans.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'SPA200',
            'Capacité nominale (Quota Capacity)': '2000Wh (2 kWh)',
            'Puissance de sortie (Output Power)': '2000W',
            'Puissance de crête (Peak Power)': '2000W',
            'Tension de sortie AC': '220V / 50Hz (4 prises universelles)',
            'Tension de sortie DC max': '24V (+ Solar Input DC 24V 18A, USB, Type-C)',
            'Montage parallèle max (Maximum Parallel)': '0',
            'Garantie': '2 ans',
        },
        'img': ('batterie-lithium-acdc-spa200-2000wh-2000w-230k.webp', "Batterie lithium rechargeable AC/DC Sunland Vi SPA200 2kWh 2000W 24V"),
    },
    {
        'slug': 'batterie-lithium-solaire-sunland-sec48300-15kwh-51v-300ah-620k',
        'sku': 'ONZ-SOL-SEC48300-620K',
        'name': "Batterie Lithium Solaire Sunland Vi SEC48300 — 15kWh 51.2V 300Ah (10240W) • Garantie 8 ans",
        'price': 620000,
        'short_description': (
            "Batterie lithium haute capacité Sunland Vi SEC48300 15kWh (51.2V / 300Ah, 10240W), "
            "extensible jusqu'à 15 unités en parallèle, ≥6000 cycles, Wi-Fi/Bluetooth/CAN/RS485 et garantie 8 ans."
        ),
        'description': (
            "Passez à l'autonomie énergétique totale pour votre villa, entreprise ou commerce avec la batterie "
            "lithium solaire Sunland Vi SEC48300 de 15kWh (51.2V / 300Ah) sur roulettes, garantie 8 ans.\n\n"
            "Points forts :\n"
            "• Énergie nominale massive de 15 kWh (51.2V • 300Ah) et puissance de sortie jusqu'à 10 240 W.\n"
            "• Durée de vie exceptionnelle : ≥ 6000 cycles (à 25°C, 80% DOD) pour plus de 10 ans d'utilisation intensive.\n"
            "• Extensible jusqu'à 15 batteries en parallèle (Maximum Parallel : 15) pour les grandes installations.\n"
            "• Connectivité complète BMS : RS485, CAN, RS232, Bluetooth et Wi-Fi pour un suivi en temps réel.\n"
            "• Format tour élégant monté sur roulettes robustes avec écran LCD frontal de contrôle.\n"
            "• Garantie constructeur exceptionnelle de 8 ans.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'SEC48300',
            'Énergie nominale (Nominal Energy)': '15 kWh',
            'Tension nominale (Nominal Voltage)': '51.2V',
            'Capacité nominale (Nominal Capacity)': '300Ah',
            'Puissance de sortie (Output Power)': '10 240W',
            'Montage parallèle max (Maximum Parallel)': '15 unités',
            'Ports de communication': 'RS485 / CAN / RS232 / Bluetooth / Wi-Fi',
            'Durée de vie (Cycle Life)': '≥ 6000 cycles (@25°C, 80% DOD)',
            'Garantie': '8 ans',
        },
        'img': ('batterie-lithium-sunland-sec48300-15kwh-51v-300ah-620k.webp', "Batterie lithium solaire Sunland Vi SEC48300 15kWh 51.2V 300Ah"),
    },
    {
        'slug': 'convertisseur-onduleur-hybride-solaire-sunland-sia6248-65kva-48v-140k',
        'sku': 'ONZ-SOL-SIA6248-140K',
        'name': "Convertisseur Onduleur Hybride Solaire Sunland Vi SIA6248 — 6.5kVA (6200W / 48V / MPPT 120A) • Garantie 2 ans",
        'price': 140000,
        'short_description': (
            "Convertisseur onduleur hybride solaire Sunland Vi SIA6248 6.5kVA (6200VA/6200W), "
            "entrée solaire max 6500W, régulateur MPPT 120A (60~450VDC), 48VDC et garantie 2 ans."
        ),
        'description': (
            "Optimisez votre installation solaire résidentielle ou professionnelle avec le convertisseur "
            "onduleur hybride Sunland Vi SIA6248 de 6.5kVA (6200W), conçu pour les batteries 48V et garanti 2 ans.\n\n"
            "Points forts :\n"
            "• Puissance nominale de sortie 6200VA / 6200W idéale pour alimenter climatiseurs, réfrigérateurs, congélateurs, TV et éclairage de la maison.\n"
            "• Puissance d'entrée solaire PV maximale de 6500W avec contrôleur MPPT haute efficacité 120A.\n"
            "• Large plage de tension MPPT de 60 à 450VDC facilitant le câblage de vos panneaux solaires.\n"
            "• Tension batterie nominale 48VDC compatible avec les batteries lithium 48V/51.2V et batteries gel.\n"
            "• Écran LCD couleur intuitif affichant flux solaire, charge batterie et consommation en direct.\n"
            "• Garantie officielle 2 ans.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'SIA6248',
            'Catégorie': 'Convertisseur / Onduleur Hybride Solaire 6.5kVA',
            'Puissance de sortie nominale (Rated Output Power)': '6200VA / 6200W',
            'Puissance d\'entrée PV max (Maximum PV Input Power)': '6500W',
            'Courant de charge solaire max': '120A',
            'Plage de tension MPPT': '60 ~ 450VDC',
            'Tension batterie nominale (Nominal DC Voltage)': '48VDC',
            'Montage parallèle max (Maximum Parallel)': '0',
            'Garantie': '2 ans',
        },
        'img': ('convertisseur-onduleur-hybride-sunland-sia6248-65kva-140k.webp', "Convertisseur onduleur hybride solaire Sunland Vi SIA6248 6.5kVA 6200W"),
    },
    {
        'slug': 'convertisseur-onduleur-hybride-solaire-sunland-sia8248-82kva-48v-175k',
        'sku': 'ONZ-SOL-SIA8248-175K',
        'name': "Convertisseur Onduleur Hybride Solaire Sunland Vi SIA8248 — 8.2kVA (8200W / 48V / MPPT 160A) • Garantie 2 ans",
        'price': 175000,
        'short_description': (
            "Convertisseur onduleur hybride haute puissance Sunland Vi SIA8248 8.2kVA (8200VA/8200W), "
            "double entrée PV 5400W+5400W, charge solaire 160A, MPPT 90~450VDC, 48VDC et garantie 2 ans."
        ),
        'description': (
            "Alimentez sans compromis une grande maison, un bureau ou un commerce avec le convertisseur "
            "onduleur hybride solaire Sunland Vi SIA8248 de 8.2kVA (8200W), garanti 2 ans.\n\n"
            "Points forts :\n"
            "• Puissance nominale élevée de 8200VA / 8200W supportant aisément plusieurs climatiseurs, congélateurs, pompes et appareils électroménagers.\n"
            "• Double entrée solaire PV haute capacité : 5400W + 5400W (jusqu'à 10 800W de panneaux solaires).\n"
            "• Courant de charge solaire maximal ultra-rapide de 160A avec plage MPPT de 90 à 450VDC.\n"
            "• Tension nominale 48VDC parfaitement adaptée aux batteries lithium haute capacité (comme la SEC48300 15kWh).\n"
            "• Écran LCD couleur multifonction avec pilotage simple et diagnostic instantané.\n"
            "• Garantie officielle 2 ans.\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Modèle': 'SIA8248',
            'Catégorie': 'Convertisseur / Onduleur Hybride Solaire 8.2kVA',
            'Puissance de sortie nominale (Rated Output Power)': '8200VA / 8200W',
            'Puissance d\'entrée PV max (Maximum PV Input Power)': '5400W + 5400W',
            'Courant de charge solaire max': '160A',
            'Plage de tension MPPT': '90 ~ 450VDC',
            'Tension batterie nominale (Nominal DC Voltage)': '48VDC',
            'Montage parallèle max (Maximum Parallel)': '0',
            'Garantie': '2 ans',
        },
        'img': ('convertisseur-onduleur-hybride-sunland-sia8248-82kva-175k.webp', "Convertisseur onduleur hybride solaire Sunland Vi SIA8248 8.2kVA 8200W"),
    },
]


def run():
    root, _ = Category.objects.get_or_create(
        slug='maison-protection',
        defaults={'name': 'Sécurité & Solaire', 'order': 5, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='energie-solaire-batteries',
        defaults={'name': 'Énergie Solaire & Batteries', 'parent': root, 'order': 3, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='sunland-vi',
        defaults={'name': 'Sunland Vi'},
    )

    for data in PRODUCTS:
        product, created = Product.objects.update_or_create(
            slug=data['slug'],
            defaults={
                'sku': data['sku'],
                'name': data['name'],
                'category': cat,
                'brand': brand,
                'price': data['price'],
                'sale_price': None,
                'short_description': data['short_description'],
                'description': data['description'],
                'specifications': data['specifications'],
                'stock': 10,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            },
        )
        fn, alt = data['img']
        product.images.all().delete()
        ProductImage.objects.create(
            product=product,
            image=f'products/{fn}',
            alt_text=alt,
            is_primary=True,
            order=0,
        )
        tag = 'CRÉÉ' if created else 'MAJ'
        print(f'[{tag}] {product.name} ({product.price} FCFA)')

    print(f'TOTAL BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
