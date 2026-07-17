# Source Code

OpenPLC programs exported as PLCOpen XML format.

## Programs

### 01-scan-cycle-test/

**ScanCycleTime.plcxml** — Paradox Run logic

- Toggle output every scan cycle using NC contact of same coil
- Measures scan cycle frequency via oscilloscope
- Expected: 1ms per cycle → 500Hz square wave

### 02-io-latency-test/

**PulseGenerator.plcxml** — TON-based pulse generator

- Two TON timers create 50ms HIGH / 50ms LOW square wave
- Hardware loopback: PulseOut1 → Physical wire → PulseIn → PulseOut2
- Measures input-to-output latency via oscilloscope cursors

### 02-motor-control/

**MotorControl.plcxml** — Full motor control with safety features

- Session timing (28s active + 2s idle)
- Trigger generation (FWD, REV, STOP)
- Forward/Reverse motor control with latching
- Directional interlock (prevents shoot-through)
- Error LED (collision detection)
- Safety timer (1.5s cooldown before direction change)

## How to Run

1. Install [OpenPLC Editor](https://www.openplcproject.com/)
2. Open the `.plcxml` file
3. Flash to ESP32 using OpenPLC Runtime
4. Connect hardware as shown in wiring diagrams

## Pin Mapping

### Scan Cycle Test
| ESP32 Pin | Signal |
|-----------|--------|
| D22 (or any GPIO) | ScanCycleOut (toggle output) |

### I/O Latency Test
| ESP32 Pin | Signal | Direction |
|-----------|--------|-----------|
| D22 | PulseOut1 | Output (pulse generator) |
| D17 | PulseIn | Input (loopback from PulseOut1) |
| D23 | PulseOut2 | Output (response indicator) |

### Motor Control
| ESP32 Pin | Signal | Destination |
|-----------|--------|-------------|
| D22 | Forward Motor | L298N IN1, DAQ D8 |
| D23 | Reverse Motor | L298N IN2, DAQ D9 |
| D25 | Enable Session | DAQ D7 |
| D26 | Error LED | DAQ D10 |
| D27 | Safety Timer LED | DAQ D11 |
| D13 | FWD Trigger | DAQ D4, ESP32 D17 |
| D14 | REV Trigger | DAQ D5, ESP32 D18 |
| D21 | STOP Trigger | DAQ D6, ESP32 D19 |
