# Secure IoT Communication System with AES Encryption & Edge-AI Intrusion Detection

> Final-year major project · Department of Electronics & Communication Engineering, Global Academy of Technology (VTU)
> **Status:** In progress

A two-layer security framework for IoT devices:

1. **AES-128 encryption** for confidentiality of sensor data in transit.
2. **Edge-AI intrusion detection** that runs on-device to flag anomalous sensor readings without depending on a cloud-based threat analysis backend.

The motivation is that low-power IoT deployments often can't afford the latency or bandwidth of round-tripping every reading to a cloud SOC. A small ML model running locally can catch obvious tampering and out-of-distribution sensor manipulation in real time.

---

## Architecture

```
   IoT DEVICE                        EDGE GATEWAY
  ┌────────────┐                    ┌──────────────────┐
  │  Sensors   │  encrypted frame   │  Receiver        │
  │  (T, H, G) │ ─────────────────> │  (AES decrypt)   │
  │  AES-128   │                    │        │         │
  │  encrypt   │                    │        ▼         │
  └────────────┘                    │  Edge-AI         │
                                    │  Intrusion       │
                                    │  Detector        │
                                    │  (Isolation      │
                                    │   Forest)        │
                                    └──────────────────┘
                                           │
                                           ▼
                                      ALERT / OK
```

- Sensor data is encrypted on the device using AES-128 in CBC mode with a per-message IV.
- Encrypted frames are transmitted over an untrusted channel (simulated here via a flat file).
- The receiver decrypts the frame and feeds the readings to a locally-running Isolation Forest model that flags out-of-distribution values.

---

## Project Structure

```
.
├── encryption/
│   ├── aes_encrypt.py        # AES-128 CBC encryption
│   └── aes_decrypt.py        # AES-128 CBC decryption
├── communication/
│   ├── sender.py             # Simulates IoT device sending encrypted frames
│   └── receiver.py           # Receives, decrypts, runs intrusion detection
├── edge_ai/
│   └── intrusion_detector.py # Isolation Forest anomaly detector
├── data/
│   └── transmission.txt      # Simulated transmission channel
├── docs/
│   └── architecture.md       # Detailed design notes
├── .env.example
├── requirements.txt
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.9+
- pip

### Setup

```bash
# Clone and enter the project
git clone https://github.com/FlipLix/secure-iot-aes-edge-ai.git
cd secure-iot-aes-edge-ai

# Install dependencies
pip install -r requirements.txt

# Configure your AES key
cp .env.example .env
# Then edit .env and set AES_KEY to a 16-byte key
```

### Run the demo

```bash
# Simulate a sensor reading being sent
python communication/sender.py

# Receive, decrypt, and run intrusion detection
python communication/receiver.py
```

Expected output:
```
[RECEIVED @ 2025-09-12 14:31:08.114]
[DECRYPTED] {'device_id': 'ESP32_01', 'temperature': 28.4, 'humidity': 67.1, 'gas_level': 287}
[OK] Reading looks normal. Score: 0.087
```

---

## Edge-AI Detector

The intrusion detection model is an **Isolation Forest** — chosen for:

- Small memory footprint (~50 KB serialized) suitable for edge deployment
- No GPU required
- Unsupervised: trains on "normal" baseline, doesn't need labeled attack data
- Fast inference (sub-millisecond on commodity hardware)

The current model trains on synthetic baseline data; the next iteration will retrain on a real dataset collected from the deployed sensors over a 2-week baseline period.

---

## Roadmap

- [x] AES-128 CBC encryption / decryption pipeline
- [x] Sender / receiver simulation
- [x] Isolation Forest intrusion detector
- [x] Environment-based key handling
- [ ] Migrate sender to actual ESP32 hardware
- [ ] Replace flat-file channel with MQTT over TLS
- [ ] Train detector on real collected baseline data
- [ ] Add replay-attack detection (timestamp + nonce checking)
- [ ] Performance benchmarks on edge hardware

---

## Notes

This is an academic project. The encryption key handling here is suitable for demo purposes only; a production system would use:

- Per-device keys provisioned at manufacture
- A key rotation schedule
- Hardware-backed key storage (e.g., ESP32 secure boot + flash encryption)

---

## Author

**Shishir K Gowda** · Electronics & Communication Engineering, GAT (VTU)
