
from pathlib import Path
from datetime import datetime
import shutil

# Get source and backup folder paths
source_input = input("Enter source folder path: ").strip()
backup_input = input("Enter backup destination path: ").strip()

source_folder = Path(source_input).expanduser()
backup_folder = Path(backup_input).expanduser()

# Validate source folder
if not source_folder.is_dir():
    print("Error: The source folder does not exist.")

elif source_folder.resolve() == backup_folder.resolve():
    print("Error: Source and backup folders cannot be the same.")

elif backup_folder.resolve().is_relative_to(source_folder.resolve()):
    print("Error: Backup destination cannot be inside the source folder.")

else:
    try:
        # Create backup destination if it does not exist
        backup_folder.mkdir(parents=True, exist_ok=True)

        # Generate a unique backup folder name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{source_folder.name}_backup_{timestamp}"
        backup_path = backup_folder / backup_name

        # Count files before backup
        files = [
            path for path in source_folder.rglob("*")
            if path.is_file()
        ]

        # Copy the complete folder and preserve metadata
        shutil.copytree(source_folder, backup_path)

        # Display backup summary
        print("\n" + "=" * 45)
        print("          FOLDER BACKUP TOOL")
        print("=" * 45)
        print(f"Source folder    : {source_folder}")
        print(f"Backup location  : {backup_path}")
        print(f"Files backed up  : {len(files)}")
        print("Backup status    : Successful")
        print("=" * 45)

    except OSError as error:
        print(f"Backup failed: {error}")
