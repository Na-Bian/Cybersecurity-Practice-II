import random
import string
def affine_encrypt(plaintext, a, b):
    ciphertext = ""
    for char in plaintext:
        if char in string.ascii_lowercase:
            x = (ord(char) - 97)
            y = (a * x + b) % 26
            ciphertext += chr(y + 97)
        elif char in string.ascii_uppercase:
            x = (ord(char) - 65)
            y = (a * x + b) % 26
            ciphertext += chr(y + 65)
        else:
            ciphertext += char
    return ciphertext
plaintext = "Hello, world!"
a = 23
b = random.randrange(1, 26)
ciphertext = affine_encrypt(plaintext, a, b)
print(a,b,ciphertext)