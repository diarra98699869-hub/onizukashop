import os
import sys
from decimal import Decimal

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

ITEMS = [
    {
        'data': {
            'name': 'Congélateur Coffre Sharp 325 Litres Super Fast Freezing (Vitres Coulissantes & Paniers)',
            'sku': 'CONG-SHARP-325L-HORIZONTAL-310K',
            'brand_slug': 'sharp',
            'category_slug': 'refrigerateurs-congelateurs',
            'price': 310000,
            'stock': 5,
            'short_description': 'Grand congélateur coffre horizontal Sharp 325L tropicalisé avec technologie Super Fast Freezing, portes vitrées coulissantes intérieures et double panier suspendu.',
            'description': "Le congélateur horizontal Sharp 325 Litres est conçu pour préserver la fraîcheur optimale de vos aliments et denrées en grande quantité, même sous fortes chaleurs à Bamako.\nÉquipé de doubles parois isothermes haute densité et de portes intérieures vitrées coulissantes, il minimise les déperditions d'air froid lors des ouvertures régulières.\n\nPoints forts :\n- Capacité brute généreuse de 325 Litres idéale pour familles nombreuses, commerces et restauration.\n- Technologie Super Fast Freezing : congélation ultra-rapide des viandes, poissons et glaces.\n- Portes vitrées intérieures coulissantes transparentes pour un repérage immédiat sans réchauffer l'appareil.\n- 3 paniers de rangement métalliques amovibles pour organiser facilement vos aliments du quotidien.\n- Serrure à clé extérieure et éclairage LED intérieur pratique.\n- Tropicalisation renforcée pour un fonctionnement silencieux et durable avec alimentation 220V stable.",
            'specifications': {
                'Marque': 'Sharp Japan Technology',
                'Capacité': '325 Litres',
                'Type': 'Congélateur coffre horizontal (couché)',
                'Technologies': 'Super Fast Freezing & Isolation tropicalisée',
                'Équipements': 'Portes coulissantes en verre + 3 paniers suspendus',
                'Sécurité': 'Serrure extérieure avec double clé',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'congelateur-horizontal-sharp-325l-ouvert.webp',
            'congelateur-horizontal-sharp-325l-interieur.webp',
        ]
    },
    {
        'data': {
            'name': 'Congélateur Coffre Sharp 230 Litres Super Fast Freezing (Vitres Coulissantes & Panier)',
            'sku': 'CONG-SHARP-230L-HORIZONTAL-270K',
            'brand_slug': 'sharp',
            'category_slug': 'refrigerateurs-congelateurs',
            'price': 270000,
            'stock': 6,
            'short_description': 'Congélateur coffre compact Sharp 230L Super Fast Freezing avec vitres coulissantes transparentes, panier suspendu et thermostat réglable.',
            'description': "Le congélateur coffre Sharp 230 Litres allie compacité extérieure et excellent volume utile pour un stockage frigorifique de qualité supérieure.\nSa technologie Super Fast Freezing permet de congeler rapidement vos produits frais tout en préservant leurs nutriments.\n\nPoints forts :\n- Capacité optimale de 230 Litres parfaitement adaptée aux ménages et petites épiceries.\n- Vitres coulissantes intérieures en verre trempé limitant la perte de froid.\n- Panier de rangement suspendu pour garder à portée de main les petits emballages et glaces.\n- Voyants lumineux de contrôle (mise sous tension, congélation rapide, alerte température).\n- Cuve intérieure en aluminium gaufré hygiénique et facile à nettoyer.\n- Faible consommation électrique et compresseur tropicalisé silencieux.",
            'specifications': {
                'Marque': 'Sharp',
                'Capacité': '230 Litres',
                'Type': 'Congélateur coffre horizontal',
                'Refroidissement': 'Super Fast Freezing tropicalisé',
                'Aménagement': 'Vitres coulissantes internes + Panier métallique',
                'Thermostat': 'Réglable en façade avec témoins lumineux',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'congelateur-horizontal-sharp-230l-ferme.webp',
            'congelateur-horizontal-sharp-230l-ouvert.webp',
        ]
    },
    {
        'data': {
            'name': "Banquette d'Attente Rembourrée 3 Places Métallique (Assises Cuir Vert / Bleu)",
            'sku': 'BANQUETTE-ATTENTE-3PL-REMBOURREE-120K',
            'brand_slug': 'milano',
            'category_slug': 'bureau-professionnel',
            'price': 120000,
            'stock': 8,
            'short_description': "Banquette d'accueil et d'attente 3 places avec structure robuste en acier chromé et assises/dossiers confortablement rembourrés en similicuir vert émeraude ou bleu roi.",
            'description': "Apportez confort, standing et robustesse à votre salle d'attente, guichet, clinique ou hall d'accueil avec cette banquette 3 places métallique de qualité professionnelle.\nContrairement aux sièges en tôle nue, ce modèle dispose d'épais coussins d'assise et de dossier rembourrés pour un accueil client haut de gamme.\n\nPoints forts :\n- Poutre centrale et piétements en acier haute résistance traité anticorrosion.\n- 3 places assises ergonomiques avec dossiers et assises rembourrés en similicuir résistant et lavable.\n- Accoudoirs latéraux profilés en aluminium pour un maintien relaxant.\n- Pieds avec patins antidérapants réglables pour compenser les irrégularités du sol.\n- Disponible au choix en Vert émeraude professionnel ou Bleu roi moderne.",
            'specifications': {
                'Type': "Banquette d'attente / Siège d'accueil 3 places",
                'Structure': 'Acier renforcé et profilés aluminium chromé',
                'Revêtement': 'Similicuir capitonné haute densité, nettoyage facile',
                'Coloris': 'Vert émeraude / Bleu roi sur châssis argent',
                'Capacité': '3 personnes (jusqu\'à 360 kg répartis)',
                'Usage': 'Cabinets, cliniques, banques, salons VIP, bureaux',
            }
        },
        'images': [
            'banquette-attente-3places-rembourree-vert.webp',
            'banquette-attente-3places-rembourree-bleu.webp',
        ]
    },
    {
        'data': {
            'name': "Bureau de Direction d'Angle 160cm Finition Noyer & Noir (Retour Coulissant & Caisson 3 Tiroirs)",
            'sku': 'BUR-DIR-ANGLE-160CM-NOYER-145K',
            'brand_slug': 'milano',
            'category_slug': 'bureau-professionnel',
            'price': 145000,
            'stock': 4,
            'short_description': "Grand bureau de direction d'angle 160cm finition bois noyer noble et noir mat avec retour de rangement à portes coulissantes et caisson mobile 3 tiroirs sécurisé par serrure.",
            'description': "Conçu pour les directeurs et professionnels exigeants, ce grand bureau de travail de 160cm offre une surface de travail spacieuse et ergonomique en L.\nSon association de teintes bois noyer chaleureux et de panneaux de structure noir mat apporte une atmosphère prestigieuse à votre espace de travail.\n\nPoints forts :\n- Grand plateau principal de 160cm de longueur avec passe-câbles intégré pour ordinateurs et écrans.\n- Retour d'angle spacieux avec meuble bas à portes coulissantes pour archiver dossiers, imprimante et classeurs.\n- Caisson mobile assorti équipé de 3 tiroirs profonds avec serrure à clé pour sécuriser documents confidentiels et objets de valeur.\n- Panneaux haute densité mélaminés anti-rayures et résistants à l'humidité.",
            'specifications': {
                'Dimensions': 'Longueur 160 cm x Angle en L',
                'Finitions': 'Bois Noyer noble & Structure Noir mat',
                'Rangements': 'Meuble retour 2 portes coulissantes + Caisson 3 tiroirs',
                'Sécurité': 'Serrure à clé sur tiroir supérieur',
                'Passe-câbles': 'Inclus sur plateau principal',
                'Usage': 'Bureau de direction, cabinet d\'affaires, management',
            }
        },
        'images': [
            'bureau-direction-angle-160cm-noyer-noir.webp',
        ]
    },
    {
        'data': {
            'name': 'Groupe Électrogène Essence Astra Koera AST3700 (3.2 kVA / 3.5 kW - 12A Monophasé)',
            'sku': 'GROUPE-ASTRA-KOERA-AST3700-129K',
            'brand_slug': 'astra-koera',
            'category_slug': 'solaire-energie',
            'price': 129000,
            'stock': 7,
            'short_description': 'Groupe électrogène essence performant Astra Koera AST3700 fournissant une puissance de 3.2 kVA à 3.5 kW sous 12A / 220V. Idéal pour assurer le relais électrique complet de la maison ou du commerce.',
            'description': "Le générateur à essence Astra Koera AST3700 est la solution idéale pour faire face aux coupures de courant et alimenter sans faiblir vos appareils essentiels : réfrigérateurs, téléviseurs, ventilateurs, éclairages et ordinateurs.\nSon moteur 4 temps à haut rendement énergétique offre une autonomie prolongée avec un démarrage facile.\n\nPoints forts :\n- Puissance de crête : 3.2 kW / Puissance nominale continue : 3.5 kW.\n- Courant nominal : 12A sous tension 220V monophasée (50 Hz).\n- Châssis tubulaire en acier renforcé absorbant les vibrations et facilitant le transport.\n- Tableau de contrôle complet avec disjoncteur thermique de protection, voltmètre analogique et prises standard.\n- Consommation d'essence optimisée avec grand réservoir pour de longues heures d'autonomie.",
            'specifications': {
                'Marque': 'Astra Koera Quality Tools',
                'Modèle': 'AST3700 Petrol Generator',
                'Puissance crête': '3.2 kW / 3.2 kVA',
                'Puissance nominale': '3.5 kW',
                'Intensité': '12A sous 220V / 50Hz',
                'Carburant': 'Essence sans plomb (moteur 4 temps)',
                'Sécurités': 'Disjoncteur automatique + Protection niveau d\'huile',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'groupe-electrogene-astra-koera-ast3700-essence.webp',
        ]
    },
    {
        'data': {
            'name': "Rafraîchisseur d'Air Solaire & Rechargeable Ocean 20 Litres AC/DC sur Pied Mobile",
            'sku': 'RAF-OCEAN-20L-RECHARGEABLE-145K',
            'brand_slug': 'ocean',
            'category_slug': 'climatisation-ventilation',
            'price': 145000,
            'stock': 6,
            'short_description': "Refroidisseur d'air mobile Ocean 20L hybride AC 220V et DC rechargeable avec batteries intégrées. Grand débit d'air frais humidifié sur pied à roulettes 360°.",
            'description': "Combattez la chaleur accablante de Bamako même en cas de coupure d'électricité grâce au refroidisseur d'air hybride Ocean 20 Litres.\nFonctionnant aussi bien branché sur le secteur 220V que sur ses batteries rechargeables ou panneau solaire DC, il diffuse une brise fraîche et saine dans toute votre pièce.\n\nPoints forts :\n- Réservoir d'eau grande autonomie de 20 Litres avec indicateur de niveau.\n- Double alimentation AC/DC : fonctionne sur secteur et sur batterie intégrée rechargeable.\n- Pied mobile robuste sur 4 roulettes multidirectionnelles pour le déplacer facilement d'une pièce à l'autre.\n- Grille d'oscillation automatique pour une répartition optimale de l'air frais dans tout le salon ou la chambre.\n- Panneau alvéolaire haute efficacité réduisant la température ambiante de plusieurs degrés.",
            'specifications': {
                'Marque': 'Ocean',
                'Capacité réservoir': '20 Litres',
                'Alimentation': 'Hybride AC 220V secteur & DC Batterie Rechargeable',
                'Autonomie batterie': 'Longue durée sur batterie intégrée',
                'Mobilité': 'Pied sur roulettes 360°',
                'Fonctions': 'Ventilation, Refroidissement par eau, Oscillation',
                'Garantie': '6 mois certifiée',
            }
        },
        'images': [
            'refroidisseur-ocean-20l-rechargeable-ac-dc.webp',
        ]
    },
    {
        'data': {
            'name': 'Mixeur Blender Électrique Roch 2-en-1 Bol Incassable 1.5L (400W avec Moulin Épices & Café)',
            'sku': 'MIXEUR-ROCH-2EN1-15L-400W-24K',
            'brand_slug': 'roch',
            'category_slug': 'petit-electromenager',
            'price': 24000,
            'stock': 15,
            'short_description': "Mixeur blender Roch 2-en-1 avec bol incassable 1.5L, moteur puissant 400W et moulin broyeur pour moudre café, épices, piment et céréales en quelques secondes.",
            'description': "Le blender Roch 2-en-1 est l'allié incontournable de toutes les cuisines modernes. Avec son moteur de 400W et ses lames en acier inoxydable ultra-tranchantes, il mixe fruits, légumes, sauces, pâtes et jus onctueux avec une rapidité impressionnante.\nIl est accompagné de son moulin broyeur indépendant pour réduire en poudre vos épices locales, café, graines et ail sec.\n\nPoints forts :\n- Grand bol gradué de 1.5 Litre en polycarbonate incassable avec poignée ergonomique.\n- Moulin broyeur d'épices et graines inclus avec lames spécifiques en acier inox.\n- Moteur 400 Watts résistant avec 2 vitesses réglables + fonction Pulse pour les mélanges denses.\n- Système de sécurité sur socle avec pieds ventouses anti-dérapants.\n- Disponible dans la série réputée Roch (RBL-111, RBL-112, RBL-116).",
            'specifications': {
                'Marque': 'Roch Live Smarter',
                'Puissance': '400 Watts',
                'Capacité bol': '1.5 Litre (Bol incassable)',
                'Accessoire inclus': '1 Moulin broyeur indépendant pour épices et café',
                'Vitesses': '2 vitesses + mode Pulse',
                'Lames': 'Acier inoxydable 4 ailettes haute précision',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'mixeur-blender-roch-2en1-15l-400w-rbl112.webp',
            'mixeur-blender-roch-2en1-15l-400w-rbl111.webp',
            'mixeur-blender-roch-2en1-15l-400w-rbl116.webp',
        ]
    },
    {
        'data': {
            'name': 'Tablette Tactile ATOUCH X19 Life 10.1" (Pack Clavier Touch + Souris - 512 Go / 8 Go RAM - 5G Dual SIM)',
            'sku': 'TAB-ATOUCH-X19-LIFE-10P-65K',
            'brand_slug': 'atouch',
            'category_slug': 'informatique-tablettes',
            'price': 65000,
            'stock': 12,
            'short_description': "Tablette tactile complète ATOUCH X19 Life avec grand écran 10.1 pouces, 512 Go de mémoire, 8 Go de RAM, connectivité 5G Dual SIM, étui avec clavier Touch Keyboard et souris sans fil.",
            'description': "La tablette ATOUCH X19 Life est un véritable mini-ordinateur portable polyvalent, idéal pour les études, le télétravail, les visioconférences Zoom et le divertissement multimédia.\nLivrée complète dans son coffret avec son étui de protection intégrant un clavier physique avec pavé tactile et une souris sans fil, elle transforme votre expérience numérique au quotidien.\n\nPoints forts :\n- Stockage géant de 512 Go pour enregistrer toutes vos applications, vidéos, photos et documents.\n- 8 Go de mémoire RAM assurant une navigation multitâche fluide et sans ralentissement.\n- Grand écran HD lumineux de 10.1 pouces pour un confort de lecture exceptionnel.\n- Double fente carte SIM compatible réseau 4G / 5G pour naviguer et téléphoner partout.\n- Batterie haute capacité de 6000 mAh pour une autonomie toute la journée.\n- Pack accessoires complet inclus : étui support avec clavier Touchpad, souris, chargeur et câble.",
            'specifications': {
                'Marque': 'ATOUCH',
                'Modèle': 'X19 Life Tablet PC',
                'Écran': '10.1 pouces HD tactile capacitif',
                'Mémoire RAM': '8 Go',
                'Stockage interne': '512 Go (extensible par microSD)',
                'Processeur': 'Quad-Core haute performance',
                'Réseau': 'Dual SIM compatible 5G / 4G LTE & Wi-Fi',
                'Batterie': '6000 mAh longue autonomie',
                'Appareils photo': 'Double caméra avant et arrière avec flash',
                'Accessoires inclus': 'Clavier avec touchpad, souris, étui rabat, chargeur',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'tablette-atouch-x19-life-10p-boite.webp',
            'tablette-atouch-x19-life-10p-clavier.webp',
            'tablette-atouch-x19-life-10p-face-dos.webp',
        ]
    },
    {
        'data': {
            'name': 'Console Portable Sony PlayStation Vita (PS Vita Wi-Fi avec Boîte & Chargeur)',
            'sku': 'SONY-PS-VITA-WIFI-120K',
            'brand_slug': 'sony',
            'category_slug': 'gaming-consoles',
            'price': 120000,
            'stock': 4,
            'short_description': 'Console de jeux portable originale Sony PlayStation Vita modèle Wi-Fi dans son emballage d\'origine complet avec chargeur secteur et câble USB.',
            'description': "Redécouvrez les chefs-d'œuvre du jeu vidéo portable avec l'incontournable PlayStation Vita de Sony.\nDotée d'un superbe écran tactile capacitif 5 pouces ultra-lumineux, d'un double stick analogique précis et d'un pavé tactile arrière révolutionnaire, la PS Vita offre une expérience de jeu digne des consoles de salon dans le creux de vos mains.\n\nPoints forts :\n- Écran tactile multipoint 5 pouces affichant des graphismes d'une netteté exceptionnelle.\n- Véritable prise en main gaming avec double stick analogique, croix directionnelle et boutons PlayStation emblématiques.\n- Pavé tactile arrière exclusif pour des interactions de gameplay uniques.\n- Caméras avant et arrière intégrées pour les applications et la réalité augmentée.\n- Connectivité Wi-Fi pour le jeu en ligne, le PlayStation Store et la lecture à distance.\n- Console livrée complète en boîte d'origine avec son adaptateur secteur officiel et son câble de charge.",
            'specifications': {
                'Marque': 'Sony Interactive Entertainment',
                'Modèle': 'PlayStation Vita (PS Vita Wi-Fi)',
                'Écran': '5 pouces tactile capacitif multipoint 16:9',
                'Contrôles': 'Double stick analogique, croix directionnelle, touches d\'action, gâchettes L/R, pavé tactile arrière',
                'Connectivité': 'Wi-Fi IEEE 802.11b/g/n, Bluetooth 2.1+EDR',
                'Audio': 'Haut-parleurs stéréo intégrés + prise casque mini-jack 3.5mm',
                'État': 'Console authentique complète en boîte avec chargeur',
                'Garantie': 'Garantie de test Onizuka Shop',
            }
        },
        'images': [
            'ps-vita-sony-wifi-boite.webp',
            'ps-vita-sony-wifi-pack-accessoires.webp',
        ]
    },
    {
        'data': {
            'name': "Duo Tables Basses Design Plateau Marbre Vert Veiné Carré Bords Arrondis & Table Ronde d'Appoint",
            'sku': 'DUO-TABLES-BASSES-MARBRE-VERT-165K',
            'brand_slug': 'milano',
            'category_slug': 'le-salon-sejour',
            'price': 165000,
            'stock': 5,
            'short_description': "Ensemble duo de tables basses contemporaines : grande table basse carrée à bords arrondis avec plateau en marbre vert forêt veiné et double tiroir traversant + table d'appoint ronde noire assortie.",
            'description': "Sublimez votre salon avec ce somptueux duo de tables basses alliant noblesse minérale et élégance contemporaine.\nLa table principale séduit par son plateau carré aux angles adoucis en véritable marbre vert impérial aux veinures naturelles d'une beauté saisissante. Elle est complétée par une table satellite ronde noire au piétement cylindrique sculpté, créant une harmonie asymétrique très tendance.\n\nPoints forts :\n- Plateau en marbre massif poli vert forêt veiné, résistant à la chaleur, aux taches et facile à nettoyer.\n- Structure basse carrée à coins galbés intégrant 2 grands tiroirs coulissants traversants pour ranger télécommandes, revues et accessoires de salon.\n- Façades ajourées façon claustra d'ébénisterie sur fond bois pour une signature visuelle luxueuse.\n- Table d'appoint ronde noire autonome pouvant être juxtaposée ou utilisée séparément en bout de canapé.",
            'specifications': {
                'Composition': '1 Grande table basse carrée bords arrondis + 1 Table d\'appoint ronde',
                'Plateau principal': 'Véritable marbre vert forêt veiné poli miroir',
                'Table d\'appoint': 'Bois laqué noir satiné sur colonne cylindrique',
                'Rangements': '2 tiroirs coulissants discrets intégrés dans la table carrée',
                'Finitions': 'Façades ajourées bois et laque noire premium',
                'Garantie': '2 ans certifié',
            }
        },
        'images': [
            'duo-tables-basses-marbre-vert-ambiance.webp',
            'duo-tables-basses-marbre-vert-face.webp',
            'duo-tables-basses-marbre-vert-tiroirs-ouverts.webp',
        ]
    },
    {
        'data': {
            'name': 'Réfrigérateur Bar Compact NS 90 Litres 1 Porte avec Serrure Sécurisée (Finition Inox & Café)',
            'sku': 'FRIGO-BAR-NS-90L-1PORTE-82K',
            'brand_slug': 'ns',
            'category_slug': 'refrigerateurs-congelateurs',
            'price': 82500,
            'stock': 10,
            'short_description': "Réfrigérateur bar compact NS 90L 1 porte avec serrure de verrouillage à clé, compartiment freezer intérieur, clayettes réglables et finition moderne inox brossé café.",
            'description': "Le réfrigérateur bar NS 90 Litres est le choix par excellence pour équiper les chambres à coucher, studios, bureaux professionnels, hôtels et résidences.\nTrès silencieux et peu énergivore, il permet de garder boissons fraîches, fruits, canettes et snacks à température idéale.\n\nPoints forts :\n- Capacité brute utile de 90 Litres avec aménagement intérieur optimisé.\n- Serrure de sécurité à clé située au bas de la porte pour protéger vos boissons et aliments.\n- Compartiment freezer supérieur intégré pour glaçons et mini-congélation rapide.\n- Balconnets de contre-porte accueillant bouteilles d'eau, jus et canettes.\n- Clayettes modulables et bac à légumes transparent inclus.\n- Finition élégante café/inox brossé avec étiquette énergie A+ et compresseur tropicalisé.",
            'specifications': {
                'Marque': 'NS Réfrigérateur',
                'Modèle': 'NS 90 Bar Single Door',
                'Capacité': '90 Litres',
                'Porte': '1 porte réversible avec poignée intégrée',
                'Sécurité': 'Serrure à clé extérieure en bas de porte',
                'Équipements': 'Freezer à glaçons + Balconnets + Clayettes',
                'Efficacité énergétique': 'Classe A+ / Faible consommation',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'refrigerateur-bar-ns-90l-1porte-face.webp',
        ]
    },
    # 12. Bureau 120cm Turquoise / Bois avec Tiroirs et Serrure à Clé
    {
        'data': {
            'name': "Bureau de Travail Compact 120cm avec Tiroirs & Serrure à Clé (Finitions Noyer & Chêne Clair)",
            'sku': 'BUR-120CM-TURQ-BOIS',
            'category_slug': 'bureaux-salons-attente',
            'brand_slug': 'mobilier-onizouka',
            'price': 80000,
            'sale_price': None,
            'stock': 10,
            'is_featured': True,
            'is_new': True,
            'short_description': "Bureau professionnel compact 120cm ultra-fonctionnel avec tiroirs coulissants et serrure sécurisée à clé. Idéal pour bureau, télétravail ou chambre.",
            'description': """<h3>Un Bureau Compact, Robuste et Sécurisé de 120 cm</h3>
<p>Ce bureau de travail de <strong>120 cm de largeur</strong> allie compacité et praticité optimale pour tous vos besoins professionnels ou personnels à domicile et en entreprise.</p>
<h4>Points Forts & Fonctionnalités :</h4>
<ul>
    <li><strong>Rangements multiples :</strong> Tiroir central sous plan de travail + caisson latéral avec 3 tiroirs coulissants spacieux ou porte battante selon modèle.</li>
    <li><strong>Sécurité garantie :</strong> Équipé d'une serrure à clé sur le tiroir supérieur pour protéger vos dossiers confidentiels, argent ou matériel précieux.</li>
    <li><strong>Finitions élégantes :</strong> Disponible en bois chaud noyer/teck ou en chêne clair scandinave avec chants renforcés pour une durabilité maximale.</li>
    <li><strong>Ergonomie de travail :</strong> Surface spacieuse pour écran d'ordinateur, clavier, sous-main et classeurs avec passe-câbles intégré.</li>
</ul>""",
            'specifications': {
                'Type': 'Bureau de travail compact / Informatique',
                'Dimensions': '120 cm (L) x 60 cm (P) x 75 cm (H)',
                'Matériau': 'Mélaminé haute densité résistant aux rayures et à l\'humidité',
                'Rangements': 'Grand tiroir central + caisson 3 tiroirs ou porte battante',
                'Sécurité': 'Serrure intégrée avec jeu de clés',
                'Finitions': 'Noyer / Acajou et Chêne Clair Scandinave',
                'Poignées': 'Métalliques profilées chromées',
                'Garantie': '1 an Onizouka Shop',
            }
        },
        'images': [
            'bureau-120cm-tiroirs-cle-acajou.webp',
            'bureau-120cm-porte-tiroirs-chene.webp',
        ]
    },
    # 13. Cuisinière à Gaz 4 Feux 60x60cm Smart Technology
    {
        'data': {
            'name': "Cuisinière à Gaz 4 Feux 60x60cm Smart Technology (Four Multifonction, Tournebroche & Allumage Électronique)",
            'sku': 'CUIS-SMART-6060-4F',
            'category_slug': 'cuisinieres-cuisson',
            'brand_slug': 'smart-technology',
            'price': 195000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Cuisinière à gaz 4 feux 60x60cm Smart Technology tout équipée : four multifonction grande capacité, tournebroche rôtissoire, allumage électronique et couvercle en verre.",
            'description': """<h3>La Cuisinière Complète Smart Technology 60x60cm pour Votre Cuisine</h3>
<p>Préparez tous vos repas de famille en toute simplicité avec la cuisinière à gaz <strong>Smart Technology 4 feux format standard 60x60 cm</strong>. Complète et robuste, elle offre une expérience culinaire professionnelle à domicile.</p>
<h4>Équipements & Performances :</h4>
<ul>
    <li><strong>Table de cuisson 4 feux :</strong> Brûleurs haute efficacité offrant une répartition homogène de la chaleur pour cuire rapidement vos plats.</li>
    <li><strong>Allumage électronique :</strong> Allumez instantanément vos feux sans briquet ni allumettes d'un simple geste.</li>
    <li><strong>Four multifonction grande capacité :</strong> Idéal pour vos gratins, gâteaux et rôtis avec réglage précis de la température.</li>
    <li><strong>Tournebroche intégré :</strong> Système de rôtissoire motorisé pour des poulets rôtis croustillants et dorés à souhait.</li>
    <li><strong>Accessoires inclus :</strong> Grille de four métallique robuste et plateau lèchefrite émaillé haute température.</li>
    <li><strong>Couvercle en verre trempé :</strong> Protège votre mur des éclaboussures en position ouverte et sert de plan de travail fermé.</li>
    <li><strong>Design moderne :</strong> Façade élégante avec film protecteur bleu turquoise et porte double vitrage miroir isolant.</li>
</ul>""",
            'specifications': {
                'Marque': 'Smart Technology',
                'Modèle': 'Cuisinière Gaz 60x60cm Complète',
                'Dimensions': '60 cm x 60 cm x 85 cm',
                'Nombre de feux': '4 brûleurs à gaz haute performance',
                'Allumage': 'Électronique automatique intégré',
                'Four': 'Four à gaz multifonction grande capacité',
                'Rôtissoire': 'Tournebroche motorisé inclus',
                'Accessoires': 'Grille de cuisson chromée + Plateau lèchefrite',
                'Couvercle': 'Verre trempé transparent rabattable',
                'Sécurité': 'Porte four double vitrage isolant & pieds réglables',
                'Garantie': '1 an certifié',
            }
        },
        'images': [
            'cuisiniere-gaz-4feux-60x60-smart-technology.webp',
        ]
    },
    # 14. Réfrigérateur Combiné Roch RFR-320DB-i 253 Litres
    {
        'data': {
            'name': "Réfrigérateur Combiné Inox Roch RFR-320DB-i 253 Litres (Congélateur Bas 4 Tiroirs & Serrure)",
            'sku': 'REF-ROCH-RFR320DBI-253L',
            'category_slug': 'refrigerateurs-combines',
            'brand_slug': 'roch',
            'price': 275000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Réfrigérateur combiné 2 portes Roch RFR-320DB-i 253L avec congélateur inférieur à 4 tiroirs transparents, technologie Nature Fresh et serrure à clé.",
            'description': """<h3>Le Réfrigérateur Combiné Parfait pour la Famille : Roch RFR-320DB-i 253L</h3>
<p>Alliant une grande capacité de conservation de <strong>253 Litres</strong> et un design moderne en inox métallisé, le réfrigérateur combiné <strong>Roch RFR-320DB-i</strong> est pensé pour préserver toute la fraîcheur de vos aliments sous le climat tropical malien.</p>
<h4>Points Forts & Équipements :</h4>
<ul>
    <li><strong>Configuration ergonomique combinée :</strong> Partie réfrigérateur en haut à hauteur des yeux pour un accès immédiat à vos plats quotidiens et boissons fraîches.</li>
    <li><strong>Congélateur bas 4 tiroirs :</strong> 4 compartiments tiroirs transparents coulissants facilitant le rangement méthodique et sans odeur de vos viandes, poissons et surgelés.</li>
    <li><strong>Technologie Nature Fresh :</strong> Régulation thermique optimale et maintien d'un taux d'humidité idéal pour garder vos fruits et légumes croquants plus longtemps.</li>
    <li><strong>Serrure à clé sécurisée :</strong> Serrure intégrée pour protéger le contenu de votre appareil en toute tranquillité.</li>
    <li><strong>Finition Inox Silver haut de gamme :</strong> Revêtement moderne résistant aux rayures et traces de doigts, facile à nettoyer.</li>
    <li><strong>Conception tropicalisée :</strong> Moteur haute performance tropicalisé adapté aux températures estivales de Bamako avec faible consommation électrique.</li>
</ul>""",
            'specifications': {
                'Marque': 'Roch',
                'Modèle': 'RFR-320DB-i',
                'Capacité brute': '253 Litres',
                'Type': 'Réfrigérateur Combiné 2 Portes',
                'Disposition': 'Réfrigérateur supérieur / Congélateur inférieur',
                'Technologie': 'Nature Fresh / Froid homogène',
                'Compartiment congélateur': '4 tiroirs transparents coulissants',
                'Sécurité': 'Serrure intégrée avec clé',
                'Éclairage': 'LED intégrée haute luminosité',
                'Finition': 'Gris Inox Silver métallisé',
                'Classe climatique': 'Tropicalisé Classe T (haute résistance)',
                'Garantie': '12 mois certifiée Roch',
            }
        },
        'images': [
            'refrigerateur-combine-roch-rfr-320db-i-253l-ferme.webp',
            'refrigerateur-combine-roch-rfr-320db-i-253l-ouvert.webp',
        ]
    },
]

def main():
    print("=== DÉBUT IMPORT LOT 27 (14 PRODUITS) ===")
    media_dir = os.path.join(settings.MEDIA_ROOT, 'products')
    os.makedirs(media_dir, exist_ok=True)

    for item in ITEMS:
        d = item['data']
        # Marque
        brand_slug = d.pop('brand_slug')
        brand_name = brand_slug.replace('-', ' ').title()
        brand, _ = Brand.objects.get_or_create(
            slug=brand_slug,
            defaults={'name': brand_name}
        )

        # Catégorie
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

        # Gestion des images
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

    print(f"\n=== LOT 27 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")

if __name__ == '__main__':
    from django.conf import settings
    main()
