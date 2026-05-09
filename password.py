import random
import string

def generate_password(length, use_upper, use_numbers, use_symbols):
    characters = string.ascii_lowercase

    if use_upper == "1":
        characters += string.ascii_uppercase
    if use_numbers == "1":
        characters += string.digits
    if use_symbols == "1":
        characters += string.punctuation

    password = "".join(random.choice(characters) for _ in range(length))
    return password

def password_generator():
    print("=== Password Generator ===\n")

    while True:
        try:
            length = int(input("Enter password length (8-32): "))
            if length < 8 or length > 32:
                print("Length must be between 8 and 32!\n")
                continue
            break
        except ValueError:
            print("Please enter a valid number!\n")

    print("\nCustomize your password:")
    use_upper = input("Include uppercase letters? (1. Yes / 2. No): ")
    use_numbers = input("Include numbers? (1. Yes / 2. No): ")
    use_symbols = input("Include symbols? (1. Yes / 2. No): ")

    print("\nHow many passwords to generate?")
    try:
        count = int(input("Enter count (1-10): "))
        if count < 1 or count > 10:
            count = 1
    except ValueError:
        count = 1

    print(f"\n=== Generated Passwords ===\n")
    for i in range(count):
        password = generate_password(length, use_upper, use_numbers, use_symbols)
        print(f"{i+1}. {password}")

    print("\nWhat do you want to do?")
    print("1. Generate again")
    print("2. Exit")

    choice = input("\nEnter choice: ")
    if choice == "1":
        password_generator()
    else:
        print("\nGoodbye!")

password_generator()
