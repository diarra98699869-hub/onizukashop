"""
Script d'importation autonome pour le Lot 13 (Électroménager, Froid, Audio, Cuisson & TV)
Compatible SQLite local et PostgreSQL en production (o2switch).
Règles strictes :
- Prix 100% nets en FCFA entiers sans décimales.
- Aucun faux prix barré ni pourcentage promo inventé.
- Création/récupération idempotente des Catégories, Marques, Produits et Images.
"""
import os
import sys
from pathlib import Path

# Configurer l'environnement Django
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Category, Brand, Product, ProductImage

def run_import():
    print("=" * 60)
    print("DÉMARRAGE DE L'IMPORTATION DU LOT 13 (ONIZUKA SHOP)")
    print("=" * 60)

    # 1. Catégories & Marques nécessaires
    categories_def = {
        'audio-enceintes-bluetooth': {'name': 'Audio & Enceintes Bluetooth', 'parent': None},
        'vitrines-refrigerees': {'name': 'Vitrines Réfrigérées', 'parent': 'refrigerateurs-congelateurs'},
        'cuisinieres-cuisson': {'name': 'Cuisinières & Cuisson', 'parent': 'electromenager-cuisine'},
        'electromenager-cuisine': {'name': 'Électroménager & Cuisine', 'parent': None},
        'climatiseurs': {'name': 'Climatiseurs & Brasseurs d\'Air', 'parent': 'climatisation'},
        'congelateurs-verticaux': {'name': 'Congélateurs Verticaux', 'parent': 'refrigerateurs-congelateurs'},
        'televiseurs': {'name': 'Téléviseurs & Smart TV', 'parent': None},
    }

    category_map = {}
    for slug, meta in categories_def.items():
        cat = Category.objects.filter(slug=slug).first()
        if not cat:
            parent_cat = None
            if meta['parent']:
                parent_cat = Category.objects.filter(slug=meta['parent']).first()
            cat = Category.objects.create(name=meta['name'], slug=slug, parent=parent_cat)
            print(f"[Catégorie Créée] {cat.name}")
        category_map[slug] = cat

    brands_def = {
        'newvew': 'Newvew',
        'pearl': 'Pearl',
        'roch': 'Roch',
        'smart-technology': 'Smart Technology',
    }

    brand_map = {}
    for slug, name in brands_def.items():
        b = Brand.objects.filter(slug=slug).first()
        if not b:
            b = Brand.objects.create(name=name, slug=slug)
            print(f"[Marque Créée] {b.name}")
        brand_map[slug] = b

    # 2. Liste complète des produits du Lot 13
    products_data = [
        # --- 1. Audio / Enceinte Newvew ---
        {
            'sku': 'AUDIO-NEWVEW-NV9254-3K5',
            'name': 'Mini Haut-Parleur Sans Fil Newvew NV-9254 - RGB, Bluetooth, Radio FM & Carte TF 5W',
            'category_slug': 'audio-enceintes-bluetooth',
            'brand_slug': 'newvew',
            'price': 3500,
            'sale_price': None,
            'stock': 100,
            'short_description': 'Mini enceinte nomade compacte Newvew NV-9254 de 5W avec jeu de lumière LED RGB tournant, connectivité Bluetooth sans fil, radio FM et lecteur carte TF micro-SD.',
            'description': """Le mini haut-parleur sans fil Newvew NV-9254 offre une expérience audio surprenante dans un format ultra-compact de poche. Conçu avec une finition élégante ornée d'un liseré doré premium, il intègre un jeu de lumières LED multicolores Flashing RGB qui pulse au rythme de votre musique.

Doté d'une connectivité sans fil Bluetooth stable, d'un tuner Radio FM intégré pour suivre vos émissions favorites à Bamako, et d'un lecteur de carte mémoire micro-SD TF, il vous accompagne dans tous vos déplacements, au bureau, à domicile ou lors de vos sorties. Sa batterie rechargeable 400 mAh garantit des heures d'écoute en toute liberté.""",
            'specifications': {
                'Modèle': 'NV-9254',
                'Puissance audio': '5 Watts RMS',
                'Connectivité sans fil': 'Bluetooth haute fidélité',
                'Lecteur audio': 'Radio FM + Port Carte mémoire Micro-SD TF',
                'Effets lumineux': 'Flashing RGB Light (LED multicolores dynamiques)',
                'Batterie intégrée': '3.7V / 400 mAh rechargeable via Micro-USB',
                'Dimensions': '68 x 57 x 71 mm (format boule de poche)',
                'Garantie': 'Garantie boutique Onizuka Grand Marché de Bamako',
            },
            'images': [
                {'path': 'products/mini-haut-parleur-newvew-nv9254-rgb-5w-face.webp', 'alt': 'Mini Haut-Parleur Sans Fil Newvew NV-9254 5W RGB', 'is_primary': True},
                {'path': 'products/mini-haut-parleur-newvew-nv9254-rgb-specs.webp', 'alt': 'Caractéristiques techniques enceinte Newvew NV-9254', 'is_primary': False},
            ]
        },

        # --- 2. Vitrines Réfrigérées PEARL (4 modèles) ---
        {
            'sku': 'CONG-VIT-PEARL-PIF2107-150L',
            'name': 'Congélateur Vitrine Horizontale Pearl PIF-2107 - 150 Litres Verre Bombé',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'pearl',
            'price': 205000,
            'sale_price': None,
            'stock': 15,
            'short_description': 'Vitrine de congélation horizontale Pearl 150L avec couvercles coulissants en verre trempé bombé panoramique, idéale pour glaces, crèmes et boissons fraîches.',
            'description': """Le congélateur vitrine Pearl PIF-2107 d'une capacité de 150 litres est spécialement pensé pour les commerces, supérettes, cafétérias et glaciers. Ses doubles vitres coulissantes athermiques en verre bombé garantissent une visibilité parfaite des produits surgelés tout en maintenant un froid intense et constant.

Équipé d'un compresseur tropicalisé résistant aux chaleurs de Bamako, il assure une congélation rapide et homogène avec une consommation électrique maîtrisée. Livré avec paniers de présentation et roulettes robustes pour un déplacement facile dans votre boutique.""",
            'specifications': {
                'Modèle': 'PIF-2107',
                'Capacité brute': '150 Litres',
                'Type de vitrage': 'Verre trempé bombé coulissant anti-condensation',
                'Refroidissement': 'Froid statique négatif renforcé (tropicalisé)',
                'Équipements': 'Paniers filaires métalliques inclus, serrure à clé, roulettes',
                'Alimentation': '220-240V / 50Hz',
                'Utilisation': 'Commerce, glaces, crèmes glacées, surgelés, boissons',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-pearl-pif2107-150l.webp', 'alt': 'Congélateur Vitrine Pearl PIF-2107 150 Litres', 'is_primary': True},
            ]
        },
        {
            'sku': 'CONG-VIT-PEARL-PIF3250-220L',
            'name': 'Congélateur Vitrine Horizontale Pearl PIF-3250 - 220 Litres Verre Bombé',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'pearl',
            'price': 297000,
            'sale_price': None,
            'stock': 12,
            'short_description': 'Vitrine négative horizontale Pearl 220L à vitrage bombé coulissant, paniers de rangement et compresseur tropicalisé renforcé pour commerce et alimentation.',
            'description': """Le modèle Pearl PIF-3250 offre une capacité généreuse de 220 litres pour exposer et préserver vos glaces, esquimaux, volailles et viandes surgelées. Son design attrayant avec habillage glacier stimule les achats d'impulsion dans votre commerce.

Sa cuve intérieure en aluminium gaufré facile à nettoyer et ses parois isolantes épaisses assurent une excellente rétention thermique, même en cas de coupure de courant. Thermostat mécanique frontal ajustable pour un contrôle précis de la température.""",
            'specifications': {
                'Modèle': 'PIF-3250',
                'Capacité brute': '220 Litres',
                'Type de vitrage': 'Verre bombé panoramique coulissant haute isolation',
                'Cuve intérieure': 'Aluminium gaufré sanitaire résistant',
                'Isolation': 'Mousse polyuréthane haute densité sans CFC',
                'Accessoires': 'Paniers suspendus modulables, roulettes renforcées',
                'Classe climatique': 'T (Tropicalisé spécial climat chaud)',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-pearl-pif3250-220l.webp', 'alt': 'Congélateur Vitrine Pearl PIF-3250 220 Litres', 'is_primary': True},
            ]
        },
        {
            'sku': 'CONG-VIT-PEARL-PIF4240-320L',
            'name': 'Congélateur Vitrine Horizontale Pearl PIF-4240 - 320 Litres Verre Bombé Grand Format',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'pearl',
            'price': 360000,
            'sale_price': None,
            'stock': 10,
            'short_description': 'Grande vitrine réfrigérée Pearl 320L avec couvercles coulissants verre bombé, compresseur haute performance et isolation renforcée pour supermarchés et glaciers.',
            'description': """Avec ses 320 litres, la vitrine Pearl PIF-4240 est le choix incontournable pour les commerçants exigeants nécessitant un volume important d'exposition marchande. Sa large ouverture à vitres coulissantes bombées facilite l'accès pour les clients et le réapprovisionnement par le personnel.

Doté d'un groupe réfrigérant puissant et silencieux adapté aux climats sahéliens, il maintient une température de congélation constante pour garantir la fraîcheur et la sécurité alimentaire de vos produits.""",
            'specifications': {
                'Modèle': 'PIF-4240',
                'Capacité brute': '320 Litres',
                'Format': 'Bahut horizontal vitré commercial grand format',
                'Vitres': 'Double vitrage bombé coulissant traité anti-UV et anti-buée',
                'Thermostat': 'Réglable en façade avec voyants de fonctionnement',
                'Dégivrage': 'Drain de vidange pratique pour évacuation facile',
                'Garantie': 'Garantie Onizuka Shop avec service après-vente',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-pearl-pif4240-320l.webp', 'alt': 'Congélateur Vitrine Pearl PIF-4240 320 Litres Grand Format', 'is_primary': True},
            ]
        },
        {
            'sku': 'CONG-VIT-PEARL-PIF7030-518L',
            'name': 'Congélateur Vitrine Horizontale Pearl PIF-7030 - 518 Litres Géant Commercial',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'pearl',
            'price': 499000,
            'sale_price': None,
            'stock': 8,
            'short_description': 'Vitrine congélateur géante Pearl 518L pour usage professionnel intensif, supermarchés, glaciers et poissonneries à Bamako.',
            'description': """Le congélateur vitrine géant Pearl PIF-7030 offre une capacité colossale de 518 litres. Conçu pour les professionnels du commerce alimentaire, supérettes, grossistes et poissonneries, ce meuble froid impressionnant offre une surface d'exposition maximale pour doper vos ventes.

Sa technologie de réfrigération industrielle assure une descente rapide en température et une conservation irréprochable de gros volumes de produits surgelés. Robuste, durable et monté sur roulettes professionnelles haute résistance pour une grande mobilité.""",
            'specifications': {
                'Modèle': 'PIF-7030',
                'Capacité brute': '518 Litres',
                'Type': 'Vitrine horizontale négative géante professionnelle',
                'Vitrines': 'Couvercles coulissants panoramiques bombés haute visibilité',
                'Compresseur': 'Compresseur renforcé haute capacité Tropicalisé',
                'Structure': 'Carrosserie acier traité anticorrosion avec pare-chocs de protection',
                'Paniers': 'Multiples paniers de rangement haute charge inclus',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-pearl-pif7030-518l.webp', 'alt': 'Congélateur Vitrine Pearl PIF-7030 518 Litres Géant Commercial', 'is_primary': True},
            ]
        },

        # --- 3. Vitrines Réfrigérées ROCH (3 modèles) ---
        {
            'sku': 'CONG-VIT-ROCH-RIS470-378L',
            'name': 'Congélateur Vitrine Horizontale Roch RIS-470 - 378 Litres Verre Coulissant',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'roch',
            'price': 345000,
            'sale_price': None,
            'stock': 12,
            'short_description': 'Vitrine réfrigérée horizontale Roch 378L modèle RIS-470 (RIR-470) avec vitrage panoramique coulissant, design glacier et compresseur tropicalisé puissant.',
            'description': """La vitrine horizontale de congélation Roch RIS-470 (RIR-470) combine 378 litres d'espace utile avec une esthétique commerciale soignée aux motifs de crèmes glacées. Ses portes coulissantes en verre trempé offrent une glisse fluide et une isolation hermétique parfaite.

Équipée d'un moteur Roch tropicalisé réputé pour sa durabilité et sa faible consommation énergétique, elle assure une conservation optimale de tous vos produits surgelés à Bamako.""",
            'specifications': {
                'Modèle': 'RIS-470 / RIR-470',
                'Capacité brute': '378 Litres',
                'Vitres': 'Coulissantes en verre bombé transparent athermique',
                'Thermostat': 'Mécanique avec affichage et régulation facile',
                'Paniers': 'Paniers de présentation métal inclus',
                'Mobilité': '4 roulettes solides intégrées pour déplacement aisé',
                'Marque': 'Roch - Live Smarter',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-roch-ris470-378l.webp', 'alt': 'Congélateur Vitrine Roch RIS-470 378 Litres', 'is_primary': True},
            ]
        },
        {
            'sku': 'CONG-VIT-ROCH-RIS570-458L',
            'name': 'Congélateur Vitrine Horizontale Roch RIS-570 - 458 Litres Verre Coulissant',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'roch',
            'price': 385000,
            'sale_price': None,
            'stock': 10,
            'short_description': 'Vitrine congélateur grand volume Roch 458L RIS-570 avec portes coulissantes vitrées, éclairage LED et clayettes paniers grande contenance.',
            'description': """Le congélateur bahut vitré Roch RIS-570 propose 458 litres de volume de stockage commercial. Idéal pour présenter glaces, desserts, viandes et poissons dans des conditions d'hygiène et de conservation irréprochables.

Ses parois à isolation ultra-dense garantissent une conservation du froid prolongée en cas de coupure de courant. Les paniers suspendus permettent d'organiser facilement les différentes gammes d'articles pour un service rapide et efficace.""",
            'specifications': {
                'Modèle': 'RIS-570',
                'Capacité brute': '458 Litres',
                'Vitrage': 'Double verre athermique bombé coulissant',
                'Éclairage': 'Éclairage intérieur valorisant les produits exposés',
                'Paniers': 'Paniers de séparation haute résistance inclus',
                'Cuve': 'Revêtement intérieur facile à désinfecter et à nettoyer',
                'Tropicalisation': 'Adapté aux climats chauds jusqu\'à +43°C',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-roch-ris570-458l.webp', 'alt': 'Congélateur Vitrine Roch RIS-570 458 Litres', 'is_primary': True},
            ]
        },
        {
            'sku': 'CONG-VIT-ROCH-RIS670-538L',
            'name': 'Congélateur Vitrine Horizontale Roch RIS-670 - 538 Litres Grand Format Professionnel',
            'category_slug': 'vitrines-refrigerees',
            'brand_slug': 'roch',
            'price': 465000,
            'sale_price': None,
            'stock': 8,
            'short_description': 'Très grande vitrine réfrigérée Roch 538L modèle RIS-670 (RIR-670), parfaite pour supérettes, boutiques, glaciers et restaurants à Bamako.',
            'description': """Le fleuron des vitrines de congélation Roch : le modèle RIS-670 / RIR-670 développe une capacité géante de 538 litres. Idéal pour les gros volumes marchands, il valorise vos produits surgelés auprès de votre clientèle tout en maintenant une température négative homogène.

Sa conception robuste résiste aux chocs quotidiens en magasin, et son groupe compresseur haute efficacité réduit la facture d'électricité tout en garantissant des performances frigorifiques de premier ordre.""",
            'specifications': {
                'Modèle': 'RIS-670 / RIR-670',
                'Capacité brute': '538 Litres',
                'Type': 'Vitrine négative grand format professionnel',
                'Vitrage': 'Portes vitrées coulissantes panoramiques trempées',
                'Sécurité': 'Serrure à clé intégrée',
                'Drainage': 'Bouchon de dégivrage avec écoulement direct',
                'Garantie': 'Garantie intégrale Onizuka Shop Bamako',
            },
            'images': [
                {'path': 'products/congelateur-vitrine-roch-ris670-538l.webp', 'alt': 'Congélateur Vitrine Roch RIS-670 538 Litres', 'is_primary': True},
            ]
        },

        # --- 4. Cuisinière Smart Technology 50x50 cm ---
        {
            'sku': 'CUIS-SMART-50X50-STC5050S',
            'name': 'Cuisinière à Gaz Smart Technology 50x50 cm STC-5050S - 4 Feux & Four Miroir Silver',
            'category_slug': 'cuisinieres-cuisson',
            'brand_slug': 'smart-technology',
            'price': 80000,
            'sale_price': None,
            'stock': 20,
            'short_description': 'Cuisinière à gaz 4 feux Smart Technology format compact 50x50cm, finition silver métallisée avec couvercle verre fumé et porte de four miroir panoramique.',
            'description': """La cuisinière à gaz Smart Technology STC-5050S allie compacité et performance culinaire. Avec ses dimensions de 50x50 cm, elle s'intègre harmonieusement dans toutes les cuisines de Bamako tout en offrant 4 feux vifs à allumage rapide.

Elle dispose d'une superbe finition argentée silver avec une porte de four en verre miroir réfléchissant et d'un couvercle supérieur en verre trempé fumé. Le four à gaz spacieux permet de réaliser rôtis, gâteaux et gratins avec une cuisson dorée et homogène.""",
            'specifications': {
                'Modèle': 'STC-5050S (Collection New 2025)',
                'Dimensions': '50 x 50 x 85 cm (Format compact optimisé)',
                'Nombre de feux': '4 brûleurs à gaz haute efficacité',
                'Finition': 'Silver métallisé avec porte de four miroir panoramique',
                'Couvercle': 'Verre trempé fumé protecteur',
                'Four': 'Four à gaz avec grille et lèchefrite incluses',
                'Poids net': '22.5 kg',
            },
            'images': [
                {'path': 'products/cuisiniere-gaz-smart-technology-50x50-stc5050s.webp', 'alt': 'Cuisinière à Gaz Smart Technology 50x50 cm STC-5050S', 'is_primary': True},
            ]
        },

        # --- 5. Micro-Ondes 20 Litres Smart Technology ---
        {
            'sku': 'MO-SMART-20L-STMW20WB',
            'name': 'Four Micro-Ondes 20 Litres Smart Technology STMW-20WB - Noir Finition Miroir',
            'category_slug': 'electromenager-cuisine',
            'brand_slug': 'smart-technology',
            'price': 48500,
            'sale_price': None,
            'stock': 25,
            'short_description': 'Four micro-ondes 20 litres compact Smart Technology avec contrôle mécanique précis à 2 boutons rotatifs, 5 niveaux de puissance et fonction décongélation rapide.',
            'description': """Le four à micro-ondes Smart Technology STMW-20WB de 20 litres est l'appareil indispensable pour réchauffer, décongeler et cuire vos plats en un temps record. Sa façade noire laquée avec porte miroir apporte une touche de modernité immédiate à votre cuisine.

Son panneau de commande mécanique à deux molettes rotatives offre une simplicité d'utilisation remarquable : réglez l'un des 5 niveaux de puissance et la durée jusqu'à 35 minutes. Il intègre un plateau tournant en verre garantissant une répartition thermique parfaite.""",
            'specifications': {
                'Modèle': 'STMW-20WB (New 2025)',
                'Capacité': '20 Litres',
                'Commandes': 'Contrôle manuel ergonomique à 2 boutons rotatifs',
                'Puissance': '5 niveaux de puissance ajustables',
                'Minuteur': 'Jusqu\'à 35 minutes avec signal sonore de fin de cuisson',
                'Fonctions spéciales': 'Décongélation rapide au poids et au temps',
                'Intérieur': 'Cavité peinte en gris facile à nettoyer avec plateau tournant en verre',
            },
            'images': [
                {'path': 'products/micro-ondes-20l-smart-technology-stmw20wb.webp', 'alt': 'Four Micro-Ondes 20L Smart Technology STMW-20WB', 'is_primary': True},
            ]
        },

        # --- 6. Ventilateur Rechargeable Smart Technology 16" ---
        {
            'sku': 'VENT-RECH-SMART-16P-STV673',
            'name': 'Ventilateur Rechargeable 16 Pouces Smart Technology STV-673 - Batterie, Veilleuse LED & Port USB',
            'category_slug': 'climatisation',
            'brand_slug': 'smart-technology',
            'price': 25000,
            'sale_price': None,
            'stock': 40,
            'short_description': 'Ventilateur sur pied rechargeable 16 pouces Smart Technology avec 5 pales aérodynamiques, 3 vitesses, veilleuse LED puissante intégrée et port USB chargeur téléphone lors des délestages.',
            'description': """Restez toujours au frais même en cas de coupure de courant grâce au ventilateur sur pied rechargeable Smart Technology STV-673 (modèle Vantilo 2pec rechargeable). Équipé d'une hélice à 5 pales bleues aérodynamiques de 16 pouces, il diffuse un souffle d'air puissant et silencieux dans toute la pièce.

Il intègre une batterie rechargeable haute capacité, un spot veilleuse LED lumineux pour vous éclairer la nuit, et un port USB permettant de recharger votre smartphone en cas d'urgence. Hauteur réglable et tête oscillante à 90°.""",
            'specifications': {
                'Modèle': 'STV-673 (Vantilo rechargeable 16")',
                'Diamètre des pales': '16 Pouces (40 cm) - 5 pales profilées',
                'Vitesses': '3 vitesses de ventilation réglables',
                'Alimentation': 'Batterie rechargeable haute autonomie + Secteur 220V',
                'Éclairage intégré': 'Veilleuse LED puissante sur le mât',
                'Port USB': 'Sortie USB 5V pour charger téléphone portable et petits appareils',
                'Oscillation': 'Oscillation automatique gauche/droite et inclinaison verticale',
            },
            'images': [
                {'path': 'products/ventilateur-rechargeable-smart-technology-16p-stv673.webp', 'alt': 'Ventilateur Rechargeable 16 Pouces Smart Technology STV-673', 'is_primary': True},
            ]
        },

        # --- 7. Cuisinière PEARL Tout Inox 4 Feux ---
        {
            'sku': 'CUIS-PEARL-INOX-4FEUX-98K',
            'name': 'Cuisinière à Gaz Pearl Tout Inox 4 Feux - Four Grande Capacité avec Porte Miroir',
            'category_slug': 'cuisinieres-cuisson',
            'brand_slug': 'pearl',
            'price': 98500,
            'sale_price': None,
            'stock': 15,
            'short_description': 'Cuisinière à gaz 4 feux Pearl haut de gamme avec plateau de cuisson et habillage tout inox brossé, abattant verre transparent et porte de four miroir luxueuse.',
            'description': """La cuisinière à gaz Pearl Tout Inox incarne le raffinement et la durabilité pour votre cuisine. Sa table de travail en acier inoxydable massif résiste à la chaleur, aux éclaboussures et aux rayures pour un nettoyage instantané.

Elle est équipée de 4 brûleurs gaz haute performance offrant une flamme bleue vigoureuse et régulière, idéale pour cuisiner rapidement tous les plats maliens et internationaux. Son grand four vitré avec porte miroir panoramique garantit des cuissons au four parfaites (poulet rôti, poissons braisés, gratins).""",
            'specifications': {
                'Marque': 'Pearl',
                'Matériau carrosserie': 'Acier inoxydable brossé tout inox anticorrosion',
                'Brûleurs': '4 feux gaz à commandes indépendantes avec manettes argentées',
                'Abattant supérieur': 'Couvercle en verre trempé transparent bordé',
                'Porte du four': 'Façade en verre miroir panoramique avec poignée ergonomique inox',
                'Four': 'Four à gaz spacieux avec sole et voûte, grille émaillée et lèchefrite',
                'Pieds': 'Pieds de nivellement réglables',
            },
            'images': [
                {'path': 'products/cuisiniere-gaz-pearl-inox-4feux-four-miroir.webp', 'alt': 'Cuisinière à Gaz Pearl Tout Inox 4 Feux', 'is_primary': True},
            ]
        },

        # --- 8. Congélateur Vertical Smart Technology 300 Litres Inox ---
        {
            'sku': 'CONG-VERT-SMART-300L-INOX',
            'name': 'Congélateur Vertical Armoire Smart Technology 300 Litres - 6 Compartiments Inox Brossé avec Serrure',
            'category_slug': 'congelateurs-verticaux',
            'brand_slug': 'smart-technology',
            'price': 255000,
            'sale_price': None,
            'stock': 12,
            'short_description': 'Grand congélateur armoire vertical 300 litres Smart Technology en inox brossé avec 6 compartiments à clayettes perforées réfrigérantes, serrure à clé et faible consommation.',
            'description': """Profitez d'une organisation optimale de vos surgelés grâce au congélateur vertical armoire Smart Technology de 300 litres. Fini de chercher au fond d'un bac : son aménagement intérieur comprend 6 compartiments équipés de clayettes réfrigérantes à haute transmission thermique et d'un bac tiroir transparent en partie basse.

Sa superbe porte en inox brossé argenté avec poignée intégrée et serrure à clé protège vos denrées avec élégance et sécurité. Conçu selon les normes européennes EU Quality et tropicalisé pour Bamako, il assure un froid intense constant tout en réduisant votre facture d'électricité.""",
            'specifications': {
                'Capacité nette': '300 Litres',
                'Format': 'Armoire verticale 1 porte battante réversible',
                'Agencement': '6 compartiments de stockage réfrigérés avec clayettes et bac',
                'Finition extérieure': 'Inox brossé argenté anti-traces de luxe',
                'Sécurité': 'Serrure à clé frontale intégrée',
                'Régulation': 'Thermostat réglable ergonomique en haut de porte',
                'Classe énergétique': 'Basse consommation A+ Tropicalisée',
            },
            'images': [
                {'path': 'products/congelateur-vertical-smart-technology-300l-inox-ferme.webp', 'alt': 'Congélateur Vertical Smart Technology 300L Inox Fermé', 'is_primary': True},
                {'path': 'products/congelateur-vertical-smart-technology-300l-interieur-ouvert.webp', 'alt': 'Intérieur 6 compartiments congélateur vertical Smart 300L', 'is_primary': False},
            ]
        },

        # --- 9. Téléviseur 50" Smart Technology Google TV QLED STT-5080K ---
        {
            'sku': 'TV-SMART-50P-QLED-STT5080K',
            'name': 'Téléviseur Smart Technology 50" (127 cm) QLED 4K Ultra HD Google TV STT-5080K - Support Mural Inclus',
            'category_slug': 'televiseurs',
            'brand_slug': 'smart-technology',
            'price': 175000,
            'sale_price': None,
            'stock': 20,
            'short_description': 'Téléviseur 50 pouces (127 cm) QLED 4K sans bordures Smart Technology sous Google TV officiel avec télécommande vocale Google Assistant, HDR10, Dolby Audio et support mural offert.',
            'description': """Entrez dans une nouvelle dimension visuelle avec la Smart TV 50 pouces (127 cm) Smart Technology STT-5080K série Crown Ustang. Dotée de la technologie de dalle QLED Quantum Dot 4K Ultra HD, elle restitue plus d'un milliard de nuances de couleurs éclatantes avec des contrastes d'une profondeur saisissante.

Animée par le système d'exploitation officiel Google TV, accédez instantanément à toutes vos applications favorites : Netflix, YouTube, Prime Video, Disney+, Canal+ et des milliers d'autres via le Google Play Store. Contrôlez votre téléviseur à la voix grâce à la télécommande Voice Remote avec microphone Google Assistant intégré.

BONUS ONIZUKA SHOP : Le support mural en acier haute résistance est inclus gratuitement dans le carton pour une fixation murale immédiate et sécurisée.""",
            'specifications': {
                'Modèle': 'STT-5080K Crown Ustang 50" QLED (New Design)',
                'Taille d\'écran': '50 Pouces (127 cm de diagonale)',
                'Technologie d\'affichage': 'QLED Quantum Dot 4K UHD (3840 x 2160 pixels)',
                'Système d\'exploitation': 'Google TV officiel avec Chromecast intégré',
                'Assistant vocal': 'Google Assistant avec télécommande vocale incluse',
                'Audio': 'Dolby Audio stéréo puissant et immersif',
                'Connectique': 'HDMI x3, USB x2, Sortie Optique, Wi-Fi double bande, Bluetooth',
                'Accessoire offert': 'Support mural inclinable haute charge inclus dans le carton',
            },
            'images': [
                {'path': 'products/tv-smart-technology-50-pouces-google-tv-qled-stt5080k.webp', 'alt': 'Carton TV 50 pouces Smart Technology Google TV QLED STT-5080K', 'is_primary': True},
                {'path': 'products/tv-smart-technology-google-tv-interface-telecommande.webp', 'alt': 'Interface Google TV et télécommande vocale Google Assistant', 'is_primary': False},
            ]
        },
    ]

    total_created = 0
    total_updated = 0

    for item in products_data:
        category = category_map[item['category_slug']]
        brand = brand_map[item['brand_slug']]
        base_slug = slugify(item['name'])

        product, created = Product.objects.update_or_create(
            sku=item['sku'],
            defaults={
                'name': item['name'],
                'slug': base_slug,
                'category': category,
                'brand': brand,
                'short_description': item['short_description'],
                'description': item['description'],
                'specifications': item['specifications'],
                'price': item['price'],
                'sale_price': item['sale_price'],
                'stock': item['stock'],
                'track_stock': True,
                'is_active': True,
                'is_new': True,
                'meta_title': f"{item['name']} - Onizuka Shop Bamako",
                'meta_description': item['short_description'][:160],
            }
        )

        if created:
            total_created += 1
            print(f"[Nouveau Produit] {product.name} ({product.price:,} FCFA)")
        else:
            total_updated += 1
            print(f"[Mise à Jour] {product.name} ({product.price:,} FCFA)")

        # Gestion des images associées
        for idx, img_info in enumerate(item['images']):
            ProductImage.objects.update_or_create(
                product=product,
                image=img_info['path'],
                defaults={
                    'alt_text': img_info['alt'],
                    'is_primary': img_info['is_primary'],
                    'order': idx,
                }
            )

    print("=" * 60)
    print(f"RÉSUMÉ IMPORTATION LOT 13 :")
    print(f"Produits créés : {total_created}")
    print(f"Produits mis à jour : {total_updated}")
    print(f"Total traités : {len(products_data)}")
    print("=" * 60)

if __name__ == '__main__':
    run_import()
