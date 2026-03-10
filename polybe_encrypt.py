def polybe_encryption(plain_text, key):
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZabcdefghiklmnpqrstuvwxyza"
    key = key.upper()
    key_matrix = []
    for char in key:
        if char in alphabet and char not in key_matrix:
            key_matrix.append(char)
    for char in alphabet:
        if char not in key_matrix:
            key_matrix.append(char)
    key_matrix = [key_matrix[i:i + 5] for i in range(0, 25, 5)]
    
    cipher_text = ""
    for char in plain_text.upper():
        if char in alphabet:
            for i in range(5):
                if char in key_matrix[i]:
                    row = i
                    col = key_matrix[i].index(char)
                    cipher_text += str(row) + str(col)
                    break
        else:
            cipher_text += char
    return cipher_text