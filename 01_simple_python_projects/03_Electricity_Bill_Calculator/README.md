
# Electricity Bill Calculator

A Python console application that calculates an electricity bill based on the number of units consumed and a progressive tariff system.

## Features

- Accepts electricity consumption in units.
- Calculates charges using different tariff slabs.
- Supports decimal unit values.
- Rejects negative unit consumption.
- Handles invalid input.
- Displays the total bill with two decimal places.

## Electricity Tariff

| Units Consumed | Rate per Unit |
|---|---:|
| First 100 units | Rs. 2 |
| Next 100 units | Rs. 3 |
| Next 100 units | Rs. 5 |
| Above 300 units | Rs. 7 |

The calculation is progressive, meaning each rate applies only to the units within its respective slab.

## Concepts Practiced

- Functions and return values
- Conditional statements (`if`, `elif`, `else`)
- Arithmetic operations
- Floating-point numbers
- Input validation
- Exception handling
- String formatting

## Technologies Used

- Python 3
- Python standard library

## How to Run

1. Open a terminal in this project folder.
2. Run:

   ```bash
   python solution.py
   ```

3. Enter the electricity units consumed.

## Example

For an input of `250` units:

```text
First 100 units: 100 × 2 = Rs. 200
Next 100 units:  100 × 3 = Rs. 300
Next 50 units:    50 × 5 = Rs. 250

Total Bill = Rs. 750.00
```

## Note

The tariff rates used in this program are predefined for learning purposes and may not represent actual electricity board rates.
