"""
Aplikasi Streamlit untuk Simulasi Discrete Event Simulation (DES)
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from simulation import run_simulation, compare_scenarios, SimulationData
from visualization import (plot_wait_time_histogram, plot_comparison_chart, 
                          plot_time_series)

# Konfigurasi halaman
st.set_page_config(
    page_title="Discrete Event Simulation (DES)",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS untuk styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">📊 Discrete Event Simulation (DES)</h1>', 
           unsafe_allow_html=True)
st.markdown("---")

# Sidebar untuk parameter input
st.sidebar.header("⚙️ Parameter Simulasi")

# Parameter Input
st.sidebar.subheader("Parameter Kedatangan")
lambda_rate = st.sidebar.slider(
    "Lambda Rate (Kedatangan per unit waktu)",
    min_value=0.05,
    max_value=0.5,
    value=0.2,
    step=0.05,
    help="Rate kedatangan pelanggan. Nilai 0.2 berarti rata-rata 1 pelanggan setiap 5 unit waktu"
)

st.sidebar.subheader("Parameter Layanan")
service_min = st.sidebar.slider(
    "Minimum Waktu Layanan",
    min_value=1.0,
    max_value=10.0,
    value=3.0,
    step=0.5
)

service_max = st.sidebar.slider(
    "Maximum Waktu Layanan",
    min_value=1.0,
    max_value=15.0,
    value=7.0,
    step=0.5
)

st.sidebar.subheader("Parameter Simulasi")
simulation_time = st.sidebar.slider(
    "Durasi Simulasi",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

seed = st.sidebar.number_input(
    "Random Seed (untuk reproducibility)",
    min_value=0,
    max_value=1000,
    value=42,
    step=1
)

# Tombol untuk menjalankan simulasi
run_simulation_btn = st.sidebar.button("🚀 Jalankan Simulasi", type="primary")

# Main content area
if run_simulation_btn:
    # Menampilkan progress
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    status_text.text("Menjalankan Skenario A (1 Server)...")
    progress_bar.progress(25)
    
    # Jalankan Skenario A
    with st.spinner("Menjalankan Skenario A..."):
        data_a = run_simulation(
            num_servers=1,
            lambda_rate=lambda_rate,
            service_min=service_min,
            service_max=service_max,
            simulation_time=simulation_time,
            seed=seed
        )
    
    status_text.text("Menjalankan Skenario B (2 Server)...")
    progress_bar.progress(50)
    
    # Jalankan Skenario B
    with st.spinner("Menjalankan Skenario B..."):
        data_b = run_simulation(
            num_servers=2,
            lambda_rate=lambda_rate,
            service_min=service_min,
            service_max=service_max,
            simulation_time=simulation_time,
            seed=seed
        )
    
    progress_bar.progress(75)
    status_text.text("Menyiapkan visualisasi...")
    
    # Konversi ke DataFrame
    df_a = data_a.to_dataframe()
    df_b = data_b.to_dataframe()
    
    # Dapatkan statistik
    stats_a = data_a.get_statistics()
    stats_b = data_b.get_statistics()
    
    progress_bar.progress(100)
    status_text.text("Selesai!")
    
    # Simpan data di session state
    st.session_state['data_a'] = df_a
    st.session_state['data_b'] = df_b
    st.session_state['stats_a'] = stats_a
    st.session_state['stats_b'] = stats_b
    
    # Tampilkan hasil
    st.success("✅ Simulasi selesai!")
    
else:
    # Jika belum menjalankan simulasi, tampilkan instruksi
    st.info("👈 Silakan atur parameter di sidebar dan klik 'Jalankan Simulasi' untuk memulai.")
    
    # Tampilkan contoh jika ada data di session state
    if 'data_a' in st.session_state:
        df_a = st.session_state['data_a']
        df_b = st.session_state['data_b']
        stats_a = st.session_state['stats_a']
        stats_b = st.session_state['stats_b']
    else:
        st.stop()

# Tampilkan hasil jika ada data
if 'data_a' in st.session_state:
    df_a = st.session_state['data_a']
    df_b = st.session_state['data_b']
    stats_a = st.session_state['stats_a']
    stats_b = st.session_state['stats_b']
    
    # Tab untuk berbagai visualisasi
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Statistik", 
        "📊 Histogram", 
        "📉 Perbandingan", 
        "📋 Data Detail"
    ])
    
    with tab1:
        st.header("📊 Statistik Hasil Simulasi")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Skenario A: 1 Server (Baseline)")
            st.metric("Total Pelanggan", f"{stats_a['total_customers']}")
            st.metric("Rata-rata Waktu Tunggu", 
                     f"{stats_a['avg_queue_time']:.2f} unit waktu")
            st.metric("Maksimum Waktu Tunggu", 
                     f"{stats_a['max_queue_time']:.2f} unit waktu")
            st.metric("Rata-rata Waktu Layanan", 
                     f"{stats_a['avg_service_time']:.2f} unit waktu")
            st.metric("Rata-rata Total Waktu", 
                     f"{stats_a['avg_total_time']:.2f} unit waktu")
        
        with col2:
            st.subheader("Skenario B: 2 Server (Perbaikan)")
            st.metric("Total Pelanggan", f"{stats_b['total_customers']}")
            st.metric("Rata-rata Waktu Tunggu", 
                     f"{stats_b['avg_queue_time']:.2f} unit waktu")
            st.metric("Maksimum Waktu Tunggu", 
                     f"{stats_b['max_queue_time']:.2f} unit waktu")
            st.metric("Rata-rata Waktu Layanan", 
                     f"{stats_b['avg_service_time']:.2f} unit waktu")
            st.metric("Rata-rata Total Waktu", 
                     f"{stats_b['avg_total_time']:.2f} unit waktu")
        
        # Analisis Perbandingan
        st.markdown("---")
        st.subheader("🔍 Analisis Perbandingan")
        
        wait_time_reduction = stats_a['avg_queue_time'] - stats_b['avg_queue_time']
        reduction_percentage = (wait_time_reduction / stats_a['avg_queue_time']) * 100 if stats_a['avg_queue_time'] > 0 else 0
        
        total_time_reduction = stats_a['avg_total_time'] - stats_b['avg_total_time']
        total_reduction_percentage = (total_time_reduction / stats_a['avg_total_time']) * 100 if stats_a['avg_total_time'] > 0 else 0
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.metric(
                "Penurunan Rata-rata Waktu Tunggu",
                f"{wait_time_reduction:.2f} unit waktu",
                delta=f"{reduction_percentage:.1f}%"
            )
        
        with col4:
            st.metric(
                "Penurunan Rata-rata Total Waktu",
                f"{total_time_reduction:.2f} unit waktu",
                delta=f"{total_reduction_percentage:.1f}%"
            )
        
        # Kesimpulan
        st.markdown("---")
        st.subheader("💡 Kesimpulan")
        
        if reduction_percentage > 0:
            st.success(f"""
            ✓ **Penambahan 1 server** (dari 1 menjadi 2 server) berhasil mengurangi 
            waktu tunggu rata-rata sebesar **{reduction_percentage:.1f}%**.
            
            ✓ Dengan 2 server, sistem dapat melayani lebih banyak pelanggan 
            dengan waktu tunggu yang lebih singkat.
            
            ✓ Penurunan waktu tunggu: **{wait_time_reduction:.2f} unit waktu**
            """)
        else:
            st.warning("""
            ⚠ Dalam skenario ini, penambahan server tidak memberikan 
            peningkatan signifikan pada waktu tunggu. Mungkin karena 
            tingkat kedatangan masih dapat ditangani dengan 1 server.
            """)
    
    with tab2:
        st.header("📊 Histogram Waktu Tunggu")
        
        fig_hist = plot_wait_time_histogram(df_a, df_b)
        st.pyplot(fig_hist)
        
        st.markdown("""
        **Interpretasi:**
        - Histogram menunjukkan distribusi waktu tunggu pelanggan
        - Garis putus-putus merah menunjukkan rata-rata waktu tunggu
        - Skenario B (2 server) umumnya memiliki waktu tunggu yang lebih rendah
        """)
    
    with tab3:
        st.header("📉 Perbandingan Statistik")
        
        fig_comp = plot_comparison_chart(df_a, df_b)
        st.pyplot(fig_comp)
        
        st.markdown("---")
        st.subheader("Time Series Waktu Tunggu")
        
        fig_ts = plot_time_series(df_a, df_b)
        st.pyplot(fig_ts)
        
        st.markdown("""
        **Interpretasi:**
        - Chart perbandingan menunjukkan perbedaan statistik antara kedua skenario
        - Time series menunjukkan pola waktu tunggu seiring berjalannya waktu
        - Titik-titik pada time series mewakili waktu tunggu setiap pelanggan
        """)
    
    with tab4:
        st.header("📋 Data Detail")
        
        scenario_choice = st.radio(
            "Pilih Skenario:",
            ["Skenario A (1 Server)", "Skenario B (2 Server)"],
            horizontal=True
        )
        
        if scenario_choice == "Skenario A (1 Server)":
            st.dataframe(df_a, use_container_width=True)
            
            # Download button
            csv_a = df_a.to_csv(index=False)
            st.download_button(
                label="📥 Download Data Skenario A (CSV)",
                data=csv_a,
                file_name="scenario_a_results.csv",
                mime="text/csv"
            )
        else:
            st.dataframe(df_b, use_container_width=True)
            
            # Download button
            csv_b = df_b.to_csv(index=False)
            st.download_button(
                label="📥 Download Data Skenario B (CSV)",
                data=csv_b,
                file_name="scenario_b_results.csv",
                mime="text/csv"
            )
        
        st.markdown("""
        **Kolom Data:**
        - `customer_id`: ID unik pelanggan
        - `arrival_time`: Waktu kedatangan pelanggan
        - `service_start`: Waktu mulai dilayani
        - `service_end`: Waktu selesai dilayani
        - `queue_time`: Waktu tunggu (service_start - arrival_time)
        - `service_time`: Waktu layanan (service_end - service_start)
        - `total_time`: Total waktu di sistem (service_end - arrival_time)
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Discrete Event Simulation (DES) menggunakan SimPy</p>
    <p>Dibuat dengan ❤️ menggunakan Streamlit</p>
</div>
""", unsafe_allow_html=True)

