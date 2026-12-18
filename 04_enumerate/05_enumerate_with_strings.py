
# Using enumerate() to access character positions in strings

word = "PYTHON"

print("=" * 40)
print("       CHARACTER POSITION REPORT")
print("=" * 40)

for position, character in enumerate(word):
    print(f"Position {position}: {character}")

print("\nStarting positions from 1:")

for position, character in enumerate(word, start=1):
    print(f"Character {position}: {character}")

print("=" * 40)

# Practical example: Find the positions of vowels

print("\nVowel positions:")

for position, character in enumerate(word):
    if character.lower() in "aeiou":
        print(f"{character} found at position {position}")
