import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def run():
    meubles, _ = Category.objects.get_or_create(
        slug='meubles-maison',
        defaults={'name': 'Meubles', 'order': 2, 'is_active': True},
    )
    cat, _ = Category.objects.get_or_create(
        slug='table-basse-table-tv-complet',
        defaults={'name': 'Table basse & Table TV complet', 'parent': meubles, 'order': 1, 'is_active': True},
    )
    brand, _ = Brand.objects.get_or_create(
        slug='onizuka-luxury-home',
        defaults={'name': 'Onizuka Luxury Home'},
    )

    footer = (
        "\n\nOffre promotionnelle disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). "
        "Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
    )

    items = [
        {
            'slug': 'ensemble-meuble-tv-table-basse-ovale-bleu-cannele-marbre-blanc-298k',
            'sku': 'ONZ-TVTB-BLUCAN-298K',
            'name': 'Ensemble Meuble TV & Table Basse Ovale Marbre Blanc & Similicuir Bleu Cannelé (Pieds Or)',
            'color': 'Bleu pétrole cannelé & Marbre blanc veiné',
            'finish': 'Revêtement similicuir cannelé vertical & structure acier doré',
            'img': ('ensemble-tv-table-basse-bleu-cannele-marbre-blanc-298k.webp', 'Ensemble meuble TV et table basse ovale bleu cannelé marbre blanc'),
            'short': "Ensemble complet meuble TV 3 tiroirs et table basse ovale assortie à plateau marbre blanc veiné, habillage similicuir bleu cannelé et piètement courbe doré — Prix promo 298 000 FCFA.",
        },
        {
            'slug': 'ensemble-meuble-tv-table-basse-ovale-noir-matelasse-marbre-noir-298k',
            'sku': 'ONZ-TVTB-NRSMAT-298K',
            'name': 'Ensemble Meuble TV & Table Basse Ovale Marbre Noir & Similicuir Noir Matelassé (Finitions Or)',
            'color': 'Noir matelassé & Marbre noir brillant',
            'finish': 'Revêtement similicuir matelassé losange & baguettes / pieds or',
            'img': ('ensemble-tv-table-basse-noir-matelasse-marbre-noir-298k.webp', 'Ensemble meuble TV et table basse ovale noir matelassé marbre noir'),
            'short': "Ensemble prestige meuble TV 3 tiroirs et table basse ovale assortie plateau marbre noir brillant, habillage similicuir noir matelassé losange et finitions dorées — Prix promo 298 000 FCFA.",
        },
        {
            'slug': 'ensemble-meuble-tv-table-basse-ovale-blanc-matelasse-marbre-blanc-298k',
            'sku': 'ONZ-TVTB-BLCMAT-298K',
            'name': 'Ensemble Meuble TV & Table Basse Ovale Marbre Blanc & Similicuir Blanc Crème Matelassé (Pieds Or)',
            'color': 'Blanc crème matelassé & Marbre blanc veiné',
            'finish': 'Revêtement similicuir matelassé losange & piètement courbe doré',
            'img': ('ensemble-tv-table-basse-blanc-matelasse-marbre-blanc-298k.webp', 'Ensemble meuble TV et table basse ovale blanc crème matelassé marbre blanc'),
            'short': "Ensemble salon lumineux meuble TV 3 tiroirs et table basse ovale assortie plateau marbre blanc veiné, similicuir blanc crème matelassé losange et pieds or — Prix promo 298 000 FCFA.",
        },
        {
            'slug': 'ensemble-meuble-tv-table-basse-ovale-gris-cannele-marbre-noir-298k',
            'sku': 'ONZ-TVTB-GRSCAN-298K',
            'name': 'Ensemble Meuble TV & Table Basse Ovale Marbre Noir & Similicuir Gris Anthracite Cannelé (Pieds Or)',
            'color': 'Gris anthracite cannelé & Marbre noir veiné',
            'finish': 'Revêtement similicuir cannelé vertical & structure acier doré',
            'img': ('ensemble-tv-table-basse-gris-cannele-marbre-noir-298k.webp', 'Ensemble meuble TV et table basse ovale gris anthracite cannelé marbre noir'),
            'short': "Ensemble moderne meuble TV 3 tiroirs et table basse ovale assortie plateau marbre noir brillant, habillage gris anthracite cannelé et piètement courbe doré — Prix promo 298 000 FCFA.",
        },
        {
            'slug': 'ensemble-meuble-tv-table-basse-ovale-taupe-matelasse-marbre-298k',
            'sku': 'ONZ-TVTB-TAUPMT-298K',
            'name': 'Ensemble Meuble TV & Table Basse Ovale Marbre Double Teinte & Similicuir Taupe Matelassé (Pieds Or)',
            'color': 'Taupe matelassé & Marbre double teinte blanc/ambre',
            'finish': 'Revêtement similicuir matelassé losange & finitions dorées',
            'img': ('ensemble-tv-table-basse-taupe-matelasse-marbre-298k.webp', 'Ensemble meuble TV et table basse ovale taupe matelassé marbre double teinte'),
            'short': "Ensemble haut de gamme meuble TV 3 tiroirs et table basse ovale assortie à plateau marbre double teinte, similicuir taupe matelassé losange et pieds dorés — Prix promo 298 000 FCFA.",
        },
    ]

    for item in items:
        fn, alt = item['img']
        desc = (
            f"Profitez de notre offre promotionnelle exceptionnelle sur cet ensemble complet de salon de luxe "
            f"(Meuble TV + Table Basse assortie) coloris {item['color']}.\n\n"
            "Points forts :\n"
            "• Ensemble 2 pièces parfaitement assorties : 1 grand meuble TV ovale à 3 tiroirs de rangement + 1 table basse ovale avec tiroir intégré.\n"
            f"• Finition haut de gamme : {item['finish']} avec poignées boutons dorées.\n"
            "• Plateaux effet marbre brillant résistants à la chaleur et faciles à nettoyer au quotidien.\n"
            "• Formes entièrement arrondies : élégantes, modernes et sécurisantes pour toute la famille.\n"
            "• Prix promotionnel spécial : 298 000 FCFA au lieu de 340 000 FCFA."
        ) + footer

        product, created = Product.objects.update_or_create(
            slug=item['slug'],
            defaults={
                'sku': item['sku'],
                'name': item['name'],
                'category': cat,
                'brand': brand,
                'price': 340000,
                'sale_price': 298000,
                'short_description': item['short'],
                'description': desc,
                'specifications': {
                    'Composition': 'Ensemble complet 2 pièces (Meuble TV 3 tiroirs + Table basse ovale à tiroir)',
                    'Coloris': item['color'],
                    'Finition': item['finish'],
                    'Pieds': 'Métal doré courbe haute stabilité',
                    'Offre': 'Prix promotionnel 298 000 FCFA',
                },
                'stock': 8,
                'track_stock': True,
                'is_active': True,
                'is_featured': True,
                'is_new': True,
            },
        )
        product.images.all().delete()
        ProductImage.objects.create(
            product=product,
            image=f'products/{fn}',
            alt_text=alt,
            is_primary=True,
            order=0,
        )
        tag = 'CRÉÉ' if created else 'MAJ'
        print(f'[{tag}] {product.name} ({product.sale_price} FCFA promo / {product.price} FCFA)')

    print(f'=== LOT 44 TERMINÉ | TOTAL BASE : {Product.objects.count()} ===')


if __name__ == '__main__':
    run()
