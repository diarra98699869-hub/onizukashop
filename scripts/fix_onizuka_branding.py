# Script de correction globale : remplace toute occurrence de "Onizouka" -> "Onizuka"
# dans les marques (noms + slugs), catégories, produits (noms, descriptions, specs) et paramètres boutique.
# Exécution : python scripts/fix_onizuka_branding.py
import os
import sys
import re
import json
import django

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.core.cache import cache
from shop.models import Product, Brand, Category
from backoffice.models import ShopSetting


def replace_onizouka(text):
    if not text or not isinstance(text, str):
        return text
    text = text.replace('ONIZOUKA', 'ONIZUKA')
    text = text.replace('Onizouka', 'Onizuka')
    text = text.replace('onizouka', 'onizuka')
    # Fallback insensible à la casse pour toute autre variante de casse
    text = re.sub(r'onizouka', 'Onizuka', text, flags=re.IGNORECASE)
    return text


def clean_specs(specs):
    if isinstance(specs, dict):
        return {replace_onizouka(k): clean_specs(v) for k, v in specs.items()}
    if isinstance(specs, list):
        return [clean_specs(v) for v in specs]
    if isinstance(specs, str):
        return replace_onizouka(specs)
    return specs


def main():
    print("=== NETTOYAGE COMPLET : ONIZOUKA -> ONIZUKA ===")

    # 1. Marques (Brand) — fusion propre si la marque cible existe déjà
    brands_fixed = 0
    for b in list(Brand.objects.all()):
        new_name = replace_onizouka(b.name)
        new_slug = replace_onizouka(b.slug)
        new_desc = replace_onizouka(b.description)
        if new_name != b.name or new_slug != b.slug or new_desc != b.description:
            target = Brand.objects.filter(slug=new_slug).exclude(pk=b.pk).first()
            if not target:
                target = Brand.objects.filter(name=new_name).exclude(pk=b.pk).first()
            if target:
                moved = Product.objects.filter(brand=b).update(brand=target)
                print(f"[BRAND FUSION] '{b.name}' ({b.slug}) -> '{target.name}' ({target.slug}) [{moved} produits réassignés]")
                b.delete()
            else:
                old_info = f"{b.name} ({b.slug})"
                b.name = new_name
                b.slug = new_slug
                b.description = new_desc
                b.save()
                print(f"[BRAND CORRIGÉ] {old_info} -> {b.name} ({b.slug})")
            brands_fixed += 1

    # 2. Catégories (Category)
    cats_fixed = 0
    for c in Category.objects.all():
        changed = False
        for field in ('name', 'slug', 'description'):
            val = getattr(c, field, '')
            if val and 'onizouka' in val.lower():
                setattr(c, field, replace_onizouka(val))
                changed = True
        if changed:
            c.save()
            cats_fixed += 1
            print(f"[CAT CORRIGÉE] {c.name} ({c.slug})")

    # 3. Produits (Product)
    prods_fixed = 0
    for p in Product.objects.all():
        changed = False
        for field in ('name', 'slug', 'short_description', 'description', 'meta_title', 'meta_description'):
            val = getattr(p, field, '')
            if val and 'onizouka' in val.lower():
                setattr(p, field, replace_onizouka(val))
                changed = True
        if p.specifications:
            raw_spec = json.dumps(p.specifications, ensure_ascii=False)
            if 'onizouka' in raw_spec.lower():
                p.specifications = clean_specs(p.specifications)
                changed = True
        if changed:
            p.save()
            prods_fixed += 1

    # 4. Paramètres Boutique (ShopSetting)
    settings_fixed = 0
    for s in ShopSetting.objects.all():
        changed = False
        for f in s._meta.fields:
            if f.get_internal_type() in ('CharField', 'TextField', 'EmailField', 'URLField'):
                val = getattr(s, f.name, '')
                if val and 'onizouka' in val.lower():
                    setattr(s, f.name, replace_onizouka(val))
                    changed = True
        if changed:
            s.save()
            settings_fixed += 1

    cache.clear()

    # Vérification finale
    rem_brands = sum(1 for b in Brand.objects.all() if 'onizouka' in f'{b.name} {b.slug} {b.description}'.lower())
    rem_cats = sum(1 for c in Category.objects.all() if 'onizouka' in f'{c.name} {c.slug} {c.description}'.lower())
    rem_prods = sum(
        1 for p in Product.objects.all()
        if 'onizouka' in f'{p.name} {p.slug} {p.short_description} {p.description} {json.dumps(p.specifications or {}, ensure_ascii=False)}'.lower()
    )

    print(f"\n=== RÉSULTAT ===")
    print(f"Corrigés : {brands_fixed} marques | {cats_fixed} catégories | {prods_fixed} produits | {settings_fixed} réglages")
    print(f"Restants avec 'onizouka' : {rem_brands} marques | {rem_cats} catégories | {rem_prods} produits")


if __name__ == '__main__':
    main()
