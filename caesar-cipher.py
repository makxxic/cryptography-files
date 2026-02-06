# This program demonstrates a Caesar cipher, a simple substitution cipher
# where each letter is shifted a fixed number of positions down the alphabet.

def encrypt_caesar(plaintext, shift):
    """
    Encrypts a plaintext message using a Caesar cipher.

    Args:
        plaintext (str): The message to encrypt.
        shift (int): The number of positions to shift each letter.

    Returns:
        str: The encrypted ciphertext.
    """
    result = ""
    for char in plaintext:
        # Check if the character is an uppercase letter
        if 'A' <= char <= 'Z':
            start = ord('A') # ASCII code for 'A'
            # Apply the shift and wrap around the alphabet
            new_char_code = (ord(char) - start + shift) % 26 + start # Wrap around using modulo 26
            result += chr(new_char_code) # Convert back to character and append to result
        # Check if the character is a lowercase letter
        elif 'a' <= char <= 'z':
            start = ord('a') # ASCII code for 'a'
            # Apply the shift and wrap around the alphabet
            new_char_code = (ord(char) - start + shift) % 26 + start
            result += chr(new_char_code)
        else:
            # If the character is not an alphabet letter, leave it unchanged
            result += char
    return result

def decrypt_caesar(ciphertext, shift):
    """
    Decrypts a ciphertext message using a Caesar cipher.

    Args:
        ciphertext (str): The message to decrypt.
        shift (int): The number of positions the letters were shifted during encryption.

    Returns:
        str: The decrypted plaintext.
    """
    # Decrypting is the same as encrypting with a negative shift
    return encrypt_caesar(ciphertext, -shift)

# --- Example Usage ---
if __name__ == "__main__": 
    message = "The quick brown fox jumps over the lazy dog."
    shift_amount = 3
    
    print(f"Original message: {message}")
    print(f"Shift amount: {shift_amount}")
    
    # Encrypt the message
    encrypted_message = encrypt_caesar(message, shift_amount)
    print(f"\nEncrypted message: {encrypted_message}")
    
    # Decrypt the message
    decrypted_message = decrypt_caesar(encrypted_message, shift_amount)
    print(f"Decrypted message: {decrypted_message}")
    
    # Demonstrate with a negative shift (which is equivalent to wrapping)
    print("\n--- Another example with a negative shift ---")
    message_2 = "Hello World!"
    shift_amount_2 = -5
    print(f"Original message: {message_2}")
    print(f"Shift amount: {shift_amount_2}")

    encrypted_message_2 = encrypt_caesar(message_2, shift_amount_2)
    print(f"\nEncrypted message: {encrypted_message_2}")

    decrypted_message_2 = decrypt_caesar(encrypted_message_2, shift_amount_2)
    print(f"Decrypted message: {decrypted_message_2}")
