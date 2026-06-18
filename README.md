# Password Complexity Checker

## Objective

Build a terminal-based password complexity checker that scores passwords against common security criteria and returns practical improvement suggestions.

## Features

- Checks password length against the minimum 8-character requirement.
- Detects uppercase letters, lowercase letters, digits, and special characters using regular expressions.
- Assigns a score from 0 to 5 based on the number of satisfied checks.
- Classifies the password as Weak, Moderate, or Strong.
- Handles empty input gracefully and avoids crashes.
- Prints clear, actionable feedback for each weak area.

## Technologies Used

- Python 3
- Regular Expressions (`re`)

## Project Structure

```text
Task-03-Password_Complexity_Checker/
├── password_checker.py
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
    └── sample_output.png
```

## How to Run

```bash
python password_checker.py
```

Enter a password when prompted. Type `quit` to exit the program.

## Sample Output

### Weak Password

```text
Password Complexity Checker
==============================
Evaluate password strength using length, case, digits, and symbols.

Enter a password (or type 'quit' to exit): hello

Password Score: 1/5
Password Strength: Weak

Suggestions:
- Increase password length to at least 8 characters
- Add uppercase letters
- Add numbers
- Add special characters
```

### Strong Password

```text
Enter a password (or type 'quit' to exit): Hello123@

Password Score: 5/5
Password Strength: Strong

Suggestions:
- Excellent password
```

## Internship Information

- Task-03
- Prodigy InfoTech Cyber Security Internship

## Author

Name: <Your Name>

GitHub: <Your GitHub>
