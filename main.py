import re
import hashlib
import random
import string
import os


# -----------------------------
# Password Strength Checker
# -----------------------------
def check_password_strength(password):
    score = 0
    suggestions = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if len(password) >= 12:
        score += 1

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add numbers")

    # Special Characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special characters")

    # Strength Level
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, suggestions


# -----------------------------
# Generate Strong Password
# -----------------------------
def generate_password(length=12):
    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    password = (
        random.choice(string.ascii_uppercase) +
        random.choice(string.ascii_lowercase) +
        random.choice(string.digits) +
        random.choice("!@#$%^&*")
    )

    password += ''.join(
        random.choice(characters)
        for _ in range(length - 4)
    )

    password = ''.join(random.sample(password, len(password)))

    return password


# -----------------------------
# Hash Password
# -----------------------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# -----------------------------
# Check Reuse
# -----------------------------
def is_password_reused(hashed_password):
    if not os.path.exists("password_history.txt"):
        return False

    with open("password_history.txt", "r") as file:
        stored_passwords = file.read().splitlines()

    return hashed_password in stored_passwords


# -----------------------------
# Save Password Hash
# -----------------------------
def save_password(hashed_password):
    with open("password_history.txt", "a") as file:
        file.write(hashed_password + "\n")


# -----------------------------
# Main Program
# -----------------------------
def main():
    print("=" * 50)
    print("PASSWORD STRENGTH ANALYZER")
    print("=" * 50)

    password = input("Enter your password: ")

    strength, score, suggestions = check_password_strength(password)

    print("\nPassword Analysis")
    print("-" * 30)
    print(f"Strength : {strength}")
    print(f"Score    : {score}/6")

    if suggestions:
        print("\nSuggestions:")
        for item in suggestions:
            print(f"• {item}")

    hashed_password = hash_password(password)

    if is_password_reused(hashed_password):
        print("\n⚠ Warning: This password was used before!")
    else:
        save_password(hashed_password)
        print("\n✓ Password is new and saved securely.")

    print("\nSuggested Strong Password:")
    print(generate_password())


if __name__ == "__main__":
    main()