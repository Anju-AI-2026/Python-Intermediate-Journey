
# Duplicate Record Detector
# Identifies repeated records and counts their occurrences

from collections import Counter


def detect_duplicates(records):
    # Count how many times each record appears.
    record_counts = Counter(records)

    # Keep only records that appear more than once.
    duplicates = {
        record: count
        for record, count in record_counts.items()
        if count > 1
    }

    return duplicates


# Sample records used to demonstrate duplicate detection.
records = [
    "student_101",
    "student_102",
    "student_103",
    "student_101",
    "student_104",
    "student_102",
    "student_105",
    "student_101",
    "student_106",
]

# Identify duplicate records.
duplicates = detect_duplicates(records)

# Display the duplicate detection report.
print("=" * 50)
print("          DUPLICATE RECORD DETECTOR")
print("=" * 50)

# Display total and unique record counts.
print("Total records:", len(records))
print("Unique records:", len(set(records)))
print("Duplicate record types:", len(duplicates))

print("-" * 50)

# Display each duplicate record and its occurrence count.
if duplicates:
    print("Duplicate records found:")

    for record, count in duplicates.items():
        print(f"{record:<20} | Occurrences: {count}")
else:
    print("No duplicate records found.")

print("=" * 50)
