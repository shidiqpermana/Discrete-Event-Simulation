"""
Discrete Event Simulation (DES) menggunakan SimPy
Simulasi sistem antrian dengan eksperimen skenario
"""

import simpy
import random
import pandas as pd
import numpy as np
from typing import List, Dict


class SimulationData:
    """Kelas untuk menyimpan data hasil simulasi"""
    def __init__(self):
        self.data: List[Dict] = []
    
    def add_record(self, customer_id: int, arrival_time: float, 
                   service_start: float, service_end: float):
        """Menambahkan record data pelanggan"""
        queue_time = service_start - arrival_time
        service_time = service_end - service_start
        total_time = service_end - arrival_time
        
        self.data.append({
            'customer_id': customer_id,
            'arrival_time': arrival_time,
            'service_start': service_start,
            'service_end': service_end,
            'queue_time': queue_time,
            'service_time': service_time,
            'total_time': total_time
        })
    
    def to_dataframe(self) -> pd.DataFrame:
        """Mengkonversi data ke DataFrame"""
        return pd.DataFrame(self.data)
    
    def get_statistics(self) -> Dict:
        """Mendapatkan statistik dari data"""
        if not self.data:
            return {}
        
        df = self.to_dataframe()
        return {
            'avg_queue_time': df['queue_time'].mean(),
            'max_queue_time': df['queue_time'].max(),
            'min_queue_time': df['queue_time'].min(),
            'avg_service_time': df['service_time'].mean(),
            'avg_total_time': df['total_time'].mean(),
            'total_customers': len(df),
            'customers_served': len(df[df['service_end'] > 0])
        }


def customer_generator(env: simpy.Environment, resource: simpy.Resource, 
                      data_logger: SimulationData, lambda_rate: float):
    """
    Generator untuk membangkitkan kedatangan pelanggan
    Menggunakan distribusi eksponensial dengan rate lambda
    """
    customer_id = 0
    
    while True:
        # Waktu antar kedatangan menggunakan distribusi eksponensial
        inter_arrival_time = random.expovariate(lambda_rate)
        yield env.timeout(inter_arrival_time)
        
        customer_id += 1
        # Memulai proses layanan untuk pelanggan
        env.process(service_process(env, resource, data_logger, customer_id))


def service_process(env: simpy.Environment, resource: simpy.Resource,
                   data_logger: SimulationData, customer_id: int,
                   service_min: float = 3.0, service_max: float = 7.0):
    """
    Proses layanan pelanggan
    Alur: Datang -> Request Resource -> Proses (Delay) -> Release Resource -> Pergi
    """
    # Waktu kedatangan
    arrival_time = env.now
    
    # Request resource (menunggu jika resource sibuk)
    with resource.request() as req:
        yield req  # Menunggu sampai resource tersedia
        
        # Waktu mulai dilayani
        service_start = env.now
        
        # Durasi layanan menggunakan distribusi uniform
        service_duration = random.uniform(service_min, service_max)
        yield env.timeout(service_duration)
        
        # Waktu selesai dilayani
        service_end = env.now
        
        # Log data
        data_logger.add_record(customer_id, arrival_time, 
                              service_start, service_end)


def run_simulation(num_servers: int, lambda_rate: float, 
                  service_min: float, service_max: float,
                  simulation_time: float, seed: int = None) -> SimulationData:
    """
    Menjalankan simulasi dengan parameter tertentu
    
    Parameters:
    -----------
    num_servers : int
        Jumlah server/resource
    lambda_rate : float
        Rate kedatangan (pelanggan per unit waktu)
    service_min : float
        Minimum waktu layanan
    service_max : float
        Maximum waktu layanan
    simulation_time : float
        Durasi simulasi
    seed : int, optional
        Seed untuk random number generator
    
    Returns:
    --------
    SimulationData
        Data hasil simulasi
    """
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    # Membuat environment SimPy
    env = simpy.Environment()
    
    # Membuat resource dengan kapasitas tertentu
    resource = simpy.Resource(env, capacity=num_servers)
    
    # Membuat data logger
    data_logger = SimulationData()
    
    # Memulai generator pelanggan
    env.process(customer_generator(env, resource, data_logger, lambda_rate))
    
    # Menjalankan simulasi
    env.run(until=simulation_time)
    
    return data_logger


def compare_scenarios(lambda_rate: float = 0.2, service_min: float = 3.0,
                     service_max: float = 7.0, simulation_time: float = 1000.0,
                     seed: int = 42):
    """
    Membandingkan dua skenario simulasi
    
    Parameters:
    -----------
    lambda_rate : float
        Rate kedatangan (default: 0.2 = 1 pelanggan per 5 menit)
    service_min : float
        Minimum waktu layanan (default: 3 menit)
    service_max : float
        Maximum waktu layanan (default: 7 menit)
    simulation_time : float
        Durasi simulasi (default: 1000 unit waktu)
    seed : int
        Seed untuk reproducibility
    
    Returns:
    --------
    tuple
        (data_scenario_a, data_scenario_b, stats_a, stats_b)
    """
    print("=" * 60)
    print("MENJALANKAN SIMULASI DISCRETE EVENT SIMULATION")
    print("=" * 60)
    print(f"\nParameter Simulasi:")
    print(f"  - Lambda Rate: {lambda_rate} (rata-rata {1/lambda_rate:.2f} unit waktu antar kedatangan)")
    print(f"  - Service Time: Uniform({service_min}, {service_max})")
    print(f"  - Simulation Time: {simulation_time} unit waktu")
    print(f"  - Seed: {seed}")
    
    # Skenario A: 1 Server
    print("\n" + "-" * 60)
    print("SKENARIO A: 1 Server (Baseline)")
    print("-" * 60)
    data_a = run_simulation(
        num_servers=1,
        lambda_rate=lambda_rate,
        service_min=service_min,
        service_max=service_max,
        simulation_time=simulation_time,
        seed=seed
    )
    stats_a = data_a.get_statistics()
    
    print(f"  Total Pelanggan: {stats_a['total_customers']}")
    print(f"  Rata-rata Waktu Tunggu: {stats_a['avg_queue_time']:.2f} unit waktu")
    print(f"  Maksimum Waktu Tunggu: {stats_a['max_queue_time']:.2f} unit waktu")
    print(f"  Rata-rata Waktu Layanan: {stats_a['avg_service_time']:.2f} unit waktu")
    print(f"  Rata-rata Total Waktu: {stats_a['avg_total_time']:.2f} unit waktu")
    
    # Skenario B: 2 Server
    print("\n" + "-" * 60)
    print("SKENARIO B: 2 Server (Perbaikan)")
    print("-" * 60)
    data_b = run_simulation(
        num_servers=2,
        lambda_rate=lambda_rate,
        service_min=service_min,
        service_max=service_max,
        simulation_time=simulation_time,
        seed=seed
    )
    stats_b = data_b.get_statistics()
    
    print(f"  Total Pelanggan: {stats_b['total_customers']}")
    print(f"  Rata-rata Waktu Tunggu: {stats_b['avg_queue_time']:.2f} unit waktu")
    print(f"  Maksimum Waktu Tunggu: {stats_b['max_queue_time']:.2f} unit waktu")
    print(f"  Rata-rata Waktu Layanan: {stats_b['avg_service_time']:.2f} unit waktu")
    print(f"  Rata-rata Total Waktu: {stats_b['avg_total_time']:.2f} unit waktu")
    
    # Analisis Perbandingan
    print("\n" + "=" * 60)
    print("ANALISIS PERBANDINGAN")
    print("=" * 60)
    
    wait_time_reduction = stats_a['avg_queue_time'] - stats_b['avg_queue_time']
    reduction_percentage = (wait_time_reduction / stats_a['avg_queue_time']) * 100 if stats_a['avg_queue_time'] > 0 else 0
    
    print(f"\nPenurunan Rata-rata Waktu Tunggu:")
    print(f"  Skenario A: {stats_a['avg_queue_time']:.2f} unit waktu")
    print(f"  Skenario B: {stats_b['avg_queue_time']:.2f} unit waktu")
    print(f"  Penurunan: {wait_time_reduction:.2f} unit waktu ({reduction_percentage:.1f}%)")
    
    total_time_reduction = stats_a['avg_total_time'] - stats_b['avg_total_time']
    total_reduction_percentage = (total_time_reduction / stats_a['avg_total_time']) * 100 if stats_a['avg_total_time'] > 0 else 0
    
    print(f"\nPenurunan Rata-rata Total Waktu:")
    print(f"  Skenario A: {stats_a['avg_total_time']:.2f} unit waktu")
    print(f"  Skenario B: {stats_b['avg_total_time']:.2f} unit waktu")
    print(f"  Penurunan: {total_time_reduction:.2f} unit waktu ({total_reduction_percentage:.1f}%)")
    
    print("\n" + "=" * 60)
    print("KESIMPULAN:")
    print("=" * 60)
    if reduction_percentage > 0:
        print(f"✓ Penambahan 1 server (dari 1 menjadi 2 server) berhasil mengurangi")
        print(f"  waktu tunggu rata-rata sebesar {reduction_percentage:.1f}%.")
        print(f"✓ Dengan 2 server, sistem dapat melayani lebih banyak pelanggan")
        print(f"  dengan waktu tunggu yang lebih singkat.")
    else:
        print("⚠ Dalam skenario ini, penambahan server tidak memberikan")
        print("  peningkatan signifikan pada waktu tunggu.")
    print("=" * 60)
    
    return data_a, data_b, stats_a, stats_b


if __name__ == "__main__":
    # Menjalankan simulasi dengan parameter default
    data_a, data_b, stats_a, stats_b = compare_scenarios()
    
    # Menyimpan data ke CSV untuk analisis lebih lanjut
    df_a = data_a.to_dataframe()
    df_b = data_b.to_dataframe()
    
    df_a.to_csv('scenario_a_results.csv', index=False)
    df_b.to_csv('scenario_b_results.csv', index=False)
    
    print("\n✓ Data hasil simulasi telah disimpan ke:")
    print("  - scenario_a_results.csv")
    print("  - scenario_b_results.csv")

