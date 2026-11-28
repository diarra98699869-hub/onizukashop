"""
ONIZUKA SHOP - Script d'importation serveur universel (Lot 12 - Réfrigérateurs Samsung Inverter, Tables, Transat, Batterie Solaire SSE, Clims Lightwave)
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


def get_or_create_brand(name, slug):
    brand = Brand.objects.filter(slug=slug).first()
    if not brand:
        brand = Brand.objects.filter(name__iexact=name).first()
    if not brand:
        brand = Brand.objects.create(name=name, slug=slug, is_active=True)
    return brand


def get_or_create_cat(slug, name, parent=None, order=0):
    cat = Category.objects.filter(slug=slug).first()
    if not cat:
        cat = Category.objects.create(slug=slug, name=name, parent=parent, is_active=True, order=order)
    return cat


def main():
    print("=" * 70)
    print("🚀 IMPORTATION SERVEUR ONIZUKA SHOP (LOT 12 - SAMSUNG, SOLAIRE, CLIMS & MOBILIER)")
    print("=" * 70)

    # 1. Marques
    brand_samsung = get_or_create_brand("Samsung", "samsung")
    brand_onizuka = get_or_create_brand("Onizuka Confort", "onizuka-confort")
    brand_sse = get_or_create_brand("SSE Sonikara Solar", "sse-sonikara-solar")
    brand_lightwave = get_or_create_brand("Lightwave", "lightwave")

    # 2. Catégories
    # Réfrigérateurs
    parent_froid = Category.objects.filter(slug='refrigerateurs-congelateurs').first()
    if not parent_froid:
        parent_froid = get_or_create_cat('refrigerateurs-congelateurs', 'Réfrigérateurs & Congélateurs', order=1)

    # Énergie Solaire
    parent_protection = Category.objects.filter(slug='maison-protection').first()
    cat_solaire = Category.objects.filter(slug='energie-solaire-batteries').first()
    if not cat_solaire:
        cat_solaire = get_or_create_cat('energie-solaire-batteries', 'Énergie Solaire & Batteries', parent=parent_protection, order=1)

    # Climatisation
    parent_clim = Category.objects.filter(slug='climatisation').first()
    cat_climatiseurs = Category.objects.filter(slug='climatiseurs').first()
    if not cat_climatiseurs:
        cat_climatiseurs = get_or_create_cat('climatiseurs', 'Climatiseurs', parent=parent_clim, order=1)

    # Mobilier
    parent_meuble = Category.objects.filter(slug__in=['meubles-mobilier', 'meubles-armoires', 'meubles-maison']).first()
    cat_sam = Category.objects.filter(slug__in=['salle-a-manger-tables', 'salle-a-manger']).first()
    if not cat_sam:
        cat_sam = get_or_create_cat('salle-a-manger-tables', 'Salle à Manger & Tables', parent=parent_meuble, order=2)

    cat_relax = Category.objects.filter(slug__in=['bureaux-salons-attente', 'mobilier-jardin-terrasse', 'le-salon-sejour']).first()
    if not cat_relax:
        cat_relax = get_or_create_cat('bureaux-salons-attente', "Bureaux & Salons d'Attente", parent=parent_meuble, order=3)

    catalog = [
        # 1. Samsung RB30
        {
            'sku': "REF-SAM-RB30-420",
            'name': "Réfrigérateur Combiné Samsung Inverter RB30 311 Litres Silver avec Distributeur d'Eau",
            'slug': "refrigerateur-combine-samsung-inverter-rb30-311-litres-distributeur-420k",
            'category': parent_froid,
            'brand': brand_samsung,
            'price': 420000,
            'description': (
                "Réfrigérateur combiné haut de gamme Samsung RB30 d'une capacité brute totale de 311 Litres. "
                "Équipé du compresseur Digital Inverter Samsung certifié ultra-économe et silencieux, d'un distributeur d'eau "
                "fraîche en façade sans raccordement d'eau complexe nécessaire, de clayettes coulissantes en verre trempé Easy Slide, "
                "d'un grand bac à légumes et d'un congélateur No Frost en partie inférieure avec 3 tiroirs Full Open Box transparents "
                "pour un accès facile à vos surgelés. Finition inox brossé silver anti-traces et poignées ergonomiques verticales."
            ),
            'short_description': "Réfrigérateur combiné Samsung Inverter RB30 311L inox avec fontaine à eau et congélateur 3 tiroirs.",
            'is_featured': True,
            'images': [
                ("products/samsung-rb30-311l-distributeur-eau.webp", "Réfrigérateur combiné Samsung Inverter RB30 311L silver avec distributeur"),
                ("products/samsung-rb30-311l-interieur-ouvert.webp", "Réfrigérateur Samsung RB30 intérieur clayettes verre et 3 tiroirs congélateur"),
            ]
        },
        # 2. Samsung RB29
        {
            'sku': "REF-SAM-RB29-400",
            'name': "Réfrigérateur Combiné Samsung Inverter RB29 290 Litres Inox avec Panneau Digital",
            'slug': "refrigerateur-combine-samsung-inverter-rb29-290-litres-digital-400k",
            'category': parent_froid,
            'brand': brand_samsung,
            'price': 400000,
            'description': (
                "Réfrigérateur combiné Samsung RB29 d'un volume de 290 Litres doté d'un écran de contrôle digital LED tactile en façade. "
                "Système de froid ventilé intégral All-Around Cooling garantissant une température homogène et sans givre dans tous "
                "les compartiments. Moteur Digital Inverter résistant et économe en électricité. Partie basse congélateur No Frost "
                "équipée de 3 grands tiroirs coulissants indépendants Full Open Box. Design épuré en acier inoxydable argenté moderne."
            ),
            'short_description': "Réfrigérateur combiné Samsung RB29 290L Inox No Frost avec écran digital et congélateur bas 3 tiroirs.",
            'is_featured': True,
            'images': [
                ("products/samsung-rb29-290l-digital-inox.webp", "Réfrigérateur combiné Samsung RB29 290L inox avec écran digital tactile"),
                ("products/samsung-rb29-290l-interieur-ouvert.webp", "Réfrigérateur Samsung RB29 vue intérieure étagères et tiroirs congélateur"),
            ]
        },
        # 3. Samsung RT35
        {
            'sku': "REF-SAM-RT35-410",
            'name': "Réfrigérateur Samsung Inverter No Frost RT35 348 Litres Inox Double Porte",
            'slug': "refrigerateur-samsung-inverter-no-frost-rt35-348-litres-inox-410k",
            'category': parent_froid,
            'brand': brand_samsung,
            'price': 410000,
            'description': (
                "Grand réfrigérateur double porte Samsung RT35 d'une capacité spacieuse de 348 Litres conçu pour les familles "
                "exigeantes à Bamako. Compresseur Digital Inverter intelligent adaptant sa vitesse pour une fraîcheur maximale "
                "et une consommation électrique maîtrisée. Froid ventilé Multi Flow No Frost sans formation de givre. Intérieur "
                "optimisé avec zone Big Box pour fruits et légumes à humidité contrôlée, tiroir fraîcheur supérieur, clayettes "
                "en verre trempé haute charge et balconnet grand format pour bouteilles d'eau et jus."
            ),
            'short_description': "Grand réfrigérateur double porte Samsung RT35 348L Inox No Frost Digital Inverter.",
            'is_featured': True,
            'images': [
                ("products/samsung-rt35-348l-double-porte-inox.webp", "Réfrigérateur Samsung RT35 348L inox double porte"),
                ("products/samsung-rt35-348l-interieur-ouvert.webp", "Réfrigérateur Samsung RT35 intérieur spacieux Big Box et clayettes verre"),
            ]
        },
        # 4. Samsung RT25
        {
            'sku': "REF-SAM-RT25-330",
            'name': "Réfrigérateur Samsung Inverter No Frost RT25 255 Litres Inox Double Porte",
            'slug': "refrigerateur-samsung-inverter-no-frost-rt25-255-litres-inox-330k",
            'category': parent_froid,
            'brand': brand_samsung,
            'price': 330000,
            'description': (
                "Réfrigérateur double porte compact et performant Samsung RT25 d'une capacité de 255 Litres. Moteur Digital Inverter "
                "Samsung haute efficacité énergétique conçu pour fonctionner sans à-coups face aux variations de tension. "
                "Technologie No Frost éliminant la corvée de dégivrage, fabrique de glaçons Easy Slide twist ice maker pratique dans "
                "le compartiment congélateur haut, bac à légumes Big Box et balconnets profonds. Format idéal pour cuisine moderne."
            ),
            'short_description': "Réfrigérateur double porte Samsung RT25 255L Inox No Frost avec moteur Digital Inverter.",
            'is_featured': True,
            'images': [
                ("products/samsung-rt25-255l-double-porte-inox.webp", "Réfrigérateur Samsung RT25 255L inox double porte compact"),
                ("products/samsung-rt25-255l-interieur-ouvert.webp", "Réfrigérateur Samsung RT25 intérieur clayettes et fabrique de glace"),
            ]
        },
        # 5. Table face à face bistrot marbre 2 places
        {
            'sku': "TAB-FACE-2P-92K",
            'name': "Table Face à Face Bistrot Design avec Plateau Effet Marbre & 2 Chaises Confort",
            'slug': "table-face-a-face-bistrot-marbre-2-chaises-confort-92k",
            'category': cat_sam,
            'brand': brand_onizuka,
            'price': 92500,
            'description': (
                "Ensemble table face à face 2 places chic et intimiste style bistrot moderne. Comprend une table haute résistance "
                "montée sur pied tulipe central en acier noir mat stable avec plateau effet marbre noir veiné or et blanc, "
                "accompagnée de 2 chaises ergonomiques scandinaves au dossier galbé garni de similicuir doux et pieds fuselés en acier noir. "
                "Disponible en plateau carré ou rond, avec chaises au choix en coloris Caramel / Cognac, Gris Ardoise ou Blanc Épuré. "
                "Parfait pour salon de thé, coin café, terrasse ou véranda."
            ),
            'short_description': "Table face à face bistrot avec plateau marbre et 2 chaises confortables scandinaves.",
            'is_featured': False,
            'images': [
                ("products/table-face-a-face-carree-marbre-chaises-cognac.webp", "Table face à face carrée marbre noir et chaises cuir cognac"),
                ("products/table-face-a-face-ronde-marbre-chaises-grises.webp", "Table face à face ronde marbre noir et chaises grises"),
                ("products/table-face-a-face-carree-marbre-chaises-blanches.webp", "Table face à face carrée marbre noir et chaises blanches"),
            ]
        },
        # 6. Chaise pliante relax transat
        {
            'sku': "CHAISE-PLI-46K",
            'name': "Chaise Longue Pliante Relax Transat Multipositions Zéro Gravité avec Coussin Repose-Tête",
            'slug': "chaise-longue-pliante-relax-transat-multipositions-46k",
            'category': cat_relax,
            'brand': brand_onizuka,
            'price': 46000,
            'description': (
                "Fauteuil relax pliable multipositions grand confort à inclinaison réglable sans effort jusqu'à la position zéro gravité, "
                "reconnue pour soulager la pression lombaire et favoriser la circulation sanguine. Châssis en tubes d'acier laqué "
                "renforcé anti-rouille, assise et dossier en toile tressée respirante indéchirable et aérée, accoudoirs ergonomiques "
                "avec système de verrouillage d'inclinaison, et coussin appui-tête rembourré réglable en hauteur. "
                "Se plie instantanément pour un rangement ultra-plat. Parfait pour terrasse, jardin, salon ou pause détente."
            ),
            'short_description': "Chaise pliante relax transat zéro gravité inclinable avec coussin appuie-tête rembourré.",
            'is_featured': False,
            'images': [
                ("products/chaise-longue-pliante-relax-multipositions.webp", "Chaise longue pliante relax transat multipositions avec appui-tête"),
            ]
        },
        # 7. Batterie Lithium SSE 2.56kWh 24V 100Ah
        {
            'sku': "BAT-LITH-SSE-24V-220",
            'name': "Batterie Solaire Lithium LiFePO4 SSE Sonikara Solar Electro 2.56 kWh 24V 100Ah (BCT-V-24-100)",
            'slug': "batterie-solaire-lithium-lifepo4-sse-sonikara-solar-2-5kwh-24v-100ah-220k",
            'category': cat_solaire,
            'brand': brand_sse,
            'price': 220000,
            'description': (
                "Batterie solaire lithium haute performance modèle officiel BCT-V-24-100 conçue par Blue Carbon Technology "
                "pour SSE Sonikara Solar Electro. Chimie Lithium Fer Phosphate (LiFePO4) réputée pour sa sécurité thermique absolue, "
                "sa durée de vie exceptionnelle de plus de 6 000 cycles et sa profondeur de décharge supérieure à 80%. "
                "Caractéristiques techniques officielles : Tension nominale 25.6V (systèmes 24V), Capacité 100Ah, Énergie utile 2.56 kWh, "
                "Courant continu d'entrée/sortie 80A, Tension de charge pleine 29.2V. Équipée en façade d'un écran LCD tactile intelligent "
                "indiquant la tension exacte et l'état de charge, poignée de transport encastrée, dissipateur thermique strié en aluminium "
                "et borniers haute intensité. Idéale pour alimenter maisons, commerces et bureaux à Bamako en toute sérénité."
            ),
            'short_description': "Batterie Lithium LiFePO4 SSE Sonikara Solar 2.56 kWh 24V 100Ah avec écran digital LCD.",
            'is_featured': True,
            'images': [
                ("products/batterie-lithium-sse-24v-100ah-ecran-lcd-face.webp", "Batterie Lithium LiFePO4 SSE Sonikara Solar 24V 100Ah avec écran LCD"),
                ("products/batterie-lithium-sse-24v-100ah-angle-bornes.webp", "Batterie Lithium SSE 2.5kWh vue 3D bornes et dissipateur thermique"),
                ("products/batterie-lithium-sse-24v-100ah-plaque-technique.webp", "Fiche technique officielle Blue Carbon BCT-V-24-100 SSE 24V 100Ah"),
            ]
        },
        # 8. Climatiseur Lightwave Inverter 1 CV
        {
            'sku': "CLIM-LW-INV-1CV-175",
            'name': "Climatiseur Split Lightwave PureWave Inverter A+++ 1 CV (9 000 BTU) Gaz R32 Économie 70%",
            'slug': "climatiseur-split-lightwave-purewave-inverter-1cv-9000-btu-175k",
            'category': cat_climatiseurs,
            'brand': brand_lightwave,
            'price': 175000,
            'description': (
                "Climatiseur split mural Lightwave PureWave Inverter A+++ d'une puissance frigorifique de 1 CV (9 000 BTU/h). "
                "Technologie Inverter haute efficacité réduisant la consommation électrique de 70% et compatible avec les installations "
                "solaires résidentielles. Refroidissement ultra-rapide 40% plus rapide, filtre purificateur d'air 3-en-1 Virus Protection, "
                "échangeur Golden Fin anti-corrosion longue durée et gaz écologique R32 respectueux de l'environnement. "
                "Livré complet avec unité intérieure, groupe extérieur silencieux, kit tuyau cuivre pur 3 mètres et télécommandes."
            ),
            'short_description': "Climatiseur Lightwave PureWave Inverter A+++ 1 CV 9000 BTU gaz R32 avec 70% d'économie d'énergie.",
            'is_featured': True,
            'images': [
                ("products/clim-lightwave-purewave-inverter-unite-groupe.webp", "Climatiseur Lightwave PureWave Inverter A+++ 1CV unité et groupe"),
                ("products/clim-lightwave-purewave-inverter-cartons-r32.webp", "Cartons climatiseurs Lightwave Inverter PureWave neufs scellés"),
            ]
        },
        # 9. Climatiseur Lightwave Inverter 1.5 CV
        {
            'sku': "CLIM-LW-INV-15CV-190",
            'name': "Climatiseur Split Lightwave PureWave Inverter A+++ 1.5 CV (12 000 BTU) Gaz R32 Économie 70%",
            'slug': "climatiseur-split-lightwave-purewave-inverter-1-5cv-12000-btu-190k",
            'category': cat_climatiseurs,
            'brand': brand_lightwave,
            'price': 190000,
            'description': (
                "Climatiseur split mural haute performance Lightwave PureWave Inverter A+++ d'une puissance de 1.5 CV (12 000 BTU/h). "
                "Idéal pour chambres parentales, grands bureaux ou salons moyens. Son moteur Inverter régule en permanence la puissance "
                "pour maintenir une température idéale tout en économisant jusqu'à 70% d'énergie électrique. Traitement Golden Fin "
                "sur les ailettes pour résister à la poussière et à la chaleur de Bamako, gaz R32 nouvelle génération, tuyaux en cuivre 3m inclus."
            ),
            'short_description': "Climatiseur Lightwave PureWave Inverter A+++ 1.5 CV 12000 BTU gaz R32 avec 70% d'économie.",
            'is_featured': True,
            'images': [
                ("products/clim-lightwave-purewave-inverter-unite-groupe.webp", "Climatiseur Lightwave Inverter A+++ 1.5CV PureWave"),
                ("products/clim-lightwave-purewave-inverter-cartons-r32.webp", "Cartons climatiseurs Lightwave Inverter 1.5CV scellés"),
            ]
        },
        # 10. Climatiseur Lightwave Inverter 2 CV
        {
            'sku': "CLIM-LW-INV-2CV-250",
            'name': "Climatiseur Split Lightwave PureWave Inverter A+++ 2 CV (18 000 BTU) Gaz R32 Économie 70%",
            'slug': "climatiseur-split-lightwave-purewave-inverter-2cv-18000-btu-250k",
            'category': cat_climatiseurs,
            'brand': brand_lightwave,
            'price': 250000,
            'description': (
                "Climatiseur grand volume Lightwave PureWave Inverter A+++ développant 2 CV (18 000 BTU/h) de puissance frigorifique. "
                "Spécialement calibré pour rafraîchir efficacement et rapidement les très grands salons, salles de conférence, commerces "
                "et villas spacieuses. Offre 70% d'économie d'énergie grâce à la régulation Inverter continue, un flux d'air puissant 4D, "
                "un condenseur Golden Fin résistant aux conditions climatiques extrêmes, et le gaz écologique R32. Kit cuivre 3m inclus."
            ),
            'short_description': "Climatiseur split Lightwave PureWave Inverter A+++ 2 CV 18000 BTU gaz R32 pour grands espaces.",
            'is_featured': True,
            'images': [
                ("products/clim-lightwave-purewave-inverter-unite-groupe.webp", "Climatiseur split mural Lightwave Inverter 2 CV 18000 BTU"),
                ("products/clim-lightwave-purewave-inverter-cartons-r32.webp", "Emballage d'origine climatiseur Lightwave PureWave 2CV 18000 BTU"),
            ]
        },
    ]

    for p_info in catalog:
        images_info = p_info.pop('images')

        product, created = Product.objects.update_or_create(
            sku=p_info['sku'],
            defaults={
                **p_info,
                'sale_price': None,
                'stock': 12,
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
    print("=" * 70)
    print(" SUCCÈS : Les 10 nouveaux produits du Lot 12 sont prêts sur Onizuka Shop !")
    print("=" * 70)


if __name__ == '__main__':
    main()
