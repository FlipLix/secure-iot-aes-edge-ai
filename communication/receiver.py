"""
Receives encrypted IoT data, decrypts it, and runs Edge-AI intrusion detection.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from encryption.aes_decrypt import decrypt
from edge_ai.intrusion_detector import IntrusionDetector


def receive(input_path="data/transmission.txt"):
    """Read transmission file, decrypt, and analyze for intrusions."""
    if not os.path.exists(input_path):
        print(f"[ERROR] No transmission file at {input_path}. Run sender first.")
        return None

    with open(input_path, "r") as f:
        lines = f.readlines()

    encrypted = lines[0].strip()
    timestamp = lines[1].strip() if len(lines) > 1 else "unknown"

    try:
        decrypted = decrypt(encrypted)
    except Exception as e:
        print(f"[ALERT] Decryption failed — possible tampering. Error: {e}")
        return None

    print(f"\n[RECEIVED @ {timestamp}]")
    print(f"[DECRYPTED] {decrypted}")

    # Run Edge-AI intrusion detection
    detector = IntrusionDetector()
    is_anomaly, score = detector.predict(decrypted)

    if is_anomaly:
        print(f"[!! INTRUSION ALERT] Anomaly score: {score:.3f}")
    else:
        print(f"[OK] Reading looks normal. Score: {score:.3f}")

    return decrypted


if __name__ == "__main__":
    receive()
