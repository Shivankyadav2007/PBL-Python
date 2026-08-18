# 17. for Loop
# This file demonstrates for loops in Python.

print("For Loops in Python")
print("=" * 22)

# Basic for loop with range
print("\n1. Basic for loop with range:")
for i in range(2, 7):
    print(f"i = {i}")
print("Loop finished!")

# For loop with start, stop, step
print("\n2. For loop with start, stop, step:")
for i in range(2, 13, 2):  # Start at 1, stop before 11, step by 2
    print(f"i = {i}")

# For loop with negative step
print("\n3. For loop with negative step:")
for i in range(12, 0, -3):  # Start at 10, stop before 0, step by -2
    print(f"i = {i}")

# For loop over a list
print("\n4. For loop over a list:")
fruits = ['mango', 'grapes', 'kiwi', 'papaya']
for fruit in fruits:
    print(f"I like {fruit}")

# For loop over a string
print("\n5. For loop over a string:")
word = "Shivank"
for char in word:
    print(f"Character: {char}")

# For loop over a dictionary
print("\n6. For loop over a dictionary:")
student = {"name": "Shivank", "age": 19, "major": "Information Technology"}
print("Keys:")
for key in student:
    print(f"  {key}: {student[key]}")

print("\nKey-value pairs:")
for key, value in student.items():
    print(f"  {key}: {value}")

# For loop with enumerate (to get index and value)
print("\n7. For loop with enumerate:")
colors = ['red', 'green', 'blue']
for index, color in enumerate(colors):
    print(f"{index}: {color}")

# For loop with else clause
print("\n8. For loop with else clause:")
for i in range(3):
    print(f"Inside loop: i = {i}")
else:
    print("Loop completed normally (no break)")

# For loop with break (else won't execute)
print("\n9. For loop with break (else skipped):")
for i in range(2, 7):
    print(f"Inside loop: i = {i}")
    if i == 2:
        print("Breaking at i = 2")
        break
else:
    print("This won't print because loop was broken")

# Nested for loops
print("\n10. Nested for loops:")
print("Multiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} × {j} = {i*j}", end="\t")
    print()  # New line after each row

# Practical example: finding prime numbers
print("\n11. Practical example - Finding primes:")
print("Prime numbers up to 20:")
for num in range(2, 21):
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{num} is prime", end=" ")
print()  # New line

# Practical example: calculating average
print("\n12. Practical example - Calculating average:")
grades = [85, 92, 78, 96, 88]
total = 0
for grade in grades:
    total += grade
average = total / len(grades)
print(f"Grades: {grades}")
print(f"Average: {average:.2f}")

# Practical example: counting vowels
print("\n13. Practical example - Counting vowels:")
text = "Hello World"
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print(f"Text: '{text}'")
print(f"Number of vowels: {count}")

print("\nEnd of for loop demonstration.")
