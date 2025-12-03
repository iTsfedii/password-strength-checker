# 🔐 Password Strength Checker

A Python-based password strength analyzer that provides detailed feedback and security scoring. 

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![License](https://img. shields.io/badge/license-MIT-green)

## 📋 Features

- ✅ **Length Validation** - Checks if password meets minimum length requirements
- ✅ **Character Diversity** - Validates lowercase, uppercase, digits, and symbols
- ✅ **Common Password Detection** - Identifies frequently used weak passwords
- ✅ **Actionable Feedback** - Provides specific suggestions for improvement
- ✅ **Security Scoring** - Returns numeric score (0-10) and strength category

## 🎯 Strength Categories

| Score | Category | Security Level |
|-------|----------|----------------|
| 0-1 | Weak ❌ | Very vulnerable |
| 2-3 | Fair ⚠️ | Below average |
| 4-5 | Good ✓ | Acceptable |
| 6-7 | Strong 👍 | Good security |
| 8-10 | Very Strong 💪 | Excellent security |

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/iTsfedii/password-strength-checker.git
cd password-strength-checker
```

### Usage

```bash
python3 src/password_checker. py
```

### Run Tests

```bash
python3 tests/test_passwords.py
```

### View Examples

```bash
python3 examples/example_usage.py
```

## 📖 Example Output

```
==================================================
    PASSWORD STRENGTH CHECKER
==================================================

Enter a password to check: MyP@ssw0rd2024! 

--------------------------------------------------
Password Strength: Very Strong 💪
Score: 10/10
--------------------------------------------------

Detailed Feedback:
  ✅ Excellent length!
  ✅ Contains lowercase letters
  ✅ Contains uppercase letters
  ✅ Contains numbers
  ✅ Contains special symbols

==================================================
```

## 📂 Project Structure

```
password-strength-checker/
├── src/
│   └── password_checker.py      # Main application
├── tests/
│   └── test_passwords.py        # Automated tests
├── examples/
│   └── example_usage.py         # Usage examples
├── README.md                     # Project documentation
├── LICENSE                       # MIT License
├── requirements.txt              # Dependencies (none needed)
└── .gitignore                    # Git ignore rules
```

## 🛠️ Requirements

- Python 3.6 or higher (pre-installed on Kali Linux)
- No external dependencies required

## 🧪 Testing

The project includes automated tests to verify functionality:

```bash
cd tests
python3 test_passwords.py
```

Test cases cover:
- Weak passwords
- Common passwords
- Passwords with varying complexity
- Edge cases

## 📚 How It Works

The checker evaluates passwords based on:

1. **Length** (0-3 points)
   - < 6 chars: Critical warning
   - 6-7 chars: 1 point
   - 8-11 chars: 2 points
   - 12+ chars: 3 points

2. **Lowercase letters** (1 point)
3. **Uppercase letters** (1 point)
4. **Digits** (1 point)
5. **Special symbols** (2 points)
6. **Common password check** (overrides score to 0 if found)

**Maximum score: 10 points**

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! 

### Ideas for Improvements:
- Add password entropy calculation
- Check against larger common password databases
- Add password generation feature
- Create a GUI with Tkinter
- Add password breach checking (via API)

## 📝 License

This project is [MIT](LICENSE) licensed.

## 👤 Author

**iTsfedii**
- GitHub: [@iTsfedii](https://github.com/iTsfedii)

## 🙏 Acknowledgments

- Built as a cybersecurity learning project
- Developed on Kali Linux
- Inspired by password security best practices

## ⭐ Show your support

Give a ⭐️ if this project helped you learn! 

---

**Built with ❤️ for learning and cybersecurity awareness**
