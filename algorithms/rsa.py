def generate_keys(p, q):
    if p <= 1 or q <= 1:
        raise ValueError("Invalid prime numbers")

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3

    while e < phi:
        if gcd(e, phi) == 1:
            break
        e += 2

    d = pow(e, -1, phi)

    return (e, n), (d, n)


def encrypt(text, public_key):
    e, n = public_key

    result = []

    for char in text:
        value = ord(char)
        if value >= n:
            raise ValueError("Key size is too small")

        result.append(pow(value, e, n))

    return result


def decrypt(ciphertext, private_key):
    d, n = private_key

    result = ""

    for value in ciphertext:
        result += chr(pow(value, d, n))

    return result


from math import gcd