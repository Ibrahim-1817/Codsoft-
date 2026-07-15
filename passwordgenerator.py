import random

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890@#$%&"

length = int(input("Enter password length: "))

password = ""
password2=""
password3=""

for i in range(length):
    password += random.choice(characters)
    password2 += random.choice(characters)
    password3 += random.choice(characters)
print("Generated Password:", password)
print("Generated Password:", password2)
print("Generated Password:", password3)