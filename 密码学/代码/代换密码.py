alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
key = "QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm"

def substitution_encrypt(plain_text):
    cipher_text = ""
    for char in plain_text:
        if char in alphabet:
            index = alphabet.index(char)
            cipher_text += key[index]
        else:
            cipher_text += char
    return cipher_text

message = "Hello World!"
encrypted_message = substitution_encrypt(message)
print(encrypted_message)