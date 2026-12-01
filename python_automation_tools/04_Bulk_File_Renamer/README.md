# Bulk File Renamer

**Project:** Python Automation Tool 04

**Difficulty:** Beginner to Intermediate

**Language:** Python

## Project Description

A Python automation tool that renames multiple files in a selected directory using a common prefix and sequential numbering.

It helps users organize files quickly without renaming each file individually.

## Features

- Accepts a folder path from the user.
- Accepts a custom filename prefix.
- Identifies files in the selected directory.
- Renames files using sequential numbers.
- Preserves original file extensions.
- Sorts files before renaming.
- Prevents overwriting existing files.
- Handles file-related errors.
- Displays a summary of renamed and skipped files.

## Python Concepts Used

- `pathlib` module
- `Path` objects
- `iterdir()`
- `is_file()`
- `enumerate()`
- `sorted()`
- String formatting
- Conditional statements
- Loops
- Exception handling

## How to Run

```bash
python solution.py
```

Enter the directory path and the prefix you want to use.

## Example

Suppose the selected folder contains:

```text
MyFiles/
├── photo.jpg
├── document.pdf
└── notes.txt
```

Enter the prefix `Project`.

The renamed files will be:

```text
MyFiles/
├── Project_1.jpg
├── Project_2.pdf
└── Project_3.txt
```

## Learning Outcome

Learned how to automate file renaming, work with filesystem paths, preserve file extensions, and handle file operations using Python.