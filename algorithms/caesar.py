def encrypt(text, shift):
    if not isinstance(text, str):
        raise TypeError("Text must be a string")

    if not isinstance(shift, int):
        raise TypeError("Shift must be an integer")

    shift %= 26
    result = ""


    for char in text:
        if 'A' <= char <= 'Z':
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif 'a' <= char <= 'z':
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def brute_force(text):
    return {
        shift: decrypt(text, shift)
        for shift in range(26)
    }