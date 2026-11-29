"""
Script d'optimisation SEO Pro & Premium pour ONIZUKA SHOP (Bamako, Mali).
Formate les balises <title> (strictement < 60 caractères pour affichage parfait sur Google)
et les balises meta description (< 155 caractères, claires et vendeuses).
Garantit une image de marque de luxe et un référencement local d'élite.
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from shop.models import Category

# Titres conformes aux exigences d'affichage Google (max 60 caractères)
# et Meta Descriptions précises (max 155 caractères)
PREMIUM_SEO_MAPPING = {
    # CLIMATISATION & VENTILATION
    'climatisation': {
        'title': "Climatiseurs Inverter à Bamako | ONIZUKA SHOP",
        'desc': "Climatiseurs Split Inverter Sharp, Lightwave, LG neufs à Bamako. Garantie officielle constructeur et livraison express au Grand Marché Dibidani."
    },
    'climatiseurs': {
        'title': "Climatiseurs Split Inverter à Bamako | ONIZUKA SHOP",
        'desc': "Vente de climatiseurs Split Inverter 1 CV, 1.5 CV et 2 CV à Bamako. Compresseurs tropicalisés basse consommation, garantie et livraison 24h."
    },
    'ventilateurs': {
        'title': "Ventilateurs Solaires Rechargeables à Bamako | ONIZUKA",
        'desc': "Ventilateurs rechargeables solaires haute autonomie à Bamako. Idéal coupures de courant EDM. Batterie longue durée, port USB et garantie."
    },

    # RÉFRIGÉRATEURS & FROID
    'refrigerateurs-congelateurs': {
        'title': "Réfrigérateurs & Frigos à Bamako | ONIZUKA SHOP",
        'desc': "Réfrigérateurs No Frost et combinés Samsung, Pearl, Sharp à Bamako. Modèles tropicalisés Inverter avec garantie officielle et livraison 24h."
    },
    'refrigerateurs-combines': {
        'title': "Frigos Combinés & Double Porte à Bamako | ONIZUKA",
        'desc': "Réfrigérateurs combinés et doubles portes No Frost à Bamako. Technologie Inverter économique, froid puissant et livraison sécurisée à domicile."
    },
    'congelateurs-horizontaux': {
        'title': "Congélateurs Coffres & Horizontaux à Bamako | ONIZUKA",
        'desc': "Congélateurs horizontaux de 100L à 600L à Bamako au Grand Marché Dibidani. Pearl, Hisense, Roch. Haute conservation du froid et prix en FCFA."
    },
    'congelateurs-verticaux': {
        'title': "Congélateurs Verticaux à Tiroirs à Bamako | ONIZUKA",
        'desc': "Congélateurs armoires à tiroirs No Frost à Bamako. Rangement facile et froid ventilé sans givre. Garantie constructeur chez Onizuka Shop."
    },
    'vitrines-refrigerees': {
        'title': "Vitrines Réfrigérées à Boissons à Bamako | ONIZUKA",
        'desc': "Vitrines réfrigérées professionnelles 1 et 2 portes pour commerces à Bamako. Froid ventilé, éclairage LED et livraison rapide."
    },

    # TÉLÉVISEURS & SMART TV
    'televiseurs': {
        'title': "Smart TV & Téléviseurs 4K à Bamako | ONIZUKA SHOP",
        'desc': "Smart TV Android et téléviseurs 4K UHD de 32 à 75 pouces à Bamako. Samsung, LG, Skyworth avec YouTube, Netflix et récepteur satellite intégré."
    },
    'smart-tv-grands-ecrans': {
        'title': "Téléviseurs 4K Grands Écrans à Bamako | ONIZUKA SHOP",
        'desc': "TV géantes 4K UHD 50, 55, 65 et 75 pouces à Bamako. Expérience cinéma à domicile, son Dolby Audio et livraison avec support mural disponible."
    },
    'televiseurs-compacts': {
        'title': "Téléviseurs 32 et 43 Pouces à Bamako | ONIZUKA SHOP",
        'desc': "Téléviseurs LED 32\" et 43\" HD et Smart TV à Bamako. Décodeur satellite intégré, faible consommation et prix direct Grand Marché Dibidani."
    },

    # ÉLECTROMÉNAGER
    'electromenager-cuisine': {
        'title': "Électroménager & Cuisine à Bamako | ONIZUKA SHOP",
        'desc': "Appareils électroménagers neufs au Grand Marché de Bamako (Dibidani). Cuisinières, lave-linges, micro-ondes avec garantie et livraison rapide."
    },
    'cuisinieres-cuisson': {
        'title': "Cuisinières à Gaz & Mixtes Inox à Bamako | ONIZUKA",
        'desc': "Cuisinières à gaz 4 et 5 feux avec four tournebroche à Bamako. Allumage électronique, inox renforcé et sécurité optimale chez Onizuka Shop."
    },
    'lave-linge-seche-linge': {
        'title': "Machines à Laver & Lave-Linge à Bamako | ONIZUKA",
        'desc': "Lave-linge automatiques et semi-automatiques 6kg à 14kg à Bamako. Moteur Inverter silencieux, essorage puissant et livraison soignée à domicile."
    },
    'petit-electromenager': {
        'title': "Fours Micro-Ondes & Petit Électro à Bamako | ONIZUKA",
        'desc': "Fours micro-ondes, mixeurs plongeants et robots de cuisine à Bamako. Qualité certifiée, robustesse et prix net en FCFA chez Onizuka Shop."
    },

    # MEUBLES & SALONS
    'meubles-mobilier': {
        'title': "Meubles de Salon & Mobilier Luxe à Bamako | ONIZUKA",
        'desc': "Mobilier haut de gamme à Bamako au Grand Marché Dibidani. Salons velours, chambres complètes, tables à manger et livraison soignée."
    },
    'le-salon-sejour': {
        'title': "Salons Velours & Tables Basses Marbre à Bamako | ONIZUKA",
        'desc': "Salons design coquillage 4 à 7 places en velours à Bamako. Tables basses marbre avec piètement doré et meubles TV assortis."
    },
    'chambre-a-coucher': {
        'title': "Chambres à Coucher Complètes à Bamako | ONIZUKA SHOP",
        'desc': "Ensembles chambre à coucher moderne à Bamako : grand lit 2 places avec éclairage LED, armoire spacieuse, coiffeuse miroir et chevets."
    },
    'salle-a-manger-tables': {
        'title': "Tables Salle à Manger 6 & 8 Places à Bamako | ONIZUKA",
        'desc': "Tables à manger modernes avec chaises capitonnées à Bamako. Plateaux marbre résistant et verre trempé sérigraphié avec pieds dorés."
    },

    # SOLAIRE, SÉCURITÉ & AUDIO
    'energie-solaire-batteries': {
        'title': "Batteries Lithium & Solaire à Bamako | ONIZUKA SHOP",
        'desc': "Batteries solaires Lithium LiFePO4 et kits solaires à Bamako. Solution anti-délestage continue pour maison et bureau avec garantie longue durée."
    },
    'coffres-forts-haute-securite': {
        'title': "Coffres-Forts Digitaux & Blindés à Bamako | ONIZUKA",
        'desc': "Coffres-forts électroniques de sécurité de 4kg à 105kg à Bamako. Protection maximale argent et documents précieux avec clés de secours."
    },
    'audio-enceintes-bluetooth': {
        'title': "Enceintes Bluetooth & Boomers à Bamako | ONIZUKA SHOP",
        'desc': "Enceintes Bluetooth étanches et puissants baffles Party Box à Bamako. Basses profondes, micros sans fil et lumières LED dynamiques."
    },
    'party-box-boomers': {
        'title': "Baffles Party Box Haute Puissance à Bamako | ONIZUKA",
        'desc': "Sonorisation puissante pour cérémonies et fêtes à Bamako. Baffles amplifiés rechargeables avec double micro sans fil et connexion Bluetooth."
    },
    'sanitaire-chauffe-eau': {
        'title': "Sanitaire & Colonnes de Douche à Bamako | ONIZUKA",
        'desc': "Colonnes de douche cascade, robinetterie dorée et équipements sanitaires de luxe à Bamako. Matériaux inoxydables durables garantis."
    },
    'maison-protection': {
        'title': "Destructeurs d'Insectes 3000V à Bamako | ONIZUKA SHOP",
        'desc': "Moustiquaires électriques et destructeurs d'insectes 3000V à Bamako. Protection anti-moustique sans odeur ni produit chimique."
    }
}

def run():
    print("Mise à jour des métadonnées SEO Pro (< 60 car. pour les titres)...")
    count = 0
    for cat in Category.objects.all():
        cfg = PREMIUM_SEO_MAPPING.get(cat.slug)
        if cfg:
            cat.meta_title = cfg['title']
            cat.meta_description = cfg['desc']
            cat.save(update_fields=['meta_title', 'meta_description'])
            count += 1
            print(f"[{len(cat.meta_title)} car.] {cat.name} -> {cat.meta_title}")
        else:
            # Fallback concis et élégant < 60 car.
            clean_title = f"{cat.name} à Bamako | ONIZUKA SHOP"
            if len(clean_title) > 60:
                clean_title = f"{cat.name} | ONIZUKA SHOP"[:60]
            cat.meta_title = clean_title
            cat.meta_description = f"Découvrez notre sélection {cat.name} au Grand Marché de Bamako (Dibidani). Garantie officielle, prix en FCFA et livraison rapide."[:155]
            cat.save(update_fields=['meta_title', 'meta_description'])
            count += 1
            print(f"[{len(cat.meta_title)} car.] {cat.name} -> {cat.meta_title}")

    print(f"\nSuccès : {count} catégories mises à jour avec une précision de niveau professionnel !")

if __name__ == '__main__':
    run()
