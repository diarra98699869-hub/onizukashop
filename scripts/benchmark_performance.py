"""
ONIZUKA SHOP - Script de Benchmark et Mesure de Performance Réelle
Mesure le nombre de requêtes SQL et le temps de réponse (TTFB) sur la page d'accueil.
"""
import os
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django
from django.db import connection, reset_queries
from django.test.utils import CaptureQueriesContext

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onizouka.settings')
django.setup()

from django.test import Client

def benchmark():
    client = Client()

    print("=" * 60)
    print("⚡ AUDIT DE PERFORMANCE DU SITE ONIZUKA SHOP")
    print("=" * 60)

    # 1. Requête à froid (Cold cache)
    from django.core.cache import cache
    cache.clear()

    t0 = time.time()
    with CaptureQueriesContext(connection) as cold_ctx:
        resp_cold = client.get('/')
    cold_time = (time.time() - t0) * 1000

    print(f"❄️  Cold Cache  : {len(cold_ctx.captured_queries)} requêtes SQL en {cold_time:.1f} ms (HTTP {resp_cold.status_code})")

    # 2. Requête à chaud (Warm cache - comme en production pour les visiteurs)
    t1 = time.time()
    with CaptureQueriesContext(connection) as warm_ctx:
        resp_warm = client.get('/')
    warm_time = (time.time() - t1) * 1000

    print(f"🔥 Warm Cache  : {len(warm_ctx.captured_queries)} requêtes SQL en {warm_time:.1f} ms (HTTP {resp_warm.status_code})")
    print("=" * 60)

    reduction = ((len(cold_ctx.captured_queries) - len(warm_ctx.captured_queries)) / len(cold_ctx.captured_queries)) * 100
    print(f"🚀 Réduction des requêtes SQL sur l'accueil : {reduction:.1f}%")
    print("=" * 60)

    assert resp_warm.status_code == 200
    assert len(warm_ctx.captured_queries) <= 4, f"Trop de requêtes : {len(warm_ctx.captured_queries)}"
    print("✅ TEST DE PERFORMANCE VALIDÉ AVEC SUCCÈS !")

if __name__ == '__main__':
    benchmark()
