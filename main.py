"""
main.py

Simple command-line interface for:
  1) Encrypting a file using 1-byte XOR
  2) Decrypting a file using 1-byte XOR
  3) Attacking an encrypted file using brute-force
"""

from xor_cipher import xor_file
from attack import brute_force_attack


def ask_int(prompt: str, min_value: int = None, max_value: int = None) -> int:
    """
    Ask the user for an integer with optional min/max constraints.
    Keeps asking until valid.
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if min_value is not None and value < min_value:
            print(f"Value must be at least {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Value must be at most {max_value}.")
            continue

        return value


def encrypt_flow():
    print("\n=== Encrypt File ===")
    in_path = input("Input file path: ").strip()
    out_path = input("Output file path: ").strip()
    key = ask_int("Key (0-255): ", 0, 255)

    try:
        xor_file(in_path, out_path, key)
        print(f"Encryption complete. Output: {out_path}")
    except Exception as e:
        print(f"[ERROR] {e}")


def decrypt_flow():
    print("\n=== Decrypt File ===")
    in_path = input("Encrypted file path: ").strip()
    out_path = input("Output file path: ").strip()
    key = ask_int("Key (0-255): ", 0, 255)

    try:
        xor_file(in_path, out_path, key)
        print(f"Decryption complete. Output: {out_path}")
    except Exception as e:
        print(f"[ERROR] {e}")


def attack_flow():
    print("\n=== Attack Encrypted File (Brute Force) ===")
    cipher_path = input("Encrypted file path: ").strip()

    try:
        best_key, preview, score = brute_force_attack(cipher_path)
        print("\n=== Attack Results ===")
        print(f"Best key guess: {best_key}")
        print(f"Score: {score:.2f}")
        print("\nPreview of recovered plaintext:")
        print("-" * 40)
        print(preview)
        print("-" * 40)

        # Optional: ask if user wants to decrypt full file using recovered key
        choice = input("\nUse this key to decrypt the file? (y/n): ").strip().lower()
        if choice == "y":
            out_path = input("Output file path for decrypted data: ").strip()
            try:
                xor_file(cipher_path, out_path, best_key)
                print(f"Decryption complete using recovered key. Output: {out_path}")
            except Exception as e:
                print(f"[ERROR] {e}")

    except Exception as e:
        print(f"[ERROR] {e}")


def main():
    while True:
        print("\n=== Toy XOR File Encryptor ===")
        print("1) Encrypt file")
        print("2) Decrypt file")
        print("3) Attack encrypted file (brute force)")
        print("4) Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            encrypt_flow()
        elif choice == "2":
            decrypt_flow()
        elif choice == "3":
            attack_flow()
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
