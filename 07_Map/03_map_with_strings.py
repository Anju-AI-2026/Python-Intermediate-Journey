# Q1: Capitalize the first letter of each name
names = ["anjali", "riya", "john", "alex"]

capitalized = list(map(str.capitalize, names))

print("Capitalized Names:", capitalized)


# Q2: Remove extra spaces from each string
words = ["  Python  ", "  Java  ", "  AI  "]

cleaned = list(map(str.strip, words))

print("Cleaned Strings:", cleaned)


# Q3: Convert sentences into title case
sentences = ["python programming", "data science", "machine learning"]

titles = list(map(str.title, sentences))

print("Title Case:", titles)


# Q4: Replace spaces with underscores
names = ["python developer", "data analyst", "web designer"]

formatted = list(map(lambda name: name.replace(" ", "_"), names))

print("Formatted Names:", formatted)


# Q5: Convert strings into integers
values = ["10", "20", "30", "40"]

numbers = list(map(int, values))

print("Integer Values:", numbers)