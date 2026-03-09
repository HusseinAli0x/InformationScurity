# Caesar Cipher 
## Global Definitions
alphbite = "ABCDEFGHIJKLMONPQRSTUVWXYZ"
# Encryptiopn Section
def caeser_encryption (plaintex,shift):
    plaintex = plaintex.upper()
    ciphertext = ""

    for char in plaintex:
        if char in alphbite:
            index = alphbite.index(char)
            new_index = (index + shift)%26
            ciphertext+=alphbite[new_index]
        else:
            ciphertext +=char
    return ciphertext
# Decryption Section
def caeser_decryption(ciphertext,shift):
    ciphertext = ciphertext.upper()
    plaintext = ""
    for char in alphbite:
        if char in alphbite:
         index = alphbite.index(char)
         new_index = (index - shift)%26
         plaintext += alphbite[new_index]
        else:
            plaintext +=char
    return plaintext
# Main
messege = "HELLO WORlD"
shift = 3 

encrypted = caeser_encryption(messege,shift)
decrypted = caeser_decryption(encrypted,shift)

print("Original :", messege)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

