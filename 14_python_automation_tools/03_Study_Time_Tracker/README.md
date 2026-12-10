# Study Time Tracker

**Project:** Python Automation Tool 03

**Difficulty:** Beginner

**Language:** Python

## Project Description

A simple Python program that records study sessions, calculates the total study hours for each subject, and generates a summary report.

## Features

- Accepts the number of study sessions.
- Collects subject names and study hours.
- Validates session details.
- Calculates total study hours for each subject.
- Finds the most-studied subject.
- Displays the total number of valid sessions.
- Generates a formatted study report.

## Python Concepts Used

- `collections` module
- `defaultdict`
- Lists
- Dictionaries
- Loops
- Conditional statements
- `sum()` function
- `max()` function
- Sorting
- String formatting

## How to Run

```bash
python solution.py
```

Enter the number of study sessions, followed by the subject and study hours for each session.

## Example

```text
How many study sessions? 3

Session 1
Subject: Python
Study hours: 2

Session 2
Subject: Java
Study hours: 1.5

Session 3
Subject: Python
Study hours: 1

=============================================
         STUDY TIME REPORT
=============================================
Java                      1.50 hours
Python                    3.00 hours
---------------------------------------------
Sessions recorded : 3
Total study time  : 4.50 hours
Most-studied      : Python
=============================================
```

## Learning Outcome

Learned how to collect and organize study data, calculate subject-wise totals using `defaultdict`, and generate a summary report using Python.