import base64
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

def generate_key_pair():
    """Generates an RSA public/private key pair."""
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048, 
    )
    public_key = private_key.public_key()
    return private_key, public_key

def sign_message(message: bytes, private_key) -> bytes:
    """Signs a message using the private key and PSS padding."""
    signature = private_key.sign(
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    return signature

def verify_signature(message: bytes, signature: bytes, public_key) -> bool:
    """Verifies the signature of a message using the public key."""
    try:
        public_key.verify(
            signature,
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True 
    except Exception:
        return False 

# ==========================================
# Interactive User-Defined Demo 
# ==========================================
if __name__ == "__main__":
    print("--- Interactive RSA Digital Signature Demo ---\n")
    
    # 1. Generate the keys
    print("Generating RSA Key Pair... (This might take a fraction of a second)")
    private_key, public_key = generate_key_pair()
    print("✅ Keys generated successfully.\n")
    
    # 2. Get user input for the message
    user_text = input("Enter the message you want to sign:\n> ")
    
    # Cryptography library requires bytes, so we encode the string
    original_message = user_text.encode('utf-8') 
    
    # 3. Sign the message
    signature = sign_message(original_message, private_key)
    print(f"\n✅ Message signed!")
    print(f"Generated Signature (base64 snippet): {base64.b64encode(signature).decode()[:50]}...\n")
    
    # 4. Interactive Verification Phase
    print("--- Verification Phase ---")
    print("To test the verification, try typing the exact same message to see it pass.")
    print("Or, change even a single letter/space to simulate a tampered message and watch it fail.")
    
    test_text = input("\nEnter the message to verify against the signature:\n> ")
    message_to_verify = test_text.encode('utf-8')
    
    print("\nVerifying...")
    is_valid = verify_signature(message_to_verify, signature, public_key)
    
    # 5. Output Results
    if is_valid:
        print("Result: ✅ VALID - The signature matches! The message is authentic and intact.")
    else:
        print("Result: ❌ INVALID - Verification failed! The message was tampered with or is incorrect.")
