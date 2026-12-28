# Store student attendance records
students = [
    {"name": "Anjali", "present": 24, "total": 25},
    {"name": "Ravi", "present": 20, "total": 25},
    {"name": "Priya", "present": 22, "total": 25},
    {"name": "Arjun", "present": 18, "total": 25},
    {"name": "Sneha", "present": 25, "total": 25}
]


# Calculate attendance percentage
attendance_records = list(
    map(
        lambda student: {
            **student,
            "percentage": round(
                student["present"] / student["total"] * 100, 2
            )
        },
        students
    )
)


# Find students with attendance above or equal to 75%
eligible_students = list(
    filter(
        lambda student: student["percentage"] >= 75,
        attendance_records
    )
)


# Find students below 75% attendance
low_attendance_students = list(
    filter(
        lambda student: student["percentage"] < 75,
        attendance_records
    )
)


# Calculate average attendance
average_attendance = (
    sum(student["percentage"] for student in attendance_records)
    / len(attendance_records)
)


# Display attendance report
print("\n" + "=" * 55)
print("             STUDENT ATTENDANCE REPORT")
print("=" * 55)

for student in attendance_records:
    print(
        f"{student['name']:<12} "
        f"{student['present']}/{student['total']:<8} "
        f"{student['percentage']}%"
    )


print("\nELIGIBLE STUDENTS (75% OR ABOVE)")
print("-" * 55)

for student in eligible_students:
    print(f"{student['name']:<15} {student['percentage']}%")


print("\nLOW ATTENDANCE STUDENTS")
print("-" * 55)

for student in low_attendance_students:
    print(f"{student['name']:<15} {student['percentage']}%")


# Display summary
print("\nATTENDANCE SUMMARY")
print("-" * 55)
print(f"Total students          : {len(attendance_records)}")
print(f"Eligible students       : {len(eligible_students)}")
print(f"Low attendance students : {len(low_attendance_students)}")
print(f"Average attendance      : {average_attendance:.2f}%")
print("=" * 55)