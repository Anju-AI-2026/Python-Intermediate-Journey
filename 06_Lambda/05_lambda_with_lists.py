# Q1: Find the square of each number
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda num: num ** 2, numbers))
print("Squares:", squares)


# Q2: Double each number
double = list(map(lambda num: num * 2, numbers))
print("Doubled:", double)


# Q3: Add 10 to each number
add_ten = list(map(lambda num: num + 10, numbers))
print("Added 10:", add_ten)


# Q4: Convert all names to uppercase
names = ["anu", "riya", "john"]
uppercase_names = list(map(lambda name: name.upper(), names))
print("Uppercase Names:", uppercase_names)


# Q5: Find the length of each word
words = ["Python", "Java", "Programming"]
lengths = list(map(lambda word: len(word), words))
print("Word Lengths:", lengths)