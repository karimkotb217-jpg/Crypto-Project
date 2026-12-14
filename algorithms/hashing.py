import hashlib

def encrypt(text, algorithm="sha256"):
    text = text.encode()

    if algorithm == "md5":
        return hashlib.md5(text).hexdigest()

    elif algorithm == "sha1":
        return hashlib.sha1(text).hexdigest()

    elif algorithm == "sha256":
        return hashlib.sha256(text).hexdigest()

    elif algorithm == "sha512":
        return hashlib.sha512(text).hexdigest()

    else:
        raise ValueError("Unsupported hash algorithm")


def verify(text, hashed_text, algorithm="sha256"):
    return encrypt(text, algorithm) == hashed_text