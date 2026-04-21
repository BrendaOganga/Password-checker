import random
import string

# Generate a strong password
def generate_strong_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def check_strength(password):
    strength = 0
    feedback = []

    if any(c.islower() for c in password):
        strength += 1
    else:
        feedback.append("Add lowercase letters")

    if any(c.isupper() for c in password):
        strength += 1
    else:
        feedback.append("Add uppercase letters")

    if any(c.isdigit() for c in password):
        strength += 1
    else:
        feedback.append("Add numbers")

    if any(c in string.punctuation for c in password):
        strength += 1
    else:
        feedback.append("Add special characters (!@#$...)")

    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Make it at least 8 characters long")

    if strength <= 2:
        level = "Weak"
    elif strength <= 4:
        level = "Medium"
    else:
        level = "Strong"

    return level, feedback

print(" Smart Password Checker")

while True:
    password = input("\nEnter your password: ")

    level, feedback = check_strength(password)

    print("Password Strength:", level)

    if level == "Strong":
        print(" Your password is strong!")
        break
    else:
        print("\nImprove your password:")
        for item in feedback:
            print("-", item)

        suggestion = generate_strong_password()
        print("\n Suggested strong password:", suggestion)

        choice = input("\nTry again? (yes/no): ").lower()
        if choice != "yes":
            print(" Proceeding with current password.")
            break