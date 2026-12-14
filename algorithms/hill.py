from math import gcd

def encrypt(text, key):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    n = len(key)
    text = text.upper().replace(" ", "")

    if not key or any(len(row) != n for row in key):
        raise ValueError("Key must be a square matrix")

    if any(not char.isalpha() or not char.isascii() for char in text):
        raise ValueError("Text must contain English letters only")

    while len(text) % n != 0:
        text += 'X'

    result = ""

    for i in range(0, len(text), n):
        block = text[i:i+n]

        for row in range(n):
            value = 0

            for col in range(n):
                value += key[row][col] * (ord(block[col]) - 65)

            result += chr(value % 26 + 65)

    return result


def determinant(matrix):
    n = len(matrix)

    if n == 1:
        return matrix[0][0]

    det = 0

    for col in range(n):
        minor = [
            [matrix[row][j] for j in range(n) if j != col]
            for row in range(1, n)
        ]

        det += (-1) ** col * matrix[0][col] * determinant(minor)

    return det


def mod_inverse(a, m):
    for i in range(m):
        if (a * i) % m == 1:
            return i

    raise ValueError("No modular inverse exists")


def get_inverse_key(key):
    n = len(key)
    det = determinant(key) % 26

    if gcd(det, 26) != 1:
        raise ValueError("Invalid key matrix")

    det_inv = mod_inverse(det, 26)

    inverse_key = []

    for row in range(n):
        inverse_row = []

        for col in range(n):
            minor = [
                [key[i][j] for j in range(n) if j != col]
                for i in range(n) if i != row
            ]

            cofactor = (-1) ** (row + col) * determinant(minor)

            inverse_row.append((det_inv * cofactor) % 26)

        inverse_key.append(inverse_row)

    return [list(row) for row in zip(*inverse_key)]


def decrypt(text, key):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    text = text.upper().replace(" ", "")
    n = len(key)

    if not key or any(len(row) != n for row in key):
        raise ValueError("Key must be a square matrix")

    if len(text) % n != 0:
        raise ValueError("Invalid ciphertext length")

    if any(not char.isalpha() or not char.isascii() for char in text):
        raise ValueError("Text must contain English letters only")

    inverse_key = get_inverse_key(key)
    result = ""

    for i in range(0, len(text), n):
        block = text[i:i+n]

        for row in range(n):
            value = 0

            for col in range(n):
                value += inverse_key[row][col] * (ord(block[col]) - 65)

            result += chr(value % 26 + 65)

    return result