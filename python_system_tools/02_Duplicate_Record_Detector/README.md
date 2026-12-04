
# Duplicate Record Detector

## Description
A Python program that identifies repeated records in a collection and counts how many times each duplicate record appears.

## Features
- Counts the total number of records.
- Identifies unique records.
- Detects repeated records.
- Counts the occurrences of each duplicate.
- Displays a duplicate detection report.
- Handles collections with no duplicates.

## Concepts Used
- Python functions
- `collections.Counter`
- Dictionaries
- Dictionary comprehension
- Conditional statements
- For loops
- `len()` function
- `set()` function

## How to Run

1. Open a terminal in this project folder.
2. Run the following command:

   ```bash
   python solution.py
   ```

3. View the duplicate detection report.

## Example

**Sample Records:**
```text
student_101
student_102
student_103
student_101
student_104
student_102
student_105
student_101
student_106
```

**Expected Output:**
```text
==================================================
          DUPLICATE RECORD DETECTOR
==================================================
Total records: 9
Unique records: 6
Duplicate record types: 2
--------------------------------------------------
Duplicate records found:
student_101          | Occurrences: 3
student_102          | Occurrences: 2
==================================================
```

## Project Structure

```text
02_Duplicate_Record_Detector/
├── solution.py
└── README.md
```

## Note
This program uses sample records stored directly in the Python script. It does not read records from an external file or database.
