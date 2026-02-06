# This program demonstrates a Vigenère cipher, a polyalphabetic substitution cipher
# that uses a keyword to encrypt a message.

def encrypt_vigenere(plaintext, key):
    """
    Encrypts a plaintext message using a Vigenère cipher.

    Args:
        plaintext (str): The message to encrypt.
        key (str): The keyword to use for encryption.

    Returns:
        str: The encrypted ciphertext.
    """
    ciphertext = ""
    key_index = 0
    key_len = len(key)
    
    # Normalize the key to a single case to simplify calculations
    key = key.lower()

    for char in plaintext:
        if 'a' <= char <= 'z':
            # Get the shift from the current key character
            shift = ord(key[key_index % key_len]) - ord('a')
            
            # Apply the shift and wrap around the alphabet
            new_char_code = (ord(char) - ord('a') + shift) % 26 + ord('a')
            ciphertext += chr(new_char_code)
            
            # Move to the next key character
            key_index += 1
            
        elif 'A' <= char <= 'Z':
            # Get the shift from the current key character
            shift = ord(key[key_index % key_len]) - ord('a')
            
            # Apply the shift and wrap around the alphabet
            new_char_code = (ord(char) - ord('A') + shift) % 26 + ord('A')
            ciphertext += chr(new_char_code)
            
            # Move to the next key character
            key_index += 1
            
        else:
            # If the character is not an alphabet letter, leave it unchanged
            ciphertext += char
    
    return ciphertext

def decrypt_vigenere(ciphertext, key):
    """
    Decrypts a ciphertext message using a Vigenère cipher.

    Args:
        ciphertext (str): The message to decrypt.
        key (str): The keyword used for encryption.

    Returns:
        str: The decrypted plaintext.
    """
    plaintext = ""
    key_index = 0
    key_len = len(key)
    
    # Normalize the key to a single case to simplify calculations
    key = key.lower()

    for char in ciphertext:
        if 'a' <= char <= 'z':
            # Get the shift from the current key character
            shift = ord(key[key_index % key_len]) - ord('a')
            
            # Apply the reverse shift and wrap around the alphabet
            new_char_code = (ord(char) - ord('a') - shift) % 26 + ord('a')
            plaintext += chr(new_char_code)
            
            # Move to the next key character
            key_index += 1
            
        elif 'A' <= char <= 'Z':
            # Get the shift from the current key character
            shift = ord(key[key_index % key_len]) - ord('a')
            
            # Apply the reverse shift and wrap around the alphabet
            new_char_code = (ord(char) - ord('A') - shift) % 26 + ord('A')
            plaintext += chr(new_char_code)
            
            # Move to the next key character
            key_index += 1
            
        else:
            # If the character is not an alphabet letter, leave it unchanged
            plaintext += char
            
    return plaintext

# --- Example Usage ---
if __name__ == "__main__":
    message = "The quick brown fox jumps over the lazy dog."
    cipher_key = "lemon"
    
    print(f"Original message: {message}")
    print(f"Cipher key: {cipher_key}")
    
    # Encrypt the message
    encrypted_message = encrypt_vigenere(message, cipher_key)
    print(f"\nEncrypted message: {encrypted_message}")
    
    # Decrypt the message
    decrypted_message = decrypt_vigenere(encrypted_message, cipher_key)
    print(f"Decrypted message: {decrypted_message}")