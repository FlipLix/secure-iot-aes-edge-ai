"""
Simulates an IoT device sending encrypted sensor data.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from encryption.aes_encrypt import encrypt
from datetime import datetime
import random


def generate_sensor_reading(device_id="ESP32_01"):
    """Simulate a sensor reading from an IoT device."""
    return {
        "device_id": device_id,
        "temperature": round(random.uniform(20, 45), 1),
        "humidity": round(random.uniform(40, 90), 1),
        "gas_level": random.randint(50, 500)
    }


def send(data, output_path="data/transmission.txt"):
    """Encrypt and write data to transmission file (stand-in for real transport)."""
    timestamp = str(datetime.now())
    encrypted = encrypt(data)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        f.write(encrypted + "\n")
        f.write(timestamp)

    print(f"\n[SENT] {timestamp}")
    print(f"[ENCRYPTED] {encrypted}")
    return encrypted


if __name__ == "__main__":
    reading = generate_sensor_reading()
    print(f"\n[SENSOR] {reading}")
    send(reading)
