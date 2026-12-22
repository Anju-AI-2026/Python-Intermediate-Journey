# Q1: Filter even numbers
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda num: num % 2 == 0, numbers))
print("Even Numbers:", even_numbers)


# Q2: Filter numbers greater than 10
values = [5, 12, 8, 20, 15]
greater_numbers = list(filter(lambda num: num > 10, values))
print("Greater than 10:", greater_numbers)


# Q3: Filter names starting with A
names = ["Anu", "Riya", "Arun", "John"]
a_names = list(filter(lambda name: name.startswith("A"), names))
print("Names starting with A:", a_names)


# Q4: Filter words with more than 5 characters
words = ["Python", "Java", "Programming", "C"]
long_words = list(filter(lambda word: len(word) > 5, words))
print("Long Words:", long_words)


# Q5: Filter positive numbers
values = [-5, 10, -2, 8, 0]
positive_numbers = list(filter(lambda num: num > 0, values))
print("Positive Numbers:", positive_numbers)