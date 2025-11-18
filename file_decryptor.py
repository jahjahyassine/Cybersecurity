import os
from cryptography import fernet

password = "test"

while True:
    test_pswd = input("Enter the password to decrypt the files: ")
    if test_pswd == password:
        decrypted_Files = []

        with open("key.txt", "rb") as thekey:
            key = thekey.read()

        for file in os.listdir():
            if os.path.isfile(file):
                if file != "file_encryptor.py" and file != "file_decryptor.py" and file != "key.txt":
                    decrypted_Files.append(file)

        for file in decrypted_Files:
            with open(file, "rb") as thefile:
                encrypted_content = thefile.read()

            decrypted_content = fernet.Fernet(key).decrypt(encrypted_content)
            
            with open(file, "wb") as thefile:
                thefile.write(decrypted_content)
        break
    else:
        print("Try Again!")