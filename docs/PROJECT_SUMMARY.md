# Project Summary for CV/LinkedIn

## One-Line Description

Validated open-source PLC feasibility by achieving 5-11x faster performance than commercial PLCs using ESP32 + OpenPLC for motor control applications.

---

## CV Entry (Full Version)

**OpenPLC on ESP32 vs Commercial PLC: DC Motor Control Validation** | Independent Research Project
*Hasanuddin University | 2026*

- Designed a 3-tier empirical benchmarking methodology to validate open-source PLC performance against industrial standards
- Achieved scan cycle time of 0.9986 ms (5-11x faster than Siemens S7-1214C and Omron CP1L)
- Measured peak-to-peak jitter of 6.0-12.0 µs (83x below industrial tolerance threshold of <1,000 µs)
- Validated reliability over 750 continuous operation sessions (~6.5 hours) with zero memory leaks or timing drift
- Implemented industrial safety features: directional interlock, 1.5s safety timer, collision detection
- First empirical study to report jitter data for both open-source and commercial PLC platforms
- Technologies: ESP32, OpenPLC, IEC 61131-3 Ladder Diagram, Arduino DAQ, Python, Oscilloscope

---

## CV Entry (Short Version)

**OpenPLC Soft-PLC Validation on ESP32** | Thesis Project
*Hasanuddin University | 2026*

- Proved $10 ESP32 outperforms $500+ commercial PLCs for non-critical industrial automation
- 1ms scan cycle, 6-12µs jitter, 750-session endurance test with zero degradation
- Industrial safety: interlock, safety timer, collision detection

---

## LinkedIn About Section

Electrical Engineering graduate with hands-on experience in PLC programming and industrial automation validation. My thesis project demonstrated that open-source alternatives (ESP32 + OpenPLC) can achieve performance that meets or exceeds commercial PLCs at 1/50th the cost.

Key achievements:
• Designed 3-tier testing methodology for empirical PLC validation
• Achieved 1ms scan cycle time (5-11x faster than Siemens/Omron)
• Measured jitter 83x below industrial tolerance threshold
• Validated 750-session endurance with zero degradation
• Implemented industrial safety features (interlock, safety timer)

Passionate about democratizing industrial automation through open-source technology. Currently seeking opportunities in control systems engineering.

---

## Key Metrics for Interviews

| Metric | Value | Context |
|--------|-------|---------|
| Scan Cycle Time | 0.9986 ms | 5-11x faster than commercial PLCs |
| I/O Latency | 0.999 ms | Single scan cycle completion |
| Jitter | 6.0-12.0 µs | 83x below industrial tolerance |
| Endurance | 750 sessions | ~6.5 hours continuous |
| Sample Size | 4,995 + 999 | Statistical significance |
| Cost Comparison | $10 vs $500+ | 50x cost reduction |

---

## Technical Skills Demonstrated

### PLC Programming
- IEC 61131-3 Ladder Diagram
- OpenPLC Runtime configuration
- Timer-based sequencing (TON, TP)
- Comparator logic (GE, LT)
- Latching and interlock circuits

### Industrial Safety
- Directional interlock (Forward/Reverse protection)
- Safety timer (1.5s cooldown)
- Error detection (collision instruction rejection)
- Fail-safe logic design

### Measurement & Instrumentation
- Oscilloscope operation (GW Instek GDS-1102A-U)
- Microsecond-resolution timing measurement
- Hardware loopback configuration
- Independent DAQ system design

### Data Analysis
- Statistical analysis (mean, std, jitter)
- Histogram and KDE visualization
- Session overlay technique
- Python (NumPy, Matplotlib, Seaborn)

### Hardware
- ESP32 (FreeRTOS, GPIO, timing)
- Arduino UNO (serial data logging)
- L298N H-Bridge motor driver
- DC motor with encoder feedback
- Power supply isolation (buck converters)
