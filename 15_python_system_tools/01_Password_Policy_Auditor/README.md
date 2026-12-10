
# Password Policy Auditor

## Description
A Python program that checks passwords against five basic security rules and generates a password audit report.

## Features
- Checks whether the password has at least 8 characters.
- Checks for uppercase letters.
- Checks for lowercase letters.
- Checks for digits.
- Checks for special characters.
- Displays PASS or FAIL for each security rule.
- Calculates the total number of rules passed.
- Displays the final audit result.

## Concepts Used
- Python dictionaries
- Functions
- Conditional statements
- For loops
- `any()` function
- `sum()` function
- String methods
- User input

## How to Run

1. Open a terminal in this project folder.
2. Run the following command:

   ```bash
   python solution.py
   ```

3. Enter a test password when prompted.
4. View the password audit report.

## Example

**Input:**
```text
Anjali@2026
```

**Expected Output:**
```text
=============================================
          PASSWORD AUDIT REPORT
=============================================
Minimum 8 characters           | PASS
Contains uppercase letter     | PASS
Contains lowercase letter     | PASS
Contains a digit               | PASS
Contains a special character  | PASS
---------------------------------------------
Rules passed: 5/5
Result: All policy checks passed.
=============================================
```

## Project Structure

```text
01_Password_Policy_Auditor/
├── solution.py
└── README.md
```

## Note
This project demonstrates basic password policy validation. It does not measure password strength against real-world attacks or securely store passwords.
