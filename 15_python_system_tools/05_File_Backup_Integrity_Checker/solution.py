
# File Backup and Integrity Checker
# Creates file backups and verifies their SHA-256 hashes

import hashlib
import shutil
from pathlib import Path


def calculate_sha256(file_path):
    # Create a SHA-256 hash object.
    digest = hashlib.sha256()

    # Read the file in binary mode, one chunk at a time.
    with Path(file_path).open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            digest.update(chunk)

    # Return the final hexadecimal hash value.
    return digest.hexdigest()


def create_backup(source_path, backup_path):
    # Convert the supplied paths into Path objects.
    source = Path(source_path)
    backup = Path(backup_path)

    # Check whether the original file exists.
    if not source.is_file():
        print("Error: Source file does not exist.")
        return

    # Prevent the source and backup from being the same file.
    if source.resolve() == backup.resolve():
        print("Error: Source and backup must be different files.")
        return

    # Ensure the backup path is not an existing directory.
    if backup.exists() and backup.is_dir():
        print("Error: Backup path points to a directory.")
        return

    try:
        # Create the backup directory if it does not exist.
        backup.parent.mkdir(parents=True, exist_ok=True)

        # Copy the original file to the backup location.
        shutil.copy2(source, backup)

        # Calculate SHA-256 hashes for both files.
        original_hash = calculate_sha256(source)
        backup_hash = calculate_sha256(backup)

        # Display the backup and integrity report.
        print("\n" + "=" * 50)
        print("       FILE BACKUP AND INTEGRITY REPORT")
        print("=" * 50)
        print("Source:", source)
        print("Backup:", backup)
        print("Original SHA-256:", original_hash)
        print("Backup SHA-256:  ", backup_hash)

        # Compare both hashes to verify file integrity.
        if original_hash == backup_hash:
            print("Integrity: VERIFIED")
            print("The backup matches the original.")
        else:
            print("Integrity: FAILED")
            print("The backup differs from the original.")

        print("=" * 50)

    except OSError as error:
        print(f"File operation failed: {error}")


if __name__ == "__main__":
    # Ask the user for the original and backup file paths.
    source = input("Enter source file path: ").strip()
    backup = input("Enter backup file path: ").strip()

    if source and backup:
        create_backup(source, backup)
    else:
        print("Error: Both paths are required.")
