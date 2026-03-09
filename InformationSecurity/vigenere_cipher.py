# Vigenère Cipher

## Global Section
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

## prepare_vigenere_text(text)
def prepare_vigenere_text(text):
    text = text.upper()
    prepared = ""
    for char in text:
        if char in alphabet or char == " ":
            prepared += char
    return prepared

## Generate Repeated Key
def generate_vigenere_key(text, key):
    text = prepare_vigenere_text(text)
    key = key.upper()
    generated_key = ""
    key_index = 0 
    
    for char in text:
        if char in alphabet:
            generated_key += key[key_index % len(key)] 
            key_index += 1
        else:
            generated_key += char
            
    return generated_key

# vigenere_encrypt(plaintext, key)
def vigenere_encrypt(plaintext, key):
    plaintext = prepare_vigenere_text(plaintext)
    
    full_key = generate_vigenere_key(plaintext, key)
    ciphertext = ""
    
    for p, k in zip(plaintext, full_key):
        if p in alphabet:
            c = (alphabet.index(p) + alphabet.index(k)) % 26
            ciphertext += alphabet[c]
        else:
            ciphertext += p
            
    return ciphertext

# vigenere_decrypt(ciphertext, key)
def vigenere_decrypt(ciphertext, key):
    ciphertext = prepare_vigenere_text(ciphertext)
    full_key = generate_vigenere_key(ciphertext, key)
    plaintext = ""
    
    for c, k in zip(ciphertext, full_key):
        if c in alphabet:
            p = (alphabet.index(c) - alphabet.index(k)) % 26
            plaintext += alphabet[p]
        else:
            plaintext += c
            
    return plaintext

int("=== Vigenère Cipher Program ===")
message = input("Enter the message: ")
key = input("Enter the keyword: ")
encrypted = vigenere_encrypt(message, key)
decrypted = vigenere_decrypt(encrypted, key)
print("\nPrepared Plaintext:", prepare_vigenere_text(message))
print("Prepared Key :", generate_vigenere_key(message, key))