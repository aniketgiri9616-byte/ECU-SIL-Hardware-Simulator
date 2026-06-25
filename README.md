\# Dual-Node ECU Hardware Simulator \& Edge Diagnostic Network



A Software-in-the-Loop (SIL) automotive simulation environment that models a dual-node Electronic Control Unit (ECU) communication network. The system simulates an EV Powertrain/BMS node broadcasting real-time CAN telemetry, features a deterministic Fault Injection Engine to synthesize hazardous vehicle states, and deploys an Edge Monitoring Node to perform real-time hexadecimal payload decoding and anomaly detection.



\## 📌 Project Objectives \& Scope

\* \*\*Hardware-less Validation:\*\* Build a functional multi-node automotive communication layout completely in a virtualized Linux environment (WSL/Kali Linux).

\* \*\*Signal \& Payload Processing:\*\* Implement precise serialization and deserialization of raw automotive diagnostic data (packing engineering values into 16-bit and 8-bit hex payloads).

\* \*\*Fault Injection \& Testing:\*\* Create a robust test-bed capable of safely simulating EV powertrain anomalies like Battery Voltage Sag and Thermal Runaway.

\* \*\*Edge Intelligence:\*\* Implement low-latency rule-based diagnostics at the node receiver level to parse frames and flag system status changes instantaneously.



\---



\## ⚙️ System Architecture



The simulation environment mimics a physical automotive network structure using a zero-overhead virtual network bus layer:







\[ Node 1: Powertrain/BMS Simulator ]

│ (Generates Data / Injects Critical Faults)

▼

┌────────────────────────────────────────────────────────┐

│  Virtual Comm Bus (UDP Multicast / SocketCAN Emulation) │

└────────────────────────────────────────────────────────┘

▲

│ (Intercepts Raw Hexadecimal Frames)

\[ Node 2: Edge Diagnostic \& Monitoring ECU ]





\### CAN Message Matrix / DBC Mapping

Data is packetized into a standard \*\*8-byte (64-bit) CAN frame Data Field\*\* under Arbitration ID `0x0A1` (Powertrain Telemetry ID):



| Byte Position | Parameter | Data Type | Bit Length | Description |

|---|---|---|---|---|

| \*\*Byte 0 - 1\*\* | Battery Pack Voltage | Big-Endian Unsigned Integer | 16-bit | Operational range: 350V–400V (Normal) |

| \*\*Byte 2\*\* | Motor Temperature | Unsigned Integer | 8-bit | Operational range: 30°C–80°C (Normal) |

| \*\*Byte 3 - 7\*\* | Reserved / Padding | Unsigned Byte | 40-bit | Set to `0x00` for future expansion |



\---



\## 🛠️ Tech Stack \& Dependencies

\* \*\*OS Environment:\*\* Linux / Windows Subsystem for Linux (WSL2)

\* \*\*Language:\*\* Python 3.x

\* \*\*Core Libraries:\*\* \* `python-can` (Automotive network communication abstraction layer)

&#x20; \* `msgpack` (Binary serialization backend for virtual network framing)



\---



\## 🏃 Refined Execution Guide



\### 1. Prerequisites Installation

Ensure your Linux package lists are updated and dependencies are installed system-wide:

```bash

sudo apt-get update

sudo apt-get install python3-can python3-msgpack -y



2. Execution

Run the diagnostic monitor first so it can latch onto the bus, then initiate the telemetry transmitter in a separate terminal panel.



Terminal 1 (Diagnostic Node 2 Receiver):



Bash

python3 node2\_receiver.py

Terminal 2 (Powertrain Node 1 Sender):



Bash

python3 node1\_sender.py









📊 Verification \& Production OutputThe system actively alternates between normal operating points and synthetic fault states to evaluate diagnostic integrity.Active Terminal Simulation Logs:Plaintext\[ID: 0x0A1] RAW: 017F460000000000 | 383V | 70°C | STATUS: HEALTHY

\[ID: 0x0A1] RAW: 0171240000000000 | 369V | 36°C | STATUS: HEALTHY

\[ID: 0x0A1] RAW: 012D750000000000 | 301V | 117°C | STATUS: 🚨 CRITICAL FAULT DETECTED

&#x20;   \[ANALYTICS] ALERT: Check Battery Cell Isolation. Voltage Sag or Thermal Event Logged.

\[ID: 0x0A1] RAW: 018D2C0000000000 | 397V | 44°C | STATUS: HEALTHY

Quality Control \& Evaluation Analysis

1.Serialization Accuracy: Raw data blocks successfully parse from hexadecimal formats back to accurate human-readable engineering metrics (e.g., 017F mapping identically to 383V).

2.Edge Safety Threshold Enforcement: The diagnostic algorithm successfully trips state flags to CRITICAL the exact millisecond metrics breach safe parameters ($Voltage < 320V$ or $Temperature > 95^\\circ\\text{C}$).

3.Network Robustness: Zero dropped frames or alignment drift observed during continuous high-rate execution toggles.













