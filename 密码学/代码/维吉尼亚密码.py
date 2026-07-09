import string
plaintext = "Hello, world!"
Key = "google"
def add(c,k):
    if k in string.ascii_lowercase:
        m=ord(k)-ord('a')
    elif k in string.ascii_uppercase:
        m=ord(k)-ord('A')
    if c in string.ascii_lowercase:
        return chr((ord(c)-ord('a')+m)%26+ord('a'))
    elif c in string.ascii_uppercase:
        return chr((ord(c)-ord('A')+m)%26+ord('A'))
def Vernam_encryption(plaintext):
    ciphertext = ""
    index=0
    for char in plaintext:
        if char in string.ascii_letters:
            ciphertext+=add(char,Key[index])
            index=(index+1)%len(Key)
        else:
            ciphertext+=char
    return ciphertext
print(Vernam_encryption(plaintext))