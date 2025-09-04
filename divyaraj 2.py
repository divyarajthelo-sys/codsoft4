import random
import string

def generate_password(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def check_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    if length >= 12 and has_upper and has_digit and has_special:
        return "Strong"
    elif length >= 8:
        return "Medium"
    else:
        return "Weak"

length = int(input("Enter password length: "))
pwd = generate_password(length)
strength = check_strength(pwd)
print("Generated Password:", pwd)
print("Strength:", strength)
