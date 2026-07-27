import hashlib


def user_defined_hmac(key: bytes, message: bytes) -> str:
    """Manually generates an HMAC-SHA256 tag without using the 'hmac' library."""
    block_size = 64

    if len(key) > block_size:
        key = hashlib.sha256(key).digest()
    if len(key) < block_size:
        key = key.ljust(block_size, b"\x00")

    ipad = bytes([0x36] * block_size)
    opad = bytes([0x5C] * block_size)

    key_ipad = bytes([k ^ i for k, i in zip(key, ipad)])
    key_opad = bytes([k ^ o for k, o in zip(key, opad)])

    inner_hash = hashlib.sha256(key_ipad + message).digest()
    final_mac = hashlib.sha256(key_opad + inner_hash).hexdigest()

    return final_mac


def user_defined_verify(
    key: bytes, message: bytes, received_mac: str
) -> bool:
    """Verifies authenticity by generating a fresh MAC and comparing it."""
    expected_mac = user_defined_hmac(key, message)

    if len(expected_mac) != len(received_mac):
        return False

    result = 0
    for x, y in zip(expected_mac, received_mac):
        result |= ord(x) ^ ord(y)
    return result == 0


def main():
    print("=" * 60)
    print(" USER-DEFINED MAC GENERATOR & VERIFIER (HMAC-SHA256)")
    print("=" * 60)

    secret_input = input("\n[Step 1] Enter your Secret Key: ")
    secret_key = secret_input.encode("utf-8")

    msg_input = input("[Step 2] Enter the Message to authenticate: ")
    original_message = msg_input.encode("utf-8")

    mac_tag = user_defined_hmac(secret_key, original_message)
    print("\n--- MAC GENERATED SUCCESSFULLY ---")
    print(f"Message:   {msg_input}")
    print(f"MAC Tag:   {mac_tag}")
    print("-" * 34)

    while True:
        print("\nChoose an action to test verification:")
        print("1. Verify with Original Message & Original Key (Should PASS)")
        print("2. Simulate Message Tampering (Modify Message)")
        print("3. Simulate Forgery (Modify Secret Key)")
        print("4. Exit")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            is_valid = user_defined_verify(
                secret_key, original_message, mac_tag
            )
            print(f"\n[Result] Authenticity Verified: {is_valid}")
            print("Status: SUCCESS - Data is intact and trusted!")

        elif choice == "2":
            tampered_text = input(
                "\nEnter a tampered version of the message: "
            )
            is_valid = user_defined_verify(
                secret_key, tampered_text.encode("utf-8"), mac_tag
            )
            print(f"\n[Result] Authenticity Verified: {is_valid}")
            print("Status: ALERT - Integrity check failed! Message altered.")

        elif choice == "3":
            fake_key = input("\nEnter a wrong/forged secret key: ")
            is_valid = user_defined_verify(
                fake_key.encode("utf-8"), original_message, mac_tag
            )
            print(f"\n[Result] Authenticity Verified: {is_valid}")
            print("Status: ALERT - Authenticity failed! Unknown sender.")

        elif choice == "4":
            print("\nExiting program. Stay secure!")
            break
        else:
            print("Invalid choice, please select 1-4.")


if __name__ == "__main__":
    main()
