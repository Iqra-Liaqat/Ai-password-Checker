from src.password_checker import check_password_strength
import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choice(characters) for _ in range(length))

print("\n🔐 PASSWORD GENERATOR & STRENGTH CHECKER 🔐\n")

choice = input("Do you want to generate a password? (yes/no): ")

if choice.lower() == "yes":
    length = int(input("Enter password length: "))
    password = generate_password(length)
    print("\nGenerated Password:", password)
else:
    password = input("\nEnter your password: ")

strength = check_password_strength(password)
print("\nPassword Strength:", strength)
