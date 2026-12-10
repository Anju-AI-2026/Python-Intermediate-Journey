
# Password Policy Auditor
# Checks passwords against configurable security rules

def audit_password(password):
    # Check whether the password satisfies each security rule.
    checks = {
        "Minimum 8 characters": len(password) >= 8,
        "Contains uppercase letter": any(
            char.isupper() for char in password
        ),
        "Contains lowercase letter": any(
            char.islower() for char in password
        ),
        "Contains a digit": any(
            char.isdigit() for char in password
        ),
        "Contains a special character": any(
            not char.isalnum() for char in password
        ),
    }

    # Display the password audit report heading.
    print("\n" + "=" * 45)
    print("          PASSWORD AUDIT REPORT")
    print("=" * 45)

    # Display the result of every security check.
    for rule, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"{rule:<32} | {status}")

    # Calculate how many security rules were passed.
    passed_count = sum(checks.values())
    total_checks = len(checks)

    print("-" * 45)
    print(f"Rules passed: {passed_count}/{total_checks}")

    # Display the final password audit result.
    if passed_count == total_checks:
        print("Result: All policy checks passed.")
    else:
        print("Result: Password needs improvement.")

    print("=" * 45)


# Ask the user for a password and perform the audit.
password = input("Enter a test password: ")
audit_password(password)
