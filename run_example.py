"""
Script contoh untuk menjalankan simulasi dan visualisasi
"""

from simulation import compare_scenarios
from visualization import create_all_visualizations
import pandas as pd

if __name__ == "__main__":
    # Menjalankan simulasi dengan parameter default
    print("Memulai simulasi...")
    data_a, data_b, stats_a, stats_b = compare_scenarios(
        lambda_rate=0.2,      # 1 pelanggan setiap 5 menit
        service_min=3.0,      # Minimum 3 menit
        service_max=7.0,      # Maximum 7 menit
        simulation_time=1000.0,  # 1000 unit waktu
        seed=42               # Untuk reproducibility
    )
    
    # Konversi ke DataFrame
    df_a = data_a.to_dataframe()
    df_b = data_b.to_dataframe()
    
    # Membuat visualisasi
    print("\nMembuat visualisasi...")
    create_all_visualizations(df_a, df_b, output_dir='.')
    
    # Menyimpan data
    df_a.to_csv('scenario_a_results.csv', index=False)
    df_b.to_csv('scenario_b_results.csv', index=False)
    
    print("\n✓ Semua proses selesai!")
    print("✓ File yang dihasilkan:")
    print("  - scenario_a_results.csv")
    print("  - scenario_b_results.csv")
    print("  - histogram_wait_time.png")
    print("  - comparison_chart.png")
    print("  - time_series.png")

