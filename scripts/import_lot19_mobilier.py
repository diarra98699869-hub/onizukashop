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

# Brand & Category setup
brand = Brand.objects.filter(slug="onizuka-confort").first()
if not brand:
    brand = Brand.objects.filter(name="Onizuka Confort").first()
if not brand:
    brand = Brand.objects.create(
        name="Onizuka Confort",
        slug="onizuka-confort",
        description="Mobilier de bureau, salons d'attente et confort haut de gamme pour entreprises et particuliers à Bamako."
    )

cat = Category.objects.filter(slug="bureaux-salons-attente").first()
if not cat:
    cat = Category.objects.filter(slug="meubles-mobilier").first() or Category.objects.first()

PRODUCTS = [
    {
        "name": "Armoire de Bureau 2 Portes Vitrées & 2 Portes Basses (Finition Noyer & Blanc)",
        "sku": "ARMOIRE-BUR-2P-VITREE-130K",
        "price": 130000,
        "stock": 10,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043779630_116cafa3.jpg"],
        "target_img_names": ["armoire-bureau-2-portes-vitrees-noyer-blanc.webp"],
        "short_description": "Armoire bibliothèque de bureau 2 portes vitrées avec encadrement blanc et poignées dorées sur partie haute, et 2 portes pleines battantes en bois noyer noble.",
        "description": """Cette élégante armoire de bureau semi-vitrée à 4 portes est le meuble de rangement incontournable pour les bureaux de direction, cabinets professionnels et espaces administratifs.
Alliant la transparence de portes vitrées en verre sécurisé pour exposer vos livres, classeurs, trophées et objets d'art, et la discrétion de portes pleines battantes en partie basse pour conserver vos dossiers confidentiels à l'abri des regards.

Points forts :
- Partie haute : 2 portes vitrées transparentes avec encadrement blanc laqué moderne et élégantes poignées verticales dorées.
- Partie basse : 2 portes battantes pleines en mélaminé haute densité aspect noyer texturé avec poignées dorées.
- Étagères intérieures renforcées supportant des charges lourdes de dossiers et classeurs professionnels.
- Finition soignée, anti-poussière, anti-rayures et facile à entretenir dans les conditions climatiques de Bamako.""",
        "specifications": {
            "Dimensions": "80 cm (L) x 40 cm (P) x 180-200 cm (H)",
            "Portes": "2 vitrées hautes + 2 battantes pleines basses",
            "Coloris": "Bois noyer chaleureux texturé, encadrement blanc & poignées dorées",
            "Matière": "Mélaminé haute densité thermoformé & verre sécurit transparent",
            "Rangement": "Multiples étagères intérieures réglables et compartimentées",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Poste de Travail Collaboratif 4 Personnes 3 Mètres (Bureau Bench Collé Open-Space)",
        "sku": "BUR-BENCH-4P-3M-480K",
        "price": 480000,
        "stock": 5,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043797763_b6e81299.jpg"],
        "target_img_names": ["bureau-colle-bench-4-postes-3m-chene-blanc.webp"],
        "short_description": "Grand poste de travail partagé 4 personnes en îlot face-à-face, longueur 300 cm, finition chêne clair et piètement blanc avec caissons de rangement et passe-câbles intégrés.",
        "description": """Le poste de travail bench 4 personnes 3 mètres est la solution par excellence pour optimiser l'aménagement des open-spaces d'entreprises, centres d'appels, agences et équipes collaboratives à Bamako.
Conçu pour accueillir 4 collaborateurs dans des conditions ergonomiques exceptionnelles, il intègre des cloisons séparatrices d'intimité, des passages de câbles ordonnés et de grands caissons tiroirs fermant à clé.

Points forts :
- Dimensions généreuses de 300 cm de long offrant à chaque collaborateur un vaste plan de travail indépendant.
- Finition plateau bois chêne clair chaleureux associée à une structure en acier blanc laqué ultra-résistante.
- Caissons de rangement intégrés avec tiroirs sécurisés à clé et niches pour unités centrales / tours d'ordinateurs.
- Cloisons séparatrices centrales acoustiques et visuelles pour favoriser la concentration tout en stimulant l'esprit d'équipe.
- Goulottes et passe-câbles centraux intégrés pour une gestion propre des ordinateurs et chargeurs.""",
        "specifications": {
            "Longueur totale": "300 cm (3 mètres)",
            "Largeur": "140 à 160 cm (double poste face-à-face)",
            "Capacité": "4 postes de travail complets",
            "Rangements": "Caissons latéraux intégrés avec tiroirs à clé et emplacements PC",
            "Structure": "Acier blanc thermo-laqué renforcé & plateaux mélaminé chêne",
            "Accessoires": "Panneaux écrans séparateurs & passe-câbles intégrés"
        }
    },
    {
        "name": "Bureau de Direction 160cm Modèle Trapèze (Finition Graphite & Crème)",
        "sku": "BUR-DIR-160CM-TRAPEZE-225K",
        "price": 225000,
        "stock": 8,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043816032_ad2df0d7.jpg"],
        "target_img_names": ["bureau-direction-160cm-trapeze-graphite-creme.webp"],
        "short_description": "Bureau exécutif de direction 160 cm haut de gamme, plateau graphite texturé, panneau frontal incliné design trapèze crème et grand caisson retour latéral.",
        "description": """Ce bureau exécutif de direction 160 cm modèle Trapèze impose une autorité raffinée et un design contemporain exceptionnel. Sa ligne asymétrique alliant un pied incliné trapézoïdal crème et un imposant plateau gris graphite en fait un choix privilégié des directeurs généraux et cadres supérieurs.

Points forts :
- Grand plateau de 160 cm en bois texturé gris graphite noble anti-rayures.
- Voile de fond et pied incliné trapézoïdal bicolore crème et graphite pour un impact visuel architectural.
- Caisson retour latéral XXL intégré avec tiroirs, étagères et aérations professionnelles.
- Trappe top access en aluminium brossé intégrée pour passage de câbles d'ordinateurs et téléphones de direction.""",
        "specifications": {
            "Longueur": "160 cm",
            "Largeur plateau": "80 cm",
            "Hauteur": "75 cm",
            "Coloris": "Gris graphite texturé & Crème sablé",
            "Caisson": "Grand caisson retour latéral avec serrure",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Bureau de Direction 160cm Modèle Horizon (Noyer Noble & Lignes Métal Brossé)",
        "sku": "BUR-DIR-160CM-HORIZON-225K",
        "price": 225000,
        "stock": 8,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043821493_1463de3c.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043827061_4f8c53cf.jpg"
        ],
        "target_img_names": [
            "bureau-direction-160cm-horizon-noyer-metal.webp",
            "bureau-direction-160cm-horizon-ambiance.webp"
        ],
        "short_description": "Bureau de direction 160 cm de grand standing, bois noyer sombre, panneau frontal orné de baguettes horizontales métallisées et meuble de retour spacieux.",
        "description": """Le Bureau de Direction 160 cm Modèle Horizon est conçu pour les espaces professionnels haut de gamme. Sa façade signature arbore d'élégantes baguettes horizontales en aluminium brossé intégrées sur un fond sombre noyer / anthracite, conférant une prestance immédiate au bureau de direction.

Points forts :
- Plateau principal spacieux de 160 cm garantissant un confort d'écriture et de travail sur ordinateur optimal.
- Voile de fond élégant agrémenté de 3 lignes horizontales chromées satinées.
- Retour d'angle spacieux comprenant rangements fermés à clé pour documents confidentiels et classeurs.
- Boîtier passe-câbles encastré sur le plateau et sur le caisson.""",
        "specifications": {
            "Longueur": "160 cm",
            "Largeur": "80 cm",
            "Hauteur": "75 cm",
            "Coloris": "Noyer sombre / Anthracite satiné avec inserts chrome",
            "Rangements": "Meuble retour latéral avec tiroirs à clé",
            "Finition": "Mélaminé haute résistance anti-chocs et anti-rayures"
        }
    },
    {
        "name": "Bureau de Direction 160cm Modèle Arche Prestige (Acajou Foncé & Motif Arqué)",
        "sku": "BUR-DIR-160CM-ARCHE-225K",
        "price": 225000,
        "stock": 6,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043841203_40ba8dad.jpg"],
        "target_img_names": ["bureau-direction-160cm-arche-prestige-acajou.webp"],
        "short_description": "Bureau de direction 160 cm boisé acajou foncé, voile de fond sculpté en demi-arche avec persiennes crème et caisson retour d'angle massif.",
        "description": """Le Bureau de Direction Modèle Arche Prestige 160 cm se distingue par son travail ébénisterie remarquable. Son panneau de modestie frontal présente une superbe découpe en arche intégrée avec persiennes bicolores crème et acajou, conférant une atmosphère noble, chaleureuse et solennelle à votre cabinet ou bureau de direction.

Points forts :
- Finition acajou / noyer foncé rehaussée d'un panneau frontal sculpté en arc de cercle avec lamelles persiennes design.
- Large plateau de 160 cm avec bordures adoucies anti-chocs.
- Caisson d'angle retour massif offrant de multiples tiroirs et une grande surface de pose d'appoint pour imprimante ou téléphone.
- Structure stable et lourde assurant une durabilité de très nombreuses années.""",
        "specifications": {
            "Longueur": "160 cm",
            "Largeur": "80 cm",
            "Hauteur": "75 cm",
            "Style": "Direction classique & prestige contemporain",
            "Coloris": "Acajou / Noyer foncé et crème lin",
            "Caisson": "Retour d'angle avec tiroirs sécurisés"
        }
    },
    {
        "name": "Poste de Travail Double Collé Face-à-Face 140cm avec Cloisons Acoustiques",
        "sku": "BUR-DOUBLE-COLLE-140CM-325K",
        "price": 325000,
        "stock": 6,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043861810_ad4c936d.jpg"],
        "target_img_names": ["bureau-double-colle-140cm-cloisons-chene-alu.webp"],
        "short_description": "Poste de travail double 140 cm en face-à-face, équipé de cloisons séparatrices vitrées mi-hauteur et caissons 3 tiroirs à clé en bois chêne naturel et profilés aluminium.",
        "description": """Ce poste de travail double 140 cm (bureau 2 collé) offre le parfait équilibre entre collaboration d'équipe et confidentialité individuelle. Ses parois séparatrices à profilés aluminium et vitrages sablés délimitent clairement chaque espace de travail tout en maintenant la luminosité naturelle de la pièce.

Points forts :
- 2 postes de travail ergonomiques de 140 cm chacun positionnés en vis-à-vis.
- Cloisons de séparation acoustiques et visuelles à châssis aluminium avec panneaux bicolores chêne et vitrage sablé rayé.
- 2 caissons mobiles 3 tiroirs inclus avec serrures pour sécuriser les effets personnels et documents de travail.
- Passe-câbles intégrés sur chaque plateau pour garder un espace dégagé et ordonné.""",
        "specifications": {
            "Dimensions plateau": "140 cm (L) x 120-140 cm (P total)",
            "Configuration": "Poste double face-à-face (2 utilisateurs)",
            "Cloisons": "Panneaux aluminium avec partie supérieure vitrée dépolie",
            "Caissons": "Caissons 3 tiroirs verrouillables à clé",
            "Coloris": "Chêne naturel clair, blanc et aluminium anodisé gris"
        }
    },
    {
        "name": "Fauteuil Présidentiel de Direction Cuir Capitonnage Losanges Chromé",
        "sku": "CHAISE-DIR-CAPITONNE-NOIR-95K",
        "price": 95000,
        "stock": 15,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043916052_74bbc680.jpg"],
        "target_img_names": ["fauteuil-direction-capitonne-losange-cuir-noir.webp"],
        "short_description": "Fauteuil présidentiel haut dossier capitonné en cuir synthétique premium noir, motifs losanges à boutons tapissier, accoudoirs et piètement chromé haute résistance.",
        "description": """Ce fauteuil présidentiel de grand luxe est l'incarnation même du pouvoir et du confort au sommet de l'entreprise. Son très haut dossier capitonné en losanges avec boutons tapissier procure un soutien anatomique parfait de la tête jusqu'aux lombaires, complété par des accoudoirs chromés gainés.

Points forts :
- Dossier très haut présidentiel avec capitonnage losange rembourré de mousse haute résilience indéformable.
- Revêtement en cuir polyuréthane premium respirant, résistant aux frottements et facile à nettoyer.
- Vérin à gaz pneumatique classe 4 pour réglage fluide de la hauteur d'assise.
- Mécanisme basculant avec blocage multi-positions et réglage de la tension de bascule.
- Piètement étoile 5 branches en acier chromé poli avec roulettes doubles silencieuses anti-rayures pour tous types de sols.""",
        "specifications": {
            "Type": "Fauteuil présidentiel de direction grand confort",
            "Matière": "Cuir synthétique premium et acier chromé brillant",
            "Dossier": "Haut dossier capitonné à boutons tapissier",
            "Mécanisme": "Bascule inclinable & réglage hauteur par vérin pneumatique",
            "Accoudoirs": "Acier chromé avec manchettes capitonnées",
            "Poids max supporté": "150 kg",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Fauteuil de Direction Ergonomique Cuir Plissé Prestige (Accoudoirs Chromés)",
        "sku": "CHAISE-DIR-PLISSE-PRESTIGE-95K",
        "price": 95000,
        "stock": 15,
        "src_imgs": [
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043929699_698bdfcf.jpg",
            r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043937053_4218eb89.jpg"
        ],
        "target_img_names": [
            "fauteuil-direction-ergonomique-cuir-plisse-noir.webp",
            "fauteuil-direction-ergonomique-cuir-plisse-chocolat.webp"
        ],
        "short_description": "Fauteuil de direction exécutif en cuir souple avec rainurage ergonomique plissé en éventail, coussin de tête rembourré et accoudoirs chromés confortables.",
        "description": """Alliant ergonomie de pointe et élégance classique, ce fauteuil de direction exécutif se caractérise par son dossier sculpté de cannelures verticales plissées qui épousent naturellement la courbure de la colonne vertébrale. Disponible en noir profond ou en marron chocolat chaleureux.

Points forts :
- Dossier anatomique avec appui-tête intégré épais et surpiqûres en éventail épousant les mouvements du dos.
- Assise ultra-moelleuse avec double couche de rembourrage pour les longues journées de travail sans fatigue.
- Accoudoirs cintrés chromés équipés de coussinets rembourrés doux au toucher.
- Base solide 5 branches en métal chromé avec roulettes renforcées pivotantes à 360°.""",
        "specifications": {
            "Coloris disponibles": "Noir exécutif / Marron chocolat",
            "Revêtement": "Cuir PU souple haute résistance",
            "Fonctions": "Rotation 360°, réglage de hauteur, bascule centrée",
            "Accoudoirs": "Chromés avec manchettes cuir rembourrées",
            "Base": "Étoile 5 branches en métal chromé miroir",
            "Charge maximale": "140 kg"
        }
    },
    {
        "name": "Fauteuil de Bureau Ergonomique Mesh Respirant avec Têtière J068A",
        "sku": "CHAISE-ERGO-MESH-J068A-93K",
        "price": 93000,
        "stock": 20,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043957672_4305dddc.jpg"],
        "target_img_names": ["fauteuil-bureau-ergonomique-mesh-tetiere-j068a.webp"],
        "short_description": "Chaise de bureau ergonomique professionnelle modèle J068A avec dossier en résille respirante anti-transpiration, appui-tête orientable, soutien lombaire et pied alu chromé.",
        "description": """Le fauteuil ergonomique J068A est le choix n°1 des professionnels de l'informatique, comptables, créatifs et managers passant de longues heures assis. Grâce à sa maille mesh haute respirabilité, il évacue la chaleur corporelle et procure une aération continue particulièrement appréciée à Bamako.

Points forts :
- Dossier en résille mesh haute résistance élastique garantissant un maintien dorsal ventilé et sans transpiration.
- Appui-tête 2D réglable en hauteur et en inclinaison pour soulager les tensions cervicales.
- Soutien lombaire réglable intégré pour prévenir les maux de dos et corriger la posture.
- Accoudoirs réglables en hauteur en forme de T avec coussinets en polyuréthane souple.
- Assise rembourrée de mousse haute densité recouverte de tissu résistant aux frottements.
- Piètement robuste en aluminium poli chromé résistant à la corrosion.""",
        "specifications": {
            "Modèle": "J068A Pro Ergonomic Series",
            "Dossier": "Toile mesh résille aérée respirante noire",
            "Têtière": "Appui-tête réglable hauteur et inclinaison",
            "Soutien": "Support lombaire actif réglable",
            "Accoudoirs": "Accoudoirs réglables en T",
            "Mécanisme": "Synchrone basculant avec blocage et réglage de force",
            "Base": "Aluminium chromé 5 branches sur roulettes nylon",
            "Charge maximale": "135 kg"
        }
    },
    {
        "name": "Bureau de Direction Grand Luxe 180cm avec Caisson Latéral XXL",
        "sku": "BUR-DIR-180CM-LUXE-270K",
        "price": 270000,
        "stock": 5,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796043973328_94387435.jpg"],
        "target_img_names": ["bureau-direction-grand-luxe-180cm-anthracite-bois.webp"],
        "short_description": "Bureau d'apparat et de direction prestige de 180 cm, finition bois texturé gris anthracite avec liseré bois naturel et caisson de retour latéral géant.",
        "description": """Impressionnant et magistral, ce bureau de direction grand luxe de 180 cm est destiné aux présidents d'institutions, directeurs généraux et bureaux d'apparat. Son plan de travail spacieux de 1,80 mètre et son caisson retour massif accueillent sans encombre plusieurs écrans d'ordinateurs, dossiers et accessoires de direction.

Points forts :
- Envergure prestigieuse de 180 cm de long pour une présence imposante dans votre bureau.
- Coloris gris anthracite texturé rehaussé d'une bande de contraste inférieure en bois noyer naturel.
- Grand plateau surélevé avec boîtier passe-câbles intégré en aluminium anodisé.
- Caisson retour latéral géant avec tiroirs à serrure centralisée, grande niche de rangement et grilles de ventilation intégrées.
- Finition résistante aux chocs, aux rayures et aux variations de température.""",
        "specifications": {
            "Longueur plateau": "180 cm",
            "Largeur": "80 à 90 cm",
            "Hauteur": "75 cm",
            "Coloris": "Gris anthracite texturé & accent noyer naturel",
            "Rangements": "Caisson latéral XXL avec tiroirs et compartiments fermés",
            "Garantie": "2 ans constructeur"
        }
    },
    {
        "name": "Bureau de Direction Hongwei Y-8516A 160cm (Bicolore Café & Crème Lignes Or)",
        "sku": "BUR-DIR-160CM-HONGWEI-Y8516A-225K",
        "price": 225000,
        "stock": 8,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796044019192_b8c62346.jpg"],
        "target_img_names": ["bureau-direction-hongwei-y8516a-160cm-cafe-creme-or.webp"],
        "short_description": "Bureau de direction 160 cm série catalogue Hongwei Y-8516A, alliance bicolore bois café et crème sablé avec inserts horizontaux dorés et caisson retour ergonomique.",
        "description": """Issu de la prestigieuse série Triamine Plate Series de chez Hongwei (modèle officiel Y-8516A), ce bureau de direction 160 cm séduit par son élégance géométrique et ses détails dorés soignés.

Points forts :
- Plateau principal 160 x 80 cm en mélamine triamine haute densité couleur café texturé avec sous-main crème intégré.
- Façade bicolore crème sablée ornée de 2 liserés décoratifs dorés soulignant l'architecture contemporaine du meuble.
- Caisson retour latéral à 3 tiroirs verrouillables et compartiment fermé pour vos unités centrales et dossiers sensibles.
- Poids de structure de 96 kg garantissant une stabilité inébranlable sans aucune vibration.""",
        "specifications": {
            "Modèle": "Hongwei Y-8516A Triamine Plate Series",
            "Dimensions": "1600 mm (L) x 800 mm (P) x 750 mm (H)",
            "Poids net": "96 kg (structure très robuste)",
            "Volume colis": "0.23 m³ (3 colis)",
            "Coloris": "Café bois texturé & Crème sablé avec lignes dorées",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Bureau de Direction Hongwei W74-16 160cm (Inserts Ambre & Café Prestige)",
        "sku": "BUR-DIR-160CM-HONGWEI-W74-16-225K",
        "price": 225000,
        "stock": 8,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796044029021_44b3c925.jpg"],
        "target_img_names": ["bureau-direction-hongwei-w74-16-160cm-ambre-cafe.webp"],
        "short_description": "Bureau de direction 160 cm modèle W74-16, bicolore café et crème avec accents sculptés en arche couleur ambre/orange et grand caisson retour.",
        "description": """Le modèle de direction W74-16 de la collection Hongwei Triamine Plate se singularise par ses inserts courbés signature de couleur ambre / oranger sur le caisson et le montant gauche. Un bureau moderne et énergique pour les leaders visionnaires.

Points forts :
- Dimensions optimales de 160 cm adaptées à tous les bureaux de direction.
- Plateaux et voiles bicolores café et crème avec inserts galbés ambre apportant un dynamisme visuel unique.
- Caisson retour complet avec tiroirs, étagère fermée et fentes d'aération latérales.
- Passe-câbles intégré pour un câblage ordonné et sécurisé.""",
        "specifications": {
            "Modèle": "Hongwei W74-16 Triamine Plate Series",
            "Dimensions": "1600 mm (L) x 800 mm (P) x 750 mm (H)",
            "Poids net": "96 kg",
            "Volume": "0.23 m³",
            "Coloris": "Café foncé, crème sablé et touches ambre doré",
            "Garantie": "2 ans"
        }
    },
    {
        "name": "Bureau Professionnel Classique Noyer 120cm (4 Tiroirs + Porte Sécurisée)",
        "sku": "BUR-CLASSIQUE-NOYER-120CM-75K",
        "price": 75000,
        "stock": 15,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796044050073_19983724.jpg"],
        "target_img_names": ["bureau-classique-noyer-120cm-tiroirs-porte.webp"],
        "short_description": "Bureau de travail robuste 120 cm en bois noyer foncé, équipé d'un caisson 3 tiroirs à droite, un tiroir central sous plateau et un placard fermé à gauche fermant à clé.",
        "description": """Le Bureau Professionnel Classique Noyer 120 cm est le modèle de référence plébiscité par les administrations, cabinets de gestion, écoles et bureaux d'entreprise à Bamako. Pratique, extrêmement robuste et compact, il offre une capacité de rangement maximale avec ses 4 tiroirs et son placard sécurisé.

Points forts :
- 1 tiroir central sous plan pour les fournitures courantes et stylos.
- 1 caisson droit de 3 tiroirs avec poignées argentées et serrure à clé.
- 1 placard latéral gauche avec porte battante fermant à clé pour archiver classeurs ou dossiers volumineux.
- Bordure avant protégée par un profilé triple rainure anti-usure pour préserver les rebords.
- Plateau bois noyer foncé chaleureux et résistant aux tâches d'encre et frottements.""",
        "specifications": {
            "Longueur": "120 cm",
            "Largeur": "60 cm",
            "Hauteur": "75 cm",
            "Rangements": "4 tiroirs + 1 placard à porte battante (serrures incluses)",
            "Matière": "Panneaux de particules haute densité mélaminé noyer",
            "Poignées": "Aluminium brossé ergonomique",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Bureau Professionnel Classique Noyer 140cm (4 Tiroirs + Porte Sécurisée)",
        "sku": "BUR-CLASSIQUE-NOYER-140CM-92K",
        "price": 92000,
        "stock": 15,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796044050073_19983724.jpg"],
        "target_img_names": ["bureau-classique-noyer-140cm-tiroirs-porte.webp"],
        "short_description": "Grand bureau classique 140 cm en bois noyer, grande surface de travail avec 4 tiroirs à clé, grand placard à porte battante et bordure renforcée.",
        "description": """Version grand format 140 cm du bureau professionnel classique noyer, offrant un dégagement supérieur pour les jambes et une surface de travail confortable pour installer un écran d'ordinateur, une imprimante et vos documents de travail simultanément.

Points forts :
- Longueur confortable de 140 cm pour une aisance de travail accrue.
- Caisson 3 tiroirs à droite avec fermeture à clé centralisée.
- Tiroir central pour stylos, calculatrice et bloc-notes.
- Placard gauche grande contenance à porte battante fermant à clé.
- Baguette de protection d'angle alu protégeant la tranche avant du plateau.""",
        "specifications": {
            "Longueur": "140 cm",
            "Largeur": "70 cm",
            "Hauteur": "75 cm",
            "Rangements": "4 tiroirs + 1 grand placard sécurisé",
            "Coloris": "Noyer foncé chaleureux",
            "Garantie": "1 an"
        }
    },
    {
        "name": "Bureau Compact Professionnel Dubaï 120cm (3 Tiroirs à Serrure Latérale)",
        "sku": "BUR-COMPACT-DUBAI-120CM-52K",
        "price": 52500,
        "stock": 25,
        "src_imgs": [r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded\media_1796044059366_cdb7d74f.jpg"],
        "target_img_names": ["bureau-compact-dubai-120cm-3-tiroirs-hetre-noir.webp"],
        "short_description": "Bureau professionnel import Dubaï 120 cm, bicolore hêtre et flancs noirs, avec caisson 3 tiroirs suspendu à serrure de sécurité, idéal télétravail et bureaux.",
        "description": """Le bureau compact 120 cm 'Série Dubaï' est le meuble idéal pour équiper rapidement et au meilleur prix les bureaux individuels, postes administratifs, chambres d'étudiants ou espaces de télétravail à domicile.
Son design épuré bicolore bois hêtre naturel et structure noire s'intègre harmonieusement dans tous les décors.

Points forts :
- Format compact ergonomique de 120 cm idéal pour optimiser l'espace au sol.
- Caisson 3 tiroirs à poignées intégrées avec serrure pour mettre vos dossiers sous clé.
- Plateau robuste et facile à nettoyer avec chants arrondis confortables pour les poignets.
- Excellent rapport qualité-prix sur le marché malien.""",
        "specifications": {
            "Longueur": "120 cm",
            "Largeur": "60 cm",
            "Hauteur": "75 cm",
            "Rangement": "Caisson 3 tiroirs avec serrure",
            "Coloris": "Plateau hêtre clair et structure noire mate",
            "Poids": "28 kg",
            "Garantie": "1 an"
        }
    }
]

print(f"--- TRAITEMENT DE {len(PRODUCTS)} PRODUITS MOBILIER & BUREAU ---")

deployed_products = []

for item in PRODUCTS:
    print(f"\nTraitement de : {item['name']} ({item['price']} FCFA)")
    
    # Conversion des images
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
            # Si le webp existe deja
            if os.path.exists(dest_path):
                saved_img_names.append(target_name)
                with open(dest_path, 'rb') as f:
                    b64_imgs.append(base64.b64encode(f.read()).decode('utf-8'))

    # Sauvegarde BDD Locale
    slug = slugify(item['name'])
    product = Product.objects.filter(sku=item['sku']).first()
    if not product:
        product = Product.objects.filter(slug=slug).first()
    
    if not product:
        product = Product(
            name=item['name'],
            slug=slug,
            sku=item['sku'],
            category=cat,
            brand=brand,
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
        product.category = cat
        product.brand = brand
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
            "price": item["price"],
            "stock": item["stock"],
            "short_description": item["short_description"],
            "description": item["description"],
            "specifications": item["specifications"]
        },
        "images": list(zip(saved_img_names, b64_imgs))
    })

# Génération du script serveur autonome
server_script_code = f'''# Auto-generated script to deploy Lot 19 Mobilier & Bureautique on o2switch
import os
import sys
import base64
from decimal import Decimal
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.utils.text import slugify
from django.conf import settings
from shop.models import Product, Category, Brand, ProductImage

MEDIA_ROOT = os.path.join(settings.MEDIA_ROOT, 'products')
os.makedirs(MEDIA_ROOT, exist_ok=True)

ITEMS = {repr(deployed_products)}

def deploy():
    print("=== DÉPLOIEMENT LOT 19 MOBILIER & BUREAUTIQUE SUR O2SWITCH ===")
    brand = Brand.objects.filter(slug="onizuka-confort").first()
    if not brand:
        brand = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand:
        brand = Brand.objects.create(
            name="Onizuka Confort",
            slug="onizuka-confort",
            description="Mobilier de bureau, salons d'attente et confort haut de gamme pour entreprises et particuliers à Bamako."
        )

    cat = Category.objects.filter(slug="bureaux-salons-attente").first()
    if not cat:
        cat = Category.objects.filter(slug="meubles-mobilier").first() or Category.objects.first()

    for item in ITEMS:
        pdata = item["data"]
        slug = slugify(pdata["name"])
        product = Product.objects.filter(sku=pdata["sku"]).first()
        if not product:
            product = Product.objects.filter(slug=slug).first()

        if not product:
            product = Product(
                name=pdata["name"],
                slug=slug,
                sku=pdata["sku"],
                category=cat,
                brand=brand,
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
            product.category = cat
            product.brand = brand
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

    print("\\n=== TOUS LES PRODUITS DU LOT 19 ONT ÉTÉ DÉPLOYÉS AVEC SUCCÈS SUR LE SERVEUR O2SWITCH ===")

if __name__ == '__main__':
    deploy()
'''

server_script_path = os.path.join(BASE_DIR, 'scripts', 'import_server_lot19_mobilier.py')
with open(server_script_path, 'w', encoding='utf-8') as f:
    f.write(server_script_code)

print(f"\n[SUCCES] Script serveur généré : {server_script_path} ({os.path.getsize(server_script_path)} octets)")
