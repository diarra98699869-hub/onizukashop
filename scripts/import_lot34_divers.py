import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

ITEMS = []

# ==============================================================================
# A. 9 SALLES A MANGER 6 PLACES MARBRE (365 000 FCFA chacune - separées)
# ==============================================================================
SAM_MODELS = [
    (
        'SAM-6P-MARBRE-BORDEAUX-365K',
        'Table à Manger 06 Places Marbre Bordeaux Veiné (Pied Double Anneau Or & 6 Chaises Bicolores Crème / Camel)',
        'sam-6p-marbre-bordeaux-anneau-or-365k.webp',
        'Marbre rouge bordeaux veiné blanc avec bordure dorée',
        'Double anneau central en acier inoxydable doré miroir sur socle noir',
        '6 chaises matelassées bicolores crème & cuir camel aux pieds embouts dorés',
    ),
    (
        'SAM-6P-MARBRE-BLANC-NOIR-365K',
        'Table à Manger 06 Places Marbre Blanc Veiné Noir (Pied Double Anneau Or & 6 Chaises Bicolores Crème / Noir)',
        'sam-6p-marbre-blanc-noir-anneau-or-365k.webp',
        'Marbre blanc pur veiné noir brillant avec bordure dorée',
        'Double anneau central en acier inoxydable doré miroir sur socle noir',
        '6 chaises matelassées bicolores crème & noir aux pieds embouts dorés',
    ),
    (
        'SAM-6P-MARBRE-BLANC-OR-365K',
        'Table à Manger 06 Places Marbre Blanc Veiné Or (Pied Double Anneau Or & 6 Chaises Bicolores Crème / Camel)',
        'sam-6p-marbre-blanc-or-anneau-or-365k.webp',
        'Marbre blanc lumineux veiné doré avec bordure dorée',
        'Double anneau central en acier inoxydable doré miroir sur socle noir',
        '6 chaises matelassées bicolores crème & camel aux pieds embouts dorés',
    ),
    (
        'SAM-6P-MARBRE-CREME-CHOCO-365K',
        'Table à Manger 06 Places Marbre Crème Veiné Chocolat (Pied Double Anneau Or & 6 Chaises Crème / Marron)',
        'sam-6p-marbre-creme-chocolat-anneau-or-365k.webp',
        'Marbre crème nuancé chocolat veiné avec bordure crème & or',
        'Double anneau central en acier inoxydable doré miroir sur socle noir',
        '6 chaises matelassées bicolores crème & marron chocolat aux embouts or',
    ),
    (
        'SAM-6P-MARBRE-NOIR-RUBAN-365K',
        'Table à Manger 06 Places Marbre Noir Veiné Blanc (Pied Rubans Croisés Or & 6 Chaises Noir Matelassé)',
        'sam-6p-marbre-noir-rubans-or-365k.webp',
        'Marbre noir profond veiné blanc avec double liseré doré',
        'Piètement sculptural en rubans métalliques croisés dorés sur socle noir',
        '6 chaises haut de gamme noir matelassé losanges aux pieds embouts dorés',
    ),
    (
        'SAM-6P-MARBRE-BOIS-AMBRE-365K',
        'Table à Manger 06 Places Marbre Effet Bois Ambré (Pied Design Chrome & Or + 6 Chaises Crème / Marron)',
        'sam-6p-marbre-bois-ambre-pied-design-365k.webp',
        'Marbre brillant veiné effet bois ambré chaleureux',
        'Pied central architectural bicolore acier chromé & bronze doré',
        '6 chaises bicolores matelassées crème & marron aux embouts dorés',
    ),
    (
        'SAM-6P-MARBRE-GRIS-TAUPE-365K',
        'Table à Manger 06 Places Marbre Gris Taupe Veiné (Pied Double Anneau Or & 6 Chaises Crème / Brun)',
        'sam-6p-marbre-gris-taupe-anneau-or-365k.webp',
        'Marbre gris taupe brillant à fin veinage clair et bordure matelassée',
        'Double anneau central en acier inoxydable doré sur socle noir',
        '6 chaises bicolores matelassées crème & brun chocolat aux embouts dorés',
    ),
    (
        'SAM-6P-MARBRE-GRIS-NOIR-365K',
        'Table à Manger 06 Places Marbre Gris Foncé Nuancé (Bordure Crème & Or + 6 Chaises Noir Matelassé)',
        'sam-6p-marbre-gris-fonce-chaises-noires-365k.webp',
        'Marbre gris foncé et blanc aux nuances artistiques, bordure crème & or',
        'Pieds élancés en métal noir avec embouts dorés luxe',
        '6 chaises confortables noir matelassé losanges aux pieds embouts or',
    ),
    (
        'SAM-6P-MARBRE-BEIGE-DORE-365K',
        'Table à Manger 06 Places Marbre Beige Doré Veiné (Pied Rubans Croisés Or & 6 Chaises Taupe Matelassées)',
        'sam-6p-marbre-beige-dore-rubans-or-365k.webp',
        'Marbre beige doré brillant au veinage chaleureux',
        'Piètement sculptural en rubans métalliques croisés dorés sur socle noir',
        '6 chaises ergonomiques taupe matelassées aux pieds noirs embouts dorés',
    ),
]

for sku, title, img, plateau, pied, chaises in SAM_MODELS:
    ITEMS.append({
        'data': {
            'name': title,
            'sku': sku,
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'brand_display': 'Mobilier Onizouka',
            'price': 365000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': f"Ensemble salle à manger luxe 6 places complet : table plateau {plateau.lower()}, {pied.lower()} et {chaises.lower()}.",
            'description': f"""Prestige et Raffinement dans Votre Salle à Manger : {title}

Transformez vos repas en famille ou entre invités en véritables moments d'exception avec cette salle à manger 6 places au design contemporain haut de gamme.

Points Forts et Finitions :

• Plateau Marbre Haute Brillance : {plateau}, résistant à la chaleur, aux rayures et extrêmement facile à nettoyer.

• Piètement Architectural Robuste : {pied}, assurant une excellente stabilité et une allure luxueuse.

• 6 Chaises Grand Confort : {chaises}, offrant un soutien ergonomique parfait pour de longs repas conviviaux.

• Ensemble Complet Clé en Main : Livré complet (1 table + 6 chaises assorties) prêt à sublimer votre intérieur.""",
            'specifications': {
                'Type': 'Ensemble salle à manger complet (1 Table + 6 Chaises)',
                'Capacité': '6 places',
                'Plateau': plateau,
                'Piètement': pied,
                'Chaises': chaises,
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [img]
    })

# ==============================================================================
# B. 9 ENSEMBLES SANITAIRES LAVABO + WC CERAMIQUE (220 000 FCFA chacun - séparés)
# ==============================================================================
SAN_MODELS = [
    ('SANIT-1107-D7-NOIR-OR', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Noir Brillant & Liseré Or (Réf. 1107 / D7)', 'sanitaire-lavabo-wc-1107-d7-noir-or.webp', '1107 / D7', 'Noir brillant avec liseré doré élégant'),
    ('SANIT-1109-D21-BEIGE-NOIR', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Beige Crème & Abattant Noir (Réf. 1109 / D21)', 'sanitaire-lavabo-wc-1109-d21-beige-noir.webp', '1109 / D21', 'Beige crème brillant avec liseré et abattant noir'),
    ('SANIT-1111-D11-GRIS-OR', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Gris Anthracite & Liseré Or (Réf. 1111 / D11)', 'sanitaire-lavabo-wc-1111-d11-gris-or.webp', '1111 / D11', 'Gris anthracite moderne avec liseré doré'),
    ('SANIT-1116-D16-BLEU-MARBRE', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Bleu Nuit & Blanc Marbré (Réf. 1116 / D16)', 'sanitaire-lavabo-wc-1116-d16-bleu-nuit-marbre.webp', '1116 / D16', 'Bicolore bleu nuit profond & blanc veiné marbre'),
    ('SANIT-1103-D3-BLANC-TURQ', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Blanc Pur & Liseré Turquoise (Réf. 1103 / D3)', 'sanitaire-lavabo-wc-1103-d3-blanc-turquoise.webp', '1103 / D3', 'Blanc pur lumineux avec liseré bleu turquoise'),
    ('SANIT-1110-10-BLANC-MARBRE', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Blanc Artistique Marbré Noir (Réf. 1110 / 10)', 'sanitaire-lavabo-wc-1110-10-blanc-marbre-noir.webp', '1110 / 10', 'Blanc brillant à motif artistique marbre noir'),
    ('SANIT-1104-D4-BLANC-NOIR', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Blanc Pur & Abattant Noir (Réf. 1104 / D4)', 'sanitaire-lavabo-wc-1104-d4-blanc-noir.webp', '1104 / D4', 'Blanc pur brillant avec liseré fin et abattant noir'),
    ('SANIT-1115-D15-NOIR-BLANC', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Bicolore Noir & Blanc Marbré (Réf. 1115 / D15)', 'sanitaire-lavabo-wc-1115-d15-noir-blanc-marbre.webp', '1115 / D15', 'Bicolore noir brillant & blanc veiné marbre'),
    ('SANIT-1113-13-GRIS-BLANC', 'Ensemble Sanitaire Moderne Lavabo + WC Céramique Bicolore Gris & Blanc Marbré (Réf. 1113 / 13)', 'sanitaire-lavabo-wc-1113-13-gris-blanc-marbre.webp', '1113 / 13', 'Bicolore gris moderne & blanc veiné marbre'),
]

for sku, title, img, ref_code, coloris in SAN_MODELS:
    ITEMS.append({
        'data': {
            'name': title,
            'sku': sku,
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 220000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': f"Ensemble sanitaire complet assorti (Lavabo sur colonne + WC monobloc céramique) modèle {ref_code} en finition {coloris.lower()}. Céramique haute densité anti-taches.",
            'description': f"""Design Moderne pour Votre Salle de Bain : Ensemble Lavabo + WC Céramique ({ref_code})

Apportez une touche luxueuse et parfaitement coordonnée à vos toilettes et salles de bain grâce à cet ensemble sanitaire complet en céramique vitrifiée haute qualité ({coloris}).

Composition & Avantages :

• Ensemble Assorti 2 Pièces : Comprend 1 lavabo moderne sur colonne carrée design + 1 WC monobloc céramique coordonné avec chasse d'eau double touche économique.

• Finition Prestige ({coloris}) : Émail céramique haute brillance résistant aux rayures, au calcaire et très facile à nettoyer.

• Abattant Assorti Confortable : Fermeture soignée et assise ergonomique.

• Qualité Durable : Céramique épaisse cuite à haute température idéale pour maisons, villas, hôtels et bureaux modernes.""",
            'specifications': {
                'Référence modèle': ref_code,
                'Type': 'Ensemble sanitaire complet (Lavabo sur colonne + WC monobloc)',
                'Matériau': 'Céramique vitrifiée haute densité anti-calcaire',
                'Finition / Coloris': coloris,
                'Chasse d\'eau': 'Mécanisme double bouton poussoir économique',
                'Contenu': '1 Lavabo + 1 Colonne + 1 WC Monobloc + Abattant',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [img]
    })

# ==============================================================================
# C. 4 COLONNES DE DOUCHE HAUT DE GAMME (95k, 95k, 77k, 82k)
# ==============================================================================
ITEMS.extend([
    {
        'data': {
            'name': "Colonne de Douche Hydromassante Panneau Luxe Or Brossé (Pluie, Cascade, Jets Massants & Douchette)",
            'sku': 'SANIT-DOUCHE-HYDRO-OR-95K',
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 95000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Panneau colonne de douche hydromassante luxe finition Or Brossé : tête effet pluie et cascade, buses de massage dorsal et lombaire, douchette assortie et bec bas.",
            'description': """Spa Privé à Domicile : Colonne de Douche Hydromassante Or Brossé

Transformez chaque douche en séance de relaxation absolue avec ce panneau de douche multifonction en acier inoxydable finition Or Brossé haut de gamme.

Fonctions et Points Forts :

• Double Jet Supérieur : Effet pluie douce tropicale + cascade revitalisante.

• Jets Hydromassants Corporels : Deux zones de buses massantes intégrées dans le panneau pour détendre le dos et les épaules.

• Douchette à Main Dorée & Bec Bas : Parfait pour le rinçage précis ou remplir un seau.

• Panneau Acier Inox Or Brossé : Résistant à la corrosion, anti-traces de doigts et ultra élégant.""",
            'specifications': {
                'Type': 'Panneau colonne de douche hydromassante multifonction',
                'Finition': 'Acier inoxydable Or Brossé luxe',
                'Fonctions': 'Pluie tropicale, cascade, jets hydromassants dorsaux, douchette main, bec bas',
                'Mitigeur': 'Mitigeur eau chaude / froide + sélecteur de fonctions intégré',
                'Installation': 'Murale standard',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['colonne-douche-hydromassante-or-brosse-95k.webp']
    },
    {
        'data': {
            'name': "Colonne de Douche Hydromassante Panneau Design Noir Mat (Pluie, Cascade, Jets Massants & Douchette)",
            'sku': 'SANIT-DOUCHE-HYDRO-NOIR-95K',
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 95000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Panneau colonne de douche hydromassante moderne finition Noir Mat : 5 modes (pluie, cascade, double zone de jets massants, douchette à main chromée et bec remplissage).",
            'description': """Design Contemporain & Hydromassage 5-en-1 : Colonne de Douche Panneau Noir Mat

Offrez un look d'architecte moderne à votre salle de bain avec ce panneau de douche complet finition Noir Mat équipé de jets hydromassants relaxants.

Fonctions et Avantages :

• 5 Modes d'Eau au Choix : Pluie douce en hauteur, jet cascade relaxant, buses d'hydromassage corporel, douchette à main mobile et bec inférieur.

• Panneau Monobloc Noir Mat : Acier inoxydable traité anti-corrosion et anti-calcaire.

• Commande Ergonomique : Mitigeur précis eau chaude/froide et inverseur rotatif pour sélectionner votre jet instantanément.""",
            'specifications': {
                'Type': 'Panneau colonne de douche hydromassante 5 fonctions',
                'Finition': 'Noir Mat moderne + détails chromés',
                'Fonctions': 'Pluie, cascade, jets massants 2 zones, douchette mobile, bec inférieur',
                'Mitigeur': 'Mitigeur eau chaude / froide + sélecteur rotatif',
                'Installation': 'Murale standard',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['colonne-douche-hydromassante-noir-mat-95k.webp']
    },
    {
        'data': {
            'name': "Colonne de Douche Numérique LED Piano Gris Gunmetal (Affichage Température Digital, Touches Piano & Bidet)",
            'sku': 'SANIT-DOUCHE-NUM-LED-77K',
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 77000,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'short_description': "Colonne de douche numérique intelligente finition Gris Gunmetal avec barre LED bleue, écran digital de température en temps réel, touches piano indépendantes, tête pluie, douchette et bidet ressort.",
            'description': """Technologie Moderne & Sécurité Thermique : Colonne de Douche Numérique LED Gris Gunmetal

Contrôlez votre douche du bout des doigts grâce à cette colonne de douche numérique nouvelle génération à touches piano et affichage digital de la température.

Points Forts :

• Écran Digital & Bandeau LED : Affiche en temps réel la température de l'eau et la durée de douche (alimentation hydroélectrique par le flux d'eau, sans pile).

• 4 Touches Piano Indépendantes : Activez d'une simple pression la tête pluie, la douchette mobile, la douchette bidet à ressort ou le bec bas.

• Tablette de Rangement Intégrée : Surface plane pratique sur le bloc mitigeur pour poser gels douche et shampoings.

• Finition Gris Gunmetal Brossé : Ultra tendance, résistante aux traces d'eau et à la corrosion.""",
            'specifications': {
                'Type': 'Colonne de douche numérique à touches piano',
                'Affichage': 'Écran digital température + éclairage LED intégré',
                'Finition': 'Gris Gunmetal métallisé brossé',
                'Sorties': '4 sorties indépendantes (Pluie large, Douchette main, Douchette bidet ressort, Bec bas)',
                'Sécurité': 'Contrôle visuel immédiat de la température de l\'eau',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['colonne-douche-numerique-led-gunmetal-77k.webp']
    },
    {
        'data': {
            'name': "Colonne de Douche Numérique Piano Noir Mat Prestige (Écran Digital Température, Pluie Large & Bidet)",
            'sku': 'SANIT-DOUCHE-NUM-NOIR-82K',
            'category_slug': 'sanitaire-chauffe-eau',
            'brand_slug': 'sanitaire-onizouka',
            'brand_display': 'Sanitaire Prestige',
            'price': 82000,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'short_description': "Colonne de douche numérique haut de gamme finition Noir Mat : écran digital température précis, clavier à touches piano, grand pommeau pluie circulaire, douchette multi-jets et bidet ressort noir.",
            'description': """L'Alliance du Noir Mat et du Digital : Colonne de Douche Numérique Piano Noir Mat

Équipez votre salle de bain d'une robinetterie intelligente et ultra-moderne. Son bloc mitigeur noir mat avec écran digital de température et touches piano rend chaque douche simple, sûre et agréable.

Atouts Clés :

• Affichage Digital de Température : Lisez instantanément la température exacte de l'eau en degrés Celsius (ex : 40°C) pour éviter tout risque de brûlure.

• Commandes à Touches Piano : Sélection claire et intuitive entre le pommeau pluie, la douchette multi-jets, la douchette hygiénique à flexible spirale et le bec bas.

• Grand Pommeau Pluie & Douchette Haute Pression : Buses silicone anti-calcaire offrant un jet dense et revitalisant.

• Finition Noir Mat Intégrale : Look luxueux et contemporain jusque dans les moindres détails.""",
            'specifications': {
                'Type': 'Colonne de douche numérique piano haut de gamme',
                'Affichage': 'Écran digital de température en temps réel (°C)',
                'Finition': 'Noir Mat intégral traité anti-corrosion',
                'Sorties': '4 sorties indépendantes (Pluie large, Douchette main multi-jets, Bidet ressort noir, Bec bas)',
                'Tablette': 'Dessus plat porte-savon / shampoing intégré',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['colonne-douche-numerique-piano-noir-mat-82k.webp']
    },
])

# ==============================================================================
# D. AMENAGEMENT DECO MEUBLE TV SUR-MESURE (Devis à partir de 15 000 FCFA)
# ==============================================================================
ITEMS.append({
    'data': {
        'name': "Aménagement Déco Meuble TV Mural Sur-Mesure (Marbre, Tasseaux Bois & LED • Devis & Dimensionnement dès 15 000 FCFA)",
        'sku': 'DECO-MEUBLE-TV-DEVIS-15K',
        'category_slug': 'le-salon-sejour',
        'brand_slug': 'mobilier-onizouka',
        'brand_display': 'Onizuka Déco & Agencement',
        'price': 15000,
        'sale_price': None,
        'stock': 99,
        'is_featured': True,
        'is_new': True,
        'short_description': "Service complet d'aménagement et décoration murale TV sur-mesure à Bamako (panneaux marbre, tasseaux bois acoustiques, niches vitrées et éclairage LED). Prix final sur devis après dimensionnement (frais de devis / prise de mesures à partir de 15 000 FCFA).",
        'description': """Sublimez Votre Salon avec un Mur TV d'Architecte Sur-Mesure

Onizuka Shop réalise l'aménagement complet de votre mur et meuble TV sur-mesure à Bamako, exactement selon les dimensions de votre salon et le style que vous souhaitez.

Important concernant le Tarif :

• Le montant affiché (15 000 FCFA) correspond aux frais de déplacement, prise de mesures, dimensionnement et établissement de votre devis personnalisé.

• Le prix définitif de réalisation (matériaux + fabrication + pose + éclairage LED) est établi sur devis précis juste après la prise de mesures chez vous.

Ce que nous réalisons sur-mesure :

• Habillage Mural Haut de Gamme : Panneaux effet marbre grand format, tasseaux bois verticaux (lattes acoustiques) et finitions mates ou brillantes.

• Meuble TV Suspendu ou Posé : Rangements discrets avec câbles totalement dissimulés.

• Niches Décoratives & Éclairage LED Indirect : Rubans LED chauds intégrés créant une ambiance digne des plus beaux salons modernes.

• Accompagnement de A à Z : Conseil design, choix des couleurs, fabrication soignée et installation propre par nos équipes.""",
        'specifications': {
            'Prestation': 'Aménagement & Décoration Murale Meuble TV Sur-Mesure',
            'Tarification': 'Prix final sur devis après dimensionnement (Frais de devis à partir de 15 000 FCFA)',
            'Matériaux proposés': 'Panneaux effet marbre, tasseaux bois, MDF haute densité, éclairage LED indirect',
            'Personnalisation': '100% sur-mesure selon vos dimensions, couleurs et taille de TV',
            'Zone d\'intervention': 'Bamako et environs',
            'Contact rapide': 'WhatsApp +223 92 67 37 99 pour planifier votre prise de mesures',
        }
    },
    'images': [
        'amenagement-deco-meuble-tv-marbre-tasseaux-1.webp',
        'amenagement-deco-meuble-tv-marbre-luxe-4.webp',
        'amenagement-deco-meuble-tv-niches-led-5.webp',
        'amenagement-deco-meuble-tv-salon-bleu-2.webp',
        'amenagement-deco-meuble-tv-led-bois-3.webp',
    ]
})

# ==============================================================================
# E. 3 MACHINES A LAVER SHARP TOP LOAD (10kg 385k, 12kg 435k, 14kg 495k)
# ==============================================================================
SHARP_MALS = [
    ('MAL-SHARP-TOPLOAD-10KG', 'Machine à Laver Automatique Sharp Top Load 10 Kg (Anchor Series Japan Technology • Couvercle Vitré)', 385000, '10 Kg', 'machine-laver-sharp-topload-10kg.webp'),
    ('MAL-SHARP-TOPLOAD-12KG', 'Machine à Laver Automatique Sharp Top Load 12 Kg (Anchor Series Japan Technology • Couvercle Vitré)', 435000, '12 Kg', 'machine-laver-sharp-topload-12kg.webp'),
    ('MAL-SHARP-TOPLOAD-14KG', 'Machine à Laver Automatique Sharp Top Load 14 Kg (Anchor Series Japan Technology • Couvercle Vitré)', 495000, '14 Kg', 'machine-laver-sharp-topload-14kg.webp'),
]

for sku, title, price, cap, img in SHARP_MALS:
    ITEMS.append({
        'data': {
            'name': title,
            'sku': sku,
            'category_slug': 'lave-linge-seche-linge',
            'brand_slug': 'sharp',
            'brand_display': 'Sharp',
            'price': price,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': f"Machine à laver 100% automatique Sharp Top Load {cap} (gamme Anchor Japan Technology) finition Dark Inox : chargement par le dessus, couvercle vitré à fermeture douce, programmes intelligents et lavage en profondeur.",
            'description': f"""Qualité Japonaise & Grande Capacité : Machine à Laver Automatique Sharp Top Load {cap}

Confiez tout votre linge familial à la fiabilité légendaire de Sharp Japan Technology. Cette machine à laver 100% automatique à chargement par le dessus ({cap}) de la gamme Anchor Series assure un lavage impeccable tout en préservant vos tissus.

Points Forts et Technologies Sharp :

• Capacité Généreuse {cap} : Parfaite pour laver efficacement draps, couvertures et grandes lessives familiales.

• Couvercle Vitré à Fermeture Douce (Soft Close) : Ouverture ergonomique par le dessus sans se baisser et visibilité directe sur le lavage.

• Lavage Puissant & Anti-Taches (Deep Stain Removal) : Programmes multiples (Normal, Puissant, Délicat, Lavage Rapide, Nettoyage Cuve Tub Clean).

• Finition Gris Anthracite Métallisé : Design moderne résistant aux chocs et facile à entretenir.

• Panneau Digital Intuitif & Sécurité Enfant : Utilisation simple avec verrouillage enfant (Child Lock) et redémarrage automatique.""",
            'specifications': {
                'Marque': 'Sharp (Japan Technology)',
                'Série': 'Anchor Standard Series',
                'Type': 'Machine à laver 100% automatique chargement par le dessus (Top Load)',
                'Capacité': cap,
                'Couvercle': 'Verre trempé panoramique à fermeture douce amortie',
                'Programmes': 'Normal, Powerful, Gentle, Quick Wash, Tub Clean, Child Lock',
                'Finition': 'Gris Anthracite / Dark Inox',
                'Garantie': '1 an certifié Sharp',
            }
        },
        'images': [img, 'machine-laver-sharp-topload-gamme-10-12-14kg.webp']
    })

# ==============================================================================
# F. ARMOIRE DRESSING 3 PORTES 180 000 FCFA
# ==============================================================================
ITEMS.append({
    'data': {
        'name': "Armoire Dressing 3 Portes Bois Chêne Clair avec Penderie, Étagères & Tiroir Intérieur",
        'sku': 'ARM-DRESS-3P-CHENE-180K',
        'category_slug': 'armoires-dressings',
        'brand_slug': 'mobilier-onizouka',
        'brand_display': 'Mobilier Onizouka',
        'price': 180000,
        'sale_price': None,
        'stock': 8,
        'is_featured': True,
        'is_new': True,
        'short_description': "Grande armoire de chambre 3 portes finition bois chêne clair naturel avec bandeaux décoratifs noirs : côté double porte avec grande penderie + étagère haute + tiroir intérieur, et côté 1 porte à 4 compartiments étagères.",
        'description': """Rangement Spacieux et Naturel : Armoire Dressing 3 Portes Bois Chêne Clair

Organisez facilement toute votre garde-robe avec cette belle armoire 3 portes au coloris bois chêne clair lumineux, rehaussé de bandeaux décoratifs noirs modernes.

Aménagement Intérieur Bien Pensé :

• Grand Espace Penderie (2 Portes) : Tringle solide pour suspendre robes, chemises, costumes et boubous sans les froisser, surmontée d'une grande étagère haute pour valises ou draps.

• Tiroir Intérieur Pratique : Compartiment tiroir intégré en bas de la penderie pour sous-vêtements, bijoux ou accessoires.

• Colonne Lingère (3ème Porte) : 4 larges niches superposées idéales pour vêtements pliés, serviettes et chaussures.

• Structure Robuste & Poignées Modernes : Charnières métalliques renforcées pour une ouverture fluide au quotidien.""",
        'specifications': {
            'Type': 'Armoire dressing de chambre 3 portes battantes',
            'Aménagement': '1 grande penderie avec tringle + 1 étagère haute + 1 tiroir intérieur + 4 niches étagères',
            'Finition': 'Bois chêne clair naturel avec inserts noirs design',
            'Usage': 'Chambre adulte, chambre enfant, dressing',
            'Garantie': '1 an Onizouka Shop',
        }
    },
    'images': [
        'armoire-dressing-3-portes-chene-clair-fermee.webp',
        'armoire-dressing-3-portes-chene-clair-ouverte.webp',
    ]
})


def main():
    print(f"=== DÉBUT IMPORT LOT 34 ({len(ITEMS)} PRODUITS) ===")
    for item in ITEMS:
        d = dict(item['data'])
        brand_slug = d.pop('brand_slug')
        brand_display = d.pop('brand_display', brand_slug.replace('-', ' ').title())
        brand, _ = Brand.objects.get_or_create(
            slug=brand_slug,
            defaults={'name': brand_display}
        )
        cat_slug = d.pop('category_slug')
        cat = Category.objects.filter(slug=cat_slug).first()
        if not cat:
            cat = Category.objects.filter(slug__icontains=cat_slug.split('-')[0]).first()
        if not cat:
            cat = Category.objects.first()

        prod = Product.objects.filter(sku=d['sku']).first()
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

        for idx, img_name in enumerate(item['images']):
            rel_path = f"products/{img_name}"
            if not ProductImage.objects.filter(product=prod, image=rel_path).exists():
                ProductImage.objects.create(
                    product=prod,
                    image=rel_path,
                    is_primary=(idx == 0),
                    order=idx,
                    alt_text=f"{prod.name} vue {idx + 1}"
                )

    print(f"\n=== LOT 34 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")


if __name__ == '__main__':
    main()
