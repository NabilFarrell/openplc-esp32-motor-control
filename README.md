# OpenPLC on ESP32 vs Commercial PLC: DC Motor Control Validation

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform: ESP32](https://img.shields.io/badge/Platform-ESP32-blue.svg)](https://www.espressif.com/en/products/socs/esp32)
[![PLC Standard: IEC 61131-3](https://img.shields.io/badge/PLC%20Standard-IEC%2061131--3-green.svg)](https://www.iec.ch/dyn/www/f?p=103:7:0::::FSP_ORG_ID,FSP_LANG_ID:1246,25)
[![OpenPLC](https://img.shields.io/badge/OpenPLC-Soft--PLC-orange.svg)](https://www.openplcproject.com/)

## Overview

This project validates the feasibility of using an **ESP32 microcontroller running OpenPLC** as a low-cost alternative to commercial PLCs for industrial motor control applications. Through rigorous empirical benchmarking, we demonstrate that a **$10 ESP32** can achieve performance that meets or exceeds commercial PLCs costing **$500+**.

The research follows a **3-Tier Testing methodology** — from raw computational performance to integrated system validation with physical actuators — providing empirical evidence for open-source PLC viability in non-critical industrial automation.

---

## Key Findings

| Parameter | ESP32 OpenPLC | Siemens S7-1214C | Omron CP1L | WAGO PFC200 | Industrial Standard |
|-----------|---------------|------------------|------------|-------------|---------------------|
| **Scan Cycle Time/input-to-output latency** | ~1 ms | 6.71 ms | 11.06 ms | 0.74-0.83 ms | 5-15 ms |
| **Jitter (Peak-to-Peak)** | 6.0-12.0 µs | Not reported | Not reported | Not reported | <1,000 µs |

**Key Achievement:** Empirical jitter measurement on SoftPLC (6.0-12.0 µs) — data not available in existing commercial PLC literature.

---

## Problem Statement

Commercial PLCs are the backbone of industrial automation, but their high cost creates barriers for:

- **Small and Medium Enterprises (SMEs)** — Limited budget for automation
- **Educational Institutions** — Insufficient training equipment
- **Developing Countries** — Access to industrial-grade technology

**Question:** Can a $10 open-source alternative (ESP32 + OpenPLC) deliver reliable, deterministic performance for non-critical industrial applications?

---

## Methodology: 3-Tier Testing

```
┌─────────────────────────────────────────────────────────────┐
│                    3-TIER TESTING                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  TIER 1: Raw Performance (Scan Cycle Time)                  │
│  ├── Paradox Run logic (toggle every scan cycle)            │
│  ├── Oscilloscope measurement (µs resolution)               │
│  └── 4,995 samples analyzed                                 │
│                                                             │
│  TIER 2: I/O Latency (Input-to-Output)                     │
│  ├── Hardware loopback configuration                        │
│  ├── Dual-channel oscilloscope measurement                  │
│  └── 999 samples analyzed                                  │
│                                                             │
│  TIER 3: Integrated System (Motor Control)                  │
│  ├── DC motor with encoder feedback                         │
│  ├── Safety interlock + safety timer                        │
│  ├── 750 sessions over ~6.5 hours                          │
│  └── Independent Arduino DAQ for data logging               │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Hardware Setup

### Components

| Component | Specification | Purpose |
|-----------|---------------|---------|
| ESP32 | DevKit V1 (Dual-core LX6, 240MHz) | OpenPLC host platform |
| Arduino UNO | ATmega328P | Independent DAQ logger |
| DC Motor | JGA25-370 (12V) with encoder | Test actuator |
| L298N | Dual H-Bridge driver | Motor power stage |
| Oscilloscope | GW Instek GDS-1102A-U | µs-resolution measurement |
| Power Supply | 12V/5V buck converters | Isolated power distribution |

### System Architecture

![System Block Diagram](diagrams/system-block-diagram.png)

### Session Timing

![Session Timing Diagram](diagrams/session-timing-diagram.png)

### Wiring

![Hardware Setup](photos/wiring-fritzing.jpg)

---

## Results

### Tier 1: Scan Cycle Stability

The ESP32 achieved a scan cycle time of **0.9986 ms** (average) with a peak-to-peak jitter of only **6.0 µs** — that's **0.14% deviation** from the 1ms target. The bimodal distribution in the histogram reveals two FreeRTOS operating modes (with and without background tasks), separated by only 2 µs.

![Scan Cycle Analysis](diagrams/scan-cycle-analysis.png)

### Tier 2: I/O Latency

Input-to-output latency measured at **0.999 ms** with **12.0 µs jitter**, confirming the ESP32 can complete a full scan cycle (read input → execute → write output) within a single millisecond.

![I/O Latency Analysis](diagrams/io-latency-analysis.png)

### Tier 3: Motor Control Validation

750 continuous operation sessions (~6.5 hours) with zero memory leaks, zero timing drift, and zero degradation.

![Session Overlay](diagrams/session-overlay-preprocessed.png)

### Safety Features

The system implements industrial-grade safety logic:

- **Directional Interlock** — Prevents simultaneous Forward/Reverse (shoot-through protection)
- **Safety Timer** — 1.5s cooldown before direction change
- **Error Detection** — Collision instruction rejection with LED indicator

![Safety Timer Jitter](diagrams/stop-safety-timer-jitter.png)

---

## Ladder Diagrams

All programs are written in **Ladder Diagram (LD)** compliant with **IEC 61131-3** standard.

### Tier 1: Raw Performance (Scan Cycle)

![Paradox Run](diagrams/ladder-logic/01-scan-cycle-paradox-run.png)

Toggle output every scan cycle to measure frequency — one period = 2 scan cycles.

### Tier 2: I/O Latency

![Pulse Generator](diagrams/ladder-logic/02-io-latency-pulse-generator.png)

TON-based pulse generator with hardware loopback for input-to-output latency measurement.

### Tier 3: Motor Control

| Logic | Image | Function |
|-------|-------|----------|
| Window Time Conditioning | ![Window Time](diagrams/ladder-logic/03-window-time-conditioning.png) | GE/LT comparators define trigger time windows |
| Trigger Generators | ![Triggers](diagrams/ladder-logic/04-trigger-generators.jpeg) | Forward, Reverse, Stop trigger generation |
| Forward/Reverse Interlock | ![Interlock](diagrams/ladder-logic/06-motor-control-interlock.png) | Latching with NC contacts preventing shoot-through |
| Error Detection | ![Error LED](diagrams/ladder-logic/07-error-led-collision.png) | Detects conflicting FWD+REV instructions |
| Safety Timer | ![Safety](diagrams/ladder-logic/08-safety-stop-timer.png) | 1.5s cooldown before direction change |

---

## Technology Stack

- **PLC Runtime:** [OpenPLC](https://www.openplcproject.com/) v3
- **IDE:** OpenPLC Editor v4.1.2 (IEC 61131-3 compliant)
- **Platform:** ESP32-WROOM-32D (FreeRTOS)
- **Programming:** Ladder Diagram (LD)
- **Measurement:** GW Instek GDS-1102A-U Oscilloscope
- **Data Acquisition:** Arduino UNO (independent logger)
- **Analysis:** Python (NumPy, Matplotlib, Seaborn)

---

## Source Code

PLCOpen XML files are available in the [`src/`](src/) folder. See [`src/README.md`](src/README.md) for pin mapping and setup instructions.

| Program | File | Description |
|---------|------|-------------|
| Scan Cycle Test | [`ScanCycleTime.plcxml`](src/01-scan-cycle-test/ScanCycleTime.plcxml) | Paradox Run for frequency measurement |
| I/O Latency Test | [`PulseGenerator.plcxml`](src/02-io-latency-test/PulseGenerator.plcxml) | TON-based pulse generator with loopback |
| Motor Control | [`MotorControl.plcxml`](src/02-motor-control/MotorControl.plcxml) | Full control with interlock and safety timer |

---

## Limitations

This research focuses on **non-critical industrial automation** (SIL 0 applications):

- Open-loop control only (no PID)
- Single actuator testing
- Laboratory conditions (no EMI, temperature extremes)
- No industrial communication protocols (Modbus, OPC UA)

**Not suitable for:** Safety-critical systems (SIL 1-4) such as emergency shutdown, reactor control, or human-rated machinery.

---

## Future Work

- [ ] Implement closed-loop PID speed control
- [ ] Add Modbus TCP/RTU communication
- [ ] Integrate HMI/SCADA interface
- [ ] Test with multiple actuators (servo, pneumatic)
- [ ] Environmental stress testing (temperature, EMI)

---

## Author

**Muhammad Nabil Farrell**
- Electrical Engineering Graduate, Hasanuddin University
- Email: nabilfarrellid@gmail.com
- LinkedIn: [linkedin.com/in/nabil-farrell](https://www.linkedin.com/in/nabil-farrell/)
- GitHub: [github.com/NabilFarrell](https://github.com/NabilFarrell)

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## Citation

If you use this work in your research, please cite:

```bibtex
@thesis{farrell2026openplc,
  title={Design and Validation of OpenPLC Soft-PLC Performance on ESP32 Using an Empirical Benchmarking Approach},
  author={Farrell, Muhammad Nabil},
  year={2026},
  institution={Hasanuddin University},
  type={Bachelor's Thesis}
}
```

---

## Acknowledgments

- Prof. Dr.-Ing. Ir. Faizal A Samman (Supervisor)
- OpenPLC Project by Thiago Rodrigues Alves
- Autonomy Logic for OpenPLC Editor
