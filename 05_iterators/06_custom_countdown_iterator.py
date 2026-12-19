
# Creating a Custom Countdown Iterator

class Countdown:

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > 0:
            number = self.current
            self.current -= 1
            return number

        raise StopIteration


print("=" * 40)
print("       COUNTDOWN ITERATOR")
print("=" * 40)

countdown = Countdown(5)

for number in countdown:
    print(number)

print("Countdown completed!")
print("=" * 40)
