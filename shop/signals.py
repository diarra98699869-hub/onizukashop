"""
ONIZUKA SHOP - Signaux d'invalidation automatique du cache
Assure que le catalogue en ligne est instantanément rafraîchi dès qu'un produit,
une image, une catégorie ou une marque est ajouté ou modifié.
"""
import logging
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache

from shop.models import Product, ProductImage, Category, Brand

logger = logging.getLogger(__name__)


@receiver([post_save, post_delete], sender=Product)
@receiver([post_save, post_delete], sender=ProductImage)
@receiver([post_save, post_delete], sender=Category)
@receiver([post_save, post_delete], sender=Brand)
def invalidate_catalog_cache(sender, **kwargs):
    """Purge les fragments de cache d'accueil et du menu lors de modifications."""
    try:
        cache.delete('home_cached_sections')
        cache.delete('home_interleaved_ids')
        cache.delete('menu_categories_cached')
        cache.delete('shop_settings_cached')
    except Exception as e:
        logger.warning(f"Erreur lors de l'invalidation du cache catalogue: {e}")
