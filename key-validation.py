# ---  Functions for a general substitution cipher key ---
import random
# The standard English alphabet
ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def generate_key():
    """
    Generates a valid random substitution cipher key.

    Returns:
        str: A randomly shuffled version of the alphabet.
    """
    alphabet_list = list(ALPHABET)
    random.shuffle(alphabet_list)
    return "".join(alphabet_list)

def validate_key(key):
    """
    Validates if a given string is a valid substitution key.

    A valid key must be a permutation of the standard alphabet.

    Args:
        key (str): The key string to validate.

    Returns:
        bool: True if the key is valid, False otherwise.
    """
    key_lower = key.lower()
    if len(key_lower) != len(ALPHABET):
        print(f"Error: Key must be {len(ALPHABET)} characters long.")
        return False
    
    # Check if the sorted characters of the key match the sorted alphabet
    if sorted(key_lower) != sorted(ALPHABET):
        print("Error: Key must contain a valid permutation of the alphabet.")
        return False

    return True

# --- Functions for a general substitution cipher using a generated key ---

def encrypt_substitution(plaintext, key):
    """
    Encrypts a plaintext message using a simple substitution cipher with a key.

    Args:
        plaintext (str): The message to encrypt.
        key (str): The substitution key.

    Returns:
        str: The encrypted ciphertext.
    """
    if not validate_key(key):
        return "Invalid key. Encryption failed."

    ciphertext = ""
    key_lower = key.lower()

    for char in plaintext:
        if 'a' <= char <= 'z':
            index = ord(char) - ord('a')
            ciphertext += key_lower[index]
        elif 'A' <= char <= 'Z':
            index = ord(char) - ord('A')
            ciphertext += key[index]
        else:
            ciphertext += char
    return ciphertext

def decrypt_substitution(ciphertext, key):
    """
    Decrypts a ciphertext message using a simple substitution cipher with a key.

    Args:
        ciphertext (str): The message to decrypt.
        key (str): The substitution key.

    Returns:
        str: The decrypted plaintext.
    """
    if not validate_key(key):
        return "Invalid key. Decryption failed."

    plaintext = ""
    key_lower = key.lower()

    for char in ciphertext:
        if char.isalpha():
            # Handle both cases by finding the character's index in the key
            if char.islower():
                index = key_lower.find(char)
                plaintext += ALPHABET[index]
            else: # isupper()
                index = key.find(char)
                plaintext += ALPHABET[index].upper()
        else:
            plaintext += char
    return plaintext
# Example usage
if __name__ == "__main__":
    # Generate and validate a random key
    random_key = generate_key()
    print(f"Generated Key: {random_key}")
    print(f"Is the key valid? {validate_key(random_key)}") 

# Example plaintext
# Demonstration of the new key functions and a general substitution cipher
print("\n--- Demonstration of General Substitution Cipher ---")
    
# 1. Generate a random valid key
substitution_key = generate_key()
print(f"\nGenerated a new random key: {substitution_key}")
    
# 2. Validate the generated key
is_valid = validate_key(substitution_key)
print(f"Is the generated key valid? {is_valid}")

# 3. Encrypt and decrypt a message using the generated key
my_message = "Hello, Cryptography Class!"
encrypted_with_key = encrypt_substitution(my_message, substitution_key)
print(f"\nOriginal message: {my_message}")
print(f"Encrypted message: {encrypted_with_key}")
    
decrypted_with_key = decrypt_substitution(encrypted_with_key, substitution_key)
print(f"Decrypted message: {decrypted_with_key}")
    
# 4. Demonstrate invalid keys
print("\n--- Demonstrating an Invalid Key ---")
invalid_key_short = "zyxw"
print(f"Validating short key '{invalid_key_short}':")
validate_key(invalid_key_short)
    
invalid_key_duplicate = "zabcdefghijklmnopqrstuvwxyza"
print(f"\nValidating key with duplicate characters '{invalid_key_duplicate}':")