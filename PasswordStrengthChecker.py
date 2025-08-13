# Password strength checker

import re

#condition : min 8 chars, digit, uppercase, lowercase & special charracter
def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters long"

    if not any(char.isdigit() for char in password):
        return "Weak: Password must contain 8 digits"

    if not any(char.isupper() for char in password):
        return "Weak: Password must contain upper case letters"

    if not any(char.islower() for char in password):
        return "Weak: Password must contain lower case letters"

    if not re.search(r'[!@#$%^&*(){}<>?.]', password):
        return "Medium: Password must contain special characters"

    return "Strong: Your password is secured!"

def password_checker():
    print("Welcome to Password Strength Checker tool")

    while True:
        password = input("Enter your password(or type 'q' to quit): ")
        if password.lower() == 'q':
            print("Thank you for using this tool")
            break

        result = check_password_strength(password)
        print(result)

# Run the password ch;ecker tool
if __name__ == '__main__':
    password_checker()
