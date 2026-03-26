import os
import hashlib
from cryptography.fernet import Fernet

def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    return open("secret.key", "rb").read()

def encrypt_file(filename, key):
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted_data = f.encrypt(data)

    with open(filename + ".enc", "wb") as file:
        file.write(encrypted_data)

    print(" File encrypted successfully!")

def decrypt_file(filename, key):
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    decrypted_data = f.decrypt(data)

    with open("decrypted_" + filename.replace(".enc", ""), "wb") as file:
        file.write(decrypted_data)

    print(" File decrypted successfully!")

def generate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()

def save_hash(filename):
    hash_value = generate_hash(filename)

    with open(filename + ".hash", "w") as file:
        file.write(hash_value)

    print(" Hash saved!")

def verify_hash(filename):
    hash_file = filename + ".hash"

    if not os.path.exists(hash_file):
        print(" No hash file found!")
        return

    with open(hash_file, "r") as file:
        original_hash = file.read()

    current_hash = generate_hash(filename)

    if original_hash == current_hash:
        print("File integrity verified (no changes)")
    else:
        print(" File has been modified!")

def main():
    if not os.path.exists("secret.key"):
        generate_key()

    key = load_key()

    while True:
        print("\n1. Encrypt File")
        print("2. Decrypt File")
        print("3. Generate Hash")
        print("4. Verify Hash")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            filename = input("Enter file name: ")
            encrypt_file(filename, key)

        elif choice == "2":
            filename = input("Enter encrypted file name: ")
            decrypt_file(filename, key)

        elif choice == "3":
            filename = input("Enter file name: ")
            save_hash(filename)

        elif choice == "4":
            filename = input("Enter file name: ")
            verify_hash(filename)

        elif choice == "5":
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()            