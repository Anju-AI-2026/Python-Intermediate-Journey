# Q1: Extract student names
students = [
    {"name": "Anjali", "marks": 92},
    {"name": "Riya", "marks": 85},
    {"name": "John", "marks": 78}
]
names = list(map(lambda student: student["name"], students))
print("Student Names:", names)


# Q2: Extract student marks
students = [
    {"name": "Anjali", "marks": 92},
    {"name": "Riya", "marks": 85},
    {"name": "John", "marks": 78}
]
marks = list(map(lambda student: student["marks"], students))
print("Student Marks:", marks)


# Q3: Calculate updated product prices
products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Phone", "price": 20000},
    {"name": "Tablet", "price": 15000}
]
updated = list(map(
    lambda product: {
        "name": product["name"],
        "price": product["price"] * 1.10
    },
    products
))
print("Updated Products:", updated)


# Q4: Convert employee names to uppercase
employees = [
    {"name": "Anjali", "department": "IT"},
    {"name": "Riya", "department": "HR"},
    {"name": "John", "department": "Sales"}
]
updated = list(map(
    lambda employee: {
        "name": employee["name"].upper(),
        "department": employee["department"]
    },
    employees
))
print("Updated Employees:", updated)


# Q5: Calculate total marks for each student
students = [
    {"name": "Anjali", "math": 90, "science": 85},
    {"name": "Riya", "math": 80, "science": 88},
    {"name": "John", "math": 75, "science": 82}
]
totals = list(map(
    lambda student: {
        "name": student["name"],
        "total": student["math"] + student["science"]
    },
    students
))
print("Total Marks:", totals)