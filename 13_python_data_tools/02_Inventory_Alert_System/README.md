# Inventory Alert System

**Project:** Python Data Tool 02

**Difficulty:** Beginner to Intermediate

**Language:** Python

## Project Description

A Python program that monitors product inventory levels and identifies products that need to be reordered.

It compares the available stock of each product with its minimum required stock and calculates the additional quantity needed.

## Features

- Stores product names and stock information.
- Defines minimum stock requirements.
- Generates stock status for each product.
- Identifies products requiring reorder.
- Calculates the additional quantity needed.
- Calculates total available stock.
- Displays inventory details and a summary.

## Python Concepts Used

- Lists
- Dictionaries
- `map()`
- `filter()`
- Lambda functions
- Dictionary unpacking
- List comprehensions
- `sum()`
- Conditional expressions
- Loops
- String formatting

## How to Run

```bash
python solution.py
```

## Sample Data

| Product | Available Stock | Minimum Stock |
|---|---:|---:|
| Laptop | 8 | 5 |
| Mouse | 3 | 10 |
| Keyboard | 12 | 8 |
| Monitor | 4 | 6 |
| Webcam | 15 | 10 |

## Expected Results

- Product types: 5
- Total units: 42
- Reorder alerts: 2

Products requiring reorder:

| Product | Additional Units |
|---|---:|
| Mouse | 7 |
| Monitor | 2 |

## Learning Outcome

Learned how to process inventory data using `map()`, `filter()`, and lambda functions, identify low-stock products, calculate reorder quantities, and generate inventory reports using Python.