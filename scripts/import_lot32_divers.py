import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

ITEMS = [
    # 1. Ventilateur 26 pouces NS grande puissance (57 800 FCFA)
    {
        'data': {
            'name': "Ventilateur sur Pied Grande Puissance NS 26 Pouces NS-1856 (Industriel Spécial Grands Espaces)",
            'sku': 'VENT-NS-26P-NS1856',
            'category_slug': 'ventilateurs',
            'brand_slug': 'ns',
            'brand_display': 'NS',
            'price': 57800,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ventilateur industriel sur pied NS 26 pouces (NS-1856) très haute puissance : 3 larges pales métalliques aérodynamiques, grille renforcée et socle rond lesté pour grands espaces.",
            'description': """Ventilation Ultra-Puissante pour Grands Espaces : Ventilateur NS 26 Pouces NS-1856

Conçu pour rafraîchir rapidement et efficacement de très grands volumes, le ventilateur sur pied NS 26 pouces (modèle NS-1856) offre un souffle puissant à longue portée, idéal face aux fortes chaleurs de Bamako.

Points Forts et Caractéristiques :

• Très Grand Diamètre 26 Pouces (65 cm) : Couvre facilement les grands salons, terrasses, ateliers, restaurants, magasins, salles de réception et lieux de culte.

• 3 Larges Pales Métalliques Aérodynamiques : Débit d'air puissant et homogène avec une excellente longévité mécanique.

• Moteur Haute Puissance Endurant : Pensé pour un fonctionnement intensif et prolongé au quotidien.

• Grille de Protection Métallique Renforcée : Maillage serré solide garantissant une utilisation sécurisée.

• Pied Télescopique & Socle Rond Lesté : Hauteur réglable et base lourde offrant une stabilité maximale sans vibration.""",
            'specifications': {
                'Marque': 'NS',
                'Modèle': 'NS-1856',
                'Type': 'Ventilateur industriel / grande puissance sur pied',
                'Diamètre': '26 Pouces (~65 cm)',
                'Pales': '3 grandes pales métalliques haute performance',
                'Vitesses': '3 vitesses réglables + oscillation horizontale',
                'Base': 'Socle circulaire lourd haute stabilité',
                'Alimentation': '220V - 240V / 50Hz',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'ventilateur-industriel-ns-26-pouces-ns-1856-face.webp',
            'ventilateur-industriel-ns-26-pouces-ns-1856-boite.webp',
        ]
    },
    # 2. Salle à manger 4 places (149 000 FCFA)
    {
        'data': {
            'name': "Salle à Manger Compacte 4 Places Plateau Marbre Noir Veiné & 4 Chaises Noires Enveloppantes",
            'sku': 'SAM-4P-MARBRE-NOIR-149K',
            'category_slug': 'salle-a-manger-tables',
            'brand_slug': 'mobilier-onizouka',
            'brand_display': 'Mobilier Onizouka',
            'price': 149000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble salle à manger moderne 4 places gain de place : table carrée plateau effet marbre noir veiné gris aux coins arrondis + 4 chaises confortables noires au dossier courbé.",
            'description': """Élégance et Gain de Place : Salle à Manger 4 Places Marbre Noir

Parfaite pour les appartements, studios modernes, cuisines et petits séjours, cette salle à manger 4 places au look chic noir total associe style contemporain et grand confort d'assise.

Points Forts :

• Table Carrée Effet Marbre Noir Veiné : Plateau moderne aux coins arrondis sécurisés, résistant et facile à nettoyer au quotidien.

• 4 Chaises Enveloppantes Rembourrées : Revêtement simili-cuir noir élégant avec dossier courbé ergonomique épousant le dos.

• Format Compact Optimisé : Les 4 chaises se glissent proprement sous la table pour libérer l'espace après le repas.

• Piètement Métallique Noir Robuste : Structure solide et durable pour un usage familial quotidien.""",
            'specifications': {
                'Type': 'Ensemble salle à manger complet (1 Table + 4 Chaises)',
                'Capacité': '4 personnes',
                'Plateau': 'Effet marbre noir veiné aux coins arrondis',
                'Chaises': '4 chaises noires rembourrées à dossier enveloppant',
                'Piètement': 'Métal laqué noir mat haute stabilité',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['salle-a-manger-4p-marbre-noir-chaises-noires.webp']
    },
    # 3. Ventilateur rechargeable sur table et mural Roch RWF-912RW-B (24 000 FCFA)
    {
        'data': {
            'name': "Ventilateur Rechargeable sur Table & Mural Roch RWF-912RW-B (3 Vitesses, Silencieux & Lampe LED)",
            'sku': 'VENT-ROCH-TABLE-MUR-RWF912',
            'category_slug': 'ventilateurs',
            'brand_slug': 'roch',
            'brand_display': 'Roch',
            'price': 24000,
            'sale_price': None,
            'stock': 25,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ventilateur rechargeable polyvalent 2-en-1 Roch RWF-912RW-B (à poser sur table ou à fixer au mur) : 3 vitesses, fonctionnement silencieux, oscillation et lampe LED intégrée.",
            'description': """Fraîcheur Partout Même Sans Courant : Ventilateur Rechargeable Roch RWF-912RW-B

Compact, malin et polyvalent, le ventilateur rechargeable Roch RWF-912RW-B s'utilise aussi bien posé sur une table, un bureau ou une table de chevet que fixé au mur.

Avantages Clés :

• Double Installation Table & Mural : S'adapte instantanément à votre chambre, bureau ou commerce.

• Batterie Rechargeable Intégrée : Continue de ventiler efficacement pendant les coupures d'électricité.

• Lampe LED de Secours Intégrée : Éclaire votre pièce d'une simple pression sur le bouton Light.

• 3 Vitesses & Oscillation (Swing) : Flux d'air silencieux, puissant et parfaitement réparti grâce aux pales haute efficacité.""",
            'specifications': {
                'Marque': 'Roch (Live Smarter)',
                'Modèle': 'RWF-912RW-B',
                'Type': 'Ventilateur rechargeable sur table et mural (2-en-1)',
                'Vitesses': '3 vitesses + bouton Swing (oscillation)',
                'Éclairage': 'Lampe LED intégrée sur le socle',
                'Alimentation': 'Secteur 220V + Batterie rechargeable interne',
                'Niveau sonore': 'Silencieux et rafraîchissant',
                'Garantie': '1 an certifié Roch',
            }
        },
        'images': ['ventilateur-rechargeable-table-mural-roch-rwf-912rw-b.webp']
    },
    # 4. Bouilloire 2.3 litres NS NS-2512 (9 000 FCFA)
    {
        'data': {
            'name': "Bouilloire Électrique Inox Grande Capacité 2.3 Litres NS NS-2512 (Ébullition Rapide & Arrêt Automatique)",
            'sku': 'BOUIL-NS-23L-NS2512',
            'category_slug': 'petit-electromenager',
            'brand_slug': 'ns',
            'brand_display': 'NS',
            'price': 9000,
            'sale_price': None,
            'stock': 30,
            'is_featured': True,
            'is_new': True,
            'short_description': "Bouilloire électrique familiale 2.3 Litres NS NS-2512 en acier inoxydable : grande capacité pour thé, café et cuisine, chauffe ultra-rapide et arrêt automatique de sécurité.",
            'description': """Grande Capacité Familiale 2.3 Litres : Bouilloire Électrique Inox NS-2512

Préparez facilement assez d'eau chaude pour toute la famille ou le bureau avec la bouilloire électrique NS-2512 de 2,3 Litres en acier inoxydable robuste.

Points Forts :

• Grand Volume 2.3 Litres : Idéale pour préparer plusieurs tasses de thé, café, infusions ou accélérer la cuisson de vos plats.

• Corps en Acier Inoxydable Hygiénique : Solide, sans odeur et très facile à nettoyer.

• Arrêt Automatique & Sécurité : Coupe automatiquement l'alimentation dès que l'eau bout.

• Base Sans Fil Pivotante 360° : Prise en main ergonomique avec poignée isolante anti-chaleur et voyant lumineux.""",
            'specifications': {
                'Marque': 'NS',
                'Modèle': 'NS-2512',
                'Capacité': '2.3 Litres (Grand format)',
                'Matériau': 'Acier inoxydable brossé + poignée isolante noire',
                'Sécurité': 'Arrêt automatique après ébullition & protection manque d\'eau',
                'Socle': 'Base rotative 360° sans fil',
                'Alimentation': '220V - 240V / 50Hz',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['bouilloire-electrique-ns-2-3l-ns-2512.webp']
    },
    # 5. Manette PS3 DualShock 3 (6 000 FCFA)
    {
        'data': {
            'name': "Manette Sans Fil PlayStation 3 DualShock 3 Sixaxis Noire (Bluetooth & Vibrations)",
            'sku': 'MAN-PS3-DS3-NOIR',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 6000,
            'sale_price': None,
            'stock': 35,
            'is_featured': False,
            'is_new': True,
            'short_description': "Manette sans fil Bluetooth DualShock 3 Sixaxis pour PlayStation 3 : double vibration, joysticks analogiques précis, batterie rechargeable intégrée par USB.",
            'description': """Manette Sans Fil DualShock 3 Sixaxis pour PlayStation 3

Remplacez ou ajoutez une manette supplémentaire pour vos parties multijoueurs sur PS3 avec la DualShock 3 Sixaxis sans fil.

Caractéristiques :

• Connexion Sans Fil Bluetooth : Jouez librement sans câble encombrant sur votre PS3.

• Technologie Double Vibration & Sixaxis : Ressentez chaque choc, tir et virage dans vos jeux favoris.

• Batterie Rechargeable Intégrée : Se recharge simplement par câble USB directement sur la console.

• Ergonomie Classique PlayStation : Joysticks souples et gâchettes L1/L2/R1/R2 réactives.""",
            'specifications': {
                'Compatibilité': 'Sony PlayStation 3 (PS3)',
                'Modèle': 'DualShock 3 / Sixaxis',
                'Connexion': 'Sans fil Bluetooth + port Mini-USB de charge',
                'Fonctions': 'Double moteur de vibration & détection de mouvement',
                'Coloris': 'Noir',
                'Garantie': 'Garantie test & conformité Onizouka Shop',
            }
        },
        'images': [
            'manette-ps3-dualshock-3-face.webp',
            'manette-ps3-dualshock-3-gachettes.webp',
        ]
    },
    # 6. Manette PS4 DualShock 4 (17 000 FCFA)
    {
        'data': {
            'name': "Manette Sans Fil PlayStation 4 DualShock 4 Noire (Pavé Tactile, Barre Lumineuse & Prise Casque)",
            'sku': 'MAN-PS4-DS4-NOIR',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 17000,
            'sale_price': None,
            'stock': 30,
            'is_featured': True,
            'is_new': True,
            'short_description': "Manette sans fil DualShock 4 pour PS4 et PC : pavé tactile cliquable, barre lumineuse LED, haut-parleur intégré, prise casque 3.5mm et vibrations immersives.",
            'description': """Contrôle Précis et Immersion Totale : Manette DualShock 4 pour PS4

Profitez pleinement de vos matchs FIFA/FC, Call of Duty et jeux d'aventure avec la manette sans fil DualShock 4 compatible PlayStation 4 et PC.

Points Forts :

• Pavé Tactile Multi-Touch & Barre Lumineuse : Contrôles gestuels intégrés et indicateur lumineux réactif en jeu.

• Joysticks Haute Précision & Boutons Share/Options : Prise en main ergonomique conçue pour les longues sessions.

• Audio Intégré : Haut-parleur intégré sur la manette + prise jack 3.5 mm pour brancher directement votre casque micro.

• Compatible PS4, PC & Smartphone Bluetooth : Polyvalente pour jouer partout.""",
            'specifications': {
                'Compatibilité': 'PlayStation 4 (Fat, Slim, Pro), PC, Android/iOS (Bluetooth)',
                'Modèle': 'DualShock 4 Sans Fil',
                'Connexion': 'Bluetooth sans fil + port Micro-USB',
                'Équipements': 'Pavé tactile, barre lumineuse, haut-parleur, prise jack 3.5mm',
                'Coloris': 'Noir (Jet Black)',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': [
            'manette-ps4-dualshock-4-face.webp',
            'manette-ps4-dualshock-4-profil.webp',
        ]
    },
    # 7. Manette Xbox 360 sans fil (16 000 FCFA)
    {
        'data': {
            'name': "Manette Sans Fil Xbox 360 Noire (Technologie 2.4 GHz, Ergonomie Confort & Vibrations)",
            'sku': 'MAN-XBOX360-SF-NOIR',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'microsoft-xbox',
            'brand_display': 'Microsoft Xbox',
            'price': 16000,
            'sale_price': None,
            'stock': 20,
            'is_featured': False,
            'is_new': True,
            'short_description': "Manette sans fil noire pour console Microsoft Xbox 360 : portée sans fil 2.4 GHz jusqu'à 9 mètres, gâchettes précises, vibrations réglables et prise en main ergonomique.",
            'description': """Confort Légendaire Sans Fil : Manette Xbox 360 Noire

Jouez confortablement depuis votre canapé avec cette manette sans fil noire pour Xbox 360 offrant une réactivité immédiate et un grand confort en main.

Caractéristiques :

• Technologie Sans Fil 2.4 GHz : Signal stable et rapide sans décalage.

• Ergonomie Xbox Reconnue : Joysticks asymétriques précis et gâchettes analogiques progressives.

• Retour de Force par Vibrations : Immersion renforcée dans les jeux de course, action et sport.

• Bouton Guide Xbox Central : Accès instantané aux menus, amis et réglages.""",
            'specifications': {
                'Compatibilité': 'Microsoft Xbox 360 (et PC avec récepteur Xbox 360)',
                'Connexion': 'Sans fil 2.4 GHz',
                'Fonctions': 'Double vibration, bouton Guide Xbox, port casque intégré',
                'Alimentation': '2 piles AA ou batterie rechargeable Xbox 360',
                'Coloris': 'Noir',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': ['manette-xbox-360-sans-fil-noire.webp']
    },
    # 8. Manette Xbox One (42 000 FCFA)
    {
        'data': {
            'name': "Manette Sans Fil Microsoft Xbox One Noire (Bluetooth, Gâchettes à Impulsion & Prise Casque 3.5mm)",
            'sku': 'MAN-XBOXONE-SF-NOIR',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'microsoft-xbox',
            'brand_display': 'Microsoft Xbox',
            'price': 42000,
            'sale_price': None,
            'stock': 15,
            'is_featured': True,
            'is_new': True,
            'short_description': "Manette sans fil Microsoft Xbox One noire haute précision : gâchettes à impulsions vibrantes, croix directionnelle réactive, prise casque 3.5mm, compatible Xbox One, Series X|S et PC.",
            'description': """Précision Supérieure : Manette Sans Fil Microsoft Xbox One

Découvrez le confort et la précision de la manette sans fil Xbox One, conçue pour les joueurs exigeants sur console Xbox comme sur PC Windows.

Points Forts :

• Gâchettes à Impulsions Vibrantes : Ressentez chaque accélération, freinage et impact au bout des doigts.

• Prise en Main Texturée & Joysticks Haute Précision : Contrôle parfait même lors des parties les plus intenses.

• Prise Casque Stéréo 3.5 mm : Branchez directement n'importe quel casque compatible.

• Large Compatibilité : Fonctionne sur Xbox One, Xbox Series X|S et PC Windows.""",
            'specifications': {
                'Marque': 'Microsoft Xbox',
                'Modèle': 'Manette Sans Fil Xbox One',
                'Compatibilité': 'Xbox One, Xbox Series S / X, PC Windows',
                'Audio': 'Prise casque stéréo 3.5 mm intégrée',
                'Vibrations': 'Moteurs de vibrations + gâchettes à impulsions',
                'Coloris': 'Noir',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': [
            'manette-xbox-one-noire-face.webp',
            'manette-xbox-one-noire-angle.webp',
        ]
    },
    # 9. PlayStation 2 Neuve (69 000 FCFA)
    {
        'data': {
            'name': "Console Sony PlayStation 2 Slim (PS2 Neuve Complète avec Manette & Câbles)",
            'sku': 'CONS-PS2-SLIM-NEUVE',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 69000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console culte Sony PlayStation 2 Slim état neuf : design ultra-fin, manette DualShock 2 incluse, câbles d'alimentation et vidéo, accès à la plus grande ludothèque rétro de l'histoire.",
            'description': """La Console la Plus Légendaire de l'Histoire — Édition Neuve : Sony PlayStation 2 Slim

Redécouvrez ou offrez le plaisir intemporel de la PlayStation 2 Slim dans un état neuf complet, prête à brancher sur votre téléviseur.

Points Forts :

• État Neuf Complet : Console PS2 Slim + manette + câble audio/vidéo + bloc d'alimentation.

• Design Ultra-Fin et Compact : Se glisse facilement sous n'importe quel téléviseur.

• Ludothèque Mythique : Des milliers de classiques cultes (PES, GTA San Andreas, God of War, Need for Speed, Tekken, FIFA).

• Parfaite pour les Enfants & la Famille : Simple à brancher, robuste et fun immédiatement.""",
            'specifications': {
                'Marque': 'Sony PlayStation',
                'Modèle': 'PlayStation 2 Slim (PS2)',
                'État': 'Neuf',
                'Contenu': 'Console PS2 Slim + Manette + Câbles alimentation & TV',
                'Ports': '2 ports manettes, 2 slots Memory Card, 2 ports USB',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': ['console-playstation-2-slim-manette.webp']
    },
    # 10. PlayStation 2 Seconde main avec USB et 10 jeux (52 500 FCFA)
    {
        'data': {
            'name': "Console Sony PlayStation 2 Slim Seconde Main (Avec Clé USB & 10 Jeux Pré-Installés Prêts à Jouer)",
            'sku': 'CONS-PS2-SLIM-OCC-USB10',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 52500,
            'sale_price': None,
            'stock': 10,
            'is_featured': False,
            'is_new': True,
            'short_description': "Pack PlayStation 2 Slim seconde main testée et vérifiée + Clé USB avec 10 jeux populaires prêts à jouer dès le branchement (football, action, course). Rapport qualité/prix imbattable !",
            'description': """Prête à Jouer Dès le Branchement : PlayStation 2 Slim + Clé USB 10 Jeux

Un pack économique et clé en main ! Cette PlayStation 2 Slim de seconde main entièrement testée par nos techniciens est livrée avec sa clé USB contenant déjà 10 grands jeux prêts à lancer sans CD.

Avantages du Pack :

• 10 Jeux Inclus sur Clé USB : Plus besoin d'acheter ou de rayer des disques, lancez vos jeux directement depuis la clé USB.

• Console Testée & Garantie Fonctionnelle : Vérifiée en boutique avant livraison.

• Pack Complet : Console PS2 Slim + manette + câbles + clé USB 10 jeux.

• Idéal pour Cadeau à Petit Budget : Des heures de divertissement immédiat à 52 500 FCFA.""",
            'specifications': {
                'Marque': 'Sony PlayStation',
                'Modèle': 'PlayStation 2 Slim (PS2)',
                'État': 'Seconde main (testée et 100% fonctionnelle)',
                'Bonus inclus': 'Clé USB avec 10 jeux pré-installés prêts à jouer',
                'Contenu': 'Console PS2 Slim + Manette + Câbles + Clé USB 10 jeux',
                'Garantie': 'Vérifiée et garantie test Onizouka Shop',
            }
        },
        'images': ['console-playstation-2-slim-manette.webp']
    },
    # 11. PlayStation 4 Slim (205 000 FCFA)
    {
        'data': {
            'name': "Console Sony PlayStation 4 Slim (PS4 Slim Fine & Silencieuse + Manette DualShock 4)",
            'sku': 'CONS-PS4-SLIM-205K',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 205000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console Sony PlayStation 4 Slim avec manette sans fil DualShock 4 : graphismes Full HD HDR, lecteur Blu-Ray, Wi-Fi, accès aux meilleurs jeux (EA FC, GTA V, Call of Duty, God of War).",
            'description': """Le Meilleur Rapport Plaisir / Prix du Gaming : Sony PlayStation 4 Slim

Plus fine, plus légère et plus silencieuse, la PlayStation 4 Slim reste la console incontournable pour profiter d'un catalogue exceptionnel de jeux en Full HD HDR.

Points Forts :

• Catalogue Immense de Jeux : Compatible avec tous les hits majeurs (EA Sports FC, eFootball, GTA V, Red Dead Redemption 2, God of War, Spider-Man, Call of Duty).

• Design Slim Élégant et Silencieux : Consommation électrique réduite et refroidissement discret.

• Compatibilité HDR & Lecteur Blu-Ray : Couleurs riches sur votre TV Full HD ou 4K + lecture Netflix et YouTube.

• Pack Prêt à Jouer : Livrée avec 1 manette sans fil DualShock 4, câble HDMI et câble d'alimentation.""",
            'specifications': {
                'Marque': 'Sony PlayStation',
                'Modèle': 'PlayStation 4 Slim (PS4 Slim)',
                'Résolution': 'Full HD 1080p avec prise en charge HDR',
                'Lecteur': 'Lecteur de disques Blu-Ray / DVD intégré',
                'Connectivité': 'Wi-Fi, Bluetooth, Ethernet, HDMI, USB 3.1',
                'Contenu': 'Console PS4 Slim + 1 Manette DualShock 4 + Câbles HDMI & Alimentation',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': ['console-playstation-4-slim-manette.webp']
    },
    # 12. PS5 Slim 1 To Version Européenne Non Activée (550 000 FCFA)
    {
        'data': {
            'name': "Console Sony PlayStation 5 Slim 1 To SSD (Version Européenne Neuve Non Activée + Manette DualSense)",
            'sku': 'CONS-PS5-SLIM-1TO-EUR-NA',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 550000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Sony PlayStation 5 Slim 1 To SSD Version Européenne neuve non activée (scellée) : lecteur de disque Ultra HD Blu-Ray, 4K jusqu'à 120 FPS, Ray Tracing et manette DualSense officielle.",
            'description': """Le Sommet du Gaming Nouvelle Génération : PS5 Slim 1 To Version Européenne Non Activée

Profitez de la toute dernière PlayStation 5 Slim en version européenne neuve et jamais activée, dotée d'un stockage SSD ultra-rapide étendu à 1 To dans un châssis 30% plus compact.

Points Forts :

• Version Européenne Neuve Non Activée : Boîte d'origine scellée, prise européenne standard Mali (aucun adaptateur requis).

• Stockage SSD Ultra-Rapide 1 To : Plus d'espace pour installer vos grands jeux avec des chargements quasi instantanés.

• Graphismes 4K jusqu'à 120 FPS & Ray Tracing : Réalisme saisissant et fluidité ultime.

• Manette DualSense Incluse : Retour haptique immersif et gâchettes adaptatives nouvelle génération.

• Rétrocompatibilité PS4 : Jouez également à vos jeux PS4 sur votre PS5 Slim.""",
            'specifications': {
                'Marque': 'Sony PlayStation',
                'Modèle': 'PlayStation 5 Slim (PS5 Slim)',
                'Version & État': 'Version Européenne • Neuve Non Activée (Scellée)',
                'Stockage': 'SSD NVMe ultra-rapide 1 To',
                'Résolution & Fluidité': '4K UHD jusqu\'à 120 FPS • HDR • Ray Tracing',
                'Audio': 'Tempest 3D AudioTech',
                'Contenu du pack': 'Console PS5 Slim 1 To + 1 Manette DualSense + Câble HDMI 2.1 + Câble USB-C + Alimentation',
                'Garantie': 'Garantie 1 an Onizouka Shop',
            }
        },
        'images': [
            'console-playstation-5-slim-1to-debout.webp',
            'console-playstation-5-slim-1to-couchee.webp',
        ]
    },
    # 13. PS5 Slim 1 To Activée (485 000 FCFA)
    {
        'data': {
            'name': "Console Sony PlayStation 5 Slim 1 To SSD (Activée • Prête à Jouer + Manette DualSense)",
            'sku': 'CONS-PS5-SLIM-1TO-ACT',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 485000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console Sony PlayStation 5 Slim 1 To SSD version activée au meilleur prix : toutes les performances 4K 120 FPS de la PS5 Slim 1 To avec manette DualSense et économie immédiate de 65 000 FCFA.",
            'description': """Toutes les Performances de la PS5 Slim 1 To à Prix Malins : Version Activée

Accédez à la puissance 4K 120 FPS de la PlayStation 5 Slim 1 To à un tarif très avantageux grâce à cette version activée et contrôlée en boutique.

Points Forts :

• Même Puissance 4K 120 FPS & SSD 1 To : Temps de chargement éclairs, Ray Tracing et fluidité maximale.

• Design Slim Compact : Plus fine et plus légère que le premier modèle PS5.

• Manette Sans Fil DualSense Incluse : Profitez du retour haptique et des gâchettes adaptatives.

• Contrôlée & Prête à l'Emploi : Testée avant remise pour une tranquillité totale.""",
            'specifications': {
                'Marque': 'Sony PlayStation',
                'Modèle': 'PlayStation 5 Slim (PS5 Slim)',
                'Version & État': 'Version Activée (testée et prête à jouer)',
                'Stockage': 'SSD NVMe ultra-rapide 1 To',
                'Résolution & Fluidité': '4K UHD jusqu\'à 120 FPS • HDR • Ray Tracing',
                'Contenu du pack': 'Console PS5 Slim 1 To + 1 Manette DualSense + Câbles HDMI & Alimentation',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': [
            'console-playstation-5-slim-1to-couchee.webp',
            'console-playstation-5-slim-1to-debout.webp',
            'console-playstation-5-slim-1to-interface.webp',
        ]
    },
    # 14. Manette PS5 DualSense (50 000 FCFA)
    {
        'data': {
            'name': "Manette Sans Fil Officielle Sony PS5 DualSense Blanche (Retour Haptique & Gâchettes Adaptatives)",
            'sku': 'MAN-PS5-DUALSENSE-BLC',
            'category_slug': 'consoles-jeux-video',
            'brand_slug': 'sony-playstation',
            'brand_display': 'Sony PlayStation',
            'price': 50000,
            'sale_price': None,
            'stock': 20,
            'is_featured': True,
            'is_new': True,
            'short_description': "Manette officielle sans fil Sony PlayStation 5 DualSense blanche : retour haptique ultra-réaliste, gâchettes adaptatives dynamiques, microphone intégré et recharge USB-C.",
            'description': """Ressentez Chaque Action en Jeu : Manette Officielle Sony PS5 DualSense

La manette sans fil DualSense redéfinit l'immersion sur PlayStation 5 grâce à ses capteurs avancés et son design bicolore emblématique.

Innovations Clés :

• Retour Haptique Nouvelle Génération : Ressentez la texture du terrain, la pluie ou le recul des armes dans vos mains.

• Gâchettes Adaptatives (L2 / R2) : La résistance des gâchettes s'adapte dynamiquement à vos actions (tension d'un arc, freinage d'une voiture).

• Microphone & Haut-Parleur Intégrés : Discutez directement avec vos amis en ligne ou coupez le micro d'un clic avec le bouton dédié.

• Recharge Rapide USB-C & Compatibilité PC/Mobile : Utilisable sur PS5, PC Windows, Mac, iOS et Android.""",
            'specifications': {
                'Marque': 'Sony PlayStation',
                'Modèle': 'DualSense Sans Fil PS5',
                'Compatibilité': 'PlayStation 5 (PS5), PC, Mac, Android, iOS',
                'Technologies': 'Retour haptique, gâchettes adaptatives, gyroscope, pavé tactile',
                'Audio': 'Microphone intégré + haut-parleur + prise casque 3.5 mm',
                'Connectique': 'Bluetooth sans fil & port de charge USB-C',
                'Coloris': 'Blanc & Noir (Officiel)',
                'Garantie': 'Garantie Onizouka Shop',
            }
        },
        'images': ['manette-ps5-dualsense-blanche.webp']
    },
    # 15. Clavier et souris sans fil Rapoo 1800P3 (22 500 FCFA)
    {
        'data': {
            'name': "Pack Clavier & Souris Sans Fil Rapoo 1800P3 (QWERTY, 2.4 GHz, Compatible Windows, Mac & Android TV)",
            'sku': 'CLAV-SOUR-RAPOO-1800P3',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'rapoo',
            'brand_display': 'Rapoo',
            'price': 22500,
            'sale_price': None,
            'stock': 20,
            'is_featured': False,
            'is_new': True,
            'short_description': "Ensemble clavier complet avec pavé numérique (QWERTY) + souris optique sans fil Rapoo 1800P3 : connexion 2.4 GHz fiable, piles AA, compatible Windows, Mac OS et Android TV.",
            'description': """Confort Sans Fil Fiable au Bureau comme à la Maison : Pack Rapoo 1800P3

Libérez votre espace de travail des câbles encombrants avec l'ensemble clavier et souris sans fil Rapoo 1800P3, reconnu pour sa fiabilité et sa longue autonomie.

Caractéristiques Techniques :

• Connexion Sans Fil 2.4 GHz Stable : Nano-récepteur USB unique pour connecter instantanément le clavier et la souris sans pilote (Plug & Play).

• Clavier Complet QWERTY avec Pavé Numérique : Frappe silencieuse, confortable et résistante aux éclaboussures accidentelles.

• Souris Optique Ergonomique : Suivi fluide et précis sur la plupart des surfaces.

• Compatibilité Universelle : Fonctionne sur PC Windows (XP / Vista / 7 / 8 / 10 / 11 / Surface), Mac OS et Smart TV / Android TV.""",
            'specifications': {
                'Marque': 'Rapoo',
                'Modèle': '1800P3',
                'Disposition clavier': 'QWERTY avec pavé numérique complet',
                'Connexion': 'Sans fil 2.4 GHz (récepteur USB)',
                'Alimentation': 'Piles AA (longue autonomie)',
                'Compatibilité': 'Windows XP/Vista/7/8/10/11/Surface, Mac OS, Android TV',
                'Coloris': 'Noir mat',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': ['clavier-souris-sans-fil-rapoo-1800p3.webp']
    },
    # 16. Imprimante Tout-en-un HP DeskJet 2130 (51 500 FCFA)
    {
        'data': {
            'name': "Imprimante Multifonction Tout-en-Un HP DeskJet 2130 (Impression Couleur, Photocopie & Scanner • 4800x1200 DPI)",
            'sku': 'IMP-HP-DESKJET-2130',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'hp',
            'brand_display': 'HP',
            'price': 51500,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'short_description': "Imprimante 3-en-1 HP DeskJet 2130 compacte et économique : impression noir & couleur haute définition 4800 x 1200 DPI, photocopie directe et scanner à plat via port USB 2.0.",
            'description': """Imprimez, Numérisez et Copiez Facilement : HP DeskJet 2130 Tout-en-Un

Compacte, fiable et simple à installer, l'imprimante tout-en-un HP DeskJet 2130 est idéale pour les étudiants, les familles et les petits bureaux souhaitant imprimer documents et photos à moindre coût.

Points Forts et Capacités :

• 3 Fonctions Essentielles en 1 Appareil : Impression jet d'encre couleur et noir, photocopie rapide en un bouton et numérisation (scanner à plat).

• Haute Résolution 4800 x 1200 DPI : Textes parfaitement nets et couleurs éclatantes sur vos rapports, CV et photos.

• Format Compact et Léger (3,42 kg) : S'intègre sans effort sur n'importe quel bureau (425 x 304 x 149 mm).

• Gestion Papier Pratique : Bac d'alimentation de 60 feuilles et bac de sortie de 25 feuilles.

• Connexion USB 2.0 Fiable : Installation rapide en quelques minutes.""",
            'specifications': {
                'Marque': 'HP',
                'Modèle': 'DeskJet 2130 All-in-One',
                'Fonctionnalités': 'Impression / Photocopie / Scanner (3-en-1)',
                'Résolution maximale': 'Jusqu\'à 4800 x 1200 DPI',
                'Interface de connexion': 'Port USB 2.0 haute vitesse',
                'Capacité d\'accueil standard': '60 feuilles',
                'Capacité de sortie standard': '25 feuilles',
                'Dimensions (L x P x H)': '425 mm x 304 mm x 149 mm',
                'Poids': '3,42 kg',
                'Garantie': '1 an certifié HP / Onizouka Shop',
            }
        },
        'images': ['imprimante-tout-en-un-hp-deskjet-2130.webp']
    },
    # 17. Convertisseur 1 kVA Hybrid IVPM Felicity Solar (99 000 FCFA)
    {
        'data': {
            'name': "Convertisseur Hybride Solaire 1 kVA Felicity Solar IVPM (Onde Sinusoïdale Pure • Onduleur & Chargeur)",
            'sku': 'SOL-FELICITY-1KVA-IVPM',
            'category_slug': 'energie-solaire-batteries',
            'brand_slug': 'felicity-solar',
            'brand_display': 'Felicity Solar',
            'price': 99000,
            'sale_price': None,
            'stock': 12,
            'is_featured': True,
            'is_new': True,
            'is_eco_solar': True,
            'short_description': "Convertisseur chargeur hybride 1 kVA Felicity Solar série IVPM à onde sinusoïdale pure (Pure Sine Wave) : écran LCD intelligent, protection surcharge et bascule automatique réseau/batterie/solaire.",
            'description': """Énergie Fiable et Continue : Convertisseur Hybride 1 kVA Felicity Solar IVPM

Sécurisez votre maison, votre bureau ou votre commerce contre les coupures d'électricité grâce au convertisseur hybride Felicity Solar 1 kVA série IVPM, référence reconnue pour sa robustesse en Afrique de l'Ouest.

Avantages Clés :

• Onde Sinusoïdale Pure (Pure Sine Wave) : Protège vos appareils sensibles (TV, ordinateurs, Wi-Fi, décodeurs, ventilateurs, éclairages LED) sans bruit ni surchauffe.

• Combiné Onduleur & Chargeur Hybride : Gère automatiquement la charge de vos batteries depuis le secteur EDM ou vos panneaux solaires et prend le relais instantanément en cas de coupure.

• Écran LCD Multifonction : Affiche en temps réel la tension, le niveau de charge, le mode actif et les alertes.

• Protections Complètes Intégrées : Protection contre les courts-circuits, surcharges, surtensions et décharge profonde des batteries.""",
            'specifications': {
                'Marque': 'Felicity Solar',
                'Modèle': 'Série IVPM 1 kVA Hybrid',
                'Puissance': '1 kVA',
                'Type d\'onde': 'Onde Sinusoïdale Pure (Pure Sine Wave)',
                'Fonctions': 'Convertisseur + Chargeur hybride combiné (Inverter & Charger)',
                'Affichage': 'Écran LCD digital avec boutons de configuration',
                'Refroidissement': 'Ventilateur intelligent intégré',
                'Usage': 'Maison, bureau, boutique, alimentation de secours TV / PC / Éclairage / Wi-Fi',
                'Garantie': '1 an certifié Felicity Solar',
            }
        },
        'images': ['convertisseur-hybride-1kva-ivpm-felicity-solar.webp']
    },
]


def main():
    print(f"=== DÉBUT IMPORT LOT 32 ({len(ITEMS)} PRODUITS) ===")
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
                print(f"  [IMAGE AJOUTÉE] {img_name}")

    print(f"\n=== LOT 32 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")


if __name__ == '__main__':
    main()
