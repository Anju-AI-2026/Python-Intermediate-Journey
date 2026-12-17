
# Demonstrating enumerate() with different starting indexes

subjects = ["Python", "Java", "Database", "Networking"]

print("=" * 45)
print("       CUSTOM STARTING INDEX")
print("=" * 45)

print("\nStarting from 0:")
for index, subject in enumerate(subjects):
    print(f"{index}. {subject}")

print("\nStarting from 1:")
for index, subject in enumerate(subjects, start=1):
    print(f"{index}. {subject}")

print("\nStarting from 101:")
for index, subject in enumerate(subjects, start=101):
    print(f"{index}. {subject}")

print("=" * 45)
