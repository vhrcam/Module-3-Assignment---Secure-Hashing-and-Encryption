import hashlib
import os

def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

def hash_file(filename):
    try:
        with open(filename, "rb") as f:
            file_data = f.read()
            return hashlib.sha256(file_data).hexdigest()
    except FileNotFoundError:
        return "File not found."
    
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


users = {
    "admin": {"password": sha256_hash("admin123"), "role": "admin"},
    "user": {"password": sha256_hash("user123"), "role": "user"}
}

def login():
    username = input("Username: ")
    password = input("Password: ")

    if username in users:
        hashed_input = sha256_hash(password)
        if hashed_input == users[username]["password"]:
            print("Login successful!")
            return users[username]["role"]
    
    print("Invalid login.")
    return None


def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Hash Text")
        print("2. Hash File")
        print("3. Encrypt Text")
        print("4. Decrypt Text")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            text = input("Enter text: ")
            print("SHA-256:", sha256_hash(text))

        elif choice == "2":
            filename = input("Enter file name: ")
            print("File Hash:", hash_file(filename))

        elif choice == "3":
            text = input("Enter text: ")
            shift = int(input("Shift: "))
            print("Encrypted:", caesar_encrypt(text, shift))

        elif choice == "4":
            text = input("Enter text: ")
            shift = int(input("Shift: "))
            print("Decrypted:", caesar_decrypt(text, shift))

        elif choice == "5":
            break


def user_menu():
    while True:
        print("\n--- User Menu ---")
        print("1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            text = input("Enter text: ")
            shift = int(input("Shift: "))
            print("Encrypted:", caesar_encrypt(text, shift))

        elif choice == "2":
            text = input("Enter text: ")
            shift = int(input("Shift: "))
            print("Decrypted:", caesar_decrypt(text, shift))

        elif choice == "3":
            break


def main():
    role = login()

    if role == "admin":
        admin_menu()
    elif role == "user":
        user_menu()


if __name__ == "__main__":
    main()
