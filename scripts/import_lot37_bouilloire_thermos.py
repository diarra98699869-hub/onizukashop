import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Product, Category, Brand, ProductImage


def run():
    cat = Category.objects.get(slug='petit-electromenager')
    brand, _ = Brand.objects.get_or_create(
        slug='raf',
        defaults={'name': 'RAF'}
    )

    data = {
        'slug': 'bouilloire-electrique-double-fonction-thermos-6-8l-800w-distributeur-eau',
        'sku': 'ONZ-RAF-TH68L-35K',
        'name': "Bouilloire Électrique Double Fonction Thermos 6,8 Litres 800W avec Distributeur d'Eau (RAF R.7904 / BOMA BM-6688)",
        'price': 35000,
        'short_description': (
            "Bouilloire électrique thermos grand format 6,8 litres 800W avec distributeur d'eau automatique 3 modes, "
            "cuve en acier inoxydable sans BPA, maintien au chaud et base pivotante 360°."
        ),
        'description': (
            "Profitez d'eau chaude disponible à tout moment pour toute la famille ou le bureau grâce à cette "
            "bouilloire électrique double fonction Thermos (Thermo Pot) grande capacité de 6,8 litres.\n\n"
            "Points forts :\n"
            "• Double fonction Bouilloire + Thermos : fait bouillir rapidement l'eau grâce à sa puissance de 800W et la maintient au chaud durablement.\n"
            "• Distributeur d'eau intégré (3 modes de distribution) : service propre et pratique d'une seule pression directement dans votre tasse ou verre.\n"
            "• Grande capacité familiale de 6,8 litres : idéale pour le thé, le café, les infusions, les réceptions ou les bureaux.\n"
            "• Cuve intérieure en acier inoxydable haute qualité sans BPA : hygiénique, résistante et facile à nettoyer.\n"
            "• Fonction déchloration & ré-ébullition pour une eau plus pure à la température idéale.\n"
            "• Sécurité renforcée : protection automatique anti-ébullition à sec et anti-surchauffe, filtre amovible et lavable.\n"
            "• Confort d'utilisation : jauge de niveau d'eau graduée visible en façade, voyants LED et base pivotante à 360°.\n"
            "• Modèles disponibles en boutique : RAF R.7904 (800W, inox / rouge floral) et BOMA BM-6688 (6,8L, blanc floral).\n\n"
            "Disponible chez Onizuka Shop au Grand Marché de Bamako (Dibidani). Livraison rapide à Bamako et paiement à la livraison, Orange Money ou Wave."
        ),
        'specifications': {
            'Capacité': '6,8 Litres',
            'Puissance': '800W (RAF R.7904) / 750W (BOMA BM-6688)',
            'Fonction': 'Double fonction Bouilloire + Thermos maintien au chaud',
            'Distribution': "Distributeur d'eau intégré (3 modes de service)",
            'Matériau intérieur': 'Acier inoxydable haute qualité sans BPA',
            'Fonctions spéciales': 'Déchloration, ré-ébullition, voyants LED',
            'Base': 'Pivotante à 360°',
            'Indicateur': "Jauge de niveau d'eau graduée transparente",
            'Sécurité': 'Protection anti-ébullition à sec et anti-surchauffe',
            'Modèles disponibles': 'RAF R.7904 / BOMA BM-6688',
        },
        'images': [
            ('bouilloire-thermos-electrique-6-8l-raf-inox.webp', "Bouilloire électrique thermos 6,8L RAF inox avec distributeur d'eau"),
            ('bouilloire-thermos-electrique-6-8l-raf-r7904-boite.webp', "Bouilloire électrique thermos RAF R.7904 6,8L 800W"),
            ('bouilloire-thermos-electrique-6-8l-boma-bm6688.webp', "Thermo Pot électrique BOMA BM-6688 6,8L"),
        ],
    }

    product, created = Product.objects.update_or_create(
        slug=data['slug'],
        defaults={
            'sku': data['sku'],
            'name': data['name'],
            'category': cat,
            'brand': brand,
            'price': data['price'],
            'sale_price': None,
            'short_description': data['short_description'],
            'description': data['description'],
            'specifications': data['specifications'],
            'stock': 15,
            'track_stock': True,
            'is_active': True,
            'is_featured': True,
            'is_new': True,
        }
    )

    product.images.all().delete()
    for idx, (filename, alt_text) in enumerate(data['images']):
        ProductImage.objects.create(
            product=product,
            image=f'products/{filename}',
            alt_text=alt_text,
            is_primary=(idx == 0),
            order=idx,
        )

    status = 'CRÉÉ' if created else 'MAJ'
    print(f'[{status}] {product.name} ({product.price} FCFA) - {len(data["images"])} images')
    print(f'TOTAL PRODUITS EN BASE : {Product.objects.count()}')


if __name__ == '__main__':
    run()
