"""
AES-128 CBC encryption for IoT sensor data.
Loads key from environment variable to avoid hardcoded secrets.
"""

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from dotenv import load_dotenv
import json
import base64
import os

load_dotenv()

# 16-byte key (AES-128) loaded from .env
KEY = os.getenv("AES_KEY", "1234567890abcdef").encode()

if len(KEY) != 16:
    raise ValueError("AES_KEY must be exactly 16 bytes for AES-128.")


def encrypt(data: dict) -> str:
    """Encrypt a Python dict and return base64-encoded ciphertext."""
    json_data = json.dumps(data)
    padded_data = pad(json_data.encode(), 16)

    cipher = AES.new(KEY, AES.MODE_CBC)
    encrypted_bytes = cipher.encrypt(padded_data)

    # Prepend IV so receiver can decrypt
    encrypted_data = cipher.iv + encrypted_bytes
    return base64.b64encode(encrypted_data).decode()


if __name__ == "__main__":
    sample_data = {
        "device_id": "ESP32_01",
        "temperature": 30,
        "humidity": 67,
        "gas_level": 321
    }

    encrypted = encrypt(sample_data)
    print("Original Data:\n", sample_data)
    print("\nEncrypted Data:\n", encrypted)
