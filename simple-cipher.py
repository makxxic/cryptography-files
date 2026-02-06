# The standard English alphabet
# This is our reference "plaintext alphabet".
# Each letter’s position (index) will be used to look up its encrypted substitute.
ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def encrypt(plaintext, key):
    """
    Encrypts a plaintext message using a simple substitution cipher.
    
    Args:
        plaintext (str): The message to encrypt.
        key (str): The substitution key, a shuffled version of the alphabet.
        
    Returns:
        str: The encrypted ciphertext.
    """
    ciphertext = "" # Starts with an empty ciphertext string to build the result.
    
    # Ensure both plaintext and key are the same case for consistency
    plaintext = plaintext.lower()
    
    # Check if the key is a valid permutation of the alphabet
    if sorted(key) != sorted(ALPHABET):
        print("Error: The provided key is not a valid permutation of the alphabet.")
        return ""

    for char in plaintext:
        if char in ALPHABET:
            # Find the position of the character in the alphabet
            index = ALPHABET.find(char)
            # Use the index to find the corresponding character in the key
            # Append the substituted character to the ciphertext
            ciphertext += key[index]
        else:
            # If the character is not in the alphabet, leave it unchanged
            ciphertext += char
    return ciphertext

def decrypt(ciphertext, key):
    """
    Decrypts a ciphertext message using a simple substitution cipher.
    
    Args:
        ciphertext (str): The message to decrypt.
        key (str): The substitution key used for encryption.
        
    Returns:
        str: The decrypted plaintext.
    """
    plaintext = ""
    # Ensure ciphertext is lowercase for decryption logic
    ciphertext = ciphertext.lower()
    
    # Check for a valid key (same as encryption)
    if sorted(key) != sorted(ALPHABET):
        print("Error: The provided key is not a valid permutation of the alphabet.")
        return ""

    for char in ciphertext:
        if char in key:
            # Find the position of the character in the key
            index = key.find(char)
            # Use the index to find the corresponding original character in the alphabet
            plaintext += ALPHABET[index]
        else:
            # If the character is not in the key (e.g., space), leave it unchanged
            plaintext += char
    return plaintext

# Example Usage
# Define a substitution key (must be a permutation of the alphabet)
# Defines the substitution key, which is another string of 26 letters.
# Here, it’s the alphabet shifted by one (a → b, b → c, …, z → a).
# This is essentially a Caesar cipher with shift = 1.
my_key = "qwertyuiopasdfghjklzxcvbnm"
#
message = "Hello, world!"

encrypted_message = encrypt(message, my_key)
print(f"Original message: {message}")
print(f"Encrypted message: {encrypted_message}")

decrypted_message = decrypt(encrypted_message, my_key)
print(f"Decrypted message: {decrypted_message}")