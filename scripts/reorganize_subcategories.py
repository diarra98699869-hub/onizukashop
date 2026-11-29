"""
Script d'organisation professionnelle et de sous-catégorisation de précision
pour le catalogue ONIZUKA SHOP (Compatible SQLite local et PostgreSQL production).

Objectif :
Permettre aux clients de Bamako de filtrer et choisir facilement leurs articles
sans confusion (séparation nette frigos vs congélateurs, splits vs ventilateurs,
grands écrans vs TV compactes, cuisinières vs micro-ondes).
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from shop.models import Category, Product
from django.core.cache import cache

def organize():
    print("=" * 65)
    print("ORGANISATION ET SOUS-CATÉGORISATION DE PRÉCISION DU CATALOGUE")
    print("=" * 65)

    # -------------------------------------------------------------
    # 1. RAYON FROID : Réfrigérateurs & Congélateurs
    # -------------------------------------------------------------
    parent_froid = Category.objects.filter(slug='refrigerateurs-congelateurs').first()
    if parent_froid:
        cat_ref, _ = Category.objects.get_or_create(
            slug='refrigerateurs-combines',
            defaults={
                'name': 'Réfrigérateurs (Simples & Combinés)',
                'parent': parent_froid,
                'order': 1,
                'is_active': True,
            }
        )
        count_froid = Product.objects.filter(category=parent_froid).update(category=cat_ref)
        print(f"[Froid] {count_froid} réfrigérateurs reclassés dans '{cat_ref.name}'")

    # -------------------------------------------------------------
    # 2. CLIMATISATION & VENTILATION
    # -------------------------------------------------------------
    parent_clim = Category.objects.filter(slug='climatisation').first()
    if parent_clim:
        cat_vent, _ = Category.objects.get_or_create(
            slug='ventilateurs',
            defaults={
                'name': "Ventilateurs & Rafraîchisseurs d'Air",
                'parent': parent_clim,
                'order': 2,
                'is_active': True,
            }
        )
        count_clim = Product.objects.filter(category=parent_clim).update(category=cat_vent)
        # S'assurer que le ventilateur Smart 16" est bien ici
        Product.objects.filter(sku='VENT-RECH-SMART-16P-STV673').update(category=cat_vent)
        print(f"[Clim & Vent] {count_clim} ventilateurs/rafraîchisseurs reclassés dans '{cat_vent.name}'")

    # -------------------------------------------------------------
    # 3. ÉLECTROMÉNAGER & CUISINE
    # -------------------------------------------------------------
    parent_electro = Category.objects.filter(slug='electromenager-cuisine').first()
    if parent_electro:
        cat_cuisson = Category.objects.filter(slug='cuisinieres-cuisson').first()
        cat_petit, _ = Category.objects.get_or_create(
            slug='petit-electromenager',
            defaults={
                'name': 'Micro-Ondes & Petit Électroménager',
                'parent': parent_electro,
                'order': 3,
                'is_active': True,
            }
        )
        # Plaques de cuisson Sonifer -> Cuisson
        if cat_cuisson:
            Product.objects.filter(sku__in=['SONIFER-SF-3051', 'SONIFER-SF-3043']).update(category=cat_cuisson)
        # Micro-ondes et machines café -> Petit Électroménager
        Product.objects.filter(sku__in=['MO-SMART-20L-STMW20WB', 'NESP-INISSIA-EN80B']).update(category=cat_petit)
        print("[Électroménager] Plaques réaffectées à Cuisson, Micro-Ondes & Café réaffectés à Petit Électroménager")

    # -------------------------------------------------------------
    # 4. TÉLÉVISEURS & SMART TV
    # -------------------------------------------------------------
    parent_tv = Category.objects.filter(slug='televiseurs').first()
    if parent_tv:
        cat_tv_large, _ = Category.objects.get_or_create(
            slug='smart-tv-grands-ecrans',
            defaults={
                'name': 'Grands Écrans & TV 4K (50" à 85")',
                'parent': parent_tv,
                'order': 1,
                'is_active': True,
            }
        )
        cat_tv_small, _ = Category.objects.get_or_create(
            slug='televiseurs-compacts',
            defaults={
                'name': 'Téléviseurs Compacts (32" à 43")',
                'parent': parent_tv,
                'order': 2,
                'is_active': True,
            }
        )

        large_skus = []
        small_skus = []
        for p in Product.objects.filter(category__in=[parent_tv, cat_tv_large, cat_tv_small]):
            name_lower = p.name.lower()
            if any(size in name_lower for size in ['50"', '55"', '65"', '75"', '85"', '50 pouces', '55 pouces', '65 pouces', '75 pouces', '85 pouces']):
                large_skus.append(p.sku)
            else:
                small_skus.append(p.sku)

        Product.objects.filter(sku__in=large_skus).update(category=cat_tv_large)
        Product.objects.filter(sku__in=small_skus).update(category=cat_tv_small)
        print(f"[TV] {len(large_skus)} Grands Écrans (50-85\") et {len(small_skus)} TV Compactes (32-43\") classées")

    # -------------------------------------------------------------
    # 5. AUDIO & ENCEINTES BLUETOOTH
    # -------------------------------------------------------------
    parent_audio = Category.objects.filter(slug='audio-enceintes-bluetooth').first()
    if parent_audio:
        cat_audio_portable, _ = Category.objects.get_or_create(
            slug='enceintes-portables',
            defaults={
                'name': 'Enceintes Portables & Mini Haut-Parleurs',
                'parent': parent_audio,
                'order': 1,
                'is_active': True,
            }
        )
        cat_audio_party, _ = Category.objects.get_or_create(
            slug='party-box-boomers',
            defaults={
                'name': 'Baffles & Boomers Party Box Haute Puissance',
                'parent': parent_audio,
                'order': 2,
                'is_active': True,
            }
        )

        party_skus = ['WINSTAR-ST-8101', 'BOOM-8007', 'BOOM-8006', 'OKOP-KP-8011', 'OKOP-KP-8010', 'OKOP-KP-8013']
        portable_skus = ['AUDIO-NEWVEW-NV9254-3K5', 'JBL-XTREME-4', 'JBL-CHARGE-5', 'JBL-FLIP-7', 'BOOM-8004']
        Product.objects.filter(sku__in=party_skus).update(category=cat_audio_party)
        Product.objects.filter(sku__in=portable_skus).update(category=cat_audio_portable)
        print(f"[Audio] {len(portable_skus)} Enceintes Portables et {len(party_skus)} Party Box classées")

    # Vider le cache des catégories
    cache.delete('menu_categories_cached')
    print("=" * 65)
    print("SOUS-CATÉGORISATION ACHEVÉE AVEC SUCCÈS !")
    print("=" * 65)

if __name__ == '__main__':
    organize()
