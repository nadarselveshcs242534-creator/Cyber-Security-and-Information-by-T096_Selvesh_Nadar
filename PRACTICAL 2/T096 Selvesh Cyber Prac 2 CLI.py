import random

# ==========================================
# CORE RSA MATHEMATICAL LOGIC
# ==========================================
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = extended_gcd(b % a, a)
        return (g, x - (b // a) * y, y)

def mod_inverse(e, phi):
    g, x, y = extended_gcd(e, phi)
    if g != 1:
        raise Exception('Modular inverse does not exist')
    else:
        return x % phi

def is_prime(num):
    if num <= 1: return False
    if num <= 3: return True
    if num % 2 == 0 or num % 3 == 0: return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_prime(min_val, max_val):
    prime = random.randint(min_val, max_val)
    while not is_prime(prime):
        prime = random.randint(min_val, max_val)
    return prime

def generate_keypair():
    p = generate_prime(1000, 5000)
    q = generate_prime(1000, 5000)
    while p == q:
        q = generate_prime(1000, 5000)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = random.randrange(1, phi)
    g = gcd(e, phi)
    while g != 1:
        e = random.randrange(1, phi)
        g = gcd(e, phi)

    d = mod_inverse(e, phi)
    return ((e, n), (d, n))

def encrypt(pk, plaintext):
    key, n = pk
    return [pow(ord(char), key, n) for char in plaintext]

def decrypt(pk, ciphertext):
    key, n = pk
    plain = [chr(pow(char, key, n)) for char in ciphertext]
    return ''.join(plain)

# ==========================================
# COMMAND LINE INTERFACE LOGIC
# ==========================================
def main():
    print("=== RSA Encryption/Decryption CLI ===")
    print("Generating RSA key pair... Please wait.")
    
    public, private = generate_keypair()
    print(f"\n[+] Public Key (e, n): {public}")
    print(f"[+] Private Key (d, n): {private}")
    
    message = input("\nEnter a message to encrypt: ")
    
    encrypted_msg = encrypt(public, message)
    print("\n[+] Encrypted Message (Ciphertext):")
    print(encrypted_msg)
    
    print("\nDecrypting message...")
    decrypted_msg = decrypt(private, encrypted_msg)
    print(f"[+] Decrypted Message: {decrypted_msg}")

if __name__ == '__main__':
    main()
