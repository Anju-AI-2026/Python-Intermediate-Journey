
# Using enumerate() with zip() to process parallel lists

students = ["Asha", "Meera", "Anji", "Priya", "Sneha"]
scores = [82, 76, 95, 67, 88]

print("=" * 50)
print("          STUDENT SCORE REPORT")
print("=" * 50)

for roll_no, (name, score) in enumerate(
    zip(students, scores), start=1
):
    print(f"{roll_no}. {name:<12} | Score: {score}")

print("=" * 50)

# Identify students who scored 80 or above

print("\nStudents scoring 80 or above:")

for roll_no, (name, score) in enumerate(
    zip(students, scores), start=1
):
    if score >= 80:
        print(f"{roll_no}. {name} - {score}")
