"""
AES-128 CBC decryption for received IoT data.
"""

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from dotenv import load_dotenv
import base64
import json
import os

load_dotenv()

KEY = os.getenv("AES_KEY", "1234567890abcdef").encode()

if len(KEY) != 16:
    raise ValueError("AES_KEY must be exactly 16 bytes for AES-128.")


def decrypt(enc_data: str) -> dict:
    """Decrypt base64-encoded ciphertext and return original dict."""
    raw = base64.b64decode(enc_data)

    iv = raw[:16]
    encrypted = raw[16:]

    cipher = AES.new(KEY, AES.MODE_CBC, iv=iv)
    decrypted_bytes = cipher.decrypt(encrypted)
    decrypted_data = unpad(decrypted_bytes, 16).decode()

    return json.loads(decrypted_data)


if __name__ == "__main__":
    encrypted_input = input("Enter encrypted data:\n")
    decrypted = decrypt(encrypted_input)
    print("\nDecrypted Data:")
    print(decrypted)
