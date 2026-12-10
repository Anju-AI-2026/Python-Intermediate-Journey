# File Backup and Integrity Checker

A Python program that creates file backups and verifies their integrity using SHA-256 cryptographic hashes.

## Features

- Creates backups of existing files.
- Calculates SHA-256 hashes.
- Compares the original file and backup hashes.
- Verifies whether the backup matches the original.
- Automatically creates missing backup directories.
- Handles missing files and file operation errors.

## Technologies Used

- Python
- hashlib
- shutil
- pathlib

## Concepts Practiced

- File handling
- Binary file reading
- File copying
- SHA-256 hashing
- Exception handling
- Directory creation
- Data integrity verification

## How to Run

1. Open the project folder in VS Code.
2. Run:

```bash
python solution.py
```

3. Enter the source file path:

```text
sample_students.csv
```

4. Enter the backup file path:

```text
backups/sample_students.csv
```

## Expected Result

The program creates the backup and calculates the SHA-256 hash of both files.

If both hashes match, the report displays:

```text
Integrity: VERIFIED
The backup matches the original.
```

## Project Structure

```text
05_File_Backup_Integrity_Checker/
├── solution.py
├── README.md
├── sample_students.csv
└── backups/
    └── sample_students.csv
```

The backup file is generated when the program runs.