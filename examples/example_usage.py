"""
Example usage of the password strength checker
"""

import sys
import os

# Add parent directory to path so we can import from src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.password_checker import check_password_strength

def main():
    """Show various examples of password checking"""

    print("=" * 60)
    print("PASSWORD STRENGTH CHECKER - EXAMPLES")
    print("=" * 60)

    # Example passwords to demonstrate
    examples = [
        ("pass", "Example 1: Very weak password"),
        ("password", "Example 2: Common password"),
        ("Password123", "Example 3: Moderate password"),
        ("MySecure@Pass2024!", "Example 4: Strong password"),
    ]

    for password, description in examples:
        print(f"\n{description}")
        print("-" * 60)

        score, category, feedback = check_password_strength(password)

        print(f"Password: '{password}'")
        print(f"Strength: {category}")
        print(f"Score: {score}/10")
        print("\nFeedback:")
        for item in feedback:
            print(f"  {item}")
        print()

    print("=" * 60)
    print("TIP: Run 'python3 src/password_checker.py' to test your own passwords!")
    print("=" * 60)


if __name__ == "__main__":
    main()
