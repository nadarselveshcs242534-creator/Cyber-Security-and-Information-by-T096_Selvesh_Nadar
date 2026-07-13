print("T096 Selvesh Nadar Practical 1\n")

def caesar_cipher(text, shift, mode="encrypt"):
    """Encrypts or decrypts text using a Caesar substitution cipher."""
    result = ""
    
    # Reverse the shift for decryption
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            # Determine if the character is uppercase or lowercase
            ascii_offset = 65 if char.isupper() else 97
            
            # Apply the shift and wrap around the alphabet using modulo 26
            new_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            result += new_char
        else:
            # Leave numbers, punctuation, and spaces as they are
            result += char
            
    return result

def main():
    print("--- Classical Substitution Cipher (Caesar) ---")
    
    while True:
        mode = input("\nDo you want to (e)ncrypt, (d)ecrypt, or (q)uit? ").lower()
        
        if mode == 'q':
            print("Goodbye!")
            break
        elif mode not in ['e', 'd']:
            print("Invalid choice. Please enter 'e', 'd', or 'q'.")
            continue
            
        text = input("Enter your message: ")
        
        try:
            shift = int(input("Enter the shift value (e.g., 3): "))
        except ValueError:
            print("Shift value must be an integer.")
            continue
            
        if mode == 'e':
            output = caesar_cipher(text, shift, "encrypt")
            print(f"\nEncrypted Message: {output}")
        else:
            output = caesar_cipher(text, shift, "decrypt")
            print(f"\nDecrypted Message: {output}")

if __name__ == "__main__":
    main()
