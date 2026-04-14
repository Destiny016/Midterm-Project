# Destiny Harris
# 04/13/2026
# Midterm project: Build a Secure Data Transmission App with Hashing and Encryption

#This program will show:
# 1. User login
# 2. Role-based access control
# 3. SHA-256 hashing
# 4. Symmetric encryption and decryption
# 5. Integrity verification by comparing hashes

import hashlib
from cryptography.fernet import Fernet

# Hardcoded users for a simple login system

users = {
    "admin": {"password": "admin123", "role": "admin"},
    "user": {"password": "user123", "role": "user"}
}

# Function for login
def login():
    print("=== Login ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Check if username exists and password matches
    if username in users and users[username]["password"] == password:
        print("Login successful.")
        return users[username]["role"]
    else:
        print("Invalid username or password.")
        return None

# Function to create SHA-256 hash of a message
def hash_message(message):
    return hashlib.sha256(message.encode()).hexdigest()

# Function to generate a symmetric key
def generate_key():
    return Fernet.generate_key()

# Function to encrypt a message
def encrypt_message(message, key):
    f = Fernet(key)
    encrypted = f.encrypt(message.encode())
    return encrypted

# Function to decrypt a message
def decrypt_message(encrypted_message, key):
    f = Fernet(key)
    decrypted = f.decrypt(encrypted_message)
    return decrypted.decode()

# Main program
def main():
    role = login()

    # Stop program if login fails
    if role is None:
        return

    print(f"Your role is: {role}")

    # Role based access control
    # Admin can encrypt, decrypt, and verify integrity
    # User can only hash and encrypt
    message = input("\nEnter a message: ")

    # Step 1: Hash the original message
    original_hash = hash_message(message)
    print("\nOriginal SHA-256 Hash:")
    print(original_hash)

    # Step 2: Generate encryption key
    key = generate_key()
    print("\nGenerated Symmetric Key:")
    print(key.decode())

    # Step 3: Encrypt the message
    encrypted_message = encrypt_message(message, key)
    print("\nEncrypted Message:")
    print(encrypted_message.decode())

    # If user role is admin, allow decryption and integrity check
    if role == "admin":
        # Step 4: Decrypt the message
        decrypted_message = decrypt_message(encrypted_message, key)
        print("\nDecrypted Message:")
        print(decrypted_message)

        # Step 5: Hash decrypted message
        decrypted_hash = hash_message(decrypted_message)
        print("\nHash of Decrypted Message:")
        print(decrypted_hash)

        # Step 6: Compare hashes to verify integrity
        if original_hash == decrypted_hash:
            print("\nIntegrity Verified: The hashes match.")
        else:
            print("\nIntegrity Failed: The hashes do not match.")

    else:
        print("\nAs a user, you can hash and encrypt messages.")
        print("Only admin can decrypt and verify integrity.")

# Run the program
main()