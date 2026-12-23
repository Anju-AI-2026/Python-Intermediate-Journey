# Q1: Label numbers as Even or Odd
numbers = [1, 2, 3, 4, 5, 6]
result = list(map(lambda n: "Even" if n % 2 == 0 else "Odd", numbers))
print("Number Labels:", result)

# Q2: Classify numbers as Positive, Negative, or Zero
numbers = [10, -5, 0, 8, -2]
result = list(map(
    lambda n: "Positive" if n > 0 else "Negative" if n < 0 else "Zero",
    numbers
))
print("Number Categories:", result)

# Q3: Apply different discounts based on price
prices = [500, 1200, 2000, 800]
result = list(map(lambda price: price * 0.90 if price >= 1000 else price, prices))
print("Discounted Prices:", result)

# Q4: Check whether students passed or failed
marks = [85, 32, 67, 28, 90]
result = list(map(lambda mark: "Pass" if mark >= 35 else "Fail", marks))
print("Student Results:", result)

# Q5: Convert temperatures into categories
temperatures = [10, 22, 35, 15, 40]
result = list(map(
    lambda temp: "Hot" if temp >= 30 else "Warm" if temp >= 20 else "Cold",
    temperatures
))
print("Temperature Categories:", result)