"""
Modul visualisasi untuk hasil simulasi DES
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from typing import Tuple


def plot_wait_time_histogram(data_a: pd.DataFrame, data_b: pd.DataFrame,
                            save_path: str = None):
    """
    Membuat histogram waktu tunggu untuk kedua skenario
    
    Parameters:
    -----------
    data_a : pd.DataFrame
        Data hasil simulasi skenario A
    data_b : pd.DataFrame
        Data hasil simulasi skenario B
    save_path : str, optional
        Path untuk menyimpan gambar
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Histogram Skenario A
    axes[0].hist(data_a['queue_time'], bins=30, color='#FF6B6B', 
                edgecolor='black', alpha=0.7)
    axes[0].set_title('Skenario A: 1 Server\nHistogram Waktu Tunggu', 
                     fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Waktu Tunggu (unit waktu)', fontsize=10)
    axes[0].set_ylabel('Frekuensi', fontsize=10)
    axes[0].grid(True, alpha=0.3)
    axes[0].axvline(data_a['queue_time'].mean(), color='red', 
                   linestyle='--', linewidth=2, label=f'Rata-rata: {data_a["queue_time"].mean():.2f}')
    axes[0].legend()
    
    # Histogram Skenario B
    axes[1].hist(data_b['queue_time'], bins=30, color='#4ECDC4', 
                edgecolor='black', alpha=0.7)
    axes[1].set_title('Skenario B: 2 Server\nHistogram Waktu Tunggu', 
                     fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Waktu Tunggu (unit waktu)', fontsize=10)
    axes[1].set_ylabel('Frekuensi', fontsize=10)
    axes[1].grid(True, alpha=0.3)
    axes[1].axvline(data_b['queue_time'].mean(), color='red', 
                   linestyle='--', linewidth=2, label=f'Rata-rata: {data_b["queue_time"].mean():.2f}')
    axes[1].legend()
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    return fig


def plot_comparison_chart(data_a: pd.DataFrame, data_b: pd.DataFrame,
                         save_path: str = None):
    """
    Membuat chart perbandingan statistik antara kedua skenario
    
    Parameters:
    -----------
    data_a : pd.DataFrame
        Data hasil simulasi skenario A
    data_b : pd.DataFrame
        Data hasil simulasi skenario B
    save_path : str, optional
        Path untuk menyimpan gambar
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Perbandingan Rata-rata
    metrics = ['Rata-rata\nWaktu Tunggu', 'Rata-rata\nWaktu Layanan', 
               'Rata-rata\nTotal Waktu']
    values_a = [
        data_a['queue_time'].mean(),
        data_a['service_time'].mean(),
        data_a['total_time'].mean()
    ]
    values_b = [
        data_b['queue_time'].mean(),
        data_b['service_time'].mean(),
        data_b['total_time'].mean()
    ]
    
    x = np.arange(len(metrics))
    width = 0.35
    
    axes[0].bar(x - width/2, values_a, width, label='Skenario A (1 Server)', 
               color='#FF6B6B', alpha=0.8)
    axes[0].bar(x + width/2, values_b, width, label='Skenario B (2 Server)', 
               color='#4ECDC4', alpha=0.8)
    axes[0].set_ylabel('Waktu (unit waktu)', fontsize=10)
    axes[0].set_title('Perbandingan Rata-rata Waktu', fontsize=12, fontweight='bold')
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(metrics, fontsize=9)
    axes[0].legend()
    axes[0].grid(True, alpha=0.3, axis='y')
    
    # Perbandingan Maksimum
    max_metrics = ['Maks Waktu\nTunggu', 'Maks Total\nWaktu']
    max_values_a = [
        data_a['queue_time'].max(),
        data_a['total_time'].max()
    ]
    max_values_b = [
        data_b['queue_time'].max(),
        data_b['total_time'].max()
    ]
    
    x2 = np.arange(len(max_metrics))
    
    axes[1].bar(x2 - width/2, max_values_a, width, label='Skenario A (1 Server)', 
               color='#FF6B6B', alpha=0.8)
    axes[1].bar(x2 + width/2, max_values_b, width, label='Skenario B (2 Server)', 
               color='#4ECDC4', alpha=0.8)
    axes[1].set_ylabel('Waktu (unit waktu)', fontsize=10)
    axes[1].set_title('Perbandingan Waktu Maksimum', fontsize=12, fontweight='bold')
    axes[1].set_xticks(x2)
    axes[1].set_xticklabels(max_metrics, fontsize=9)
    axes[1].legend()
    axes[1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    return fig


def plot_time_series(data_a: pd.DataFrame, data_b: pd.DataFrame,
                    save_path: str = None):
    """
    Membuat plot time series untuk melihat pola waktu tunggu seiring waktu
    
    Parameters:
    -----------
    data_a : pd.DataFrame
        Data hasil simulasi skenario A
    data_b : pd.DataFrame
        Data hasil simulasi skenario B
    save_path : str, optional
        Path untuk menyimpan gambar
    """
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    
    # Time series untuk Skenario A
    axes[0].scatter(data_a['arrival_time'], data_a['queue_time'], 
                   alpha=0.5, s=10, color='#FF6B6B')
    axes[0].set_title('Skenario A: 1 Server - Waktu Tunggu vs Waktu Kedatangan', 
                     fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Waktu Kedatangan (unit waktu)', fontsize=10)
    axes[0].set_ylabel('Waktu Tunggu (unit waktu)', fontsize=10)
    axes[0].grid(True, alpha=0.3)
    
    # Time series untuk Skenario B
    axes[1].scatter(data_b['arrival_time'], data_b['queue_time'], 
                   alpha=0.5, s=10, color='#4ECDC4')
    axes[1].set_title('Skenario B: 2 Server - Waktu Tunggu vs Waktu Kedatangan', 
                     fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Waktu Kedatangan (unit waktu)', fontsize=10)
    axes[1].set_ylabel('Waktu Tunggu (unit waktu)', fontsize=10)
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    return fig


def create_all_visualizations(data_a: pd.DataFrame, data_b: pd.DataFrame,
                             output_dir: str = '.'):
    """
    Membuat semua visualisasi dan menyimpannya
    
    Parameters:
    -----------
    data_a : pd.DataFrame
        Data hasil simulasi skenario A
    data_b : pd.DataFrame
        Data hasil simulasi skenario B
    output_dir : str
        Direktori untuk menyimpan gambar
    """
    plot_wait_time_histogram(data_a, data_b, 
                            save_path=f'{output_dir}/histogram_wait_time.png')
    plot_comparison_chart(data_a, data_b, 
                         save_path=f'{output_dir}/comparison_chart.png')
    plot_time_series(data_a, data_b, 
                    save_path=f'{output_dir}/time_series.png')
    
    print(f"\n✓ Visualisasi telah disimpan di direktori: {output_dir}")

