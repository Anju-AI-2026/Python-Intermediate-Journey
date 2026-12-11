
# Seat Reservation Simulator

A Python console application that simulates a seat reservation system. Users can view available seats, reserve seats, and cancel existing reservations.

## Features

- Displays the availability of 10 seats.
- Allows users to reserve an available seat.
- Prevents booking an already reserved seat.
- Allows users to cancel a reservation.
- Prevents cancellation of seats that are not booked.
- Handles invalid seat numbers and inputs.
- Provides a menu-driven interface.

## Concepts Practiced

- Functions
- Dictionaries
- While loops
- For loops
- Conditional statements
- Exception handling
- Input validation
- Dictionary operations

## Technologies Used

- Python 3
- Python standard library

## How to Run

1. Open a terminal in this project folder.
2. Run:

   ```bash
   python solution.py
   ```

3. Choose an option from the menu.
4. Enter the seat number when prompted.

## Available Operations

| Option | Operation |
|---|---|
| 1 | View seat availability |
| 2 | Reserve a seat |
| 3 | Cancel a reservation |
| 4 | Exit the application |

## Note

The application uses a dictionary to maintain seat reservations in memory. Reservations are not permanently saved and will reset when the program is restarted.
