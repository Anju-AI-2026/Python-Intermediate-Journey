
# Understanding the Difference Between Iterables and Iterators

numbers = [10, 20, 30, 40, 50]

print("=" * 45)
print("       ITERABLE VS ITERATOR")
print("=" * 45)

# A list is an iterable.
print("\nOriginal list:")
print(numbers)

# Convert the iterable into an iterator.
number_iterator = iter(numbers)

print("\nIterator object:")
print(number_iterator)

# Access elements one at a time.
print("\nAccessing elements using next():")

print(next(number_iterator))
print(next(number_iterator))
print(next(number_iterator))

# Continue using the same iterator.
print("\nRemaining elements:")

for number in number_iterator:
    print(number)

# Create a fresh iterator to start again.
print("\nCreating a new iterator:")

new_iterator = iter(numbers)

for number in new_iterator:
    print(number)

print("=" * 45)
