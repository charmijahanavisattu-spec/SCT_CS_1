# Caesar Cipher Program

def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():  # Only shift alphabets
            shift_base = 65 if char.isupper() else 97
            if mode == 'encrypt':
                result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
            elif mode == 'decrypt':
                result += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            result += char  # Keep spaces, numbers, and symbols unchanged
    return result


# Main Program
if __name__ == "__main__":
    message = input("Enter your message: ")
    shift = int(input("Enter shift value: "))
    choice = input("Do you want to encrypt or decrypt? (encrypt/decrypt): ").lower()

    if choice == 'encrypt':
        encrypted_text = caesar_cipher(message, shift, 'encrypt')
        print("Encrypted message:", encrypted_text)

    elif choice == 'decrypt':
        decrypted_text = caesar_cipher(message, shift, 'decrypt')
        print("Decrypted message:", decrypted_text)

    else:
        print("Invalid choice! Please enter 'encrypt' or 'decrypt'.")
