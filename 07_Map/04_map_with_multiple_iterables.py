# Q1: Add corresponding elements from two lists
list1 = [10, 20, 30, 40]
list2 = [1, 2, 3, 4]

result = list(map(lambda a, b: a + b, list1, list2))

print("Addition:", result)


# Q2: Multiply corresponding elements from two lists
list1 = [2, 3, 4, 5]
list2 = [10, 20, 30, 40]

result = list(map(lambda a, b: a * b, list1, list2))

print("Multiplication:", result)


# Q3: Find the difference between corresponding elements
list1 = [50, 60, 70, 80]
list2 = [10, 20, 30, 40]

result = list(map(lambda a, b: a - b, list1, list2))

print("Difference:", result)


# Q4: Combine first names and last names
first_names = ["Anjali", "Riya", "John"]
last_names = ["Sangannavar", "Sharma", "Smith"]

full_names = list(map(
    lambda first, last: first + " " + last,
    first_names,
    last_names
))

print("Full Names:", full_names)


# Q5: Calculate total marks of students in two subjects
subject1 = [80, 75, 90, 85]
subject2 = [85, 80, 95, 90]

total_marks = list(map(lambda a, b: a + b, subject1, subject2))

print("Total Marks:", total_marks)