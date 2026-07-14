import json
import os
import random
import string
from getpass import getpass

FILE_NAME = "passwords.json"
MASTER_PASSWORD = "admin123"

# Load passwords
def load_passwords():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

# Save passwords
def save_passwords(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Generate random password
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

# Add password
def add_password(data):
    website = input("Website: ")
    username = input("Username: ")

    choice = input("Generate password? (y/n): ")

    if choice.lower() == "y":
        password = generate_password()
        print("Generated Password:", password)
    else:
        password = getpass("Enter Password: ")

    data[website] = {
        "username": username,
        "password": password
    }

    save_passwords(data)
    print("Password saved successfully.")

# View passwords
def view_passwords(data):
    if not data:
        print("No passwords saved.")
        return

    print("\nSaved Accounts")
    print("-" * 40)

    for website, details in data.items():
        print("Website :", website)
        print("Username:", details["username"])
        print("Password:", details["password"])
        print("-" * 40)

# Search password
def search_password(data):
    website = input("Enter website: ")

    if website in data:
        print("Username:", data[website]["username"])
        print("Password:", data[website]["password"])
    else:
        print("Website not found.")

# Delete password
def delete_password(data):
    website = input("Enter website to delete: ")

    if website in data:
        del data[website]
        save_passwords(data)
        print("Password deleted.")
    else:
        print("Website not found.")

# Update password
def update_password(data):
    website = input("Enter website: ")

    if website in data:
        new_password = getpass("Enter new password: ")
        data[website]["password"] = new_password
        save_passwords(data)
        print("Password updated successfully.")
    else:
        print("Website not found.")

# Login
def login():
    print("===== Secure Password Manager =====")
    password = getpass("Enter Master Password: ")

    if password == MASTER_PASSWORD:
        print("Login Successful\n")
        return True
    else:
        print("Incorrect Password.")
        return False

# Main Program
if login():
    passwords = load_passwords()

    while True:
        print("\n===== MENU =====")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Password")
        print("4. Update Password")
        print("5. Delete Password")
        print("6. Generate Random Password")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_password(passwords)

        elif choice == "2":
            view_passwords(passwords)

        elif choice == "3":
            search_password(passwords)

        elif choice == "4":
            update_password(passwords)

        elif choice == "5":
            delete_password(passwords)

        elif choice == "6":
            print("Generated Password:", generate_password())

        elif choice == "7":
            print("Thank you for using Password Manager!")
            break

        else:
            print("Invalid choice.")