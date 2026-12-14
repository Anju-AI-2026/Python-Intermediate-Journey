
# Random Team Generator

A Python console application that randomly distributes participants into teams.

## Features

- Accepts participant names from the user.
- Requires at least two participants.
- Rejects empty participant names.
- Allows users to choose the number of teams.
- Randomly shuffles participants.
- Distributes participants across teams.
- Displays the generated teams.
- Handles invalid inputs.

## How It Works

1. Enter the total number of participants.
2. Enter each participant's name.
3. Specify the number of teams.
4. The program randomly shuffles the participants.
5. Participants are distributed across the teams.
6. The generated teams are displayed.

## Concepts Practiced

- Functions
- Lists and nested lists
- `random` module
- `random.shuffle()`
- List copying
- `enumerate()`
- Modulo operator
- For and while loops
- Exception handling
- Input validation

## Technologies Used

- Python 3
- Python standard library (`random`)

## How to Run

1. Open a terminal in this project folder.
2. Run:

   ```bash
   python solution.py
   ```

3. Follow the instructions displayed in the terminal.

## Note

The program uses random shuffling and round-robin distribution to create reasonably balanced teams. Team assignments are not permanently saved.
