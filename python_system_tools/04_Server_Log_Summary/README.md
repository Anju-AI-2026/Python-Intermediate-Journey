# Server Log Summary Generator

A Python program that analyzes server log files, counts different log levels, and identifies application errors.

## Features

- Reads server log files.
- Counts INFO, WARNING, ERROR, DEBUG, and CRITICAL entries.
- Identifies unclassified log entries.
- Displays all ERROR and CRITICAL messages.
- Handles missing files and reading errors.

## Sample Input

The project includes `sample_server.log` for testing.

## Example Output

The program displays:
- Log file name
- Total non-empty log entries
- Count of each recognized log level
- Number of unclassified entries
- ERROR and CRITICAL messages
- Total error and critical messages

*The exact counts depend on the contents of the log file.*

## Technologies Used

- Python
- collections.Counter
- pathlib.Path

## Concepts Practiced

- File handling
- Exception handling
- Loops and conditional statements
- Dictionaries and lists
- Counting data with Counter
- Path handling

## How to Run

1. Open the project folder in VS Code.
2. Run the following command:

```bash
python solution.py
```

3. Enter the log file path when prompted.

For the included sample file, enter:

```text
sample_server.log
```

## Project Structure

```text
04_Server_Log_Summary/
├── solution.py
├── README.md
└── sample_server.log
```