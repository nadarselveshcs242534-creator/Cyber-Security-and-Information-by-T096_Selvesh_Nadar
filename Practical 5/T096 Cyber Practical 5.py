def get_integer_input(prompt_text, default_val):
    """Helper function to get an integer from the user or use a default."""
    user_input = input(prompt_text).strip()
    if not user_input:
        return default_val
    try:
        return int(user_input)
    except ValueError:
        print(f"Invalid input. Using default value: {default_val}")
        return default_val

def user_defined_diffie_hellman():
    print("--- User-Defined Diffie-Hellman Key Exchange ---\n")
    print("Press [ENTER] on any prompt to use the default values.\n")

    # Step 1: Define Public Parameters (p and g)
    print("--- 1. Public Parameters (Shared on the Network) ---")
    p = get_integer_input("Enter a prime number 'p' (default 23): ", 23)
    g = get_integer_input("Enter a generator base 'g' (default 5): ", 5)
    
    print(f"\n[Publicly Known] Prime (p) = {p}, Generator (g) = {g}\n")

    # Step 2: Alice's Side
    print("--- 2. Alice's Computer ---")
    alice_private_key = get_integer_input(f"Enter Alice's secret key 'a' (must be between 1 and {p-1}, default 4): ", 4)
    
    # Alice calculates: A = (g^a) mod p
    alice_public_key = pow(g, alice_private_key, p)
    print(f"Alice mathematically computes her public key (A): {g}^{alice_private_key} mod {p} = {alice_public_key}")
    print(f"Alice sends Public Key [{alice_public_key}] to Bob.\n")

    # Step 3: Bob's Side
    print("--- 3. Bob's Computer ---")
    bob_private_key = get_integer_input(f"Enter Bob's secret key 'b' (must be between 1 and {p-1}, default 3): ", 3)
    
    # Bob calculates: B = (g^b) mod p
    bob_public_key = pow(g, bob_private_key, p)
    print(f"Bob mathematically computes his public key (B): {g}^{bob_private_key} mod {p} = {bob_public_key}")
    print(f"Bob sends Public Key [{bob_public_key}] to Alice.\n")

    # Step 4: The Shared Secret Calculation
    print("--- 4. Computing the Shared Secret ---")
    
    # Alice calculates: (B^a) mod p
    alice_shared_secret = pow(bob_public_key, alice_private_key, p)
    print(f"Alice takes Bob's public key [{bob_public_key}] and calculates: {bob_public_key}^{alice_private_key} mod {p} = {alice_shared_secret}")

    # Bob calculates: (A^b) mod p
    bob_shared_secret = pow(alice_public_key, bob_private_key, p)
    print(f"Bob takes Alice's public key [{alice_public_key}] and calculates: {alice_public_key}^{bob_private_key} mod {p} = {bob_shared_secret}\n")

    # Step 5: Verification
    if alice_shared_secret == bob_shared_secret:
        print(f"✅ SUCCESS! Both arrived at the identical shared secret: {alice_shared_secret}")
    else:
        print("❌ ERROR: The shared secrets do not match. (Check if 'p' was actually a prime number!)")

if __name__ == "__main__":
    user_defined_diffie_hellman()
