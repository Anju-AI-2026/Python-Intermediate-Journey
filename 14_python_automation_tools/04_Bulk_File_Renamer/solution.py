
from pathlib import Path

# Get folder details
folder_input = input("Enter folder path: ").strip()
folder = Path(folder_input).expanduser()

# Get renaming prefix
prefix = input("Enter new file prefix: ").strip()

# Validate folder and prefix
if not folder.is_dir():
    print("Error: The specified folder does not exist.")

elif not prefix:
    print("Error: Prefix cannot be empty.")

else:
    # Collect files from the selected folder
    files = sorted(
        file_path for file_path in folder.iterdir()
        if file_path.is_file()
    )

    renamed_count = 0

    # Rename files sequentially
    for number, file_path in enumerate(files, start=1):
        new_name = f"{prefix}_{number}{file_path.suffix}"
        destination = folder / new_name

        # Avoid overwriting existing files
        if destination.exists():
            print(f"Skipped: {file_path.name} (destination already exists)")
            continue

        try:
            file_path.rename(destination)
            print(f"Renamed: {file_path.name} -> {new_name}")
            renamed_count += 1

        except OSError as error:
            print(f"Could not rename {file_path.name}: {error}")

    # Display summary
    print("\n" + "=" * 45)
    print("          BULK FILE RENAMER")
    print("=" * 45)
    print(f"Total files found : {len(files)}")
    print(f"Files renamed     : {renamed_count}")
    print(f"Files skipped     : {len(files) - renamed_count}")
    print("=" * 45)
