import hashlib
import os
import base64

from dotenv import load_dotenv
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.fernet import Fernet

load_dotenv()

# Load existing RSA private key from environment
private_key = serialization.load_pem_private_key(
    base64.b64decode(os.environ["RSA_PRIVATE_KEY"], validate=True),
    password=None
)

# Derive public key from private key
public_key = private_key.public_key()


def sha256_hash(data):
    return hashlib.sha256(data).hexdigest()


def hybrid_encrypt(data):

    # Generate AES key
    aes_key = Fernet.generate_key()

    # Encrypt file
    f = Fernet(aes_key)
    encrypted_data = f.encrypt(data)

    # Encrypt AES key using RSA
    encrypted_aes_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return encrypted_data, encrypted_aes_key


def hybrid_decrypt(encrypted_data, encrypted_key_value):

    if isinstance(encrypted_key_value, str):
        encrypted_key = bytes.fromhex(encrypted_key_value)

    elif isinstance(encrypted_key_value, bytes):
        try:
            encrypted_key = bytes.fromhex(
                encrypted_key_value.decode()
            )
        except (ValueError, UnicodeDecodeError):
            encrypted_key = encrypted_key_value

    else:
        raise ValueError("Invalid encrypted key format")

    # Decrypt AES key using RSA
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Decrypt file
    fernet = Fernet(aes_key)
    decrypted_data = fernet.decrypt(encrypted_data)

    return decrypted_data
