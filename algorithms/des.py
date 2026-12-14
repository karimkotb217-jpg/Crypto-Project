from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

def encrypt(text, key):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    key = key.encode()

    if len(key) != 8:
        raise ValueError("Key must be 8 bytes")

    cipher = DES.new(key, DES.MODE_ECB)
    encrypted = cipher.encrypt(pad(text.encode(), DES.block_size))

    return base64.b64encode(encrypted).decode()


def decrypt(text, key):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    key = key.encode()

    if len(key) != 8:
        raise ValueError("Key must be 8 bytes")

    cipher = DES.new(key, DES.MODE_ECB)
    encrypted = base64.b64decode(text)
    decrypted = unpad(cipher.decrypt(encrypted), DES.block_size)

    return decrypted.decode()