# 18. Nested Loop
# This file demonstrates nested loops in Python.

print("Nested Loops in Python")
print("=" * 25)

# Nested while loops
print("\n1. Nested while loops:")
i = 1
while i <= 3:
    j = 1
    while j <= 3:
        print(f"i = {i}, j = {j}")
        j += 1
    i += 1
print("Nested while loop completed!")

# Nested for loops
print("\n2. Nested for loops:")
print("Creating a 3x3 grid:")
for i in range(4):
    for j in range(4):
        print(f"[{i},{j}]", end=" ")
    print()  # New line after each row

# Nested loops with different ranges
print("\n3. Nested loops with different ranges:")
print("Right triangle pattern:")
for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()  # New line after each row

# Nested loops for multiplication table
print("\n4. Nested loops for multiplication table:")
print("Multiplication table (1-5):")
print("   ", end="")
for i in range(1, 5):
    print(f"{i:4}", end="")
print()
print("-" * 25)
for i in range(1, 5):
    print(f"{i:3} |", end="")
    for j in range(1, 5):
        print(f"{i*j:4}", end="")
    print()  # New line after each row

# Nested loops for finding pairs
print("\n5. Nested loops for finding pairs:")
numbers = [1, 2, 3, 4, 5]
target_sum = 6
print(f"Finding pairs in {numbers} that sum to {target_sum}:")
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):  # Avoid duplicates and self-pairs
        if numbers[i] + numbers[j] == target_sum:
            print(f"  {numbers[i]} + {numbers[j]} = {target_sum}")

# Nested loops for matrix operations
print("\n6. Nested loops for matrix operations:")
# Define two matrices
matrix_a = [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]

matrix_b = [[9, 8, 7],
            [6, 5, 4],
            [3, 2, 1]]

# Matrix addition
print("Matrix A:")
for row in matrix_a:
    print(row)

print("\nMatrix B:")
for row in matrix_b:
    print(row)

# Add matrices
result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for i in range(len(matrix_a)):
    for j in range(len(matrix_a[0])):
        result[i][j] = matrix_a[i][j] + matrix_b[i][j]

print("\nMatrix A + B:")
for row in result:
    print(row)

# Nested loops with break and continue
print("\n7. Nested loops with break and continue:")
print("Searching for a specific value in a 2D array:")
search_value = 5
found = False
for i in range(4):
    for j in range(4):
        value = i * 3 + j + 1  # Creates values 1-9
        if value == search_value:
            print(f"Found {search_value} at position [{i}][{j}]")
            found = True
            break  # Break inner loop
    if found:
        break  # Break outer loop

if not found:
    print(f"Value {search_value} not found")

# Practical example: checking for duplicates in a list of lists
print("\n8. Practical example - Checking for duplicates:")
list_of_lists = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [2, 3, 4]  # This has duplicates with first list
]

print("Checking for duplicate elements across sublists:")
duplicates_found = False
for i in range(len(list_of_lists)):
    for j in range(i + 1, len(list_of_lists)):  # Compare each pair of sublists
        for item in list_of_lists[i]:
            if item in list_of_lists[j]:
                print(f"  Duplicate found: {item} in lists {i} and {j}")
                duplicates_found = True
                break  # Break innermost loop
        if duplicates_found:
            break  # Break middle loop
    if duplicates_found:
        break  # Break outer loop

if not duplicates_found:
    print("  No duplicates found")

# Practical example: generating coordinate pairs
print("\n9. Practical example - Generating coordinate pairs:")
print("Coordinates in a 3x3 grid:")
coordinates = []
for x in range(4):
    for y in range(4):
        coordinates.append((x, y))
print(f"Coordinates: {coordinates}")

print("\nEnd of nested loop demonstration.")
