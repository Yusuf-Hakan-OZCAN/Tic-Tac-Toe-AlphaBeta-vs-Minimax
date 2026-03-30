
import matplotlib.pyplot as plt
import os


def print_move_table(result):
    """Tek hamle için ara tablo bastırır."""
    prune_rate = (result['pruned'] / result['mm_nodes']) * 100 if result['mm_nodes'] > 0 else 0
    
    print(f"\n[Derinlik {result['depth']}]")
    print("-" * 78)
    print(f"| {'Algoritma':<12} | {'Düğüm':>8} | {'Süre':>10} | {'Bellek':>10} | {'Budanan':>8} | {'Oran':>7} |")
    print("-" * 78)
    print(f"| {'Minimax':<12} | {result['mm_nodes']:>8} | {result['mm_time']:>7.2f} ms | {result['mm_memory']:>7.2f} KB | {'-':>8} | {'-':>7} |")
    print(f"| {'Alfa-Beta':<12} | {result['ab_nodes']:>8} | {result['ab_time']:>7.2f} ms | {result['ab_memory']:>7.2f} KB | {result['pruned']:>8} | {prune_rate:>6.1f}% |")
    print("-" * 78)

def print_summary_table(results):
    """Oyun sonu özet tabloları bastırır."""
    print("\n" + "=" * 70)
    print("SONUÇLAR")
    print("=" * 70)
    
    # Tablo 1: Ham Veriler
    print("\nTablo 1: Ham Veriler")
    print("-" * 85)
    print(f"| {'Derinlik':>8} | {'Düğüm (MM)':>12} | {'Düğüm (AB)':>12} | {'Süre (MM)':>12} | {'Süre (AB)':>12} |")
    print("-" * 85)
    for r in results:
        print(f"| {r['depth']:>8} | {r['mm_nodes']:>12} | {r['ab_nodes']:>12} | {r['mm_time']:>9.2f} ms | {r['ab_time']:>9.2f} ms |")
    print("-" * 85)
    
    # Tablo 2: Alfa-Beta Kazanımları
    print("\nTablo 2: Alfa-Beta Kazanımları")
    print("-" * 55)
    print(f"| {'Derinlik':>8} | {'Budanan Düğüm':>14} | {'Budama Oranı':>12} | {'Hız Kazancı':>12} |")
    print("-" * 55)
    for r in results:
        if r['mm_nodes'] > 0:
            prune_rate = (r['pruned'] / r['mm_nodes']) * 100
        else:
            prune_rate = 0
        if r['ab_time'] > 0:
            speed_gain = r['mm_time'] / r['ab_time']
        else:
            speed_gain = 0
        print(f"| {r['depth']:>8} | {r['pruned']:>14} | {prune_rate:>10.1f} % | {speed_gain:>10.1f}x |")
    print("-" * 55)


def plot_graphs(results):
    """Grafikleri çizer ve kaydeder."""
    depths = [r['depth'] for r in results]
    mm_times = [r['mm_time'] for r in results]
    ab_times = [r['ab_time'] for r in results]
    
    # Budama oranı hesapla
    prune_rates = []
    for r in results:
        if r['mm_nodes'] > 0:
            prune_rates.append((r['pruned'] / r['mm_nodes']) * 100)
        else:
            prune_rates.append(0)
    
    # Grafik 1: Derinlik vs Süre
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.plot(depths, mm_times, 'ro-', label='Minimax')
    plt.plot(depths, ab_times, 'bo-', label='Alfa-Beta')
    plt.xlabel('Derinlik')
    plt.ylabel('Süre (ms)')
    plt.title('Derinlik vs Süre')
    plt.legend()
    plt.grid(True)
    
    # Grafik 2: Derinlik vs Budama Oranı
    plt.subplot(1, 2, 2)
    plt.plot(depths, prune_rates, 'go-')
    plt.xlabel('Derinlik')
    plt.ylabel('Budama Oranı (%)')
    plt.title('Derinlik vs Budama Oranı')
    plt.grid(True)
    
    plt.tight_layout()

    i = 1
    while os.path.exists(f'results_{i}.png'):
        i += 1
    plt.savefig(f'results_{i}.png')
    print(f"\nGrafikler 'results_{i}.png' olarak kaydedildi.")
    plt.show()
   