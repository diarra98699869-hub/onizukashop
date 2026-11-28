"""
ONIZUKA SHOP - Script d'importation serveur universel (Lots 8, 9 et 10)
Compatible 100% PostgreSQL / SQLite sans conflit d'IDs primaires (PK).
Rattache automatiquement les images WebP et la vidéo MP4 déjà téléchargées dans media/products/.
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
    print("=" * 60)
    print("🚀 IMPORTATION SERVEUR ONIZUKA SHOP (LOTS 8, 9 ET 10)")
    print("=" * 60)

    # 1. Marque
    brand = Brand.objects.filter(name="Onizuka Confort").first()
    if not brand:
        brand = Brand.objects.filter(slug="onizuka-confort").first()
    if not brand:
        brand = Brand.objects.create(name="Onizuka Confort", slug="onizuka-confort", is_active=True)

    # 2. Catégories robustes par slug
    parent_meuble = get_or_create_cat('meubles-mobilier', 'Meubles & Mobilier', order=4)
    cat_armoires = get_or_create_cat('armoires-dressings', 'Armoires & Dressings', parent=parent_meuble, order=1)
    cat_commodes = get_or_create_cat('buffets-commodes', 'Buffets & Commodes', parent=parent_meuble, order=2)
    cat_coiffeuses = get_or_create_cat('coiffeuses-miroirs', 'Coiffeuses & Miroirs', parent=parent_meuble, order=3)
    cat_literie = get_or_create_cat('matelas-literie', 'Matelas & Literie', parent=parent_meuble, order=5)
    cat_bureau = get_or_create_cat('bureaux-salons-attente', "Bureaux & Salons d'Attente", parent=parent_meuble, order=6)

    video_rel = "products/videos/coiffeuse_simple_demo_77k.mp4"

    catalog = [
        # Lot 8 - Meubles & Coiffeuse
        {
            'sku': "ARM-3P-BLC-160",
            'name': "Armoire Dressing 3 Portes Blanc avec Grand Miroir & 2 Tiroirs",
            'slug': "armoire-dressing-3-portes-blanc-miroir-2-tiroirs-160k",
            'category': cat_armoires,
            'price': 160000,
            'description': (
                "Grande armoire dressing moderne 3 portes battantes avec finition laquée blanc texturé bois "
                "et médaillons ovales élégants. Équipée d'un grand miroir central biseauté en pied, de serrures "
                "sécurisées, d'une grande penderie pour vêtements longs et de multiples étagères de rangement "
                "spacieuses. En bas au centre, 2 tiroirs coulissants indépendants avec poignées en bois massif. "
                "Fabrication robuste, design épuré et lumineux idéal pour toute chambre à coucher à Bamako."
            ),
            'short_description': "Armoire dressing 3 portes blanc avec grand miroir central, penderie, étagères et 2 tiroirs.",
            'is_featured': True,
            'images': [
                ("products/armoire-3p-blanc-face.webp", "Armoire dressing 3 portes blanc face miroir"),
                ("products/armoire-3p-blanc-angle.webp", "Armoire dressing 3 portes blanc vue d'angle"),
                ("products/armoire-3p-blanc-interieur.webp", "Armoire dressing 3 portes blanc intérieur ouvert penderie"),
            ]
        },
        {
            'sku': "ARM-3P-NOY-160",
            'name': "Armoire Dressing 3 Portes Bois Noyer avec Miroir & 2 Tiroirs",
            'slug': "armoire-dressing-3-portes-noyer-miroir-2-tiroirs-160k",
            'category': cat_armoires,
            'price': 160000,
            'description': (
                "Élégante armoire dressing 3 portes battantes en bois foncé façon noyer / chêne royal avec "
                "moulures sculptées classiques. Comprend un grand miroir central en pied avec serrure sécurisée, "
                "un compartiment penderie avec barre transversale pour cintres, des étagères latérales pour linge "
                "plié, et 2 tiroirs centraux inférieurs avec poignées métalliques argentées. Finition bois chaleureuse "
                "et résistante, conçue pour un intérieur prestigieux et un rangement optimal."
            ),
            'short_description': "Armoire dressing 3 portes bois noyer avec miroir central, penderie et 2 tiroirs coulissants.",
            'is_featured': True,
            'images': [
                ("products/armoire-3p-noyer-face.webp", "Armoire dressing 3 portes noyer avec miroir central"),
                ("products/armoire-3p-noyer-interieur.webp", "Armoire dressing 3 portes noyer intérieur penderie"),
            ]
        },
        {
            'sku': "CMD-2P-BLC-85",
            'name': "Meuble Commode de Rangement 2 Portes & 2 Tiroirs Blanc & Plateau Bois",
            'slug': "commode-rangement-2-portes-2-tiroirs-blanc-bois-85k",
            'category': cat_commodes,
            'price': 85000,
            'description': (
                "Meuble commode bahut de rangement compact et polyvalent à 2 grandes portes battantes et 2 tiroirs "
                "supérieurs indépendants. Façade blanche cannelée moderne rehaussée de poignées boules dorées "
                "haut de gamme et d'un plateau supérieur finition bois naturel. L'intérieur spacieux est agencé "
                "en 4 niveaux d'étagères amovibles, parfait comme meuble d'entrée, rangement de chaussures ou salon."
            ),
            'short_description': "Commode bahut de rangement 2 portes, 2 tiroirs, 4 étagères intérieures et poignées dorées.",
            'is_featured': False,
            'images': [
                ("products/commode-2p-blanc-ferme.webp", "Commode de rangement 2 portes blanc et poignées dorées"),
                ("products/commode-2p-blanc-ouvert.webp", "Commode rangement 2 portes intérieur étagères chaussures"),
            ]
        },
        {
            'sku': "COIF-SMP-77",
            'name': "Coiffeuse Simple Moderne avec Grand Miroir, Tiroirs & Tabouret Rembourré",
            'slug': "coiffeuse-simple-moderne-miroir-tiroirs-tabouret-77k",
            'category': cat_coiffeuses,
            'price': 77000,
            'video_file': video_rel,
            'description': (
                "Coiffeuse moderne et compacte avec miroir de beauté vertical, meuble de rangement latéral "
                "à étagères ouvertes pour vos parfums, crèmes et maquillage, grand tiroir central avec serrure "
                "à clé pour objets précieux, et caisson inférieur à porte battante. Livrée complète avec son "
                "tabouret assorti rembourré en similicuir doux. Finition bois chêne naturel bicolore ultra-tendance. "
                "Vidéo de démonstration réelle disponible montrant les finitions et la praticité au quotidien."
            ),
            'short_description': "Coiffeuse de chambre complète avec miroir, étagères de maquillage, tiroir à clé et tabouret.",
            'is_featured': True,
            'images': [
                ("products/coiffeuse-simple-ambiance-1.webp", "Coiffeuse moderne avec miroir et tabouret chêne"),
                ("products/coiffeuse-simple-ambiance-2.webp", "Coiffeuse moderne tiroirs blancs et miroir rond"),
                ("products/coiffeuse-simple-ambiance-3.webp", "Coiffeuse moderne bicolore blanc chêne et miroir"),
                ("products/coiffeuse-simple-ambiance-4.webp", "Coiffeuse meuble chambre marbre et tabouret"),
            ]
        },
        # Lot 9 - Tableaux blancs
        {
            'sku': "TAB-MUR-150X100",
            'name': "Tableau Blanc Magnétique Mural à Feutre 150x100 cm (Cadre Aluminium)",
            'slug': "tableau-blanc-magnetique-mural-feutre-150x100-cm",
            'category': cat_bureau,
            'price': 60000,
            'dimensions': "150 x 100 cm",
            'description': (
                "Grand tableau blanc magnétique effaçable à sec 150 x 100 cm conçu pour salles de réunion, "
                "bureaux d'entreprise, écoles et centres de formation à Bamako. Surface laquée ultra-lisse "
                "haute résistance anti-rayures, cadre aluminium anodisé et auget porte-marqueurs intégré."
            ),
            'short_description': "Tableau blanc magnétique mural 150x100 cm avec cadre aluminium et surface effaçable à sec.",
            'is_featured': True,
            'images': [
                ("products/tableau-blanc-mural-150x100-accessoires.webp", "Tableau blanc magnétique mural 150x100 cm"),
                ("products/tableau-blanc-mural-cadre-alu.webp", "Tableau magnétique mural cadre alu"),
            ]
        },
        {
            'sku': "TAB-MUR-120X90",
            'name': "Tableau Blanc Magnétique Mural à Feutre 120x90 cm (Cadre Aluminium)",
            'slug': "tableau-blanc-magnetique-mural-feutre-120x90-cm",
            'category': cat_bureau,
            'price': 50000,
            'dimensions': "120 x 90 cm",
            'description': (
                "Tableau blanc magnétique mural effaçable à sec 120 x 90 cm, format standard idéal pour bureaux "
                "individuels, salles de classe et espaces de coworking. Surface blanche brillante aimantée."
            ),
            'short_description': "Tableau blanc magnétique mural 120x90 cm cadre aluminium profilé pour bureau et classe.",
            'is_featured': False,
            'images': [
                ("products/tableau-blanc-mural-120x90.webp", "Tableau blanc magnétique mural 120x90 cm"),
                ("products/tableau-blanc-mural-120x90-kit.webp", "Tableau blanc mural kit complet"),
            ]
        },
        {
            'sku': "TAB-TRE-90X60",
            'name': "Tableau Blanc Magnétique Sur Trépied Réglable 90x60 cm (Chevalet Mobile)",
            'slug': "tableau-blanc-magnetique-trepied-reglable-90x60-cm",
            'category': cat_bureau,
            'price': 60000,
            'dimensions': "90 x 60 cm",
            'description': (
                "Tableau blanc magnétique sur trépied chevalet réglable en hauteur 90 x 60 cm. Parfaitement mobile "
                "et pliable, idéal pour présentations professionnelles, conférences et cours particuliers. "
                "Structure triangulaire ultra-stable avec patins antidérapants et barre de fixation pour bloc papier."
            ),
            'short_description': "Tableau blanc mobile sur trépied réglable 90x60 cm pour réunions et présentations.",
            'is_featured': True,
            'images': [
                ("products/tableau-blanc-trepied-90x60-accessoires.webp", "Tableau blanc sur trépied 90x60 cm"),
                ("products/tableau-blanc-trepied-chevalet.webp", "Tableau chevalet trépied réglable"),
            ]
        },
        {
            'sku': "TAB-TRE-120X90",
            'name': "Tableau Blanc Magnétique Grand Format Sur Trépied Réglable 120x90 cm",
            'slug': "tableau-blanc-magnetique-grand-format-trepied-120x90-cm",
            'category': cat_bureau,
            'price': 89000,
            'dimensions': "120 x 90 cm",
            'description': (
                "Tableau blanc magnétique géant 120 x 90 cm monté sur trépied chevalet télescopique renforcé. "
                "Offre une très large surface d'écriture panoramique pour les grandes salles de conférence et séminaires."
            ),
            'short_description': "Grand tableau blanc magnétique panoramique 120x90 cm sur trépied télescopique renforcé.",
            'is_featured': True,
            'images': [
                ("products/tableau-blanc-trepied-120x90-panoramique.webp", "Grand tableau blanc sur trépied 120x90 cm"),
                ("products/tableau-blanc-trepied-zoom.webp", "Tableau blanc trépied détail accessoires"),
            ]
        },
        # Lot 9 & 10 - Moustiquaires royales
        {
            'sku': "MOUST-ROYAL-4P-49",
            'name': "Moustiquaire Royale Baldaquin 4 Pieds Inox Haute Couture (Modèles d'Excellence)",
            'slug': "moustiquaire-royale-baldaquin-4-pieds-inox-49k",
            'category': cat_literie,
            'price': 49000,
            'addon_label': "Installation professionnelle à domicile (+7 500 FCFA)",
            'addon_price': 7500,
            'description': (
                "Somptueuse moustiquaire royale baldaquin 4 pieds en acier inoxydable avec armature renforcée "
                "et draperie double épaisseur brodée. Disponible en 5 déclinaisons de coloris royaux : Doré Champagne, "
                "Bleu Ciel / Canard, Rose Poudré Pêche, Violet Pourpre et Gris Perle Argenté. "
                "Protection hermétique intégrale contre les moustiques avec circulation d'air agréable."
            ),
            'short_description': "Moustiquaire royale baldaquin 4 pieds inox, broderies de luxe et protection intégrale.",
            'is_featured': True,
            'images': [
                ("products/moustiquaire-royale-dore-champagne.webp", "Moustiquaire royale 4 pieds doré champagne"),
                ("products/moustiquaire-royale-bleu-canard.webp", "Moustiquaire royale 4 pieds bleu canard céleste"),
                ("products/moustiquaire-royale-rose-poudre.webp", "Moustiquaire royale 4 pieds rose poudré pêche"),
                ("products/moustiquaire-royale-violet-pourpre.webp", "Moustiquaire royale 4 pieds violet pourpre"),
                ("products/moustiquaire-royale-gris-perle-argent.webp", "Moustiquaire royale 4 pieds gris perle argent"),
            ]
        },
        {
            'sku': "MOUST-ROYAL-2P-57",
            'name': "Moustiquaire Royale Baldaquin 2 Pieds avec Dôme Arrondi (Haute Couture)",
            'slug': "moustiquaire-royale-baldaquin-2-pieds-dome-arrondi-57k",
            'category': cat_literie,
            'price': 57000,
            'addon_label': "Installation professionnelle à domicile (+7 500 FCFA)",
            'addon_price': 7500,
            'description': (
                "Prestigieuse moustiquaire royale baldaquin modèle 2 pieds autoportants renforcés avec élégant dôme supérieur "
                "arrondi et voiles vaporeux double épaisseur brodés de dentelle délicate. Disponible en 5 somptueuses "
                "couleurs : Violet Majestueux, Bleu Turquoise Lagon, Lilas Lavande Doux, Bleu Ciel Pastel et Rose Poudré. "
                "Sa structure 2 pieds s'intègre harmonieusement contre la tête de lit sans encombrer les allées de la chambre."
            ),
            'short_description': "Moustiquaire royale 2 pieds avec dôme supérieur arrondi, dentelle brodée et protection intégrale.",
            'is_featured': True,
            'images': [
                ("products/moustiquaire-royale-2p-violet.webp", "Moustiquaire royale 2 pieds dôme violet"),
                ("products/moustiquaire-royale-2p-turquoise.webp", "Moustiquaire royale 2 pieds turquoise"),
                ("products/moustiquaire-royale-2p-lavande.webp", "Moustiquaire royale 2 pieds lavande doux"),
                ("products/moustiquaire-royale-2p-bleu-ciel.webp", "Moustiquaire royale 2 pieds bleu ciel"),
                ("products/moustiquaire-royale-2p-rose-poudre.webp", "Moustiquaire royale 2 pieds rose poudré"),
            ]
        },
    ]

    for p_info in catalog:
        images_info = p_info.pop('images')
        video_f = p_info.pop('video_file', None)

        product, created = Product.objects.update_or_create(
            sku=p_info['sku'],
            defaults={
                **p_info,
                'brand': brand,
                'sale_price': None,
                'stock': 12,
                'is_active': True,
                'status': 'active',
                'video_file': video_f if video_f and (BASE_DIR / 'media' / video_f).exists() else None,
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
        print(f"✨ [{status_str}] {product.name} | {product.price:,} FCFA (SKU: {product.sku})")
        if product.video_file:
            print(f"   🎥 Vidéo liée : {product.video_file.name}")

    cache.clear()
    print("=" * 60)
    print(" SUCCÈS : 10 produits des lots 8, 9 et 10 prêts sur le serveur !")
    print("=" * 60)


if __name__ == '__main__':
    main()
