
# Conditional Dictionary Comprehensions
# This file demonstrates filtering and transforming
# dictionary key-value pairs.


# Program 1: Select students who scored 75 or above.

student_marks = {
    "Anjali": 92,
    "Riya": 78,
    "Sara": 65,
    "Meena": 69,
    "Priya": 88
}

qualified_students = {
    name: mark
    for name, mark in student_marks.items()
    if mark >= 75
}

print("Qualified Students:", qualified_students)


# Program 2: Convert marks into grades using if-else.

student_grades = {
    name: "Distinction" if mark >= 90
    else "First Class" if mark >= 75
    else "Pass" if mark >= 40
    else "Fail"
    for name, mark in student_marks.items()
}

print("\nStudent Grades:", student_grades)


# Program 3: Create a dictionary containing only passing students
# and their corresponding grades.

passing_students = {
    name: "Pass"
    for name, mark in student_marks.items()
    if mark >= 40
}

print("\nPassing Students:", passing_students)
