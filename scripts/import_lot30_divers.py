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
    # 1. Plaque à gaz 4 feux Oscar sur pieds (67 500 FCFA)
    {
        'data': {
            'name': "Plaque à Gaz 4 Feux Oscar sur Pieds OSC-6074BHJ (Avec 2 Étagères de Rangement & Crédence)",
            'sku': 'PLAQUE-OSCAR-4F-OSC6074BHJ',
            'category_slug': 'cuisinieres-cuisson',
            'brand_slug': 'oscar',
            'price': 67500,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Plaque de cuisson à gaz 4 feux Oscar Deluxe OSC-6074BHJ montée sur support métallique robuste à 2 étagères : allumage sécurisé, flamme performante et corps épais.",
            'description': """<h3>Praticité et Robustesse : Plaque à Gaz 4 Feux sur Pieds Oscar OSC-6074BHJ</h3>
<p>La cuisinière sur pieds <strong>Oscar Deluxe Gas Stove OSC-6074BHJ</strong> combine une table de cuisson 4 brûleurs haute efficacité avec un support métallique stable doté de deux grandes étagères de rangement.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>4 Brûleurs Haute Performance (Efficient Flame) :</strong> Cuisson rapide et économique pour préparer plusieurs plats simultanément.</li>
    <li><strong>Allumage Sécurisé (Safety Ignition) :</strong> Commandes ergonomiques en façade pour un réglage précis de la flamme.</li>
    <li><strong>Structure Épaisse et Stable (Thick Body) :</strong> Châssis renforcé avec 2 étagères inférieures idéales pour ranger marmites, casseroles et ustensiles.</li>
    <li><strong>Crédence Arrière Anti-Éclaboussures :</strong> Protège efficacement le mur derrière votre zone de cuisson.</li>
</ul>""",
            'specifications': {
                'Marque': 'Oscar',
                'Modèle': 'OSC-6074BHJ (Deluxe Gas Stove Series)',
                'Nombre de feux': '4 brûleurs à gaz',
                'Structure': 'Sur pieds métalliques avec 2 étagères de rangement',
                'Sécurité': 'Safety Ignition / Corps épais renforcé',
                'Alimentation': 'Gaz butane / propane',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['plaque-gaz-4feux-oscar-sur-pieds-osc-6074bhj.webp'],
        'video': None,
    },
    # 2. Congélateur vitrine Hisense 201 Litres (232 500 FCFA)
    {
        'data': {
            'name': "Congélateur Vitrine Coulissante Hisense 201 Litres (Spécial Glaces, Boissons & Commerces)",
            'sku': 'CONG-VIT-HISENSE-201L',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'hisense',
            'price': 232500,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Congélateur vitrine horizontal Hisense 201L à portes vitrées coulissantes : visibilité maximale des produits, congélation rapide et thermostat réglable en façade.",
            'description': """<h3>Boostez Vos Ventes : Congélateur Vitrine Hisense 201 Litres</h3>
<p>Idéal pour les alimentations, pâtisseries, glaciers et boutiques à Bamako, le <strong>congélateur vitrine Hisense 201L</strong> met en valeur vos glaces, yaourts glacés et produits surgelés tout en garantissant un froid intense et constant.</p>
<h4>Avantages Clés :</h4>
<ul>
    <li><strong>Portes Vitrées Coulissantes :</strong> Accès facile et visibilité claire du contenu sans déperdition inutile de froid.</li>
    <li><strong>Capacité Optimale 201 Litres :</strong> Format compact à grand volume utile, facile à installer dans tout espace commercial.</li>
    <li><strong>Thermostat Externe Facile d'Accès :</strong> Contrôle précis de la température directement en façade.</li>
    <li><strong>Tropicalisé Haute Résistance :</strong> Compresseur robuste conçu pour tourner efficacement même sous forte chaleur.</li>
</ul>""",
            'specifications': {
                'Marque': 'Hisense',
                'Type': 'Congélateur vitrine horizontal (glacier / commerce)',
                'Capacité': '201 Litres',
                'Ouverture': 'Double vitre coulissante transparente',
                'Contrôle': 'Thermostat réglable en façade',
                'Classe climatique': 'Tropicalisé haute performance',
                'Garantie': '1 an certifié Hisense',
            }
        },
        'images': ['congelateur-vitrine-hisense-201l.webp'],
        'video': None,
    },
    # 3. Réfrigérateur Ocean 225 Litres (255 000 FCFA)
    {
        'data': {
            'name': "Réfrigérateur Double Porte Ocean BCD-225 225 Litres Finition Marbre Gris (Congélateur Haut 52L, Classe A)",
            'sku': 'REF-OCEAN-BCD225-225L',
            'category_slug': 'refrigerateurs-combines',
            'brand_slug': 'ocean',
            'price': 255000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Réfrigérateur 2 portes Ocean BCD-225 225L au design exclusif effet marbre gris : 173L réfrigérateur + 52L congélateur, Classe énergétique A et fonctionnement silencieux 42 dB.",
            'description': """<h3>Design Effet Marbre Unique : Réfrigérateur Ocean 225 Litres BCD-225</h3>
<p>Démarquez votre cuisine avec le réfrigérateur 2 portes <strong>Ocean BCD-225</strong> et son revêtement exclusif <strong>effet marbre gris</strong> élégant, anti-traces et facile à entretenir.</p>
<h4>Caractéristiques Principales :</h4>
<ul>
    <li><strong>Volume Total 225 Litres :</strong> Espace réfrigérateur spacieux de 173L avec clayettes métalliques et grand bac à légumes + congélateur haut de 52L.</li>
    <li><strong>Économique Classe A :</strong> Consommation maîtrisée de seulement 292 kWh/an pour alléger vos factures d'électricité.</li>
    <li><strong>Ultra Silencieux (42 dB) :</strong> Discret dans une cuisine ouverte ou un studio.</li>
    <li><strong>Rangement Pratique :</strong> Multiples balconnets de porte transparents pour bouteilles, jus et condiments.</li>
</ul>""",
            'specifications': {
                'Marque': 'Ocean',
                'Modèle': 'BCD-225',
                'Capacité totale': '225 Litres (173L Réfrigérateur + 52L Congélateur)',
                'Classe énergétique': 'Classe A (292 kWh/an)',
                'Niveau sonore': '42 dB (silencieux)',
                'Finition': 'Effet marbre gris veiné exclusif',
                'Type': 'Réfrigérateur 2 portes (congélateur supérieur)',
                'Garantie': '1 an certifié Ocean',
            }
        },
        'images': [
            'refrigerateur-ocean-225l-marbre-gris-ferme.webp',
            'refrigerateur-ocean-225l-marbre-gris-ouvert.webp',
        ],
        'video': None,
    },
    # 4. Machine à laver semi-automatique Hisense 13.5 Kg (215 000 FCFA)
    {
        'data': {
            'name': "Machine à Laver Semi-Automatique Hisense 13.5 Kg WSRB143W (Double Bac Lavage & Essorage Air Dry)",
            'sku': 'MAL-HISENSE-135KG-WSRB143W',
            'category_slug': 'lave-linge-seche-linge',
            'brand_slug': 'hisense',
            'price': 215000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Lave-linge semi-automatique grande capacité Hisense 13.5 Kg WSRB143W : double cuve lavage puissant + essorage rapide Air Dry, idéal pour grandes familles.",
            'description': """<h3>Grande Capacité Familiale : Machine à Laver Semi-Automatique Hisense 13.5 Kg</h3>
<p>Lavez facilement vos couettes, draps et grandes lessives familiales avec la machine à laver double bac <strong>Hisense WSRB143W 13.5 Kg</strong>. Robuste, économique en eau et en électricité, elle offre une efficacité redoutable.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Capacité XXL 13.5 Kg :</strong> Traite de gros volumes de linge en une seule tournée.</li>
    <li><strong>Système Double Bac Indépendant :</strong> Lavez dans la cuve principale pendant que vous essorez simultanément dans le tambour d'essorage.</li>
    <li><strong>Technologie Air Dry :</strong> Essorage haute vitesse avec circulation d'air pour un linge presque sec dès la sortie.</li>
    <li><strong>Couvercles Transparents Bleus & Châssis Anti-Rouille :</strong> Carrosserie plastique haute densité qui ne rouille jamais.</li>
</ul>""",
            'specifications': {
                'Marque': 'Hisense',
                'Modèle': 'WSRB143W',
                'Type': 'Semi-automatique double bac (Twin Tub)',
                'Capacité de lavage': '13.5 Kg',
                'Essorage': 'Système Air Dry haute vitesse',
                'Commandes': '4 sélecteurs rotatifs robustes (temps lavage, mode, vidange, essorage)',
                'Carrosserie': 'Plastique renforcé anti-corrosion blanc & bleu',
                'Garantie': '1 an certifié Hisense',
            }
        },
        'images': ['machine-laver-semi-auto-hisense-13-5kg-wsrb143w.webp'],
        'video': None,
    },
    # 5. Machine à laver automatique frontale Kaysun 8 Kg (245 000 FCFA)
    {
        'data': {
            'name': "Machine à Laver Automatique Frontale Kaysun 8 Kg KGX208-AF26 (Classe A+, Hublot Frontal & Écran Digital)",
            'sku': 'MAL-KAYSUN-8KG-KGX208',
            'category_slug': 'lave-linge-seche-linge',
            'brand_slug': 'kaysun',
            'price': 245000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Lave-linge automatique frontal Kaysun 8 Kg KGX208-AF26 gris anthracite : Classe énergétique A+, tambour inox, départ différé, lavage rapide et nettoyage tambour.",
            'description': """<h3>Performance Automatique & Élégance : Lave-Linge Kaysun 8 Kg</h3>
<p>Simplifiez votre quotidien avec la machine à laver 100% automatique <strong>Kaysun KGX208-AF26 8 Kg</strong>. Son design moderne gris anthracite métallisé et ses programmes intelligents prennent soin de tous vos textiles.</p>
<h4>Programmes & Avantages :</h4>
<ul>
    <li><strong>Capacité 8 Kg :</strong> Parfaite pour les foyers de 3 à 6 personnes.</li>
    <li><strong>Multi-Programmes Spécialisés :</strong> Mix, Lavage Rapide, Intensif, Bébé (Baby Care), Laine, Sport, Délicat, Nettoyage Tambour (Drum Clean).</li>
    <li><strong>Économique Classe A+ :</strong> Faible consommation énergétique (193 kWh/an) et gestion optimisée de l'eau.</li>
    <li><strong>Panneau Digital Complet :</strong> Réglage précis de la température, vitesse d'essorage, rinçage supplémentaire et départ différé (Delay).</li>
</ul>""",
            'specifications': {
                'Marque': 'Kaysun',
                'Modèle': 'KGX208-AF26',
                'Type': 'Machine à laver automatique à chargement frontal',
                'Capacité': '8 Kg',
                'Classe énergétique': 'A+ (193 kWh/an)',
                'Tambour': 'Acier inoxydable haute résistance',
                'Affichage': 'Écran LED digital + sélecteur de programmes rotatif',
                'Finition': 'Gris anthracite métallisé (Dark Inox)',
                'Garantie': '1 an certifié Kaysun',
            }
        },
        'images': ['machine-laver-auto-kaysun-8kg-kgx208.webp'],
        'video': None,
    },
    # 6. Téléviseur TCL QLED TV 55 pouces (265 000 FCFA)
    {
        'data': {
            'name': "Téléviseur Smart TV TCL 55 Pouces QLED 4K UHD Google TV (Hey Google, Couleurs Quantum Dot & Design Sans Bord)",
            'sku': 'TV-TCL-55P-QLED-GTV',
            'category_slug': 'smart-tv-grands-ecrans',
            'brand_slug': 'tcl',
            'price': 265000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Smart TV TCL 55 pouces QLED 4K UHD sous Google TV : couleurs éclatantes Quantum Dot, assistant vocal Hey Google, Netflix, YouTube, Prime Video et design métallique sans bord.",
            'description': """<h3>Expérience Cinéma 4K Quantum Dot : TCL 55 Pouces QLED Google TV</h3>
<p>Transformez votre salon en véritable salle de cinéma avec le téléviseur <strong>TCL 55" QLED TV</strong>. Partenaire Olympique Mondial, TCL offre une qualité d'image exceptionnelle grâce à la technologie Quantum Dot et à la fluidité de Google TV.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Technologie QLED 4K UHD :</strong> Plus d'un milliard de nuances de couleurs lumineuses, contrastes profonds et détails saisissants.</li>
    <li><strong>Google TV Intégré :</strong> Accédez directement à Netflix, YouTube, Disney+, Prime Video, Canal+ et des milliers d'applications sur le Play Store.</li>
    <li><strong>Commande Vocale Hey Google :</strong> Recherchez vos films et contrôlez votre TV simplement à la voix.</li>
    <li><strong>Connectivité Complète :</strong> Wi-Fi, Bluetooth, ports HDMI, USB et Chromecast / partage d'écran intégré.</li>
</ul>""",
            'specifications': {
                'Marque': 'TCL (Worldwide Olympic Partner)',
                'Taille d\'écran': '55 Pouces (139 cm)',
                'Technologie d\'affichage': 'QLED (Quantum Dot LED) 4K Ultra HD',
                'Système Smart TV': 'Google TV officiel avec Google Assistant (Hey Google)',
                'Applications': 'YouTube, Netflix, Prime Video, Play Store, Chromecast intégré',
                'Connectique': 'HDMI, USB, Wi-Fi, Bluetooth, Ethernet',
                'Garantie': '1 an certifié TCL',
            }
        },
        'images': ['tv-tcl-55-pouces-qled-google-tv.webp'],
        'video': None,
    },
    # 7. Humidificateur rechargeable NS 20L (100 000 FCFA)
    {
        'data': {
            'name': "Humidificateur & Refroidisseur d'Air Rechargeable NS 20 Litres (Autonomie Batterie, Panneau Tactile & Roulettes)",
            'sku': 'RAF-NS-20L-RECH',
            'category_slug': 'ventilateurs',
            'brand_slug': 'ns',
            'price': 100000,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Humidificateur refroidisseur d'air rechargeable NS 20L : continue de rafraîchir même en cas de coupure d'électricité, jauge d'eau en façade et 4 roulettes mobiles.",
            'description': """<h3>Fraîcheur Continue Sans Coupure : Humidificateur Rechargeable NS 20 Litres</h3>
<p>Compact, puissant et doté d'une batterie rechargeable intégrée, l'humidificateur refroidisseur <strong>NS 20L</strong> assure un air frais et agréable dans votre chambre ou bureau, même lors des délestages.</p>
<h4>Avantages :</h4>
<ul>
    <li><strong>Fonctionnement Rechargeable :</strong> Batterie interne prenant le relais en cas de coupure de courant.</li>
    <li><strong>Réservoir 20 Litres avec Jauge Visible :</strong> Contrôlez facilement le niveau d'eau d'un seul coup d'œil.</li>
    <li><strong>Panneau de Contrôle Moderne :</strong> Boutons On/Off, Vitesse, Oscillation (Swing), Refroidissement (Cooling) et Minuterie (Timer).</li>
    <li><strong>Déplacement Facile :</strong> Monté sur 4 roulettes pivotantes robustes.</li>
</ul>""",
            'specifications': {
                'Marque': 'NS',
                'Type': 'Humidificateur et refroidisseur d\'air rechargeable',
                'Capacité du réservoir': '20 Litres',
                'Alimentation': 'Secteur 220V + Batterie rechargeable intégrée',
                'Fonctions': '3 vitesses, oscillation automatique, refroidissement par eau, minuterie',
                'Mobilité': '4 roulettes pivotantes',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['humidificateur-rechargeable-ns-20l.webp'],
        'video': None,
    },
    # 8. Humidificateur rechargeable NS 45L (169 000 FCFA)
    {
        'data': {
            'name': "Humidificateur & Refroidisseur d'Air Rechargeable NS 45 Litres NS-5800GSR (Écran Digital & Grande Autonomie)",
            'sku': 'RAF-NS-45L-NS5800GSR',
            'category_slug': 'ventilateurs',
            'brand_slug': 'ns',
            'price': 169000,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'short_description': "Grand refroidisseur humidificateur rechargeable NS 45 Litres NS-5800GSR : très gros débit d'air, panneau digital LED, réservoir XXL 45L et fonctionnement sur batterie.",
            'description': """<h3>Puissance Maximale & Autonomie XXL : Humidificateur Rechargeable NS 45L</h3>
<p>Conçu pour rafraîchir efficacement les grands salons, terrasses, magasins et bureaux à Bamako, le <strong>NS-5800GSR 45 Litres Rechargeable</strong> allie puissance de soufflerie et indépendance électrique.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Réservoir Géant 45 Litres :</strong> De très longues heures de fraîcheur sans avoir besoin de rajouter de l'eau.</li>
    <li><strong>Batterie Rechargeable Haute Capacité :</strong> Restez au frais jour et nuit même pendant les coupures EDM.</li>
    <li><strong>Affichage Digital LED :</strong> Contrôle moderne et précis des vitesses, de l'oscillation et de la minuterie.</li>
    <li><strong>Large Grille à Haute Ventilation :</strong> Diffusion puissante et homogène de l'air rafraîchi dans toute la pièce.</li>
</ul>""",
            'specifications': {
                'Marque': 'NS',
                'Modèle': 'NS-5800GSR',
                'Type': 'Humidificateur refroidisseur d\'air rechargeable grand format',
                'Capacité du réservoir': '45 Litres',
                'Affichage': 'Panneau digital LED en façade',
                'Alimentation': 'Secteur 220V + Batterie rechargeable',
                'Mobilité': 'Roulettes renforcées multidirectionnelles',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['humidificateur-rechargeable-ns-45l-ns5800gsr.webp'],
        'video': None,
    },
    # 9. Console de salon avec miroir (285 000 FCFA + VIDÉO + 2 PHOTOS)
    {
        'data': {
            'name': "Console Buffet de Salon Design avec Grand Miroir Cadre Or, Vitrine Centrale & Plateau Marbre (Motif Arcs Rainurés)",
            'sku': 'CONS-SALON-MIROIR-ARCS-285K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 285000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble buffet console de salon haut de gamme avec grand miroir rectangulaire bordure dorée, plateau effet marbre blanc, portes latérales sculptées en arcs et vitrine centrale 2 portes.",
            'description': """<h3>Sublimez Votre Salon : Console Buffet avec Grand Miroir & Vitrine Centrale</h3>
<p>Cet ensemble <strong>console buffet de salon avec grand miroir assorti</strong> transforme instantanément votre séjour ou entrée en un espace luxueux et lumineux. Découvrez tous ses détails en photo studio, en photo réelle et en vidéo !</p>
<h4>Caractéristiques d'Exception :</h4>
<ul>
    <li><strong>Plateau Effet Marbre Blanc Veiné :</strong> Surface brillante élégante, résistante et facile à nettoyer.</li>
    <li><strong>Vitrine Centrale 2 Portes Vitrées :</strong> Espace d'exposition chic pour vos verres en cristal, bouteilles ou objets décoratifs.</li>
    <li><strong>Portes Latérales Sculptées en Arcs :</strong> Finition géométrique raffinée avec poignées carrées dorées et liserés or.</li>
    <li><strong>Grand Miroir Rectangulaire Assorti :</strong> Cadre bicolore blanc/crème et doré qui agrandit visuellement votre pièce.</li>
    <li><strong>Pieds Design Dorés :</strong> Piètement conique métallique doré assurant stabilité et élégance.</li>
</ul>""",
            'specifications': {
                'Type': 'Console buffet de salon avec grand miroir mural assorti',
                'Plateau': 'Effet marbre blanc veiné haute brillance',
                'Rangements': '2 grands placards latéraux + vitrine centrale double porte vitrée',
                'Miroir': 'Grand miroir rectangulaire à cadre bordure dorée inclus',
                'Finitions': 'Motifs arcs rainurés, poignées et pieds dorés',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'console-salon-miroir-arcs-vitrine-studio.webp',
            'console-salon-miroir-arcs-vitrine-reel.webp',
        ],
        'video': 'products/videos/console-salon-miroir-arcs-vitrine.mp4',
    },
    # 10. Console de salon rangement élégance Gris Cannelé (325 000 FCFA + VIDÉO)
    {
        'data': {
            'name': "Console Buffet de Salon Rangement Élégance Gris Cannelé Bords Arrondis (2 Tiroirs, Vitrine & Miroir Asymétrique)",
            'sku': 'CONS-RANG-ELEGANCE-GRIS-325K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 325000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console de salon haut de gamme avec rangement Élégance coloris Gris Taupe cannelé : bords arrondis, plateau marbre blanc, 2 tiroirs + vitrine centrale + 2 placards et miroir design asymétrique.",
            'description': """<h3>Prestige & Grands Rangements : Console de Salon Élégance Gris Cannelé</h3>
<p>Un véritable chef-d'œuvre de mobilier contemporain ! Cette <strong>console de salon avec rangement Élégance</strong> séduit par ses courbes arrondies cannelées, ses finitions dorées miroir et son grand miroir mural asymétrique assorti.</p>
<h4>Détails & Finitions Luxe :</h4>
<ul>
    <li><strong>Rangement Complet Multi-Zones :</strong> 2 tiroirs supérieurs pratiques, 1 vitrine centrale fumée double porte et 2 placards latéraux spacieux.</li>
    <li><strong>Design Bords Arrondis Cannelés :</strong> Flancs arrondis à rainures verticales fines qui apportent douceur et modernité.</li>
    <li><strong>Poignées Demi-Lune & Structure Dorée :</strong> Détails en métal doré brossé ultra-chic sur chaque porte et tiroir.</li>
    <li><strong>Plateau Marbre Blanc & Miroir Asymétrique :</strong> Ensemble complet livré avec son miroir mural design à bandeau central cannelé assorti.</li>
</ul>""",
            'specifications': {
                'Type': 'Console de salon grand rangement avec miroir mural design',
                'Coloris': 'Gris taupe cannelé & finitions Or',
                'Plateau': 'Marbre blanc veiné aux bords arrondis',
                'Rangements': '2 tiroirs + 2 portes vitrées centrales + 2 placards latéraux',
                'Miroir inclus': 'Miroir mural asymétrique avec bandeau cannelé assorti',
                'Piètement': 'Structure fine en métal doré',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['console-rangement-elegance-cannele-gris.webp'],
        'video': 'products/videos/console-rangement-elegance-cannele-gris.mp4',
    },
    # 11. Console de salon rangement élégance Blanc Crème Cannelé (325 000 FCFA)
    {
        'data': {
            'name': "Console Buffet de Salon Rangement Élégance Blanc Crème Cannelé Bords Arrondis (2 Tiroirs, Vitrine & Miroir Asymétrique)",
            'sku': 'CONS-RANG-ELEGANCE-BLANC-325K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 325000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console de salon haut de gamme avec rangement Élégance coloris Blanc Crème & Or : bords arrondis cannelés, plateau marbre blanc, 2 tiroirs, vitrine centrale et miroir design assorti.",
            'description': """<h3>Clarté & Raffinement : Console de Salon Élégance Blanc Crème & Or</h3>
<p>Illuminez votre salon ou hall d'entrée avec cette superbe <strong>console buffet de rangement Élégance en finition Blanc Crème cannelé et Or</strong>, livrée avec son miroir mural asymétrique coordonné.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Rangement Généreux & Organisé :</strong> 2 tiroirs hauts, 2 portes vitrées centrales et 2 grands compartiments latéraux fermés.</li>
    <li><strong>Finition Blanc Crème Cannelé :</strong> Lignes verticales élégantes soulignées par des baguettes et poignées demi-lune dorées.</li>
    <li><strong>Plateau Marbre Blanc Arrondi :</strong> Sécurisé sans angles vifs et extrêmement facile à entretenir.</li>
    <li><strong>Miroir Design Coordonné Inclus :</strong> Grand miroir mural de forme organique avec bandeau blanc cannelé assorti au meuble.</li>
</ul>""",
            'specifications': {
                'Type': 'Console de salon grand rangement avec miroir mural design',
                'Coloris': 'Blanc crème cannelé & finitions Or',
                'Plateau': 'Marbre blanc veiné aux bords arrondis',
                'Rangements': '2 tiroirs + 2 portes vitrées centrales + 2 placards latéraux',
                'Miroir inclus': 'Miroir mural asymétrique à bandeau blanc cannelé',
                'Piètement': 'Pieds élancés en métal doré',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['console-rangement-elegance-cannele-blanc.webp'],
        'video': None,
    },
    # 12. Console de salon 280k - Modèle A: Pied Vague Or & Argent Martelé + Miroir Perles (280 000 FCFA + VIDÉO)
    {
        'data': {
            'name': "Console de Salon Luxe Plateau Marbre & Pied Vague Or / Argent Martelé avec Miroir Rond Perles",
            'sku': 'CONS-LUXE-VAGUE-OR-ARG-280K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 280000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console d'entrée et de salon haut de gamme : plateau marbre blanc veiné cerclé d'or, pied central sculptural bicolore Or brillant & Argent martelé, accompagnée de son miroir rond à perles métalliques.",
            'description': """<h3>Un Bijou Architectural pour Votre Entrée : Console Pied Vague Or & Argent</h3>
<p>Faites sensation dès l'entrée de votre maison avec cette <strong>console de salon au design sculptural bicolore Or & Argent martelé</strong>, livrée avec son spectaculaire miroir rond serti de sphères métalliques.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Pied Central Sculptural Bicolore :</strong> Alliance magistrale entre acier inoxydable doré miroir et métal argenté à effet martelé en vague.</li>
    <li><strong>Plateau Marbre Blanc Veiné :</strong> Bordure métallique dorée luxueuse pour poser vos vases, cadres et objets d'art.</li>
    <li><strong>Miroir Rond Perles Inclus :</strong> Grand miroir circulaire entouré de boules métalliques brillantes (finition chrome argent ou or).</li>
    <li><strong>Base Massive Ultra-Stable :</strong> Socle rectangulaire en acier doré miroir assurant une stabilité irréprochable.</li>
</ul>""",
            'specifications': {
                'Type': 'Console de salon / entrée design avec miroir mural rond',
                'Plateau': 'Marbre blanc veiné gris avec encadrement doré',
                'Piètement': 'Pied central sculptural vague Or miroir & Argent martelé',
                'Miroir inclus': 'Grand miroir rond cadre perles/boules métalliques',
                'Matériaux': 'Acier inoxydable doré/argenté & plateau marbre',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['console-salon-pied-vague-or-argent-miroir-perles.webp'],
        'video': 'products/videos/console-salon-pied-vague-or-argent.mp4',
    },
    # 13. Console de salon 280k - Modèle B: Double Anneau Concentrique Or + Miroir Perles Dorées (280 000 FCFA)
    {
        'data': {
            'name': "Console de Salon Luxe Plateau Marbre & Pied Double Anneau Doré avec Miroir Rond Perles Or",
            'sku': 'CONS-LUXE-ANNEAU-OR-280K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 280000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console design prestigieuse avec plateau marbre blanc veiné, pied sculptural à double anneau concentrique en acier doré avec sphère centrale, et grand miroir rond à perles dorées.",
            'description': """<h3>Luxe Absolu en Or Miroir : Console Double Anneau & Miroir Perles Dorées</h3>
<p>Cette <strong>console de salon en acier inoxydable doré</strong> séduit par son piètement géométrique à anneaux concentriques renfermant une sphère dorée, sublimé par un somptueux miroir rond cerclé de boules d'or.</p>
<h4>Atouts Design :</h4>
<ul>
    <li><strong>Pied Double Anneau Concentrique :</strong> Structure métallique dorée miroir d'une grande modernité avec boule centrale décorative.</li>
    <li><strong>Miroir Rond Boules Dorées Inclus :</strong> Un miroir bijou qui capte la lumière et illumine tout le mur de votre salon.</li>
    <li><strong>Plateau Marbre Blanc Cerclé Or :</strong> Surface noble, brillante et résistante aux rayures.</li>
</ul>""",
            'specifications': {
                'Type': 'Console de salon / entrée design avec miroir rond doré',
                'Plateau': 'Marbre blanc veiné avec ceinture dorée',
                'Piètement': 'Double cercle concentrique en acier inoxydable doré + sphère',
                'Miroir inclus': 'Grand miroir rond à cadre boules/perles dorées',
                'Finition': 'Or miroir brillant haute résistance',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['console-salon-double-anneau-or-miroir-perles-or.webp'],
        'video': None,
    },
    # 14. Console de salon 280k - Modèle C: Double Ovale Doré + Miroir Bicolore Or/Argent (280 000 FCFA + VIDÉO)
    {
        'data': {
            'name': "Console de Salon Design Pied Double Ovale Doré & Plateau Marbre avec Miroir Rond Bicolore Or/Argent",
            'sku': 'CONS-LUXE-OVALE-OR-280K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 280000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console de salon contemporaine à plateau marbre aux coins arrondis, pied double ovale en acier doré et miroir rond artistique bicolore Or & Argent en diagonale.",
            'description': """<h3>Art Contemporain dans Votre Salon : Console Double Ovale & Miroir Bicolore</h3>
<p>Un ensemble résolument moderne combinant une <strong>console au pied double ovale doré</strong> et un <strong>miroir mural rond bicolore</strong> à découpe diagonale or et argent d'un chic incomparable.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Miroir Artistique Bicolore :</strong> Double disque décalé associant miroir classique et miroir teinté or.</li>
    <li><strong>Plateau Marbre aux Coins Doux :</strong> Plateau marbré blanc et gris à bordure dorée arrondie.</li>
    <li><strong>Piètement Double Ovale Or :</strong> Structure croisée en acier inoxydable doré brillant reposant sur un socle miroir stable.</li>
</ul>""",
            'specifications': {
                'Type': 'Console de salon contemporaine avec miroir artistique',
                'Plateau': 'Marbre blanc veiné gris aux coins arrondis',
                'Piètement': 'Double ovale en acier inoxydable doré brillant',
                'Miroir inclus': 'Miroir rond design bicolore (verre clair & miroir doré)',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['console-salon-double-ovale-or-miroir-bicolore.webp'],
        'video': 'products/videos/console-salon-double-ovale-or.mp4',
    },
    # 15. Console de salon 280k - Modèle D: Anneaux Entrelacés Dorés + Miroir Soleil (280 000 FCFA)
    {
        'data': {
            'name': "Console de Salon Royale Pied Anneaux Entrelacés Dorés & Plateau Marbre avec Miroir Soleil Or",
            'sku': 'CONS-LUXE-SOLEIL-OR-280K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizouka',
            'price': 280000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console d'entrée majestueuse : plateau marbre blanc rectangulaire, pied sculptural en anneaux dorés entrelacés et grand miroir Soleil doré à pétales métalliques.",
            'description': """<h3>Rayonnez d'Élégance : Console Anneaux Entrelacés & Miroir Soleil Doré</h3>
<p>Offrez un cachet royal à votre intérieur avec cette <strong>console de salon en acier doré et marbre blanc</strong>, couronnée de son iconique <strong>miroir Soleil doré</strong> aux rayons sculptés.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Miroir Soleil Doré Inclus :</strong> Cadre circulaire orné de boucles métalliques dorées évoquant les rayons du soleil.</li>
    <li><strong>Pied Anneaux Entrelacés :</strong> Design aérien et sculptural en métal doré haute brillance.</li>
    <li><strong>Plateau Marbre Rectangulaire :</strong> Finition brillante résistante avec contour doré fin.</li>
</ul>""",
            'specifications': {
                'Type': 'Console de salon / entrée avec miroir Soleil doré',
                'Plateau': 'Marbre blanc veiné rectangulaire',
                'Piètement': 'Anneaux entrelacés en acier inoxydable doré',
                'Miroir inclus': 'Grand miroir rond Soleil à pétales dorés',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['console-salon-anneaux-entrelaces-miroir-soleil-or.webp'],
        'video': None,
    },
    # 16. Chaise Design Bleue Ajourée avec Coussin (32 500 FCFA + VIDÉO)
    {
        'data': {
            'name': "Chaise Fauteuil Design Contemporain Bleu Ajouré avec Coussin d'Assise Confort (Pieds Noirs)",
            'sku': 'CHAISE-DESIGN-BLEUE-32500',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'price': 32500,
            'sale_price': None,
            'stock': 24,
            'is_featured': True,
            'is_new': True,
            'short_description': "Chaise fauteuil moderne au dossier ajouré ergonomique bleu cobalt avec coussin d'assise rembourré intégré et pieds noirs robustes. Idéale pour salle à manger, bureau ou terrasse couverte.",
            'description': """<h3>Confort Moderne & Style Aéré : Chaise Fauteuil Design Bleu Ajouré</h3>
<p>Alliant légèreté visuelle, robustesse et confort d'assise, cette <strong>chaise fauteuil contemporaine bleue</strong> s'intègre aussi bien autour d'une table à manger que dans un salon, un bureau ou un espace d'accueil.</p>
<h4>Atouts :</h4>
<ul>
    <li><strong>Dossier Enveloppant Ajouré :</strong> Lignes verticales ventilées offrant un maintien lombaire parfait et un look ultra-moderne.</li>
    <li><strong>Coussin d'Assise Rembourré Intégré :</strong> Confort optimal même lors de longs repas ou séances de travail.</li>
    <li><strong>Pieds Solides Noirs :</strong> 4 pieds stables à finition noire mate résistante.</li>
</ul>""",
            'specifications': {
                'Type': 'Chaise / Fauteuil design contemporain avec accoudoirs intégrés',
                'Coloris': 'Bleu cobalt / Pieds noirs',
                'Assise': 'Coussin rembourré confortable intégré',
                'Dossier': 'Coque ajourée respirante ergonomique',
                'Usage': 'Salle à manger, salon, bureau, salle d\'attente',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'chaise-design-bleue-ajouree-coussin-1.webp',
            'chaise-design-bleue-ajouree-coussin-2.webp',
        ],
        'video': 'products/videos/chaise-design-bleue-ajouree-coussin.mp4',
    },
    # 17. Chaise Coque Design Noir Mat (32 500 FCFA + VIDÉO)
    {
        'data': {
            'name': "Chaise Fauteuil Coque Design Noir Mat Ajouré sur les Côtés (Style Moderne & Pieds Noirs)",
            'sku': 'CHAISE-DESIGN-NOIR-COQUE-32500',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'price': 32500,
            'sale_price': None,
            'stock': 24,
            'is_featured': True,
            'is_new': True,
            'short_description': "Chaise fauteuil coque ergonomique Noir Mat au design minimaliste courbé avec ouvertures latérales élégantes. Ultra résistante, facile à nettoyer et très confortable.",
            'description': """<h3>Minimalisme & Élégance : Chaise Coque Design Noir Mat</h3>
<p>Avec sa silhouette courbe enveloppante et sa finition <strong>noir mat intemporelle</strong>, cette chaise fauteuil design apporte une touche architecturale chic à votre salle à manger, bureau ou restaurant.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Coque Monobloc Ergonomique :</strong> Épouse naturellement la forme du dos avec accoudoirs incurvés et ouvertures latérales raffinées.</li>
    <li><strong>Matériau Haute Densité Facile d'Entretien :</strong> Un simple coup de chiffon humide suffit pour la garder impeccable.</li>
    <li><strong>Stabilité Optimale :</strong> Piètement noir incliné robuste offrant une excellente assise.</li>
</ul>""",
            'specifications': {
                'Type': 'Chaise fauteuil coque design moderne',
                'Coloris': 'Noir mat intégral',
                'Structure': 'Coque ergonomique haute résistance avec ouvertures latérales',
                'Usage': 'Salle à manger, bureau, restaurant, salon d\'attente',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'chaise-design-coque-noir-mat-1.webp',
            'chaise-design-coque-noir-mat-2.webp',
        ],
        'video': 'products/videos/chaise-design-coque-noir-mat.mp4',
    },
    # 18. Salle à manger 6 places Marbre Modèle 1 : Noir Veiné & Chaises Anthracite (324 000 FCFA)
    {
        'data': {
            'name': "Salle à Manger 6 Places Marbre Noir Veiné Blanc (Table Bords Dorés & 6 Chaises Anthracite Matelassées)",
            'sku': 'SAM-6P-MARBRE-NOIR-324K',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'price': 324000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble salle à manger complet 6 places : table plateau marbre noir veiné blanc à bordure crème/or et 6 chaises confortables gris anthracite matelassées losanges aux pieds embouts dorés.",
            'description': """<h3>Chic & Intemporel : Salle à Manger 6 Places Marbre Noir & Chaises Anthracite</h3>
<p>Réunissez votre famille dans un cadre prestigieux avec cette <strong>salle à manger 6 places au plateau marbre noir veiné blanc</strong>. Ses 6 chaises capitonnées gris anthracite assurent un confort exceptionnel.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Plateau Marbre Noir Veiné :</strong> Surface brillante résistante à la chaleur et aux rayures, ceinturée d'un élégant rebord crème et doré.</li>
    <li><strong>6 Chaises Matelassées Losanges :</strong> Revêtement simili-cuir haut de gamme gris anthracite, facile à nettoyer, avec dossier haut ergonomique.</li>
    <li><strong>Pieds Noirs à Embouts Dorés :</strong> Finition luxe assortie sur la table et les 6 chaises.</li>
</ul>""",
            'specifications': {
                'Type': 'Ensemble salle à manger complet (1 Table + 6 Chaises)',
                'Capacité': '6 personnes',
                'Plateau': 'Marbre noir veiné blanc aux coins arrondis & bordure or',
                'Chaises': '6 chaises rembourrées matelassées gris anthracite',
                'Piètement': 'Métal noir avec embouts dorés luxe',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['salle-a-manger-6p-marbre-noir-chaises-anthracite.webp'],
        'video': None,
    },
    # 19. Salle à manger 6 places Marbre Modèle 2 : Nuancé Gris-Beige & Chaises Crème/Taupe (324 000 FCFA)
    {
        'data': {
            'name': "Salle à Manger 6 Places Marbre Nuancé Gris-Beige (Table Bordure Or & 6 Chaises Bicolores Crème / Taupe)",
            'sku': 'SAM-6P-MARBRE-GRIS-TAUPE-324K',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'price': 324000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble salle à manger 6 places raffiné : table marbre nuancé gris-beige aux coins arrondis bordure dorée + 6 chaises enveloppantes bicolores blanc crème et taupe.",
            'description': """<h3>Douceur & Raffinement : Salle à Manger 6 Places Marbre Nuancé Gris-Beige</h3>
<p>Apportez une atmosphère douce et lumineuse à votre salle à manger avec cet <strong>ensemble 6 places au plateau marbre nuancé gris et beige</strong>, accompagné de 6 chaises bicolores crème et taupe au dossier arrondi.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Plateau Marbre Artistique Nuancé :</strong> Teintes douces gris, beige et sable avec ceinture dorée élégante.</li>
    <li><strong>6 Chaises Bicolores Enveloppantes :</strong> Intérieur blanc crème lumineux avec surpiqûres verticales et extérieur taupe chaleureux.</li>
    <li><strong>Confort & Stabilité :</strong> Assise généreuse et piètement métal noir aux embouts dorés.</li>
</ul>""",
            'specifications': {
                'Type': 'Ensemble salle à manger complet (1 Table + 6 Chaises)',
                'Capacité': '6 personnes',
                'Plateau': 'Marbre nuancé gris-beige aux coins arrondis & bordure or',
                'Chaises': '6 chaises bicolores crème / taupe à dossier arrondi',
                'Piètement': 'Métal noir avec embouts dorés luxe',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['salle-a-manger-6p-marbre-gris-beige-chaises-taupe.webp'],
        'video': None,
    },
    # 20. Salle à manger 6 places Marbre Modèle 3 : Veiné Bois Chocolat & Chaises Crème/Marron (324 000 FCFA)
    {
        'data': {
            'name': "Salle à Manger 6 Places Marbre Veiné Bois Chocolat (Table Bordure Or & 6 Chaises Bicolores Crème / Marron)",
            'sku': 'SAM-6P-MARBRE-CHOCOLAT-324K',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'price': 324000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble salle à manger 6 places chaleureux : table marbre veiné tons bois chocolat avec bordure crème/or et 6 chaises matelassées bicolores blanc crème & marron.",
            'description': """<h3>Chaleur & Prestige : Salle à Manger 6 Places Marbre Veiné Chocolat</h3>
<p>Un mariage parfait entre la noblesse du marbre et la chaleur des teintes boisées ! Cette <strong>salle à manger 6 places marbre chocolat</strong> crée une ambiance conviviale et luxueuse dans votre foyer.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Plateau Marbre Effet Bois Chocolat :</strong> Veinage horizontal raffiné à finition brillante haute résistance.</li>
    <li><strong>6 Chaises Bicolores Matelassées :</strong> Intérieur crème matelassé losanges et dos marron chocolat assorti au plateau.</li>
    <li><strong>Finition Soignée :</strong> Bordure de table double liseré doré et pieds noirs à embouts or.</li>
</ul>""",
            'specifications': {
                'Type': 'Ensemble salle à manger complet (1 Table + 6 Chaises)',
                'Capacité': '6 personnes',
                'Plateau': 'Marbre veiné brun chocolat aux coins arrondis & bordure or',
                'Chaises': '6 chaises bicolores matelassées crème & marron chocolat',
                'Piètement': 'Métal noir avec embouts dorés',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['salle-a-manger-6p-marbre-bois-chocolat-chaises-creme.webp'],
        'video': None,
    },
    # 21. Salle à manger 6 places Marbre Modèle 4 : Cadre Blanc & Cœur Cuivré (324 000 FCFA)
    {
        'data': {
            'name': "Salle à Manger 6 Places Marbre Cadre Blanc & Cœur Marron Cuivré (6 Chaises Bicolores Crème / Brun Matelassées)",
            'sku': 'SAM-6P-MARBRE-CADRE-CUIVRE-324K',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'price': 324000,
            'sale_price': None,
            'stock': 5,
            'is_featured': True,
            'is_new': True,
            'short_description': "Salle à manger 6 places au design encadré exclusif : table marbre bordure blanche veinée & cœur marron cuivré, livrée avec 6 chaises matelassées bicolores crème et brun.",
            'description': """<h3>Design Encadré Exclusif : Salle à Manger 6 Places Marbre Blanc & Cuivré</h3>
<p>Attirez tous les regards avec cette <strong>salle à manger 6 places au plateau marbre bicolore</strong> : un encadrement marbre blanc pur qui met en valeur un centre marbré marron cuivré spectaculaire.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Plateau Marbre Bicolore Encadré :</strong> Effet tapis de marbre central marron cuivré entouré d'un cadre marbre blanc lumineux.</li>
    <li><strong>6 Chaises Matelassées Grand Confort :</strong> Dossier ergonomique bicolore blanc crème à l'avant et brun chocolat matelassé au dos.</li>
    <li><strong>Finitions Dorées Haut de Gamme :</strong> Ceinture de table dorée et embouts de pieds or brillant.</li>
</ul>""",
            'specifications': {
                'Type': 'Ensemble salle à manger complet (1 Table + 6 Chaises)',
                'Capacité': '6 personnes',
                'Plateau': 'Marbre encadré blanc & cœur marron cuivré, bordure dorée',
                'Chaises': '6 chaises bicolores matelassées crème & brun',
                'Piètement': 'Métal noir avec embouts dorés luxe',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['salle-a-manger-6p-marbre-cadre-blanc-cuivre-chaises-brun.webp'],
        'video': None,
    },
    # 22. Armoire de bureau 3 portes (185 000 FCFA)
    {
        'data': {
            'name': "Armoire Bibliothèque de Bureau 3 Portes Vitrées & Placards Bas (Finition Bois Noyer, Cadres Blancs & Poignées Or)",
            'sku': 'ARM-BUR-3P-VITREE-185K',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'mobilier-onizouka',
            'price': 185000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Grande armoire bibliothèque de bureau 3 portes finition bois noyer moderne : partie haute vitrée encadrée blanc pour classeurs et livres, partie basse fermée 3 portes avec poignées dorées.",
            'description': """<h3>Organisation & Prestige Professionnel : Armoire de Bureau 3 Portes Vitrées</h3>
<p>Équipez votre bureau de direction, cabinet ou salle de réunion avec cette magnifique <strong>armoire bibliothèque 3 portes</strong> alliant grande capacité d'archivage et esthétique contemporaine.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Double Espace de Rangement :</strong> 3 grandes portes vitrées en partie haute (3 niveaux d'étagères) pour exposer vos ouvrages, trophées et classeurs + 3 portes pleines en bas pour vos archives confidentielles.</li>
    <li><strong>Finition Moderne Noyer & Blanc :</strong> Bois chaleureux sublimé par des encadrements blancs épurés et de longues poignées métalliques dorées.</li>
    <li><strong>Structure Robuste :</strong> Panneaux haute densité conçus pour supporter le poids de nombreux dossiers et livres sans fléchir.</li>
</ul>""",
            'specifications': {
                'Type': 'Armoire bibliothèque de bureau 3 portes',
                'Partie haute': '3 portes vitrées à encadrement blanc (étagères intérieures)',
                'Partie basse': '3 portes pleines fermées de rangement',
                'Finition': 'Bois noyer moderne, cadres blancs & poignées dorées',
                'Usage': 'Bureau de direction, cabinet, entreprise, salon bibliothèque',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['armoire-bureau-3-portes-vitrees-bois.webp'],
        'video': None,
    },
    # 23. Armoire de bureau 2 portes (125 000 FCFA)
    {
        'data': {
            'name': "Armoire Bibliothèque de Bureau 2 Portes Vitrées & Placards Bas (Finition Bois Noyer, Cadres Blancs & Poignées Or)",
            'sku': 'ARM-BUR-2P-VITREE-125K',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'mobilier-onizouka',
            'price': 125000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Armoire bibliothèque de bureau compacte 2 portes finition bois noyer : partie haute vitrée cadre blanc avec 3 niveaux d'étagères et partie basse fermée 2 portes poignées dorées.",
            'description': """<h3>Élégance Compacte : Armoire Bibliothèque de Bureau 2 Portes Vitrées</h3>
<p>Idéale pour optimiser l'espace tout en gardant un bureau impeccable, cette <strong>armoire de bureau 2 portes vitrées</strong> combine vitrine d'exposition en hauteur et rangement discret fermé en partie basse.</p>
<h4>Avantages :</h4>
<ul>
    <li><strong>Format Compact & Fonctionnel :</strong> S'adapte facilement aux bureaux individuels, secrétariats et espaces de télétravail.</li>
    <li><strong>3 Niveaux Vitrés + Placard Bas :</strong> Protège vos livres et classeurs de la poussière tout en les gardant immédiatement visibles.</li>
    <li><strong>Esthétique Soignée :</strong> Finition bois noyer élégante, cadres blancs lumineux et poignées verticales dorées.</li>
</ul>""",
            'specifications': {
                'Type': 'Armoire bibliothèque de bureau 2 portes',
                'Partie haute': '2 portes vitrées à encadrement blanc (3 niveaux)',
                'Partie basse': '2 portes pleines fermées',
                'Finition': 'Bois noyer moderne, cadres blancs & poignées dorées',
                'Usage': 'Bureau, télétravail, secrétariat, bibliothèque',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['armoire-bureau-2-portes-vitrees-bois.webp'],
        'video': None,
    },
    # 24. Chaise de bureau 52 500 FCFA
    {
        'data': {
            'name': "Chaise de Bureau Ergonomique Pivotante Dossier Mesh Respirant Noir (Pied Étoile Chromé & Vérin Réglable)",
            'sku': 'CHAISE-BUR-MESH-NOIR-52500',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'mobilier-onizouka',
            'price': 52500,
            'sale_price': None,
            'stock': 20,
            'is_featured': True,
            'is_new': True,
            'short_description': "Chaise de bureau ergonomique noire à dossier filet mesh respirant avec soutien lombaire, accoudoirs fixes, hauteur réglable par vérin pneumatique et pied étoile chromé à 5 roulettes.",
            'description': """<h3>Confort de Travail au Quotidien : Chaise de Bureau Ergonomique Mesh Noir</h3>
<p>Travaillez confortablement toute la journée grâce à cette <strong>chaise de bureau pivotante ergonomique</strong> dotée d'un dossier en filet mesh respirant, parfaitement adapté au climat chaud de Bamako.</p>
<h4>Points Forts :</h4>
<ul>
    <li><strong>Dossier Mesh Respirant & Soutien Lombaire :</strong> Favorise la circulation de l'air dans le dos tout en maintenant une posture saine.</li>
    <li><strong>Assise Rembourrée Haute Densité :</strong> Tissu résistant et mousse confortable pour les longues heures au bureau.</li>
    <li><strong>Réglage en Hauteur Pneumatique :</strong> Levier sous l'assise pour ajuster instantanément la hauteur à votre bureau.</li>
    <li><strong>Pied Étoile Chromé 5 Roulettes :</strong> Rotation fluide à 360° et déplacement silencieux sur carrelage ou parquet.</li>
</ul>""",
            'specifications': {
                'Type': 'Chaise de bureau opérateur ergonomique pivotante',
                'Dossier': 'Filet Mesh noir respirant avec renfort lombaire intégré',
                'Assise': 'Mousse rembourrée revêtement tissu maille noir',
                'Accoudoirs': 'Accoudoirs ergonomiques noirs',
                'Réglage': 'Hauteur ajustable par vérin à gaz',
                'Piètement': 'Base étoile 5 branches en métal chromé avec roulettes 360°',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['chaise-bureau-ergonomique-mesh-noir.webp'],
        'video': None,
    },
]

def main():
    print(f"=== DÉBUT IMPORT LOT 30 ({len(ITEMS)} PRODUITS) ===")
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

        video_rel = item.get('video')

        if prod:
            for k, v in d.items():
                setattr(prod, k, v)
            prod.brand = brand
            prod.category = cat
            prod.is_active = True
            if video_rel:
                prod.video_file = video_rel
            prod.save()
            print(f"[LOCAL MAJ] {prod.name} ({prod.price} FCFA)")
        else:
            prod = Product.objects.create(
                brand=brand,
                category=cat,
                slug=slugify(d['name'])[:100],
                is_active=True,
                video_file=video_rel if video_rel else '',
                **d
            )
            print(f"[LOCAL CRÉÉ] {prod.name} ({prod.price} FCFA)")

        if video_rel:
            print(f"  [VIDÉO LIÉE] {video_rel}")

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

    print(f"\n=== LOT 30 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")

if __name__ == '__main__':
    main()
