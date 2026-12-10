
# CSV Data Quality Checker

## Description
A Python program that examines CSV files to identify missing values and duplicate rows. It generates a report showing the data quality of the supplied CSV file.

## Features
- Checks whether the CSV file exists.
- Validates CSV column headers.
- Detects empty column names.
- Detects duplicate column names.
- Counts missing values in each column.
- Identifies duplicate row groups.
- Counts extra duplicate rows.
- Displays a data quality report.
- Handles common file-reading errors.

## Concepts Used
- Python functions
- CSV module
- `collections.Counter`
- `pathlib.Path`
- Dictionaries
- Tuples
- Loops
- Conditional statements
- Exception handling
- List comprehension and generator expressions

## Required Files
- `solution.py` – Contains the CSV data quality checking program.
- `sample_students.csv` – Sample CSV file for testing.

## How to Run

1. Open a terminal in this project folder.
2. Run:

   ```bash
   python solution.py
   ```

3. Enter the CSV file name:

   ```text
   sample_students.csv
   ```

4. View the generated data quality report.

## Project Structure

```text
03_CSV_Data_Quality_Checker/
├── solution.py
├── README.md
└── sample_students.csv
```

## Note
The program reads the supplied CSV file and reports data quality issues. It does not automatically modify or clean the original CSV file.
