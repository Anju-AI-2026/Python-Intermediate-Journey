# Q1: Convert a string to uppercase
uppercase = lambda text: text.upper()
print("Uppercase:", uppercase("python"))


# Q2: Convert a string to lowercase
lowercase = lambda text: text.lower()
print("Lowercase:", lowercase("HELLO"))


# Q3: Find the length of a string
get_length = lambda text: len(text)
print("Length:", get_length("Programming"))


# Q4: Reverse a string
reverse = lambda text: text[::-1]
print("Reversed:", reverse("Python"))


# Q5: Check whether a string starts with a particular letter
starts_with = lambda text, letter: text.startswith(letter)
print("Starts with P:", starts_with("Python", "P"))