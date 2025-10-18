# Architecture Notes

## Threat Model

The system assumes:
- An untrusted transmission channel where an attacker can passively eavesdrop or actively tamper with frames.
- A trusted edge gateway (the receiver) where decryption keys are securely stored.
- Compromised sensor inputs — this is what the Edge-AI layer is designed to catch.

## Why two layers?

AES alone protects confidentiality and integrity of the frame in transit, but doesn't help if the sensor itself is fooled into reporting bad data (e.g., an attacker physically heating a temperature sensor, or replacing a node with a malicious one whose key has been stolen).

The Edge-AI detector adds a behavioral check: even if a frame decrypts cleanly, its values need to fall within the expected operational distribution. Out-of-distribution readings trigger an alert.

## Why Isolation Forest?

Considered alternatives:
- Autoencoder reconstruction error — needs more compute, larger model
- One-Class SVM — slower inference, doesn't scale well with feature count
- Statistical thresholds (3-sigma) — too rigid, misses correlated anomalies

Isolation Forest balances detection quality with edge feasibility: 100 trees, ~50 KB serialized, sub-millisecond predictions.

## Future hardening

- Replace flat-file channel with MQTT over TLS
- Add HMAC for message authentication (currently only confidentiality via CBC)
- Replay protection via per-message nonce + sliding window
- Move from synthetic baseline to real device-specific baseline
