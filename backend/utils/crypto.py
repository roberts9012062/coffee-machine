from cryptography.fernet import Fernet
import base64
import os
from dotenv import load_dotenv

load_dotenv()

def get_cipher_suite():
    secret_key = os.getenv('SECRET_KEY')
    if not secret_key:
        raise RuntimeError('SECRET_KEY environment variable is required for encryption.')
    import hashlib
    # Derive a 32-byte key from SECRET_KEY
    key = hashlib.sha256(secret_key.encode()).digest()
    # URL-safe base64 encode
    key_b64 = base64.urlsafe_b64encode(key)
    return Fernet(key_b64)

def encrypt_value(value):
    if not value:
        return None
    try:
        cipher_suite = get_cipher_suite()
        return cipher_suite.encrypt(value.encode()).decode()
    except Exception as e:
        print(f"Encryption error: {e}")
        return None

def decrypt_value(encrypted_value):
    if not encrypted_value:
        return None
    try:
        cipher_suite = get_cipher_suite()
        return cipher_suite.decrypt(encrypted_value.encode()).decode()
    except Exception as e:
        print(f"Decryption error: {e}")
        return None
