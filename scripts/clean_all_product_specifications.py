"""
Nettoyage et professionnalisation de toutes les caractéristiques techniques (specifications)
des produits du catalogue Onizuka Shop.

Corrige les clés techniques 'spec_0', 'spec_1', etc. pour afficher de vrais libellés
commerciaux valorisants (Marque, Capacité, Puissance, Matériau, Sécurité, etc.).
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')

import django
django.setup()

from shop.models import Product

def clean_specs_dict(specs_dict):
    if not isinstance(specs_dict, dict):
        return specs_dict
    
    new_specs = {}
    used_keys = set()
    
    for key, val in specs_dict.items():
        val_str = str(val).strip()
        key_str = str(key).strip()
        
        # Si la clé est déjà propre, on la garde
        if not key_str.lower().startswith('spec'):
            new_k = key_str
            new_v = val_str
        elif ':' in val_str:
            parts = val_str.split(':', 1)
            new_k = parts[0].strip()
            new_v = parts[1].strip()
        else:
            val_lower = val_str.lower()
            if 'livraison' in val_lower:
                new_k = 'Livraison & Service'
            elif 'garantie' in val_lower:
                new_k = 'Garantie'
            elif any(w in val_lower for w in ['puissance', '3000v', 'watt', '150w', 'choc', 'tension', '220v']):
                new_k = 'Puissance'
            elif any(w in val_lower for w in ['châssis', 'aluminium', 'inox', 'marbre', 'velours', 'acier', 'bois', 'matériau', 'cuir', 'tissu']):
                new_k = 'Matériau'
            elif any(w in val_lower for w in ['sécurité', 'protection', 'chimique', 'odeur', 'serrure']):
                new_k = 'Sécurité'
            elif any(w in val_lower for w in ['bac', 'nettoy', 'entretien', 'dégivrage']):
                new_k = 'Entretien'
            elif any(w in val_lower for w in ['batterie', 'autonomie', 'rechargeable', 'solaire', 'mah', 'pile']):
                new_k = 'Alimentation'
            elif any(w in val_lower for w in ['surface', 'zone', 'couverture', 'portée']):
                new_k = 'Couverture'
            elif any(w in val_lower for w in ['dimensions', 'taille', 'format', 'hauteur', 'largeur', 'cm', 'mm']):
                new_k = 'Dimensions'
            elif any(w in val_lower for w in ['capacité', 'volume', 'litres', 'places', 'tiroirs', 'kg', 'bacs']):
                new_k = 'Capacité'
            elif any(w in val_lower for w in ['inverter', 'no frost', 'moteur', 'compresseur', 'technologie']):
                new_k = 'Technologie'
            elif any(w in val_lower for w in ['éclairage', 'led', 'lumière', 'veilleuse']):
                new_k = 'Éclairage'
            else:
                new_k = 'Caractéristique'
            new_v = val_str

        # Éviter les doublons de clés dans le dictionnaire
        candidate_k = new_k
        counter = 2
        while candidate_k in used_keys:
            candidate_k = f"{new_k} ({counter})"
            counter += 1
            
        used_keys.add(candidate_k)
        new_specs[candidate_k] = new_v
        
    return new_specs

def run_cleanup():
    print("=" * 60)
    print("DÉBUT DU NETTOYAGE DES SPÉCIFICATIONS TECHNIQUES (SUPPRESSION DES spec_*)")
    print("=" * 60)
    
    updated_count = 0
    total_specs_fixed = 0
    
    for product in Product.objects.all():
        if product.specifications and isinstance(product.specifications, dict):
            has_spec_key = any(str(k).startswith('spec') for k in product.specifications.keys())
            if has_spec_key:
                cleaned = clean_specs_dict(product.specifications)
                product.specifications = cleaned
                product.save(update_fields=['specifications'])
                updated_count += 1
                total_specs_fixed += len(cleaned)
                print(f"[Corrigé] {product.sku} - {product.name[:50]}")
                
    print("=" * 60)
    print(f"RÉSUMÉ : {updated_count} produits corrigés avec succès !")
    print("=" * 60)

if __name__ == '__main__':
    run_cleanup()
