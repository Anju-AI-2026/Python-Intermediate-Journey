
# ATM PIN Simulator

A simple Python console application that simulates ATM PIN verification with a limited number of attempts.

## Features

- Accepts a four-digit PIN from the user.
- Validates the PIN format.
- Allows up to three incorrect PIN attempts.
- Displays the remaining attempts.
- Locks access after three incorrect attempts.
- Displays a success message when the correct PIN is entered.

## Concepts Practiced

- Functions and return values
- While loops
- Conditional statements
- Input validation
- String methods
- Boolean values

## Technologies Used

- Python 3
- Python standard library

## How to Run

1. Open a terminal in this project folder.
2. Run the following command:

   ```bash
   python solution.py
   ```

3. Enter the four-digit PIN when prompted.

## Expected Behaviour

- Correct PIN: Access is granted.
- Incorrect PIN: The remaining attempts are displayed.
- Three incorrect attempts: Access is locked.
- Invalid PIN format: The user is asked to enter exactly four digits.

## Note

The correct PIN is predefined as `2468` in the program. This is an educational simulation and does not provide real ATM security.
