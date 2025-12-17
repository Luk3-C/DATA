#Luke Chandler
#Encrypting and Decrypting a file

import os
import random

file_name = "Poe1.txt"

def generaterandom(file_name):
    generatekey = random.randint(13, 255)

    with open(file_name, "r", encoding='utf-8') as input_file:
        text = input_file.read()

    encrypted_file_name = file_name.split('.')[0] + '.enc'
    with open(encrypted_file_name, 'w', encoding ='utf-8') as encrypted_file:
        encrypted_file.write(str(generatekey) + '\n')


    encrypted_text = ''.join(chr(ord(l) + generatekey) for l in text)
    encrypted_file.write(encrypted_text)

    print("File is encrypted")

generaterandom("poe1.txt")






