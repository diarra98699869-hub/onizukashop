"""
Configuration automatique de l'ID Pixel Facebook (Meta) pour Onizuka Shop
Compatible SQLite local et PostgreSQL en production.
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from backoffice.models import ShopSetting
from django.core.cache import cache

PIXEL_ID = "430948655456436"

def setup_pixel():
    settings_obj = ShopSetting.get_settings()
    settings_obj.meta_pixel_id = PIXEL_ID
    settings_obj.save()
    
    # Vider le cache de configuration
    cache.delete('shop_settings_cached')
    
    print("=" * 60)
    print("CONFIGURATION META PIXEL RÉUSSIE")
    print(f"Boutique      : {settings_obj.site_name}")
    print(f"Meta Pixel ID : {settings_obj.meta_pixel_id}")
    print("Statut        : Actif et injecté automatiquement sur tout le site")
    print("Événements    : PageView, ViewContent, AddToCart, InitiateCheckout, Purchase, Contact (WhatsApp)")
    print("=" * 60)

if __name__ == '__main__':
    setup_pixel()
