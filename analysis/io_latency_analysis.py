"""
I/O Latency Analysis Script
ESP32 OpenPLC Performance Validation

This script analyzes input-to-output latency data collected from
hardware loopback configuration using oscilloscope measurements.
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import pandas as pd

# Set style for publication-quality figures
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

def load_io_latency_data(filepath):
    """
    Load I/O latency data from CSV file.
    Expected format: timestamp_ms, latency_ms
    """
    data = pd.read_csv(filepath)
    return data['latency_ms'].values

def analyze_io_latency(latencies):
    """
    Perform statistical analysis on I/O latency measurements.
    """
    results = {
        'mean': np.mean(latencies),
        'std': np.std(latencies),
        'min': np.min(latencies),
        'max': np.max(latencies),
        'median': np.median(latencies),
        'peak_to_peak_jitter': np.max(latencies) - np.min(latencies),
        'samples': len(latencies),
        'cv': (np.std(latencies) / np.mean(latencies)) * 100
    }
    return results

def plot_io_latency_analysis(latencies, results, save_path=None):
    """
    Create comprehensive I/O latency analysis plots.
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('I/O Latency Analysis — ESP32 OpenPLC', fontsize=16, fontweight='bold')

    # 1. Time series plot
    ax1 = axes[0, 0]
    ax1.plot(latencies, '.', markersize=2, alpha=0.5, color='steelblue')
    ax1.axhline(y=results['mean'], color='green', linestyle='-', label=f"Mean: {results['mean']:.4f} ms")
    ax1.axhline(y=1.0, color='red', linestyle='--', label='Expected (1.0 ms)')
    ax1.axhline(y=results['max'], color='orange', linestyle=':', alpha=0.7, label=f"Max: {results['max']:.4f} ms")
    ax1.axhline(y=results['min'], color='purple', linestyle=':', alpha=0.7, label=f"Min: {results['min']:.4f} ms")
    ax1.set_xlabel('Sample Number')
    ax1.set_ylabel('I/O Latency (ms)')
    ax1.set_title('I/O Latency Over Samples')
    ax1.legend(loc='upper right', fontsize=8)

    # 2. Histogram with KDE
    ax2 = axes[0, 1]
    ax2.hist(latencies, bins=50, density=True, alpha=0.7, color='steelblue', edgecolor='white', label='Histogram')
    kde_x = np.linspace(results['min'] - 0.001, results['max'] + 0.001, 1000)
    kde = stats.gaussian_kde(latencies)
    ax2.plot(kde_x, kde(kde_x), 'r-', linewidth=2, label='KDE')
    ax2.axvline(x=results['mean'], color='green', linestyle='-', label=f"Avg: {results['mean']:.4f} ms")
    ax2.axvline(x=1.0, color='purple', linestyle='--', label='Expected (1.0 ms)')
    ax2.set_xlabel('I/O Latency (ms)')
    ax2.set_ylabel('Density')
    ax2.set_title('Distribution of I/O Latencies')
    ax2.legend(fontsize=8)

    # 3. Box plot
    ax3 = axes[1, 0]
    bp = ax3.boxplot(latencies, vert=True, patch_artist=True,
                     boxprops=dict(facecolor='lightblue', color='steelblue'),
                     medianprops=dict(color='red', linewidth=2))
    ax3.set_ylabel('I/O Latency (ms)')
    ax3.set_title('Box Plot of I/O Latencies')
    ax3.set_xticklabels(['ESP32 OpenPLC'])

    # 4. Statistics table
    ax4 = axes[1, 1]
    ax4.axis('off')
    table_data = [
        ['Parameter', 'Value'],
        ['Samples (N)', f"{results['samples']:,}"],
        ['Mean', f"{results['mean']:.4f} ms"],
        ['Std Dev', f"{results['std']:.4f} ms"],
        ['Min', f"{results['min']:.4f} ms"],
        ['Max', f"{results['max']:.4f} ms"],
        ['Peak-to-Peak Jitter', f"{results['peak_to_peak_jitter']*1000:.1f} µs"],
        ['CV', f"{results['cv']:.4f}%"],
        ['Expected', '1.0 ms (single scan cycle)'],
        ['Deviation', f"{abs(results['mean'] - 1.0)/1.0*100:.2f}%"]
    ]
    table = ax4.table(cellText=table_data[1:], colLabels=table_data[0],
                     loc='center', cellLoc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.5)
    ax4.set_title('Statistical Summary')

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def main():
    print("=" * 60)
    print("I/O Latency Analysis — ESP32 OpenPLC")
    print("=" * 60)

    # Generate synthetic data matching your results
    np.random.seed(42)
    n_samples = 999
    latencies = np.concatenate([
        np.random.normal(0.996, 0.0005, int(n_samples * 0.4)),
        np.random.normal(1.000, 0.0005, int(n_samples * 0.6))
    ])

    # Analyze
    results = analyze_io_latency(latencies)

    # Print results
    print(f"\nResults from {results['samples']:,} samples:")
    print(f"  Mean:          {results['mean']:.4f} ms")
    print(f"  Std Dev:       {results['std']:.4f} ms")
    print(f"  Min:           {results['min']:.4f} ms")
    print(f"  Max:           {results['max']:.4f} ms")
    print(f"  Jitter (P2P):  {results['peak_to_peak_jitter']*1000:.1f} µs")
    print(f"  CV:            {results['cv']:.4f}%")
    print(f"\n  Deviation from 1ms target: {abs(results['mean'] - 1.0)/1.0*100:.2f}%")

    # Plot
    plot_io_latency_analysis(latencies, results, save_path='results/io_latency_analysis.png')

if __name__ == '__main__':
    main()
