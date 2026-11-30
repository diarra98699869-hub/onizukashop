import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from django.conf import settings
from shop.models import Product, Category, Brand, ProductImage

ITEMS = [
    # 1. Porte-manteau vestiaire d'entrée avec étagère de rangement (26 000 FCFA)
    {
        'data': {
            'name': "Vestiaire d'Entrée Multifonction Porte-Manteaux avec Banc & Étagères à Chaussures (Structure Métal Robuste)",
            'sku': 'VEST-ENTREE-ETAG-26K',
            'category_slug': 'armoires-dressings',
            'brand_slug': 'mobilier-onizouka',
            'price': 26000,
            'sale_price': None,
            'stock': 20,
            'is_featured': True,
            'is_new': True,
            'short_description': "Vestiaire d'entrée 3-en-1 : porte-manteaux à double rangée de crochets, tringle supérieure pour cintres, banc d'assise et étagères de rangement pour chaussures.",
            'description': """<h3>Le Meuble d'Entrée Tout-en-Un Idéal : Praticité et Gain de Place</h3>
<p>Dites adieu au désordre dans l'entrée ou la chambre grâce à ce <strong>vestiaire d'entrée multifonctionnel</strong> combinant penderie, porte-manteaux et meuble à chaussures dans un design épuré et moderne.</p>
<h4>Caractéristiques & Atouts :</h4>
<ul>
    <li><strong>Solution 3-en-1 Complète :</strong> Tringle supérieure porte-cintres + 8 crochets doubles amovibles pour vestes, sacs, écharpes et chapeaux + étagères inférieures à chaussures.</li>
    <li><strong>Banc Pratique Intégré :</strong> Surface d'assise intermédiaire supportant jusqu'à 90 kg pour vous asseoir confortablement en enfilant vos chaussures.</li>
    <li><strong>Rangement Chaussures Multi-Niveaux :</strong> Étagères en grille métallique aérée pour accueillir jusqu'à 8 à 12 paires de chaussures et boîtes de rangement.</li>
    <li><strong>Structure Tubulaire Métallique Solide :</strong> Châssis en acier laqué noir ou blanc traité anti-rouille assurant une excellente stabilité.</li>
    <li><strong>Dimensions Optimales :</strong> Hauteur 181,5 cm, Largeur 64 cm, Profondeur 30 cm – format compact parfait même pour les couloirs étroits.</li>
</ul>""",
            'specifications': {
                'Type': 'Vestiaire d\'entrée / Meuble porte-manteaux et chaussures',
                'Dimensions': '181,5 cm (Hauteur) x 64 cm (Largeur) x 30 cm (Profondeur)',
                'Matériau': 'Tubes d\'acier renforcé thermolaqué résistant',
                'Capacité de charge': 'Banc : 90 kg / Tringle : 10 kg / Crochets : 5 kg chacun',
                'Crochets': '2 rangées de crochets doubles résistants',
                'Rangement bas': '2 à 3 niveaux d\'étagères pour chaussures',
                'Finitions disponibles': 'Noir mat industriel & Blanc épuré',
                'Garantie': '1 an certifié Onizouka Shop',
            }
        },
        'images': [
            'porte-manteau-vestiaire-entree-etagere-chaussures-noir-ambiance.webp',
            'porte-manteau-vestiaire-entree-etagere-chaussures-dimensions.webp',
            'porte-manteau-vestiaire-entree-etagere-chaussures-noir-entier.webp',
            'porte-manteau-vestiaire-entree-etagere-chaussures-blanc-4etageres.webp',
        ]
    },
    # 2. Porte-manteau sur pied design cristal (17 500 FCFA)
    {
        'data': {
            'name': "Porte-Manteau sur Pied Design de Luxe avec Embouts Boules Cristal (Base Ronde Lourde Haute Stabilité)",
            'sku': 'PORTE-MANTEAU-PIED-CRISTAL',
            'category_slug': 'armoires-dressings',
            'brand_slug': 'mobilier-onizouka',
            'price': 17500,
            'sale_price': None,
            'stock': 25,
            'is_featured': True,
            'is_new': True,
            'short_description': "Porte-manteau sur pied chic et élégant avec embouts boules en cristal taillé, bras courbés multi-crochets et socle circulaire lesté ultra-stable.",
            'description': """<h3>Élégance & Raffinement : Porte-Manteau sur Pied avec Embouts Cristal</h3>
<p>Apportez une touche de prestige à votre salon, bureau de direction ou chambre avec ce superbe <strong>porte-manteau sur pied au design travaillé</strong>, orné d'embouts facettés effet cristal précieux.</p>
<h4>Points Forts & Finition :</h4>
<ul>
    <li><strong>Design Haute Décoration :</strong> Fût central sculpté avec éléments chromés et embouts en boule de cristal étincelante qui subliment votre intérieur.</li>
    <li><strong>Grande Capacité d'Accroche :</strong> Couronne supérieure rotative à multiples branches pour manteaux, costumes et chapeaux + crochets intermédiaires pour sacs et écharpes.</li>
    <li><strong>Base Circulaire Ultra Stable :</strong> Socle lourd et large assurant un équilibre parfait même chargé de vêtements lourds.</li>
    <li><strong>Finitions Riches Disponibles :</strong> Proposé en coloris Bois Noyer foncé, Chêne doré, Blanc laqué éclatant et Noir ébène.</li>
    <li><strong>Montage Rapide :</strong> Assemblage facile sans outil complexe en quelques minutes.</li>
</ul>""",
            'specifications': {
                'Type': 'Porte-manteau perroquet sur pied de luxe',
                'Hauteur totale': 'Environ 175 à 180 cm',
                'Structure': 'Colonne sculptée avec jonctions métalliques chromées',
                'Embouts': 'Boules de cristal taillées transparentes anti-glisse',
                'Base': 'Plateau circulaire plein lesté haute stabilité',
                'Branches': 'Crochets supérieurs et intermédiaires multi-positions',
                'Coloris disponibles': 'Noyer rouge, Chêne doré, Blanc laqué, Noir ébène',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'porte-manteau-sur-pied-design-cristal-multi-couleurs.webp',
        ]
    },
    # 3. Jeu PS5 EA Sports FC 27 (FIFA 27) (47 000 FCFA)
    {
        'data': {
            'name': "Jeu Sony PlayStation 5 EA Sports FC 27 (FIFA 27 PS5 - Édition Originale Boîte Scellée)",
            'sku': 'JEU-PS5-EA-FC27',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'price': 47000,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Le jeu de simulation de football ultime sur PlayStation 5 : graphismes ultra-réalistes en 4K 60fps, technologie HyperMotion, mode Ultimate Team et ligues mondiales.",
            'description': """<h3>EA SPORTS FC 27 sur PlayStation 5 : Le Sommet du Football Mondial</h3>
<p>Plongez au cœur du sport roi avec <strong>EA SPORTS FC 27 pour PS5</strong>. Retrouvez les plus grandes stars planétaires, les clubs officiels, les compétitions majeures et un niveau de réalisme visuel époustouflant.</p>
<h4>Expérience Nouvelle Génération PS5 :</h4>
<ul>
    <li><strong>Moteur Graphique Révolutionnaire :</strong> Exploite toute la puissance de la PS5 avec rendu 4K HDR, 60 images par seconde constantes et animations ultra-fluides.</li>
    <li><strong>Immersion DualSense :</strong> Ressentez l'impact des frappes lourdes, la fatigue des joueurs et les tacles appuyés grâce aux gâchettes adaptatives et au retour haptique de la manette PS5.</li>
    <li><strong>Modes de Jeu Complets :</strong> Mode Carrière joueur et manager approfondi, Ultimate Team avec défis en ligne mondiaux, Clubs Pro et Football de rue VOLTA.</li>
    <li><strong>Licences Officielles :</strong> Plus de 19 000 joueurs sous licence, 700 équipes et 30 ligues officielles dont l'UEFA Champions League et la Liga.</li>
    <li><strong>Produit 100% Neuf & Garanti :</strong> Boîtier physique original neuf sous blister d'origine Sony PlayStation.</li>
</ul>""",
            'specifications': {
                'Plateforme': 'Sony PlayStation 5 (PS5)',
                'Titre': 'EA Sports FC 27 (FIFA 27)',
                'Éditeur': 'Electronic Arts (EA Sports)',
                'Genre': 'Sport / Simulation de Football',
                'Format': 'Disque Blu-Ray Ultra HD dans son boîtier scellé',
                'Résolution': '4K UHD 60 FPS avec HDR',
                'Modes': 'Solo, Multijoueur local (1 à 4 joueurs), Multijoueur en ligne',
                'Fonctions DualSense': 'Retour haptique et gâchettes adaptatives',
                'État': 'Neuf sous blister scellé officiel',
                'Garantie': 'Garantie produit officiel Sony',
            }
        },
        'images': [
            'jeu-ps5-ea-sports-fc27-boite.webp',
        ]
    },
    # 4. Refroidisseur rechargeable Roch 40L RRC-40L-B AC/DC (180 000 FCFA)
    {
        'data': {
            'name': "Rafraîchisseur d'Air Évaporatif Rechargeable Roch 40 Litres RRC-40L-B AC/DC (Solaire & Réseau - 4500 m³/h)",
            'sku': 'RAF-ROCH-40L-RRC40L-ACDC',
            'category_slug': 'ventilateurs',
            'brand_slug': 'roch',
            'price': 180000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Refroidisseur d'air évaporatif hybride AC/DC Roch 40L RRC-40L-B : batterie rechargeable, compatible panneau solaire 12V, débit 4500 m³/h et portée 10m.",
            'description': """<h3>Fraîcheur Non-Stop Même en Cas de Coupure : Rafraîchisseur Rechargeable Roch 40L</h3>
<p>Le refroidisseur d'air évaporatif <strong>Roch RRC-40L-B</strong> est la solution ultime pour rester au frais sans interruption. Grâce à sa technologie hybride <strong>AC/DC rechargeable</strong>, il fonctionne aussi bien sur le courant secteur 220V que sur batterie intégrée ou directement relié à un panneau solaire 12V.</p>
<h4>Performances & Caractéristiques Techniques :</h4>
<ul>
    <li><strong>Double Alimentation AC/DC :</strong> Branchez-le sur le secteur ou utilisez-le sur batterie/solaire lors des délestages à Bamako.</li>
    <li><strong>Grand Réservoir 40 Litres :</strong> Autonomie prolongée pour une journée entière de fraîcheur continue sans rechargement fréquent d'eau.</li>
    <li><strong>Débit d'Air Exceptionnel 4500 m³/h :</strong> Moteur puissant de 125W projetant une brise vivifiante jusqu'à 10 mètres pour couvrir 30 à 45 m².</li>
    <li><strong>Filtration Évaporative Haute Qualité :</strong> Refroidit, purifie et humidifie l'air ambiant grâce à ses filtres alvéolaires haute densité.</li>
    <li><strong>Commandes Rotatives Simples & Robustes :</strong> Réglage facile de la vitesse de ventilation, de la pompe à eau et de l'oscillation des volets.</li>
    <li><strong>Ultra Mobile sur Roulettes :</strong> Déplacez votre refroidisseur facilement du salon à la chambre ou au bureau grâce à ses roulettes intégrées.</li>
</ul>""",
            'specifications': {
                'Marque': 'Roch (Live Smarter)',
                'Modèle': 'RRC-40L-B (AC DC)',
                'Type': 'Refroidisseur d\'air évaporatif rechargeable hybride',
                'Capacité du réservoir': '40 Litres',
                'Alimentation': 'Hybride AC 220V - 240V / DC 12V (Solaire & Batterie)',
                'Puissance': '125 Watts (très basse consommation)',
                'Débit d\'air': '4500 m³/h',
                'Portée du flux d\'air': '10 Mètres',
                'Superficie couverte': '30 à 45 m²',
                'Consommation d\'eau': '5 à 8 L/h',
                'Poids': '16 kg net / 18 kg brut',
                'Dimensions': '610 mm (L) x 420 mm (P) x 1085 mm (H)',
                'Garantie': '12 mois certifiée Roch',
            }
        },
        'images': [
            'refroidisseur-rechargeable-roch-40l-rrc-40l-b-ac-dc.webp',
        ]
    },
    # 5. Bouilloire Électrique Winning Star 1.8L ST-6011 (7 500 FCFA)
    {
        'data': {
            'name': "Bouilloire Électrique Inox 1.8 Litre Winning Star ST-6011 (Arrêt Automatique & Sécurité Ébullition)",
            'sku': 'BOUIL-WINNING-STAR-18L-ST6011',
            'category_slug': 'petit-electromenager',
            'brand_slug': 'winning-star',
            'price': 7500,
            'sale_price': None,
            'stock': 30,
            'is_featured': True,
            'is_new': True,
            'short_description': "Bouilloire électrique rapide 1.8L Winning Star ST-6011 en acier inoxydable brossé : arrêt automatique après ébullition, protection chauffe à sec et base 360°.",
            'description': """<h3>De l'Eau Chaude en Quelques Minutes : Bouilloire Inox Winning Star 1.8L</h3>
<p>La bouilloire électrique <strong>Winning Star ST-6011</strong> d'une capacité de <strong>1,8 Litre</strong> est l'accessoire indispensable pour préparer rapidement votre thé, café, lait chaud ou eau de cuisson en toute simplicité.</p>
<h4>Points Forts & Sécurité :</h4>
<ul>
    <li><strong>Chauffe Rapide & Puissante :</strong> Fait bouillir l'eau en un temps record pour vos petits-déjeuners et pauses chaudes.</li>
    <li><strong>Corps en Acier Inoxydable :</strong> Inox alimentaire robuste garantissant une excellente hygiène, sans odeur et résistant au calcaire.</li>
    <li><strong>Protection Boil-Dry & Arrêt Auto :</strong> S'éteint automatiquement dès que l'eau arrive à ébullition ou en cas de réservoir vide pour une sécurité totale.</li>
    <li><strong>Base Pivotante 360° Sans Fil :</strong> Pose et prise en main faciles pour droitiers comme pour gauchers.</li>
    <li><strong>Poignée Isolante Confortable :</strong> Large poignée froide pour servir sans risque de brûlure avec témoin lumineux LED de mise sous tension.</li>
</ul>""",
            'specifications': {
                'Marque': 'Winning Star',
                'Modèle': 'ST-6011',
                'Capacité': '1.8 Litre',
                'Matériau': 'Acier inoxydable brossé & plastique haute résistance',
                'Sécurité': 'Boil-Dry Protection (arrêt automatique et protection manque d\'eau)',
                'Socle': 'Base d\'alimentation rotative 360° avec range-cordon',
                'Indicateur': 'Témoin lumineux LED de fonctionnement',
                'Alimentation': '220V - 240V / 50-60Hz',
                'Garantie': '1 an certifié Winning Star',
            }
        },
        'images': [
            'bouilloire-electrique-winning-star-18l-st-6011.webp',
        ]
    },
    # 6. Rafraîchisseur / Humidificateur rechargeable Roch 20L RRC-20L-B AC/DC (122 500 FCFA)
    {
        'data': {
            'name': "Rafraîchisseur d'Air & Humidificateur Rechargeable Roch 20 Litres RRC-20L-B AC/DC (Sur Pied Mobile Solaire & Réseau)",
            'sku': 'RAF-ROCH-20L-RRC20L-ACDC',
            'category_slug': 'ventilateurs',
            'brand_slug': 'roch',
            'price': 122500,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'short_description': "Humidificateur et rafraîchisseur d'air évaporatif rechargeable Roch 20L RRC-20L-B hybride AC/DC : autonomie sur batterie, compatible solaire, sur pied à roulettes.",
            'description': """<h3>Fraîcheur Mobile & Air Sain : Humidificateur Rechargeable Roch 20L</h3>
<p>Combattez efficacement l'air sec et les fortes chaleurs avec le rafraîchisseur / humidificateur d'air <strong>Roch RRC-20L-B</strong>. Polyvalent et autonome, son fonctionnement hybride <strong>AC/DC</strong> vous garantit une brise fraîche même pendant les délestages électriques.</p>
<h4>Avantages & Spécificités :</h4>
<ul>
    <li><strong>Alimentation Hybride AC/DC :</strong> Fonctionne branché sur prise secteur 220V ou relié à une batterie / panneau solaire 12V.</li>
    <li><strong>Double Fonction Rafraîchisseur & Humidificateur :</strong> Abaisse la température ambiante tout en humidifiant l'air pour un confort respiratoire optimal.</li>
    <li><strong>Capacité Idéale 20 Litres :</strong> Réservoir d'eau équilibré offrant de longues heures de diffusion sans encombrer la pièce.</li>
    <li><strong>Monté sur Piètement Mobile Élevé :</strong> Surélevé sur pied robuste avec roulettes multidirectionnelles pour diffuser l'air à hauteur de lit ou de fauteuil.</li>
    <li><strong>Faible Consommation :</strong> Éco-énergétique, idéal pour une utilisation prolongée de jour comme de nuit.</li>
</ul>""",
            'specifications': {
                'Marque': 'Roch (Live Smarter)',
                'Modèle': 'RRC-20L-B (AC DC)',
                'Type': 'Rafraîchisseur et humidificateur d\'air évaporatif hybride',
                'Capacité du réservoir': '20 Litres',
                'Alimentation': 'Hybride AC 220V - 240V / DC 12V (Batterie & Solaire)',
                'Conception': 'Bloc sur pied avec piètement stable à roulettes 360°',
                'Fonctions': 'Rafraîchissement évaporatif, humidification et ventilation oscillante',
                'Commandes': 'Boutons de sélection intuitifs en façade',
                'Garantie': '12 mois certifiée Roch',
            }
        },
        'images': [
            'refroidisseur-humidificateur-rechargeable-roch-20l-rrc-20l-b-ac-dc.webp',
        ]
    },
]

def main():
    print("=== DÉBUT IMPORT LOT 29 (6 PRODUITS) ===")
    media_dir = os.path.join(settings.MEDIA_ROOT, 'products')
    os.makedirs(media_dir, exist_ok=True)

    for item in ITEMS:
        d = dict(item['data'])
        brand_slug = d.pop('brand_slug')
        brand_name = brand_slug.replace('-', ' ').title()
        brand, _ = Brand.objects.get_or_create(
            slug=brand_slug,
            defaults={'name': brand_name}
        )

        cat_slug = d.pop('category_slug')
        cat = Category.objects.filter(slug=cat_slug).first()
        if not cat:
            cat = Category.objects.filter(slug__icontains=cat_slug.split('-')[0]).first()
        if not cat:
            cat = Category.objects.first()

        sku = d['sku']
        prod = Product.objects.filter(sku=sku).first()
        if not prod:
            prod = Product.objects.filter(slug=slugify(d['name'])[:50]).first()

        if prod:
            for k, v in d.items():
                setattr(prod, k, v)
            prod.brand = brand
            prod.category = cat
            prod.is_active = True
            prod.save()
            print(f"[LOCAL MAJ] {prod.name} ({prod.price} FCFA)")
        else:
            prod = Product.objects.create(
                brand=brand,
                category=cat,
                slug=slugify(d['name'])[:100],
                is_active=True,
                **d
            )
            print(f"[LOCAL CRÉÉ] {prod.name} ({prod.price} FCFA)")

        # Images
        for idx, img_name in enumerate(item['images']):
            rel_path = f"products/{img_name}"
            abs_path = os.path.join(settings.MEDIA_ROOT, rel_path)
            if not os.path.exists(abs_path):
                print(f"  [ATTENTION] Image introuvable : {abs_path}")
                continue

            existing = ProductImage.objects.filter(product=prod, image=rel_path).first()
            if not existing:
                ProductImage.objects.create(
                    product=prod,
                    image=rel_path,
                    is_primary=(idx == 0),
                    order=idx,
                    alt_text=f"{prod.name} vue {idx + 1}"
                )
                print(f"  [IMAGE AJOUTÉE] {img_name}")
            else:
                if idx == 0 and not existing.is_primary:
                    existing.is_primary = True
                    existing.save(update_fields=['is_primary'])

    print(f"\n=== LOT 29 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")

if __name__ == '__main__':
    main()
