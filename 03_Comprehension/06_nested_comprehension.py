
# Nested List Comprehensions
# This file demonstrates nested comprehensions
# through matrix operations.


# Program 1: Create a matrix using nested loops inside a comprehension.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Original Matrix:")
for row in matrix:
    print(row)


# Program 2: Transpose a matrix using nested comprehension.
# Rows become columns and columns become rows.

transposed_matrix = [
    [row[col] for row in matrix]
    for col in range(len(matrix[0]))
]

print("\nTransposed Matrix:")
for row in transposed_matrix:
    print(row)
