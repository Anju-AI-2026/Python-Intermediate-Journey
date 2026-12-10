
# Server Log Summary Generator
# Summarizes log levels and identifies application errors

from collections import Counter
from pathlib import Path


def summarize_logs(file_path):
    # Convert the supplied file path into a Path object.
    path = Path(file_path)

    # Check whether the specified log file exists.
    if not path.is_file():
        print(f"Error: Log file not found: {file_path}")
        return

    try:
        # Read the log file and ignore empty lines.
        with path.open("r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
    except (OSError, UnicodeError) as error:
        print(f"Could not read log file: {error}")
        return

    # Define the log levels that the program recognizes.
    levels = ("INFO", "WARNING", "ERROR", "DEBUG", "CRITICAL")

    # Store the frequency of each log level.
    counts = Counter()

    # Store ERROR and CRITICAL messages separately.
    errors = []

    # Count lines that do not contain a recognized log level.
    unclassified = 0

    # Process each non-empty log entry.
    for line in lines:
        matched_level = None

        # Identify the log level present in the current line.
        for level in levels:
            if f" {level} " in f" {line} ":
                counts[level] += 1
                matched_level = level
                break

        # Handle unclassified entries and serious errors.
        if matched_level is None:
            unclassified += 1
        elif matched_level in ("ERROR", "CRITICAL"):
            errors.append(line)

    # Display the server log summary.
    print("\n" + "=" * 60)
    print("             SERVER LOG SUMMARY")
    print("=" * 60)
    print("File:", path.name)
    print("Total non-empty log entries:", len(lines))

    print("-" * 60)
    print("Log level counts:")

    for level in levels:
        print(f"{level:<12} | {counts[level]}")

    print(f"{'UNCLASSIFIED':<12} | {unclassified}")

    print("-" * 60)
    print("Error and critical messages:")

    if errors:
        for number, message in enumerate(errors, start=1):
            print(f"{number}. {message}")
    else:
        print("No ERROR or CRITICAL messages found.")

    print("-" * 60)
    print("Total error/critical messages:", len(errors))
    print("=" * 60)


if __name__ == "__main__":
    # Ask the user to enter the path of the log file.
    summarize_logs(input("Enter log file path: ").strip())
