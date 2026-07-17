"""
Scan Cycle Time Analysis Script
ESP32 OpenPLC Performance Validation

This script analyzes scan cycle time data collected from Arduino DAQ
and generates statistical analysis with visualization.
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import pandas as pd

# Set style for publication-quality figures
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

def load_scan_cycle_data(filepath):
    """
    Load scan cycle time data from CSV file.
    Expected format: timestamp_ms, duration_ms
    """
    data = pd.read_csv(filepath)
    return data['duration_ms'].values

def analyze_scan_cycle(durations):
    """
    Perform statistical analysis on scan cycle durations.
    """
    results = {
        'mean': np.mean(durations),
        'std': np.std(durations),
        'min': np.min(durations),
        'max': np.max(durations),
        'median': np.median(durations),
        'peak_to_peak_jitter': np.max(durations) - np.min(durations),
        'samples': len(durations),
        'cv': (np.std(durations) / np.mean(durations)) * 100  # Coefficient of variation
    }
    return results

def plot_scan_cycle_analysis(durations, results, save_path=None):
    """
    Create comprehensive scan cycle time analysis plots.
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Scan Cycle Time Analysis — ESP32 OpenPLC (Expected: 1.0 ms)', fontsize=16, fontweight='bold')

    # 1. Time series plot
    ax1 = axes[0, 0]
    ax1.plot(durations, '.', markersize=2, alpha=0.5, color='steelblue')
    ax1.axhline(y=results['mean'], color='green', linestyle='-', label=f"Mean: {results['mean']:.4f} ms")
    ax1.axhline(y=1.0, color='red', linestyle='--', label='Expected (1.0 ms)')
    ax1.axhline(y=results['max'], color='orange', linestyle=':', alpha=0.7, label=f"Max: {results['max']:.4f} ms")
    ax1.axhline(y=results['min'], color='purple', linestyle=':', alpha=0.7, label=f"Min: {results['min']:.4f} ms")
    ax1.set_xlabel('Sample Number')
    ax1.set_ylabel('Scan Cycle Time (ms)')
    ax1.set_title('Scan Cycle Time Over Samples')
    ax1.legend(loc='upper right', fontsize=8)

    # 2. Histogram with KDE
    ax2 = axes[0, 1]
    ax2.hist(durations, bins=50, density=True, alpha=0.7, color='steelblue', edgecolor='white', label='Histogram')
    # KDE
    kde_x = np.linspace(results['min'] - 0.001, results['max'] + 0.001, 1000)
    kde = stats.gaussian_kde(durations)
    ax2.plot(kde_x, kde(kde_x), 'r-', linewidth=2, label='KDE')
    ax2.axvline(x=results['mean'], color='green', linestyle='-', label=f"Avg: {results['mean']:.4f} ms")
    ax2.axvline(x=1.0, color='purple', linestyle='--', label='Expected (1.0 ms)')
    ax2.set_xlabel('Scan Cycle Time (ms)')
    ax2.set_ylabel('Density')
    ax2.set_title('Distribution of Scan Cycle Times')
    ax2.legend(fontsize=8)

    # 3. Box plot
    ax3 = axes[1, 0]
    bp = ax3.boxplot(durations, vert=True, patch_artist=True,
                     boxprops=dict(facecolor='lightblue', color='steelblue'),
                     medianprops=dict(color='red', linewidth=2))
    ax3.set_ylabel('Scan Cycle Time (ms)')
    ax3.set_title('Box Plot of Scan Cycle Times')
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
    # Example usage
    print("=" * 60)
    print("Scan Cycle Time Analysis — ESP32 OpenPLC")
    print("=" * 60)

    # Load data (replace with your actual data file)
    # durations = load_scan_cycle_data('data/scan_cycle_data.csv')

    # For demonstration, generate synthetic data matching your results
    np.random.seed(42)
    # Bimodal distribution matching your findings (~0.998 ms and ~1.000 ms peaks)
    n_samples = 4995
    durations = np.concatenate([
        np.random.normal(0.998, 0.0005, int(n_samples * 0.6)),
        np.random.normal(1.000, 0.0005, int(n_samples * 0.4))
    ])

    # Analyze
    results = analyze_scan_cycle(durations)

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
    plot_scan_cycle_analysis(durations, results, save_path='results/scan_cycle_analysis.png')

if __name__ == '__main__':
    main()
