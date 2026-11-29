"""
Reclassement du ventilateur rechargeable Smart Technology dans Ventilation & Solaire (climatisation)
au lieu de Climatiseurs (réservé aux climatiseurs split/armoires).
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from shop.models import Product, Category

def fix():
    fan = Product.objects.filter(sku='VENT-RECH-SMART-16P-STV673').first()
    if not fan:
        print("Produit introuvable")
        return
    cat_vent = Category.objects.filter(slug='climatisation').first()
    if not cat_vent:
        cat_vent = Category.objects.create(name='Climatisation & Ventilation', slug='climatisation')
    
    old_cat = fan.category.name if fan.category else 'Aucune'
    fan.category = cat_vent
    fan.save()
    print("=" * 60)
    print(f"Produit : {fan.name}")
    print(f"Ancienne catégorie : {old_cat}")
    print(f"Nouvelle catégorie : {fan.category.name} ({fan.category.slug})")
    print("Reclassement effectué avec succès !")
    print("=" * 60)

if __name__ == '__main__':
    fix()
