# Affine Cipher
## Global Definitions
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
## Modular Inverse Section 
def mod_inverse(a,m):
    for i in range(m):
        if (a*i)% m==1:
            return i
    return None
## Encryption Section 
def affine_encrypt(plaintext,a,b):
    plaintext = plaintext.upper()
    ciphertext = ""
    for char in plaintext:
        if char in alphabet:
            x = alphabet.index(char)
            y = (a*x+b)%26
            ciphertext +=alphabet[y]
        else:
            ciphertext += char
    return ciphertext
# Decryption Section
def affine_decrypt(ciphertext,a,b):
    a_inv = mod_inverse(a,26)
    plaintext =""
    if a_inv is None:
        return"invalid key"
    for char in ciphertext:
        if char in alphabet:
            y = alphabet.index(char)
            x = (a_inv*(y-b))%26
            plaintext += alphabet[x]
        else:
            plaintext += char
    return plaintext

# Main'
message = input("Enter the message: ")
a = int(input("Enter value for a: "))
b = int(input("Enter value for b: "))
encrypted = affine_encrypt(message, a, b)
decrypted = affine_decrypt(encrypted, a, b)
print("\nResults")
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
