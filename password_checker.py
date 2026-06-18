"""Terminal-based password complexity checker for the internship project."""

from __future__ import annotations

import re


SPECIAL_CHARACTER_PATTERN = re.compile(r"[^A-Za-z0-9\s]")


def check_length(password: str) -> bool:
    """Return True when the password is at least 8 characters long."""

    return len(password) >= 8


def check_uppercase(password: str) -> bool:
    """Return True when the password contains an uppercase letter."""

    return bool(re.search(r"[A-Z]", password))


def check_lowercase(password: str) -> bool:
    """Return True when the password contains a lowercase letter."""

    return bool(re.search(r"[a-z]", password))


def check_digits(password: str) -> bool:
    """Return True when the password contains at least one digit."""

    return bool(re.search(r"\d", password))


def check_special_characters(password: str) -> bool:
    """Return True when the password contains a non-alphanumeric symbol."""

    return bool(SPECIAL_CHARACTER_PATTERN.search(password))


def evaluate_password(password: str) -> dict[str, object]:
    """Score the password and prepare feedback for the user."""

    checks = {
        "length": check_length(password),
        "uppercase": check_uppercase(password),
        "lowercase": check_lowercase(password),
        "digits": check_digits(password),
        "special": check_special_characters(password),
    }

    score = sum(checks.values())
    suggestions: list[str] = []

    if not checks["length"]:
        suggestions.append("- Increase password length to at least 8 characters")
    if not checks["uppercase"]:
        suggestions.append("- Add uppercase letters")
    if not checks["lowercase"]:
        suggestions.append("- Add lowercase letters")
    if not checks["digits"]:
        suggestions.append("- Add numbers")
    if not checks["special"]:
        suggestions.append("- Add special characters")

    if score == 5:
        strength = "Strong"
        suggestions = ["- Excellent password"]
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {
        "score": score,
        "max_score": 5,
        "strength": strength,
        "suggestions": suggestions,
    }


def display_feedback(result: dict[str, object]) -> None:
    """Print the password score, strength, and improvement suggestions."""

    print("\nPassword Score: {}/{}".format(result["score"], result["max_score"]))
    print("Password Strength: {}".format(result["strength"]))
    print("\nSuggestions:")

    for suggestion in result["suggestions"]:
        print(suggestion)


def prompt_password() -> str:
    """Prompt the user for a password and normalize the result."""

    return input("Enter a password (or type 'quit' to exit): ").strip()


def main() -> None:
    """Run the command-line password checker."""

    print("Password Complexity Checker")
    print("=" * 30)
    print("Evaluate password strength using length, case, digits, and symbols.\n")

    while True:
        try:
            password = prompt_password()
        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            return

        if password.lower() == "quit":
            print("\nExiting Password Complexity Checker.")
            return

        if not password:
            print("\nPassword cannot be empty. Please try again.\n")
            continue

        result = evaluate_password(password)
        display_feedback(result)
        print()


if __name__ == "__main__":
    main()
