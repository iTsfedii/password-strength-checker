
"""
Automated tests for password strength checker
"""

import sys
import os

# Add parent directory to path so we can import from src
sys. path.insert(0, os. path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src. password_checker import check_password_strength

# Test cases: (password, expected_category_keyword)
test_cases = [
    ("abc", "Weak"),
    ("password", "Weak"),
    ("abcdefgh", "Fair"),
    ("Password1", "Fair"),
    ("Password123", "Good"),
    ("Password123!", "Strong"),
    ("MySecure@Pass2024!", "Very Strong"),
    ("123456", "Weak"),
    ("qwerty", "Weak"),
]

def run_tests():
    """Run all test cases"""
    print("=" * 60)
    print("RUNNING AUTOMATED TESTS")
    print("=" * 60)
    passed = 0
    failed = 0

    for password, expected in test_cases:
        score, category, feedback = check_password_strength(password)

        # Check if expected keyword is in category
        if expected. lower() in category.lower():
            status = "✅ PASS"
            passed += 1
        else:
            status = "❌ FAIL"
            failed += 1

        print(f"\nTest: '{password}'")
        print(f"Expected: {expected} | Got: {category}")
        print(f"Score: {score}/10 | Status: {status}")

    print("\n" + "=" * 60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("=" * 60)

    return failed == 0


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
