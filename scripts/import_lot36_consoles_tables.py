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
    # ==========================================================================
    # A. CONSOLES BUFFET COMMODE DE RANGEMENT AVEC MIROIR (262 000 FCFA)
    # ==========================================================================
    {
        'data': {
            'name': "Console Buffet Commode de Rangement XG5012 Blanc Cannelé & Or avec Grand Miroir Ovale LED (3 Tiroirs + 2 Portes)",
            'sku': 'CONS-BUF-XG5012-262K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 262000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble console buffet commode de rangement XG5012 blanc laqué cannelé et or : 3 tiroirs centraux + 2 grands placards latéraux, anneaux dorés, pieds en V dorés et grand miroir ovale lumineux LED inclus.",
            'description': """Luxe Lumineux pour Votre Salon : Console Buffet Commode XG5012 avec Miroir Ovale LED

Sublimez votre séjour ou hall d'entrée avec cette console buffet commode XG5012 au design raffiné blanc et or, livrée avec son grand miroir ovale rétroéclairé LED.

Points Forts et Rangements :

• Rangement Complet & Organisé : 3 grands tiroirs centraux coulissants pour vos accessoires + 2 grands placards latéraux fermés.

• Finition Cannelée & Poignées Anneaux Or : Façades sculptées en vagues et baguettes dorées miroir pour une allure prestigieuse.

• Grand Miroir Ovale LED Inclus : Cadre doré élégant avec éclairage LED intégré qui agrandit et illumine votre pièce.

• Plateau Marbre Blanc & Pieds Métal Doré : Surface résistante facile à nettoyer reposant sur des pieds design en V dorés.""",
            'specifications': {
                'Référence': 'XG5012',
                'Type': 'Console buffet commode de rangement avec miroir ovale LED',
                'Rangements': '3 tiroirs centraux + 2 grands placards latéraux',
                'Coloris': 'Blanc laqué cannelé & finitions Or miroir',
                'Miroir inclus': 'Grand miroir ovale cadre doré avec éclairage LED',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['console-buffet-xg5012-blanc-3tiroirs-miroir-led.webp']
    },
    {
        'data': {
            'name': "Console Buffet Commode de Rangement XG5011 Blanc & Or Motif Sablier Matelassé (4 Portes) avec Miroir Ovale LED",
            'sku': 'CONS-BUF-XG5011-262K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 262000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console buffet commode 4 portes XG5011 blanc et or au motif sablier matelassé de luxe : grande capacité de rangement, plateau effet marbre, pieds dorés et grand miroir ovale LED inclus.",
            'description': """Élégance Architecturale : Console Buffet Commode 4 Portes XG5011 avec Miroir LED

Avec ses lignes géométriques en sablier soulignées d'or brillant, la console buffet XG5011 apporte un cachet exceptionnel à votre salon ou salle à manger.

Points Forts :

• 4 Portes Grand Volume : Offre un espace de rangement généreux pour vaisselle, nappes, documents et effets personnels.

• Motif Sablier Matelassé & Liserés Or : Finition haute couture blanc pur rehaussée d'encadrements dorés.

• Miroir Ovale LED Assorti Inclus : Éclairage d'ambiance moderne intégré au miroir mural.

• Structure Robuste & Pieds Dorés : Stabilité parfaite et entretien quotidien facile.""",
            'specifications': {
                'Référence': 'XG5011',
                'Type': 'Console buffet commode 4 portes avec miroir ovale LED',
                'Rangements': '4 grands compartiments fermés à portes battantes',
                'Coloris': 'Blanc pur matelassé & finitions Or miroir',
                'Miroir inclus': 'Grand miroir ovale cadre doré avec éclairage LED',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['console-buffet-xg5011-blanc-sablier-or-miroir-led.webp']
    },
    {
        'data': {
            'name': "Console Buffet Commode Design Géométrique XG6001 Marbre Blanc & Miroir Doré avec Grand Miroir Ovale LED",
            'sku': 'CONS-BUF-XG6001-262K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 262000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console buffet commode design artistique XG6001 à façade géométrique marbre blanc et miroirs dorés/fumés, plateau marbre blanc et grand miroir ovale lumineux LED inclus.",
            'description': """Pièce Maîtresse d'Art Contemporain : Console Buffet Géométrique XG6001 avec Miroir LED

Faites sensation auprès de vos invités avec la console buffet XG6001. Sa façade mosaïque mêlant marbre blanc veiné et inserts miroir dorés crée un jeu de reflets spectaculaire.

Atouts Clés :

• Façade Géométrique Prestige : Composition moderne en panneaux marbrés blancs et facettes miroir or & gris fumé.

• Grande Capacité de Rangement : 4 portes dissimulées sans poignée apparente pour un design ultra-épuré.

• Grand Miroir Ovale LED Inclus : Complète l'ensemble avec une lumière douce et élégante.

• Plateau Marbre & Pieds Or : Finition soignée résistante au quotidien.""",
            'specifications': {
                'Référence': 'XG6001',
                'Type': 'Console buffet commode design avec miroir ovale LED',
                'Façade': 'Mosaïque géométrique effet marbre blanc & miroirs dorés/fumés',
                'Rangements': '4 portes battantes grand volume',
                'Miroir inclus': 'Grand miroir ovale cadre doré avec éclairage LED',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['console-buffet-xg6001-geometrique-marbre-miroir-led.webp']
    },
    {
        'data': {
            'name': "Console Buffet Commode Prestige XG6003 Blanc & Frise Grecque Dorée (Niche + 2 Portes) avec Miroir Ovale LED",
            'sku': 'CONS-BUF-XG6003-262K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 262000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console buffet commode XG6003 style royal blanc et or : côtés arrondis cannelés ornés de frises grecques dorées, niche ouverte supérieure, 2 portes centrales à médaillon doré et miroir ovale LED.",
            'description': """Charme Royal et Modernité : Console Buffet Commode XG6003 Frise Grecque & Miroir LED

L'ensemble console buffet XG6003 associe l'élégance des frises grecques dorées à des courbes douces cannelées pour sublimer votre salon ou entrée.

Points Forts :

• Détails Haute Finition : Motifs grecs dorés verticaux, flancs arrondis cannelés et médaillon doré central sculpté.

• Rangements Variés : 1 niche centrale ouverte sous le plateau + 2 portes centrales + rangements latéraux.

• Miroir Ovale LED Inclus : Grand miroir mural lumineux au cadre fin doré.

• Plateau Effet Marbre Blanc : Facile à nettoyer et idéal pour vos vases et décorations.""",
            'specifications': {
                'Référence': 'XG6003',
                'Type': 'Console buffet commode de rangement avec miroir ovale LED',
                'Design': 'Bords arrondis cannelés, frises grecques dorées & médaillon central',
                'Rangements': 'Niche ouverte + placards fermés',
                'Miroir inclus': 'Grand miroir ovale cadre doré avec éclairage LED',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['console-buffet-xg6003-frise-grecque-or-miroir-led.webp']
    },
    {
        'data': {
            'name': "Console de Salon Luxe Colonnes Tubulaires Dorées & Double Plateau Marbre/Verre avec Grand Miroir Soleil Or",
            'sku': 'CONS-TUBES-OR-SOLEIL-262K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 262000,
            'sale_price': None,
            'stock': 6,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble console de salon prestigieux : structure architecturale en tubes métalliques dorés, plateau supérieur marbre blanc + tablette intermédiaire en verre fumé, livré avec grand miroir Soleil doré.",
            'description': """Architecture Dorée & Rayonnement : Console Colonnes Tubulaires & Miroir Soleil Or

Offrez une entrée spectaculaire à votre intérieur avec cette console en métal doré à colonnes tubulaires verticales, accompagnée de son majestueux miroir Soleil doré.

Points Forts :

• Double Plateau Pratique : Plateau supérieur en marbre blanc veiné + étagère intermédiaire en verre trempé fumé pour exposer livres d'art et objets déco.

• Structure Tubulaire Dorée Haute Résistance : Tubes d'acier inoxydable doré miroir créant un relief sculptural unique.

• Grand Miroir Soleil Doré Inclus : Cadre rayonnant spectaculaire qui attire immédiatement le regard.""",
            'specifications': {
                'Type': 'Console de salon / entrée design avec grand miroir Soleil',
                'Plateaux': 'Plateau supérieur marbre blanc + tablette verre trempé fumé',
                'Structure': 'Colonnes tubulaires en acier inoxydable doré',
                'Miroir inclus': 'Grand miroir rond Soleil doré',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['console-salon-tubes-or-miroir-soleil-262k.webp']
    },
    {
        'data': {
            'name': "Console Buffet 2 Tiroirs Plateau Verre Fumé & Structure Métal Doré avec Miroir (Coloris Noir Brillant / Gris Perle)",
            'sku': 'CONS-BUF-2TIR-VERRE-OR-262K',
            'category_slug': 'buffets-commodes',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 262000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Console commode moderne à 2 grands tiroirs laqués (disponible en Noir Brillant ou Gris Perle), plateau en verre trempé fumé, piètement géométrique en acier doré miroir et miroir mural assorti.",
            'description': """Chic Contemporain : Console Commode 2 Tiroirs Verre Fumé & Acier Doré avec Miroir

Élégante, pratique et disponible en deux finitions raffinées (Noir Brillant ou Gris Perle), cette console 2 tiroirs s'adapte parfaitement à une entrée, un salon moderne ou une chambre.

Points Forts :

• 2 Grands Tiroirs de Rangement : Parfaits pour ranger clés, documents, parfums et accessoires à l'abri des regards.

• Plateau Verre Trempé Fumé Brillant : Effet miroir raffiné, résistant et très simple à nettoyer.

• Piètement Acier Inoxydable Doré : Cadre rectangulaire doré miroir avec barres centrales fines ultra-tendance.

• Deux Coloris au Choix : Noir Laqué Brillant ou Gris Perle Clair (précisez votre choix lors de la commande) + miroir assorti inclus.""",
            'specifications': {
                'Type': 'Console commode 2 tiroirs avec miroir mural',
                'Rangements': '2 grands tiroirs coulissants sans poignée apparente',
                'Plateau': 'Verre trempé fumé haute brillance',
                'Piètement': 'Structure géométrique en acier inoxydable doré miroir',
                'Coloris disponibles': 'Noir Brillant ou Gris Perle Clair',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': [
            'console-buffet-2tiroirs-verre-fume-noir-or.webp',
            'console-buffet-2tiroirs-verre-fume-gris-or.webp',
        ]
    },
    # ==========================================================================
    # B. TABLES BASSES DE LUXE 2 PIECES MARBRE (149 000 FCFA chacune - séparées)
    # ==========================================================================
    {
        'data': {
            'name': "Table Basse de Luxe 2 Pièces Marbre Blanc & Pied Double Sphère Noir Laqué + Table d'Appoint Ronde",
            'sku': 'TB-LUXE-2P-SPHERE-NOIR-149K',
            'category_slug': 'le-salon-sejour',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 149000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Duo table basse de luxe 2 pièces : grande table ovale plateau marbre blanc sur piètement sculptural noir brillant à double sphère + table d'appoint ronde assortie.",
            'description': """Contraste Chic Noir & Marbre Blanc : Ensemble Table Basse 2 Pièces Double Sphère

Sublimez le centre de votre salon avec cet ensemble 2 pièces au design contemporain sculptural associant marbre blanc lumineux et piètement noir laqué haute brillance.

Composition & Points Forts :

• Ensemble 2 Pièces Coordonné : 1 grande table basse ovale centrale + 1 table d'appoint ronde assortie (bout de canapé).

• Piètement Sculptural Double Sphère Noir : Deux grandes sphères brillantes intégrées dans une structure courbe noire ultra-moderne.

• Plateaux Effet Marbre Blanc Veiné : Bords doux ovales/ronds sécurisés, résistants à la chaleur et faciles à entretenir.""",
            'specifications': {
                'Type': 'Ensemble table basse de luxe 2 pièces (Table centrale + Table d\'appoint)',
                'Plateaux': 'Marbre blanc veiné (Ovale + Ronde)',
                'Piètement': 'Double sphère & structure courbe finition Noir Laqué Brillant',
                'Style': 'Contemporain luxe',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['table-basse-luxe-2p-marbre-double-sphere-noir.webp']
    },
    {
        'data': {
            'name': "Table Basse de Luxe 2 Pièces Marbre Veiné & Pied Double Sphère Or Brossé + Table d'Appoint Ronde",
            'sku': 'TB-LUXE-2P-SPHERE-OR-149K',
            'category_slug': 'le-salon-sejour',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 149000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Ensemble table basse de luxe 2 pièces finition Or Brossé : grande table basse ovale marbre veiné sur pied sculptural double sphère dorée + table d'appoint ronde assortie.",
            'description': """Prestige Doré au Cœur du Salon : Ensemble Table Basse 2 Pièces Double Sphère Or

Apportez chaleur et raffinement à votre séjour grâce à ce duo de tables basses en marbre veiné et métal doré brossé au design architectural remarquable.

Points Forts :

• Duo Complet 2 Pièces : 1 grande table basse centrale ovale + 1 table d'appoint ronde coordonnée avec sphère dorée au pied.

• Finition Or Satiné / Brossé : Look luxueux qui s'harmonise parfaitement avec les canapés beiges, crèmes, blancs ou gris.

• Plateaux Marbre Veiné Haute Brillance : Surface noble, solide et très facile à nettoyer.""",
            'specifications': {
                'Type': 'Ensemble table basse de luxe 2 pièces (Table centrale + Table d\'appoint)',
                'Plateaux': 'Marbre blanc veiné or/brun (Ovale + Ronde)',
                'Piètement': 'Double sphère & structure courbe finition Or Brossé',
                'Style': 'Moderne luxe',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['table-basse-luxe-2p-marbre-double-sphere-or.webp']
    },
    {
        'data': {
            'name': "Table Basse de Luxe 2 Pièces Marbre & Pied Vague Sculptural Or avec Sphère Dorée + Table d'Appoint",
            'sku': 'TB-LUXE-2P-VAGUE-OR-149K',
            'category_slug': 'le-salon-sejour',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 149000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Duo table basse de luxe 2 pièces design Vague Or : table ovale plateau marbre blanc veiné posée sur un pied sculptural en vague dorée + sphère miroir or et table d'appoint ronde assortie.",
            'description': """Design Artistique en Mouvement : Table Basse 2 Pièces Pied Vague & Sphère Or

Un véritable objet de design pour votre salon ! Sa base fluide en forme de vague dorée soutenant une sphère en or miroir donne une légèreté et un prestige incomparables à votre séjour.

Points Forts :

• Ensemble 2 Pièces : 1 grande table basse ovale + 1 table d'appoint ronde assortie.

• Piètement Vague & Sphère Or Miroir : Contraste subtil entre métal doré satiné et sphère dorée brillante.

• Plateaux Marbre Blanc Veiné : Finition brillante élégante, résistante aux tâches et à l'usage quotidien.""",
            'specifications': {
                'Type': 'Ensemble table basse de luxe 2 pièces (Table centrale + Table d\'appoint)',
                'Plateaux': 'Marbre blanc veiné (Ovale + Ronde)',
                'Piètement': 'Base vague sculpturale Or brossé + sphère Or miroir',
                'Style': 'Design contemporain luxe',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['table-basse-luxe-2p-marbre-vague-sphere-or.webp']
    },
    {
        'data': {
            'name': "Table Basse de Luxe 2 Pièces Marbre Blanc & Pied Courbe Noir Anthracite avec Sphère Chromée + Table d'Appoint",
            'sku': 'TB-LUXE-2P-COURBE-NOIR-149K',
            'category_slug': 'le-salon-sejour',
            'brand_slug': 'mobilier-onizuka',
            'brand_display': 'Mobilier Onizuka',
            'price': 149000,
            'sale_price': None,
            'stock': 8,
            'is_featured': True,
            'is_new': True,
            'short_description': "Duo table basse de luxe 2 pièces : table ovale marbre blanc veiné gris sur pied courbe noir anthracite mat avec sphère chrome noir miroir + table d'appoint ronde assortie.",
            'description': """Modernité Épurée & Chic Urbain : Table Basse 2 Pièces Courbe Noir & Sphère Chrome

Idéal pour un salon contemporain minimaliste ou haut de gamme, cet ensemble 2 pièces combine la pureté du marbre blanc avec un piètement courbe noir anthracite et une sphère chrome foncé miroir.

Points Forts :

• Ensemble 2 Pièces Assorti : Grande table basse centrale ovale + table d'appoint ronde coordonnée.

• Pied Courbe Sculptural Noir & Sphère Miroir : Design audacieux, stable et résolument moderne.

• Plateaux Marbre Blanc Veiné Gris : Entretien facile et résistance durable.""",
            'specifications': {
                'Type': 'Ensemble table basse de luxe 2 pièces (Table centrale + Table d\'appoint)',
                'Plateaux': 'Marbre blanc veiné gris (Ovale + Ronde)',
                'Piètement': 'Structure courbe Noir Anthracite + sphère chrome noir miroir',
                'Style': 'Contemporain minimaliste luxe',
                'Garantie': '1 an Onizuka Shop',
            }
        },
        'images': ['table-basse-luxe-2p-marbre-courbe-sphere-noir.webp']
    },
]


def main():
    print(f"=== DÉBUT IMPORT LOT 36 ({len(ITEMS)} PRODUITS) ===")
    for item in ITEMS:
        d = dict(item['data'])
        brand_slug = d.pop('brand_slug')
        brand_display = d.pop('brand_display', brand_slug.replace('-', ' ').title())
        brand, _ = Brand.objects.get_or_create(
            slug=brand_slug,
            defaults={'name': brand_display}
        )
        cat_slug = d.pop('category_slug')
        cat = Category.objects.filter(slug=cat_slug).first() or Category.objects.first()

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

    print(f"\n=== LOT 36 IMPORTÉ AVEC SUCCÈS ! TOTAL PRODUITS EN BASE : {Product.objects.count()} ===")


if __name__ == '__main__':
    main()
