
def check_password_strength(password):
    """
    Checks the strength of a password and returns a score and feedback.

    Args:
        password (str): The password to check

    Returns:
        tuple: (score, category, feedback_list)
    """

    # Initialize score and feedback list
    score = 0
    feedback = []

    # Common passwords list (you can expand this)
    common_passwords = [
        'password', '123456', '12345678', 'fedi','alex','dragon123','fedifedi@'    ]

    # Check 1: Password length
    length = len(password)
    if length < 6:
        feedback.append("❌ Password is too short (minimum 6 characters)")
    elif length < 8:
        score += 1
        feedback.append("⚠️  Password could be longer (recommended: 12+ characters)")
    elif length < 12:
        score += 2
        feedback.append("✅ Good length")
    else:
        score += 3
        feedback.append("✅ Excellent length!")

    # Check 2: Lowercase letters
    if any(char.islower() for char in password):
        score += 1
        feedback.append("✅ Contains lowercase letters")
    else:
        feedback.append("❌ Add lowercase letters (a-z)")

    # Check 3: Uppercase letters
    if any(char.isupper() for char in password):
        score += 1
        feedback.append("✅ Contains uppercase letters")
    else:
        feedback.append("❌ Add uppercase letters (A-Z)")

    # Check 4: Digits
    if any(char. isdigit() for char in password):
        score += 1
        feedback.append("✅ Contains numbers")
    else:
        feedback.append("❌ Add numbers (0-9)")

    # Check 5: Special symbols
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>? /~`"
    if any(char in special_chars for char in password):
        score += 2
        feedback.append("✅ Contains special symbols")
    else:
        feedback.append("❌ Add special symbols (! @#$%^&*, etc.)")

    # Check 6: Common password detection
    if password. lower() in common_passwords:
        score = 0
        feedback.insert(0, "🚨 WARNING: This is a commonly used password!")

    # Determine strength category
    if score >= 8:
        category = "Very Strong 💪"
    elif score >= 6:
        category = "Strong 👍"
    elif score >= 4:
        category = "Good ✓"
    elif score >= 2:
        category = "Fair ⚠️"
    else:
        category = "Weak ❌"

    return score, category, feedback


def main():
    """
    Main function to run the password checker
    """
    print("=" * 50)
    print("    PASSWORD STRENGTH CHECKER")
    print("=" * 50)
    print()

    # Get password from user
    password = input("Enter a password to check: ")
    print()

    # Check the password
    score, category, feedback = check_password_strength(password)

    # Display results
    print("-" * 50)
    print(f"Password Strength: {category}")
    print(f"Score: {score}/10")
    print("-" * 50)
    print("\nDetailed Feedback:")
    for item in feedback:
        print(f"  {item}")
    print()
    print("=" * 50)


# Run the program
if __name__ == "__main__":
    main()
