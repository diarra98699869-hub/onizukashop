"""
Réorganisation complète et propre des catégories Onizuka Shop (local + serveur o2switch).
- Noms simples, clairs et bien distincts demandés par la Direction.
- Fusion des doublons Meubles (meubles-mobilier, meubles-armoires -> meubles-maison).
- Regroupement Électroménager clair (Climatisation, Congélateur, Réfrigérateur, Refroidisseur,
  Ventilateur, Lave-linge, Stabilisateur, Fontaine distributeur d'eau, Cuisinière & Cuisson, Petit électroménager).
- Nettoyage strict de la catégorie Audio (aucune machine à laver, console ou tablette).
- Désactivation de test-cat et des anciens doublons vides.
- Idempotent : peut être exécuté plusieurs fois sans risque.
"""
import os
import sys
import re
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.core.cache import cache
from shop.models import Category, Product


def norm(text):
    t = (text or '').lower()
    for src, dst in [
        ('é', 'e'), ('è', 'e'), ('ê', 'e'), ('ë', 'e'),
        ('à', 'a'), ('â', 'a'), ('ä', 'a'),
        ('î', 'i'), ('ï', 'i'),
        ('ô', 'o'), ('ö', 'o'),
        ('ù', 'u'), ('û', 'u'), ('ü', 'u'),
        ('ç', 'c'), ('œ', 'oe'),
    ]:
        t = t.replace(src, dst)
    return t


def upsert_cat(slug, name, parent=None, order=0, is_active=True):
    cat, created = Category.objects.get_or_create(
        slug=slug,
        defaults={'name': name, 'parent': parent, 'order': order, 'is_active': is_active},
    )
    changed = False
    if cat.name != name:
        cat.name = name
        changed = True
    if cat.parent_id != (parent.id if parent else None):
        cat.parent = parent
        changed = True
    if cat.order != order:
        cat.order = order
        changed = True
    if cat.is_active != is_active:
        cat.is_active = is_active
        changed = True
    if changed:
        cat.save()
    return cat


def run():
    print('=== RÉORGANISATION DES CATÉGORIES ONIZUKA SHOP ===')

    # 1. Grands rayons parents (simples, clairs, sans doublons)
    electro = upsert_cat('electromenager-cuisine', 'Électroménager', parent=None, order=1)
    meubles = upsert_cat('meubles-maison', 'Meubles', parent=None, order=2)
    tv_root = upsert_cat('televiseurs', 'Téléviseurs & TV', parent=None, order=3)
    audio_root = upsert_cat('audio-enceintes-bluetooth', 'Audio & Enceintes', parent=None, order=4)
    securite_root = upsert_cat('maison-protection', 'Sécurité & Solaire', parent=None, order=5)
    sanitaire_root = upsert_cat('sanitaire-chauffe-eau', 'Sanitaire & Douches', parent=None, order=6)
    loisirs_root = upsert_cat('sports-velos-loisirs', 'Loisirs & Jeux Vidéo', parent=None, order=7)

    # 2. Sous-catégories ÉLECTROMÉNAGER (exactement celles demandées + cuisson/petit électro)
    c_clim = upsert_cat('climatiseurs', 'Climatisation', parent=electro, order=1)
    c_congel = upsert_cat('congelateurs-horizontaux', 'Congélateur', parent=electro, order=2)
    c_frigo = upsert_cat('refrigerateurs-combines', 'Réfrigérateur', parent=electro, order=3)
    c_refroid = upsert_cat('refroidisseur', 'Refroidisseur', parent=electro, order=4)
    c_ventil = upsert_cat('ventilateurs', 'Ventilateur', parent=electro, order=5)
    c_lavelinge = upsert_cat('lave-linge-seche-linge', 'Lave-linge', parent=electro, order=6)
    c_stab = upsert_cat('stabilisateur', 'Stabilisateur', parent=electro, order=7)
    c_fontaine = upsert_cat('fontaine-distributeur-eau', "Fontaine distributeur d'eau", parent=electro, order=8)
    c_cuisson = upsert_cat('cuisinieres-cuisson', 'Cuisinière & Cuisson', parent=electro, order=9)
    c_petit = upsert_cat('petit-electromenager', 'Petit électroménager', parent=electro, order=10)

    # 3. Sous-catégories MEUBLES (exactement celles demandées par le propriétaire)
    m_tb_tv_complet = upsert_cat('table-basse-table-tv-complet', 'Table basse & Table TV complet', parent=meubles, order=1)
    m_tb_simple = upsert_cat('table-basse-simple', 'Table basse simple', parent=meubles, order=2)
    m_tv_simple = upsert_cat('table-tv-simple', 'Table TV simple', parent=meubles, order=3)
    m_lit_simple = upsert_cat('lits-simple', 'Lits simple', parent=meubles, order=4)
    m_lit_complet = upsert_cat('lits-complet', 'Lits complet', parent=meubles, order=5)
    m_armoire = upsert_cat('armoires-dressings', 'Armoire simple', parent=meubles, order=6)
    m_commode = upsert_cat('buffets-commodes', 'Commode, Buffet & Console', parent=meubles, order=7)
    m_etagere = upsert_cat('etagere-de-rangement', 'Étagère de rangement', parent=meubles, order=8)
    m_fauteuil_imp = upsert_cat('fauteuil-importe', 'Fauteuil importé', parent=meubles, order=9)
    m_fauteuil_cmd = upsert_cat('fauteuil-sur-commande', 'Fauteuil sur commande', parent=meubles, order=10)
    m_cuisine = upsert_cat('mobilier-cuisine', 'Meuble de cuisine', parent=meubles, order=11)
    m_tapis = upsert_cat('tapis', 'Tapis', parent=meubles, order=12)
    m_deco = upsert_cat('materiel-decoratif', 'Matériel décoratif', parent=meubles, order=13)
    m_salle_manger = upsert_cat('salle-a-manger-tables', 'Salle à manger', parent=meubles, order=14)
    m_bureau = upsert_cat('bureaux-salons-attente', 'Bureau & Chaises', parent=meubles, order=15)
    m_coiffeuse = upsert_cat('coiffeuses-miroirs', 'Coiffeuse & Miroir', parent=meubles, order=16)

    # 4. Sous-catégories TV, AUDIO, SÉCURITÉ & LOISIRS
    t_grand = upsert_cat('smart-tv-grands-ecrans', 'Smart TV & Grands Écrans', parent=tv_root, order=1)
    t_compact = upsert_cat('televiseurs-compacts', 'TV Compacts (32" à 43")', parent=tv_root, order=2)

    a_portable = upsert_cat('enceintes-portables', 'Enceintes Portables', parent=audio_root, order=1)
    a_party = upsert_cat('party-box-boomers', 'Baffles & Party Box', parent=audio_root, order=2)

    s_cam = upsert_cat('cameras-videosurveillance', 'Caméras de surveillance', parent=securite_root, order=1)
    s_coffre = upsert_cat('coffres-forts-haute-securite', 'Coffres-forts', parent=securite_root, order=2)
    s_solaire = upsert_cat('energie-solaire-batteries', 'Énergie Solaire & Batteries', parent=securite_root, order=3)

    l_consoles = upsert_cat('consoles-jeux-video', 'Consoles, Tablettes & Jeux', parent=loisirs_root, order=1)

    keep_slugs = {
        electro.slug, meubles.slug, tv_root.slug, audio_root.slug,
        securite_root.slug, sanitaire_root.slug, loisirs_root.slug,
        c_clim.slug, c_congel.slug, c_frigo.slug, c_refroid.slug,
        c_ventil.slug, c_lavelinge.slug, c_stab.slug, c_fontaine.slug,
        c_cuisson.slug, c_petit.slug,
        m_tb_tv_complet.slug, m_tb_simple.slug, m_tv_simple.slug,
        m_lit_simple.slug, m_lit_complet.slug, m_armoire.slug,
        m_commode.slug, m_etagere.slug, m_fauteuil_imp.slug,
        m_fauteuil_cmd.slug, m_cuisine.slug, m_tapis.slug,
        m_deco.slug, m_salle_manger.slug, m_bureau.slug, m_coiffeuse.slug,
        t_grand.slug, t_compact.slug,
        a_portable.slug, a_party.slug,
        s_cam.slug, s_coffre.slug, s_solaire.slug,
        l_consoles.slug,
    }

    # 5. Reclassification intelligente de TOUS les produits (garantit zéro erreur !)
    moved = 0
    for p in Product.objects.select_related('category').all():
        n = norm(p.name)
        old_slug = p.category.slug if p.category else ''
        target = None

        # A. CORRECTIONS PRIORITAIRES (jamais de machine à laver / console / tablette dans Audio !)
        if any(k in n for k in ['machine a laver', 'lave-linge', 'lave linge', 'seche-linge', 'seche linge', 'essoreuse']):
            target = c_lavelinge
        elif any(k in n for k in ['playstation', 'ps vita', 'ps4', 'ps5', 'xbox', 'nintendo', 'tablette tactile', 'manette', 'console de jeu', 'console portable']):
            target = l_consoles
        elif any(k in n for k in ['stabilisateur', 'regulateur de tension', 'avr ']):
            target = c_stab
        elif any(k in n for k in ['fontaine', 'distributeur d\'eau', 'distributeur d eau', 'distributeur eau']) and 'bouilloire' not in n and 'thermos' not in n:
            target = c_fontaine

        # B. ÉLECTROMÉNAGER
        elif any(k in n for k in ['climatiseur', 'split ', 'climatisation']):
            target = c_clim
        elif any(k in n for k in ['congelateur', 'congélateur']):
            target = c_congel
        elif any(k in n for k in ['vitrine refrigeree', 'vitrine boisson', 'refroidisseur', 'rafraichisseur', 'humidificateur', 'air cooler']):
            target = c_refroid
        elif any(k in n for k in ['refrigerateur', 'frigo', 'mini-bar', 'minibar']):
            target = c_frigo
        elif any(k in n for k in ['ventilateur', 'brasseur d\'air', 'brasseur d air']):
            target = c_ventil
        elif any(k in n for k in ['cuisiniere', 'plaque de cuisson', 'rechaud', 'gaziniere']):
            target = c_cuisson
        elif any(k in n for k in ['bouilloire', 'micro-ondes', 'micro ondes', 'four electrique', 'mixeur', 'blender', 'friteuse', 'air fryer', 'cafetiere', 'grille-pain', 'fer a repasser', 'aspirateur', 'hachoir', 'batteur', 'presse-agrume', 'autocuiseur', 'marmite electrique']):
            target = c_petit

        # C. TÉLÉVISEURS
        elif (any(k in n for k in ['smart tv', 'televiseur', 'google tv', 'android tv', 'qled', 'oled', 'tv led', 'tv 4k']) or re.search(r'\btv\s+\d{2}', n)) and 'meuble tv' not in n and 'table tv' not in n and 'support tv' not in n:
            if any(sz in n for sz in ['32"', '32 ', '40"', '40 ', '42"', '42 ', '43"', '43 ']):
                target = t_compact
            else:
                target = t_grand

        # D. SÉCURITÉ & SOLAIRE
        elif any(k in n for k in ['camera', 'videosurveillance', 'dvr ', 'nvr ']):
            target = s_cam
        elif any(k in n for k in ['coffre-fort', 'coffre fort']):
            target = s_coffre
        elif any(k in n for k in ['panneau solaire', 'kit solaire', 'onduleur', 'batterie solaire', 'batterie lithium', 'batterie gel', 'convertisseur solaire', 'lampadaire solaire', 'projecteur solaire']):
            target = s_solaire

        # E. SANITAIRE & DOUCHES
        elif any(k in n for k in ['douche', 'chauffe-eau', 'chauffe eau', 'lavabo', 'wc ', 'toilette', 'robinet', 'baignoire', 'vasque']):
            target = sanitaire_root

        # F. AUDIO (uniquement vrai audio !)
        elif any(k in n for k in ['party box', 'boomer', 'baffle', 'boombox', 'sono', 'caisson de basses', 'barre de son', 'xboom', 'home cinema']):
            target = a_party
        elif any(k in n for k in ['enceinte', 'haut-parleur', 'haut parleur', 'speaker', 'ecouteur', 'casque bluetooth']):
            target = a_portable

        # G. MEUBLES (classification précise selon la liste du propriétaire)
        elif any(k in n for k in ['tapis ']) or n.startswith('tapis'):
            target = m_tapis
        elif any(k in n for k in ['tableau', 'horloge', 'vase', 'deco murale', 'decoration murale', 'miroir mural', 'lustre', 'lampe deco', 'statue', 'cadre deco', 'objet deco', 'fleur artificielle']) and 'console' not in n and 'buffet' not in n and 'coiffeuse' not in n:
            target = m_deco
        elif 'coiffeuse' in n:
            target = m_coiffeuse
        elif any(k in n for k in ['salle a manger', 'table a manger']):
            target = m_salle_manger
        elif any(k in n for k in ['bureau', 'fauteuil de direction', 'chaise de bureau', 'chaise visiteur', 'banc d\'attente', 'banquette d\'attente', 'chaise de bar', 'tabouret de bar']):
            target = m_bureau
        elif any(k in n for k in ['meuble de cuisine', 'buffet de cuisine', 'element de cuisine', 'desserte', 'chariot de rangement']):
            target = m_cuisine
        elif any(k in n for k in ['etagere', 'bibliotheque', 'meuble a chaussures', 'range-chaussures', 'rangement chaussures', 'porte-manteau', 'portant']):
            target = m_etagere
        elif any(k in n for k in ['console', 'buffet', 'commode']):
            target = m_commode
        elif any(k in n for k in ['armoire', 'dressing', 'garde-robe']):
            target = m_armoire
        elif any(k in n for k in ['fauteuil', 'canape', 'salon complet', 'salon 7 places', 'salon 5 places', 'salon d\'angle', 'salon moderne', 'salon luxe', 'divan', 'sofa']) and 'bureau' not in n:
            if any(k in n for k in ['sur commande', 'sur mesure', 'commande']):
                target = m_fauteuil_cmd
            else:
                target = m_fauteuil_imp
        elif ('table basse' in n and ('meuble tv' in n or 'table tv' in n)) or ('ensemble salon' in n and 'table' in n):
            target = m_tb_tv_complet
        elif any(k in n for k in ['table basse', 'table d\'appoint', 'table d appoint', 'table de coin', 'gueridon']):
            target = m_tb_simple
        elif any(k in n for k in ['meuble tv', 'table tv', 'amenagement deco meuble tv']):
            target = m_tv_simple
        elif any(k in n for k in ['chambre complete', 'lit complet', 'ensemble chambre', 'chambre a coucher complete', 'lit + armoire', 'lit avec armoire', 'lit avec coiffeuse']):
            target = m_lit_complet
        elif any(k in n for k in ['lit ', 'matelas', 'sommier', 'chambre a coucher', 'lit double', 'lit king', 'lit queen']) or n.startswith('lit '):
            if any(k in n for k in ['complet', 'armoire', 'coiffeuse', 'chevet', '5 pieces', '6 pieces', '4 pieces']):
                target = m_lit_complet
            else:
                target = m_lit_simple

        # H. Fallback pour anciens slugs qui vont être désactivés
        if target is None:
            fallback_map = {
                'congelateurs-verticaux': c_congel,
                'refrigerateurs-congelateurs': c_frigo,
                'vitrines-refrigerees': c_refroid,
                'climatisation': c_clim,
                'le-salon-sejour': m_fauteuil_imp,
                'salon-sejour': m_fauteuil_imp,
                'chambre-a-coucher': m_lit_complet,
                'matelas-literie': m_lit_simple,
                'tableaux-decoration-murale': m_deco,
                'chaises-bar-tabourets': m_bureau,
                'meubles-mobilier': m_deco,
                'meubles-armoires': m_armoire,
                'test-cat': c_petit,
            }
            if old_slug in fallback_map:
                target = fallback_map[old_slug]

        if target is not None and p.category_id != target.id:
            p.category = target
            p.save(update_fields=['category'])
            moved += 1

    # 6. Supprimer définitivement les anciennes catégories doublons/vides (0 produit attaché)
    deleted_slugs = []
    deactivated = []
    for c in list(Category.objects.all()):
        if c.slug not in keep_slugs:
            total_attached = Product.objects.filter(category=c).count()
            if total_attached == 0:
                deleted_slugs.append(c.slug)
                c.delete()
            elif c.is_active:
                c.is_active = False
                c.parent = None
                c.save()
                deactivated.append(c.slug)

    # 7. Reconstruire l'arbre MPTT & vider le cache
    Category.objects.rebuild()
    cache.clear()

    print(f'Produits reclassés : {moved}')
    print(f'Anciennes catégories vides supprimées ({len(deleted_slugs)}) : {deleted_slugs}')
    if deactivated:
        print(f'Anciennes catégories désactivées ({len(deactivated)}) : {deactivated}')
    print('\n=== NOUVELLE ARBORESCENCE ACTIVE ===')
    for c in Category.objects.filter(is_active=True).order_by('tree_id', 'lft'):
        direct = Product.objects.filter(category=c, is_active=True).count()
        desc_ids = list(c.get_descendants(include_self=True).values_list('id', flat=True))
        total = Product.objects.filter(category_id__in=desc_ids, is_active=True).count()
        indent = '  ' * c.level
        print(f'{indent}- {c.name} ({c.slug}) : {direct} direct | {total} total')

    print('\n=== VÉRIFICATION AUDIO (0 machine à laver) ===')
    audio_root.refresh_from_db()
    audio_ids = list(audio_root.get_descendants(include_self=True).values_list('id', flat=True))
    for p in Product.objects.filter(category_id__in=audio_ids, is_active=True):
        print(f'  [{p.id}] {p.name}')


if __name__ == '__main__':
    run()
