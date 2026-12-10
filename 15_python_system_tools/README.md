# Python System Tools

A collection of practical Python projects focused on file management, system utilities, data validation, server log analysis, and file integrity verification.

These projects demonstrate how Python's built-in libraries can be used to solve common system-related problems.

## Projects

### 01. Password Policy Auditor
Checks passwords against configurable security rules, including minimum length, uppercase letters, lowercase letters, digits, and special characters.

**Concepts:** String handling, functions, dictionaries, loops, conditional statements.

### 02. Duplicate Record Detector
Identifies duplicate records and counts how many times each record appears.

**Concepts:** Collections.Counter, dictionaries, sets, dictionary comprehensions.

### 03. CSV Data Quality Checker
Analyzes CSV files to identify missing values, duplicate rows, and data quality issues.

**Concepts:** CSV handling, pathlib, collections.Counter, exception handling.

### 04. Server Log Summary Generator
Analyzes server log files, counts different log levels, and identifies ERROR and CRITICAL messages.

**Concepts:** File handling, pathlib, collections.Counter, loops, conditional statements.

### 05. File Backup and Integrity Checker
Creates file backups and verifies their integrity by comparing SHA-256 hashes of the original and backup files.

**Concepts:** File handling, hashlib, shutil, binary file reading, directory management.

## Technologies Used

- Python
- collections
- pathlib
- csv
- hashlib
- shutil

## Concepts Practiced

- File and directory management
- Password validation
- Duplicate detection
- CSV data validation
- Server log analysis
- Exception handling
- Data counting and processing
- File backup creation
- SHA-256 hashing
- Data integrity verification
- Python standard library usage

## Project Structure

```text
python_system_tools/
│
├── 01_Password_Policy_Auditor/
│   ├── solution.py
│   └── README.md
│
├── 02_Duplicate_Record_Detector/
│   ├── solution.py
│   └── README.md
│
├── 03_CSV_Data_Quality_Checker/
│   ├── solution.py
│   ├── README.md
│   └── sample_students.csv
│
├── 04_Server_Log_Summary/
│   ├── solution.py
│   ├── README.md
│   └── sample_server.log
│
├── 05_File_Backup_Integrity_Checker/
│   ├── solution.py
│   ├── README.md
│   ├── sample_students.csv
│   └── backups/
│
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the desired project folder in VS Code.
3. Run the Python program:

```bash
python solution.py
```

4. Follow the instructions displayed in the terminal.

## Progress

**Total Projects: 5**

All five projects are organized with individual source code and documentation.

---

This collection represents my practical learning experience with Python system utilities and standard library modules.