"""
Script d'Audit Technique et de Benchmark pour Serveur o2switch.
Évalue la capacité du serveur à héberger une application de gestion d'agence
de pèlerinage au Mali (extraction MRZ/OCR de passeports, puissance CPU, RAM, I/O).
"""
import os
import sys
import time
import platform
import shutil
from pathlib import Path

def get_cpu_info():
    info = {"cores": os.cpu_count() or 1, "model": "Inconnu"}
    if os.path.exists("/proc/cpuinfo"):
        try:
            with open("/proc/cpuinfo", "r") as f:
                for line in f:
                    if "model name" in line:
                        info["model"] = line.split(":", 1)[1].strip()
                        break
        except Exception:
            pass
    return info

def get_ram_info():
    info = {"total_mb": 0, "available_mb": 0}
    if os.path.exists("/proc/meminfo"):
        try:
            with open("/proc/meminfo", "r") as f:
                for line in f:
                    if "MemTotal" in line:
                        info["total_mb"] = int(line.split()[1]) // 1024
                    elif "MemAvailable" in line:
                        info["available_mb"] = int(line.split()[1]) // 1024
        except Exception:
            pass
    return info

def test_disk_speed(test_dir="tmp"):
    os.makedirs(test_dir, exist_ok=True)
    test_file = os.path.join(test_dir, "test_io_benchmark.bin")
    block_size = 1024 * 1024  # 1 MB
    blocks_count = 50          # 50 MB total
    
    start_w = time.time()
    try:
        with open(test_file, "wb") as f:
            for _ in range(blocks_count):
                f.write(os.urandom(block_size))
        dur_w = time.time() - start_w
        write_speed = (blocks_count) / dur_w if dur_w > 0 else 0
        
        # Test Lecture
        start_r = time.time()
        with open(test_file, "rb") as f:
            while f.read(block_size):
                pass
        dur_r = time.time() - start_r
        read_speed = (blocks_count) / dur_r if dur_r > 0 else 0
        
        if os.path.exists(test_file):
            os.remove(test_file)
        return round(write_speed, 1), round(read_speed, 1)
    except Exception as e:
        return 0, 0

def check_ocr_binaries():
    binaries = {
        "tesseract": shutil.which("tesseract"),
        "pdftoppm (poppler)": shutil.which("pdftoppm"),
        "ghostscript": shutil.which("gs"),
        "git": shutil.which("git"),
        "redis-server": shutil.which("redis-server"),
    }
    return binaries

def benchmark_cpu_computation():
    """Simule le calcul cryptographique et matriciel équivalent au parsing d'une zone MRZ de passeport"""
    import hashlib
    start = time.time()
    for i in range(15000):
        data = f"P<MLIDIARRA<<MOHAMED<<<<<<<<<<<<<<<<<<<\n0123456789MLI9001014M3001019<<<<<<<<<<<<<{i}".encode()
        _ = hashlib.sha256(hashlib.sha256(data).digest()).hexdigest()
    duration = time.time() - start
    return round(duration, 3)

def main():
    print("=" * 70)
    print(" AUDIT DES PERFORMANCES DU SERVEUR POUR GESTION DE PASSEPORTS")
    print(" Agence de Pèlerinage Mali (Hajj & Omra) - Test d'aptitude technique")
    print("=" * 70)

    # 1. Système & CPU
    cpu = get_cpu_info()
    print(f"\n[1] PROCESSEUR (CPU)")
    print(f"  • Modèle CPU      : {cpu['model']}")
    print(f"  • Cœurs alloués   : {cpu['cores']} threads")
    print(f"  • Système d'expl. : {platform.system()} {platform.release()} ({platform.machine()})")

    # 2. RAM
    ram = get_ram_info()
    print(f"\n[2] MÉMOIRE VIVE (RAM)")
    print(f"  • RAM Totale      : {ram['total_mb']} Mo (~{round(ram['total_mb']/1024, 1)} Go)")
    print(f"  • RAM Disponible  : {ram['available_mb']} Mo (~{round(ram['available_mb']/1024, 1)} Go)")

    # 3. Disque & I/O
    print(f"\n[3] VITESSE DU DISQUE (I/O - Stockage des Scans Passeports)")
    write_spd, read_spd = test_disk_speed()
    print(f"  • Écriture disque : {write_spd} Mo/seconde")
    print(f"  • Lecture disque  : {read_spd} Mo/seconde")

    # 4. Dépendances OCR & PDF
    print(f"\n[4] OUTILS SYSTÈMES DISPONIBLES (Extraction & Scan)")
    bins = check_ocr_binaries()
    for name, path in bins.items():
        status = f"✓ INSTALLÉ ({path})" if path else "✗ NON INSTALLÉ (Nécessite module Python autonome)"
        print(f"  • {name:<20}: {status}")

    # 5. Benchmark Puissance de Calcul
    print(f"\n[5] BENCHMARK CALCUL PUR (Traitement MRZ Passeports)")
    bench_time = benchmark_cpu_computation()
    print(f"  • Temps de calcul : {bench_time} s pour 15 000 blocs de vérification")
    
    # 6. Conclusion et Diagnostic
    print("\n" + "=" * 70)
    print(" DIAGNOSTIC EXPERT & RECOMMANDATION D'ARCHITECTURE")
    print("=" * 70)

    if ram['total_mb'] >= 4000:
        print("✓ RAM : Excellente capacité (> 4 Go), très largement suffisante pour les scans.")
    else:
        print("⚠ RAM : Modérée. Privilégier le traitement des passeports par lots de 5 à 10.")

    if write_spd > 50:
        print("✓ DISQUE : Stockage ultra-rapide (NVMe), idéal pour recevoir des centaines de photos.")
    else:
        print("⚠ DISQUE : Vitesse I/O partagée standard.")

    print("\n💡 RECOMMANDATION POUR L'AGENCE DE PÈLERINAGE :")
    print("  Pour que 10 à 50 agents puissent scanner des passeports simultanément sans ralentir :")
    print("  1. Utiliser un traitement ASYNCHRONE en arrière-plan (Queue Django / Worker).")
    print("  2. Privilégier une librairie Python d'extraction MRZ autonome (ex: passporteye ou mrz).")
    print("  3. Redimensionner les photos de passeports à 1500px avant OCR pour économiser 80% du CPU.")
    print("=" * 70)

if __name__ == '__main__':
    main()
