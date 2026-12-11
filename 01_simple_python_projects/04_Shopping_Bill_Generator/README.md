
# Shopping Bill Generator

A Python console application that allows users to add products to a shopping cart and generate a bill with automatic discount calculations.

## Features

- Add multiple products to a shopping cart.
- Enter product names, prices, and quantities.
- Calculate individual product totals.
- Calculate the subtotal.
- Apply discounts based on the subtotal.
- Generate a formatted shopping bill.
- Handle invalid inputs and empty product names.
- Display a message when the cart is empty.

## Discount Rules

| Subtotal | Discount |
|---|---:|
| Rs. 5,000 and above | 10% |
| Rs. 2,000 to Rs. 4,999.99 | 5% |
| Below Rs. 2,000 | No discount |

## Concepts Practiced

- Functions
- Lists and dictionaries
- While loops
- Conditional statements
- Exception handling
- Input validation
- List iteration
- `sum()` and formatted strings

## Technologies Used

- Python 3
- Python standard library

## How to Run

1. Open a terminal in this project folder.
2. Run:

   ```bash
   python solution.py
   ```

3. Enter product details.
4. Type `done` when you finish adding products.
5. View the generated shopping bill.

## Example

For a product with a price of Rs. 2,500 and quantity 2:

```text
Subtotal:     Rs. 5000.00
Discount:     Rs.  500.00
Final Total:  Rs. 4500.00
```

## Note

The discount rules are predefined for this educational project and can be modified according to different shopping requirements.
