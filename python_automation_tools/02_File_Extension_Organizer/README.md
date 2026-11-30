# File Extension Organizer

**Project:** Python Automation Tool 02

**Difficulty:** Beginner

**Language:** Python

## Project Description

A Python automation tool that organizes files in a selected directory into separate folders based on their file extensions.

## Features

- Accepts a folder path from the user.
- Checks whether the specified directory exists.
- Identifies file extensions automatically.
- Creates separate folders for different file types.
- Organizes files into their respective folders.
- Handles files without extensions.
- Prevents overwriting existing files.
- Displays the number of successfully moved files.

## Python Concepts Used

- `pathlib` module
- `shutil` module
- File and directory handling
- String manipulation
- Conditional statements
- Loops
- Exception handling

## How to Run

```bash
python solution.py
```

Enter the directory path you want to organize when prompted.

## Example

Suppose the selected folder contains:

```text
MyFiles/
├── photo.jpg
├── document.pdf
├── notes.txt
└── script.py
```

After organization:

```text
MyFiles/
├── JPG Files/
│   └── photo.jpg
├── PDF Files/
│   └── document.pdf
├── TXT Files/
│   └── notes.txt
└── PY Files/
    └── script.py
```

## Learning Outcome

Learned how to automate file organization using Python, work with directories and file extensions, move files, and handle file-related errors safely.