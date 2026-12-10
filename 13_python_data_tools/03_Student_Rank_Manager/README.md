# Student Rank Manager

**Project:** Python Data Tool 03

**Difficulty:** Beginner to Intermediate

**Language:** Python

## Project Description

A Python program that manages student marks, ranks students according to their scores, identifies high scorers, and calculates the class average.

It demonstrates how Python sorting and functional programming tools can be used to process and analyze student performance data.

## Features

- Stores student names and marks.
- Sorts students in descending order of marks.
- Assigns ranks based on student scores.
- Identifies students scoring 85 or above.
- Calculates the class average.
- Displays the highest-scoring student.
- Generates a formatted ranking report.

## Python Concepts Used

- Lists
- Dictionaries
- `sorted()`
- Lambda functions
- `filter()`
- `enumerate()`
- Dictionary unpacking
- List comprehensions
- `sum()`
- `len()`
- `round()`
- Loops
- String formatting

## How to Run

```bash
python solution.py
```

## Sample Data

| Student | Marks |
|---|---:|
| Aarav | 92 |
| Meera | 87 |
| Rohan | 95 |
| Diya | 78 |
| Kabir | 84 |

## Expected Results

**Student ranking:**

| Rank | Student | Marks |
|---:|---|---:|
| 1 | Rohan | 95 |
| 2 | Aarav | 92 |
| 3 | Meera | 87 |
| 4 | Kabir | 84 |
| 5 | Diya | 78 |

**Class summary:**

- Total students: 5
- High scorers: 3
- Class average: 87.2
- Top student: Rohan
- Top marks: 95

## Learning Outcome

Learned how to sort student records, assign ranks using `enumerate()`, identify high scorers using `filter()`, and calculate class performance statistics using Python.