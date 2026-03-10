import polybe_encrypt


def caesar_encrypt(text, shift):
    """
    Encrypts the given text using Caesar cipher with the specified shift.
    Shifts every character by its ASCII code (0-255).
    Args:
        text (str): The input string to encrypt.
        shift (int): The number of positions to shift each character.
    Returns:
        str: The encrypted string.
    """
    result = []
    for char in text:
        # Encrypt every character using its ASCII code
        encrypted = chr((ord(char) + shift) % 256)
        result.append(encrypted)
    return ''.join(result)

def caesar_decrypt(text, shift):
    """
    Decrypts the given text that was encrypted using Caesar cipher with the specified shift.
    Reverses the ASCII shift applied during encryption.
    Args:
        text (str): The input string to decrypt.
        shift (int): The number of positions to shift each character back.
    Returns:
        str: The decrypted string.
    """
    return caesar_encrypt(text, -shift)

def caesar_brute_force(text):
    """
    Attempts to decrypt the given text by trying all possible ASCII shifts (0-255).
    Args:
        text (str): The input string to brute-force decrypt.
    Returns:
        list: A list of tuples containing the shift and the corresponding decrypted string.
    """
    results = []
    for shift in range(256):
        decrypted = caesar_decrypt(text, shift)
        results.append((shift, decrypted))
    return results




if __name__ == "__main__":
    plaintext = "I am Tahar!"
    shift = 68415894631846531
    encrypted = caesar_encrypt(plaintext, shift)
    encrypted_hex = ' '.join(f'{ord(c):02x}' for c in encrypted)
    print(f"Encrypted (hex): {encrypted_hex}")

    decrypted = caesar_decrypt(encrypted, shift)
    print(f"Decrypted: {decrypted}")

    print("\nBrute Force Results:")
    for s, d in caesar_brute_force(encrypted):
        try:
            print(f"Shift {s}: {d}")
        except UnicodeEncodeError:
            d_hex = ' '.join(f'{ord(c):02x}' for c in d)
            print(f"Shift {s} (hex): {d_hex}")



    plaintext_polybe = "HELLO WORLD"
    key_polybe = "KEYWORD"  
    encrypted_polybe = polybe_encrypt.polybe_encryption(plaintext_polybe, key_polybe)
    print(f"\nPolybe Encrypted: {encrypted_polybe}")                
    