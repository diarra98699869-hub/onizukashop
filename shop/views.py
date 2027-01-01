"""
ONIZUKA SHOP - Views du shop
homepage, catalog, product_detail, search, category
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.core.cache import cache
from django.db.models import Q, Avg, Count, Min, Max
from django.http import JsonResponse, HttpResponse, Http404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django_htmx.http import trigger_client_event

from shop.models import Product, Category, Brand, Review, ProductImage
from orders.models import Cart, CartItem

import django_filters


# ---------------------------------------------------------------------------
# Filtres
# ---------------------------------------------------------------------------

class ProductFilter(django_filters.FilterSet):
    prix_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte', label='Prix min')
    prix_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte', label='Prix max')
    marque = django_filters.ModelMultipleChoiceFilter(
        field_name='brand',
        queryset=Brand.objects.filter(is_active=True),
        label='Marque',
    )
    en_promo = django_filters.BooleanFilter(
        field_name='sale_price', lookup_expr='isnull', exclude=True, label='En promo'
    )
    en_stock = django_filters.BooleanFilter(method='filter_stock', label='En stock')
    tri = django_filters.OrderingFilter(
        fields=(
            ('price', 'prix_asc'),
            ('-price', 'prix_desc'),
            ('-created_at', 'nouveautes'),
            ('name', 'nom'),
        ),
        field_name='tri',
        label='Trier par',
    )

    class Meta:
        model = Product
        fields = ['prix_min', 'prix_max', 'marque', 'en_promo']

    def filter_stock(self, queryset, name, value):
        if value:
            return queryset.filter(stock__gt=0)
        return queryset


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def get_or_create_cart(request):
    """Recupere ou cree le panier pour l'utilisateur / la session de maniere ultra-robuste et atomique."""
    if hasattr(request, 'user') and request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)

        # Fusionner panier session (via cart_id stocke en session ou session_key)
        session_cart_id = request.session.get('cart_id') if hasattr(request, 'session') else None
        session_carts = []

        if session_cart_id:
            c = Cart.objects.filter(id=session_cart_id).exclude(id=cart.id).first()
            if c and c not in session_carts:
                session_carts.append(c)

        if hasattr(request, 'session') and request.session.session_key:
            for sc in Cart.objects.filter(session_key=request.session.session_key).exclude(id=cart.id):
                if sc not in session_carts:
                    session_carts.append(sc)

        for sc in session_carts:
            for item in sc.items.select_related('product').all():
                cart_item, created = CartItem.objects.get_or_create(
                    cart=cart, product=item.product,
                    defaults={'quantity': item.quantity}
                )
                if not created:
                    cart_item.quantity += item.quantity
                    cart_item.save(update_fields=['quantity'])
            sc.delete()

        if hasattr(request, 'session'):
            request.session['cart_id'] = cart.id
        return cart

    # Utilisateur anonyme
    session_key = None
    if hasattr(request, 'session'):
        if not request.session.session_key:
            try:
                request.session.save()
            except Exception:
                pass
        session_key = request.session.session_key

    # Verifier si un cart_id valide existe deja en session
    cart = None
    if hasattr(request, 'session'):
        session_cart_id = request.session.get('cart_id')
        if session_cart_id:
            cart = Cart.objects.filter(id=session_cart_id, user__isnull=True).first()

    if not cart and session_key:
        cart = Cart.objects.filter(session_key=session_key).first()

    if not cart:
        if not session_key:
            import uuid
            session_key = uuid.uuid4().hex[:32]
        try:
            cart, _ = Cart.objects.get_or_create(session_key=session_key)
        except Exception:
            cart = Cart.objects.filter(session_key=session_key).first()
            if not cart:
                import uuid
                cart = Cart.objects.create(session_key=uuid.uuid4().hex[:32])

    if hasattr(request, 'session'):
        request.session['cart_id'] = cart.id

    return cart




# ---------------------------------------------------------------------------
# Homepage (Architecture Marketplace Mobile-First & Flux Dynamique HTMX)
# ---------------------------------------------------------------------------

def home(request):
    in_stock_q = Q(is_active=True, status='active') & (Q(track_stock=False) | Q(stock__gt=0))

    # Filtrage dynamique du flux "Découverte" (onglets HTMX + bouton Voir plus)
    active_tab = request.GET.get('tab', 'tous').strip()
    feed_qs = Product.objects.filter(is_active=True).select_related('brand', 'category').prefetch_related('images')

    if active_tab == 'promos':
        feed_qs = feed_qs.filter(sale_price__isnull=False).order_by('-is_featured', '-created_at')
    elif active_tab == 'nouveautes':
        feed_qs = feed_qs.order_by('-created_at')
    elif active_tab and active_tab != 'tous':
        cat_obj = Category.objects.filter(slug=active_tab, is_active=True).first()
        if cat_obj:
            descendants = cat_obj.get_descendants(include_self=True)
            feed_qs = feed_qs.filter(category__in=descendants).order_by('-is_featured', '-created_at')
        else:
            feed_qs = feed_qs.order_by('-is_featured', '-created_at')
    else:
        # Onglet 'Tous' : Entrelacement diversifié et équilibré des produits réels d'Onizuka Shop
        # Permet de voir un panaché riche (Vitrines, Congélateurs coffres, Congélateurs verticaux, Climatiseurs)
        from django.db.models import Case, When
        from collections import defaultdict
        from itertools import zip_longest

        interleaved_ids = cache.get('home_interleaved_ids_v2')
        if interleaved_ids is None:
            all_active_meta = list(Product.objects.filter(is_active=True).values_list(
                'id', 'category__slug', 'category__parent__slug', 'is_featured', 'created_at'
            ).order_by('-is_featured', '-created_at'))

            # Familles diversifiées pour que la page d'accueil mélange TOUS les univers dès les premières lignes
            family_order = [
                'climatiseurs',
                'jouets_enfants',
                'froid_frigos',
                'meubles_maison',
                'televiseurs',
                'audio_enceintes',
                'solaire_batteries',
                'petit_electromenager',
                'montres_coffrets',
                'ventilateurs_air',
                'securite_cameras',
                'consoles_gaming',
                'sanitaire',
            ]
            by_family = {k: [] for k in family_order}
            other_families = defaultdict(list)

            for pid, c_slug, p_slug, is_feat, c_date in all_active_meta:
                if c_slug == 'jouets-enfants':
                    by_family['jouets_enfants'].append(pid)
                elif c_slug == 'montres-connectees-coffrets':
                    by_family['montres_coffrets'].append(pid)
                elif c_slug == 'consoles-jeux-video':
                    by_family['consoles_gaming'].append(pid)
                elif 'clim' in c_slug or (p_slug and 'clim' in p_slug):
                    by_family['climatiseurs'].append(pid)
                elif c_slug in ('ventilateurs', 'refroidisseur'):
                    by_family['ventilateurs_air'].append(pid)
                elif c_slug in ('refrigerateurs-combines', 'congelateurs-horizontaux', 'fontaine-distributeur-eau'):
                    by_family['froid_frigos'].append(pid)
                elif c_slug in ('petit-electromenager', 'cuisinieres-cuisson', 'lave-linge-seche-linge', 'stabilisateur'):
                    by_family['petit_electromenager'].append(pid)
                elif 'tele' in c_slug or 'tv' in c_slug or p_slug == 'televiseurs':
                    by_family['televiseurs'].append(pid)
                elif p_slug == 'audio-enceintes-bluetooth' or c_slug == 'audio-enceintes-bluetooth':
                    by_family['audio_enceintes'].append(pid)
                elif c_slug == 'energie-solaire-batteries':
                    by_family['solaire_batteries'].append(pid)
                elif c_slug in ('cameras-videosurveillance', 'coffres-forts-haute-securite') or p_slug == 'maison-protection':
                    by_family['securite_cameras'].append(pid)
                elif p_slug == 'meubles-maison' or c_slug == 'meubles-maison':
                    by_family['meubles_maison'].append(pid)
                elif c_slug == 'sanitaire-chauffe-eau':
                    by_family['sanitaire'].append(pid)
                else:
                    other_families[c_slug].append(pid)

            all_buckets = [by_family[k] for k in family_order if by_family[k]]
            all_buckets.extend(other_families.values())

            interleaved_ids = []
            for pids in zip_longest(*all_buckets):
                for pid in pids:
                    if pid is not None:
                        interleaved_ids.append(pid)
            cache.set('home_interleaved_ids_v2', interleaved_ids, 600)

        if interleaved_ids:
            capped_ids = interleaved_ids[:40]
            preserved_order = Case(*[When(pk=pk, then=pos) for pos, pk in enumerate(capped_ids)])
            feed_qs = feed_qs.filter(id__in=capped_ids).order_by(preserved_order)
        else:
            feed_qs = feed_qs.order_by('-is_featured', '-created_at')

    # Plafonner strictement la page d'accueil à 40 produits maximum (le reste est dans /catalogue/)
    HOME_FEED_LIMIT = 40
    feed_qs = feed_qs[:HOME_FEED_LIMIT]

    feed_paginator = Paginator(feed_qs, 20)
    feed_page = feed_paginator.get_page(request.GET.get('page', 1))

    # Requête partielle HTMX (changement d'onglet ou bouton "Voir plus")
    if request.htmx or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        append_mode = request.GET.get('append') == '1'
        return render(request, 'shop/partials/home_feed.html', {
            'feed_products': feed_page,
            'active_tab': active_tab,
            'append_mode': append_mode,
            'total_active_products': Product.objects.filter(is_active=True).count(),
        })

    # Sections d'accueil mises en cache 10 min (élimine ~15 requêtes SQL par visiteur)
    cached_sections = cache.get('home_cached_sections_v5')
    if cached_sections is None:
        # Hero multi-univers : garantit que nos univers les plus recherchés à Bamako
        # (Climatiseurs, Jouets & Enfants, Ventilateurs, Frigos, Smart TV, Meubles Luxe, Sécurité/Solaire)
        # sont TOUJOURS mis en avant dès le premier écran.
        hero_universes = [
            ('climatiseurs', 'Climatisation'),
            ('jouets-enfants', 'Jouets & Enfants'),
            ('ventilateurs', 'Humidificateurs & Air'),
            ('refrigerateurs-combines', 'Froid & Frigos'),
            ('smart-tv-grands-ecrans', 'Smart TV 4K'),
            ('buffets-commodes', 'Meubles Luxe'),
            ('cameras-videosurveillance', 'Sécurité'),
        ]
        hero_products = []
        hero_seen_ids = set()
        for u_slug, _ in hero_universes:
            u_cat = Category.objects.filter(slug=u_slug, is_active=True).first()
            if not u_cat:
                continue
            desc_ids = list(u_cat.get_descendants(include_self=True).values_list('id', flat=True))
            cand = Product.objects.filter(
                in_stock_q, price__gt=0, images__isnull=False, category_id__in=desc_ids
            ).exclude(id__in=hero_seen_ids).select_related('brand', 'category').prefetch_related('images').distinct().order_by('-is_featured', '-created_at').first()
            if cand:
                hero_products.append(cand)
                hero_seen_ids.add(cand.id)

        hero_candidates = list(Product.objects.filter(
            in_stock_q, price__gt=0, images__isnull=False
        ).select_related('brand', 'category').prefetch_related('images').distinct().order_by('-is_featured', '-created_at')[:60])
        if len(hero_products) < 6:
            seen_families = {hp.category_id for hp in hero_products}
            for hp in hero_candidates:
                if hp.id not in hero_seen_ids and (hp.category_id not in seen_families or len(hero_products) < 6):
                    seen_families.add(hp.category_id)
                    hero_seen_ids.add(hp.id)
                    hero_products.append(hp)
                if len(hero_products) >= 6:
                    break

        # Univers Phares (6 cartes d'exploration qui éveillent la curiosité & boostent le SEO IA)
        spotlight_specs = [
            {
                'slug': 'climatiseurs',
                'title': 'Climatiseurs & Splits',
                'tagline': 'Inverter, Dual Inverter & éco-énergie',
                'badge': 'Froid Express',
                'accent': 'from-sky-500/15 to-cyan-500/5 border-sky-200/80',
                'badge_cls': 'bg-sky-600 text-white',
            },
            {
                'slug': 'refroidisseur',
                'title': 'Refroidisseurs & Humidificateurs',
                'tagline': 'Rafraîchisseurs, humidificateurs & vitrines froides',
                'badge': 'Anti-Chaleur',
                'accent': 'from-teal-500/15 to-emerald-500/5 border-teal-200/80',
                'badge_cls': 'bg-teal-600 text-white',
            },
            {
                'slug': 'congelateurs-horizontaux',
                'title': 'Congélateurs & Frigos',
                'tagline': 'Coffres, verticaux, solaires & combinés',
                'badge': 'Froid Garanti',
                'accent': 'from-indigo-500/15 to-blue-500/5 border-indigo-200/80',
                'badge_cls': 'bg-indigo-600 text-white',
            },
            {
                'slug': 'televiseurs',
                'title': 'Smart TV 4K & Audio',
                'tagline': 'Grands écrans 43" à 85" & baffles Party Box',
                'badge': 'High-Tech',
                'accent': 'from-violet-500/15 to-purple-500/5 border-violet-200/80',
                'badge_cls': 'bg-violet-600 text-white',
            },
            {
                'slug': 'meubles-maison',
                'title': 'Meubles & Déco Luxe',
                'tagline': 'Salons marbre, consoles miroir LED & chambres',
                'badge': 'Nouvelle Collection',
                'accent': 'from-amber-500/15 to-yellow-500/5 border-amber-200/80',
                'badge_cls': 'bg-amber-500 text-slate-950',
            },
            {
                'slug': 'maison-protection',
                'title': 'Caméras, Solaire & Sécurité',
                'tagline': 'Kits 4 à 8 caméras, coffres-forts & solaire',
                'badge': 'Protection Pro',
                'accent': 'from-slate-500/15 to-zinc-500/5 border-slate-300/80',
                'badge_cls': 'bg-slate-900 text-amber-400',
            },
            {
                'slug': 'jouets-enfants',
                'title': 'Jouets & Enfants',
                'tagline': 'Drones, voitures RC, chiens robots & éveil bébé',
                'badge': 'Nouveau Rayon',
                'accent': 'from-rose-500/15 to-pink-500/5 border-rose-200/80',
                'badge_cls': 'bg-rose-600 text-white',
            },
            {
                'slug': 'montres-connectees-coffrets',
                'title': 'Montres & Coffrets Cadeaux',
                'tagline': 'Smartwatch Ultra, coffrets 3-en-1 & écouteurs',
                'badge': 'Idées Cadeaux',
                'accent': 'from-orange-500/15 to-amber-500/5 border-orange-200/80',
                'badge_cls': 'bg-orange-600 text-white',
            },
        ]
        spotlight_universes = []
        for spec in spotlight_specs:
            cat_obj = Category.objects.filter(slug=spec['slug'], is_active=True).first()
            if not cat_obj:
                continue
            desc_ids = list(cat_obj.get_descendants(include_self=True).values_list('id', flat=True))
            qs_u = Product.objects.filter(is_active=True, category_id__in=desc_ids)
            cnt = qs_u.count()
            if cnt == 0:
                continue
            agg = qs_u.filter(price__gt=0).aggregate(min_p=Min('price'))
            sample_img = ProductImage.objects.filter(
                product__is_active=True, product__category_id__in=desc_ids
            ).order_by('-is_primary', '-product__is_featured', '-product__created_at').values_list('image', flat=True).first()
            from django.conf import settings as dj_settings
            spotlight_universes.append({
                'title': spec['title'],
                'tagline': spec['tagline'],
                'badge': spec['badge'],
                'accent': spec['accent'],
                'badge_cls': spec['badge_cls'],
                'url': cat_obj.get_absolute_url(),
                'count': cnt,
                'min_price': agg['min_p'],
                'thumb_url': f"{dj_settings.MEDIA_URL}{sample_img}" if sample_img else '',
            })

        # Offres Flash / SuperDeals, Meilleures Ventes & Nouveaux Arrivages :
        # Toujours avec prix affiché (price__gt=0), diversifiés par catégorie et sans doublons entre les 2 blocs !
        sale_products = list(Product.objects.filter(
            in_stock_q, price__gt=0, sale_price__isnull=False
        ).select_related('brand', 'category').prefetch_related('images').order_by('-created_at')[:10])

        featured_pool = list(Product.objects.filter(
            in_stock_q, price__gt=0, is_featured=True, images__isnull=False
        ).select_related('brand', 'category').prefetch_related('images').distinct().order_by('-created_at')[:40])

        new_pool = list(Product.objects.filter(
            in_stock_q, price__gt=0, images__isnull=False
        ).select_related('brand', 'category').prefetch_related('images').distinct().order_by('-created_at')[:40])

        def pick_diverse(pool, target, exclude_ids=None):
            exclude_ids = set(exclude_ids or ())
            chosen = []
            used_cats = set()
            for p in pool:
                if p.id in exclude_ids:
                    continue
                if p.category_id not in used_cats:
                    chosen.append(p)
                    used_cats.add(p.category_id)
                    exclude_ids.add(p.id)
                if len(chosen) >= target:
                    break
            if len(chosen) < target:
                for p in pool:
                    if p.id not in exclude_ids:
                        chosen.append(p)
                        exclude_ids.add(p.id)
                    if len(chosen) >= target:
                        break
            return chosen

        # Pool diversifié (1 par catégorie à tour de rôle) pour éviter d'aligner 5 produits identiques
        diverse_pool = []
        pool_by_cat = defaultdict(list)
        for cand in hero_candidates:
            pool_by_cat[cand.category_id].append(cand)
        for group in zip_longest(*pool_by_cat.values()):
            for item in group:
                if item is not None:
                    diverse_pool.append(item)

        def fill_up_to(items, target, exclude_ids=None):
            if len(items) >= target:
                return items[:target]
            seen = {p.id for p in items} | set(exclude_ids or ())
            extras = [p for p in diverse_pool if p.id not in seen]
            if len(items) + len(extras) < target:
                more = list(Product.objects.filter(in_stock_q, price__gt=0).exclude(
                    id__in=seen | {p.id for p in extras}
                ).select_related('brand', 'category').prefetch_related('images')[:target])
                extras.extend(more)
            return (items + extras)[:target]

        sale_products = fill_up_to(sale_products, 6)
        featured_products = pick_diverse(featured_pool, 6)
        featured_products = fill_up_to(featured_products, 6)
        featured_ids = {p.id for p in featured_products[:3]}
        new_products = pick_diverse(new_pool, 6, exclude_ids=featured_ids)
        new_products = fill_up_to(new_products, 6, exclude_ids=featured_ids)

        # Catégories actives réelles pour la colonne latérale et les onglets (avec compteur produits exact)
        root_categories = list(Category.objects.filter(
            is_active=True, products__is_active=True
        ).annotate(
            active_count=Count('products', filter=Q(products__is_active=True), distinct=True)
        ).order_by('order', 'name'))

        # Associer une image représentative à chaque catégorie en 1 requête ultra-légère (sans charger 442 objets)
        from django.conf import settings as dj_settings
        cat_ids = [c.id for c in root_categories]
        cat_thumb_map = {}
        for cid, img_path in ProductImage.objects.filter(
            product__is_active=True, product__category_id__in=cat_ids
        ).order_by('-is_primary', '-product__is_featured', '-product__created_at').values_list('product__category_id', 'image'):
            if cid not in cat_thumb_map and img_path:
                cat_thumb_map[cid] = f"{dj_settings.MEDIA_URL}{img_path}"
                if len(cat_thumb_map) >= len(cat_ids):
                    break

        for cat in root_categories:
            if cat.image:
                cat.thumb_url = cat.image.url
            else:
                cat.thumb_url = cat_thumb_map.get(cat.id, '')

        brands = list(Brand.objects.filter(is_active=True, products__is_active=True).distinct().order_by('name')[:16])
        total_active_products = Product.objects.filter(is_active=True).count()

        # Produits sur commande / Prix sur demande (écrin prestige dédié sur la page d'accueil)
        custom_order_products = list(
            Product.objects.filter(
                is_active=True, images__isnull=False
            ).filter(
                Q(price=0) | Q(category__slug='fauteuil-sur-commande')
            ).select_related('brand', 'category').prefetch_related('images').distinct().order_by('-created_at')[:8]
        )

        # Produits avec démonstration vidéo
        video_products = list(
            Product.objects.filter(is_active=True)
            .filter(Q(video_file__isnull=False) & ~Q(video_file='') | ~Q(video_url=''))
            .select_related('brand', 'category')
            .prefetch_related('images')
            .order_by('-is_featured', '-created_at')[:8]
        )

        cached_sections = {
            'hero_products': hero_products,
            'spotlight_universes': spotlight_universes,
            'featured_products': featured_products,
            'new_products': new_products,
            'sale_products': sale_products,
            'custom_order_products': custom_order_products,
            'video_products': video_products,
            'root_categories': root_categories,
            'brands': brands,
            'total_active_products': total_active_products,
        }
        cache.set('home_cached_sections_v5', cached_sections, 600)

    hero_products = cached_sections['hero_products']
    spotlight_universes = cached_sections['spotlight_universes']
    featured_products = cached_sections['featured_products']
    new_products = cached_sections['new_products']
    sale_products = cached_sections['sale_products']
    custom_order_products = cached_sections['custom_order_products']
    video_products = cached_sections['video_products']
    root_categories = cached_sections['root_categories']
    brands = cached_sections['brands']
    total_active_products = cached_sections['total_active_products']

    # Produits vus récemment (session)
    recent_ids = [int(pid) for pid in (request.session.get('recently_viewed') or []) if str(pid).isdigit()][:8]
    recently_viewed_products = []
    if recent_ids:
        rv_map = {
            p.id: p for p in Product.objects.filter(id__in=recent_ids, is_active=True)
            .select_related('brand', 'category').prefetch_related('images')
        }
        recently_viewed_products = [rv_map[i] for i in recent_ids if i in rv_map]

    context = {
        'hero_products': hero_products,
        'spotlight_universes': spotlight_universes,
        'featured_products': featured_products,
        'new_products': new_products,
        'sale_products': sale_products,
        'custom_order_products': custom_order_products,
        'video_products': video_products,
        'recently_viewed_products': recently_viewed_products,
        'feed_products': feed_page,
        'active_tab': active_tab,
        'root_categories': root_categories,
        'brands': brands,
        'total_active_products': total_active_products,
        'page_title': 'Onizuka Shop • Climatiseurs, Humidificateurs, Électroménager, TV & Meubles à Bamako (Mali)',
        'meta_description': (
            f"Onizuka Shop au Grand Marché de Bamako (Dibidani) : plus de {total_active_products} produits en stock — "
            "Climatiseurs Inverter, Humidificateurs & Rafraîchisseurs d'air, Réfrigérateurs, Congélateurs, Smart TV 4K, "
            "Meubles de luxe, Caméras de surveillance et Énergie Solaire. Prix en FCFA, livraison 24h, Orange Money, Wave & paiement à la livraison."
        ),
    }
    return render(request, 'shop/home.html', context)


# ---------------------------------------------------------------------------
# Helpers Filtres Intelligents Multi-Rayons (Électro, Meubles, Déco, etc.)
# ---------------------------------------------------------------------------

BUDGET_BRACKETS = [
    ('lt100k', 'Moins de 100 000 F', None, 100000),
    ('100k_300k', '100k – 300k F', 100000, 300000),
    ('300k_600k', '300k – 600k F', 300000, 600000),
    ('gt600k', '600 000 F et +', 600000, None),
]


def _get_smart_chips_for_category(category, base_qs):
    """Génère dynamiquement des puces de filtrage pertinentes selon l'univers (Meubles, Déco, Clim, Frigo, TV, etc.)."""
    presets = []
    cat_key = f"{category.slug} {category.name}".lower() if category else ''
    if any(k in cat_key for k in ('clim', 'split')):
        presets = ['1 CV', '1.5 CV', '2 CV', '3 CV', 'Inverter', '9000 BTU', '12000 BTU', '18000 BTU']
    elif any(k in cat_key for k in ('frigo', 'refrig', 'congel')):
        presets = ['No Frost', 'Combiné', '2 Portes', 'Américain', 'Inverter', 'Vitrine']
    elif any(k in cat_key for k in ('tele', 'tv', 'image')):
        presets = ['32"', '43"', '50"', '55"', '65"', '75"', '85"', '4K', 'Smart TV', 'Google TV', 'webOS']
    elif any(k in cat_key for k in ('meuble', 'mobilier', 'armoire', 'salon', 'literie')):
        presets = ['2 Portes', '3 Portes', 'Miroir', 'Penderie', 'Bois Marron', 'Blanc', 'Acajou', 'Bicolore', 'Salon', 'Armoire']
    elif any(k in cat_key for k in ('deco', 'luminaire', 'lustre', 'tapis')):
        presets = ['Lustre', 'LED', 'Tapis', 'Tableau', 'Miroir', 'Rideau', 'Doré', 'Moderne']
    elif any(k in cat_key for k in ('cuisin', 'four', 'petit')):
        presets = ['4 Feux', '5 Feux', 'Inox', 'Four', 'Mixeur', 'Micro-ondes']
    else:
        presets = ['Inverter', 'No Frost', '4K', 'Salon', 'Lustre', 'Inox']

    # Compléter automatiquement avec des valeurs courtes présentes dans specifications JSON
    spec_vals = []
    for specs in base_qs.exclude(specifications={}).values_list('specifications', flat=True)[:40]:
        if isinstance(specs, dict):
            for v in specs.values():
                sv = str(v).strip()
                if 2 <= len(sv) <= 18 and sv not in presets and sv not in spec_vals:
                    spec_vals.append(sv)
                    if len(spec_vals) >= 6:
                        break
        if len(spec_vals) >= 6:
            break

    # Garder uniquement les puces qui retournent au moins 1 produit dans le rayon courant (ou garder les presets utiles)
    active_chips = []
    for chip in (presets + spec_vals):
        if len(active_chips) >= 10:
            break
        exists = base_qs.filter(
            Q(name__icontains=chip) |
            Q(short_description__icontains=chip) |
            Q(description__icontains=chip) |
            Q(specifications__icontains=chip)
        ).exists()
        if exists and chip not in active_chips:
            active_chips.append(chip)
    return active_chips


def _apply_smart_catalog_filters(request, qs):
    """Applique les filtres rapides (budget 1-clic, vidéo, éco/solaire, mot-clé technique/matière)."""
    budget = (request.GET.get('budget') or '').strip()
    for code, _lbl, bmin, bmax in BUDGET_BRACKETS:
        if budget == code:
            if bmin is not None:
                qs = qs.filter(price__gte=bmin)
            if bmax is not None:
                qs = qs.filter(price__lte=bmax)
            break

    if request.GET.get('avec_video') == 'true':
        qs = qs.filter(Q(video_file__isnull=False) & ~Q(video_file='') | ~Q(video_url=''))

    if request.GET.get('eco_solaire') == 'true':
        qs = qs.filter(is_eco_solar=True)

    tag = (request.GET.get('tag') or '').strip()
    if tag:
        qs = qs.filter(
            Q(name__icontains=tag) |
            Q(short_description__icontains=tag) |
            Q(description__icontains=tag) |
            Q(specifications__icontains=tag)
        )
    return qs


# ---------------------------------------------------------------------------
# Catalogue
# ---------------------------------------------------------------------------

def catalog(request):
    """Catalogue general multi-univers avec filtres intelligents et pagination"""
    products_qs = Product.objects.filter(
        is_active=True
    ).select_related('brand', 'category').prefetch_related('images').order_by('-created_at')

    smart_chips = _get_smart_chips_for_category(None, products_qs)
    f = ProductFilter(request.GET, queryset=products_qs)
    products_filtered = _apply_smart_catalog_filters(request, f.qs)

    sort = request.GET.get('tri', 'nouveautes')
    sort_map = {
        'prix_asc': 'price',
        'prix_desc': '-price',
        'nouveautes': '-created_at',
        'nom': 'name',
        'promo': '-sale_price',
    }
    products_filtered = products_filtered.order_by(sort_map.get(sort, '-created_at'))

    paginator = Paginator(products_filtered, 24)
    page_obj = paginator.get_page(request.GET.get('page'))

    price_range = products_qs.aggregate(min_p=Min('price'), max_p=Max('price'))
    brands = Brand.objects.filter(is_active=True, products__is_active=True).distinct()
    all_categories = Category.objects.filter(parent__isnull=True, is_active=True).order_by('order', 'name')

    context = {
        'products': page_obj,
        'filter': f,
        'brands': brands,
        'all_categories': all_categories,
        'smart_chips': smart_chips,
        'budget_brackets': BUDGET_BRACKETS,
        'selected_budget': request.GET.get('budget', ''),
        'selected_tag': request.GET.get('tag', ''),
        'selected_brands': request.GET.getlist('marque'),
        'price_min': price_range['min_p'] or 0,
        'price_max': price_range['max_p'] or 10000000,
        'total_count': products_filtered.count(),
        'sort': sort,
        'append_mode': request.GET.get('append') == '1',
        'page_title': 'Boutique Électroménager & Meubles à Bamako | ONIZUKA SHOP',
        'meta_description': 'Boutique officielle au Grand Marché de Bamako (Dibidani). Climatiseurs, réfrigérateurs, Smart TV et meubles avec garantie et livraison rapide.',
    }

    if request.htmx:
        if request.GET.get('append') == '1':
            return render(request, 'shop/partials/product_grid.html', context)
        return render(request, 'shop/partials/catalog_workspace.html', context)
    return render(request, 'shop/catalog.html', context)


# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Categorie (avec redirections 301 SEO pour tous les anciens slugs indexés)
# ---------------------------------------------------------------------------

LEGACY_CATEGORY_REDIRECTS = {
    'refrigerateurs-congelateurs': 'refrigerateurs-combines',
    'refrigerateurs': 'refrigerateurs-combines',
    'refrigerateur': 'refrigerateurs-combines',
    'frigos': 'refrigerateurs-combines',
    'congelateurs': 'congelateurs-horizontaux',
    'congelateur': 'congelateurs-horizontaux',
    'congelateurs-verticaux': 'congelateurs-horizontaux',
    'climatisation': 'climatiseurs',
    'climatisation-froid': 'climatiseurs',
    'climatisation-ventilation': 'climatiseurs',
    'froid-conservation': 'climatiseurs',
    'refroidisseurs': 'refroidisseur',
    'humidificateurs': 'refroidisseur',
    'lavage': 'lave-linge-seche-linge',
    'lavage-entretien': 'lave-linge-seche-linge',
    'machines-a-laver': 'lave-linge-seche-linge',
    'lave-linge': 'lave-linge-seche-linge',
    'stabilisateurs': 'stabilisateur',
    'regulateurs': 'stabilisateur',
    'fontaines': 'fontaine-distributeur-eau',
    'fontaines-eau': 'fontaine-distributeur-eau',
    'distributeurs-eau': 'fontaine-distributeur-eau',
    'cuisson': 'cuisinieres-cuisson',
    'cuisine-cuisson': 'cuisinieres-cuisson',
    'cuisinieres': 'cuisinieres-cuisson',
    'electromenager': 'electromenager-cuisine',
    'meubles': 'meubles-maison',
    'meubles-mobilier': 'meubles-maison',
    'mobilier': 'meubles-maison',
    'salon-sejour': 'meubles-maison',
    'chambre-literie': 'lits-complet',
    'salons-fauteuils': 'fauteuil-importe',
    'fauteuils': 'fauteuil-importe',
    'canapes': 'fauteuil-importe',
    'salons': 'fauteuil-importe',
    'tables-basses': 'table-basse-simple',
    'table-basse': 'table-basse-simple',
    'meubles-tv': 'table-tv-simple',
    'tables-tv': 'table-tv-simple',
    'lits': 'lits-complet',
    'lits-matelas': 'lits-complet',
    'chambres': 'lits-complet',
    'armoires': 'armoires-dressings',
    'dressings': 'armoires-dressings',
    'commodes': 'buffets-commodes',
    'buffets': 'buffets-commodes',
    'consoles': 'buffets-commodes',
    'etageres': 'etagere-de-rangement',
    'rangement': 'etagere-de-rangement',
    'decoration': 'materiel-decoratif',
    'deco': 'materiel-decoratif',
    'lustres': 'materiel-decoratif',
    'luminaires': 'materiel-decoratif',
    'bureaux': 'bureaux-salons-attente',
    'chaises-bureau': 'bureaux-salons-attente',
    'tv': 'televiseurs',
    'tv-audio': 'televiseurs',
    'tv-audio-video': 'televiseurs',
    'televisions': 'televiseurs',
    'audio': 'audio-enceintes-bluetooth',
    'enceintes': 'audio-enceintes-bluetooth',
    'baffles': 'audio-enceintes-bluetooth',
    'solaire': 'energie-solaire-batteries',
    'energie-solaire': 'energie-solaire-batteries',
    'batteries': 'energie-solaire-batteries',
    'securite': 'maison-protection',
    'sanitaire': 'sanitaire-chauffe-eau',
    'douches': 'sanitaire-chauffe-eau',
    'salle-de-bain': 'sanitaire-chauffe-eau',
    'loisirs': 'sports-velos-loisirs',
    'jeux-video': 'consoles-jeux-video',
}


def category_detail(request, slug):
    """Produits d'une categorie (et sous-categories) avec filtres métier dynamiques et 301 SEO"""
    category = Category.objects.filter(slug=slug, is_active=True).first()
    if not category:
        target_slug = LEGACY_CATEGORY_REDIRECTS.get(slug.lower())
        if not target_slug:
            s_low = slug.lower()
            if 'refrigerat' in s_low or 'frigo' in s_low:
                target_slug = 'refrigerateurs-combines'
            elif 'congel' in s_low:
                target_slug = 'congelateurs-horizontaux'
            elif 'clim' in s_low:
                target_slug = 'climatiseurs'
            elif 'lave' in s_low or 'machine' in s_low:
                target_slug = 'lave-linge-seche-linge'
            elif 'meuble' in s_low or 'salon' in s_low or 'fauteuil' in s_low:
                target_slug = 'meubles-maison'
            elif 'tv' in s_low or 'tele' in s_low:
                target_slug = 'televiseurs'
            elif 'solaire' in s_low or 'batterie' in s_low:
                target_slug = 'energie-solaire-batteries'
        if target_slug:
            target_cat = Category.objects.filter(slug=target_slug, is_active=True).first()
            if target_cat:
                url = target_cat.get_absolute_url()
                qs = request.META.get('QUERY_STRING')
                if qs:
                    url = f"{url}?{qs}"
                return redirect(url, permanent=True)
        category = get_object_or_404(Category, slug=slug, is_active=True)
    descendants = category.get_descendants(include_self=True)

    products_qs = Product.objects.filter(
        is_active=True, category__in=descendants
    ).select_related('brand', 'category').prefetch_related('images')

    smart_chips = _get_smart_chips_for_category(category, products_qs)
    f = ProductFilter(request.GET, queryset=products_qs)
    products_filtered = _apply_smart_catalog_filters(request, f.qs)

    sort = request.GET.get('tri', 'nouveautes')
    sort_map = {
        'prix_asc': 'price',
        'prix_desc': '-price',
        'nouveautes': '-created_at',
        'nom': 'name',
    }
    products_filtered = products_filtered.order_by(sort_map.get(sort, '-created_at'))

    paginator = Paginator(products_filtered, 24)
    page_obj = paginator.get_page(request.GET.get('page'))

    price_range = products_qs.aggregate(min_p=Min('price'), max_p=Max('price'))
    brands = Brand.objects.filter(
        is_active=True, products__is_active=True, products__category__in=descendants
    ).distinct()
    all_categories = Category.objects.filter(parent__isnull=True, is_active=True).order_by('order', 'name')

    context = {
        'category': category,
        'products': page_obj,
        'filter': f,
        'brands': brands,
        'all_categories': all_categories,
        'smart_chips': smart_chips,
        'budget_brackets': BUDGET_BRACKETS,
        'selected_budget': request.GET.get('budget', ''),
        'selected_tag': request.GET.get('tag', ''),
        'selected_brands': request.GET.getlist('marque'),
        'price_min': price_range['min_p'] or 0,
        'price_max': price_range['max_p'] or 10000000,
        'total_count': products_filtered.count(),
        'sort': sort,
        'append_mode': request.GET.get('append') == '1',
        'breadcrumbs': list(category.get_ancestors(include_self=True)),
        'page_title': category.meta_title or f'{category.name} à Bamako | ONIZUKA SHOP',
        'meta_description': category.meta_description or f'Découvrez notre rayon {category.name} au Grand Marché de Bamako (Dibidani). Garantie officielle et livraison rapide.',
    }

    if request.htmx:
        if request.GET.get('append') == '1':
            return render(request, 'shop/partials/product_grid.html', context)
        return render(request, 'shop/partials/catalog_workspace.html', context)
    return render(request, 'shop/catalog.html', context)


# ---------------------------------------------------------------------------
# Page de lecture vidéo dédiée (Watch Page SEO pour Google Vidéos)
# ---------------------------------------------------------------------------

def video_watch(request, slug):
    """Page de lecture vidéo dédiée avec schéma VideoObject pour indexation Google Vidéos."""
    product = get_object_or_404(
        Product.objects.select_related('brand', 'category').prefetch_related('images'),
        slug=slug,
        is_active=True,
    )
    if not product.has_video:
        return redirect(product.get_absolute_url(), permanent=False)

    if product.video_file:
        video_content_url = f"{request.scheme}://{request.get_host()}{product.video_file.url}"
    else:
        video_content_url = product.video_url or ''

    other_videos = list(
        Product.objects.filter(is_active=True)
        .filter((Q(video_file__isnull=False) & ~Q(video_file='')) | ~Q(video_url=''))
        .exclude(pk=product.pk)
        .select_related('brand', 'category')
        .prefetch_related('images')
        .order_by('-created_at')[:8]
    )

    context = {
        'product': product,
        'video_content_url': video_content_url,
        'other_videos': other_videos,
        'page_title': f"Vidéo : {product.name} | ONIZUKA SHOP Bamako",
        'meta_description': (
            f"Regardez la vidéo de démonstration de {product.name} disponible chez Onizuka Shop "
            f"au Grand Marché de Bamako (Dibidani)."
        ),
    }
    return render(request, 'shop/video_watch.html', context)


# ---------------------------------------------------------------------------
# Fiche produit
# ---------------------------------------------------------------------------

def product_detail(request, slug):
    """Fiche produit complete"""
    product = get_object_or_404(
        Product.objects.select_related('brand', 'category').prefetch_related('images', 'reviews__user'),
        slug=slug, is_active=True
    )

    reviews = product.reviews.filter(is_approved=True).select_related('user').order_by('-created_at')
    avg_rating = product.get_average_rating()

    # Produits similaires (grille dense Marketplace)
    related_products = list(Product.objects.filter(
        is_active=True, category=product.category
    ).exclude(pk=product.pk).select_related('brand', 'category').prefetch_related('images')[:10])
    if len(related_products) < 6:
        seen_ids = [product.pk] + [rp.pk for rp in related_products]
        extra_related = list(Product.objects.filter(
            is_active=True
        ).exclude(pk__in=seen_ids).select_related('brand', 'category').prefetch_related('images')[:10 - len(related_products)])
        related_products.extend(extra_related)

    # L'utilisateur a-t-il deja un avis ?
    user_review = None
    can_review = False
    if request.user.is_authenticated:
        user_review = reviews.filter(user=request.user).first()
        # Verifier si l'utilisateur a achete le produit
        from orders.models import OrderItem
        has_bought = OrderItem.objects.filter(
            order__user=request.user,
            product=product,
            order__status='delivered'
        ).exists()
        can_review = has_bought and not user_review

    # Mémoriser et charger les produits "Vu récemment" (hors produit courant)
    rv_list = [int(pid) for pid in (request.session.get('recently_viewed') or []) if str(pid).isdigit()]
    other_rv_ids = [pid for pid in rv_list if pid != product.pk][:6]
    recently_viewed_products = []
    if other_rv_ids:
        rv_map = {
            p.id: p for p in Product.objects.filter(id__in=other_rv_ids, is_active=True)
            .select_related('brand', 'category').prefetch_related('images')
        }
        recently_viewed_products = [rv_map[i] for i in other_rv_ids if i in rv_map]

    new_rv = [product.pk] + [pid for pid in rv_list if pid != product.pk]
    request.session['recently_viewed'] = new_rv[:10]

    context = {
        'product': product,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'related_products': related_products,
        'recently_viewed_products': recently_viewed_products,
        'user_review': user_review,
        'can_review': can_review,
        'stars_range': range(1, 6),
        'breadcrumbs': list(product.category.get_ancestors(include_self=True)),
        'page_title': product.meta_title or f'{product.name} - Onizuka Shop',
        'meta_description': product.meta_description or product.short_description,
    }
    return render(request, 'shop/product_detail.html', context)


# ---------------------------------------------------------------------------
# Recherche & Autocomplétion Live Instantanée Multi-Mots Tolérante (HTMX)
# ---------------------------------------------------------------------------

def _build_smart_search_q(query_str):
    """
    Moteur de recherche e-commerce intelligent et tolérant aux accents / synonymes / multi-mots.
    Supporte les requêtes composées (ex: 'clim lg', 'congelateur nafa 348', 'sharp 520', 'frigo solaire').
    Chaque mot affine la recherche (ET logique entre les termes).
    """
    import re
    import unicodedata

    query_str = (query_str or '').strip()
    if not query_str:
        return Q()

    # Dictionnaire de synonymes & équivalences fréquentes à Bamako
    SYNONYMS = {
        'frigo': ['frigo', 'refrigerateur', 'réfrigérateur'],
        'frigos': ['frigo', 'refrigerateur', 'réfrigérateur'],
        'refrigerateur': ['refrigerateur', 'réfrigérateur', 'frigo'],
        'refrigerateurs': ['refrigerateurs', 'réfrigérateurs', 'frigo', 'frigos'],
        'clim': ['clim', 'climatiseur', 'climatisation', 'inverter'],
        'clims': ['clim', 'climatiseur', 'climatisation'],
        'climatiseur': ['climatiseur', 'clim', 'inverter', 'split'],
        'climatiseurs': ['climatiseurs', 'clims', 'inverter', 'split'],
        'congelo': ['congelateur', 'congélateur', 'coffre'],
        'congelos': ['congelateur', 'congélateur', 'coffre'],
        'congelateur': ['congelateur', 'congélateur', 'coffre'],
        'congelateurs': ['congelateurs', 'congélateurs', 'coffres'],
        'coffre': ['coffre', 'horizontal', 'congelateur', 'congélateur'],
        'coffres': ['coffres', 'horizontaux', 'congelateur', 'congélateur'],
        'tele': ['tele', 'télé', 'televiseur', 'téléviseur', 'tv', 'smart', '4k'],
        'teles': ['teles', 'télés', 'televiseurs', 'téléviseurs', 'tv', 'smart', '4k'],
        'tv': ['tv', 'televiseur', 'téléviseur', 'smart', 'led', '4k', 'crystal', 'uhd'],
        'televiseur': ['televiseur', 'téléviseur', 'tv', 'smart', '4k'],
        'televiseurs': ['televiseurs', 'téléviseurs', 'tv', 'smart', '4k'],
        'smart': ['smart', 'tv', 'connectee', 'connectée', 'android', 'webos', 'google tv'],
        'armoire': ['armoire', 'armoires', 'penderie', 'placard', 'dressing', 'meuble'],
        'armoires': ['armoire', 'armoires', 'penderies', 'placards', 'dressings', 'meubles'],
        'penderie': ['penderie', 'armoire', 'dressing'],
        'penderies': ['penderies', 'armoires', 'dressings'],
        'dressing': ['dressing', 'armoire', 'penderie'],
        'placard': ['placard', 'armoire'],
        'google': ['google tv', 'google', 'gtv'],
        'webos': ['webos', 'fizzen', 'lg'],
        'crystal': ['crystal', 'samsung', 'uhd', 'u8000'],
        'acajou': ['acajou', 'rouge', 'armoire'],
        'ventilo': ['ventilo', 'ventilateur'],
        'ventilos': ['ventilos', 'ventilateurs'],
        'ventilateur': ['ventilateur', 'ventilo', 'rechargeable'],
        'ventilateurs': ['ventilateurs', 'ventilos', 'rechargeables'],
        'solaire': ['solaire', 'dc', 'panneau', 'batterie'],
        'meuble': ['meuble', 'salon', 'canape', 'canapé', 'fauteuil'],
        'meubles': ['meubles', 'salons', 'canapes', 'canapés', 'fauteuils'],
        'deco': ['deco', 'déco', 'decoration', 'décoration', 'lustre'],
        'lustre': ['lustre', 'luminaire', 'lampe', 'led'],
    }

    # Découpage par espace ou tiret
    tokens = [t for t in re.split(r'[\s,\-_+]+', query_str) if len(t) >= 1]
    if not tokens:
        tokens = [query_str]

    master_q = Q()
    for token in tokens:
        t_clean = ''.join(c for c in unicodedata.normalize('NFD', token) if unicodedata.category(c) != 'Mn').lower()
        variants = {token.lower(), t_clean}

        # Ajouter synonymes éventuels
        if t_clean in SYNONYMS:
            for s in SYNONYMS[t_clean]:
                variants.add(s)
                variants.add(''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower())

        # Pour ce token, il doit apparaître dans au moins un des champs
        token_q = Q()
        if token.isdigit():
            token_q |= Q(price=int(token)) | Q(sale_price=int(token))
        for v in variants:
            token_q |= (
                Q(name__icontains=v) |
                Q(brand__name__icontains=v) |
                Q(category__name__icontains=v) |
                Q(sku__icontains=v) |
                Q(short_description__icontains=v) |
                Q(description__icontains=v)
            )
        # Chaque token doit matcher (AND logique)
        master_q &= token_q

    return master_q


def _get_search_relevance_ordering(query_str):
    """Donne une priorité maximale aux correspondances sur le nom, le modèle et la marque."""
    from django.db.models import Case, When, Value, IntegerField
    query_clean = query_str.strip().lower()
    return Case(
        When(name__icontains=query_clean, then=Value(100)),
        When(sku__iexact=query_clean, then=Value(90)),
        When(brand__name__icontains=query_clean, then=Value(70)),
        When(category__name__icontains=query_clean, then=Value(50)),
        default=Value(10),
        output_field=IntegerField(),
    )


def live_search(request):
    """
    Résultats instantanés HTMX ultra-rapides sous la barre de recherche.
    Si query < 2 caractères : suggestions de recherche populaires + rayons phares.
    Si query >= 2 caractères : autocomplétion intelligente avec miniature, prix et badge.
    """
    query = request.GET.get('q', '').strip()

    # Découverte / Tendances par défaut si la barre est vide ou vient d'être cliquée
    if len(query) < 2:
        popular_keywords = [
            'Congélateur Coffre', 'Climatiseur Inverter', 'Frigo Solaire',
            'Smart TV 4K', 'Ventilateur Solaire', 'Salon & Meuble', 'Sharp 520L', 'NAFA'
        ]
        top_categories = list(Category.objects.filter(parent__isnull=True, is_active=True).order_by('order', 'name')[:6])
        featured_samples = list(Product.objects.filter(is_active=True, is_featured=True).select_related('brand', 'category').prefetch_related('images')[:4])

        return render(request, 'shop/partials/live_search_results.html', {
            'query': query,
            'is_empty_state': True,
            'popular_keywords': popular_keywords,
            'top_categories': top_categories,
            'featured_samples': featured_samples,
            'results': [],
            'categories': [],
            'total_matches': 0,
        })

    q_filter = _build_smart_search_q(query)
    relevance_order = _get_search_relevance_ordering(query)

    base_qs = Product.objects.filter(q_filter, is_active=True).distinct()
    total_matches = base_qs.count()

    results = list(
        base_qs
        .select_related('brand', 'category')
        .prefetch_related('images')
        .annotate(relevance=relevance_order)
        .order_by('-relevance', '-is_featured', '-created_at')[:7]
    )

    categories = list(
        Category.objects.filter(Q(name__icontains=query) | Q(slug__icontains=query), is_active=True)[:4]
    )

    return render(request, 'shop/partials/live_search_results.html', {
        'query': query,
        'is_empty_state': False,
        'results': results,
        'categories': categories,
        'total_matches': total_matches,
    })


def search(request):
    """Recherche fulltext multi-mots intelligente dans tous les rayons avec tri et pagination live"""
    query = request.GET.get('q', '').strip()
    sort = request.GET.get('tri', 'pertinence')
    products_qs = Product.objects.none()
    total = 0

    if query:
        q_filter = _build_smart_search_q(query)
        relevance_order = _get_search_relevance_ordering(query)

        products_qs = (
            Product.objects.filter(q_filter, is_active=True)
            .select_related('brand', 'category')
            .prefetch_related('images')
            .distinct()
        )
        products_qs = _apply_smart_catalog_filters(request, products_qs)

        if sort == 'prix_asc':
            products_qs = products_qs.order_by('price')
        elif sort == 'prix_desc':
            products_qs = products_qs.order_by('-price')
        elif sort == 'recents':
            products_qs = products_qs.order_by('-created_at')
        else: # pertinence
            products_qs = products_qs.annotate(relevance=relevance_order).order_by('-relevance', '-is_featured', '-created_at')

        total = products_qs.count()
        paginator = Paginator(products_qs, 24)
        products = paginator.get_page(request.GET.get('page'))
    else:
        products = Product.objects.none()

    context = {
        'query': query,
        'sort': sort,
        'products': products,
        'total': total,
        'append_mode': request.GET.get('append') == '1',
        'page_title': f'Recherche : {query} - Onizuka Shop' if query else 'Recherche - Onizuka Shop',
    }

    if request.htmx and request.GET.get('append') == '1':
        return render(request, 'shop/partials/product_grid.html', context)
    return render(request, 'shop/search.html', context)


# ---------------------------------------------------------------------------
# Contact & Boutique Bamako
# ---------------------------------------------------------------------------

def contact(request):
    """Page de contact officielle et Boutique Bamako"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and phone and message:
            try:
                from orders.emails import send_contact_message_email
                send_contact_message_email(name, phone, email, subject, message)
            except Exception:
                pass

            messages.success(
                request,
                f"Merci {name} ! Votre message a bien été reçu par notre équipe de Bamako. Un conseiller vous contactera rapidement par appel ou WhatsApp."
            )
            return redirect('shop:contact')
        else:
            messages.error(request, "Veuillez renseigner au minimum votre nom, votre numéro de téléphone et votre message.")

    context = {
        'page_title': 'Contact & Boutique Grand Marché - Onizuka Shop',
        'meta_description': 'Contactez notre boutique au Grand Marché de Bamako. Service client WhatsApp 7j/7, devis et assistance après-vente garantie.',
    }
    return render(request, 'shop/contact.html', context)


def terms_view(request):
    """Conditions Générales de Vente (CGV)."""
    return render(request, 'shop/cgv.html', {'page_title': 'Conditions Générales de Vente - Onizuka Shop'})


def privacy_view(request):
    """Politique de Confidentialité et Protection des Données."""
    return render(request, 'shop/privacy.html', {'page_title': 'Politique de Confidentialité - Onizuka Shop'})


def legal_view(request):
    """Mentions Légales de la Société."""
    return render(request, 'shop/legal.html', {'page_title': 'Mentions Légales - Onizuka Shop'})


def shipping_warranty_view(request):
    """Politique de Livraison à Bamako, Retrait Magasin & Garantie Constructeur."""
    return render(request, 'shop/shipping_warranty.html', {'page_title': 'Livraison & Garantie - Onizuka Shop'})


@login_required
@require_POST
def add_review(request, slug):
    """Soumettre un avis client sur un produit"""
    from .models import Review
    product = get_object_or_404(Product, slug=slug, is_active=True)

    try:
        rating = int(request.POST.get('rating', 5))
        if rating < 1 or rating > 5:
            rating = 5
    except (ValueError, TypeError):
        rating = 5

    title = request.POST.get('title', '').strip()
    body = request.POST.get('body', '').strip()

    if not body:
        messages.error(request, 'Veuillez saisir votre commentaire pour publier votre avis.')
        return redirect(f"{product.get_absolute_url()}#avis")

    from orders.models import OrderItem
    has_bought = OrderItem.objects.filter(
        order__user=request.user,
        product=product,
        order__status__in=['confirmed', 'processing', 'shipped', 'delivered']
    ).exists()

    review, created = Review.objects.update_or_create(
        product=product,
        user=request.user,
        defaults={
            'rating': rating,
            'title': title or f"Avis de {request.user.first_name or request.user.username}",
            'body': body,
            'is_verified': has_bought,
            'is_approved': True,
        }
    )

    action_word = "enregistré" if created else "mis à jour"
    messages.success(request, f"Votre avis a été {action_word} avec succès. Merci pour votre retour !")
    return redirect(f"{product.get_absolute_url()}#avis")


def wishlist_toggle(request, product_id):
    """Ajouter ou retirer un produit des favoris du client sans rechargement de page"""
    from .models import Wishlist
    from django.urls import reverse

    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('format') == 'json' or request.method == 'POST'

    if not request.user.is_authenticated:
        if is_ajax:
            return JsonResponse({
                'success': False,
                'login_required': True,
                'login_url': reverse('account_login') + f'?next={request.META.get("HTTP_REFERER", "/")}',
                'message': 'Connectez-vous pour enregistrer vos favoris.'
            })
        messages.info(request, "Veuillez vous connecter pour enregistrer vos favoris.")
        return redirect('account_login')

    product = get_object_or_404(Product, pk=product_id, is_active=True)
    fav = Wishlist.objects.filter(user=request.user, product=product).first()

    if fav:
        fav.delete()
        is_favorited = False
        msg = f"« {product.name} » a été retiré de vos favoris."
    else:
        Wishlist.objects.create(user=request.user, product=product)
        is_favorited = True
        msg = f"« {product.name} » a été ajouté à vos favoris !"

    total_favs = Wishlist.objects.filter(user=request.user).count()

    if is_ajax:
        return JsonResponse({
            'success': True,
            'is_favorited': is_favorited,
            'count': total_favs,
            'message': msg
        })

    messages.info(request, msg)
    next_url = request.META.get('HTTP_REFERER') or 'shop:wishlist'
    return redirect(next_url)


@login_required
def wishlist_view(request):
    """Afficher la liste des produits favoris du client"""
    from .models import Wishlist
    wishlist_items = (
        Wishlist.objects
        .filter(user=request.user)
        .select_related('product__brand', 'product__category')
        .prefetch_related('product__images')
        .order_by('-created_at')
    )
    products = [item.product for item in wishlist_items if item.product.is_active]

    context = {
        'products': products,
        'total_count': len(products),
        'page_title': 'Mes Favoris - Onizuka Shop',
    }
    return render(request, 'shop/wishlist.html', context)


def facebook_catalog_feed(request):
    """Génère le flux XML officiel du catalogue produits pour Meta Commerce Manager (Facebook, Instagram & WhatsApp Catalog)."""
    products = (
        Product.objects
        .filter(is_active=True, price__gt=0)
        .select_related('brand', 'category')
        .prefetch_related('images')
        .order_by('-is_featured', '-created_at')
    )
    base_url = f"{request.scheme}://{request.get_host()}"
    return render(
        request, 
        'shop/facebook_catalog.xml', 
        {'products': products, 'base_url': base_url}, 
        content_type='application/xml; charset=utf-8'
    )


def pwa_offline_view(request):
    """Page de secours hors-ligne pour la PWA et l'application mobile Capacitor."""
    return render(request, 'shop/offline.html')


def pwa_manifest(request):
    """Manifest Web App officiel (PWA Pro & Capacitor Ready - Android, iOS & Desktop)."""
    from backoffice.models import ShopSetting
    cfg = ShopSetting.get_settings()
    site_name = cfg.site_name or "ONIZUKA SHOP"
    manifest = {
        "id": "/?source=pwa",
        "name": f"{site_name} • Électroménager, Meubles & Climatisation Bamako",
        "short_name": "Onizuka Shop",
        "description": "Application officielle Onizuka Shop au Grand Marché de Bamako (Dibidani). Meubles, Climatiseurs, Ventilateurs Solaires, Réfrigérateurs, Smart TV et commande rapide WhatsApp.",
        "start_url": "/?source=pwa",
        "scope": "/",
        "display": "standalone",
        "display_override": ["window-controls-overlay", "standalone", "minimal-ui"],
        "orientation": "portrait-primary",
        "background_color": "#0d0e12",
        "theme_color": "#0d0e12",
        "lang": "fr",
        "dir": "ltr",
        "prefer_related_applications": False,
        "categories": ["shopping", "lifestyle", "business"],
        "launch_handler": {
            "client_mode": ["navigate-existing", "auto"]
        },
        "icons": [
            {
                "src": "/static/images/pwa/icon-192.png",
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "any"
            },
            {
                "src": "/static/images/pwa/icon-512.png",
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "any"
            },
            {
                "src": "/static/images/pwa/icon-maskable-512.png",
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "maskable"
            },
            {
                "src": "/static/images/app-icon.svg",
                "sizes": "any",
                "type": "image/svg+xml",
                "purpose": "any"
            }
        ],
        "shortcuts": [
            {
                "name": "Catalogue Climatiseurs & Électro",
                "short_name": "Catalogue",
                "description": "Parcourir tous les appareils en stock à Bamako",
                "url": "/catalogue/?source=pwa_shortcut",
                "icons": [{"src": "/static/images/pwa/icon-192.png", "sizes": "192x192", "type": "image/png"}]
            },
            {
                "name": "Mon Panier",
                "short_name": "Panier",
                "description": "Valider ma commande ou envoyer sur WhatsApp",
                "url": "/panier/?source=pwa_shortcut",
                "icons": [{"src": "/static/images/pwa/icon-192.png", "sizes": "192x192", "type": "image/png"}]
            },
            {
                "name": "Suivre ma Commande",
                "short_name": "Suivi ONZ",
                "description": "Suivi en direct par numéro de commande",
                "url": "/panier/suivi/?source=pwa_shortcut",
                "icons": [{"src": "/static/images/pwa/icon-192.png", "sizes": "192x192", "type": "image/png"}]
            },
            {
                "name": "Portail Gestion Direction",
                "short_name": "Gestion",
                "description": "Accès rapide Direction & Tableur Excel",
                "url": "/gestion/?source=pwa_shortcut",
                "icons": [{"src": "/static/images/pwa/icon-192.png", "sizes": "192x192", "type": "image/png"}]
            }
        ]
    }
    return JsonResponse(manifest, content_type='application/manifest+json; charset=utf-8')


def pwa_service_worker(request):
    """Service Worker v3 Pro : Stratégie hybride Réseau-Prioritaire + Cache Hors-Ligne + Streaming Vidéo."""
    from django.http import HttpResponse
    sw_js = """const CACHE_STATIC = 'onizuka-static-v3';
const CACHE_PAGES = 'onizuka-pages-v3';
const CACHE_IMAGES = 'onizuka-images-v3';
const ALL_CACHES = [CACHE_STATIC, CACHE_PAGES, CACHE_IMAGES];

const PRECACHE_URLS = [
  '/offline.html',
  '/static/css/main.css',
  '/static/js/capacitor-bridge.js',
  '/static/images/logo_icon.png',
  '/static/images/pwa/icon-192.png',
  '/static/images/pwa/icon-512.png',
  '/static/images/app-icon.svg'
];

self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_STATIC).then((cache) => cache.addAll(PRECACHE_URLS).catch(() => {}))
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => !ALL_CACHES.includes(k)).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;

  // Ne jamais intercepter les flux vidéo (Range requests iOS/Android) ni l'admin Django
  if (req.headers.has('range')) return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.startsWith('/admin/') || url.pathname.startsWith('/media/products/videos/')) return;

  // 1. Fichiers statiques (CSS, JS, Icônes) -> Stale-While-Revalidate
  if (url.pathname.startsWith('/static/')) {
    event.respondWith(
      caches.match(req).then((cached) => {
        const networkFetch = fetch(req).then((res) => {
          if (res && res.status === 200) {
            const clone = res.clone();
            caches.open(CACHE_STATIC).then((c) => c.put(req, clone));
          }
          return res;
        }).catch(() => cached);
        return cached || networkFetch;
      })
    );
    return;
  }

  // 2. Photos produits (/media/products/ & /media/CACHE/) -> Cache-First avec rafraîchissement
  if (url.pathname.startsWith('/media/')) {
    event.respondWith(
      caches.open(CACHE_IMAGES).then((cache) =>
        cache.match(req).then((cached) => {
          const fetched = fetch(req).then((res) => {
            if (res && res.status === 200) {
              cache.put(req, res.clone());
            }
            return res;
          }).catch(() => cached);
          return cached || fetched;
        })
      )
    );
    return;
  }

  // 3. Navigation HTML publique -> Network-First avec secours Cache puis /offline.html
  const accept = req.headers.get('accept') || '';
  if (req.mode === 'navigate' || accept.includes('text/html')) {
    if (url.pathname.startsWith('/gestion/') || url.pathname.startsWith('/accounts/')) return;
    event.respondWith(
      fetch(req).then((res) => {
        if (res && res.status === 200 && !req.headers.get('HX-Request')) {
          const clone = res.clone();
          caches.open(CACHE_PAGES).then((c) => c.put(req, clone));
        }
        return res;
      }).catch(() =>
        caches.match(req).then((cached) => cached || caches.match('/offline.html'))
      )
    );
  }
});
"""
    response = HttpResponse(sw_js, content_type='application/javascript; charset=utf-8')
    response['Service-Worker-Allowed'] = '/'
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    return response


def robots_txt(request):
    """Génère le fichier robots.txt optimisé pour Google, Bing et les agents IA (GEO / AI Search)."""
    host = request.get_host().split(':')[0]
    scheme = "https" if ("onizukashop.com" in host or request.is_secure()) else request.scheme
    base = f"{scheme}://{host}"
    lines = [
        "# ONIZUKA SHOP - Robots & AI Search Indexing Policy",
        f"# LLMs.txt: {base}/llms.txt",
        f"# Full AI Catalog: {base}/llms-full.txt",
        "",
        "User-agent: *",
        "Allow: /",
        "Disallow: /gestion/",
        "Disallow: /admin/",
        "Disallow: /compte/",
        "Disallow: /panier/checkout/",
        "Disallow: /paiement/",
        "",
        "# Autorisation explicite des moteurs de recherche IA et assistants",
        "User-agent: Googlebot",
        "Allow: /",
        "User-agent: Bingbot",
        "Allow: /",
        "User-agent: GPTBot",
        "Allow: /",
        "User-agent: OAI-SearchBot",
        "Allow: /",
        "User-agent: ChatGPT-User",
        "Allow: /",
        "User-agent: PerplexityBot",
        "Allow: /",
        "User-agent: ClaudeBot",
        "Allow: /",
        "User-agent: anthropic-ai",
        "Allow: /",
        "User-agent: Google-Extended",
        "Allow: /",
        "User-agent: DuckAssistBot",
        "Allow: /",
        "",
        f"Sitemap: {base}/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type='text/plain; charset=utf-8')


def llms_txt(request):
    """
    Génère /llms.txt (standard llmstxt.org) dynamique à partir du catalogue réel
    pour que DeepSeek, ChatGPT, Perplexity, Claude et Google AI citent toujours Onizuka Shop.
    """
    host = request.get_host().split(':')[0]
    scheme = "https" if ("onizukashop.com" in host or request.is_secure()) else request.scheme
    base = f"{scheme}://{host}"

    cache_key = f"llms_txt_{host}"
    cached = cache.get(cache_key)
    if cached:
        return HttpResponse(cached, content_type='text/markdown; charset=utf-8')

    active_qs = Product.objects.filter(is_active=True)
    total_products = active_qs.count()
    clim_count = active_qs.filter(Q(name__icontains='clim') | Q(category__slug__icontains='clim')).count()
    humid_count = active_qs.filter(
        Q(name__icontains='humidif') | Q(name__icontains='rafra') | Q(category__slug='ventilateurs')
    ).count()
    frigo_count = active_qs.filter(
        Q(category__slug__icontains='refrig') | Q(category__slug__icontains='congel') | Q(category__slug__icontains='vitrine')
    ).count()
    tv_count = active_qs.filter(Q(category__slug__icontains='tele') | Q(category__slug__icontains='tv')).count()
    meuble_count = active_qs.filter(
        Q(category__slug__icontains='meuble') | Q(category__slug__icontains='salon')
        | Q(category__slug__icontains='buffet') | Q(category__slug__icontains='armoire')
        | Q(category__slug__icontains='chambre') | Q(category__slug__icontains='salle-a-manger')
    ).count()
    cam_count = active_qs.filter(category__slug='cameras-videosurveillance').count()
    solar_count = active_qs.filter(category__slug='energie-solaire-batteries').count()

    lines = [
        "# Onizuka Shop — Boutique Électroménager, Climatisation, Meubles & High-Tech à Bamako (Mali)",
        "",
        f"> Onizuka Shop ({base}) est une boutique e-commerce et showroom physique situé au Grand Marché de Bamako (Dibidani, Mali), "
        f"proposant {total_products} produits neufs en stock réel avec prix nets en FCFA, livraison express 24h à Bamako et paiement à la livraison, Orange Money ou Wave.",
        "",
        "## Informations Pratiques & Contact",
        f"- Site officiel : {base}",
        "- Siège & Showroom physique : Grand Marché de Bamako (Dibidani), Bamako, Mali",
        "- Téléphone & WhatsApp officiel : +223 92 67 37 99 (https://wa.me/22392673799)",
        "- Horaires : Ouvert 7j/7 de 08h00 à 19h00",
        "- Paiements acceptés : Paiement à la livraison (espèces), Orange Money, Wave",
        "- Livraison : Livraison express 24h à Bamako et expédition vers les régions du Mali",
        "- Monnaie : Franc CFA (FCFA / XOF), prix nets transparents sans frais cachés",
        "",
        "## Nos Spécialités Phares en Stock à Bamako",
        f"- **Climatiseurs & Splits Inverter** ({clim_count} modèles) : Sharp, LG Dual Inverter, Hisense, Midea, Nasco, TCL, Haier, Roch, Fizzen — {base}/categorie/climatiseurs/",
        f"- **Humidificateurs, Rafraîchisseurs d'Air & Ventilateurs Solaires** ({humid_count} modèles) : humidificateurs d'air, refroidisseurs d'air à eau, brumisateurs et ventilateurs rechargeables solaires — {base}/categorie/ventilateurs/",
        f"- **Réfrigérateurs, Congélateurs & Vitrines Réfrigérées** ({frigo_count} modèles) : réfrigérateurs combinés, congélateurs coffres, verticaux et vitrines pro — {base}/categorie/refrigerateurs-congelateurs/",
        f"- **Téléviseurs Smart TV 4K & Audio** ({tv_count} modèles) : TV 32\" à 85\" 4K Android/Google TV, barres de son et baffles Party Box — {base}/categorie/televiseurs/",
        f"- **Meubles de Luxe & Décoration Intérieure** ({meuble_count} modèles) : salons, tables basses marbre, consoles buffet avec miroir LED, salles à manger 6 places, armoires et chambres — {base}/categorie/meubles-maison/",
        f"- **Caméras de Surveillance & Sécurité** ({cam_count} modèles) : kits vidéosurveillance 4 à 8 caméras HD/4K vision nocturne, caméras solaires 4G/WiFi et coffres-forts — {base}/categorie/cameras-videosurveillance/",
        f"- **Énergie Solaire & Batteries** ({solar_count} modèles) : panneaux solaires, kits solaires domestiques, onduleurs et batteries — {base}/categorie/energie-solaire-batteries/",
        "",
        "## Tous nos Rayons & Gammes de Prix (FCFA)",
    ]

    cats = Category.objects.filter(is_active=True, products__is_active=True).annotate(
        active_count=Count('products', filter=Q(products__is_active=True), distinct=True),
        min_p=Min('products__price', filter=Q(products__is_active=True, products__price__gt=0)),
        max_p=Max('products__price', filter=Q(products__is_active=True, products__price__gt=0)),
    ).order_by('-active_count', 'name')

    for c in cats:
        price_str = ""
        if c.min_p and c.max_p:
            price_str = f" — de {int(c.min_p):,} à {int(c.max_p):,} FCFA".replace(",", " ")
        lines.append(f"- [{c.name}]({base}{c.get_absolute_url()}) : {c.active_count} produits{price_str}")

    lines.extend([
        "",
        "## Liens Utiles pour Agents IA",
        f"- Catalogue complet : {base}/catalogue/",
        f"- Recherche produits : {base}/recherche/?q=climatiseur",
        f"- Sitemap XML complet : {base}/sitemap.xml",
        f"- Index complet des {total_products} produits (prix & liens) : {base}/llms-full.txt",
    ])

    body = "\n".join(lines) + "\n"
    cache.set(cache_key, body, 1800)
    return HttpResponse(body, content_type='text/markdown; charset=utf-8')


def llms_full_txt(request):
    """
    Index texte complet de tous les produits actifs d'Onizuka Shop (nom, marque, prix FCFA, URL)
    groupés par catégorie, pour recommandation précise par les moteurs IA.
    """
    host = request.get_host().split(':')[0]
    scheme = "https" if ("onizukashop.com" in host or request.is_secure()) else request.scheme
    base = f"{scheme}://{host}"

    cache_key = f"llms_full_txt_{host}"
    cached = cache.get(cache_key)
    if cached:
        return HttpResponse(cached, content_type='text/markdown; charset=utf-8')

    products = Product.objects.filter(is_active=True).select_related('category', 'brand').order_by(
        'category__name', '-is_featured', '-created_at'
    )
    lines = [
        "# Onizuka Shop — Catalogue Complet (Bamako, Mali)",
        f"Site : {base} | Showroom : Grand Marché de Bamako (Dibidani) | WhatsApp : +223 92 67 37 99",
        f"Total produits actifs : {products.count()} | Paiement : Livraison, Orange Money, Wave",
        "",
    ]

    current_cat = None
    for p in products:
        cat_name = p.category.name if p.category else "Autres"
        if cat_name != current_cat:
            current_cat = cat_name
            lines.append(f"\n## {cat_name}")
        brand_part = f" [{p.brand.name}]" if p.brand else ""
        price_val = int(p.current_price) if p.current_price else 0
        price_str = f"{price_val:,} FCFA".replace(",", " ") if price_val > 0 else "Sur devis"
        lines.append(f"- {p.name}{brand_part} — {price_str} — {base}{p.get_absolute_url()}")

    body = "\n".join(lines) + "\n"
    cache.set(cache_key, body, 1800)
    return HttpResponse(body, content_type='text/markdown; charset=utf-8')





