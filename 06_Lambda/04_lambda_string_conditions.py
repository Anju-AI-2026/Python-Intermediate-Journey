# Q1: Check whether a string contains a word
contains_word = lambda text, word: word in text
print("Contains Python:", contains_word("I love Python", "Python"))


# Q2: Remove extra spaces from a string
remove_spaces = lambda text: text.strip()
print("Cleaned:", remove_spaces("  Hello Python  "))


# Q3: Count the number of words
count_words = lambda text: len(text.split())
print("Word count:", count_words("Python is easy to learn"))


# Q4: Get the first character of a string
first_char = lambda text: text[0] if text else ""
print("First character:", first_char("Lambda"))


# Q5: Check whether a string is a palindrome
is_palindrome = lambda text: text == text[::-1]
print("Is Palindrome:", is_palindrome("madam"))