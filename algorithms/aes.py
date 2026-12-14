from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

def encrypt(text, key):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    key = key.encode()

    if len(key) not in (16, 24, 32):
        raise ValueError("Key must be 16, 24 or 32 bytes")

    cipher = AES.new(key, AES.MODE_ECB)
    encrypted = cipher.encrypt(pad(text.encode(), AES.block_size))

    return base64.b64encode(encrypted).decode()


def decrypt(text, key):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    key = key.encode()

    if len(key) not in (16, 24, 32):
        raise ValueError("Key must be 16, 24 or 32 bytes")

    cipher = AES.new(key, AES.MODE_ECB)
    encrypted = base64.b64decode(text)
    decrypted = unpad(cipher.decrypt(encrypted), AES.block_size)

    return decrypted.decode()