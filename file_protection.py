
from cryptography.fernet import Fernet

# Generate a secret key
key = Fernet.generate_key()

# Save the key
with open("secret.key", "wb") as f:
    f.write(key)

# Create encryption object
cipher = Fernet(key)

# Read original file
with open("sample.txt", "rb") as f:
    data = f.read()

# Encrypt file content
encrypted_data = cipher.encrypt(data)

# Save encrypted file
with open("protected.txt", "wb") as f:
    f.write(encrypted_data)

print("File encrypted successfully!")

# Decrypt file content
with open("protected.txt", "rb") as f:
    encrypted_data = f.read()

decrypted_data = cipher.decrypt(encrypted_data)

# Restore original file
with open("restored.txt", "wb") as f:
    f.write(decrypted_data)

print("File decrypted successfully!")
print("Original file restored!")
