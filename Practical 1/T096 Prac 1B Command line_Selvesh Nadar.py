def rail_fence_encrypt(text, rails):
    """Encrypts text using the Rail Fence transposition cipher."""
    if rails <= 1 or rails >= len(text):
        return text
    
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    
    for char in text:
        fence[rail].append(char)
        rail += direction
        
        # Change direction if we hit the top or bottom rail
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    return "".join("".join(r) for r in fence)

def rail_fence_decrypt(text, rails):
    """Decrypts text using the Rail Fence transposition cipher."""
    if rails <= 1 or rails >= len(text):
        return text
        
    # Step 1: Mark the places in the grid where the characters should go
    fence = [['' for _ in range(len(text))] for _ in range(rails)]
    rail = 0
    direction = 1
    
    for i in range(len(text)):
        fence[rail][i] = '*'
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    # Step 2: Fill the marked places with the encrypted text characters
    index = 0
    for r in range(rails):
        for c in range(len(text)):
            if fence[r][c] == '*' and index < len(text):
                fence[r][c] = text[index]
                index += 1
                
    # Step 3: Read the matrix in a zig-zag pattern to reconstruct the original text
    result = []
    rail = 0
    direction = 1
    for i in range(len(text)):
        result.append(fence[rail][i])
        rail += direction
        if rail == rails - 1 or rail == 0:
            direction *= -1
            
    return "".join(result)

def main():
    print("--- Classical Transposition Cipher (Rail Fence) ---")
    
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
            rails = int(input("Enter the number of rails (e.g., 3): "))
        except ValueError:
            print("Number of rails must be an integer.")
            continue
            
        if mode == 'e':
            output = rail_fence_encrypt(text, rails)
            print(f"\nEncrypted Message: {output}")
        else:
            output = rail_fence_decrypt(text, rails)
            print(f"\nDecrypted Message: {output}")

if __name__ == "__main__":
    main()
