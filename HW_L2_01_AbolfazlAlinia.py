import getpass

# List of common passwords
COMMON_PASSWORDS = [
    "123456", "12345678", "12345", "111111", "123456789",
    "qwerty", "asdfgh", "zxcvbnm", "password", "admin", "P@s$w0rd"
]

# Function to replace characters like username → special version
def generate_variations(text):
    replacements = {"a": "@", "s": "$", "i": "!", "o": "0", "e": "3", "l": "1"}
    variations = set()
    text = text.lower()
    variations.add(text)
    
    for char in text.lower():
        new_variations = []
        special = replacements.get(char, char)
        for v in variations:
            new_variations.append(v + char)      # normal
            new_variations.append(v + special)   # special replacement
        variations = new_variations
    variations_set = set(variations)

    variations_set.discard(text.lower())  
    variations_set.discard(text.upper())  
    variations_set.discard(text)          

    return variations_set

def get_non_empty_input(prompt):
    while True:
        value = input(prompt) if "username" in prompt.lower() else getpass.getpass(prompt)
        if value.strip():
            return value
        print("⚠️  Input cannot be empty. Please try again.")

# Security level determination
def get_security_level(score):
    if score <= 2:
        return "Very Weak"
    elif score <= 4:
        return "Weak"
    elif score <= 6:
        return "Medium"
    elif score <= 8:
        return "Strong"
    else:
        return "Very Strong"

# Main Program
def main():
    username = get_non_empty_input("Please enter your username: ")
    password = get_non_empty_input("Please enter your password: ")
    birth_year = input("Please enter your birth year (optional): ").strip()

    print("\n✅ Filter checks:\n")
    score = 9
    reasons = []

    # Filter 1: Password length
    if len(password) < 8:
        score -= 1
        reasons.append("❌ Password is shorter than 8 characters.")
    else:
        print("✅ Password length is sufficient.")

    # Filter 2: Contains English letter
    if not any(c.isalpha() for c in password):
        score -= 1
        reasons.append("❌ Password does not contain any English letters.")
    else:
        print("✅ Contains at least one English letter.")

    # Filter 3: Contains special character
    if not any(c in "!@#$%^&*()-_=+[]{}|;:'\",.<>/?`~" for c in password):
        score -= 1
        reasons.append("❌ Password does not contain any special characters.")
    else:
        print("✅ Contains at least one special character.")

    # Filter 4: Contains uppercase
    if not any(c.isupper() for c in password):
        score -= 1
        reasons.append("❌ Password does not contain any uppercase letters.")
    else:
        print("✅ Contains at least one uppercase letter.")

    # Filter 5: Not identical to username
    if password.lower() == username.lower():
        score -= 1
        reasons.append("❌ Password is identical to username.")
    else:
        print("✅ Password is not identical to the username.")

    # Filter 6: Not swapcase version of username
    if password == username.swapcase():
        score -= 1
        reasons.append("❌ Password is the swapcase version of the username.")
    else:
        print("✅ Password is not the swapcase version of the username.")

    # Filter 7: Not special-character version of username
    if password.lower() in generate_variations(username):
        score -= 1
        reasons.append("❌ Password is a special-character version of the username.")
    else:
        print("✅ Password is not a special-character version of the username.")

    # Filter 8: Not a common password
    if password in COMMON_PASSWORDS:
        score -= 1
        reasons.append("❌ Password is one of the most common passwords.")
    else:
        print("✅ Not a common password.")

    # Extra Filter 9: Doesn't contain birth year
    if birth_year and birth_year in password:
        score -= 1
        reasons.append("❌ Password contains your birth year.")
    else:
        print("✅ Password does not contain birth year.")

    print(f"\n🔐 Final Score: {score} out of 9")
    print(f"🔒 Security Level: {get_security_level(score)}")

    if reasons:
        print("\n📌 Tips:")
        for r in reasons:
            print(f" - {r}")
    else:
        print("\n🎉 Congratulations! Your password is highly secure and passed all checks.")

if __name__ == "__main__":
    main()
