def validate_username(username):
    return len(username) >= 3 and username.isalnum()

def validate_email(email):
    if "@" not in email or "." not in email:
        return False
    if email.startswith("@") or email.endswith("@"):
        return False
    if email.startswith(".") or email.endswith("."):
        return False
    at_index = email.index("@")
    dot_index = email.rfind(".")
    return at_index < dot_index  # '@' before '.'

def validate_password(password):
    if len(password) < 8:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    special_chars = "!@#$%^&*()-_=+[]{};:,.<>?/\\|"
    has_special = any(c in special_chars for c in password)
    return has_upper and has_lower and has_digit and has_special

def main():
    username = input("Enter username: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    errors = []

    if not validate_username(username):
        errors.append("Username must be at least 3 characters and contain only letters/numbers.")
    if not validate_email(email):
        errors.append("Email must contain '@' and '.', and be correctly formatted.")
    if not validate_password(password):
        errors.append("Password must be at least 8 chars, with upper, lower, number, and special character.")

    if errors:
        print("\n❌ Registration failed:")
        for error in errors:
            print("-", error)
    else:
        print("\n✅ Registration successful!")

main()
