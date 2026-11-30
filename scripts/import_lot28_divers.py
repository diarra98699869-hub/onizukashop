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
    # 1. Réfrigérateur Roch RFR-315DT 251 Litres
    {
        'data': {
            'name': "Réfrigérateur Double Porte Roch RFR-315DT 251 Litres (Congélateur Haut 73L, Serrure & Poignée Encastrée)",
            'sku': 'REF-ROCH-RFR315DT-251L',
            'category_slug': 'refrigerateurs-combines',
            'brand_slug': 'roch',
            'price': 255000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Réfrigérateur 2 portes Roch RFR-315DT 251L (congélateur haut 73L + réfrigérateur 178L), gaz R600a, multi-tension 110V-280V et serrure à clé.",
            'description': """<h3>Fraîcheur & Performance au Quotidien : Roch RFR-315DT 251L</h3>
<p>Le réfrigérateur 2 portes <strong>Roch RFR-315DT</strong> propose un volume généreux de <strong>251 Litres</strong> parfaitement réparti entre un puissant congélateur haut de 73 Litres et un espace réfrigérateur spacieux de 178 Litres.</p>
<h4>Caractéristiques & Avantages Clés :</h4>
<ul>
    <li><strong>Grand Volume Bien Agencé :</strong> 251 Litres au total pour accueillir les courses familiales sans encombrement.</li>
    <li><strong>Compartiment Congélateur 73L :</strong> Équipé d'une clayette robuste et de deux balconnets de contre-porte pour stocker viandes, poissons et surgelés.</li>
    <li><strong>Réfrigérateur 178L Confort :</strong> Multiples clayettes réglables, grand bac à légumes fraîcheur et larges balconnets pour bouteilles de 1,5L.</li>
    <li><strong>Sécurité Intégrée :</strong> Serrure avec clés sur la porte pour préserver vos boissons et provisions.</li>
    <li><strong>Design Épuré & Poignées Encastrées :</strong> Poignées intégrées invisibles évitant tout accrochage dans les passages étroits.</li>
    <li><strong>Technologie Multi-Tension Robuste :</strong> Compatible 110V-220V-280V avec gaz écologique R600a, idéal pour les fluctuations de courant à Bamako.</li>
</ul>""",
            'specifications': {
                'Marque': 'Roch',
                'Modèle': 'RFR-315DT',
                'Type': 'Réfrigérateur 2 portes (Congélateur haut)',
                'Capacité totale': '251 Litres',
                'Capacité congélateur': '73 Litres',
                'Capacité réfrigérateur': '178 Litres',
                'Serrure et clés': 'Oui intégrée',
                'Poignée': 'Encastrée ergonomique',
                'Gaz réfrigérant': 'R600a écologique',
                'Plage de tension': '110V - 220V - 280V (protection réseau)',
                'Finition': 'Gris Silver métallisé anti-traces',
                'Garantie': '12 mois certifiée Roch',
            }
        },
        'images': [
            'refrigerateur-roch-rfr-315dt-251l-ferme.webp',
            'refrigerateur-roch-rfr-315dt-251l-ouvert.webp',
        ]
    },
    # 2. Cuisinière À Gaz 4 Feux Avec Four NS Grise
    {
        'data': {
            'name': "Cuisinière à Gaz 4 Feux avec Four Émaillé NS (Finition Grise Métallisée & Grille de Cuisson)",
            'sku': 'CUIS-NS-4F-GRIS',
            'category_slug': 'cuisinieres-cuisson',
            'brand_slug': 'ns',
            'price': 117000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Cuisinière compacte à gaz 4 feux NS avec four spacieux, porte vitrée panoramique, finition grise métallisée robuste et manettes ergonomiques.",
            'description': """<h3>La Cuisinière Compacte et Économique NS 4 Feux avec Four</h3>
<p>Cette cuisinière à gaz <strong>NS 4 brûleurs</strong> est le choix idéal pour équiper votre cuisine avec un appareil fiable, puissant et très accessible.</p>
<h4>Atouts & Fonctionnalités :</h4>
<ul>
    <li><strong>4 Brûleurs Polyvalents :</strong> Différentes tailles de foyers pour mijoter, bouillir ou frire rapidement vos sauces et préparations culinaires.</li>
    <li><strong>Four à Gaz Intégré :</strong> Four émaillé avec grille métallique chromée pour la cuisson de vos gâteaux, gratins et poissons rôtis.</li>
    <li><strong>Porte Vitrée Panoramique :</strong> Double vitrage thermique pour surveiller la cuisson sans ouvrir la porte et perdre la chaleur.</li>
    <li><strong>Robuste & Esthétique :</strong> Finition extérieure grise métallisée moderne qui s'intègre harmonieusement dans toutes les cuisines.</li>
    <li><strong>Pieds Stables & Sécurité :</strong> Brûleurs sécurisés avec manettes progressives pour un réglage fin de la flamme.</li>
</ul>""",
            'specifications': {
                'Marque': 'NS',
                'Modèle': 'Cuisinière Gaz 4 Feux avec Four',
                'Nombre de feux': '4 brûleurs à gaz',
                'Four': 'Four à gaz avec grille réglable',
                'Porte four': 'Double vitrage avec large poignée ergonomique',
                'Couleur / Finition': 'Grise métallisée',
                'Alimentation': 'Bouteille de gaz butane / propane standard',
                'Dimensions': '50 x 50 cm standard',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'cuisiniere-gaz-4feux-ns-grise-face.webp',
            'cuisiniere-gaz-4feux-ns-grise-four-ouvert.webp',
        ]
    },
    # 3. Refroidisseur 40 Litres Ocean
    {
        'data': {
            'name': "Rafraîchisseur d'Air Évaporatif Mobile Ocean 40 Litres (Grand Réservoir & Roulettes Pivotantes)",
            'sku': 'RAF-OCEAN-40L-MOB',
            'category_slug': 'ventilateurs',
            'brand_slug': 'ocean',
            'price': 135000,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'short_description': "Refroidisseur d'air évaporatif Ocean 40L haute capacité : débit d'air puissant, oscillation automatique, très faible consommation électrique et roulettes 360°.",
            'description': """<h3>Un Air Frais et Sain en Période de Chaleur : Refroidisseur Ocean 40 Litres</h3>
<p>Face aux températures élevées de Bamako, le rafraîchisseur d'air évaporatif <strong>Ocean 40L</strong> apporte une brise fraîche immédiate et économique pour le salon, la terrasse, les commerces ou les bureaux.</p>
<h4>Points Forts & Confort :</h4>
<ul>
    <li><strong>Capacité Exceptionnelle 40 Litres :</strong> Très grande autonomie de fonctionnement continu sans remplissage fréquent.</li>
    <li><strong>Flux d'Air Puissant & Oscillation :</strong> Volets orientables à large balayage pour diffuser l'air frais dans toute la pièce.</li>
    <li><strong>Économie d'Énergie Remarquable :</strong> Consomme jusqu'à 80% moins d'électricité qu'un climatiseur traditionnel.</li>
    <li><strong>Ultra Mobile :</strong> Monté sur 4 roulettes pivotantes 360° avec freins pour le déplacer d'une pièce à l'autre sans effort.</li>
    <li><strong>Commandes Mécaniques Fiables :</strong> Sélecteurs simples et résistants aux variations électriques pour vitesse, pompe et oscillation.</li>
</ul>""",
            'specifications': {
                'Marque': 'Ocean',
                'Modèle': 'Air Cooler 40L Mobile',
                'Capacité du réservoir': '40 Litres',
                'Technologie': 'Refroidissement évaporatif par filtration nid d\'abeille',
                'Vitesses': '3 vitesses réglables (faible, moyen, fort)',
                'Mobilité': '4 roulettes multidirectionnelles pivotantes',
                'Indicateur de niveau': 'Jauge transparente en façade',
                'Tension': '220V - 240V / 50Hz (ultra-économe)',
                'Garantie': '1 an certifié Ocean',
            }
        },
        'images': [
            'refroidisseur-ocean-40l-face-roulettes.webp',
            'refroidisseur-ocean-40l-pietement-mobile.webp',
        ]
    },
    # 4. Cuisinière à Gaz 5 Feux Smart Technology 80x60cm
    {
        'data': {
            'name': "Cuisinière à Gaz 5 Feux 80x60cm Smart Technology (Brûleur Wok Triple Couronne, Grand Four & Grilles Fonte)",
            'sku': 'CUIS-SMART-8060-5F',
            'category_slug': 'cuisinieres-cuisson',
            'brand_slug': 'smart-technology',
            'price': 270000,
            'sale_price': None,
            'stock': 7,
            'is_featured': True,
            'is_new': True,
            'short_description': "Cuisinière grande largeur 80x60cm Smart Technology 5 feux avec brûleur central triple couronne, grilles en fonte ultra-stables, four XXL et tournebroche.",
            'description': """<h3>La Cuisinière Prestige 80x60 cm Smart Technology 5 Feux</h3>
<p>Pour les grands repas de fête et les familles nombreuses, la cuisinière à gaz <strong>Smart Technology format royal 80x60 cm</strong> apporte le confort des chefs professionnels directement dans votre foyer.</p>
<h4>Équipements Haut de Gamme :</h4>
<ul>
    <li><strong>5 Brûleurs à Gaz avec Foyer Wok Central :</strong> Un immense brûleur central à triple couronne pour faire bouillir de grandes marmites en un temps record.</li>
    <li><strong>Grilles Robustes en Fonte Véritable :</strong> Grilles en fonte lourde offrant une stabilité absolue pour tous vos ustensiles et marmites lourdes.</li>
    <li><strong>Four Géant XXL :</strong> Volume impressionnant permettant de cuire simultanément plusieurs plats sur différents niveaux.</li>
    <li><strong>Rôtissoire & Tournebroche :</strong> Équipé d'un tournebroche électrique motorisé pour des viandes et volailles dorées à la perfection.</li>
    <li><strong>Finition Inox Supérieure :</strong> Carrosserie en acier inoxydable brossé avec film protecteur turquoise et poignées chromées robustes.</li>
    <li><strong>Double Vitrage & Sécurité :</strong> Porte du four isolante avec vitre intérieure amovible facilitant l'entretien.</li>
</ul>""",
            'specifications': {
                'Marque': 'Smart Technology',
                'Modèle': 'Cuisinière 5 Feux 80x60 Grand Format',
                'Dimensions': '80 cm (Largeur) x 60 cm (Profondeur) x 85 cm (Hauteur)',
                'Nombre de feux': '5 foyers gaz haute intensité',
                'Foyer central': 'Brûleur Turbo Wok Triple Couronne',
                'Grilles de table': 'Fonte massive ultra-résistante',
                'Four': 'Four à gaz géant XXL avec éclairage intérieur',
                'Équipements four': 'Tournebroche motorisé + grille chromée + lèchefrite',
                'Couvercle': 'Verre trempé transparent rabattable',
                'Garantie': '1 an certifié Smart Technology',
            }
        },
        'images': [
            'cuisiniere-gaz-5feux-smart-technology-80x60-dessus.webp',
            'cuisiniere-gaz-5feux-smart-technology-80x60-four-ouvert.webp',
        ]
    },
    # 5. Micro-ondes 20 Litres Sharp Digital
    {
        'data': {
            'name': "Four Micro-Ondes Digital 20 Litres Sharp Japan Technology (Façade Miroir & Cuisson Express)",
            'sku': 'MO-SHARP-20L-DIG',
            'category_slug': 'petit-electromenager',
            'brand_slug': 'sharp',
            'price': 75000,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Four micro-ondes digital 20L Sharp (Japan Technology) avec façade miroir design, commandes tactiles électroniques, minuterie précise et décongélation rapide.",
            'description': """<h3>Élégance & Précision Japonaise : Micro-Ondes Sharp 20L Digital</h3>
<p>Reconnu mondialement pour sa fiabilité, le four micro-ondes digital <strong>Sharp 20 Litres Japan Technology</strong> sublime votre plan de travail grâce à sa magnifique façade miroir réflective.</p>
<h4>Fonctions & Avantages :</h4>
<ul>
    <li><strong>Capacité Idéale 20 Litres :</strong> Parfait pour réchauffer rapidement vos plats quotidiens, tasses de café, lait et portions familiales.</li>
    <li><strong>Façade Finition Miroir Ultra-Design :</strong> Look contemporain luxueux qui s'accorde avec les cuisines modernes les plus raffinées.</li>
    <li><strong>Panneau Digital Intuitif :</strong> Sélection tactile précise du temps de cuisson, de la puissance et des programmes automatiques.</li>
    <li><strong>Décongélation Express au Poids :</strong> Décongèle viandes et poissons de manière homogène sans les précuire.</li>
    <li><strong>Plateau Tournant en Verre Trempé :</strong> Rotation constante pour une répartition uniforme des ondes au cœur de vos aliments.</li>
</ul>""",
            'specifications': {
                'Marque': 'Sharp',
                'Modèle': 'Sharp Digital Japan Technology 20L',
                'Capacité': '20 Litres',
                'Type de commande': 'Digitale électronique tactile avec écran d\'affichage',
                'Façade': 'Verre miroir réfléchissant premium',
                'Plateau tournant': 'Verre trempé amovible facile à laver',
                'Fonctions': 'Réchauffage express, décongélation auto, minuteur programmable',
                'Puissance': '800 Watts micro-ondes haute efficacité',
                'Garantie': '1 an certifié Sharp',
            }
        },
        'images': [
            'micro-ondes-sharp-20l-digital-miroir.webp',
        ]
    },
    # 6. Bureau d'Accueil / Workstation Cloisonné 140cm
    {
        'data': {
            'name': "Bureau d'Accueil & Poste Opérateur 140cm avec Cloisons Vitrées & Caisson Tiroirs (Box Workstation)",
            'sku': 'BUR-ACCUEIL-140CM-CLOISON',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'mobilier-onizouka',
            'price': 185000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Poste de travail individuel / bureau d'accueil 140cm en box avec cloisons de séparation mi-hauteur vitrées dépolies, plan de travail spacieux et caisson 3 tiroirs.",
            'description': """<h3>Poste de Travail Professionnel & Bureau d'Accueil 140 cm en Box Cloisonné</h3>
<p>Conçu pour offrir une confidentialité optimale, un confort de travail moderne et une organisation impeccable, ce <strong>bureau d'accueil et poste de travail opérateur 140 cm</strong> est parfait pour les réceptions, secrétariats, call-centers, banques et entreprises modernes.</p>
<h4>Caractéristiques & Avantages Professionnels :</h4>
<ul>
    <li><strong>Cloisons de Séparation Mi-Hauteur :</strong> Structure robuste en aluminium avec panneaux bois et vitrage supérieur dépoli à rayures translucides assurant intimité et luminosité naturelle.</li>
    <li><strong>Grand Plan de Travail 140 cm :</strong> Espace généreux pour grand écran d'ordinateur, clavier, sous-main, dossiers et téléphone professionnel.</li>
    <li><strong>Caisson Latéral Sécurisé Inclus :</strong> Caisson mobile ou fixe à 2 ou 3 tiroirs coulissants avec serrure à clé pour conserver vos documents confidentiels.</li>
    <li><strong>Passage de Câbles Intégré :</strong> Trappes passe-câbles prévues pour dissimuler l'alimentation des ordinateurs et chargeurs sans encombrement.</li>
    <li><strong>Finitions Élégantes au Choix :</strong> Disponible en Bois Chêne & cadre Blanc épuré, Noyer foncé & Anthracite prestige, ou Blanc & Liseré Bleu dynamique.</li>
</ul>""",
            'specifications': {
                'Type': 'Bureau d\'accueil / Poste de travail individuel cloisonné (Workstation)',
                'Dimensions plan de travail': '140 cm (Largeur) x 70 cm (Profondeur)',
                'Hauteur totale cloisons': '115 cm à 120 cm (isolation phonique et visuelle idéale)',
                'Structure': 'Aluminium laqué haute résistance + Panneaux bois mélaminé haute densité',
                'Vitrage': 'Verre dépoli sécurisé semi-opaque anti-reflets',
                'Rangement': 'Caisson intégré / mobile à tiroirs avec serrure à clé',
                'Finitions disponibles': 'Chêne miel / Blanc, Noyer foncé / Gris anthracite, Blanc / Bleu',
                'Gestion câbles': 'Obturateurs passe-câbles sur le plateau',
                'Garantie': '1 an certifié Onizouka Shop',
            }
        },
        'images': [
            'bureau-accueil-cloison-140cm-bois-blanc.webp',
            'bureau-accueil-cloison-140cm-noyer-gris.webp',
            'bureau-accueil-cloison-140cm-blanc-bleu.webp',
        ]
    },
]

def main():
    print("=== DÉBUT IMPORT LOT 28 (6 PRODUITS) ===")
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

    print(f"\n=== LOT 28 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")

if __name__ == '__main__':
    main()
