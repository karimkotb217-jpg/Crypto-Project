def generate_matrix(key):
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    matrix = []
    used = set()

    for char in key + alphabet:
        if char.isalpha() and char not in used:
            used.add(char)
            matrix.append(char)

    return [matrix[i:i + 5] for i in range(0, 25, 5)]


def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col

    raise ValueError("Character not found")


def prepare_text(text):
    text = ''.join(
        char for char in text.upper()
        if char.isalpha()
    ).replace("J", "I")

    pairs = []
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 >= len(text):
            second = 'X'
            i += 1
        elif text[i] == text[i + 1]:
            second = 'X'
            i += 1
        else:
            second = text[i + 1]
            i += 2

        pairs.append(first + second)

    return pairs


def encrypt(text, key):
    matrix = generate_matrix(key)
    pairs = prepare_text(text)
    result = ""

    for pair in pairs:
        r1, c1 = find_position(matrix, pair[0])
        r2, c2 = find_position(matrix, pair[1])

        if r1 == r2:
            result += matrix[r1][(c1 + 1) % 5]
            result += matrix[r2][(c2 + 1) % 5]

        elif c1 == c2:
            result += matrix[(r1 + 1) % 5][c1]
            result += matrix[(r2 + 1) % 5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


def decrypt(text, key):
    matrix = generate_matrix(key)
    text = ''.join(
        char for char in text.upper()
        if char.isalpha()
    ).replace("J", "I")

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext length must be even")

    result = ""

    for i in range(0, len(text), 2):
        r1, c1 = find_position(matrix, text[i])
        r2, c2 = find_position(matrix, text[i + 1])

        if r1 == r2:
            result += matrix[r1][(c1 - 1) % 5]
            result += matrix[r2][(c2 - 1) % 5]

        elif c1 == c2:
            result += matrix[(r1 - 1) % 5][c1]
            result += matrix[(r2 - 1) % 5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result