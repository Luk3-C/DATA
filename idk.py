import random


def generate_encryption_key():
    genkey = random.randint(13, 255)
    return genkey

def encrypt_file(file_name, genkey):
    encrypted_file_name = file_name.replace('.txt', '.enc')
    try:
        with open(file_name, 'r') as file:
            original_content = file.read()
            encrypted_content = ''
            for char in original_content:
                encrypted_char = chr(ord(char) + genkey)
                encrypted_content += encrypted_char

        with open(encrypted_file_name, 'w') as encrypted_file:
            encrypted_file.write(str(genkey) + '\n')
            encrypted_file.write(encrypted_content)

        print(f"File '{file_name}' encrypted successfully with encryption key: {encryption_key}")
    except FileNotFoundError:
        print(f"Error: File '{file_name}' not found.")


def decrypt_file(encrypted_file_name):
    try:
        with open(encrypted_file_name, 'r') as encrypted_file:
            genkey = int(encrypted_file.readline())
            encrypted_content = encrypted_file.read()
            decrypted_content = ''
            for char in encrypted_content:
                decrypted_char = chr(ord(char) - genkey)
                decrypted_content += decrypted_char
        return decrypted_content
    except FileNotFoundError:
        print(f"Error: Encrypted file '{encrypted_file_name}' not found.")
    except ValueError:
        print("Error: Invalid encryption key found in the encrypted file.")


def main():
    while True:
        print("\nMenu:")
        print("1. Encrypt a file")
        print("2. Decrypt an encrypted file")
        print("3. Exit")
        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == '1':
            file_name = input("Enter the name of the file to encrypt (including extension): ")
            genkey = generate_encryption_key()
            encrypt_file(file_name, genkey)

        elif choice == '2':
            encrypted_file_name = input("Enter the name of the encrypted file to decrypt (including extension): ")
            decrypted_content = decrypt_file(encrypted_file_name)
            if decrypted_content:
                print("Decrypted content:")
                print(decrypted_content)

        elif choice == '3':
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()