# Folder Backup Tool

**Project:** Python Automation Tool 05

**Difficulty:** Beginner to Intermediate

**Language:** Python

## Project Description

A Python automation tool that creates a backup of a selected directory by copying all its files and subfolders to a specified destination.

It automatically generates a timestamped backup folder to help users maintain separate backups without overwriting previous ones.

## Features

- Accepts a source folder path.
- Accepts a backup destination path.
- Creates the destination folder if it does not exist.
- Copies files and subfolders recursively.
- Preserves file metadata during copying.
- Generates a timestamped backup folder.
- Prevents backups inside the source directory.
- Handles file operation errors.
- Displays a backup summary.

## Python Concepts Used

- `pathlib` module
- `Path` objects
- `shutil` module
- `copytree()`
- `rglob()`
- `datetime` module
- String formatting
- Conditional statements
- Exception handling

## How to Run

```bash
python solution.py
```

Enter the source folder path and the destination where you want to store the backup.

## Example

Suppose the source folder contains:

```text
MyFiles/
├── photo.jpg
├── notes.txt
└── Documents/
    └── report.pdf
```

After running the program, the backup destination will contain a timestamped folder:

```text
Backups/
└── MyFiles_backup_20261201_173000/
    ├── photo.jpg
    ├── notes.txt
    └── Documents/
        └── report.pdf
```

*The timestamp shown is an example.*

## Learning Outcome

Learned how to automate folder backups, copy directory structures recursively, preserve file metadata, work with timestamps, and handle filesystem operations using Python.