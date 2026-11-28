"""
ONIZUKA SHOP - Script d'importation serveur universel (Lot 11 - Salons, Tables, Chaises, Coiffeuse, Lits)
Compatible 100% PostgreSQL / SQLite sans conflit d'IDs primaires (PK).
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.core.cache import cache
from shop.models import Category, Brand, Product, ProductImage


def get_or_create_cat(slug, name, parent=None, order=0):
    cat = Category.objects.filter(slug=slug).first()
    if not cat:
        cat = Category.objects.create(slug=slug, name=name, parent=parent, is_active=True, order=order)
    return cat


def main():
    print("=" * 65)
    print("🚀 IMPORTATION SERVEUR ONIZUKA SHOP (LOT 11 - MOBILIER & SALONS)")
    print("=" * 65)

    # 1. Marque Onizuka Confort
    brand = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand:
        brand = Brand.objects.filter(slug="onizuka-confort").first()
    if not brand:
        brand = Brand.objects.create(name="Onizuka Confort", slug="onizuka-confort", is_active=True)

    # 2. Catégories robustes par slug
    parent_meuble = Category.objects.filter(slug__in=['meubles-mobilier', 'meubles-armoires', 'meubles-maison']).first()
    if not parent_meuble:
        parent_meuble = get_or_create_cat('meubles-mobilier', 'Meubles & Mobilier', order=4)

    cat_salons = Category.objects.filter(slug__in=['le-salon-sejour', 'salon-sejour']).first()
    if not cat_salons:
        cat_salons = get_or_create_cat('le-salon-sejour', 'Le Salon & Séjour', parent=parent_meuble, order=1)

    cat_sam = Category.objects.filter(slug__in=['salle-a-manger-tables', 'salle-a-manger']).first()
    if not cat_sam:
        cat_sam = get_or_create_cat('salle-a-manger-tables', 'Salle à Manger & Tables', parent=parent_meuble, order=2)

    cat_bureau_attente = Category.objects.filter(slug='bureaux-salons-attente').first()
    if not cat_bureau_attente:
        cat_bureau_attente = get_or_create_cat('bureaux-salons-attente', "Bureaux & Salons d'Attente", parent=parent_meuble, order=3)

    cat_coiffeuses = Category.objects.filter(slug='coiffeuses-miroirs').first()
    if not cat_coiffeuses:
        cat_coiffeuses = get_or_create_cat('coiffeuses-miroirs', 'Coiffeuses & Miroirs', parent=parent_meuble, order=4)

    cat_commodes = Category.objects.filter(slug__in=['buffets-commodes', 'armoires-dressings']).first()
    if not cat_commodes:
        cat_commodes = get_or_create_cat('buffets-commodes', 'Buffets & Commodes', parent=parent_meuble, order=5)

    cat_chambre = Category.objects.filter(slug__in=['chambre-a-coucher', 'matelas-literie']).first()
    if not cat_chambre:
        cat_chambre = get_or_create_cat('chambre-a-coucher', 'Chambre à Coucher', parent=parent_meuble, order=6)

    catalog = [
        # 1. Mini salon 4 places
        {
            'sku': "MINI-SALON-4P-260",
            'name': "Mini Salon 4 Places en Velours Design Coquillage avec Table Basse Marbre & Pieds Dorés",
            'slug': "mini-salon-4-places-velours-coquillage-table-marbre-260k",
            'category': cat_bureau_attente,
            'price': 260000,
            'description': (
                "Ensemble mini salon 4 places complet ultra-chic et contemporain comprenant 1 canapé 2 places festonné "
                "style coquillage, 2 fauteuils individuels arrondis assortis et 1 table basse design avec plateau marbre "
                "et piètement doré. Confectionné en velours soyeux haute densité anti-taches au toucher doux et capitonnage "
                "confortable. Piétement effilé en acier doré inoxydable anti-rayures. Parfaitement adapté pour une terrasse "
                "couverte, un salon de détente, une salle d'attente d'entreprise, un cabinet médical ou un espace VIP. "
                "Disponible en plusieurs superbes coloris : Jaune Moutarde Solaire, Gris Perle / Argent et Rouge Rubis."
            ),
            'short_description': "Mini salon 4 places velours coquillage, pieds métal or et table basse marbre pour terrasse ou attente.",
            'is_featured': True,
            'images': [
                ("products/mini-salon-4p-velours-jaune-or-ambiance.webp", "Mini salon 4 places velours jaune moutarde et table basse marbre"),
                ("products/mini-salon-4p-velours-gris-argent.webp", "Mini salon 4 places velours gris ciel et table tiroirs marbre"),
                ("products/mini-salon-4p-velours-rouge-rubis.webp", "Mini salon 4 places velours rouge rubis framboise complet"),
                ("products/mini-salon-canape-2p-velours-jaune.webp", "Canapé 2 places velours jaune coquillage pieds dorés"),
                ("products/mini-salon-canape-2p-velours-rouge.webp", "Canapé 2 places velours rouge rubis coquillage pieds dorés"),
                ("products/mini-salon-fauteuil-coquille-rouge.webp", "Fauteuil coquille individuel velours rouge et pieds or"),
            ]
        },
        # 2. Salle à manger 6 places
        {
            'sku': "SAM-6P-VERRE-240",
            'name': "Salle à Manger 6 Places Complète Table Verre Trempé Sérigraphié & 6 Chaises Capitonnées",
            'slug': "salle-a-manger-6-places-table-verre-trempe-6-chaises-240k",
            'category': cat_sam,
            'price': 240000,
            'description': (
                "Superbe ensemble salle à manger 6 personnes complet comprenant une grande table à plateau en verre trempé "
                "sécurit sérigraphié ultra-résistant aux rayures et à la chaleur, reposant sur un piètement laqué blanc sculpté "
                "robuste, accompagné de 6 chaises grand confort au dossier haut capitonné en similicuir résistant et liseré contrasté. "
                "Plusieurs décors graphiques contemporains disponibles : Rose Rouge d'Art sur fond noir, Arabesques Dorées royales, "
                "Lignes Géométriques Abstraites ou Carreaux Blancs et Vert d'Eau givrés."
            ),
            'short_description': "Salle à manger 6 places avec table verre trempé haute résistance et 6 chaises capitonnées.",
            'is_featured': True,
            'images': [
                ("products/sam-6p-verre-fleur-rouge-noir.webp", "Salle à manger 6 places table verre noir motif fleur rouge"),
                ("products/sam-6p-verre-arabesque-or-noir.webp", "Salle à manger 6 places table verre motif arabesque or"),
                ("products/sam-6p-verre-geometrique-noir-blanc.webp", "Salle à manger 6 places table verre motifs géométriques noir blanc"),
                ("products/sam-6p-verre-carreaux-vert-blanc.webp", "Salle à manger 6 places table verre quadrillé vert d'eau blanc"),
            ]
        },
        # 3. Miroir mobile avec étagère
        {
            'sku': "MIR-MOB-RANG-37",
            'name': "Grand Miroir Mobile Psyché sur Roulettes 360° avec Étagères de Rangement & Penderie",
            'slug': "miroir-mobile-psyche-roulettes-etagere-rangement-37k",
            'category': cat_coiffeuses,
            'price': 37000,
            'description': (
                "Grand miroir psyché vertical en pied monté sur une armature métallique laquée ultra-robuste avec 4 roulettes "
                "pivotantes 360° équipées de freins de blocage. Dispose à l'arrière d'étagères de rangement à plusieurs niveaux "
                "pour cosmétiques, parfums et maquillage, ainsi que d'une étagère basse grillagée pour poser chaussures ou sacs. "
                "Pratique, léger, maniable et très élégant pour chambre à coucher, dressing, couloir ou boutique de mode à Bamako. "
                "Disponible en finitions Noir, Blanc et Rose."
            ),
            'short_description': "Miroir psyché mobile sur roulettes avec étagères arrière et plateau inférieur de rangement.",
            'is_featured': False,
            'images': [
                ("products/miroir-mobile-roulettes-etagere-rangement.webp", "Miroir mobile psyché sur roulettes avec étagères noir blanc rose"),
            ]
        },
        # 4. Table basse simple
        {
            'sku': "TAB-BAS-MOD-68K",
            'name': "Table Basse de Salon Contemporaine Double Plateau en Verre Trempé Haute Résistance",
            'slug': "table-basse-salon-double-plateau-verre-trempe-68k",
            'category': cat_salons,
            'price': 68500,
            'description': (
                "Table basse rectangulaire moderne avec plateau supérieur en verre trempé biseauté ultra-résistant et tablette "
                "inférieure de rangement pour revues, télécommandes et accessoires. Châssis métallique renforcé assurant une stabilité "
                "parfaite au salon. Proposée en plusieurs modèles prestigieux aux finitions soignées : "
                "Modèle 956-1 (Verre noir et lignes argentées avec pieds bicolores or), Modèle 128-12 (Motif fleur stylisé et piètement trapézoïdal), "
                "Modèle T20-5 (Rosace centrale argentée et côtés découpés au laser façon arabesques), Modèle 125-17 (Effet marbre noir Marquina) "
                "et Modèle HS-1 (Graphisme résille géométrique origami)."
            ),
            'short_description': "Table basse de salon moderne double plateau en verre trempé design et piètement renforcé.",
            'is_featured': False,
            'images': [
                ("products/table-basse-moderne-956-1-noir-or.webp", "Table basse moderne modèle 956-1 verre noir et pieds or"),
                ("products/table-basse-moderne-128-12-motif-fleur.webp", "Table basse moderne modèle 128-12 verre noir motif fleur"),
                ("products/table-basse-moderne-t20-5-rosace-arabesque.webp", "Table basse moderne modèle T20-5 rosace et arabesques"),
                ("products/table-basse-moderne-125-17-marbre-marquina.webp", "Table basse moderne modèle 125-17 marbre noir marquina"),
                ("products/table-basse-moderne-hs-1-geometrique-resille.webp", "Table basse moderne modèle HS-1 géométrique résille"),
            ]
        },
        # 5. Salle à manger 4 places
        {
            'sku': "SAM-4P-MOD-165",
            'name': "Ensemble Salle à Manger 4 Places Table Marbre Moderne & 4 Chaises Scandinaves Grand Confort",
            'slug': "salle-a-manger-4-places-table-marbre-4-chaises-scandinaves-165k",
            'category': cat_sam,
            'price': 165000,
            'description': (
                "Ensemble salle à manger 4 places compact et très chic idéal pour villas, appartements et cuisines modernes. "
                "Comprend une table haute résistance avec plateau effet marbre / céramique aux coins adoucis et piètement tubulaire "
                "en acier noir mat fuselé, accompagnée de 4 chaises scandinaves ergonomiques enveloppantes avec assise rembourrée "
                "en similicuir texturé facile à nettoyer. Disponible en format carré ou rectangulaire dans de splendides teintes : "
                "Marbre Blanc Carrare (avec chaises grises ou chaises noires), Marbre Gris Ardoise, Marbre Caramel Camel, "
                "Marbre Impérial Taupe ou Marbre Noir veiné or avec chaises orange cognac."
            ),
            'short_description': "Salle à manger 4 places table marbre céramique et 4 chaises ergonomiques scandinaves.",
            'is_featured': True,
            'images': [
                ("products/sam-4p-carre-marbre-blanc-chaises-grises.webp", "Salle à manger 4 places table carrée marbre blanc et chaises grises"),
                ("products/sam-4p-rect-marbre-blanc-chaises-noires.webp", "Salle à manger 4 places table rectangulaire marbre carrare et chaises noires"),
                ("products/sam-4p-rect-marbre-gris-ardoise.webp", "Salle à manger 4 places table rectangulaire marbre gris ardoise"),
                ("products/sam-4p-rect-marbre-caramel-camel.webp", "Salle à manger 4 places table marbre caramel et chaises camel"),
                ("products/sam-4p-carre-marbre-imperial-taupe.webp", "Salle à manger 4 places table carrée marbre impérial et chaises taupe"),
                ("products/sam-4p-carre-marbre-noir-orange-cognac.webp", "Salle à manger 4 places table carrée marbre noir et chaises cognac"),
                ("products/sam-4p-carre-marbre-blanc-angle.webp", "Salle à manger 4 places marbre blanc vue d'angle"),
            ]
        },
        # 6. Ensemble complet meuble TV + table basse
        {
            'sku': "ENS-MEUBLE-TV-TAB-185",
            'name': "Ensemble Meuble TV Extensible & Grande Table Basse de Salon Assortie Design Italien",
            'slug': "ensemble-meuble-tv-extensible-table-basse-salon-assortie-185k",
            'category': cat_salons,
            'price': 185000,
            'description': (
                "Ensemble complet d'ameublement de salon prestige coordonné comprenant un grand meuble TV moderne extensible / modulable "
                "et une grande table basse de salon assortie. Conçu selon les codes du design contemporain italien avec finitions "
                "laquées haute brillance, plateaux en céramique effet marbre et caissons de rangement spacieux équipés de tiroirs "
                "coulissants silencieux. Décliné en plusieurs configurations de luxe : Modèle Galbé Gris Perle & Marbre avec table basse ronde "
                "rotative à double plateau, Modèle H60 Cappuccino & Marbre avec coffre rotatif, Modèle Noir Miroir & Champagne avec tiroirs chromés, "
                "Modèle Bois Noyer & Façades texturées dorées, ou Tables basses sculpturales ovales avec sphères dorées et bouts de canapé assortis."
            ),
            'short_description': "Ensemble meuble TV extensible et grande table basse coordonnée design italien avec tiroirs.",
            'is_featured': True,
            'images': [
                ("products/ens-tv-tab-galbe-gris-marbre-double-plateau.webp", "Ensemble meuble TV et table basse ronde rotative gris marbre"),
                ("products/ens-tv-tab-h60-cappuccino-marbre-rotatif.webp", "Ensemble meuble TV H60 et table basse rotative cappuccino marbre"),
                ("products/ens-tv-tab-rect-noir-miroir-champagne.webp", "Ensemble meuble TV et table basse rectangulaire noir miroir champagne"),
                ("products/ens-tv-tab-noyer-or-texture-tiroirs.webp", "Ensemble meuble TV et table basse noyer façades or texturées"),
                ("products/ens-tv-tab-noyer-creme-doree-tiroirs.webp", "Ensemble meuble TV et table basse noyer crème dorée"),
                ("products/table-basse-ovale-marbre-or-s-bout-canape.webp", "Table basse ovale marbre or en S avec bout de canapé"),
                ("products/table-basse-ovale-noir-marbre-sphere-levitante.webp", "Table basse ovale noir marbre sphère avec bout de canapé"),
                ("products/table-basse-ovale-or-marbre-double-sphere.webp", "Table basse ovale or marbre double sphère avec bout de canapé"),
            ]
        },
        # 7. Coiffeuse simple LED ondulée
        {
            'sku': "COIF-LED-OND-130",
            'name': "Coiffeuse Moderne avec Grand Miroir LED Tactile Ondulé, Rangements & Tabouret Design (COI024)",
            'slug': "coiffeuse-moderne-miroir-led-tactile-ondule-tabouret-130k",
            'category': cat_coiffeuses,
            'price': 130000,
            'description': (
                "Sublime coiffeuse de chambre modèle COI024 équipée d'un grand miroir asymétrique ondulé d'inspiration vaporeuse "
                "avec ruban LED tactile intégré à intensité lumineuse variable pour un maquillage parfait de jour comme de nuit. "
                "Plateau laqué blanc résistant avec 2 grands tiroirs coulissants ornés de poignées bijoux dorées, étagères de rangement "
                "verticales ouvertes pour disposer crèmes et parfums, pieds fuselés en métal noir et tabouret géométrique sculptural "
                "en acier ajouré avec assise moelleuse rembourrée bleu canard. Élégance et modernité réunies pour votre chambre."
            ),
            'short_description': "Coiffeuse design COI024 avec miroir LED ondulé tactile, 2 tiroirs bijoux et tabouret géométrique.",
            'is_featured': True,
            'images': [
                ("products/coiffeuse-led-ondule-blanc-or-tabouret-bleu.webp", "Coiffeuse design COI024 avec miroir LED ondulé et tabouret bleu"),
            ]
        },
        # 8. Lit 2 places + 2 chevets
        {
            'sku': "LIT-2P-CHEVET-185",
            'name': "Lit 2 Places Double Plateforme Bois Scandinave & 2 Tables de Chevet Nuit Assorties",
            'slug': "lit-2-places-plateforme-bois-scandinave-2-chevets-185k",
            'category': cat_chambre,
            'price': 185000,
            'description': (
                "Ensemble complet de couchage 2 places comprenant un grand lit double plateforme en bois robuste façon chêne clair "
                "avec tête de lit bicolore épurée bois et blanc, cadre de lit renforcé avec sommier à lattes rigides grande stabilité, "
                "et 2 tables de chevet assorties dotées chacune de 2 tiroirs coulissants indépendants à façades blanches contrastées. "
                "Design scandinave lumineux, sobre et chaleureux, idéal pour équiper élégamment une chambre parentale ou d'invités à Bamako."
            ),
            'short_description': "Lit 2 places plateforme bois scandinave avec tête de lit bicolore et 2 tables de chevet assorties.",
            'is_featured': True,
            'images': [
                ("products/lit-2p-chene-clair-2-chevets-tiroirs-blancs.webp", "Lit 2 places chêne clair plateforme avec 2 chevets tiroirs blancs"),
                ("products/lit-2p-bois-scandinave-matelas-2-chevets.webp", "Lit 2 places bois scandinave matelas et 2 tables de nuit"),
            ]
        },
        # 9. Canapé-lit convertible 2 places
        {
            'sku': "CAN-LIT-CONV-219",
            'name': "Canapé-Lit Convertible 2 Places XINYI STAR Dépliable sur Roulettes avec Coussins",
            'slug': "canape-lit-convertible-2-places-depliable-xinyi-star-219k",
            'category': cat_salons,
            'price': 219000,
            'description': (
                "Canapé-lit convertible 2 places escamotable nouvelle génération signé XINYI STAR. Se transforme en un instant "
                "en un véritable lit deux personnes confortable grâce à son mécanisme télescopique assisté monté sur roulettes "
                "silencieuses. Structure métallique renforcée blanche avec accoudoirs rembourrés, matelas en mousse haute densité "
                "résiliente et revêtement en tissu lin chiné gris anthracite respirant et résistant à l'usure. Livré complet avec "
                "2 coussins décoratifs déhoussables assortis. Idéal pour optimiser l'espace dans un studio, un salon ou une chambre d'amis à Bamako."
            ),
            'short_description': "Canapé-lit 2 places convertible télescopique sur roulettes XINYI STAR avec coussins inclus.",
            'is_featured': True,
            'images': [
                ("products/canape-lit-convertible-2p-xinyi-star-gris.webp", "Canapé lit convertible 2 places XINYI STAR dépliable gris anthracite"),
            ]
        },
        # 10. Commode meuble de rangement 2 portes
        {
            'sku': "CMD-2P-90K",
            'name': "Meuble Commode de Rangement & Meuble à Chaussures 2 Portes & 2 Tiroirs (5 Niveaux)",
            'slug': "meuble-commode-rangement-2-portes-2-tiroirs-5-etageres-90k",
            'category': cat_commodes,
            'price': 90000,
            'description': (
                "Meuble commode bahut d'entrée et de chambre polyvalent 2 grandes portes battantes et 2 tiroirs "
                "supérieurs indépendants pour clés et petits accessoires. Agencement intérieur optimisé comprenant "
                "5 larges niveaux d'étagères amovibles, offrant une capacité de rangement idéale pour chaussures, linge, "
                "vêtements ou dossiers. Disponible en deux superbes déclinaisons de finitions : "
                "Modèle Chêne Clair & Liserés Dorés avec piètement fuselé contemporain noir, ou Modèle Bois Acajou Royal "
                "avec miroir biseauté intégré sur la porte gauche et médaillon décoratif ouvragé."
            ),
            'short_description': "Commode de rangement 2 portes, 2 tiroirs et 5 étagères intérieures chêne doré ou acajou miroir.",
            'is_featured': False,
            'images': [
                ("products/commode-2p-chene-or-ferme.webp", "Commode de rangement 2 portes chêne clair et liserés dorés"),
                ("products/commode-2p-chene-or-interieur.webp", "Commode de rangement 2 portes chêne intérieur ouvert 5 étagères"),
                ("products/commode-2p-acajou-miroir-ferme.webp", "Commode de rangement 2 portes acajou avec miroir et médaillon"),
                ("products/commode-2p-acajou-interieur.webp", "Commode 2 portes acajou vue intérieure 5 étagères chaussures"),
            ]
        },
        # 9. Canapé-lit convertible 2 places
        {
            'sku': "CAN-LIT-CONV-219",
            'name': "Canapé-Lit Convertible 2 Places XINYI STAR Dépliable sur Roulettes avec Coussins",
            'slug': "canape-lit-convertible-2-places-depliable-xinyi-star-219k",
            'category': cat_salons,
            'price': 219000,
            'description': (
                "Canapé-lit convertible 2 places escamotable nouvelle génération signé XINYI STAR. Se transforme en un instant "
                "en un véritable lit deux personnes confortable grâce à son mécanisme télescopique assisté monté sur roulettes "
                "silencieuses. Structure métallique renforcée blanche avec accoudoirs rembourrés, matelas en mousse haute densité "
                "résiliente et revêtement en tissu lin chiné gris anthracite respirant et résistant à l'usure. Livré complet avec "
                "2 coussins décoratifs déhoussables assortis. Idéal pour optimiser l'espace dans un studio, un salon ou une chambre d'amis à Bamako."
            ),
            'short_description': "Canapé-lit 2 places convertible télescopique sur roulettes XINYI STAR avec coussins inclus.",
            'is_featured': True,
            'images': [
                ("products/canape-lit-convertible-2p-xinyi-star-gris.webp", "Canapé lit convertible 2 places XINYI STAR dépliable gris anthracite"),
            ]
        },
        # 10. Commode meuble de rangement 2 portes
        {
            'sku': "CMD-2P-90K",
            'name': "Meuble Commode de Rangement & Meuble à Chaussures 2 Portes & 2 Tiroirs (5 Niveaux)",
            'slug': "meuble-commode-rangement-2-portes-2-tiroirs-5-etageres-90k",
            'category': cat_commodes,
            'price': 90000,
            'description': (
                "Meuble commode bahut d'entrée et de chambre polyvalent 2 grandes portes battantes et 2 tiroirs "
                "supérieurs indépendants pour clés et petits accessoires. Agencement intérieur optimisé comprenant "
                "5 larges niveaux d'étagères amovibles, offrant une capacité de rangement idéale pour chaussures, linge, "
                "vêtements ou dossiers. Disponible en deux superbes déclinaisons de finitions : "
                "Modèle Chêne Clair & Liserés Dorés avec piètement fuselé contemporain noir, ou Modèle Bois Acajou Royal "
                "avec miroir biseauté intégré sur la porte gauche et médaillon décoratif ouvragé."
            ),
            'short_description': "Commode de rangement 2 portes, 2 tiroirs et 5 étagères intérieures chêne doré ou acajou miroir.",
            'is_featured': False,
            'images': [
                ("products/commode-2p-chene-or-ferme.webp", "Commode de rangement 2 portes chêne clair et liserés dorés"),
                ("products/commode-2p-chene-or-interieur.webp", "Commode de rangement 2 portes chêne intérieur ouvert 5 étagères"),
                ("products/commode-2p-acajou-miroir-ferme.webp", "Commode de rangement 2 portes acajou avec miroir et médaillon"),
                ("products/commode-2p-acajou-interieur.webp", "Commode 2 portes acajou vue intérieure 5 étagères chaussures"),
            ]
        },
    ]

    for p_info in catalog:
        images_info = p_info.pop('images')

        product, created = Product.objects.update_or_create(
            sku=p_info['sku'],
            defaults={
                **p_info,
                'brand': brand,
                'sale_price': None,
                'stock': 10,
                'is_active': True,
                'status': 'active',
            }
        )

        ProductImage.objects.filter(product=product).delete()
        for idx, (rel_path, alt) in enumerate(images_info):
            full_p = BASE_DIR / 'media' / rel_path
            if full_p.exists():
                pi = ProductImage.objects.create(
                    product=product,
                    image=rel_path,
                    alt_text=alt,
                    is_primary=(idx == 0),
                    order=idx
                )
                try:
                    _ = pi.thumbnail.file
                    _ = pi.medium.file
                except Exception:
                    pass

        status_str = "CRÉÉ" if created else "MIS À JOUR"
        print(f"✨ [{status_str}] {product.name} | {product.price:,} FCFA (SKU: {product.sku}) - {len(images_info)} images")

    cache.clear()
    print("=" * 65)
    print(" SUCCÈS : Les 8 nouveaux produits du Lot 11 sont prêts sur Onizuka Shop !")
    print("=" * 65)


if __name__ == '__main__':
    main()
