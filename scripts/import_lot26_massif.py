import os
import sys
import base64
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from shop.models import Product, Category, Brand, ProductImage

MEDIA_DIR = os.path.join(BASE_DIR, 'media', 'products')
os.makedirs(MEDIA_DIR, exist_ok=True)

# Helper Brands
def get_or_create_brand(name, slug, desc):
    b = Brand.objects.filter(slug=slug).first()
    if not b:
        b = Brand.objects.filter(name__iexact=name).first()
    if not b:
        b = Brand.objects.create(name=name, slug=slug, description=desc)
    return b

brand_milano = get_or_create_brand("Milano", "milano", "Mobilier contemporain de luxe, ensembles salons, tables marbre et meubles de bureau.")
brand_calus = get_or_create_brand("Calus", "calus", "Solutions de sécurité autonome, caméras solaires 4G et éclairage connecté.")
brand_hyundai = get_or_create_brand("Hyundai", "hyundai", "Électroménager coréen de haute fiabilité, moteurs Inverter et durabilité.")
brand_aiwa = get_or_create_brand("Aiwa", "aiwa", "Systèmes audio haute fidélité, barres de son cinéma et enceintes puissantes.")
brand_smart_tech = get_or_create_brand("Smart Tech", "smart-tech", "Appareils modernes, réfrigérateurs innovants et confort intérieur.")
brand_nintendo = get_or_create_brand("Nintendo", "nintendo", "Le géant mondial du jeu vidéo, consoles Nintendo Switch et univers gaming.")
brand_wesecuu = get_or_create_brand("Wesecuu", "wesecuu", "Caméras de sécurité connectées panoramiques, ampoules intelligentes et surveillance 2K.")
brand_victoria = get_or_create_brand("Victoria", "victoria", "Spécialiste du froid tropicalisé et rafraîchisseurs d'air grand débit.")
brand_fepe = get_or_create_brand("Fepe", "fepe", "Ventilateurs nomades solaires, radios et électronique tout-terrain.")
brand_ocean = get_or_create_brand("Ocean", "ocean", "Rafraîchisseurs d'air rechargeables grande autonomie et solutions de confort d'été.")
brand_ns = get_or_create_brand("NS", "ns", "Équipements de ventilation et humidificateurs évaporatifs robustes.")
brand_pearl = get_or_create_brand("Pearl", "pearl", "Réfrigérateurs multi-portes américains haut de gamme et conservation d'élite.")

# Helper Categories
cat_salon = Category.objects.filter(slug="le-salon-sejour").first() or Category.objects.filter(slug="meubles-mobilier").first()
cat_loisirs = Category.objects.filter(slug="sports-velos-loisirs").first()
cat_gaming = Category.objects.filter(slug="consoles-jeux-video").first() or cat_loisirs
cat_lavage = Category.objects.filter(slug="lave-linge-seche-linge").first() or Category.objects.filter(slug="electromenager-cuisine").first()
cat_froid = Category.objects.filter(slug="refrigerateurs-combines").first() or Category.objects.filter(slug="refrigerateurs-congelateurs").first()
cat_audio = Category.objects.filter(slug="audio-enceintes-bluetooth").first()
cat_ventilation = Category.objects.filter(slug="ventilateurs").first() or Category.objects.filter(slug="climatisation").first()
cat_bureaux = Category.objects.filter(slug="bureaux-salons-attente").first() or Category.objects.filter(slug="meubles-armoires").first()

cat_maison_sec = Category.objects.filter(slug="maison-protection").first()
cat_cameras = Category.objects.filter(slug="cameras-videosurveillance").first()
if not cat_cameras:
    cat_cameras = Category.objects.create(
        name="Caméras & Vidéosurveillance",
        slug="cameras-videosurveillance",
        parent=cat_maison_sec,
        description="Caméras solaires 4G, caméras ampoules WiFi et systèmes de surveillance sans fil pour maison et entreprise."
    )

PRODUCTS = [
    {
        "name": "Ensemble Meuble TV et Table Basse 2 Pièces Complète Marbre & Façade Cannelée",
        "sku": "MEUBLE-TV-TABLE-BASSE-MARBRE-2PC-400K",
        "price": 400000,
        "stock": 6,
        "brand": brand_milano,
        "category": cat_salon,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052448856_7883afe8.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052454816_45839d82.jpg"
        ],
        "target_img_names": [
            "meuble-tv-table-basse-marbre-2pieces-gris.webp",
            "meuble-tv-table-basse-marbre-2pieces-noir.webp"
        ],
        "short_description": "Ensemble de salon contemporain 2 pièces comprenant un grand meuble TV design à plateau en marbre véritable et une table basse gigogne double plateau rond avec tiroirs intégrés.",
        "description": """Sublimez votre salon avec cet ensemble ultra-luxe 2 pièces composé d'un banc TV suspendu sur piètement doré et d'une table basse ronde gigogne assortie.
Les plateaux en marbre massif poli aux veinures raffinées et les façades cannelées texturées apportent une touche d'élégance architecturale digne des plus grands hôtels.

Points forts :
- Plateau en véritable marbre massif traité anti-taches et résistant aux rayures.
- Meuble TV grand format accueillant des téléviseurs jusqu'à 85 pouces avec 3 grands tiroirs de rangement et passe-câbles discret.
- Table basse gigogne modulaire 2 niveaux : un plateau supérieur rond pivotant et une base ronde à tiroirs de rangement intégrés.
- Piétement design en acier laqué noir avec embouts coniques dorés pour une stabilité parfaite.
- Disponible en finitions tendance : Gris perle texturé ou Noir intense contrasté.""",
        "specifications": {
            "Marque": "Milano Prestige",
            "Composition": "1 Meuble TV long + 1 Table basse gigogne ronde 2 plateaux",
            "Plateau": "Véritable marbre poli résistant aux chocs et liquides",
            "Façade": "Panneaux usinés cannelés de luxe avec poignées boutons bijou",
            "Piétement": "Acier traité avec pieds coniques dorés haute résistance",
            "Rangement": "3 tiroirs sur meuble TV + tiroirs sous table basse",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Lunettes de Soleil Connectées S6 Bluetooth (Appels Mains-Libres & Audio Stéréo)",
        "sku": "LUNETTES-CONNECTEES-S6-BLUETOOTH-18K",
        "price": 18000,
        "stock": 35,
        "brand": brand_smart_tech,
        "category": cat_loisirs,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052508153_4b630b1e.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052516491_1e049fce.jpg"
        ],
        "target_img_names": [
            "lunettes-connectees-s6-audio-3d.webp",
            "lunettes-connectees-s6-boite-accessoires.webp"
        ],
        "short_description": "Lunettes de soleil intelligentes ultra-légères (31g) avec haut-parleurs stéréo directionnels intégrés dans les branches, micro HD pour appels téléphoniques et verres polarisés anti-UV.",
        "description": """Écoutez votre musique préférée et passez vos appels téléphoniques en toute liberté sans rien insérer dans vos oreilles grâce aux lunettes connectées S6 Bluetooth !
Alliant protection solaire élégante et technologie audio à oreilles libres (Open-Ear), elles vous permettent de rester attentif à votre environnement tout en profitant d'un son clair et immersif en marchant, en conduisant ou en faisant du sport.

Points forts :
- Son stéréo directionnel 3D intégré directement dans les branches : vous seul entendez la musique sans déranger votre entourage.
- Microphone haute définition avec réduction de bruit pour des appels téléphoniques limpides même à moto ou en plein vent.
- Verres solaires teintés haute protection bloquant 100% des rayons UV nocifs.
- Poids plume de 31 grammes seulement pour un confort absolu tout au long de la journée.
- Bouton tactile multifonction sur la branche : décrocher/raccrocher, changer de musique, déclencher l'assistant vocal.
- Batterie rechargeable longue durée avec câble USB de recharge inclus.""",
        "specifications": {
            "Modèle": "Smart Glasses S6",
            "Poids": "Ultra-léger (31 grammes)",
            "Technologie audio": "Double haut-parleur directionnel stéréo 3D Open-Ear",
            "Microphone": "Micro intégré haute sensibilité avec réduction de bruit",
            "Connexion": "Bluetooth 5.0 compatible Android, iPhone et PC",
            "Protection solaire": "Verres solaires traités anti-UV400 et anti-reflets",
            "Autonomie": "4 à 6 heures en lecture / 100 heures en veille",
            "Garantie": "6 mois"
        }
    },
    {
        "name": "Machine à Laver Automatique Frontale Hyundai 9 kg Moteur Inverter A+++ (Silver)",
        "sku": "LAVE-LINGE-HYUNDAI-9KG-INVERTER-360K",
        "price": 360000,
        "stock": 7,
        "brand": brand_hyundai,
        "category": cat_lavage,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052549843_51782c74.jpg"
        ],
        "target_img_names": [
            "machine-a-laver-hyundai-9kg-inverter-silver.webp"
        ],
        "short_description": "Lave-linge frontal automatique Hyundai 9kg avec moteur Inverter haute performance silencieux, essorage 1400 tr/min, écran digital tactile et classe A+++.",
        "description": """La machine à laver automatique frontale Hyundai 9 kg est le choix parfait pour les familles à la recherche de performances de lavage exceptionnelles et d'une durabilité maximale.
Équipée d'un moteur Inverter de pointe sans courroie d'usure, elle lave vos linges les plus délicats comme les couettes volumineuses avec un silence remarquable et une économie d'électricité record.

Points forts :
- Capacité généreuse de 9 kg permettant de laver de grosses charges en un seul cycle (draps, rideaux, couettes familiales).
- Moteur Inverter silencieux et ultra-économe classé A+++ (-70% de bruit et vibrations réduites).
- Grand hublot noir panoramique avec ouverture grand angle facilitant le chargement du linge.
- Panneau de commande électronique à écran LED avec molette rotative intuitive pour sélectionner facilement vos programmes (Coton, Synthétique, Express 15 min, Laine, Bébé, Éco).
- Vitesse d'essorage puissante réglable jusqu'à 1400 tours/minute pour un linge quasi-sec dès la sortie.
- Carrosserie grise Silver premium traitée anti-corrosion conçue pour durer.""",
        "specifications": {
            "Marque": "Hyundai",
            "Capacité de lavage": "9 kg",
            "Moteur": "Inverter Motor haute performance silencieux",
            "Classe énergétique": "A+++ (Économie maximale d'eau et d'électricité)",
            "Vitesse d'essorage": "Jusqu'à 1400 tr/min réglable",
            "Programmes": "Multi-programmes dont Lavage Rapide 15 min, Coton, Éco, Soin Bébé",
            "Écran": "Affichage digital LED tactile avec compte à rebours",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Caméra Solaire 4G Autonome Calus VC14-4G Extérieure Rotative PTZ (Sans Wi-Fi ni Câble)",
        "sku": "CAMERA-SURVEILLANCE-SOLAIRE-4G-CALUS-VC14-65K",
        "price": 65000,
        "stock": 25,
        "brand": brand_calus,
        "category": cat_cameras,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052568225_1b06a4b3.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052574200_20908483.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052582362_b5a222be.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052593309_aca8e5bb.jpg"
        ],
        "target_img_names": [
            "camera-solaire-4g-calus-vc14-boite.webp",
            "camera-solaire-4g-calus-vc14-appli-phone.webp",
            "camera-solaire-4g-calus-vc14-solaire.webp",
            "camera-solaire-4g-calus-vc14-kit-complet.webp"
        ],
        "short_description": "Caméra de surveillance rotative 100% autonome par énergie solaire avec connexion carte SIM 4G, vision nocturne couleur, détection humaine intelligente et audio bidirectionnel.",
        "description": """Protégez votre maison, chantier, magasin, ferme ou village même en l'absence totale d'électricité et de box Wi-Fi grâce à la caméra solaire 4G Calus VC14-4G !
Équipée de son propre panneau solaire et d'une batterie interne rechargeable, elle fonctionne 24h/24 et retransmet la vidéo en direct directement sur votre smartphone via le réseau 4G.

Points forts :
- 100% sans fil et autonome : alimentée par son panneau solaire orientable à absorption rapide, zéro facture d'électricité.
- Connexion 4G directe via carte SIM : visualisez ce qui se passe chez vous depuis n'importe où dans le monde sur votre téléphone.
- Rotation PTZ bidirectionnelle (360° horizontal / 90° vertical) contrôlable à distance depuis l'application mobile.
- Double objectif haute définition avec vision nocturne couleur grâce à ses projecteurs LED intégrés et infrarouges puissants.
- Détecteur de mouvement PIR intelligent avec alertes instantanées sur smartphone dès qu'une personne s'approche.
- Audio bidirectionnel : parlez et écoutez en temps réel grâce au haut-parleur et micro intégrés.
- Norme d'étanchéité IP66 : résiste aux fortes pluies, à la poussière et aux chaleurs extrêmes du Mali.
- Livrée complète en boîte avec panneau solaire, support mural et vis de fixation.""",
        "specifications": {
            "Marque": "Calus",
            "Modèle": "VC 14-4G Solar Security Camera System",
            "Connectivité": "4G LTE cellulaire (Emplacement carte SIM tous opérateurs)",
            "Alimentation": "Panneau solaire haute efficacité + batterie lithium rechargeable intégrée",
            "Résolution": "Full HD 3 Mégapixels haute netteté",
            "Vision nocturne": "Full Color Night Vision (LEDs blanches + Infrarouge)",
            "Détection": "Détection intelligente humaine et suivi de mouvement",
            "Audio": "Haut-parleur et microphone intégrés (Audio bidirectionnel)",
            "Étanchéité": "IP66 certifiée extérieur (anti-pluie et poussière)",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Barre de Son Sans Fil 4.1 Canaux Aiwa Sound Pro 350W avec Caisson de Basses (AW-SB8320)",
        "sku": "BARRE-DE-SON-AIWA-4-1-350W-SB8320-115K",
        "price": 115000,
        "stock": 12,
        "brand": brand_aiwa,
        "category": cat_audio,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052619494_a896a2e6.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052624064_9c8fd176.png"
        ],
        "target_img_names": [
            "barre-de-son-aiwa-4-1-350w-carton.webp",
            "barre-de-son-aiwa-4-1-350w-caisson.webp"
        ],
        "short_description": "Système home cinéma sans fil 4.1 canaux Aiwa Sound Pro de 350W puissance maximale avec caisson de basses subwoofer indépendant, connexion Bluetooth, HDMI ARC et optique.",
        "description": """Transformez votre salon en véritable salle de cinéma avec la barre de son Aiwa Sound Pro AW-SB8320 !
Délivrant une puissance colossale de 350W à travers 4 haut-parleurs précis et un caisson de basses dédié, elle magnifie les dialogues de vos films, les matchs de football et vos musiques avec une profondeur acoustique saisissante.

Points forts :
- Acoustique 4.1 canaux immersive : 4 transducteurs large bande dans la barre + 1 puissant caisson de basses subwoofer externe pour des explosions et basses vibrantes.
- Puissance maximale de 350 Watts pour remplir les grands salons d'un son riche et dynamique.
- Connexion sans fil Bluetooth rapide pour streamer vos morceaux préférés depuis votre smartphone, tablette ou ordinateur.
- Connectique complète pour téléviseur : entrée HDMI ARC, câble optique numérique, entrée Auxiliaire Jack 3.5mm et port USB MP3.
- Modes d'égalisation prédéfinis : Cinéma, Musique, Voix / Actualités pour optimiser le rendu selon le contenu.
- Télécommande sans fil incluse pour régler le volume, les basses et les modes sans quitter son canapé.""",
        "specifications": {
            "Marque": "Aiwa Japan",
            "Modèle": "AW-SB8320 Sound Pro Ultimate Home Entertainment",
            "Configuration audio": "4.1 Canaux (Barre de son + Caisson de basses Subwoofer)",
            "Puissance de sortie maximale": "350 Watts",
            "Connectivité sans fil": "Bluetooth 5.0",
            "Entrées audio": "HDMI ARC, Optique numérique, USB, Aux 3.5mm",
            "Accessoires": "Télécommande, câbles audio, kit de fixation murale inclus",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Réfrigérateur Combiné Smart STCB-145WH 112L Effet Bois Noyer A+",
        "sku": "FRIGO-COMBINE-SMART-112L-BOIS-125K",
        "price": 125000,
        "stock": 10,
        "brand": brand_smart_tech,
        "category": cat_froid,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052643165_0b4ada16.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052648820_769595e2.jpg"
        ],
        "target_img_names": [
            "refrigerateur-smart-112l-stcb145wh-bois-face.webp",
            "refrigerateur-smart-112l-stcb145wh-bois-ouvert.webp"
        ],
        "short_description": "Réfrigérateur combiné 2 portes Smart STCB-145WH de 112L avec élégante façade effet bois noyer, compartiment congélateur bas 2 tiroirs, serrure et classe A+.",
        "description": """Le réfrigérateur combiné Smart STCB-145WH se démarque par sa superbe finition texturée façon bois noyer chaleureux qui s'harmonise idéalement avec votre mobilier d'intérieur.
Compact à l'extérieur mais spacieux à l'intérieur avec ses 112 litres, il propose un réfrigérateur haut spacieux et un congélateur bas à deux grands tiroirs transparents.

Points forts :
- Finition premium effet bois noyer sans cadre apportant une touche de raffinement unique à votre pièce.
- Capacité brute de 112 litres parfaitement agencée pour conserver viandes, légumes, boissons et aliments frais.
- Congélateur bas à tiroirs indépendants : évite de faire tomber le froid à l'ouverture et sépare les produits congelés.
- Classe énergétique A+ avec consommation ultra-faible de 0.50 kWh/24h seulement.
- Serrure à clé extérieure de sécurité pour protéger vos réserves.
- Fonctionnement ultra-silencieux et gaz réfrigérant écologique R600a.
- Compresseur tropicalisé résistant aux températures élevées.""",
        "specifications": {
            "Marque": "Smart Tech",
            "Modèle": "STCB-145WH",
            "Capacité brute": "112 Litres",
            "Classe énergétique": "A+ (Consommation : 0.50 kWh/24h)",
            "Dimensions": "42 x 40 x 107 cm (Poids : 21 kg)",
            "Puissance": "100W (Courant nominal: 0.8A / 220-240V / 50Hz)",
            "Réfrigérant": "R600a Tropicalisé",
            "Sécurité": "Serrure à clé intégrée",
            "Niveau sonore": "Silencieux",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Console de Jeux Nintendo Switch OLED 64 Go (Mode Portable & Station TV Dock)",
        "sku": "CONSOLE-NINTENDO-SWITCH-OLED-235K",
        "price": 235000,
        "stock": 10,
        "brand": brand_nintendo,
        "category": cat_gaming,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052683393_f76e923b.jpg"
        ],
        "target_img_names": [
            "console-nintendo-switch-oled-boite.webp"
        ],
        "short_description": "Console Nintendo Switch Modèle OLED avec écran 7 pouces OLED éclatant, 64 Go de stockage, station d'accueil avec port Ethernet LAN, manettes Joy-Con et audio amélioré.",
        "description": """Découvrez l'expérience de jeu ultime avec la Nintendo Switch Modèle OLED !
Dotée d'un superbe écran OLED de 7 pouces aux couleurs intenses et contrastes infinis, elle s'adapte à votre style de vie pour jouer où vous voulez, quand vous voulez et avec qui vous voulez : sur votre téléviseur de salon, posée sur une table ou entre vos mains en mode portable.

Points forts :
- Écran tactile OLED de 7 pouces offrant des noirs profonds et des couleurs éclatantes pour une immersion visuelle totale.
- Support dorsal ajustable large et robuste permettant de jouer confortablement sur table sous l'angle de votre choix.
- Nouvelle station d'accueil (Dock) équipée d'un port LAN Ethernet pour une connexion Internet filaire ultra-stable lors de vos parties en ligne.
- 64 Go de mémoire interne pour télécharger vos jeux favoris (extensible via carte microSD).
- Haut-parleurs intégrés avec audio amélioré pour un son plus immersif en mode portable et sur table.
- Manettes Joy-Con détachables avec vibrations HD et capteurs de mouvements pour des parties multijoueurs conviviales.""",
        "specifications": {
            "Marque": "Nintendo",
            "Modèle": "Nintendo Switch OLED Model",
            "Écran": "7.0 pouces OLED multi-tactile capacitif (1280x720)",
            "Stockage": "64 Go interne (extensible par carte microSD/SDHC/SDXC)",
            "Modes de jeu": "3 modes (Mode TV sur dock, Mode sur table avec béquille, Mode portable)",
            "Connectique dock": "Port HDMI, 2 ports USB, Port LAN filaire Ethernet, Port d'alimentation",
            "Batterie": "Lithium-ion 4310 mAh (autonomie 4.5 à 9 heures)",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Caméra de Surveillance Ampoule 5G WiFi 2K HD Wesecuu (Culot E27 & Audio Bidirectionnel)",
        "sku": "CAMERA-AMPOULE-E27-5G-WIFI-2K-21K",
        "price": 21000,
        "stock": 40,
        "brand": brand_wesecuu,
        "category": cat_cameras,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052699476_da802cb3.jpg"
        ],
        "target_img_names": [
            "camera-ampoule-e27-5g-wifi-2k-wesecuu.webp"
        ],
        "short_description": "Caméra espionne et de sécurité panoramique 360° en forme d'ampoule se vissant sur douille standard E27 avec WiFi 5G/2.4G double bande, résolution 2K HD et vision nocturne.",
        "description": """Sécurisez discrètement et instantanément n'importe quelle pièce sans aucun perçage ni câble !
La caméra ampoule Wesecuu 2K HD se visse simplement sur une douille standard E27 (comme une ampoule ordinaire). Connectée au réseau WiFi en 5G ou 2.4G, elle vous permet de surveiller votre salon, boutique, couloir ou bureau en direct sur votre smartphone.

Points forts :
- Installation ultra-rapide en 1 minute : vissez-la directement sur n'importe quel culot d'ampoule E27 standard.
- Double bande WiFi 5G et 2.4GHz assurant un signal ultra-fluide sans coupure vidéo.
- Résolution 2K HD cristal avec rotation motorisée 360° contrôlable au doigt depuis l'application mobile.
- Vision nocturne intelligente couleur & infrarouge grâce aux LEDs blanches et projecteurs intégrés.
- Détection de mouvement automatique avec sirène d'alerte et notification push en temps réel sur smartphone.
- Audio bidirectionnel : micro et haut-parleur intégrés pour parler et écouter à travers la caméra.
- Emplacement pour carte mémoire microSD pour enregistrer les vidéos en continu 24h/24.""",
        "specifications": {
            "Marque": "Wesecuu",
            "Culot": "Standard E27 (se visse sur toute douille classique)",
            "Résolution": "2K Ultra HD (Haute définition d'image)",
            "Connexion": "WiFi Double Bande 5GHz et 2.4GHz",
            "Rotation": "PTZ Panoramique 355° horizontal / 90° vertical",
            "Stockage": "Support carte MicroSD jusqu'à 128 Go + Cloud optionnel",
            "Audio": "Microphone + Haut-parleur (interphone en direct)",
            "Garantie": "6 mois"
        }
    },
    {
        "name": "Humidificateur & Rafraîchisseur d'Air Victoria 35 Litres Simple Débit",
        "sku": "HUMIDIFICATEUR-VICTORIA-35L-SIMPLE-100K",
        "price": 100000,
        "stock": 15,
        "brand": brand_victoria,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052717513_7eebb260.jpg"
        ],
        "target_img_names": [
            "humidificateur-victoria-35l-simple.webp"
        ],
        "short_description": "Rafraîchisseur d'air évaporatif Victoria de 35 Litres avec commandes mécaniques rotatives, ailettes oscillantes multidirectionnelles et roulettes de déplacement.",
        "description": """Idéal pour les pièces à vivre, chambres et bureaux de taille moyenne, le rafraîchisseur d'air Victoria 35 Litres Simple diffuse une agréable vague de fraîcheur naturelle.
Son principe de fonctionnement évaporatif filtre l'air ambiant et l'humidifie pour réduire la température sans les contraintes ni la surconsommation d'une climatisation classique.

Points forts :
- Réservoir d'eau de 35 litres garantissant de nombreuses heures d'autonomie en continu.
- Tableau de bord supérieur ergonomique à gros boutons sélecteurs rotatifs (3 vitesses, pompe à eau, oscillation).
- Large grille frontale avec balayage motorisé pour une diffusion homogène dans toute la pièce.
- Jauge transparente de niveau d'eau en façade pour surveiller le remplissage en un coup d'œil.
- 4 roulettes de transport solides pour déplacer facilement l'appareil.
- Très faible consommation d'énergie, compatible avec les petites installations solaires.""",
        "specifications": {
            "Marque": "Victoria",
            "Capacité du réservoir": "35 Litres",
            "Vitesses": "3 vitesses de ventilation réglables (Low, Medium, High)",
            "Commandes": "Boutons rotatifs mécaniques durables",
            "Mobilité": "4 roulettes pivotantes 360°",
            "Alimentation": "Secteur 220-240V / 50Hz",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Mini Ventilateur Rechargeable et Solaire Fepe FP-225-S 6\" (Radio FM & Bluetooth)",
        "sku": "MINI-VENTILATEUR-SOLAIRE-FEPE-6POUCES-12K",
        "price": 12000,
        "stock": 40,
        "brand": brand_fepe,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052734228_7d06bd49.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052738587_4bc5b537.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052745367_a83649b5.jpg"
        ],
        "target_img_names": [
            "mini-ventilateur-solaire-fepe-6p-face.webp",
            "mini-ventilateur-solaire-fepe-6p-specs.webp",
            "mini-ventilateur-solaire-fepe-6p-profil.webp"
        ],
        "short_description": "Ventilateur de table portable 6 pouces Fepe FP-225-S rechargeable par USB et panneau solaire avec enceinte Bluetooth intégrée, radio FM, lecteur MP3 et lampe LED de secours.",
        "description": """Le compagnon tout-en-un indispensable pour les coupures d'électricité, le bureau, les études ou les veillées au grand air !
Le Fepe FP-225-S combine un ventilateur silencieux de 6 pouces, une puissante radio FM, une enceinte sans fil Bluetooth, un lecteur de musique USB/carte mémoire et une veilleuse LED dans un boîtier compact et robuste avec poignée de suspension.

Points forts :
- Ventilateur 6 pouces puissant et silencieux avec tête inclinable.
- Double recharge : par prise USB 5V ou directement via panneau solaire 5V (entrée jack solaire dédiée).
- Enceinte Bluetooth sans fil intégrée pour diffuser vos sons depuis votre smartphone.
- Tuner Radio FM haute sensibilité (88-108 MHz) avec antenne télescopique orientable 360°.
- Lecteur audio MP3 via port clé USB et lecteur de carte micro-SD (TF).
- Éclairage de secours LED lumineux intégré sur l'arche supérieure.
- Batterie rechargeable lithium 18650 incluse avec télécommande infrarouge fournie.""",
        "specifications": {
            "Marque": "Fepe",
            "Modèle": "FP-225-S",
            "Taille ventilateur": "6 pouces (15 cm de diamètre)",
            "Fonctions": "Ventilateur + Enceinte Bluetooth + Radio FM + Lecteur MP3 USB/TF + Éclairage LED",
            "Batterie": "Lithium 18650 1200mAh remplaçable",
            "Alimentation": "Recharge USB DC 5V + Entrée panneau solaire 5V",
            "Accessoires": "Télécommande sans fil et câble USB inclus",
            "Garantie": "6 mois"
        }
    },
    {
        "name": "Rafraîchisseur d'Air Rechargeable Ocean 40 Litres AC/DC (Double Batterie & Autonomie 12H)",
        "sku": "HUMIDIFICATEUR-RECHARGEABLE-OCEAN-40L-210K",
        "price": 210000,
        "stock": 8,
        "brand": brand_ocean,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052764718_1521966a.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052769727_5e25aea0.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052777221_07622c42.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052795722_e69e8ea7.jpg"
        ],
        "target_img_names": [
            "humidificateur-ocean-40l-rechargeable-pack.webp",
            "humidificateur-ocean-40l-rechargeable-troisquarts.webp",
            "humidificateur-ocean-40l-rechargeable-face.webp",
            "humidificateur-ocean-40l-rechargeable-dos.webp"
        ],
        "short_description": "Rafraîchisseur d'air évaporatif nomade Ocean 40L hybride AC/DC équipé de 2 grosses batteries externes pour une autonomie record de 8 à 12 heures sans courant.",
        "description": """Ne subissez plus la chaleur lors des coupures d'électricité grâce au rafraîchisseur d'air Ocean 40 Litres AC/DC !
Livré avec ses batteries rechargeables haute capacité, il fonctionne en continu sur secteur 220V ou bascule automatiquement sur ses batteries pour vous offrir entre 8 et 12 heures d'air frais ininterrompu.

Points forts :
- Double alimentation AC/DC : fonctionne branché sur prise secteur ou sur batterie rechargeable.
- Pack de 2 batteries inclus assurant une autonomie record de 8 à 12 heures en utilisation continue (recharge en 6 à 8 heures).
- Grand réservoir d'eau de 40 litres pour une humidification bienfaisante sans remplissage répété.
- Grille frontale motorisée à oscillation automatique pour rafraîchir uniformément de grandes pièces.
- Roulettes de transport résistantes pour passer du salon à la chambre sans effort.
- Idéal pour les familles, les commerces et les bureaux subissant des délestages fréquents.""",
        "specifications": {
            "Marque": "Ocean",
            "Modèle": "AIR021 AC/DC Air Cooler",
            "Capacité du réservoir": "40 Litres",
            "Alimentation": "Double mode : Secteur 220V AC + Batteries DC",
            "Autonomie sur batterie": "8 à 12 heures en fonctionnement continu",
            "Temps de charge": "6 à 8 heures",
            "Accessoires": "2 batteries rechargeables haute capacité incluses",
            "Garantie": "6 mois"
        }
    },
    {
        "name": "Banquette 3 Places de Salle d'Attente et Bureau Rembourrée en Cuir (Structure Acier Chromé)",
        "sku": "BANQUETTE-3PLACES-ATTENTE-CUIR-CHROME-145K",
        "price": 145000,
        "stock": 10,
        "brand": brand_milano,
        "category": cat_bureaux,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052829428_3e9a85ea.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052837557_e1b1081a.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796052843902_fef5ca40.jpg"
        ],
        "target_img_names": [
            "banquette-3places-attente-cuir-bureau.webp",
            "banquette-3places-attente-cuir-dimensions.webp",
            "banquette-3places-attente-cuir-detoure.webp"
        ],
        "short_description": "Banquette d'accueil 3 places professionnelle rembourrée en simili cuir noir capitonné haute densité avec structure et accoudoirs incurvés en acier chromé inoxydable.",
        "description": """Offrez un accueil VIP et prestigieux à vos visiteurs et clients grâce à cette banquette 3 places grand confort avec assises rembourrées en cuir noir.
Spécialement conçue pour les halls d'entrée, cabinets médicaux, études notariales, agences bancaires, aéroports et salons d'attente d'entreprises.

Points forts :
- Confort supérieur : chaque siège est doté d'une assise et d'un dossier ergonomiques généreusement rembourrés en mousse haute résilience revêtue de cuir synthétique noir résistant et lessivable.
- Châssis hyper-robuste : poutre centrale en acier massif et pieds en arc chromés garantissant une stabilité sans faille.
- Accoudoirs latéraux profilés ergonomiques en acier poli brillant pour reposer les bras confortablement.
- Dimensions standardisées (160 cm de longueur x 75 cm de hauteur x 40 cm de profondeur d'assise).
- Pieds réglables avec patins de protection pour compenser les éventuelles irrégularités du sol sans rayer les carrelages.""",
        "specifications": {
            "Marque": "Milano Office",
            "Capacité": "3 places assises indépendantes",
            "Dimensions": "Longueur 160 cm x Hauteur 75 cm x Hauteur assise 40 cm",
            "Matériaux": "Acier chromé épais + Assises capitonnées cuir noir haute résistance",
            "Usage": "Salles d'attente, halls de réception, cabinets, bureaux, administrations",
            "Nettoyage": "Facile d'entretien (nettoyage au chiffon humide)",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Armoire de Bureau Métallique 2 Portes Battantes avec Serrure (Penderie & Rayonnages)",
        "sku": "ARMOIRE-BUREAU-METALLIQUE-2PORTES-120K",
        "price": 120000,
        "stock": 10,
        "brand": brand_milano,
        "category": cat_bureaux,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053005983_8702eeff.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053012949_fd94ac54.jpg"
        ],
        "target_img_names": [
            "armoire-bureau-metallique-2portes-fermee.webp",
            "armoire-bureau-metallique-2portes-ouverte.webp"
        ],
        "short_description": "Armoire d'archivage métallique grise 2 portes battantes avec serrure à clé, aménagement mixte avec 4 étagères réglables pour classeurs et grand compartiment penderie.",
        "description": """Organisez et sécurisez tous vos dossiers confidentiels, classeurs comptables, archives et effets personnels avec cette armoire métallique professionnelle 2 portes.
Sa structure monobloc en acier laminé à froid traité anti-corrosion garantit une sécurité optimale et une résistance à toute épreuve contre l'usure, l'humidité et les rongeurs.

Points forts :
- Aménagement intérieur ingénieux et polyvalent :
  1. Colonne gauche : 4 étagères modulables pour classer dossiers, boîtes d'archives et fournitures.
  2. Colonne droite : grand compartiment penderie avec barre de suspension pour vestes, costumes ou stockage d'équipements hauts.
- Deux grandes portes battantes renforcées ouvrant à 180° avec poignées chromées ergonomiques.
- Serrure centrale de sécurité à clé pour un verrouillage fiable et confidentiel de vos documents.
- Peinture époxy grise cuite au four résistante aux chocs, aux rayures et à la rouille.
- Parfaite pour les bureaux d'entreprises, écoles, ateliers, cabinets comptables et administrations.""",
        "specifications": {
            "Marque": "Milano Office",
            "Structure": "Tôle d'acier laminé à froid avec peinture époxy grise cuite au four",
            "Portes": "2 portes battantes avec renforts intérieurs",
            "Agencement": "Colonne à 4 étagères + Colonne penderie",
            "Sécurité": "Fermeture centralisée à clé (clés fournies)",
            "Usage": "Archivage documents, classeurs, fournitures et vestiaire professionnel",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Rafraîchisseur & Humidificateur d'Air Rechargeable NS 65 Litres (Autonomie 10H & AC/DC)",
        "sku": "HUMIDIFICATEUR-RECHARGEABLE-NS-65L-195K",
        "price": 195000,
        "stock": 8,
        "brand": brand_ns,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053155298_92604759.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053162691_5b923d70.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053167953_470b345b.jpg"
        ],
        "target_img_names": [
            "humidificateur-rechargeable-ns-65l-face.webp",
            "humidificateur-rechargeable-ns-65l-cartons.webp",
            "humidificateur-rechargeable-ns-65l-specs.webp"
        ],
        "short_description": "Humidificateur d'air évaporatif rechargeable NS LN-45 de 65L (cuve jusqu'à 70L) avec moteur 90W AC/DC, débit puissant 4500 m³/h, écran numérique et autonomie 10H sur batterie.",
        "description": """Le rafraîchisseur d'air rechargeable NS LN-45 est la solution suprême pour traverser les journées caniculaires de Bamako sans craindre les délestages.
Doté d'un puissant moteur DC de 90W délivrant un débit d'air impressionnant de 4500 m³/h, il couvre des espaces de 20 à 50 m² tout en offrant une autonomie allant jusqu'à 10 heures sur batterie interne rechargeable.

Points forts :
- Grande réserve d'eau de 65 à 70 litres assurant un rafraîchissement durable toute la journée sans remplissage incessant.
- Moteur puissant et économe 90W : volume d'air maximal de 4500 m³/h pour un rafraîchissement instantané.
- Double alimentation AC 220V et DC 24V : fonctionne sur secteur ou en toute autonomie sur batterie intégrée (jusqu'à 10 heures d'autonomie).
- Panneau de commande électronique à écran LED avec affichage de la vitesse et de la température.
- Niveau sonore silencieux (<50 dB) pour préserver votre sommeil et votre concentration.
- 4 roulettes multidirectionnelles pivotantes pour déplacer l'appareil d'une pièce à l'autre sans effort.""",
        "specifications": {
            "Marque": "NS",
            "Modèle": "LN-45 AC/DC Evaporative Air Cooler",
            "Capacité du réservoir": "65 Litres (Volume cuve 70L)",
            "Débit d'air maximal": "4500 m³/h (Surface couverte : 20 à 50 m²)",
            "Puissance moteur": "90W (Basse consommation)",
            "Alimentation": "220V AC / 24V DC Hybride (Batterie rechargeable intégrée)",
            "Autonomie batterie": "Jusqu'à 10 heures",
            "Niveau sonore": "< 50 dB(A) Silencieux",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Bibliothèque de Salon & Bureau Manhattan 5 Étagères avec Placard Bas 2 Portes",
        "sku": "BIBLIOTHEQUE-MANHATTAN-5ETAGERES-132K5",
        "price": 132500,
        "stock": 8,
        "brand": brand_milano,
        "category": cat_bureaux,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053189294_3ed14399.jpg"
        ],
        "target_img_names": [
            "bibliotheque-manhattan-5-etageres-scandinave.webp"
        ],
        "short_description": "Meuble bibliothèque étagère contemporain style scandinave Manhattan à 5 niches d'exposition asymétriques, grand placard fermé 2 portes et pieds surélevés en bois massif.",
        "description": """Apportez une atmosphère chaleureuse, ordonnée et résolument design à votre intérieur avec la bibliothèque Manhattan 5 étagères.
Son allure épurée mariant blanc mat élégant et plateau supérieur aspect chêne naturel réchauffe la décoration de votre salon, chambre ou bureau.

Points forts :
- Rangement compartimenté : 5 grandes niches ouvertes asymétriques pour exposer livres, vases, cadres photos, trophées et objets d'art.
- Grand placard bas fermé à 2 portes battantes avec poignées discrètes pour ranger classeurs et objets à l'abri des regards et de la poussière.
- Pieds compas fuselés surélevés en bois massif apportant légèreté visuelle et facilitant le passage de l'aspirateur ou de la serpillière sous le meuble.
- Structure stable et robuste en bois manufacturé haute densité résistant aux rayures.
- Format vertical compact optimisant la hauteur sous plafond sans encombrer la surface au sol.""",
        "specifications": {
            "Marque": "Milano Design",
            "Modèle": "Bibliothèque Manhattan Série Scandinave",
            "Niveaux de rangement": "5 étagères / niches ouvertes + 1 placard double porte bas",
            "Matériaux": "Panneaux de particules haute densité mélaminés + pieds en bois massif",
            "Coloris": "Blanc mat et finitions Chêne naturel",
            "Usage": "Salon, bureau, bibliothèque, chambre",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Réfrigérateur Américain Multi-Portes Pearl 398 Litres 4 Portes avec Fontaine à Eau (PF-614IXWD)",
        "sku": "FRIGO-AMERICAIN-PEARL-4PORTES-398L-FONTAINE-575K",
        "price": 575000,
        "stock": 5,
        "brand": brand_pearl,
        "category": cat_froid,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053208996_80291a6c.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053213466_26212825.jpg"
        ],
        "target_img_names": [
            "refrigerateur-americain-pearl-4portes-398l-face.webp",
            "refrigerateur-americain-pearl-4portes-398l-ouvert.webp"
        ],
        "short_description": "Réfrigérateur américain French Door 4 portes Pearl PF-614IXWD de 398L en inox satiné avec fontaine distributeur d'eau en façade, panneau digital tactile et compresseur tropicalisé.",
        "description": """Le summum du luxe frigorifique pour votre cuisine : le réfrigérateur américain French Door 4 portes Pearl PF-614IXWD de 398 Litres !
Son architecture 4 portes indépendantes révolutionne la conservation : il préserve le froid dans les compartiments non ouverts, réduit drastiquement la consommation d'énergie et offre une visibilité panoramique sur vos provisions.

Points forts :
- Architecture French Door 4 portes : deux battants supérieurs pour la partie réfrigérateur XXL et deux portes inférieures pour le congélateur à 6 compartiments indépendants.
- Fontaine distributeur d'eau fraîche intégrée en façade : servez-vous de l'eau glacée sans ouvrir la porte.
- Écran tactile LED de contrôle en façade pour régler précisément les températures du frigo et du congélateur au degré près.
- Clayettes spacieuses en verre trempé haute résistance réglables, multiples balconnets de porte et bacs à légumes et fruits à humidité régulée.
- Technologie No Frost (Froid ventilé total) : zéro givre, aucun dégivrage manuel nécessaire.
- Finition Inox Inoxydable satiné brossé anti-traces de doigts et compresseur tropicalisé ultra-performant.""",
        "specifications": {
            "Marque": "Pearl",
            "Modèle": "PF-614IXWD Refrigerator-Freezer",
            "Capacité totale": "398 Litres",
            "Configuration": "French Door 4 Portes (2 portes Réfrigérateur / 2 portes Congélateur)",
            "Distributeur": "Fontaine à eau fraîche intégrée en façade",
            "Contrôle": "Écran tactile numérique LED extérieur",
            "Froid": "Total No Frost tropicalisé haute endurance",
            "Finition": "Inox Premium brossé anti-traces",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Humidificateur & Rafraîchisseur d'Air Victoria 60 Litres Simple Débit",
        "sku": "HUMIDIFICATEUR-VICTORIA-60L-SIMPLE-137K",
        "price": 137000,
        "stock": 10,
        "brand": brand_victoria,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053235251_fde4335f.jpg"
        ],
        "target_img_names": [
            "humidificateur-victoria-60l-simple.webp"
        ],
        "short_description": "Rafraîchisseur d'air évaporatif grand volume Victoria 60 Litres avec sélecteur rotatif 3 vitesses, balayage d'air motorisé et grand réservoir longue durée.",
        "description": """Profitez d'un confort thermique maximal dans vos salons spacieux, cours ou commerces grâce à l'humidificateur et rafraîchisseur d'air Victoria 60 Litres Simple.
Doté d'une turbine haute pression, il brasse un volume d'air considérable tout en maintenant une humidité saine et agréable par forte canicule.

Points forts :
- Grand réservoir d'eau de 60 litres assurant plus de 12 heures de brise fraîche en continu sans avoir à rajouter de l'eau.
- Commandes mécaniques rotatives robustes à toute épreuve avec commande de pompe et d'oscillation.
- Grille frontale à lamelles bleues profondes garantissant une portée de projection d'air sur plus de 10 mètres.
- Roulettes de manutention 360° pour faciliter les déplacements d'un espace à l'autre.
- Fonctionne sur prise secteur 220V standard avec une consommation électrique très modérée.""",
        "specifications": {
            "Marque": "Victoria",
            "Capacité du réservoir": "60 Litres",
            "Type": "Rafraîchisseur d'air évaporatif sur roulettes",
            "Vitesses": "3 niveaux de ventilation (Low / Medium / High)",
            "Commandes": "Boutons rotatifs mécaniques",
            "Mobilité": "4 roulettes de transport pivotantes",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Humidificateur & Rafraîchisseur d'Air Victoria 80 Litres Simple Grand Débit",
        "sku": "HUMIDIFICATEUR-VICTORIA-80L-SIMPLE-150K",
        "price": 150000,
        "stock": 10,
        "brand": brand_victoria,
        "category": cat_ventilation,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053245290_3b7eba76.jpg"
        ],
        "target_img_names": [
            "humidificateur-victoria-80l-simple.webp"
        ],
        "short_description": "Humidificateur et rafraîchisseur d'air évaporatif XXL Victoria 80 Litres grand débit pour très grands salons, restaurants, terrasses et espaces ouverts.",
        "description": """Le plus puissant de la gamme mécanique Victoria : le rafraîchisseur d'air XXL 80 Litres Simple Débit !
Taillé pour les conditions climatiques les plus extrêmes, son immense réservoir d'eau de 80 litres et son hélice aérodynamique de grand diamètre projettent un puissant souffle de fraîcheur dans les plus grands espaces.

Points forts :
- Capacité colossale de 80 litres pour une autonomie prolongée de plus de 16 à 24 heures sans recharge d'eau.
- Souffle ultra-puissant couvrant de vastes surfaces intérieures et semi-extérieures (salons VIP, restaurants, terrasses de café, ateliers).
- Panneau de commande supérieur intuitif à 3 vitesses avec boutons chromés étanches.
- Système de filtration d'air haute densité retenant les poussières pour un air plus pur et respirable.
- Châssis renforcé sur 4 roulettes industrielles pivotantes.""",
        "specifications": {
            "Marque": "Victoria",
            "Capacité du réservoir": "80 Litres",
            "Usage": "Grands salons, restaurants, réceptions, terrasses, églises/mosquées",
            "Vitesses": "3 vitesses de souffle (Low / Medium / High)",
            "Filtre": "Tampons évaporatifs alvéolés haute absorption",
            "Alimentation": "220-240V / 50Hz",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Ensemble Meuble TV et Table Basse Luxe à Effet Cheminée Électrique LED (A41 / A45)",
        "sku": "ENSEMBLE-MEUBLE-TV-TABLE-BASSE-EFFET-CHEMINEE-299K",
        "price": 299000,
        "stock": 8,
        "brand": brand_milano,
        "category": cat_salon,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053971894_67781572.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053978923_081f37ed.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053984739_0209c354.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053990869_de627bdf.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796053996523_6e492ebc.jpg"
        ],
        "target_img_names": [
            "ensemble-meuble-tv-cheminee-table-basse-beige-a45.webp",
            "ensemble-meuble-tv-cheminee-table-basse-grey-a45.webp",
            "ensemble-meuble-tv-cheminee-table-basse-gold-a41.webp",
            "ensemble-meuble-tv-cheminee-table-basse-silver-a41.webp",
            "ensemble-meuble-tv-cheminee-table-basse-beige-a41.webp"
        ],
        "short_description": "Ensemble salon de prestige 2 pièces comprenant un banc TV panoramique avec cheminée électrique à flammes LED virtuelles 3D et une table basse ovale assortie à portes et pieds dorés.",
        "description": """Créez une atmosphère féerique, chaleureuse et résolument moderne dans votre salon grâce à cet ensemble exceptionnel intégrant une cheminée électrique à simulation de flammes LED 3D !
Alliant la magie visuelle d'un feu de bois rougeoyant sans fumée ni danger et le design contemporain le plus raffiné, cet ensemble 2 pièces (Meuble TV + Table basse assortie) est la pièce maîtresse idéale pour sublimer votre séjour.

Points forts :
- Cheminée électrique LED panoramique encastrée dans le meuble TV avec effets de flammes dansantes 3D hyper-réalistes et bûches incandescentes.
- Table basse ovale assortie dotée de placards de rangement fermés avec poignées dorées et plateau supérieur ultra-brillant.
- Façades cannelées courbes haut de gamme bordées d'un cerclage doré luxueux.
- Piétement surélevé en métal doré robuste assurant un maintien stable et durable.
- Disponible en plusieurs déclinaisons chromatiques de prestige : Beige Crème (A45/A41), Gris Perle (A45/A41) et Doré Champagne (A41).
- Sécurité totale : les flammes virtuelles sont froides au toucher, parfaites pour les enfants et les animaux de compagnie.""",
        "specifications": {
            "Marque": "Milano Prestige",
            "Modèle": "Série A41 / A45 Cheminée Décorative",
            "Composition": "1 Grand Meuble TV panoramique avec cheminée LED + 1 Table basse ovale",
            "Effet Cheminée": "Écran panoramique à flammes virtuelles LED 3D ultra-réalistes",
            "Finitions": "Façades cannelées courbes, cerclage et pieds en métal doré de luxe",
            "Coloris disponibles": "Beige, Gris perle, Or champagne, Argent",
            "Garantie": "2 ans"
        }
    }
]

print(f"--- TRAITEMENT DU LOT 26 ({len(PRODUCTS)} PRODUITS) ---")

deployed_products = []

for item in PRODUCTS:
    print(f"\nTraitement de : {item['name']} ({item['price']} FCFA)")
    
    saved_img_names = []
    b64_imgs = []
    for src_path, target_name in zip(item['src_imgs'], item['target_img_names']):
        dest_path = os.path.join(MEDIA_DIR, target_name)
        if os.path.exists(src_path):
            with Image.open(src_path) as im:
                im.convert('RGB').save(dest_path, 'WEBP', quality=92)
            print(f"  [OK WebP] {target_name}")
            saved_img_names.append(target_name)
            with open(dest_path, 'rb') as f:
                b64_imgs.append(base64.b64encode(f.read()).decode('utf-8'))
        else:
            print(f"  [AVERTISSEMENT] Fichier source introuvable : {src_path}")
            if os.path.exists(dest_path):
                saved_img_names.append(target_name)
                with open(dest_path, 'rb') as f:
                    b64_imgs.append(base64.b64encode(f.read()).decode('utf-8'))

    slug = slugify(item['name'])
    product = Product.objects.filter(sku=item['sku']).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()

    if not product:
        product = Product(
            name=item['name'],
            slug=slug,
            sku=item['sku'],
            category=item['category'],
            brand=item['brand'],
            price=item['price'],
            sale_price=None,
            stock=item['stock'],
            short_description=item['short_description'],
            description=item['description'],
            specifications=item['specifications'],
            is_featured=True,
            is_active=True
        )
        product.save()
        print(f"  [LOCAL CREE] {product.name} ({product.price} FCFA)")
    else:
        product.name = item['name']
        product.category = item['category']
        product.brand = item['brand']
        product.price = item['price']
        product.sale_price = None
        product.stock = item['stock']
        product.short_description = item['short_description']
        product.description = item['description']
        product.specifications = item['specifications']
        product.is_active = True
        product.save()
        print(f"  [LOCAL MIS A JOUR] {product.name} ({product.price} FCFA)")

    ProductImage.objects.filter(product=product).delete()
    for i, img_name in enumerate(saved_img_names):
        ProductImage.objects.create(
            product=product,
            image=f"products/{img_name}",
            is_primary=(i == 0),
            alt_text=f"{item['name']} - Photo {i+1}"
        )
    print(f"  -> {len(saved_img_names)} image(s) attachée(s).")

    deployed_products.append({
        "data": {
            "name": item["name"],
            "sku": item["sku"],
            "brand_slug": item["brand"].slug,
            "category_slug": item["category"].slug,
            "price": item["price"],
            "stock": item["stock"],
            "short_description": item["short_description"],
            "description": item["description"],
            "specifications": item["specifications"]
        },
        "images": list(zip(saved_img_names, b64_imgs))
    })

# Génération du script serveur autonome avec sys.path.insert
server_script_code = f'''# Auto-generated script to deploy Lot 26 on o2switch
import os
import sys
import base64
from decimal import Decimal

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from django.utils.text import slugify
from django.conf import settings
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(settings.MEDIA_ROOT, 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

ITEMS = {repr(deployed_products)}

def deploy():
    print("=== DÉPLOIEMENT LOT 26 SUR O2SWITCH ===")
    
    # Helper Brands
    brands_data = [
        ("Milano", "milano", "Mobilier contemporain de luxe."),
        ("Calus", "calus", "Sécurité solaire 4G et éclairage."),
        ("Hyundai", "hyundai", "Lave-linge Inverter haute performance."),
        ("Aiwa", "aiwa", "Systèmes audio haute fidélité."),
        ("Smart Tech", "smart-tech", "Appareils modernes et confort."),
        ("Nintendo", "nintendo", "Consoles de jeux vidéo Nintendo."),
        ("Wesecuu", "wesecuu", "Caméras ampoules WiFi et sécurité."),
        ("Victoria", "victoria", "Froid tropicalisé et rafraîchisseurs."),
        ("Fepe", "fepe", "Ventilateurs nomades et radios solaires."),
        ("Ocean", "ocean", "Rafraîchisseurs d'air rechargeables."),
        ("NS", "ns", "Humidificateurs évaporatifs robustes."),
        ("Pearl", "pearl", "Réfrigérateurs multi-portes américains.")
    ]
    for bname, bslug, bdesc in brands_data:
        b = Brand.objects.filter(slug=bslug).first()
        if not b:
            Brand.objects.create(name=bname, slug=bslug, description=bdesc)

    # Helper Category Cameras
    cat_maison_sec = Category.objects.filter(slug="maison-protection").first()
    cat_cameras = Category.objects.filter(slug="cameras-videosurveillance").first()
    if not cat_cameras and cat_maison_sec:
        Category.objects.create(
            name="Caméras & Vidéosurveillance",
            slug="cameras-videosurveillance",
            parent=cat_maison_sec,
            description="Caméras solaires 4G et ampoules WiFi."
        )

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        brand_obj = Brand.objects.filter(slug=pdata["brand_slug"]).first() or Brand.objects.first()
        cat_obj = Category.objects.filter(slug=pdata["category_slug"]).first() or Category.objects.first()

        if not product:
            product = Product(
                name=pdata["name"],
                slug=slug,
                sku=pdata["sku"],
                category=cat_obj,
                brand=brand_obj,
                price=pdata["price"],
                sale_price=None,
                stock=pdata["stock"],
                short_description=pdata["short_description"],
                description=pdata["description"],
                specifications=pdata["specifications"],
                is_featured=True,
                is_active=True
            )
            product.save()
            print(f"[SERVEUR CREE] {{product.name}} ({{product.price}} FCFA)")
        else:
            product.name = pdata["name"]
            product.category = cat_obj
            product.brand = brand_obj
            product.price = pdata["price"]
            product.sale_price = None
            product.stock = pdata["stock"]
            product.short_description = pdata["short_description"]
            product.description = pdata["description"]
            product.specifications = pdata["specifications"]
            product.is_active = True
            product.save()
            print(f"[SERVEUR MIS A JOUR] {{product.name}} ({{product.price}} FCFA)")

        ProductImage.objects.filter(product=product).delete()
        for i, (img_name, b64_str) in enumerate(item["images"]):
            dest_file = os.path.join(MEDIA_ROOT, img_name)
            with open(dest_file, 'wb') as f:
                f.write(base64.b64decode(b64_str))
            
            ProductImage.objects.create(
                product=product,
                image=f"products/{{img_name}}",
                is_primary=(i == 0),
                alt_text=f"{{product.name}} - Photo {{i+1}}"
            )
            print(f"   -> Image restaurée : {{img_name}}")

    print("\\n=== LOT 26 DÉPLOYÉ AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot26_massif.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
