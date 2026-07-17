# Analysis Scripts

This folder contains Python scripts for analyzing the experimental data collected during the ESP32 OpenPLC validation study.

## Requirements

```bash
pip install numpy matplotlib seaborn scipy pandas
```

## Scripts

### 1. Scan Cycle Time Analysis

```bash
python scan_cycle_analysis.py
```

Analyzes scan cycle time measurements from 4,995 samples. Generates:
- Time series plot with mean, min, max lines
- Histogram with KDE (Kernel Density Estimate)
- Box plot
- Statistical summary table

### 2. I/O Latency Analysis

```bash
python io_latency_analysis.py
```

Analyzes input-to-output latency from 999 samples measured via hardware loopback. Generates similar visualizations as scan cycle analysis.

### 3. Session Overlay Analysis

```bash
python session_overlay_analysis.py
```

Generates the session overlay visualization stacking 750 sessions to detect:
- Timing drift over 6.5 hours of continuous operation
- Consistency of motor control sequences
- Safety timer behavior across all sessions

## Data Format

The scripts expect CSV files with the following format:

**Scan Cycle Data:**
```csv
timestamp_ms,duration_ms
0,0.9986
1,0.9992
...
```

**I/O Latency Data:**
```csv
timestamp_ms,latency_ms
0,0.9990
1,0.9985
...
```

**Session Data:**
```csv
timestamp_ms,rpm,trigger_fwd,trigger_rev,trigger_stop,safety_led,error_led
0,0,0,0,0,0,0
20,0,1,0,0,0,0
...
```

## Output

All plots are saved to the `results/` folder in PNG format (300 DPI) for publication quality.

## Notes

- The scripts currently use synthetic data that matches the experimental results
- To use with actual data, replace the data generation section with CSV loading
- All visualizations follow the style used in the thesis paper
