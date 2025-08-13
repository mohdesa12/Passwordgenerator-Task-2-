# Task 1 - Enhanced Password Generator
import random
import string

def welcome():
    print("\n" + "=" * 40)
    print(" Welcome to the Custom Password Generator ")
    print("=" * 40)

def get_user_preferences():
    print("\nPlease answer the following to customize your password:")

    try:
        length = int(input(" Enter desired password length (minimum 4): "))
        if length < 4:
            print(" Password length must be at least 4 characters.")
            return None
    except ValueError:
        print(" Please enter a valid number.")
        return None

    include_upper = input("Include UPPERCASE letters? (yes/no): ").strip().lower() == 'yes'
    include_lower = input("Include lowercase letters? (yes/no): ").strip().lower() == 'yes'
    include_digits = input("Include numbers? (yes/no): ").strip().lower() == 'yes'
    include_symbols = input("Include special characters (!@#$ etc)? (yes/no): ").strip().lower() == 'yes'

    if not any([include_upper, include_lower, include_digits, include_symbols]):
        print(" You must choose at least one character type!")
        return None

    return {
        'length': length,
        'upper': include_upper,
        'lower': include_lower,
        'digits': include_digits,
        'symbols': include_symbols
    }

def build_character_pool(prefs):
    pool = ''
    if prefs['upper']:
        pool += string.ascii_uppercase
    if prefs['lower']:
        pool += string.ascii_lowercase
    if prefs['digits']:
        pool += string.digits
    if prefs['symbols']:
        pool += string.punctuation
    return pool

def generate_password(length, character_pool):
    return ''.join(random.choice(character_pool) for _ in range(length))

def rate_password_strength(pwd):
    strength = 0
    if any(c.islower() for c in pwd):
        strength += 1
    if any(c.isupper() for c in pwd):
        strength += 1
    if any(c.isdigit() for c in pwd):
        strength += 1
    if any(c in string.punctuation for c in pwd):
        strength += 1

    print("\n Password Strength:", end=" ")
    if strength <= 1:
        print("Weak")
    elif strength == 2:
        print("Moderate")
    elif strength == 3:
        print("Strong")
    else:
        print("Very Strong")

def main():
    welcome()
    prefs = get_user_preferences()
    if prefs is None:
        return

    pool = build_character_pool(prefs)
    password = generate_password(prefs['length'], pool)

    print("\n Your generated password is:")
    print("-" * 30)
    print(password)
    print("-" * 30)

    rate_password_strength(password)
    print("\n Run the program again to create more passwords. Stay secure! ")

main()
