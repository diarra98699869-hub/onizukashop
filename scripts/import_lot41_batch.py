import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def get_cat(slug, name, parent=None):
    c, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'parent': parent, 'is_active': True})
    return c


def get_brand(slug, name):
    b, _ = Brand.objects.get_or_create(slug=slug, defaults={'name': name})
    return b


def run():
    electro = get_cat('electromenager-cuisine', 'Électroménager')
    meubles = get_cat('meubles-maison', 'Meubles')

    c_congel = get_cat('congelateurs-horizontaux', 'Congélateur', electro)
    c_clim = get_cat('climatiseurs', 'Climatisation', electro)
    m_salle = get_cat('salle-a-manger-tables', 'Salle à manger', meubles)
    m_bureau = get_cat('bureaux-salons-attente', 'Bureau & Chaises', meubles)

    b_roch = get_brand('roch', 'Roch')
    b_pearl = get_brand('pearl', 'Pearl')
    b_lux = get_brand('onizuka-luxury-home', 'Onizuka Luxury Home')
    b_mob = get_brand('mobilier-onizuka', 'Mobilier Onizuka')

    footer = (
        "\n\nDisponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). "
        "Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    )

    items = [
        {
            'slug': 'mini-congelateur-vertical-roch-inox-anthracite-serrure-145k',
            'sku': 'ONZ-RCH-MINCONG-145K',
            'name': 'Mini Congélateur Vertical Roch Inox Anthracite Tropicalisé avec Serrure (Garantie 12 Mois)',
            'cat': c_congel,
            'brand': b_roch,
            'price': 145000,
            'short': (
                "Mini congélateur vertical compact Roch finition inox anthracite avec compresseur tropicalisé, "
                "basse consommation, protection basse tension, serrure à clé et vidéo de démonstration réelle."
            ),
            'desc': (
                "Compact, élégant et ultra-efficace pour les studios, chambres, bureaux, appartements ou compléments de cuisine : "
                "le mini congélateur vertical Roch finition gris anthracite.\n\n"
                "Points forts :\n"
                "• Compresseur tropicalisé (Tropical Compressor) conçu pour une congélation rapide même sous les fortes chaleurs de Bamako.\n"
                "• Faible consommation énergétique et fonctionnement silencieux (Low Noise).\n"
                "• Régulation basse tension (Regulate on Low Voltage) pour mieux protéger l'appareil.\n"
                "• Serrure à clé intégrée en façade + garantie 12 mois.\n"
                "• Démonstration vidéo réelle filmée en magasin disponible sur cette fiche."
            ) + footer,
            'specs': {
                'Marque': 'Roch',
                'Type': 'Mini congélateur vertical compact',
                'Finition': 'Inox gris anthracite (Italian Design)',
                'Compresseur': 'Tropicalisé haute performance',
                'Sécurité': 'Serrure à clé en façade',
                'Garantie': '12 mois',
            },
            'imgs': [('mini-congelateur-vertical-roch-inox-145k.webp', 'Mini congélateur vertical Roch inox anthracite 145000 FCFA')],
            'video': 'products/videos/mini-congelateur-vertical-roch-145k.mp4',
        },
        {
            'slug': 'table-a-manger-6-places-marbre-noir-fauteuils-noirs-300k',
            'sku': 'ONZ-SAM-6PNOIR-300K',
            'name': 'Table à Manger 6 Places Moderne Plateau Marbre Noir & 6 Fauteuils Similicuir Noir',
            'cat': m_salle,
            'brand': b_lux,
            'price': 300000,
            'short': (
                "Ensemble salle à manger contemporain 6 places composé d'une grande table rectangulaire aux angles arrondis "
                "plateau effet marbre noir veiné et 6 chaises fauteuils enveloppantes en similicuir noir."
            ),
            'desc': (
                "Apportez une allure chic et minimaliste à votre salle à manger avec cet ensemble complet 6 places "
                "tout en noir et finitions marbrées.\n\n"
                "Points forts :\n"
                "• Grande table 6 places aux angles arrondis avec plateau effet marbre noir finement veiné, résistant et facile à nettoyer.\n"
                "• 6 chaises fauteuils ergonomiques au dossier enveloppant en similicuir noir mat ultra-confortable.\n"
                "• Piètement robuste noir mat offrant une stabilité parfaite au quotidien."
            ) + footer,
            'specs': {
                'Capacité': '6 places (1 table + 6 chaises fauteuils)',
                'Plateau': 'Effet marbre noir veiné aux coins arrondis',
                'Chaises': '6 fauteuils dossier courbe en similicuir noir',
                'Style': 'Contemporain / Minimaliste luxe',
            },
            'imgs': [('table-a-manger-6p-marbre-noir-chaises-noires-300k.webp', 'Table à manger 6 places plateau marbre noir et 6 chaises noires')],
        },
        {
            'slug': 'climatiseur-split-inverter-pearl-2cv-18000-btu-r410a-255k',
            'sku': 'ONZ-PRL-INV2CV-255K',
            'name': 'Climatiseur Split Inverter Pearl 2 CV (18 000 BTU) Gaz R410A avec Kit Tuyaux Cuivre',
            'cat': c_clim,
            'brand': b_pearl,
            'price': 255000,
            'short': (
                "Climatiseur split mural Pearl Inverter 2 CV (18 000 BTU) haute efficacité énergétique au gaz R410A, "
                "refroidissement rapide, fonctionnement silencieux, redémarrage automatique et kit tuyauterie cuivre inclus."
            ),
            'desc': (
                "Rafraîchissez efficacement vos grands salons, bureaux ou chambres tout en maîtrisant votre facture "
                "d'électricité avec le climatiseur split Inverter Pearl 2 CV (18 000 BTU).\n\n"
                "Points forts :\n"
                "• Technologie Inverter éco-énergie : régule la puissance du compresseur pour réduire la consommation électrique.\n"
                "• Puissance 2 CV (18 000 BTU) avec mode refroidissement rapide (Rapid Cooling) adapté au climat chaud du Mali.\n"
                "• Gaz réfrigérant écologique R410A, afficheur LED discret, fonctionnement silencieux (Low Noise) et redémarrage automatique après coupure.\n"
                "• Livré complet avec unité intérieure, unité extérieure, télécommande et kit de tuyaux en cuivre isolés."
            ) + footer,
            'specs': {
                'Marque': 'Pearl',
                'Technologie': 'Inverter (Éco-énergie)',
                'Puissance': '2 CV (18 000 BTU)',
                'Gaz réfrigérant': 'R410A',
                'Fonctions': 'Refroidissement rapide, silencieux, Auto Restart, affichage LED',
                'Accessoires inclus': 'Télécommande + kit tuyauterie cuivre isolée',
            },
            'imgs': [('climatiseur-inverter-pearl-2cv-18000btu-255k.webp', 'Climatiseur split Inverter Pearl 2 CV 18000 BTU')],
        },
        {
            'slug': 'table-banc-etude-enfants-reglable-chaise-horloge-40k',
            'sku': 'ONZ-BUR-ENFANT-40K',
            'name': "Table Banc d'Étude Enfants Réglable en Hauteur avec Chaise, Horloge & Casier (Spider-Man / Sirène / Reine des Neiges)",
            'cat': m_bureau,
            'brand': b_mob,
            'price': 40000,
            'short': (
                "Ensemble bureau et chaise d'étude pour enfants réglable en hauteur avec structure métal solide, "
                "casier de rangement, horloge éducative, porte-gobelet et motifs ludiques (Spider-Man, La Petite Sirène, La Reine des Neiges)."
            ),
            'desc': (
                "Donnez à vos enfants un vrai espace motivant et ergonomique pour faire leurs devoirs, lire et dessiner "
                "avec cette table banc d'étude complète avec chaise assortie.\n\n"
                "Points forts :\n"
                "• Hauteur réglable sur la table et la chaise : accompagne la croissance de votre enfant pendant plusieurs années.\n"
                "• Équipement complet intégré : grand casier de rangement sous le plateau pour cahiers et livres, horloge éducative, porte-gobelet / pot à crayons et tables de multiplication / alphabet imprimés.\n"
                "• Structure métallique robuste avec embouts antidérapants pour une excellente stabilité.\n"
                "• Plusieurs modèles disponibles au choix : Spider-Man (bleu), La Petite Sirène (rose) et La Reine des Neiges (bleu)."
            ) + footer,
            'specs': {
                'Composition': '1 table bureau enfant + 1 chaise assortie',
                'Réglage': 'Hauteur réglable (table et chaise)',
                'Équipements': 'Casier de rangement, horloge éducative, pot à crayons / porte-gobelet',
                'Structure': 'Métal robuste peint + plateau plastifié facile à nettoyer',
                'Motifs disponibles': 'Spider-Man, La Petite Sirène, La Reine des Neiges',
            },
            'imgs': [
                ('table-banc-etude-enfants-spiderman-40k.webp', "Table banc d'étude enfants modèle Spider-Man"),
                ('table-banc-etude-enfants-sirene-40k.webp', "Table banc d'étude enfants modèle La Petite Sirène rose"),
                ('table-banc-etude-enfants-reine-neiges-40k.webp', "Table banc d'étude enfants modèle La Reine des Neiges"),
            ],
        },
    ]

    for item in items:
        defaults = {
            'sku': item['sku'],
            'name': item['name'],
            'category': item['cat'],
            'brand': item['brand'],
            'price': item['price'],
            'sale_price': None,
            'short_description': item['short'],
            'description': item['desc'],
            'specifications': item['specs'],
            'stock': 10,
            'track_stock': True,
            'is_active': True,
            'is_featured': True,
            'is_new': True,
        }
        if item.get('video'):
            defaults['video_file'] = item['video']

        product, created = Product.objects.update_or_create(slug=item['slug'], defaults=defaults)
        product.images.all().delete()
        for idx, (fn, alt) in enumerate(item['imgs']):
            ProductImage.objects.create(
                product=product,
                image=f'products/{fn}',
                alt_text=alt,
                is_primary=(idx == 0),
                order=idx,
            )
        tag = 'CRÉÉ' if created else 'MAJ'
        vid = ' + VIDÉO' if item.get('video') else ''
        print(f'[{tag}] {product.name} ({product.price} FCFA){vid}')

    print(f'=== LOT 41 TERMINÉ | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
