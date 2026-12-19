
# Creating a Custom Iterator Class

class NumberSequence:

    def __init__(self, start, end):
        self.current = start
        self.end = end

    # Returns the iterator object itself
    def __iter__(self):
        return self

    # Returns the next value
    def __next__(self):
        if self.current <= self.end:
            number = self.current
            self.current += 1
            return number

        raise StopIteration


print("=" * 40)
print("       CUSTOM NUMBER ITERATOR")
print("=" * 40)

numbers = NumberSequence(1, 5)

for number in numbers:
    print("Number:", number)

print("=" * 40)
